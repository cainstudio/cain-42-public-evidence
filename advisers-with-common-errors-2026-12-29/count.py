"""Planned tests of W27. Unit = one world (200 questions). 99.64% intervals (14 verdicts: at most 5% chance of one false one), paired by world. Usage: count.py ROWS..."""
import sys,collections,math
R=collections.defaultdict(dict)
for f in sys.argv[1:]:
    for l in open(f):
        a=l.rstrip().split("|");R[a[1],int(a[0])][f,int(a[2])]=[float(x) for x in a[3:]]
def ci(x):
    n=len(x);m=sum(x)/n;s=math.sqrt(sum((v-m)**2 for v in x)/(n-1)/n);return m,m-2.91*s,m+2.91*s,n
def show(t,a,b,fam,k=0,down=False):
    A,B=R[a,fam],R[b,fam];m,lo,hi,n=ci([A[i][k]-B[i][k] for i in A]);g,h=(hi<0,lo>0) if down else (lo>0,hi<0)
    print(f"{t:86} {m:+.4f} ({lo:+.4f} to {hi:+.4f}) n {n} {'SUPPORTED' if g else 'CONTRADICTED' if h else 'NOT SHOWN'}")
MAIN="chooses+damped tuned"      # best usual method on development worlds, fixed at the freeze
S4="S4 common errors tuned"
for fam,t in((0,"KNOWN KIND OF WORLD"),(1,"OTHER KIND OF WORLD, settings unchanged")):
    print("\n"+t)
    show("B1 asks back and goes to the proven expert, minus best adviser so far","S1 asks back tuned","best so far tuned",fam)
    show("B2 best few advisers minus the one proven expert","same knowledge tuned","S1 asks back tuned",fam)
    show("B3 pays only for useful advice, minus best few advisers","S3 chooses tuned","same knowledge tuned",fam)
    show("B4 sees common errors, minus "+MAIN,S4,MAIN,fam)
    show("B5 sees common errors, minus textbook weighting that asks back too",S4,"S2 weighs all tuned",fam)
    show("B6 settings found by the program minus settings set by hand",S4,"S4 common errors",fam)
    show("B7 sureness and common errors, minus corrected sureness alone","S5 uses sureness tuned","corrected sureness tuned",fam)
    print("  beside, without a verdict of the plan:")
    for r in("chooses+damped tuned","corrected sureness tuned","learns untold tuned","regression tuned","S3 chooses tuned","textbook+subject tuned","best so far tuned","majority","stated sureness","random adviser","same adviser x7"): show("  sees common errors minus "+r,S4,r,fam)
    show("  sureness on top of common errors","S5 uses sureness tuned",S4,fam);show("  wrong answers given, against "+MAIN+" (less = better)",S4,MAIN,fam,2,True)
    show("  yardstick told the quality (measured on the same questions) minus common errors","told the quality",S4,fam)
print("\nmean score")
for (n,fam),r in sorted(R.items(),key=lambda x:(x[0][1],-sum(v[0] for v in x[1].values())/len(x[1]))): m=[sum(v[k] for v in r.values())/len(r) for k in range(5)]; print(f"{fam} {n:26} {m[0]:+.4f} right {m[1]:.3f} wrong {m[2]:.3f} silent {m[3]:.3f} advisers asked {m[4]:.2f}")
