"""Planned tests of W21 (a). Unit = one world of 160 jobs. 99.58% intervals (12 verdicts: at most 5% chance of one false one). Usage: count.py ROWS..."""
import sys,collections,math
Z=2.87;K=dict(value=0,late=1,flow=2,busy=3,waste=4,done=5,stops=6,crash=7,cpu=8,surprise=9,holds=10)
R=collections.defaultdict(dict)
for f in sys.argv[1:]:
    for l in open(f): a=l.rstrip().split("|");R[a[1],int(a[0])][int(a[2])]=[float(x) for x in a[3:]]
def ci(x): n=len(x);m=sum(x)/n;s=math.sqrt(sum((v-m)**2 for v in x)/(n-1)/n);return m,m-Z*s,m+Z*s,n
def show(t,a,b,fam,k="value",down=False):
    A,B=R[a,fam],R[b,fam];m,lo,hi,n=ci([A[i][K[k]]-B[i][K[k]] for i in A]);g,h=(hi<0,lo>0) if down else (lo>0,hi<0)
    print(f"{t:88} {m:+.4f} ({lo:+.4f} to {hi:+.4f}) n {n} {'SUPPORTED' if g else 'CONTRADICTED' if h else 'NOT SHOWN'}")
for fam,t in((0,"KNOWN KIND"),(1,"OTHER KIND, settings unchanged")):
    print("\n"+t+": share of value delivered in time")
    show("C1 learned times minus times as the sender says them","textbook ATC learned","textbook ATC as said",fam)
    show("C2 also learns how fast each machine is","S2 learns machines too","textbook ATC learned",fam)
    show("C3 weighs the chance to be in time, minus the textbook rule","S3 weighs the chance","S2 learns machines too",fam)
    show("C4 keeps the big machine free for big jobs","S4 keeps big machine free","S3 weighs the chance",fam)
    show("C5 may swap a running job for a better one, minus the same rule without","ATC, switches jobs","S2 learns machines too",fam)
    show("C6 the elaborate way (chance, big machine, swaps) minus the textbook rule with swaps","S5 stops the hopeless","ATC, all of it",fam)
    print("  beside, without a verdict of the plan:")
    show("  learner that uses stopped jobs minus one that sees finished jobs only: value","textbook ATC learned","ATC, finished only",fam);show("  the same with swaps","ATC, all of it","all of it, finished only",fam)
    show("  the same: how often the 80% range holds, all started jobs","ATC, all of it","all of it, finished only",fam,"holds")
    show("  share of machine time wasted: with swaps minus without (less = better)","ATC, switches jobs","S2 learns machines too",fam,"waste",True)
    show("  processor time, seconds (the simulation is in both): elaborate minus textbook with swaps (less = better)","S5 stops the hopeless","ATC, all of it",fam,"cpu",True)
    show("  processor time, seconds: textbook with swaps minus first come (less = better)","ATC, all of it","first come, stops late",fam,"cpu",True)
    show("  full knowledge minus textbook with swaps","full plan","ATC, all of it",fam)
    for n in [k[0] for k in R if k[1]==fam]: m=[sum(v[i] for v in R[n,fam].values())/len(R[n,fam]) for i in range(11)]; print(f"  {n:30} value {m[0]:.3f} wasted {m[4]:.2f} machine time {m[3]:.0f} time to finish {m[2]:.1f} whole run {1000*m[8]:.2f} ms 80% range holds {m[10]:.2f}")
