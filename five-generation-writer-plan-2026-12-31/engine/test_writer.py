"""The C writer against the separate Python definitions: random programs, random inputs, own functions, decomposition, split examples. python3 -B test_writer.py"""
import random, subprocess, sys, tempfile
from improver import *; from topython import function
r = random.Random(7); names = list(OPS); bad = n = refused = 0
def grow(k, d):
    if d <= 0 or r.random() < .15: return ("xs",) if k == "L" else (str(r.randint(0, 6)),) if k == "I" else ("mgt", ("xs",), (str(r.randint(0, 9)),))
    o = r.choice([x for x in names if OPS[x][1] == k]); return (o, *[grow(q, d - 1) for q in OPS[o][2]])
# 1: every building block and random deep programs, run by the C program as the only own function "f0 xs"
jobs = [grow("L", 1 + i % 4) for i in range(1500)] + [(o, *[grow(q, 1) for q in OPS[o][2]]) if OPS[o][1] == "L" else ("one", (o, *[grow(q, 1) for q in OPS[o][2]])) if OPS[o][1] == "I" else ("tol", (o, *[grow(q, 1) for q in OPS[o][2]])) for o in names for _ in range(12)]
def used(t): return sum(map(used, t[1:])) + (t[0] in OPS)
for t in jobs:
    if len(list(nodes(t))) > 38: continue
    f = function(t); xs = [[r.randint(0, 12) for _ in range(r.randint(0, 9))] for _ in range(14)]; ans = []
    for x in xs:
        try: ans.append((x, f(list(x))))
        except Exception as e:
            if type(e).__name__ != "NoAnswer": raise
    if len(ans) < 6 or len({str(b) for _, b in ans}) < 2: refused += 1; continue
    body = " ".join("$0" if w == "xs" else w for w in text(t).split()); eng = f"own f0 L>L {body}\nprice 0 f0 1\n" + "".join(f"price 0 {o} 90\n" for o in OPS)
    x = run(eng, [{"id": "t", "train": ans[:4], "test": ans[4:]}], 400, visible=4)["t"]; n += 1
    if not x["program"] or (x["program"] == "f0 xs" and not x["correct"]): bad += 1; print("DIFFERENT", text(t), x)
print(n, "programs compared,", refused, "skipped,", bad, "different")
# 2: whatever the writer returns must fit all visible examples when run by the separate definitions, and give the same answers
dev = load(HERE.parent / "data/development.jsonl"); feats = {t["id"]: feature(t) for t in dev}; exp = {}; learn(exp, solve(START, {}, feats, dev[::2], 30000)); checked = wrong = 0
for s in (START, HANDSET, {**HANDSET, "back": 3, "votes": 16}, {**START, "back": 3, "split": 1, "mine": 1, "votes": 16, "extra": 4}, {**HANDSET, "n_own": 32, "own_size": 4, "alpha": .1, "lam": .9}):
    for i, x in solve(s, exp, feats, dev, 30000).items():
        if x["tree"]:
            t = next(q for q in dev if q["id"] == i); f = function(x["tree"]); checked += 1
            def go(a):
                try: return f(list(a))
                except Exception: return None
            if not all(go(a) == b for a, b in t["train"]) or x["share"] != sum(go(a) == b for a, b in t["test"]) / len(t["test"]): wrong += 1; print("WRONG", i, text(x["tree"]), [(a, b, go(a)) for a, b in t["train"] if go(a) != b][:2])
print(checked, "answers checked,", wrong, "wrong"); sys.exit(bool(bad or wrong))
