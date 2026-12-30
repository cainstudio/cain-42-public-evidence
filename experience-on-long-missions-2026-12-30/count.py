"""count.py ROWS: the planned numbers from the raw rows (needs scipy)"""
import json, statistics as st, sys
from math import sqrt
from scipy.stats import t as T
R = {}
for l in open(sys.argv[1]): r = json.loads(l); k = (r["world"], r["arm"], r["gen"]); assert k not in R; R[k] = r
W = sorted({k[0] for k in R}); A = list(dict.fromkeys(k[1] for k in R)); LEARN = ("inherit", "wiped", "lump", "foreign")
assert len(R) == len(W) * (5 * len(LEARN) + len(A) - len(LEARN))
def ci(x, a): m = st.mean(x); h = T.ppf(1 - a / 2, len(x) - 1) * st.stdev(x) / sqrt(len(x)); return m, m - h, m + h
f = lambda a, g, k: [R[w, a, g][k] for w in W]; d = lambda a, b, k, g=5, h=5: [x - y for x, y in zip(f(a, g, k), f(b, h, k))]; s = lambda c: "%+.2f (%+.2f to %+.2f)" % c
print(len(W), "worlds; means at generation 5"); print(f"{'way':9}{'score':>8}{'finished':>10}{'asks':>8}{'twice':>8}{'time':>7}{'error':>9}{'late share of repeats':>24}")
for a in A:
    e = st.mean(f(a, 5, "error")) if "error" in R[W[0], a, 5] else None; n, b = sum(f(a, 5, "rep")), sum(f(a, 5, "bad"))
    print(f"{a:9}" + "".join(f"{st.mean(f(a, 5, k)):{w}.2f}" for k, w in (("score", 8), ("ok", 10), ("asks", 8), ("twice", 8), ("time", 7))) + (f"{e:9.4f}" if e is not None else " " * 9) + f"{b:>8} of {n} = {100 * b / max(n, 1):.2f}%")
print("score by generation", {a: [round(st.mean(f(a, g, "score")), 1) for g in range(1, 6)] for a in LEARN}); print("error by generation", {a: [round(st.mean(f(a, g, "error")), 4) for g in range(1, 6)] for a in LEARN})
v = lambda c, m=0: "SUPPORTED" if c[1] > m else "CONTRADICTED" if c[2] < 0 else "NOT SHOWN"
L = .05 / 6
for q, x in (("Q1 inherit - wiped", d("inherit", "wiped", "score")), ("Q2 inherit - average", d("inherit", "average", "score")), ("Q3 inherit - fixed", d("inherit", "fixed", "score")), ("Q4 inherit - lump", d("inherit", "lump", "score")), ("Q5 average - foreign", d("average", "foreign", "score")), ("Q6 error x 100: average - inherit", [100 * y for y in d("average", "inherit", "error")])):
    c = ci(x, L); print(q, s(c), v(c))
print("described, 95%:")
for a, b in (("know", "inherit"), ("know", "average")): print(" ", a, "-", b, s(ci(d(a, b, "score"), .05)))
print("  inherit, generation 5 - 1", s(ci(d("inherit", "inherit", "score", 5, 1), .05)))
for b in ("wiped", "average", "fixed", "lump"): print(f"  inherit - {b:8} asks", s(ci(d("inherit", b, "asks"), .05)), "| twice", s(ci(d("inherit", b, "twice"), .05)))
for H in (2, 20): print(f"  if a doubled action costs {H}: inherit - ", {b: s(ci([(R[w, "inherit", 5]["ok"] - H * R[w, "inherit", 5]["twice"]) - (R[w, b, 5]["ok"] - H * R[w, b, 5]["twice"]) for w in W], .05)) for b in ("wiped", "average", "fixed", "lump")})
