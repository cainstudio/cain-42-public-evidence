"""python3 -I check.py : counts both tables again from the rows and compares them with check.txt"""
import gzip, json, sys, statistics as st; from pathlib import Path
H = Path(__file__).resolve().parent; OUT = []
from collections import defaultdict
def table(name, B, q95):
    OUT.append(f"== {name}: {B} operations per task")
    R=[json.loads(l) for l in gzip.open(H / f"{name}.jsonl.gz", "rt")]; W=defaultdict(list); [W[r["world"]].append(r) for r in R]; K=list(R[0]["ways"])
    def sc(f): return [100*st.mean(f(r) for r in v) for v in W.values()]
    def show(n,a,b=None):
        s=f"{n:52s}{st.mean(a):6.1f}"
        if b: q=[x-y for x,y in zip(a,b)]; h=q95*st.stdev(q)/len(q)**.5; s+=f"   minus g5 {st.mean(q):+.2f} ({st.mean(q)-h:+.2f} to {st.mean(q)+h:+.2f}) 95%"
        OUT.append(s)
    one=lambda k:(lambda r:r["ways"][k][0]); g5=sc(one("g5"))
    for k in K: show("always "+k,sc(one(k)),g5 if k!="g5" else None)
    show("best single way per WORLD (chosen afterwards)",[max(100*st.mean(r["ways"][k][0] for r in v) for k in K) for v in W.values()],g5)
    show("best single way per DEPTH and world (afterwards)",[100*sum(max(sum(r["ways"][k][0] for r in v if r["level"]==l) for k in K) for l in range(1,6))/len(v) for v in W.values()],g5)
    show("perfect choice per TASK, all 8 ways",sc(lambda r:max(x[0] for x in r["ways"].values())),g5)
    show("perfect choice per task, g5 or none",sc(lambda r:max(one("g5")(r),one("none")(r))),g5)
    # real schedules, no choice: run ways one after another inside the SAME 20,000 operations; a way that finds nothing in its share is dropped
    def sched(S):
        def f(r):
            for k,share in S:
                ok,c=r["ways"][k]
                if c<=share*B and c<B: return ok
            return 0
        return f
    L=[]
    for a in K:
        for b in K:
            if a!=b:
                for s in (.05,.1,.2,.35,.5): L.append((st.mean(sc(sched([(a,s),(b,1-s)]))),a,b,s))
    L.sort(reverse=True); OUT.append(f"best fixed schedules of two ways, chosen afterwards out of {len(L)}"); 
    for m,a,b,s in L[:4]: show(f"  {a} for {s:.0%}, then {b}",sc(sched([(a,s),(b,1-s)])),g5)
table("normal", 20000, 2.012); table("quarter", 5000, 2.023); text = "\n".join(OUT) + "\n"; print(text, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(text)
same = (H / "check.txt").read_text() == text; print("same as check.txt:", same); sys.exit(not same)
