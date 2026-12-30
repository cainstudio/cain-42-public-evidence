"""lineage157.py RUN OUT : skill graph and lineage from the sealed chains (own reader). An entry 'uses' another one if a solution named as its origin contains that older entry as a building block inside the piece."""
import sys,json,collections as K; from pathlib import Path; import verify157 as V
d=Path(sys.argv[1]); g=json.loads((d/"grant.json").read_text()); seal=json.loads((d/"SEALED.json").read_text()); out={"run":g["id"],"code_sha256":g["code"],"seal":seal["all"],"approval":g["approval"],"lines":{}}; st=K.Counter(); depth=K.defaultdict(list)
for w in g["worlds"]:
    if "-donor-" in w[0]: continue
    for a in ("fixed","full"):
        n=f"{w[0]}-{'shared' if w[1] else 'none'}-{a}"; dep={}; E={}; prev={}
        for r,z in zip(map(json.loads,open(d/"chains"/f"{n}.jsonl")),map(json.loads,open(d/"solutions"/f"{n}.jsonl"))):
            now={V.H(s):s for s in r["library"]}; G=r["generation"]
            for h,s in now.items():
                if h in E: continue
                b=V.does(s); uses=set()
                for t in r["origins"][h]["tasks"]:
                    p=z["solved"][t]; hit=next(((i,j) for i in range(len(p)) for j in range(i+2,len(p)+1) if V.does(sum(p[i:j],[]))==b),None)
                    if hit: uses|={V.H(x) for x in p[hit[0]:hit[1]] if len(x)>1}
                dep[h]=1+max((dep.get(u,0) for u in uses),default=0)
                E[h]={"id":h[:16],"program":s,"born_in_generation":G,"origin_tasks":r["origins"][h]["tasks"],"uses":sorted(u[:16] for u in uses),"depth":dep[h],"gate_measured":r["solved"],"parent_row":r["parent"],"last_generation":G}; st[a,w[1],"born"]+=1; st[a,w[1],"uses older entry"]+=bool(uses)
            for h in now: E[h]["last_generation"]=G
            depth[a,w[1],G].append(max((E[h]["depth"] for h in now),default=0)); prev=now
        for e in E.values(): st[a,w[1],"handed on at least once" if e["last_generation"]>e["born_in_generation"] else "never handed on"]+=1
        out["lines"][n]=list(E.values())
json.dump(out,open(sys.argv[2],"w"),separators=(",",":"))
for k,v in sorted(st.items(),key=str): print(*k,v)
for k,v in sorted(depth.items(),key=str): print("deepest entry",*k,"mean %.2f"%(sum(v)/len(v)))
