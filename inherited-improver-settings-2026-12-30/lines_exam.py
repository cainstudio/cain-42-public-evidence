"""Exam of part B: chains of the improver. Unit = one chain. Usage: lines.py FILE..."""
import sys,collections,math
R=collections.defaultdict(dict)
for f in sys.argv[1:]:
    for l in open(f):
        a=l.split()
        if len(a)<17 or a[0]!="line": continue
        R[a[2]][int(a[1]),int(a[3])]=(float(a[4]),float(a[5]),float(a[9]),float(a[11]))
def ci(x):
    n=len(x);m=sum(x)/n;s=math.sqrt(sum((v-m)**2 for v in x)/max(1,n-1)/n);return m,s
full=[i for i in sorted({i for r in R.values() for i,_ in r}) if all((i,5) in r for r in R.values())]
print("whole chains:",len(full))
for arm,r in R.items():
    print(f"{arm:16}"," ".join("%.3f"%ci([r[i,k][0] for i in full])[0] for k in range(6)),"| other kind of world"," ".join("%.3f"%ci([r[i,k][1] for i in full])[0] for k in range(6)),"| runs %.0f cpu %.1f"%(ci([r[i,5][2] for i in full])[0],ci([r[i,5][3] for i in full])[0]))
for a,b in (("generations","onelong"),("generations","random"),("generations","restart"),("selfimproving","notinherited"),("selfimproving","generations"),("handbuilt_tuned","generations")):
    for w,n in((0,"same kind"),(1,"other kind")):
        m,s=ci([R[a][i,5][w]-R[b][i,5][w] for i in full]);print(f"{a} minus {b} ({n}): {m:+.4f} ({m-2.60*s:+.4f} to {m+2.60*s:+.4f}, 98.75%) spread between chains {s*len(full)**.5:.4f}",("SUPPORTED" if m-2.60*s>0 else "CONTRADICTED" if m+2.60*s<0 else "NOT SHOWN") if w==0 else "")
