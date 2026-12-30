"""python3 score.py OUT... : error = |log(foretold / real mean time)|; the unit is the system (mean of its changes); 95% bootstrap over systems"""
import json, sys, numpy as np
R = [json.loads(l) for f in sys.argv[1:] for l in open(f)]; M = ("same", "formula", "correlation", "plain", "chosen"); rng = np.random.default_rng(1)
def per(rows, m): 
    d = {}; [d.setdefault(r["id"], []).append(abs(r[m] - r["true"])) for r in rows if r[m] is not None]; return np.array([np.mean(d[k]) for k in sorted(d)])
def ci(x): b = rng.choice(x, (4000, len(x))).mean(1); return f"{x.mean():+.3f} ({np.quantile(b, .025):+.3f} to {np.quantile(b, .975):+.3f})"
print(len(R), "rows,", len({r["id"] for r in R}), "systems\nmean error by kind and change")
print("kind   change   " + "".join(f"{m:>12}" for m in M + ("told",)))
for k in ("plain", "lock", "slow", "pause"):
    for c in ("more", "fewer", "double"):
        S = [r for r in R if r["kind"] == k and r["change"] == c]; print(f"{k:6} {c:7}  " + "".join(f"{np.mean([abs(r[m] - r['true']) for r in S]):12.3f}" if S[0][m] is not None else f"{'-':>12}" for m in M + ("told",)))
print("\nall changes, per system"); [print(f"{m:12}", ci(per(R, m))) for m in M]
print("chosen minus rival (minus is better)")
for k in (None, "plain", "lock", "slow", "pause"):
    S = [r for r in R if k in (None, r["kind"])]; print(f"{k or 'all':6}", " | ".join(f"{m} {ci(per(S, 'chosen') - per(S, m))}" for m in M[:4]))
print("\nstructure chosen:"); I = {r["id"]: r for r in R}.values()
for k in ("plain", "lock", "slow", "pause"): v = [r["choice"] for r in I if r["kind"] == k]; print(f"{k:6}", {x: v.count(x) for x in ("plain", "lock", "slow")})
def auc(s, y): s, y = np.array(s), np.array(y, bool); a, b = s[y], s[~y]; return float(((a[:, None] > b).mean() + (a[:, None] == b).mean() / 2)) if len(a) and len(b) else float("nan")
E = [np.mean([abs(r["chosen"] - r["true"]) for r in R if r["id"] == i["id"]]) for i in I]; al = [i["alarm"] for i in I]; Y = [e > .5 for e in E]
print("\nalarm (twin does not reproduce what it was built from): foretells an error above .5?  area", round(auc(al, Y), 2), "of", sum(Y), "bad in", len(Y), "| without 'pause':", round(auc([a for a, i in zip(al, I) if i["kind"] != "pause"], [y for y, i in zip(Y, I) if i["kind"] != "pause"]), 2))
for k in ("plain", "lock", "slow", "pause"): v = [a for a, i in zip(al, I) if i["kind"] == k]; print(f"{k:6} alarm above 2 in {sum(x > 2 for x in v)} of {len(v)}")
for m in ("plain", "chosen"): print(f"{m}: real value inside its own 95% range in {np.mean([abs(r[m] - r['true']) < 1.96 * r[m + '_sd'] for r in R]):.0%}")
