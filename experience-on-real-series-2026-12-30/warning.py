"""Exploratory, open half: can the error of a forecast be told BEFORE the outcome? Forecast = median of the seven usual methods (from raw/room_*.npz, origins one horizon apart).
Learning: origins 1 and 2 of the OTHER six sets. Counting: origins 3 and 4 of the set left out. Signs known before the outcome only."""
import numpy as np
import csv
from pathlib import Path
HERE = Path(__file__).resolve().parent
def save(name, head, rows):
    with open(HERE / name, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows([[f"{x:.6f}" if isinstance(x, float) else x for x in r] for r in rows])
from scipy.stats import spearmanr
SETS = ["tourism_monthly", "hospital", "fred_md", "cif_2016", "nn5_weekly", "traffic_weekly", "electricity_weekly"]; g = np.random.default_rng(1)
Z = {s: {k: v for k, v in np.load(HERE / f"raw/room_{s}.npz").items()} for s in SETS}
def signs(s, o):
    z = Z[s]; S = z["S"][:, o]; F = z["F"][:, o] / S[:, None, None]; med = np.median(F, 1); e = abs(med - z["Y"][:, o] / S[:, None]).mean(1)
    past = np.stack([abs(np.median(z["F"][:, p], 1) - z["Y"][:, p]).mean(1) / S for p in range(o)], 1)
    dis = np.median(abs(F - med[:, None]), 1).mean(1); jump = abs(z["Y"][:, o-1].mean(1) - np.median(z["F"][:, o-1], 1).mean(1)) / S
    return np.log(np.c_[dis, past[:, -1], past.mean(1), jump, S / (abs(z["F"][:, o]).mean((1, 2)) + 1e-12), np.quantile(np.concatenate([abs(np.median(z["F"][:, p], 1) - z["Y"][:, p]) for p in range(o)], 1), .8, axis=1) / S] + .02), e
X = {(s, o): signs(s, o) for s in SETS for o in range(1, 5)}
USE = {"no warning (same doubt for all)": [], "disagreement of the methods": [0], "last error of the same series": [1], "mean past error of the same series": [2], "usual range width (spread of recent changes)": [5], "all five signs": [0, 1, 2, 3, 4], "all six signs": [0, 1, 2, 3, 4, 5]}
def fit(train, c):
    A, b, w = [], [], []
    for k in train: x, e = X[k]; A.append(np.c_[np.ones(len(e)), x[:, c]]); b.append(np.log(e + .02)); w.append(np.full(len(e), 1 / len(e)))
    A, b, w = np.concatenate(A), np.concatenate(b), np.concatenate(w); return np.linalg.solve((A.T * w) @ A + 1e-3 * np.eye(A.shape[1]), (A.T * w) @ b)
def pred(k, c, w): x, e = X[k]; return np.exp(np.c_[np.ones(len(e)), x[:, c]] @ w)
R = {}
for n, c in USE.items():
    for s in SETS:
        tr = [(t, o) for t in SETS if t != s for o in (1, 2)]; w = fit(tr, c); p = np.concatenate([pred((s, o), c, w) for o in (3, 4)]); e = np.concatenate([X[s, o][1] for o in (3, 4)])
        # limit on the mean error, meant to hold 80%: factor from this set's own origins 1 and 2 (known by then)
        q = np.quantile(np.concatenate([X[s, o][1] / pred((s, o), c, w) for o in (1, 2)]), .8); u = p * q; pin = np.where(e > u, .8 * (e - u), .2 * (u - e)).mean()
        sp = 0 if not c else spearmanr(p, e)[0]; keep = p <= np.quantile(p, .8) if c else np.ones(len(p), bool); best = e <= np.quantile(e, .8)
        R[n, s] = (sp, e[keep].mean() / e.mean() - 1, e[best].mean() / e.mean() - 1, (e <= u).mean(), pin)
print("sets:", *SETS)
for i, (t, f) in enumerate([("rank agreement with the true error (0 = useless)", "{:+.2f}"), ("error saved by giving no answer to the 20% most doubtful", "{:+.1%}"), ("... with perfect knowledge", "{:+.1%}"), ("80% limit held", "{:.0%}"), ("limit score (pinball), less is better", "{:.3f}")]):
    print("\n" + t)
    for n in USE: v = [R[n, s][i] for s in SETS]; print(f"  {n:36}" + " ".join(f"{f.format(x):>8}" for x in v) + "   mean " + f.format(np.mean(v)))
print("\nlimit score against no warning, percent per set (sets are the unit)")
for n in list(USE)[1:]: d = np.array([R[n, s][4] / R["no warning (same doubt for all)", s][4] - 1 for s in SETS]) * 100; print(f"  {n:36}" + " ".join(f"{x:+8.1f}" for x in d) + f"   mean {d.mean():+.1f}, better in {(d < 0).sum()} of 7, sd over sets {d.std(ddof=1):.1f}")
d = np.array([R["all five signs", s][4] / min(R[n, s][4] for n in list(USE)[1:4]) - 1 for s in SETS]) * 100; e = np.array([R["all five signs", s][4] / R["mean past error of the same series", s][4] - 1 for s in SETS]) * 100
print(f"all five against the simple past mean (sets are the unit): " + " ".join(f"{x:+.1f}" for x in e) + f"  mean {e.mean():+.1f}, better in {(e < 0).sum()} of 7")

for n in ("all five signs", "all six signs"):
    d = np.array([R[n, s][4] / R["usual range width (spread of recent changes)", s][4] - 1 for s in SETS]) * 100; print(f"{n} against the usual range width: " + " ".join(f"{x:+.1f}" for x in d) + f"  mean {d.mean():+.1f}, better in {(d < 0).sum()} of 7")
save("rows_warning.csv", ["sign", "set", "rank_agreement", "error_change_without_worst_fifth", "same_with_perfect_knowledge", "limit_held", "limit_score"], [(n, s, *map(float, R[n, s])) for n in USE for s in SETS])
