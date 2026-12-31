"""The same questions in the same order as 389 people got them (Rule et al. 2024, OSF GQ2HJ, MIT licence): 11 trials one after another, each answered before the solution is shown.
Only tasks of our hidden and delayed parts. python3 -B humans.py LINEAGE.json OUT.json"""
import collections, csv, json, statistics, sys
from exam import *
D = HERE.parent / "data"
if __name__ == "__main__":
    L = json.load(open(sys.argv[1])); ours = {t["id"] for p in ("hidden", "delayed") for t in load(D / f"{p}.jsonl")}; people = collections.defaultdict(list); seen = collections.defaultdict(dict)
    for x in csv.DictReader(open(D / "osf_predictions.csv")):
        if x["id"] in ours: people[x["id"], int(x["block_trial"])].append(int(x["accuracy"]))
    for x in csv.DictReader(open(D / "osf_stimuli.csv")):
        if x["id"] in ours: seen[x["id"], x["order"]][int(x["trial"])] = [json.loads(x["input"]), json.loads(x["output"])]
    ids = sorted({i for i, _ in people} & {i for i, _ in seen}); tasks = []
    for (i, o), q in seen.items():
        if i in ids and len(q) == 11: tasks += [{"id": f"{i}/{o}/{n}", "train": [q[k] for k in range(1, n)], "test": [q[n]]} for n in range(2, 12)]
    out = {"tasks": ids, "people": {f"{i}/{n}": [statistics.fmean(v), len(v)] for (i, n), v in people.items() if i in ids}, "arms": {}}
    for name in ("G0", "G5"):
        s, e, _ = arms(L)[name][0]; r = {}
        for n in range(2, 12): part = [t for t in tasks if t["id"].endswith(f"/{n}")]; r |= solve(s, e, {t["id"]: feature(t) for t in part}, part, BUDGET)
        got = collections.defaultdict(list)
        for k, x in r.items(): i, o, n = k.split("/"); got[f"{i}/{n}"].append(int(x["correct"]))
        for (i, o), q in seen.items():
            if i in ids and 1 in q: got[f"{i}/1"].append(int(q[1][0] == q[1][1]))        # first trial, nothing seen yet: repeats the input
        out["arms"][name] = {k: statistics.fmean(v) for k, v in got.items()}
    json.dump(out, open(sys.argv[2], "w"))
