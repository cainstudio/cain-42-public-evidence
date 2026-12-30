"""Own count of cycles 2 and 3 from the raw rows, sharing no code with the maker's or the checker's program. count_c3.py EXAM2 EXAM3"""
import json, sys
from math import sqrt, lgamma, exp, pi
class t:
    @staticmethod
    def ppf(p, n):
        """Quantile of Student's t: Simpson integration of the density, then bisection."""
        c = exp(lgamma((n + 1) / 2) - lgamma(n / 2)) / sqrt(n * pi); f = lambda x: c * (1 + x * x / n) ** (-(n + 1) / 2)
        def cdf(x, k=2000): h = x / k; return .5 + h / 3 * (f(0) + f(x) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, k)))
        a, b = 0., 20.
        for _ in range(50): m = (a + b) / 2; a, b = (m, b) if cdf(m) < p else (a, m)
        return a
def load(p):
    D = {}
    for l in open(p):
        r = json.loads(l); assert r["of"] == 100 and r["world"][1]
        k = (r["arm"], r["generation"]); d = D.setdefault(r["world"][0], {}); assert k not in d; d[k] = r
    return D
def show(n, x, level):
    m = sum(x) / len(x); s = sqrt(sum((v - m) ** 2 for v in x) / (len(x) - 1) / len(x)); h = t.ppf((1 + level) / 2, len(x) - 1) * s
    print(f"{n} {m:+.2f} ({m-h:+.2f} to {m+h:+.2f}) n {len(x)}")
end = lambda d, a: next(d[k] for k in sorted(d, key=lambda k: -k[1]) if k[0] == a)
A, B = load(sys.argv[1]), load(sys.argv[2])
show("cycle 2 Q1 level 1, safe - fixed, 97.5%", [5 * (end(d, "safe")["levels"]["1"] - end(d, "fixed")["levels"]["1"]) for d in A.values()], .975)
show("cycle 2 Q2 all, safe - fixed, 97.5%", [end(d, "safe")["solved"] - end(d, "fixed")["solved"] for d in A.values()], .975)
show("cycle 2 Q3 fixed - frozen, 95%", [end(d, "fixed")["solved"] - end(d, "frozen")["solved"] for d in A.values()], .95)
for i, a in enumerate(("wiped", "long", "moresearch"), 1): show(f"cycle 3 R{i} fixed - {a}, 98.33%", [end(d, "fixed")["solved"] - end(d, a)["solved"] for d in B.values()], 1 - .05 / 3)
for n, D in (("cycle 2", A), ("cycle 3", B)):
    c = sum(all(d["fixed", g]["solved"] > (d["fixed", g - 1] if g > 1 else end(d, "frozen"))["solved"] for g in range(1, 6)) for d in D.values()); print(n, "five gains in a row, fixed:", c, "of", len(D))
