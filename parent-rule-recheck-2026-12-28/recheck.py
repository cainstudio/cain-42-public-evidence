"""Second recalculation of the parent-rule comparison. Written without using its analysis functions. python recheck.py ROWS OUT.json"""
import json, sys, hashlib, statistics as st, random, math
from itertools import combinations
raw = open(sys.argv[1], "rb").read(); R = [json.loads(l) for l in raw.splitlines()]
V = {}
for r in R:
    k = (r["arm"], r["world"], r["task"]); assert k not in V, k; V[k] = 100 * r["hidden"]
arms = sorted({k[0] for k in V}); worlds = sorted({k[1] for k in V}); tasks = sorted({k[2] for k in V})
missing = [(a, w, t) for a in arms for w in worlds for t in tasks if (a, w, t) not in V]
def series(a, ws): return [st.fmean(V[a, w, t] for w in ws) for t in tasks]
def signflip(d, n=100000, seed=7):
    g = random.Random(seed); obs = abs(sum(d)); m = len(d); hit = 0
    for _ in range(n):
        b = g.getrandbits(m); s = sum(x if b >> i & 1 else -x for i, x in enumerate(d)); hit += abs(s) >= obs - 1e-12
    return (hit + 1) / (n + 1)
def wilcox(d):   # normal approximation, tie-corrected, no continuity correction
    d = [x for x in d if x]; n = len(d); o = sorted(range(n), key=lambda i: abs(d[i])); rk = [0] * n; i = 0; tie = 0
    while i < n:
        j = i
        while j + 1 < n and abs(d[o[j + 1]]) == abs(d[o[i]]): j += 1
        for k in range(i, j + 1): rk[o[k]] = (i + j) / 2 + 1
        tie += (j - i + 1) ** 3 - (j - i + 1); i = j + 1
    w = sum(r for r, x in zip(rk, d) if x > 0); mu = n * (n + 1) / 4; se = math.sqrt(n * (n + 1) * (2 * n + 1) / 24 - tie / 48)
    return math.erfc(abs(w - mu) / se / math.sqrt(2))
def sign(d):
    a, b = sum(x < 0 for x in d), sum(x > 0 for x in d); n = a + b; return min(1, 2 * sum(math.comb(n, i) for i in range(min(a, b) + 1)) / 2 ** n)
def holm(p):
    out = {}; top = 0; m = len(p)
    for i, k in enumerate(sorted(p, key=p.get)): top = max(top, min(1, (m - i) * p[k])); out[k] = top
    return out
def comp(a, b, ws):
    x, y = series(a, ws), series(b, ws); d = [p - q for p, q in zip(x, y)]; m, s = st.fmean(d), st.stdev(d); se = s / math.sqrt(len(d))
    return dict(mean=m, median=st.median(d), sd=s, se=se, t_interval_95=[m - 2.0227 * se, m + 2.0227 * se], dz=m / s, first_better=sum(v < 0 for v in d), first_worse=sum(v > 0 for v in d), p_wilcoxon=wilcox(d), p_signflip=signflip(d), p_sign=sign(d))
main = ["openevolve", "openevolve cells", "dgm", "dgm rescaled"]; C = "cain archive"; out = dict(rows_sha256=hashlib.sha256(raw).hexdigest(), rows=len(R), arms=arms, tasks=len(tasks), missing=len(missing), measured=sorted({r["measured"] for r in R}))
out["arm_stats"] = {a: dict(mean=st.fmean(series(a, worlds)), median=st.median(series(a, worlds)), sd=st.stdev(series(a, worlds)), **{w: st.fmean(series(a, [w])) for w in worlds}) for a in arms}
P = {a: comp(C, a, worlds) for a in main}
for t in ("p_wilcoxon", "p_signflip", "p_sign"):
    for a, p in holm({a: P[a][t] for a in main}).items(): P[a][t + "_holm"] = p
out["planned"] = P
out["planned_each_world_exploratory"] = {w: {a: comp(C, a, [w]) for a in main} for w in worlds}
out["baselines_exploratory"] = {f"{x} minus {y}": comp(x, y, worlds) for x, y in [(C, "greedy"), (C, "random")] + [(a, b) for a in main for b in ("random", "greedy")]}
json.dump(out, open(sys.argv[2], "w"), indent=1)
f = lambda n, c: print(f"{n:34} mean {c['mean']:+.3f} [{c['t_interval_95'][0]:+.3f},{c['t_interval_95'][1]:+.3f}] dz {c['dz']:+.2f} {c['first_better']}:{c['first_worse']} wil {c['p_wilcoxon']:.2g} flip {c['p_signflip']:.2g} sign {c['p_sign']:.2g} holm(w) {c.get('p_wilcoxon_holm', float('nan')):.2g}")
print({k: out[k] for k in ("rows_sha256", "rows", "arms", "tasks", "missing", "measured")})
for a, s in out["arm_stats"].items(): print(f"{a:18}", {k: round(v, 3) for k, v in s.items()})
for a in main: f("CAIN - " + a, P[a])
for w in worlds:
    for a in main: f(f"{w}: CAIN - {a}", out["planned_each_world_exploratory"][w][a])
for k, c in out["baselines_exploratory"].items(): f(k, c)
