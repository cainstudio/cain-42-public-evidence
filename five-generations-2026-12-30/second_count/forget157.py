"""forget157.py RUN : described only. Score per difficulty level and generation, and what was solved earlier and lost at the end (points of 100)."""
import sys,json; from collections import defaultdict
X=defaultdict(dict)
for r in map(json.loads,open(sys.argv[1]+"/exam.jsonl")):
    if r["world"][1]:
        for l,v in r["levels"].items(): X[r["arm"],l][r["world"][0],r["generation"]]=5*v
print("arm level | generation 1..5 | mean loss from best earlier generation to generation 5")
for a in("frozen","fixed","full","wiped","keepall","nogate"):
    for l in "12345":
        d=X[a,l]; G=sorted({g for _,g in d}); W=sorted({w for w,_ in d})
        loss="" if a=="frozen" else "%.1f"%(sum(max(0,max(d[w,g] for g in range(1,5))-d[w,5]) for w in W)/len(W))
        print(f"{a:8}{l} |",*["%5.1f"%(sum(d[w,g] for w in W)/len(W)) for g in G],"|",loss)
