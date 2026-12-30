"""Second count of Directive 157, written from PLAN.md only (maker's count.py not read). count157.py FOLDER  -> all planned tests and controls.
Unit = world; paired differences in points (0 to 100). t interval; quantile by own numerical integration, no package needed."""
import sys,json,math; from pathlib import Path; from collections import defaultdict
NT=int(sys.argv[2]) if len(sys.argv)>2 else 5
def tq(p,df):
    c=math.exp(math.lgamma((df+1)/2)-math.lgamma(df/2))/math.sqrt(df*math.pi); f=lambda x:c*(1+x*x/df)**(-(df+1)/2)
    def cdf(t,n=2000): h=t/n; return .5+h/3*(f(0)+f(t)+4*sum(f((2*i+1)*h) for i in range(n//2))+2*sum(f(2*i*h) for i in range(1,n//2)))
    a,b=0,80
    for _ in range(60): m=(a+b)/2; a,b=(m,b) if cdf(m)<p else (a,m)
    return a
def ci(d,level):
    n=len(d); m=sum(d)/n; s=math.sqrt(sum((x-m)**2 for x in d)/(n-1)/n); q=tq(1-(1-level)/2,n-1); return m,m-q*s,m+q*s
def main():
    OUT=set(sys.argv[3].split(",")) if len(sys.argv)>3 else set(); R=[r for r in (json.loads(l) for l in open(Path(sys.argv[1])/"exam.jsonl")) if r["world"][0] not in OUT]; print("left out:",OUT or "none"); X=defaultdict(dict); ops=defaultdict(list); size=defaultdict(list)
    for r in R:
        X[r["world"][1]].setdefault(r["world"][0],{})[r["arm"],r["generation"]]=100*r["solved"]/r["of"]
        if r["generation"] in(0,5): ops[r["world"][1],r["arm"]].append(r["ops_total"]); size[r["world"][1],r["arm"]].append(r["size"])
    print("worlds",len(X[True]),"shared,",len(X[False]),"none","| rows",len(R))
    D=lambda k,f:[f(w) for _,w in sorted(X[k].items())]; five=lambda a,b:(lambda w:w[a,5]-w[b,0 if b=="frozen" else 5]); s=lambda c:"%+.2f (%+.2f to %+.2f)"%c
    print("means, generation 1..5 / operations / size")
    for k in(True,False):
        for a in dict.fromkeys(r["arm"] for r in R):
            g=sorted({r["generation"] for r in R if r["arm"]==a}); print("  shared" if k else "  none  ",f"{a:10}",*["%5.1f"%(sum(D(k,lambda w:w[a,i]))/len(X[k])) for i in g],"| %.1f M | %.0f"%(sum(ops[k,a])/len(ops[k,a])/1e6,sum(size[k,a])/len(size[k,a])))
    c1=ci(D(True,five("fixed","frozen")),.95); c2=ci(D(False,five("fixed","frozen")),.95); c3=ci(D(True,five("placebo","frozen")),.95)
    print("C1 fixed-frozen, shared",s(c1),"OK" if c1[0]>10 and c1[1]>0 else "FAILED"); print("C2 fixed-frozen, none  ",s(c2),("OK" if c2[1]>=-2 and c2[2]<=2 else "FAILED")); print("C3 placebo-frozen      ",s(c3),"OK" if c3[0]<=2 else "FAILED")
    lv=1-.05/NT; print(f"planned tests, {NT} tests, intervals at {100*lv:.2f}%")
    for n,a,b in(("P1 fixed-wiped","fixed","wiped"),("P2 fixed-moresearch","fixed","moresearch"),("P3 fixed-long","fixed","long"),("P4 full-fixed","full","fixed"),("P5 given-fixed","given","fixed")):
        m,l,h=c=ci(D(True,five(a,b)),lv); v="above 0, at least 2" if l>=2 else "above 0, smaller than 2 not excluded" if l>0 else "below 0" if h<0 else "no useful difference" if l>-2 and h<2 else "not shown"
        if -2<l and h<2 and l>0: v="above 0 but no useful difference"
        print(f"  {n:20}",s(c),"|",v)
    print("described only, 95%")
    p4=lambda w:sum((w["fixed",g]-w["fixed",g-1])-(w["wiped",g]-w["frozen",0]) for g in range(2,6))/4
    print("  withdrawn measure, steps larger (cannot be positive here)",s(ci(D(True,p4),.95)))
    for a in("tuned","randset","nogate","keepall"): print(f"  {a}-fixed",s(ci(D(True,five(a,"fixed")),.95)))
    print("  interaction full-fixed-setonly+wiped",s(ci(D(True,lambda w:w["full",5]-w["fixed",5]-w["setonly",5]+w["wiped",5]),.95)))
    for a in("fixed","full"):
        L={(r["world"][0],r["generation"]):r["levels"]["1"] for r in R if r["world"][1] and r["arm"]==a}; W=X[True]
        print(f"  {a}: worlds whose depth-1 score fell at least once",sum(any(L[w,g]<L[w,g-1] for g in range(2,6)) for w in W),"| depth-1 score of 20, per generation",*["%.1f"%(sum(L[w,g] for w in W)/len(W)) for g in range(1,6)])
        print(f"  {a}: gain per step",*["%+.1f"%(sum(D(True,lambda w:w[a,g]-(w[a,g-1] if g>1 else w["frozen",0])))/len(X[True])) for g in range(1,6)],"| worlds with five gains in a row",sum(all(w[a,g]>(w[a,g-1] if g>1 else w["frozen",0]) for g in range(1,6)) for w in X[True].values()),"of",len(X[True]))
main()
