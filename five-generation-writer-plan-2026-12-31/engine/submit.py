"""Programs of one arm as plain Python, for a separate judge. python3 -B submit.py LINEAGE.json ARM TASKS.jsonl OUT.jsonl"""
import json, sys
from exam import *; from topython import source
if __name__ == "__main__":
    L = json.load(open(sys.argv[1])); s, e, m = arms(L)[sys.argv[2]][0]; tasks = [{**t, "test": [[p[0], []] for p in t["test"]]} for t in load(sys.argv[3])]; feats = {t["id"]: feature(t) for t in tasks}; r = solve(s, e, feats, tasks, BUDGET * m)
    with open(sys.argv[4], "w") as f:
        for t in tasks: x = r[t["id"]]; f.write(json.dumps({"id": t["id"], "source": source(x["tree"]) if x["tree"] else None, "program": text(x["tree"]) if x["tree"] else None}) + "\n")
