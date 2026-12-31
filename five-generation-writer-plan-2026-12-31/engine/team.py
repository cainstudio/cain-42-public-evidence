"""Teams of G5 engines at equal total steps. python3 -B team.py OUT.json TASKS.jsonl... -- LINEAGE.json..."""
import collections, itertools, json, statistics, sys
from exam import *
def answer(members, vote):
    """members: results of one task. Nobody knows which answer is right."""
    said = [x for x in members if x["answers"]]
    if not said: return False
    if not vote: return said[0]["correct"]
    n = collections.Counter(x["answers"] for x in said); return min(said, key=lambda x: (-n[x["answers"]], x["steps"]))["correct"]
def main(out, paths, files):
    L = [json.load(open(f)) for f in files]; tasks = [t for p in paths for t in load(p)]; feats = {t["id"]: feature(t) for t in tasks}; r = {}
    for k in (1, 2, 4): r[k] = [solve(*arms(q)["G5"][0][:2], feats, tasks, BUDGET // k) for q in L]
    n = len(L); liar = {t["id"]: {"answers": ";".join(lst(a) for a, _ in t["test"]), "steps": 1, "correct": all(a == b for a, b in t["test"])} for t in tasks}; res = collections.defaultdict(list)
    for i in range(n):                                              # one team per lineage: itself and the next ones in the row
        team = lambda k: [r[k][(i + j) % n] for j in range(k)]; score = lambda ms, vote=True: statistics.fmean(answer([m[t["id"]] for m in ms], vote) for t in tasks)
        res["one engine, 100,000 steps"].append(score(team(1))); res["2 engines, vote"].append(score(team(2))); res["4 engines, vote"].append(score(team(4))); res["4 engines, first answer"].append(score(team(4), False))
        res["4 copies of one engine"].append(score([r[4][i]] * 4)); res["3 engines and a liar, vote"].append(score(team(4)[:3] + [liar])); res["liar and 3 engines, first answer"].append(score([liar] + team(4)[:3], False)); res["any of the 4 right (needs a judge)"].append(statistics.fmean(any(m[t["id"]]["correct"] for m in team(4)) for t in tasks))
    fail = [{t["id"] for t in tasks if not q[t["id"]]["correct"]} for q in r[1]]; both = statistics.fmean(len(a & b) for a, b in itertools.combinations(fail, 2)) / len(tasks); alone = statistics.fmean(len(a) for a in fail) / len(tasks); d = {"teams": res, "fail alone": alone, "fail together": both, "expected if independent": alone ** 2}; json.dump(d, open(out, "w"), indent=1)
    from analyse import diff, show
    for k, v in res.items(): print(f"{k:38}{100 * statistics.fmean(v):6.1f}%", "" if k.startswith("one engine") else "against one engine " + show(diff(v, res["one engine, 100,000 steps"])))
    print(f"a member fails on {alone:.2f} of the tasks, two members on the same task {both:.2f}; independent mistakes would give {alone ** 2:.2f}")
if __name__ == "__main__": k = sys.argv.index("--"); main(sys.argv[1], sys.argv[2:k], sys.argv[k + 1:])
