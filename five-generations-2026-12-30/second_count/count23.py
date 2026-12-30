"""Second count of cycles 2 and 3, written from cycle2/PLAN.md only (maker's count2.py and count3.py not read). count23.py 2|3 FOLDER"""
import sys,json; from pathlib import Path; from collections import defaultdict
C=int(sys.argv[1]); d=Path(sys.argv[2]); sys.argv=["x",str(d)]
src=(Path(__file__).parent/"count157.py").read_text().rsplit("\nmain()",1)[0]; ns={}; exec(src,ns); ci=ns["ci"]
X=defaultdict(dict); L1=defaultdict(dict); odd=[]
for r in map(json.loads,open(d/"exam.jsonl")):
    w=r["world"][0]; X[w][r["arm"],r["generation"]]=100*r["solved"]/r["of"]; L1[w][r["arm"],r["generation"]]=100*r["levels"]["1"]/20
    if r["of"]!=100: odd.append((w,r["of"]))
print("cycle",C,"worlds",len(X),"prefixes",sorted({w.split("-")[0] for w in X}),"| exams with fewer than 100 tasks",sorted(set(odd)))
s=lambda c:"%+.2f (%+.2f to %+.2f)"%c
def diff(Y,a,b,lv):
    g=lambda a:0 if a in("frozen","moresearch") else 5
    def val(v,a): return next(v[a,i] for i in((5,0,1) if g(a)==5 else (0,5,1)) if (a,i) in v)
    return ci([val(v,a)-val(v,b) for _,v in sorted(Y.items())],lv)
for a in dict.fromkeys(a for v in X.values() for a,_ in v):
    G=sorted({g for v in X.values() for b,g in v if b==a}); print(f"  {a:10} all tasks",*["%5.1f"%(sum(v[a,g] for v in X.values())/len(X)) for g in G],"| depth 1",*["%5.1f"%(sum(v[a,g] for v in L1.values())/len(X)) for g in G])
if C==2:
    q1=diff(L1,"safe","fixed",1-.05/2); q2=diff(X,"safe","fixed",1-.05/2)
    print("Q1 depth-1, safe-fixed, 97.5%",s(q1)); print("Q2 all tasks, safe-fixed, 97.5%",s(q2)); print("ADOPTED" if q1[1]>0 and q2[1]>-2 else "NOT ADOPTED")
    print("Q3 fixed-frozen, 95%",s(diff(X,"fixed","frozen",.95)))
else:
    for n,b in(("R1","wiped"),("R2","long"),("R3","moresearch")):
        c=diff(X,"fixed",b,1-.05/3); print(f"{n} fixed-{b}, 98.33%",s(c),"above 0" if c[1]>0 else "below 0" if c[2]<0 else "not shown")
n=sum(all(v["fixed",g]>(v["fixed",g-1] if g>1 else v["frozen",0]) for g in range(1,6)) for v in X.values()); print("fixed: worlds with five gains in a row",n,"of",len(X))
