"""python3 analyse.py OUT      The planned analysis. The unit is the line of eight cycles."""
import json, statistics as st, sys
from pathlib import Path
import numpy as np
from scipy import stats
o = Path(sys.argv[1]); H = {}; R = [json.loads(l) for l in open(o / "rows.jsonl")]
for x in R:
    for y in x["rows"]: H[x["arm"], x["line"], y["cycle"], y["world"]] = 100 * y["hidden"]
N = sorted({k[1] for k in H}); home = lambda arm, n, cs: st.mean(H[arm, n, c, "weibull"] for c in cs); far = lambda arm, n: st.mean(H[arm, n, 9, w] for w in ("uniform", "two sizes"))
F, P, Q, G = "no feedback", "programs", "programs, results ignored", "strategy"; later = range(2, 9)
def say(f):
    d = np.array([f(n) for n in N]); b = d[np.random.default_rng(1).integers(0, len(d), (10000, len(d)))].mean(1)
    return {"mean": round(d.mean(), 4), "low": round(np.quantile(b, .025), 4), "high": round(np.quantile(b, .975), 4), "median": round(float(np.median(d)), 4), "better": int((d > 0).sum()), "worse": int((d < 0).sum()), "p": float(stats.wilcoxon(d).pvalue) if d.any() else 1.0}
M = {"F1 verified programs against no feedback": say(lambda n: home(F, n, later) - home(P, n, later)),
     "F2 verified programs against the same memory with results ignored": say(lambda n: home(Q, n, later) - home(P, n, later)),
     "F3 the advantage grows (cycles 6-8 against 2-4)": say(lambda n: (home(F, n, (6, 7, 8)) - home(P, n, (6, 7, 8))) - (home(F, n, (2, 3, 4)) - home(P, n, (2, 3, 4)))),
     "F4 learned strategy against no feedback": say(lambda n: home(F, n, later) - home(G, n, later)),
     "F5 verified programs in foreign worlds against no feedback": say(lambda n: far(F, n) - far(P, n))}
worst = 0.0
for i, (k, c) in enumerate(sorted(M.items(), key=lambda kv: kv[1]["p"])):
    worst = max(worst, min(1.0, c["p"] * (len(M) - i))); c["p_holm"] = worst
    c["verdict"] = "NOT SHOWN" if worst >= .05 else "MIXED" if c["mean"] * c["median"] <= 0 else "YES" if c["mean"] > 0 else "NO, THE OPPOSITE"
X = {"waste % by cycle": {a: [round(st.mean(H[a, n, c, "weibull"] for n in N), 3) for c in range(1, 9)] for a in (F, P, Q, G)},
     "advantage of verified programs by cycle": {c: say(lambda n: H[F, n, c, "weibull"] - H[P, n, c, "weibull"]) for c in range(1, 9)},
     "ignored results against no feedback": say(lambda n: home(F, n, later) - home(Q, n, later)), "strategy in foreign worlds": say(lambda n: far(F, n) - far(G, n)), "ignored results in foreign worlds": say(lambda n: far(F, n) - far(Q, n)),
     "by foreign world, verified programs": {w: say(lambda n: H[F, n, 9, w] - H[P, n, 9, w]) for w in ("uniform", "two sizes")},
     "winners that descend from memory, cycles 2-8": {a: [sum(y.get("winner descends from") == "memory" for x in R if x["arm"] == a for y in x["rows"][1:8]), 7 * len(N)] for a in (P, Q)},
     "winners that failed verification": [sum(y["verified_gain"] <= 0 for x in R if x["arm"] == P for y in x["rows"][:8]), 8 * len(N)],
     "mean advice after seven cycles": {k: round(st.mean(x["rows"][7]["improver"][k] for x in R if x["arm"] == G), 2) for k in ("subtree", "point", "constant", "grow", "shrink", "cross")}}
(o / "analysis.json").write_text(json.dumps({"lines": len(N), "main": M, "secondary_no_correction": X}, indent=1))
for k, c in M.items(): print(f"{k}: mean {c['mean']:+.3f} [{c['low']:+.3f}, {c['high']:+.3f}], median {c['median']:+.3f}, {c['better']}:{c['worse']}, Holm p={c['p_holm']:.3g} {c['verdict']}")
print(json.dumps(X, indent=1))
