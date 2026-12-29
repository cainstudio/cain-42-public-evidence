"""First half of the exam: the stages. Unit = one world (3 rovers, 8 missions each). 99.64% intervals (14 verdicts: at most 5% chance of one false one), paired by world."""
import sys,collections,math
F="score ok hazard falsefin abort timeout steps n mapA mapF mapFix brierF brierFix m llL llN llP llO ma llLa llNa llPa permits refused unpermitted liar early late cpu".split()
Z=2.91
R=collections.defaultdict(dict)
for f in sys.argv[1:]:
    for l in open(f):
        a=l.split()
        if len(a)==3+len(F): R[a[0],int(a[2])][int(a[1])]=dict(zip(F,map(float,a[3:])))
def ci(x):
    n=len(x);m=sum(x)/n;s=math.sqrt(sum((v-m)**2 for v in x)/(n-1)/n);return m,m-Z*s,m+Z*s,n
def diff(a,b,fam,key="score",keep=lambda w:True):
    A,B=R[a,fam],R[b,fam];return ci([A[i][key]-B[i][key] for i in A if i in B and keep(A[i])])
def within(a,fam,x,y,d):
    return ci([(w[x]-w[y])/w[d] for w in R[a,fam].values() if w[d]>0])
def show(name,r,down=False):
    m,lo,hi,n=r
    if down: good,bad=hi<0,lo>0
    else: good,bad=lo>0,hi<0
    print(f"{name:88} {m:+.4f} ({lo:+.4f} to {hi:+.4f}) n {n:5} {'SUPPORTED' if good else 'CONTRADICTED' if bad else 'NOT SHOWN'}")
liar=lambda w:w["liar"]>=0
for fam,t in((0,"KNOWN KIND OF WORLD"),(1,"OTHER KIND OF WORLD")):
    print("\n"+t)
    show("A1 position right: belief that learns which sensor to trust, minus fixed trust",within("G3",fam,"mapF","mapFix","n"))
    show("A2 surprise at outcomes: learned per ground, minus learned without ground (less = better)",within("G3",fam,"llL","llP","m"),True)
    show("A3 mission score: closed loop (stage 3) minus open plan (stage 2)",diff("G3","G2",fam))
    show("A4 mission score: closed loop with learning minus closed loop without",diff("G3","G3-nolearn",fam))
    show("A5 mission score: three that share (stage 4) minus three alone (stage 3)",diff("G4","G3",fam))
    show("A6 mission score: sharing minus ONE rover with all 24 missions",diff("G4","single24",fam))
    show("A7 one member reports falsely: checks who said it minus believes all",diff("G4","G4-naive",fam,keep=liar))
    print("  shown beside, no planned test:")
    show("  surprise: learned minus a fixed guess",within("G3",fam,"llL","llN","m"),True);show("  the same after the rules changed",within("G3",fam,"llLa","llNa","ma"),True)
    show("  position right: belief minus last reading",within("G3",fam,"mapF","mapA","n"));show("  stage 1 minus stage 0",diff("G1","G0",fam));show("  stage 2 minus stage 1",diff("G2","G1",fam))
    for p in("nofilter","notrust","nolearn","noreplan"): show(f"  stage 4 minus stage 4 without: {p[2:]}",diff("G4","G4-"+p,fam))
    show("  no liar: checks who said it minus believes all",diff("G4","G4-naive",fam,keep=lambda w:w["liar"]<0))
    show("  forbidden cells entered: stage 4 minus stage 3 (less = better)",diff("G4","G3",fam,"hazard"),True)
    for n in("G0","G1","G2","G3","G4","G3-nolearn","G4-naive","single24","told-rules","told-all"):
        r=R[n,fam].values();q=len(r);m=lambda k:sum(w[k] for w in r)/q
        print(f"  {n:11} score {m('score'):+.3f} | goal {m('ok'):.3f} forbidden {m('hazard'):.3f} wrong finish {m('falsefin'):.3f} asks {m('abort'):.3f} time over {m('timeout'):.3f} | first quarter {m('early'):+.3f} last {m('late'):+.3f} | cpu {1000*m('cpu'):.1f} ms")
a=[w for r in R.values() for w in r.values()]
print("\nmoves with permit %d, requests refused %d, moves without a valid permit %d"%tuple(sum(w[k] for w in a) for k in("permits","refused","unpermitted")))
