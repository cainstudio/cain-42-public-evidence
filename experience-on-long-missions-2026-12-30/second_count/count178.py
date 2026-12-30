"""Second count of test 178 from PLAN.md and the rows only; also plays 12 worlds again with the locked programs and compares."""
import json, math, statistics as st, sys
R = [json.loads(l) for l in open("../main.jsonl")]; X = {(r["world"], r["arm"], r["gen"]): r for r in R}; W = range(300); assert len(X) == len(R) == 7200
for r in R: assert abs(r["score"] - (r["ok"] - 5 * r["twice"])) < 1e-6 or r["asks"] + r["ok"] + r["twice"] > 100 - 1e-6, r
v = lambda w, a, k, g=5: X[w, a, g][k]; sc = lambda w, a, h, g=5: v(w, a, "ok", g) - h * v(w, a, "twice", g)
print("score = ok - 5 x twice in", sum(abs(r["score"] - r["ok"] + 5 * r["twice"]) < 1e-6 for r in R), "of", len(R))
def tq(p, n):
    c = math.exp(math.lgamma((n + 1) / 2) - math.lgamma(n / 2)) / math.sqrt(n * math.pi); f = lambda x: c * (1 + x * x / n) ** (-(n + 1) / 2); a, b = 0, 20
    for _ in range(50):
        x = (a + b) / 2; s = .5 + x / 6000 * sum((1 if i in (0, 2000) else 4 if i % 2 else 2) * f(x * i / 2000) for i in range(2001)); a, b = (x, b) if s < p else (a, x)
    return a
Q, Q95 = tq(1 - .05 / 12, 299), tq(.975, 299); print("t", round(Q, 3), round(Q95, 3))
for a in ("know", "inherit", "wiped", "average", "lump", "foreign", "fixed", "ask"): print(f"{a:8}", *[f"{k} {st.mean(v(w, a, k) for w in W):6.2f}" for k in ("score", "ok", "asks", "twice")], "| harm 2:", round(st.mean(sc(w, a, 2) for w in W), 1), "harm 20:", round(st.mean(sc(w, a, 20) for w in W), 1))
def iv(n, d, q=Q): m, s = st.mean(d), st.stdev(d) / math.sqrt(len(d)); a, b = m - q * s, m + q * s; print(f"{n:28} {m:+7.2f} ({a:+.2f} to {b:+.2f})", "SUPPORTED" if a > 0 else "CONTRADICTED" if b < 0 else "NOT SHOWN")
for n, (a, b) in enumerate((("inherit", "wiped"), ("inherit", "average"), ("inherit", "fixed"), ("inherit", "lump"), ("average", "foreign")), 1): iv(f"{n} {a}-{b}", [v(w, a, "score") - v(w, b, "score") for w in W])
iv("6 error average-inherit x100", [100 * (v(w, "average", "error") - v(w, "inherit", "error")) for w in W])
print("described, 95%, sign words mean only the side of 0")
for b in ("wiped", "average", "fixed", "lump"):
    for k in ("asks", "twice"): iv(f"  {k} inherit-{b}", [v(w, "inherit", k) - v(w, b, k) for w in W], Q95)
    for h in (2, 20): iv(f"  harm {h}: inherit-{b}", [sc(w, "inherit", h) - sc(w, b, h) for w in W], Q95)
iv("  know-inherit", [v(w, "know", "score") - v(w, "inherit", "score") for w in W], Q95)
for a in ("inherit", "wiped"): print("  by generation", a, *[round(st.mean(v(w, a, "score", g) for w in W), 1) for g in range(1, 6)], "error x100", *[round(100 * st.mean(v(w, a, "error", g) for w in W), 2) for g in range(1, 6)])
