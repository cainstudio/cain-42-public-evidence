"""Exploratory: experience (shares of seven forecasting methods) learned on ONE other data set is offered to a new set. Does it help or harm, and can that be told before the outcome?
Open half, raw/room_*.npz. Teacher: origins 0 and 1 of the source. Target: only its origins 0 and 1 may be looked at; counting on origins 2 to 4. Start without experience: equal shares. Unit: the target set (7), not the 42 pairs."""
import numpy as np
import csv
from pathlib import Path
HERE = Path(__file__).resolve().parent
def save(name, head, rows):
    with open(HERE / name, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows([[f"{x:.6f}" if isinstance(x, float) else x for x in r] for r in rows])
SETS = ["tourism_monthly", "hospital", "fred_md", "cif_2016", "nn5_weekly", "traffic_weekly", "electricity_weekly"]; M = 7; Z = {}
for s in SETS: z = np.load(HERE / f"raw/room_{s}.npz"); S = z["S"]; Z[s] = (z["F"] / S[:, :, None, None], z["Y"] / S[:, :, None])
def err(s, os_, w): F, Y = Z[s]; return abs(np.einsum("nomh,m->noh", F[:, os_], w) - Y[:, os_]).mean()
def shares(ss, os_=(0, 1), n=None, steps=250):
    P = [(Z[s][0][:n, list(os_)].transpose(0, 1, 3, 2).reshape(-1, M), Z[s][1][:n, list(os_)].ravel()) for s in ss]; F, Y = (np.concatenate(x) for x in zip(*P)); W = np.concatenate([np.full(len(p[1]), 1 / len(p[1]) / len(P)) for p in P]); w = np.full(M, 1/M); best = (9e9, w)
    for i in range(steps): r = F @ w - Y; best = min(best, ((W * abs(r)).sum(), w), key=lambda x: x[0]); g = (W * np.sign(r)) @ F; w = w * np.exp(-1.5 / (1 + i / 40) * (g - g @ w)); w = w / w.sum()
    return best[1]
E0 = np.full(M, 1/M); L = [2, 3, 4]; W = {s: shares([s]) for s in SETS}
def look(s):                                       # what can be seen of a set before the outcome: errors of the methods relative to their mean, and size of the disagreement
    F, Y = Z[s]; e = abs(F[:, :2] - Y[:, :2, None]).mean((0, 1, 3)); return np.r_[np.log(e / e.mean()) * 3, np.log(F[:, :2].std(2).mean())]
V = {s: look(s) for s in SETS}; pct = lambda a, b: (a / b - 1) * 100
G = {(a, t): pct(err(t, L, W[a]), err(t, L, E0)) for a in SETS for t in SETS if a != t}; T = {(a, t): pct(err(t, [0, 1], W[a]), err(t, [0, 1], E0)) for a, t in G}; D = {(a, t): np.linalg.norm(V[a] - V[t]) for a, t in G}
print("A. change of the error by experience from ONE other set, percent against equal shares (minus = helps); rows: teacher, columns: new set\n" + " " * 20 + "".join(f"{t[:10]:>12}" for t in SETS))
for a in SETS: print(f"{a:20}" + "".join(f"{G[a, t]:12.1f}" if a != t else f"{'-':>12}" for t in SETS))
g = np.array(list(G.values())); print(f"helps in {(g < 0).sum()} of 42 pairs, harms by more than 2% in {(g > 2).sum()}, worst {g.max():+.1f}%")
from scipy.stats import spearmanr
print("\nB. can it be told beforehand? rank agreement with the true change, per new set, six teachers each")
for n, X, sg in (("trial on the new set's own past", T, 1), ("distance of the two sets", D, 1)): r = [spearmanr([X[a, t] for a in SETS if a != t], [G[a, t] for a in SETS if a != t])[0] for t in SETS]; print(f"  {n:34}" + " ".join(f"{x:+.2f}" for x in r) + f"   mean {np.mean(r):+.2f}")
harm = np.array([G[k] > 0 for k in G]); flag = np.array([T[k] > 0 for k in G]); print(f"  trial on the past as an alarm: harmful pairs noticed {(harm & flag).sum()} of {harm.sum()}, false alarms {(~harm & flag).sum()} of {(~harm).sum()}")
print("\nC. which rule is best? percent against equal shares, per new set; the interval is over 7 sets (t, 6 degrees)")
O = {t: [a for a in SETS if a != t] for t in SETS}; R = {}
R["one teacher by chance (mean of six)"] = [np.mean([G[a, t] for a in O[t]]) for t in SETS]
R["most similar teacher"] = [G[min(O[t], key=lambda a: D[a, t]), t] for t in SETS]
R["teacher that did best on the own past"] = [G[min(O[t], key=lambda a: T[a, t]), t] for t in SETS]
R["the same, or none if none helps there"] = [min(0, 0) if min(T[a, t] for a in O[t]) > 0 else G[min(O[t], key=lambda a: T[a, t]), t] for t in SETS]
R["all six teachers together"] = [pct(err(t, L, shares(O[t])), err(t, L, E0)) for t in SETS]
R["no teacher: learn on the own past"] = [pct(err(t, L, W[t]), err(t, L, E0)) for t in SETS]
R["own past, only 5 series"] = [np.mean([pct(err(t, L, shares([t], n=5)), err(t, L, E0))]) for t in SETS]
R["half own past, half six teachers"] = [pct(err(t, L, (W[t] + shares(O[t])) / 2), err(t, L, E0)) for t in SETS]
for k, v in R.items(): v = np.array(v); h = 2.447 * v.std(ddof=1) / 7 ** .5; print(f"  {k:40} {v.mean():+5.1f} [{v.mean()-h:+.1f}, {v.mean()+h:+.1f}] | " + " ".join(f"{x:+.1f}" for x in v) + f" | worst {v.max():+.1f}")
save("rows_pairs.csv", ["teacher", "new_set", "change_percent", "trial_percent", "distance"], [(a, t, float(G[a, t]), float(T[a, t]), float(D[a, t])) for a, t in G]); save("rows_teachers.csv", ["rule", "new_set", "change_percent"], [(k, t, float(x)) for k, v in R.items() for t, x in zip(SETS, v)])
