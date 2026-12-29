"""A rule that learns the noise and the usual gain while it runs. Directive 45, second part.
  learn.py tune          choose all settings on the three old record sets with artificial changes -> LEARN.json
  learn.py make I OF     new search runs, own seeds, engine unchanged -> new/SEED.json
  learn.py test          one evaluation on the new runs -> learn_cells.json"""
import json, sys, time
from pathlib import Path
import numpy as np
from scipy.special import ndtr
import voi as V
H = V.H; NS = V.NS; PRICE = 0.0003; LEN, REPS = 40, 16; SEEDS = range(9101, 9125)
OLD = [(1, 0.), (2, 0.), (.5, 0.), (1, -.1), (1, .1)]                      # (noise times, gain plus) used for tuning
NEW = [("as it is", 1, 0.), ("noise x1.5", 1.5, 0.), ("noise x3", 3, 0.), ("noise x0.4", .4, 0.), ("gains -0.15", 1, -.15), ("gains +0.15", 1, .15)]

def change(D, k, g): m = D.mean(1)[:, None]; return m + g + k * (D - m)
def streams(C, D, seed):
    """for every seed one stream of LEN decisions in random order: index array (seed, LEN)"""
    r = np.random.default_rng(seed); return np.array([r.choice(np.flatnonzero(C == c), LEN, replace=np.sum(C == c) < LEN) for c in np.unique(C)])
def exams(D, I, seed):
    r = np.random.default_rng(seed); X = D[I]; x = np.take_along_axis(X[:, :, None, :], r.integers(0, D.shape[1], (*I.shape, REPS, V.TOP)), 3)
    m = np.cumsum(x, 3)[..., 3::4] / NS; return X.mean(2), m, np.maximum(np.cumsum(x * x, 3)[..., 3::4] - NS * m * m, 0)

KS = (4, 8, 16, 32, 64, 92)
def worth(a, v, s, left): return np.max([np.where(k <= left, V.gain_of(a, v, s, k) - PRICE * k, -1) for k in KS], 0)
def learning(E, P, weight, probe):
    """beliefs mu, tau2 (gains) and s2 (noise) start at the old values, which count as `weight` exams; after every exam they are updated from
    that exam alone (posterior mean and variance; never from the truth). Every `probe`-th decision takes at least 8 tasks even if it does not seem to pay."""
    g, m, q = E; S, L, R = m.shape[:3]; mu = np.full((S, R), P["mu"]); tau = np.full((S, R), P["tau2"]); s0 = np.full((S, R), P["s2"])
    N = np.full((S, R), float(weight)); A, A2, Q = N * mu, N * (tau + mu ** 2), N * s0; take = np.zeros((S, L, R), bool); n = np.zeros((S, L, R))
    for i in range(L):
        must = probe and i % probe == 0; go = worth(mu, tau, s0, V.TOP) > 0
        s2 = (P["nu"] * s0[..., None] + q[:, i]) / (P["nu"] + NS - 1); w = 1 / tau[..., None] + NS / s2; a = (mu[..., None] / tau[..., None] + NS * m[:, i] / s2) / w
        stop = worth(a, 1 / w, s2, V.TOP - NS) <= 0
        if must: stop[..., 0] = False
        k = V.first(stop); pa, pv = V.pick(a, k), V.pick(1 / w, k); seen = go | bool(must); take[:, i] = np.where(seen, pa > 0, mu > 0); n[:, i] = np.where(seen, NS[k], 0)
        if weight < 1e6:
            N += seen; A += seen * pa; A2 += seen * (pv + pa ** 2); Q += seen * V.pick(q[:, i], k) / (NS[k] - 1); mu = A / N; tau = np.maximum(A2 / N - mu ** 2, 1e-4); s0 = Q / N
    return take, n, (mu, tau, s0)
def flat(E): return E[1].reshape(-1, REPS, len(NS)), E[2].reshape(-1, REPS, len(NS))
def value(g, take, n): return (g[..., None] * take - PRICE * n)
def play(E, S):
    g = E[0]; F = flat(E); sh = E[1].shape[:3]; r = lambda x: tuple(y.reshape(sh) for y in x); P = S["prior"]; none = np.zeros(sh)
    return {"never change": (none > 0, none), "fixed exam, tuned": r(V.fixed(F, *S["fixed"], P)), "two limits, tuned": r(V.bound(F, *S["bound"])), "value of information, not learning": learning(E, P, 1e9, 0)[:2], "value of information, learning": learning(E, P, *S["learn"])[:2], "side arm: learns fast": learning(E, P, 8, 3)[:2]}

def old():
    out = []
    for j, f in enumerate(("pilot1", "pilot2", "fusion1")):
        C, D = V.items(f, 20, 31 + j)
        if f == "fusion1": k = np.isin(C, np.unique(C)[:12]); C, D = C[k], D[k]            # 12 seeds of each set, equal weight
        I = streams(C, D, 41 + j); out += [(f, k, g, change(D, k, g), I) for k, g in OLD]
    return out
def tune():
    t0 = time.time(); D0 = V.items("pilot1", 12, 1)[1]; P = V.prior(D0); T = {}; W = old()
    for x, (f, k, g, D, I) in enumerate(W):
        E = exams(D, I, 100 + x); F = flat(E); tv = V.tval(*F); G = np.repeat(E[0].reshape(-1)[:, None], REPS, 1)
        for name, grid, rule in (("fixed", V.GRID_F, lambda s: V.fixed(F, *s, P)), ("bound", V.GRID_B, lambda s: V.bound(F, *s, tv))):
            for s in grid: a, n = rule(s); T.setdefault(name, {}).setdefault(s, []).append(float((G * a - PRICE * n).mean()))
        for s in [(w, p) for w in (8, 16, 32, 64) for p in (0, 3, 5, 10)]: a, n, _ = learning(E, P, *s); T.setdefault("learn", {}).setdefault(s, []).append(float(value(E[0], a, n).mean()))
        print(f, k, g, f"{time.time() - t0:.0f} s", flush=True)
    S = dict(prior=P, **{k: max(v, key=lambda s: np.mean(v[s])) for k, v in T.items()}); (H / "LEARN.json").write_text(json.dumps(S, indent=1) + "\n"); print(json.dumps(S))
    for k in T: print(k, S[k], "mean %+.4f" % np.mean(T[k][S[k]]), np.round(T[k][S[k]], 4).tolist())
    print("all learning settings:", {str(s): round(float(np.mean(v)), 5) for s, v in T["learn"].items()})

def make(i, of): raise SystemExit("The 24 runs were made with the private search engine. Their score differences are in new/.")
def fresh():
    C, D = [], []
    for s in SEEDS:
        for d in json.loads((H / "new" / f"{s}.json").read_text())["d"]:
            if any(d): C.append(s); D.append(d)
    return np.array(C), np.array(D)
def test():
    S = json.loads((H / "LEARN.json").read_text()); C, D0 = fresh(); I = streams(C, D0, 51); cells = {}
    for x, (name, k, g) in enumerate(NEW):
        D = change(D0, k, g); E = exams(D, I, 200 + x); best = np.maximum(E[0], 0).mean(); print(f"\n{name}: {np.mean(E[0] > 0):.0%} of the candidates truly better; knowing the truth {best:+.4f}")
        for r, (a, n) in play(E, S).items(): v = value(E[0], a, n); cells[f"{name}|{r}"] = v.mean((1, 2)).tolist(); print(f"   {r:36s} net {v.mean():+.4f}  tasks {n.mean():5.1f}  accepted {a.mean():.0%}")
    (H / "learn_cells.json").write_text(json.dumps(cells) + "\n"); L = "value of information, learning"; mean = lambda r, names: np.mean([cells[f"{n}|{r}"] for n in names], 0); every = [n for n, *_ in NEW]; print()
    for t, o, names, lv in (("L1", "value of information, not learning", every, 1 - .05 / 3), ("L2", "two limits, tuned", every, 1 - .05 / 3), ("L3", "never change", every, 1 - .05 / 3), ("unchanged world", "two limits, tuned", every[:1], .95), ("unchanged world", "value of information, not learning", every[:1], .95), ("all six", "fixed exam, tuned", every, .95)):
        d = mean(L, names) - mean(o, names); print(f"{t}: learning - {o}: %+.4f (%.1f%% interval %+.4f to %+.4f), better in {np.sum(d > 0)} of {len(d)} seeds" % ((z := V.interval(d, lv))[0], 100 * lv, *z[1:]))
if __name__ == "__main__": {"tune": tune, "test": test, "make": lambda: make(int(sys.argv[2]), int(sys.argv[3]))}[sys.argv[1]]()
