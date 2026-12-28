"""python3 analyse.py OUT      The planned analysis. The unit is the line: 12 lines, 12 numbers, never the single task."""
import json, statistics as st, sys
from pathlib import Path
from scipy import stats
o = Path(sys.argv[1]); v = {}
for l in open(o / "rows.jsonl"): x = json.loads(l); v.setdefault((x["world"], x["name"], x["line"]), {})[x["task"]] = x["hidden"]
N = sorted({k[2] for k in v})
def compare(w, new, old):
    d = [100 * st.mean(v[w, old, n][i] - v[w, new, n][i] for i in v[w, new, n]) for n in N]; m, s = st.mean(d), st.stdev(d) / len(d) ** .5; q = stats.t.ppf(.975, len(d) - 1)
    return {"world": w, "new": new, "old": old, "gain_points": round(m, 4), "low": round(m - q * s, 4), "high": round(m + q * s, 4), "p": float(2 * stats.t.sf(abs(m / s), len(d) - 1)) if s else 1.0, "lines_better": sum(x > 0 for x in d), "lines_worse": sum(x < 0 for x in d), "per_line": [round(x, 4) for x in d]}
main = {"Q1 improved improver against the first": compare("weibull", "generation 3", "start"), "Q2 improved improver against random changes": compare("weibull", "generation 3", "random changes"),
        "Q3 third generation against the first generation": compare("weibull", "generation 3", "generation 1"), "Q4 Q1 in a world it never saw": compare("uniform", "generation 3", "start")}
worst = 0.0
for i, (k, c) in enumerate(sorted(main.items(), key=lambda kv: kv[1]["p"])): worst = max(worst, min(1.0, c["p"] * (4 - i))); c["p_holm"] = worst; c["verdict"] = ("BETTER" if c["gain_points"] > 0 else "WORSE") if worst < .05 else "NOT SHOWN"
side = [compare(w, a, b) for w in ("weibull", "uniform") for a, b in (("generation 1", "start"), ("generation 2", "generation 1"), ("generation 3", "generation 2"), ("random changes", "start"), ("start, double compute", "start"), ("generation 3", "start, double compute"))] + [compare("uniform", "generation 3", "random changes"), compare("uniform", "generation 3", "generation 1")]
L = [json.loads(p.read_text())["generations"] for p in sorted(o.glob("line_*.json"))]
means = {f"{w}: {n}": round(100 * st.mean(q for (a, b, _), t in v.items() if (a, b) == (w, n) for q in t.values()), 4) for w, n in sorted({k[:2] for k in v})}
out = {"mean_waste_percent": means, "adopted_by_generation": [sum(l[g]["decision"] == "ADOPTED" for l in L) for g in range(3)], "adopted_per_line": [sum(x["decision"] == "ADOPTED" for x in l) for l in L], "searches_for_the_improvers": sum(x["searches"] for l in L for x in l), "main": main, "secondary_no_correction": side}
(o / "analysis.json").write_text(json.dumps(out, indent=1)); print(json.dumps({k: out[k] for k in list(out)[:4]}))
say = lambda c: f"{c['gain_points']:+.3f} [{c['low']:+.3f}, {c['high']:+.3f}] points, lines {c['lines_better']}:{c['lines_worse']}"
for k, c in main.items(): print(f"{k}: {say(c)}, Holm p={c['p_holm']:.3g} {c['verdict']}")
for c in side: print(f"  {c['world']}: {c['new']} vs {c['old']}: {say(c)}")
