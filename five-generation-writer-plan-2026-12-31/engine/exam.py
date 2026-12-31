"""Final exam: every generation, the rivals and the removals on tasks no engine has seen. Equal steps per task for every arm (except the one that says so).
    python3 -B exam.py LINEAGE.json OUT.json TASKS.jsonl [TASKS.jsonl ...]"""
import json, math, sys
from improver import *

def restore(o):
    def t(x): return tuple(t(c) if isinstance(c, list) else c for c in x)
    return {i: t(p) for i, p in o.items()}
def arms(L):
    s = [q["settings"] for q in L["states"]]; e = [restore(q["exp"]) for q in L["states"]]; five = s[5]; off = lambda **k: {**five, **k}
    out = {f"G{g}": [(s[g], e[g], 1)] for g in range(6)}
    out |= {"one long run": [(L["long"]["settings"], restore(L["long"]["exp"]), 1)], "fixed reuse": [(L["simple"]["hand"]["settings"], restore(L["simple"]["hand"]["exp"]), 1)], "fixed reuse, nothing else": [(L["simple"]["plain"]["settings"], restore(L["simple"]["plain"]["exp"]), 1)], "set by hand": [(HANDSET, e[5], 1)], "G0, 5 times the steps": [(s[0], {}, 5)],
            "G1 settings, G5 experience": [(s[1], e[5], 1)], "G5 settings, first experience": [(five, e[1], 1)], "G5 settings, no experience": [(five, {}, 1)],
            "G5 without decomposition": [(off(back=0, split=0, mine=0), e[5], 1)], "G5 without own functions": [(off(n_own=0), e[5], 1)], "G5 with random own functions": [(off(random_own=1), e[5], 1)], "G5 without learned prices": [(off(alpha=0), e[5], 1)], "G5 without own tests": [(off(votes=1), e[5], 1)], "G5 without task features": [(off(lam=0), e[5], 1)], "G5 without second engine": [(off(port=0), e[5], 1)]}
    for name, kids in L["made"].items(): out["made by " + name] = [(k, restore(L["made_exp"]), 1) for k in kids]
    return out
def confidence(L):
    """How sure may the engine be of a program? Learned on practice only: share correct among its own fitting programs, by steps needed and by size."""
    dev = load(HERE.parent / "data/development.jsonl"); q = L["states"][5]; exp = restore(q["exp"]); feats = L["feats"]; half = [dev[::2], dev[1::2]]; table = {}
    for h in (0, 1):
        ids = {t["id"] for t in half[h]}; r = solve(q["settings"], {i: p for i, p in exp.items() if i not in ids}, feats, half[h], BUDGET)
        for x in r.values():
            if x["program"]: c = table.setdefault(cell(x), [0, 0]); c[0] += 1; c[1] += x["correct"]
    n, k = (sum(c[i] for c in table.values()) for i in (0, 1)); base = (k + 1) / (n + 2); return base, {c: (v[1] + 3 * base) / (v[0] + 3) for c, v in table.items()}
def cell(x): return f"{min(3, int(math.log10(max(1, x['steps']))) - 2)}/{min(2, size(x['tree']) // 4)}"

if __name__ == "__main__":
    L = json.load(open(sys.argv[1])); out = {"lineage": L["lineage"], "sets": {}}; base, table = confidence(L)
    for path in sys.argv[3:]:
        tasks = load(path); feats = {t["id"]: feature(t) for t in tasks}; res = {}
        for name, engines in arms(L).items():
            res[name] = [{i: [int(x["correct"]), int(bool(x["program"])), x["steps"], text(x["tree"]) if x["tree"] else None] for i, x in solve(s, e, feats, tasks, BUDGET * m).items()} for s, e, m in engines]
            if name == "G5": sure = {i: table.get(cell(x), base) for i, x in solve(*engines[0][:2], feats, tasks, BUDGET).items() if x["program"]}
        out["sets"][path.split("/")[-1].split(".")[0]] = {"arms": res, "confidence of G5": sure, "confidence without looking": base}
    json.dump(out, open(sys.argv[2], "w"))
    for k, v in out["sets"].items(): print(L["lineage"], k, {n: round(sum(sum(x[0] for x in r.values()) for r in rs) / len(rs), 1) for n, rs in v["arms"].items()}, flush=True)
