"""python3 -I check.py : counts the planned and described comparisons again from main.jsonl (Python 3 only) and compares them with check.txt"""
import json,math,sys; from pathlib import Path
H=Path(__file__).resolve().parent; OUT=[]
def say(*a): OUT.append(' '.join(map(str,a)))
R=[json.loads(l) for l in open(H/'main.jsonl')]; V={}
for r in R:
    k=(r["kind"],r["arm"],r["donor"]); assert k not in V; V[k]=r
    assert 0<=r["solved"]<=100 and abs(sum(r["levels"].values())/r["of"]*100-r["solved"])<.51,r
kinds=sorted({k[0] for k in V}); arms=sorted({k[1] for k in V}); D=sorted({k[2] for k in V}); say(kinds,arms,len(D),len(V)==len(kinds)*len(arms)*len(D))
def tq(p,df):
    c=math.exp(math.lgamma((df+1)/2)-math.lgamma(df/2))/math.sqrt(df*math.pi); f=lambda x:c*(1+x*x/df)**(-(df+1)/2)
    def cdf(t,n=2000): h=t/n; return .5+h/3*(f(0)+f(t)+4*sum(f((2*i+1)*h) for i in range(n//2))+2*sum(f(2*i*h) for i in range(1,n//2)))
    a,b=0,80
    for _ in range(60): m=(a+b)/2; a,b=(m,b) if cdf(m)<p else (a,m)
    return a
def ci(d,p=.995):
    n=len(d); m=sum(d)/n; h=tq(p,n-1)*math.sqrt(sum((x-m)**2 for x in d)/(n-1)/n); return "%+.2f (%+.2f to %+.2f)"%(m,m-h,m+h)
s=lambda k,a,d:V[k,a,d]["solved"]
say("control",ci([s("same","only",d)-s("same","nothing",d) for d in D],.975))
for q,k,a,b in(("Q1","kin","carry","empty"),("Q2","foreign","carry","empty"),("Q3","foreign","drop","carry"),("Q4","foreign","choose","empty"),("Q5","kin","choose","more"),("- ","kin","drop","empty"),("- ","foreign","drop","empty"),("- ","kin","drop","carry"),("- ","same","carry","empty"),("- ","kin","choose","empty")): say(q,k,a,"-",b,ci([s(k,a,d)-s(k,b,d) for d in D]))
for k in kinds:
    say(k,{a:(round(sum(s(k,a,d) for d in D)/len(D),1),round(sum(V[k,a,d]["learn_ops"] for d in D)/len(D)/1e6,2)) for a in arms})
say("dropped tasks",sum(100-r["of"] for r in R if r["arm"]=="empty"),"worlds",sum(r["of"]<100 for r in R if r["arm"]=="empty"))
for k in("kin","foreign"): say("interaction library x learning",k,ci([s(k,"carry",d)-s(k,"only",d)-s(k,"empty",d)+s(k,"nothing",d) for d in D]))
for k in kinds: say("choose took the stored library in",k,sum(V[k,"choose",d]["pick"]=="drop" for d in D),"of",len(D))
text="\n".join(OUT)+"\n"; print(text,end="")
if "--write" in sys.argv: (H/"check.txt").write_text(text)
same=(H/"check.txt").read_text()==text; print("same as check.txt:",same); sys.exit(not same)
