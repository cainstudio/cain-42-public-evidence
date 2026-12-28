"""python analyse.py OUT      the planned analysis, nothing else"""
import json, statistics as st, sys
from pathlib import Path
from scipy import stats
rows = [json.loads(l) for l in open(Path(sys.argv[1]) / "rows.jsonl")]; v = {}
for x in rows: v.setdefault((x["world"], x["name"]), {})[x["seed"]] = x["hidden"]
def compare(w, new, old):
    a, b = v[w, new], v[w, old]; d = [b[s] - a[s] for s in sorted(a)]; m, se = st.mean(d), st.stdev(d) / len(d) ** .5; q = stats.t.ppf(.975, len(d) - 1)
    return {"world": w, "new": new, "old": old, "gain": m, "low": m - q * se, "high": m + q * se, "p": float(2 * stats.t.sf(abs(m / se), len(d) - 1)) if se else 1.0, "wins": sum(x > 0 for x in d), "losses": sum(x < 0 for x in d), "pairs": len(d)}
A, F = "archive", "archive, final improver"
main = {"H1 archive against greedy": compare("weibull", A, "greedy"), "H2 archive against random search": compare("weibull", A, "random"),
        "H3 final improver against the first one, fresh tasks": compare("weibull", F, A), "H4 the same in another world": compare("uniform", F, A)}
worst = 0.0
for i, (k, c) in enumerate(sorted(main.items(), key=lambda kv: kv[1]["p"])):
    worst = max(worst, min(1.0, c["p"] * (4 - i))); c["p_holm"] = worst; c["verdict"] = ("BETTER" if c["gain"] > 0 else "WORSE") if worst < .05 else "NOT SHOWN"
side = [compare(w, a, b) for w in ("weibull", "uniform") for a, b in ((A, "greedy"), (A, "random"), (A, "restarts"), (F, "restarts"), (F, "greedy"), (F, "archive, randomly changed improver"), (A, "best fit"), (F, "best fit"))]
means = {f"{w}: {n}": round(st.mean(x.values()), 5) for (w, n), x in v.items()}
cpu = {}
for x in rows:
    if "cpu_seconds" in x: cpu.setdefault(x["name"], []).append(x["cpu_seconds"])
out = {"mean_waste": means, "main": main, "secondary_no_correction": side, "cpu_seconds_per_search": {k: round(st.mean(c), 2) for k, c in cpu.items()}, "measured_per_search": sorted({x["measured"] for x in rows if "measured" in x})}
(Path(sys.argv[1]) / "analysis.json").write_text(json.dumps(out, indent=1)); print(json.dumps(means, indent=1))
for k, c in main.items(): print(f"{k}: {c['gain']:+.5f} [{c['low']:+.5f}, {c['high']:+.5f}] Holm p={c['p_holm']:.2g} {c['wins']}:{c['losses']} {c['verdict']}")
for c in side: print(f"  {c['world']}: {c['new']} vs {c['old']}: {c['gain']:+.5f} [{c['low']:+.5f}, {c['high']:+.5f}]")
