"""Counts everything on the page again from rows.csv.gz and shares.csv. Python 3 only.  python3 -I check.py [--write]"""
import csv, gzip, sys
from pathlib import Path
H = Path(__file__).resolve().parent; mean = lambda x: sum(x) / len(x); D, N = {}, None
with gzip.open(H / "rows.csv.gz", "rt") as z:
    R = csv.reader(z); N = next(R)[5:]
    for r in R: D.setdefault(r[0], {}).setdefault(int(r[2]), []).append((int(r[1]), int(r[3]), float(r[4]), tuple(map(float, r[5:]))))
S = list(D); assert len(S) == 7 and len(N) == 7 and all(sorted(D[s]) == [0, 1, 2, 3, 4] for s in S)
def med(f): return sorted(f)[3]
def err(s, w): return mean([abs(sum(a * b for a, b in zip(w, f)) - y) for o in (2, 3, 4) for _, _, y, f in D[s][o]])   # the last three starting points only
def quant(x, q): x = sorted(x); p = q * (len(x) - 1); i = int(p); return x[i] + (p - i) * (x[min(i + 1, len(x) - 1)] - x[i])
eq = lambda *n: [(m in n) / len(n) for m in N]; W = list(csv.reader(open(H / "shares.csv")))[1:]
for r in W: assert r[1] == r[2] if r[0] == "own" else r[1] not in r[2].split(); assert abs(sum(map(float, r[3:])) - 1) < 1e-4
get = lambda k, s: [list(map(float, r[3:])) for r in W if r[0] == k and r[1] == s]
T = {"plain mean of the seven": [err(s, eq(*N)) for s in S], "median of the seven": [mean([abs(med(f) - y) for o in (2, 3, 4) for _, _, y, f in D[s][o]]) for s in S], "shares passed on from six other sets": [err(s, get("passed on", s)[0]) for s in S], "shares learned on the set itself": [err(s, get("own", s)[0]) for s in S],
     "simple: all but last value": [err(s, eq(*N[1:])) for s in S], "simple: season, trend, Theta, pooled": [err(s, eq(N[1], N[4], N[5], N[6])) for s in S], "simple: trend and pooled": [err(s, eq(N[4], N[6])) for s in S]}
out = [f"{sum(len({r[0] for r in D[s][0]}) for s in S)} series in 7 sets; scaled error at the last three starting points, mean over the sets, less is better"]
for k, v in T.items(): out.append(f"  {k}: {mean(v):.3f}")
p = T["shares passed on from six other sets"]; out.append("shares passed on, against ... (percent, minus means the shares are better)")
for k, v in T.items():
    if v is not p: d = [(a / b - 1) * 100 for a, b in zip(p, v)]; out.append(f"  {k}: {mean(d):+.1f}, better in {sum(x < 0 for x in d)} of 7 sets")
C = [[mean([(err(s, w) / T["median of the seven"][i] - 1) * 100 for w in get(f"from {k}", s)]) for i, s in enumerate(S)] for k in range(1, 7)]
out.append("learned from more and more other sets, against the median (percent): " + ", ".join(f"{k} sets {mean(c):+.1f}" for k, c in enumerate(C, 1)))
out.append(f"worst set when learning from one other set: {max(C[0]):+.1f}; six sets against one: better in {sum(a < b for a, b in zip(C[5], C[0]))} of 7; six against three: {sum(a < b for a, b in zip(C[5], C[2]))} of 7")
cov = []
for s in S:
    q = {h: quant([abs(med(f) - y) for o in (0, 1) for _, g, y, f in D[s][o] if g == h], .8) for h in {r[1] for r in D[s][0]}}; cov.append(mean([abs(med(f) - y) <= q[h] for o in (2, 3, 4) for _, h, y, f in D[s][o]]) * 100)
out.append("ranges meant to hold 80% of the outcomes held (percent): " + ", ".join(f"{s} {c:.0f}" for s, c in zip(S, cov)))
t = "\n".join(out) + "\n"; f = H / "check.txt"
if sys.argv[1:] == ["--write"]: f.write_text(t)
print(t + ("" if f.read_text() == t else "DIFFERENT from check.txt")); sys.exit(f.read_text() != t)
