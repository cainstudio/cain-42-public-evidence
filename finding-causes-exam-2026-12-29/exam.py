"""The planned tests of PLAN.md. python3 -I exam.py FOLDER. Below 0 = the first is better. 99.5% intervals over worlds; ten tests, together about 95%."""
import math, random, sys; from collections import defaultdict; from pathlib import Path
D = defaultdict(dict)
for f in sorted(Path(sys.argv[1]).glob("*.tsv")):
    for l in open(f): m, s, a, k, q, v = l.rstrip("\n").split("\t"); assert int(s) not in D[m, q, int(k), a], "row twice"; D[m, q, int(k), a][int(s)] = float(v)
if ("rule", "area", 15, "learned rule") in D: D["discover", "area", 15, "learned rule"] = D["rule", "area", 15, "learned rule"]
def ci(x):
    n = len(x); m = sum(x) / n; z = 2.807; z += (z ** 3 + z) / 4 / (n - 1) + (5 * z ** 5 + 16 * z ** 3 + 3 * z) / 96 / (n - 1) ** 2; w = z * (sum((a - m) ** 2 for a in x) / (n - 1) / n) ** .5; return m, m - w, m + w, n
def cmp(m, q, k, a, b, qb=None):
    A, B = D[m, q, k, a], D[m, qb or q, k, b]; assert set(A) == set(B) and A, (m, q, a, b); return ci([A[s] - B[s] for s in sorted(A)])
def grow(a, g0, g1): # change from generation g0 to g1, minus the same change without inheritance
    f = lambda g, x: D["inherit", "edge error", g, x]; return ci([f(g1, a)[s] - f(g0, a)[s] - f(g1, "no inheritance")[s] + f(g0, "no inheritance")[s] for s in sorted(f(g1, a))])
def binom(k, n): # exact one-sided upper limit, 99.5%
    k, n, lo, hi = int(k), int(n), 0., 1.
    for _ in range(50): p = (lo + hi) / 2; lo, hi = (p, hi) if sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1)) > .005 else (lo, p)
    return hi
def share(m, a): # false share among confirmed claims; upper limit by drawing whole worlds again
    C, F = D[m, "guarded claims", 15, a], D[m, "guarded false claims", 15, a]; S = sorted(C); r = random.Random(1); v = []
    for _ in range(4000): T = r.choices(S, k=len(S)); c = sum(C[s] for s in T); v.append(sum(F[s] for s in T) / c if c else 1)
    n = max(1, sum(C.values())); return sum(F.values()) / n, max(sorted(v)[int(.995 * len(v))], binom(sum(F.values()), n)), n # the higher of two limits
def line(n, t, r, lim=0.): m, lo, hi, k = r; print(f"{n:4}{t:74}{m:+.4f} ({lo:+.4f} to {hi:+.4f}) n={k}  {'SUPPORTED' if hi < lim else 'CONTRADICTED' if lo > lim else 'not shown'}")
line("C1", "information rule finds arrows sooner than chance", cmp("discover", "area", 15, "information", "chance"))
line("C2", "information rule sooner than a fixed order", cmp("discover", "area", 15, "information", "fixed order"))
line("C3", "learned rule sooner than the information rule (second order)", cmp("discover", "area", 15, "learned rule", "information")) if ("discover", "area", 15, "learned rule") in D else print("C3  learned rule: no rows")
s, u, n = share("hidden", "chance"); print(f"C4  hidden cause: confirmed claims false in {100 * s:.1f}% of {n:.0f}, upper limit {100 * u:.1f}%  {'SUPPORTED' if u < .05 else 'not shown'} (limit 5%)")
line("C5", "what-if: the right noise rule beats the wrong one", cmp("counter", "error, noise stays", 30, "same-noise model", "new-noise model"))
line("C6", "ONE other mechanism changed: causes beat all correlations", cmp("shift", "one other changed", 30, "causes only", "all correlations"))
line("C7", "one variable held, 8 steps ahead: step model beats the told average", cmp("time", "error, one variable held", 8, "step model", "average, told"))
line("C8", "generation 5: inherited arrows beat inheriting only their rate", cmp("inherit", "edge error", 5, "inherits", "inherits only the rate"))
line("C9", "false inheritance with doubt costs less than 0.02", cmp("inherit", "edge error", 5, "strangers, with doubt", "no inheritance"), .02)
line("C10", "more data still helps, generation 2 to 5 (NOT better learning)", grow("inherits", 2, 5))
print("shown beside them, no tests:")
line("", "information rule against 'most unsure'", cmp("discover", "area", 15, "information", "most unsure"))
line("", "what-if: right noise rule against 'nothing changes' (easy)", cmp("counter", "error, noise stays", 30, "same-noise model", "nothing changes"))
line("", "wrong noise rule, when the noise is new", cmp("counter", "error, noise is new", 30, "same-noise model", "new-noise model"))
for e in ("nothing changed", "others changed", "target changed", "all changed"): line("", e + ": causes against all correlations", cmp("shift", e, 30, "causes only", "all correlations"))
for e in ("one other changed", "others changed"): line("", e + ": causes against the average", cmp("shift", e, 30, "causes only", "base rate"))
line("", "held, 8 steps: step model against the told whole state", cmp("time", "error, one variable held", 8, "step model", "whole state, told"))
line("", "left alone, 8 steps: step model against the average", cmp("time", "error, left alone", 8, "step model", "average"))
line("", "false inheritance without doubt against none", cmp("inherit", "edge error", 5, "inherits from strangers", "no inheritance"))
