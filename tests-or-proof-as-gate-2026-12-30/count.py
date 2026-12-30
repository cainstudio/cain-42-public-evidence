"""count.py FOLDER: the planned numbers from the raw rows"""
import json, sys
from math import comb, exp, lgamma, pi, sqrt
from pathlib import Path
d = Path(sys.argv[1]); R = {}; W = {}
for l in open(d / "lines.jsonl"): r = json.loads(l); assert (r["task"], r["arm"]) not in R; R[r["task"], r["arm"]] = r
for f in sorted(d.glob("truth_*.jsonl")):
    for l in open(f):
        r = json.loads(l)
        for a in r["arms"]: assert R[r["task"], a]["rows"][-1]["prog"] == r["prog"]; W[r["task"], a] = r["wrong"][0]
T = sorted({t for t, _ in R}); A = list(dict.fromkeys(a for _, a in R)); C = ["random", "edges", "million", "learn", "corner", "once"]
assert len(R) == len(T) * len(A) and all((t, a) in W for t in T for a in C)
def q(p, n):
    c = exp(lgamma((n + 1) / 2) - lgamma(n / 2)) / sqrt(n * pi); g = lambda x: c * (1 + x * x / n) ** (-(n + 1) / 2); lo, hi = 0., 20.
    for _ in range(45):
        m = (lo + hi) / 2; h = m / 1000; s = .5 + h / 3 * (g(0) + g(m) + sum((4 if i % 2 else 2) * g(i * h) for i in range(1, 1000))); lo, hi = (m, hi) if s < p else (lo, m)
    return lo
def ci(x, lev): m = sum(x) / len(x); s = sqrt(sum((v - m) ** 2 for v in x) / (len(x) - 1) / len(x)); h = q((1 + lev) / 2, len(x) - 1) * s; return f"{m:+.2f} ({m-h:+.2f} to {m+h:+.2f})", m - h, m + h
raw = lambda t, a, g: 100 * (1 - R[t, a]["rows"][min(g, len(R[t, a]["rows"])) - 1]["n"] / R[t, a]["start"]); sc = lambda t, a: 0. if W.get((t, a)) else raw(t, a, 5)
bad = [(t, a) for t in T for a in ("learn", "corner", "once") if W[t, a]]; print("proven programs found wrong by trying all inputs:", bad or "none", "of", 3 * len(T))
print(f"{len(T)} tasks, start length {min(r['start'] for r in R.values())} to {max(r['start'] for r in R.values())}")
for a in A:
    n = lambda k: sum(R[t, a]["rows"][-1][k] for t in T); w = [W[t, a] for t in T if W.get((t, a))]
    print(f"  {a:11} shorter %, generations 1-5", *[f"{sum(raw(t, a, g) for t in T) / len(T):5.1f}" for g in range(1, 6)], f"| score {sum(sc(t, a) for t in T) / len(T):5.1f} | wrong {len(w) if a in C else 'not checked'} | second checks {n('gate')}, refused {n('refuted')}, unknown {n('unknown')}, {n('gate_s'):.0f} s")
    if w: print("              number of wrong inputs, sorted:", sorted(w))
L = 1 - .05 / 8; v = lambda lo, hi: "SUPPORTED" if lo > 0 else "CONTRADICTED" if hi < 0 else "NOT SHOWN"
for i, a in ((1, "edges"), (2, "million")):
    x = sum(bool(W[t, a]) and not W[t, "corner"] for t in T); y = sum(bool(W[t, "corner"]) and not W[t, a] for t in T); p = min(1, 2 * sum(comb(x + y, k) for k in range(max(x, y), x + y + 1)) / 2 ** (x + y)) if x + y else 1
    print(f"test {i}: wrong end results, {a} {sum(bool(W[t, a]) for t in T)} against corner {sum(bool(W[t, 'corner']) for t in T)} of {len(T)}, p {p:.2g}", "SUPPORTED" if p < .05 / 8 and x > y else "NOT SHOWN")
for i, a, b in ((3, "corner", "million"), (4, "learn", "proof"), (5, "learn", "forget")): s, lo, hi = ci([sc(t, a) - sc(t, b) for t in T], L); print(f"test {i}: score, {a} - {b} {s}", v(lo, hi))
av = lambda t, a: sum(raw(t, a, g) for g in range(1, 6)) / 5; s, lo, hi = ci([av(t, "given") - av(t, "mixed") for t in T], L); print("test 6: score averaged over generations, given - mixed", s, v(lo, hi))
s, lo, hi = ci([sc(t, "learn") - sc(t, "once") for t in T], L); print("test 7: score, learn - once", s, v(lo, hi))
s, lo, hi = ci([sc(t, "corner") - raw(t, "cornerproof", 5) for t in T], L); print("test 8: score, corner - cornerproof", s, v(lo, hi))
print("described, 95%"); de = lambda n, x: print(" ", n, ci(x, .95)[0])
de("interaction (corner - cornerproof) - (learn - proof)", [raw(t, "corner", 5) - raw(t, "cornerproof", 5) - raw(t, "learn", 5) + raw(t, "proof", 5) for t in T])
de("given - corner, averaged over generations", [av(t, "given") - av(t, "corner") for t in T]); de("given - mixed at generation 5", [raw(t, "given", 5) - raw(t, "mixed", 5) for t in T]); de("corner - learn", [sc(t, "corner") - sc(t, "learn") for t in T])
