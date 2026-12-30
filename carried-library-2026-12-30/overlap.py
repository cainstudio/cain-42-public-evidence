"""python3 overlap.py : are the worlds built as planned, and had exam tasks come up before? Output: overlap.txt"""
import run as M, json; from gate import TRAIN as TR
from world import run as go
import random; X=random.Random(1).sample(range(65536),300)
def one(a):
    donor,lib,pre=a; W=M.World(donor); old=set()
    for g in range(1,6):
        old|={go(s,X) for s in [prog(W,f"train{g}",i) for i in range(TR)]}
    res={}
    for kind in("foreign","kin","same"):
        w=M.world(donor,kind,pre); tr=w.tasks("train",M.TRAIN); seen={t["does"] for t in tr}; va=M.fresh(w,"val",M.VAL,seen); ex=M.fresh(w,"exam",M.EXAM,seen|{t["does"] for t in va}|{t["does"] for g in(2,3) for t in w.tasks(f"train{g}",M.TRAIN)})
        dt={M.behaviour(s) for s in [prog(W,f"train{g}",i) for g in range(1,6) for i in range(TR)]}
        learn=seen|{t["does"] for t in va}
        s0,_=M.practice([],tr); e=M.mine(s0,[],{},M.DEFAULT,1)[0]; s1,_=M.practice(lib,tr); c=M.mine(s1,lib,{M.digest(s):0 for s in lib},dict(M.DEFAULT,cap=99),1)[0]
        new=[t for t in ex if t["does"] not in dt]
        ok=lambda L:100*sum(bool(M.Solver(L).solve(t,M.B)[0]) for t in new)/len(new)
        units_ok = kind!="kin" or all(w.units[d]==W.units[d] for d in(1,2)) and not any(w.units[d]==W.units[d] for d in(3,4,5))
        shared=sum(u in W.units[d] for d in range(1,6) for u in w.units[d])
        res[kind]=dict(n=len(ex),in_learning=sum(t["does"] in learn for t in ex),in_donor=[sum(t["does"] in dt for t in ex if t["level"]==l) for l in range(1,6)],of=[sum(t["level"]==l for t in ex) for l in range(1,6)],units_ok=units_ok,shared=shared,carry=ok(c),empty=ok(e))
    return res
def prog(W,stream,i):
    r=M.rng("task",W.seed,W.shared,stream,i); return W.program(r,i%5+1)
if __name__=="__main__":
    with M.Pool(6) as P: R=P.map(one,[(a,b,"main176") for a,b in M.donors("main")],1)
    import statistics as st
    for k in("foreign","kin","same"):
        q=[r[k]["carry"]-r[k]["empty"] for r in R]; m=st.mean(q); h=2.685*st.stdev(q)/48**.5
        print(k,"exam in learning",sum(r[k]["in_learning"] for r in R),"units ok",all(r[k]["units_ok"] for r in R),"mean units shared of 20",st.mean(r[k]["shared"] for r in R),"exam tasks also in donor's practice by depth",[sum(r[k]["in_donor"][l] for r in R) for l in range(5)],"of",[sum(r[k]["of"][l] for r in R) for l in range(5)],"| without them carry-empty %+.2f (%+.2f to %+.2f)"%(m,m-h,m+h))
