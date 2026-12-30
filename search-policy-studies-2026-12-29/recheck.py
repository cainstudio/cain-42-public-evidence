"""Calculates every number of README.md again from results/rows.jsonl. Python 3.8+, nothing else. python3 -I recheck.py [ROWS]"""
import io, sys
COMPARE, SHOWN = len(sys.argv) == 1, sys.stdout
if COMPARE: sys.stdout = io.StringIO()        # keep the output, to compare it at the end
import json, math, statistics as St, sys
from pathlib import Path
R = [json.loads(l) for l in Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent / "results/rows.jsonl").read_text().splitlines()]
def show(x, q=.95):          # mean and Student t interval
    k = len(x) - 1; c = math.exp(math.lgamma((k + 1) / 2) - math.lgamma(k / 2)) / (k * math.pi) ** .5; lo, hi = 0, 50
    def cdf(t): h = t / 2000; return .5 + h / 3 * sum((1 if i in (0, 2000) else 4 if i % 2 else 2) * c * (1 + (i * h) ** 2 / k) ** (-(k + 1) / 2) for i in range(2001))
    for _ in range(40): mid = (lo + hi) / 2; lo, hi = (mid, hi) if cdf(mid) < (1 + q) / 2 else (lo, mid)
    m, s = St.fmean(x), St.stdev(x) / len(x) ** .5; return "%+.3f (%+.3f to %+.3f)" % (m, m - lo * s, m + lo * s)
of = lambda s: [r for r in R if r["study"] == s]
F = of("fusion"); A = sorted({r["arm"] for r in F}); assert len(F) == 280 and len({r["compute"] for r in F}) == 1; g = {a: [(r["same_family"] + 3 * r["other_three"]) / 4 for r in sorted((r for r in F if r["arm"] == a), key=lambda r: r["seed"])] for a in A}; assert all(len(v) == 40 for v in g.values())
print("1. Does choosing help? 280 runs, equal compute"); [print(f"  {a}: new tasks {show(g[a])}, training {St.fmean(r['training'] for r in F if r['arm'] == a):+.3f}") for a in A]
sa, la, sp, lp, bl, da, dp = (g[a] for a in ("select-all", "lineage-all", "select-population", "lineage-population", "blind-population", "diverse-all", "diverse-population")); Z = list(zip(sa, la, sp, lp, bl, da, dp))
for n, f in (("T1 population settings only", lambda z: (z[2] + z[3] - z[0] - z[1]) / 2), ("T2 archive with credit", lambda z: (z[1] + z[3] - z[0] - z[2]) / 2), ("T3 more than the sum", lambda z: z[3] - z[2] - z[1] + z[0]), ("T4 choosing - taking every change", lambda z: z[2] - z[4]), ("T5 credit alone", lambda z: (z[1] + z[3] - z[5] - z[6]) / 2), ("not planned: control - fusion", lambda z: z[4] - z[3])): print(f"  {n}: {show([f(z) for z in Z])}")
S = of("same tasks"); r = [x["gain"] for x in S if x["arm"] == "random settings"]; print(f"2. Random settings without search: {len(r)} drawn, {sum(v > 0 for v in r)} better than the start")
for a in ("random settings", "blind-population", "lineage-population", "select-population"): print(f"  {a}: {show([x['gain'] for x in S if x['arm'] == a])}")
c = next(x["gain"] for x in S if x["arm"] == "cycle 1"); print(f"  cycle 1: {c:+.3f}, random settings above it: {St.fmean(v > c for v in r):.0%}")
G = of("generations"); assert len({x["compute"] for x in G}) == 1; e = {a: [x["gain"][-1] for x in sorted((x for x in G if x["arm"] == a), key=lambda x: x["chain"])] for a in {x["arm"] for x in G}}; print("3. Four generations, 12 chains, exploratory"); [print(f"  {a}: {show(v)}") for a, v in sorted(e.items())]
print("  inheriting - one long run on as many tasks:", show([a - b for a, b in zip(e["raw"], e["flat, more tasks"])]))
print("4. Packing, second program, new streams"); P = of("packing check"); t = lambda k: [St.fmean(x[k] for x in P if x["task"] == i) for i in range(30)]; [print(f"  {k} - sum of squares: {show([a - b for a, b in zip(t(k), t('sum of squares'))])}") for k in ("sees bins", "from sum of squares")]
print("5. Packing by length of the stream, points of waste gained by the formulas (below 0: they lose)"); Q = of("packing length")
for n in (2000, 5000):
    for w in ("weibull", "uniform"): [print(f"  {n} items, {w}, over {k}: {show([c[k] - c['sees bins'] for c in sorted((c for c in Q if c['items'] == n and c['home'] == w), key=lambda c: c['task'])])}") for k in ("sum of squares", "SS'")]
if COMPARE:
    TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
    if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "results/recheck.txt").read_text(): sys.exit("the output differs from results/recheck.txt")
