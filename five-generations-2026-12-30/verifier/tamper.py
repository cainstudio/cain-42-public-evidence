"""tamper.py HONEST_FOLDER WORK_FOLDER : plants forgeries in copies; the verifier must refuse each. 'resealed' = attacker recomputes all hashes."""
import sys,json,shutil,subprocess; from pathlib import Path
import verify157 as V
src,wk=Path(sys.argv[1]),Path(sys.argv[2]); wk=wk/(sys.argv[4].replace("/","_") if len(sys.argv)>4 else "all"); shutil.rmtree(wk,ignore_errors=True); wk.mkdir(parents=True)
def load(p): return [json.loads(l) for l in p.read_text().splitlines()]
def dump(p,R): p.write_text("".join(json.dumps(r,sort_keys=True,separators=(",",":"))+"\n" for r in R))
def reseal(d):
    heads={}
    for f in sorted((d/"chains").glob("*.jsonl")):
        h="0"*64; R=load(f)
        for r in R: r["parent"]=h; h=V.H(r)
        dump(f,R); (d/"heads"/f.stem).write_text(h); heads[f.stem]=h
    s=json.loads((d/"SEALED.json").read_text()); s["heads"]=heads; s["all"]=V.H(heads); (d/"SEALED.json").write_text(json.dumps(s))
full=sorted(p.name for p in (src/"chains").glob("*shared-full.jsonl"))[0]; two=sorted(p.name for p in (src/"chains").glob("*shared-fixed.jsonl"))[1]
def ch(fn,name=full):
    def g(d): p=d/"chains"/name; R=load(p); R=fn(R) or R; dump(p,R)
    return g
def exam(fn):
    def g(d): p=d/"exam.jsonl"; R=load(p); R=fn(R) or R; dump(p,R)
    return g
def score(R): R[1]["solved"]["proposals"][0]+=5
def lib(R): r=next(r for r in R if r["library"]); r["library"][0]=r["library"][0][::-1]+[3]
def origin(R): r=R[-1]; k=next(k for k,v in r["origins"].items() if v["generation"]<r["generation"]); r["origins"][k]={"generation":r["generation"],"tasks":[f"train{r['generation']}-1"]}
def up(R):
    for r in R:
        if r["arm"]=="full": r["solved"]=min(100,r["solved"]+15)
def key(d):
    for c in (["genpkey","-algorithm","ed25519","-out",d/"k"],["pkey","-in",d/"k","-pubout","-out",d/"test.pub"],["pkeyutl","-sign","-inkey",d/"k","-rawin","-in",d/"grant.json","-out",d/"grant.json.sig"]): subprocess.run(["openssl",*map(str,c)],check=True,capture_output=True)
def grant(d): p=d/"grant.json"; g=json.loads(p.read_text()); g["max_ops"]*=9; p.write_text(json.dumps(g))
def raise_all(R):
    r=R[0]; r["solved"]["proposals"]=[p+3 for p in r["solved"]["proposals"]]
    for q in r["refused"]: q["solved"]+=3
T={"untouched copy (must pass)":lambda d:None,"all scores of a generation raised together, resealed":lambda d:(ch(raise_all)(d),reseal(d)),"score changed":ch(score),"score changed, resealed":lambda d:(ch(score)(d),reseal(d)),"entry replaced, resealed":lambda d:(ch(lib)(d),reseal(d)),
 "origin changed, resealed":lambda d:(ch(origin)(d),reseal(d)),"last generation cut off":ch(lambda R:R[:-1]),"last generation cut off, resealed":lambda d:(ch(lambda R:R[:-1])(d),reseal(d)),
 "generations 2 and 3 swapped, resealed":lambda d:(ch(lambda R:[R[0],R[2],R[1]]+R[3:])(d),reseal(d)),"chain of another world put in, resealed":lambda d:(shutil.copy(d/"chains"/two,d/"chains"/full),reseal(d)),
 "one line deleted, resealed":lambda d:((d/"chains"/full).unlink(),(d/"heads"/full[:-6]).unlink(),reseal(d)),"exam: 'full' raised by 15":exam(up),"exam: bad rows left out":exam(lambda R:[r for r in R if not(r["arm"]=="wiped" and r["generation"]==5)]),
 "exam row twice":exam(lambda R:R+[R[3]]),"grant changed":grant,"grant changed, signed with a new key":lambda d:(grant(d),key(d))}
bad=0; import hashlib; pub=hashlib.sha256((src/'test.pub').read_bytes()).hexdigest()
PI,PN=map(int,(sys.argv[4] if len(sys.argv)>4 else "0/1").split("/")); M=0
for n,(name,f) in enumerate(T.items()):
    if n%PN!=PI: continue
    M+=1
    d=wk/str(n); shutil.copytree(src,d); f(d)
    r=subprocess.run([sys.executable,"-B","verify157.py",str(d),sys.argv[3],pub],capture_output=True,text=True); c=r.returncode; p=any(l.startswith("PROBLEM") for l in r.stdout.splitlines()); crash=c and not p; ok=(c==0) if n==0 else p; bad+=not ok
    print("CRASH      " if crash else "as it should" if ok else "WRONG      ",name,"|",next((l for l in r.stdout.splitlines() if l.startswith("PROBLEM")),(r.stderr.splitlines() or [""])[-1] if c else "")[:150])
print(M-bad,"of",M,"as they should")
