"""Checks after the planned test (not planned beforehand): second program, one world left out, always accept."""
import json, glob, math, statistics as St
C = json.load(open("learn_cells.json")); L = "value of information, learning"; N = {"not learning": "value of information, not learning", "limits": "two limits, tuned", "never": "never change"}
W = list(dict.fromkeys(k.split("|")[0] for k in C)); ci = lambda x: f"{St.mean(x):+.4f} (standard error {St.stdev(x)/math.sqrt(len(x)):.4f}), better in {sum(v>0 for v in x)} of {len(x)}"
S2 = {d["world"]: d["seeds"] for d in map(lambda f: json.load(open(f)), sorted(glob.glob("second_learn_[0-5].json")))}
print("Second program, own exams, six worlds:")
for o in ("not learning", "limits", "never"): print("  learning -", o, ci([St.mean(S2[w][s]["learning"] - S2[w][s][o] for w in W) for s in S2[W[0]]]))
for w in W: print(f"  {w:12s}", " ".join(f"{r} {St.mean(v[r] for v in S2[w].values()):+.4f}" for r in ("learning", "not learning", "limits")))
print("First program, one world left out:")
for r, o in N.items():
    for out in W: d = [St.mean(C[f"{w}|{L}"][i] - C[f"{w}|{o}"][i] for w in W if w != out) for i in range(24)]; print(f"  without {out:12s} learning - {r}: {ci(d)}")
print("Always accept (no exam) against learning:"); A = {}
D = {s: [d for d in json.load(open(f"new/{s}.json"))["d"] if any(d)] for s in range(9101, 9125)}
for w, g in zip(W, (0, 0, 0, 0, -.15, .15)): A[w] = [St.mean(St.mean(d) for d in v) + g for v in D.values()]; print(f"  {w:12s} always accept {St.mean(A[w]):+.4f}; learning - always accept {ci([a - b for a, b in zip(C[f'{w}|{L}'], A[w])])}")
print("  all six:", ci([St.mean(C[f"{w}|{L}"][i] - A[w][i] for w in W) for i in range(24)]))
print("candidates per seed:", sorted(map(len, D.values())))
