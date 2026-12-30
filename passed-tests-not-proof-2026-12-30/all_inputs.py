"""python3 all_inputs.py (needs ./equal and ../five-generations-2026-12-30/verifier/own.so, see README): for every practice task solved in a run, is the found program equal to the hidden true one on ALL 65,536 inputs, or only on the 40 examples?"""
import sys,json,gzip,subprocess,threading,collections as K; from pathlib import Path
FIVE = Path(__file__).resolve().parents[1] / "five-generations-2026-12-30"; sys.dont_write_bytecode = True; sys.path.insert(0, str(FIVE / "verifier"))
gz = lambda f: [json.loads(l) for l in gzip.open(FIVE / f, "rt")]
import verify157 as V, indep as D
W={}; pairs={}; use=K.Counter(); by={}
def truth(w,t):
    """same draws as World.make, but keeps the program"""
    if tuple(w) not in W: W[tuple(w)]=V.World(*w)
    s=W[tuple(w)]; st,i=t.rsplit("-",1); i=int(i); r=V.R("task",s.id,s.sh,st,i); lv=1+i%5
    p=r.choice(s.u[lv-1])+r.choice(s.u[lv-1]) if s.sh else [r.randrange(8) for _ in range(6*2**(lv-1))]
    p.insert(r.choice((0,len(p))),r.randrange(8)); return p,r.sample(range(65536),40)
j=lambda p:",".join(map(str,p)); memo={}
for z in gz("run/solutions.jsonl.gz"):
        for t,p in z["solved"].items():
            k=(tuple(z["world"]),t)
            if k not in memo: memo[k]=truth(z["world"],t)
            q,x=memo[k]; f2=sum(p,[])
            assert D.run(f2,x)==D.run(q,x),"does not even fit the examples"
            c=(j(f2),j(q)); pairs.setdefault(c,len(pairs)); use[c]+=1; by[c]=(z["world"][1],1+int(t.rsplit("-",1)[1])%5)
L=list(pairs); N=6; P=[subprocess.Popen(["./equal"],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) for _ in range(N)]
res={}
def go(n):
    o,_=P[n].communicate("".join(f"{i} {L[i][0]} {L[i][1]}\n" for i in range(n,len(L),N)))
    for l in o.split("\n"):
        if l: i,b=l.split(); res[int(i)]=int(b)
T=[threading.Thread(target=go,args=(n,)) for n in range(N)]; [t.start() for t in T]; [t.join() for t in T]
assert len(res)==len(L); bad=[i for i in res if res[i]]
print("cycle 1 | solved practice tasks",sum(use.values()),"| different pairs",len(L),"| same text",sum(a==b for a,b in L))
print("proved equal on all 65536 inputs:",len(L)-len(bad),"pairs,",sum(use[L[i]] for i in res if not res[i]),"solutions"); print("WRONG on some input although 40 of 40 examples fit:",len(bad),"pairs,",sum(use[L[i]] for i in bad),"solutions")
for i in sorted(bad,key=lambda i:res[i])[:12]: print("  wrong on",res[i],"of 65536 | shared,level",by[L[i]],"|",L[i][0],"instead of",L[i][1][:80])
with gzip.GzipFile("pairs.jsonl.gz","wb",mtime=0) as f: f.write("".join(json.dumps(dict(found=a,true=b,solutions=use[a,b],wrong_inputs=res[i],shared=by[a,b][0],level=by[a,b][1]))+"\n" for i,(a,b) in enumerate(L)).encode())
