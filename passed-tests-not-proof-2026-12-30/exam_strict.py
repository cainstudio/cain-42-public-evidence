"""python3 exam_strict.py PART/PARTS (0/1 = everything; needs ./equal and own.so, see README): solve the generation-5 exam again with the checker's own search; count a task only if the found program is right on ALL 65,536 inputs"""
import sys,json,gzip,subprocess; from pathlib import Path
FIVE = Path(__file__).resolve().parents[1] / "five-generations-2026-12-30"; sys.dont_write_bytecode = True; sys.path.insert(0, str(FIVE / "verifier"))
gz = lambda f: [json.loads(l) for l in gzip.open(FIVE / f, "rt")]
import verify157 as V, indep as D, fast
d=FIVE/"run"; pi,pn=map(int,sys.argv[1].split("/")); g=json.loads((d/"grant_without_folder.json").read_text()); seal=json.loads((d/"SEALED.json").read_text()); B=g["budget"]
ex={(e["world"][0],e["arm"],e["generation"]):e for e in gz("run/exam.jsonl.gz") if e["world"][1]}
def tasks(w,st,n,avoid):
    o=[]; drop=set()
    for i in range(n):
        r=V.R("task",w.id,w.sh,st,i); lv=1+i%5
        for _ in range(1000):
            p=r.choice(w.u[lv-1])+r.choice(w.u[lv-1]); p.insert(r.choice((0,len(p))),r.randrange(8))
            if V.does(p) not in avoid: break
        else: drop.add(lv); continue
        x=r.sample(range(65536),40); o.append((lv,p,x,D.run(p,x)))
    return [t for t in o if t[0] not in drop]
CH={}
for r in gz("run/chains.jsonl.gz"): CH.setdefault(r["line"],[]).append(r["row"])
W=[w for w in g["worlds"] if w[1] and "-donor-" not in w[0]][pi::pn]; J=[]; row=[]
for w in W:
    s=V.World(*w); av={t[4] for i in range(1,6) for z,m in(("train",60),("val",50)) for t in s.tasks(f"{z}{i}",m)}; T=tasks(s,"exam-"+seal["salt_drawn_after_sealing"],100,av)
    ch=lambda a:CH[f"{w[0]}-shared-{a}"]
    fx=ch("fixed") if "fixed" in g["arms"] else None
    for a in [a for a in("frozen","moresearch","wiped","long","fixed","full","given") if a in("frozen","moresearch") or a in g["arms"]]:
        gen=0 if a=="frozen" else 5; e=ex.get((w[0],a,gen)) or ex.get((w[0],a,0)) or ex.get((w[0],a,1)); lib=[] if a in("frozen","moresearch") else ch(a)[-1]["library"]
        b=B+fx[-1]["ops_total"]//len(T) if a=="moresearch" else B; ops=[list(l) for l in lib]+[[p] for p in range(8)]; ok=0; n0=len(J)
        for lv,p,x,y in T:
            q,_=fast.search(tuple(x[:8]),tuple(y[:8]),ops,b)
            if q is None: continue
            f=sum((ops[i] for i in q),[])
            if D.run(f,x[8:])==tuple(y[8:]): ok+=1; J.append((f,p))
        assert ok==e["solved"] and len(T)==e["of"],(w,a,ok,e["solved"])
        row.append((w[0],a,ok,len(T),n0,len(J)))
o=subprocess.run(["./equal"],input="".join(f"{i} {','.join(map(str,a))} {','.join(map(str,b))}\n" for i,(a,b) in enumerate(J)),capture_output=True,text=True).stdout.split("\n")
bad=[int(l.split()[1])>0 for l in o if l]; assert len(bad)==len(J)
for w,a,ok,n,i,k in row: print(json.dumps(dict(world=w,arm=a,of=n,solved=ok,strict=ok-sum(bad[i:k]))))
