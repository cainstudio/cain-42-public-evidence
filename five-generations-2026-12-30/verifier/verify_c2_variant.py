"""verify157.py FOLDER [N_MEASURE [SHA256_OF_PUBLIC_KEY [SHA256_OF_SEALED.json]]] : checks a sealed run of Directive 157 without using any code of the maker.
Own world generator, own search (own.cpp, checked against indep.py), own hash rules. Re-measures N randomly chosen (by the seal) generation rows and exam rows."""
import sys,json,hashlib,random,subprocess,re
from pathlib import Path
sys.dont_write_bytecode=True; sys.path.insert(0,str(Path(__file__).parent)); import indep as D, fast
H=lambda o:hashlib.sha256(json.dumps(o,sort_keys=True,separators=(",",":")).encode()).hexdigest()
R=lambda *k:random.Random(H(list(k)))
PROBE=R("probe").sample(range(65536),8); does=lambda s:D.run(s,PROBE)
ATOM={does([])}|{does([p]) for p in range(8)}
class World:
    def __init__(s,seed,shared):
        r=R("world",seed); s.id,s.sh=seed,shared; u=[[r.randrange(8) for _ in range(3)] for _ in range(4)]; s.u=[u]
        for _ in range(4): u=[sum(r.sample(u,2),[]) for _ in range(4)]; s.u.append(u)
    def tasks(s,stream,n,avoid=()):
        c=s.__dict__.setdefault("memo",{})
        if (stream,n) not in c: c[stream,n]=s.make(stream,n,avoid)
        return c[stream,n]
    def make(s,stream,n,avoid):
        o=[]; drop=set()                                              # DEVIATION.md: a depth without 1 new task in 1000 draws is dropped for all arms
        for i in range(n):
            r=R("task",s.id,s.sh,stream,i); lv=1+i%5
            for _ in range(1000):
                p=r.choice(s.u[lv-1])+r.choice(s.u[lv-1]) if s.sh else [r.randrange(8) for _ in range(6*2**(lv-1))]
                p.insert(r.choice((0,len(p))),r.randrange(8))
                if does(p) not in avoid: break
            else: drop.add(lv); continue
            x=r.sample(range(65536),40); o.append((f"{stream}-{i}",lv,x,D.run(p,x),does(p)))
        return [t for t in o if t[1] not in drop]
TRAIN,VAL,EXAM=60,50,100
MEMO={}
def measure(lib,T,B,plain=0.0):
    """same library, same tasks (named by world and inputs), same budget: measured once per process"""
    T=list(T); q=(plain,json.dumps(lib),B,hashlib.sha256(repr([(t[0],t[2][:8],t[3][:8]) for t in T]).encode()).digest())
    if q not in MEMO: MEMO[q]=_measure(lib,T,B,plain)
    return MEMO[q]
def _measure(lib,T,B,plain):
    ops=[list(l) for l in lib]+[[p] for p in range(8)]; ok=c=0
    for _,_,x,y,_ in T:
        # arm "safe" (cycle 2): the first 20% of the same limit without the library
        base=[[q] for q in range(8)]
        if plain and lib:
            p,k=fast.search(x[:8],y[:8],base,int(B*plain))
            if p is not None and D.run([q for i in p for q in base[i]],x[8:])==tuple(y[8:]): use=base   # variant: a program that fails the hidden examples does not stop the solver
            else: p,k2=fast.search(x[:8],y[:8],ops,B-k); k+=k2; use=ops
        else: p,k=fast.search(x[:8],y[:8],ops,B); use=ops
        c+=k; ok+=p is not None and D.run(sum((use[i] for i in p),[]),x[8:])==tuple(y[8:])
    return ok,c
E=[]
PL=lambda a:0.2 if a=="safe" else 0.0
def need(ok,msg):
    if not ok: E.append(msg)
    return ok
def main(d,k,pub=None,sl=None,part="0/1"):
    pi,pn=map(int,part.split("/")); d=Path(d); sh=lambda f:hashlib.sha256((d/f).read_bytes()).hexdigest()
    if pub: need(sh('test.pub')==pub,'public key is not the one fixed in the plan')
    if sl: need(sh('SEALED.json')==sl,'seal is not the one noted outside')
    if not(pub and sl): print('NOTE: key or seal not compared with an outside note')
    g=json.loads((d/"grant.json").read_text())
    r=subprocess.run(["openssl","pkeyutl","-verify","-pubin","-inkey",d/"test.pub","-rawin","-in",d/"grant.json","-sigfile",d/"grant.json.sig"],capture_output=True)
    need(r.returncode==0,"grant: signature wrong"); seal=json.loads((d/"SEALED.json").read_text())
    need(seal["all"]==H(seal["heads"]),"seal: hash of heads wrong"); need(seal.get("public_key")==H((d/"test.pub").read_text()),"seal: other public key"); need(seal["code"]==g["code"],"seal: other code than granted")
    kd=lambda w:"shared" if w[1] else "none"
    want={f"{w[0]}-{kd(w)}-{a}":(w,a) for w in g["worlds"] for a in (["full"] if "-donor-" in w[0] else g["arms"])}
    have={f.stem for f in (d/"chains").glob("*.jsonl")}
    need(have==set(want),f"chains: missing {sorted(set(want)-have)[:3]} extra {sorted(have-set(want))[:3]}"); need(set(seal["heads"])==set(want),"seal: other lines than granted")
    rows=[]; libs={}; W={}; order={tuple(w):i for i,w in enumerate(g["worlds"])}; mine=lambda w:order[tuple(w)]%pn==pi
    def world(w):
        if tuple(w) not in W: W[tuple(w)]=World(*w)
        return W[tuple(w)]
    for name in sorted(have&set(want)):
        w,a=want[name]; h="0"*64; prev=None; n=0; Z=[json.loads(l) for l in (d/"solutions"/f"{name}.jsonl").read_text().splitlines()]; L=(d/"chains"/f"{name}.jsonl").read_text().splitlines()
        for l in L:
            x=json.loads(l); n+=1; m=f"{name} generation {n}: "
            need(x["parent"]==h,m+"parent hash wrong"); h=H(x)
            need(x["world"]==w and x["arm"]==a and x["generation"]==n and x["grant"]==g["id"] and x["code"]==g["code"],m+"wrong label")
            need(x["ops_total"]<=g["max_ops"] and (not prev or x["ops_total"]>prev["ops_total"] and x["ops_learn"]>prev["ops_learn"]),m+"operations wrong")
            seen=set(ATOM)
            for s in x["library"]:
                b=does(s); need(2<=len(s)<=64 and b not in seen,m+"entry not allowed"); seen.add(b)
            need(len(x["library"])<=x["config"]["cap"],m+"library too large")
            o=x["origins"]; need(set(o)=={H(s) for s in x["library"]},m+"origins do not fit"); po=prev["origins"] if prev and a not in("wiped","setonly") else {}
            for e,v in o.items():
                if v["generation"]==n: need(e not in po and v["tasks"] and all(re.fullmatch(r"train(\d+)-(\d+)",t) and (a=="long" or t.startswith(f"train{n}-")) for t in v["tasks"]),m+"new origin wrong")
                else: need(po.get(e)==v,m+"inherited entry without the same origin in the parent")
            z=Z[n-1] if n<=len(Z) else {"solved":{}}; need(H(z)==x["solutions"] and z.get("world")==w and z.get("arm")==a and z.get("generation")==n and len(z["solved"])==x["train_solved"],m+"solutions file does not fit")
            if k and mine(w):
                TT={t[0]:t for i in (range(1,g["generations"]+1) if a=="long" else [n]) for t in world(w).tasks(f"train{i}",TRAIN)}
                need(all(i in TT and D.run(sum(p,[]),TT[i][2])==tuple(TT[i][3]) for i,p in z["solved"].items()),m+"a solution does not solve its task")
                if a!="placebo":
                    pc={i:{does(sum(p[b:c],[])) for b in range(len(p)) for c in range(b+2,min(len(p),b+5)+1)} for i,p in z["solved"].items()}; tx={H(e):e for e in x["library"]}
                    need(all(t in pc and does(tx[e]) in pc[t] for e,v in o.items() if v["generation"]==n and e in tx for t in v["tasks"]),m+"entry is not a piece of the solutions it names")
                pl=prev["library"] if prev and a not in("wiped","setonly") else []; got=measure(pl,TT.values(),g["budget"],PL(a)); need(got[0]==len(z["solved"]) and got[1]==x["ops_learn"]-(prev["ops_learn"] if prev else 0),m+f"practice measured {got}")
            s=x["solved"]; frc=a in g["forced"]; need(x["forced"]==frc and x["adopted"]==(frc or max(s["proposals"])>s["parent"]),m+"decision does not follow from the scores")
            if not x["adopted"]: need(x["library"]==(prev["library"] if prev and a not in("wiped","setonly") else []),m+"changed without adoption")
            else:
                j=next((i for i,p in enumerate(s["proposals"]) if not any(q["solved"]==p for q in x["refused"])),None)
            rows.append((name,x,prev)); libs[name,n]=x["library"]; prev=x
        need(n==(1 if a=="long" else g["generations"]),f"{name}: {n} generations"); need(h==seal["heads"].get(name) and (d/"heads"/name).read_text()==h,f"{name}: end of chain is not the sealed one")
    for tag in("","-donor"):                                          # worlds must be the first possible ones, in order
        for sh in(True,False):
            ids=[int(w[0].rsplit("-",1)[1]) for w in g["worlds"] if w[1]==sh and ("-donor-" in w[0])==bool(tag)]
            if not ids: continue
            pre=g["worlds"][0][0].rsplit("-",1)[0]+tag; got=[]; i=0
            while len(got)<len(ids):
                W0=World(f"{pre}-{i}",sh); ok=True
                if sh:
                    old={t[4] for j in range(1,6) for z,m in(("train",TRAIN),("val",VAL)) for t in W0.tasks(f"{z}{j}",m)}
                    ok=all(len({does(([p]+x+y) if fr else (x+y+[p])) for x in u for y in u for p in range(8) for fr in(0,1)}-old)>=20 for u in W0.u[:5])
                if ok: got.append(i)
                i+=1
            need(ids==got,f"worlds{tag} {'shared' if sh else 'none'}: not the first possible ones")
    ex=[json.loads(l) for l in open(d/"exam.jsonl")]; key=lambda e:(tuple(e["world"]),e["arm"],e["generation"])
    need(len({key(e) for e in ex})==len(ex),"exam: row twice"); MW=[w for w in g["worlds"] if "-donor-" not in w[0]]; full={(tuple(w),a,n) for w in MW for a in g["arms"] for n in ([g["generations"]] if a=="long" else range(1,g["generations"]+1))}
    full|={(tuple(w),"frozen",0) for w in MW}; k0={key(e) for e in ex if e["arm"]!="moresearch"}; need(k0==full,f"exam: {len(full-k0)} rows missing, {len(k0-full)} extra")
    q=random.Random(H(["check",seal["all"]])); B=g["budget"]
    last={tuple(x["world"]):x["ops_total"] for _,x,_ in rows if x["arm"]=="fixed"}
    if k:
        for name,x,prev in (lambda P:q.sample(P,min(k,len(P))))([r for r in rows if mine(r[1]["world"])]):
            gs=range(1,g["generations"]+1) if x["arm"]=="long" else [x["generation"]]; T=[t for i in gs for t in world(x["world"]).tasks(f"val{i}",VAL)]
            par=prev["library"] if prev and x["arm"] not in("wiped","setonly") else []; got=measure(par,T,B,PL(x["arm"]))[0]; need(got==x["solved"]["parent"],f"{name} {x['generation']}: parent measured {got}, written {x['solved']['parent']}")
            if x["adopted"]: got=measure(x["library"],T,B,PL(x["arm"]))[0]; need(got in x["solved"]["proposals"] and (x["forced"] or got==max(x["solved"]["proposals"])),f"{name} {x['generation']}: child measured {got}, written {x['solved']['proposals']}")
        for e in (lambda P:q.sample(P,min(k,len(P))))([e for e in ex if mine(e["world"])]):
            w=world(e["world"]); av={t[4] for i in range(1,6) for z,m in(("train",TRAIN),("val",VAL)) for t in w.tasks(f"{z}{i}",m)}; T=w.tasks("exam-"+seal["salt_drawn_after_sealing"],EXAM,av)
            name=f"{e['world'][0]}-{kd(e['world'])}-{e['arm']}"; lib=[] if e["arm"] in("frozen","moresearch") else libs.get((name,1 if e["arm"]=="long" else e["generation"]))
            if not need(lib is not None,f"exam {key(e)}: no such generation in the chains"): continue
            b2=B+last.get(tuple(e["world"]),0)//len(T) if e["arm"]=="moresearch" else B; got=measure(lib,T,b2,PL(e["arm"])); need(e["of"]==len(T) and got==(e["solved"],e["exam_ops"]),f"exam {key(e)}: measured {got}, written {(e['solved'],e['exam_ops'])}")
    print(f"{len(rows)} generations, {len(ex)} exam rows, {k} of each measured again, part {part}"); [print("PROBLEM",m) for m in E[:15]]; print("ALL CHECKS PASS" if not E else f"FAILED: {len(E)} problems"); return bool(E)
if __name__=="__main__": sys.exit(main(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 6,*[a if a!="-" else None for a in sys.argv[3:5]],*sys.argv[5:6]))
