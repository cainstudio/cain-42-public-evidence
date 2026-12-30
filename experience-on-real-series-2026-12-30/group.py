"""Exploratory: is a group of engines better than its best member, what does each add, and what does agreement mean when members are copies?
Engines: seven usual forecasting methods, seven real public sets, open half (raw/room_*.npz). Everything is chosen on origins 0 and 1 of the OTHER six sets and counted on origins 2 to 4 of the set left out. Unit: the set."""
import itertools, numpy as np
import csv
from pathlib import Path
HERE = Path(__file__).resolve().parent
def save(name, head, rows):
    with open(HERE / name, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows([[f"{x:.6f}" if isinstance(x, float) else x for x in r] for r in rows])
SETS = ["tourism_monthly", "hospital", "fred_md", "cif_2016", "nn5_weekly", "traffic_weekly", "electricity_weekly"]; NAMES = ["last value", "last season", "last value + season", "smoothing", "smoothing + trend", "Theta", "pooled regression"]; M = 7
Z = {}
for s in SETS: z = np.load(HERE / f"raw/room_{s}.npz"); S = z["S"]; Z[s] = (z["F"] / S[:, :, None, None], z["Y"] / S[:, :, None])
def err(s, os_, w): F, Y = Z[s]; return abs(np.einsum("nomh,m->noh", F[:, os_], w) - Y[:, os_]).mean()
def flat(ss):
    P = [(Z[s][0][:, :2].transpose(0, 1, 3, 2).reshape(-1, M), Z[s][1][:, :2].ravel()) for s in ss]; return np.concatenate([p[0] for p in P]), np.concatenate([p[1] for p in P]), np.concatenate([np.full(len(p[1]), 1 / len(p[1]) / len(P)) for p in P])
def shares(ss, use=range(M), steps=250):
    use = list(use); F, Y, W = flat(ss); F = F[:, use]; w = np.full(len(use), 1 / len(use)); best = (9e9, w)
    for i in range(steps):
        r = F @ w - Y; best = min(best, ((W * abs(r)).sum(), w), key=lambda x: x[0]); g = (W * np.sign(r)) @ F; w = w * np.exp(-1.5 / (1 + i / 40) * (g - g @ w)); w = w / w.sum()
    out = np.zeros(M); out[use] = best[1]; return out
one = np.eye(M); T = {s: [t for t in SETS if t != s] for s in SETS}; early = {(s, i): err(s, [0, 1], one[i]) for s in SETS for i in range(M)}
def eq(c): w = np.zeros(M); w[list(c)] = 1 / len(c); return w
best = {s: min(range(M), key=lambda i: np.mean([early[t, i] for t in T[s]])) for s in SETS}
Eq = {c: {t: err(t, [0, 1], eq(c)) for t in SETS} for k in (2, 3) for c in itertools.combinations(range(M), k)}
pick = {(s, k): min((c for c in Eq if len(c) == k), key=lambda c: np.mean([Eq[c][t] for t in T[s]])) for s in SETS for k in (2, 3)}
L = [2, 3, 4]; full = {s: shares(T[s]) for s in SETS}; R = {}
R["best single engine, chosen beforehand"] = [err(s, L, one[best[s]]) for s in SETS]
R["best single engine of the set, known afterwards"] = [min(err(s, L, one[i]) for i in range(M)) for s in SETS]
R["all seven, equal shares"] = [err(s, L, np.full(M, 1/M)) for s in SETS]
R["best pair, equal shares, chosen beforehand"] = [err(s, L, eq(pick[s, 2])) for s in SETS]
R["best three, equal shares, chosen beforehand"] = [err(s, L, eq(pick[s, 3])) for s in SETS]
R["all seven, learned shares"] = [err(s, L, full[s]) for s in SETS]
def route(s):                                      # each series goes to the engine that did best on it so far
    F, Y = Z[s]; out = []
    for o in L: e = abs(F[:, :o] - Y[:, :o, None]).mean((1, 3)); out.append(abs(F[np.arange(len(F)), o, e.argmin(1)] - Y[:, o]).mean())
    return np.mean(out)
R["routing: each series to its best engine so far"] = [route(s) for s in SETS]
R["always smoothing with trend (picked afterwards)"] = [err(s, L, one[4]) for s in SETS]
b = np.array(R["best single engine, chosen beforehand"]); print("A. scaled error, less is better | against the best single engine chosen beforehand, percent, mean of 7 sets [95%, t with 6 degrees] | better in")
def cmp(v, b): d = (np.array(v) / b - 1) * 100; h = 2.447 * d.std(ddof=1) / 7 ** .5; return f"{d.mean():+5.1f} [{d.mean()-h:+.1f}, {d.mean()+h:+.1f}] | {(d < 0).sum()} of 7"
for k, v in R.items(): print(f"  {k:50} {np.mean(v):.3f} | {cmp(v, b) if v is not R['best single engine, chosen beforehand'] else 'rival'}")
print("  chosen single:", [NAMES[best[s]] for s in SETS], "\n  chosen pair:", [tuple(NAMES[i] for i in pick[s, 2]) for s in SETS])
print("\nB. leave one engine out, learn the shares again: change of the error in percent (plus = it was useful)")
a = np.array(R["all seven, learned shares"])
for i in range(M): v = R["without " + NAMES[i]] = [err(s, L, shares(T[s], [j for j in range(M) if j != i])) for s in SETS]; print(f"  without {NAMES[i]:22} {cmp(v, a)}")
print("  learned shares against always smoothing with trend:", cmp(a, np.array(R["always smoothing with trend (picked afterwards)"])))
save("rows_group.csv", ["rule", "set", "error"], [(k, s, float(x)) for k, v in R.items() for s, x in zip(SETS, v)]); CR = []
print("\nC. how independent are the engines? effective number from the correlation of their errors (7 = fully independent)")
N = []
for s in SETS: F, Y = Z[s]; e = (F[:, L] - Y[:, L][:, :, None]).transpose(0, 1, 3, 2).reshape(-1, M); c = np.linalg.eigvalsh(np.corrcoef(np.clip(e, -10, 10).T)); N.append(c.sum() ** 2 / (c ** 2).sum())
print("  " + " ".join(f"{x:.2f}" for x in N) + f"   mean {np.mean(N):.2f}")
print("\nD. false agreement: copies of ONE engine (each with small own noise, 0.05) join the seven; all count as votes\n  copies | error: plain mean, median, one vote per source | spread of the members (looks like certainty) | range from spread meant for 80% holds: all votes, one vote per source")
g = np.random.default_rng(114); q = {}                    # factor for the range: learned without copies on origins 0 and 1 of the other sets
def spread(F): return F.std(-2) + .02
for s in SETS: q[s] = np.mean([np.quantile(abs(np.median(Z[t][0][:, :2], 2) - Z[t][1][:, :2]) / spread(Z[t][0][:, :2]), .8) for t in T[s]])
for k in (0, 2, 5, 10, 20):
    acc = []
    for s in SETS:
        F, Y = Z[s][0][:, L], Z[s][1][:, L]; v = []
        for i in range(M):
            G = np.concatenate([F] + [F[:, :, [i]] + .05 * g.standard_normal(F[:, :, [i]].shape) for _ in range(k)], 2); m, d = G.mean(2), np.median(G, 2); u = F.copy(); u[:, :, i] = G[:, :, [i] + list(range(M, M + k))].mean(2); du = np.median(u, 2)
            v.append([abs(m - Y).mean(), abs(d - Y).mean(), abs(du - Y).mean(), spread(G).mean(), (abs(d - Y) <= q[s] * spread(G)).mean(), (abs(du - Y) <= q[s] * spread(u)).mean()])
        acc.append(np.mean(v, 0)); CR.append((k, s, *map(float, acc[-1])))
    x = np.mean(acc, 0); print(f"  {k:6} | {x[0]:.3f} {x[1]:.3f} {x[2]:.3f} | {x[3]:.3f} | {x[4]:.0%} {x[5]:.0%}")
save("rows_copies.csv", ["copies", "set", "mean", "median", "one_vote_per_source", "spread", "held_all_votes", "held_one_vote"], CR)
