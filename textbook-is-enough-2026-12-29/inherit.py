"""Directive 108, W28: does knowledge about sources BUILD UP? Exploratory. MADE-UP facts and sources, no AI model, no text is read.
Five rounds with new facts from the same sources. Kept from round to round: how often each source was right, how late it reports, whom it copies.
python3 inherit.py SERIES FIRST_SEED same|changed [FACTS PER ROUND]    (changed: from round 4 on the names belong to other sources)"""
import sys, time, numpy as np
import room as R
from room import C, T, smooth, evidence, before, score
D = 11                                         # delays 0 to 10 are considered

def sources(g, S=10, copiers=4):
    who = np.full(S, -1); p = g.permutation(S); who[p[0]], who[p[1]] = p[1], p[0]
    for s in p[2:copiers]: who[s] = p[g.integers(copiers, S)]
    return dict(acc=g.uniform(.5, .95, S), lag=g.choice([0, 0, 0, 4, 8], S), who=who)

def facts(g, src, K=40, say=.12, change=.04, copy=.9, trap=.6):
    """the world of room.py with given sources"""
    S = len(src["acc"]); truth = np.zeros((T, K), int); truth[0] = g.integers(0, C, K)
    for t in range(1, T): truth[t] = np.where(g.random(K) < change, (truth[t-1] + g.integers(1, C, K)) % C, truth[t-1])
    pop = (truth + g.integers(1, C, (1, K))) % C; obs = np.full((T, K, S), -1); real = np.zeros((T, K, S), bool); last = np.full((K, S), -1)
    for t in range(T):
        new = last.copy()
        for s in range(S):
            on = g.random(K) < say; tt = max(0, t - src["lag"][s]); l = src["who"][s]
            own = np.where(g.random(K) < src["acc"][s], truth[tt], np.where(g.random(K) < trap, pop[tt], (truth[tt] + g.integers(1, C, K)) % C))
            c = (l >= 0) & (g.random(K) < copy) & (last[:, l] >= 0); v = np.where(c, last[:, l], own); obs[t, on, s] = v[on]; real[t, on, s] = ~c[on]; new[on, s] = v[on]
        last = new
    return dict(obs=obs, truth=truth, real=real, change=change, **src)

def nothing(S): return dict(hit=np.zeros(S), n=np.zeros(S), late=np.zeros((S, D)), cop=np.zeros((S, S)))
def add(a, b): return {k: a[k] + b[k] for k in a}

def learn(o, old=None, late=True, h=.04, rounds=9):
    """truth finding with time, copies and delays. old: what earlier rounds found out about the sources. Returns the answer and what THIS round found out."""
    T_, K, S = o.shape; old = old or nothing(S); B = before(o); st = [np.nonzero(o[:, :, s] >= 0) for s in range(S)]; val = [o[t, k, s] for s, (t, k) in enumerate(st)]
    prior = np.full(D, np.log(.4 / (D-1))); prior[0] = np.log(.6); now = nothing(S); w = (o >= 0).astype(float); P = np.full(o.shape, 1/C)
    acc = np.clip((2.8 + old["hit"]) / (4 + old["n"]), .22, .97); lag = (prior + old["late"]).argmax(1) if late else np.zeros(S, int)
    def weights():
        for s, (t, k) in enumerate(st):
            LR = old["cop"][s] + now["cop"][s] - np.log(20); LR[s] = -99; l = int(LR.argmax()); pc = 1 / (1 + np.exp(-np.clip(LR[l], -30, 30))); x = B[t, k, l]
            m = (x >= 0) & (x == val[s]); w[t, k, s] = np.where(m, 1 - pc * .85 / (.85 + .15 * np.clip(P[t, k, s], .02, .98)), 1)
    if old["n"].any(): P[:] = .4; weights()
    for r in range(rounds):
        E = evidence(o, acc, w, lag); _, q = smooth(E, h)
        for s, (t, k) in enumerate(st):
            if not len(t): continue
            if late and r in (3, 5, 7):          # how late is it? judged by the others alone, otherwise it would confirm itself
                a = np.clip(acc[s], .22, .98); E2 = E.copy(); np.add.at(E2, (np.maximum(t - lag[s], 0), k, val[s]), -w[t, k, s] * np.log(a * (C-1) / (1-a))); _, q2 = smooth(E2, h)
                x = np.stack([q2[np.maximum(t-d, 0), k, val[s]] for d in range(D)]); now["late"][s] = (w[t, k, s] * np.log(acc[s] * x + (1-acc[s]) / (C-1) * (1-x))).sum(1); now["late"][s] -= now["late"][s].max(); lag[s] = int((prior + old["late"][s] + now["late"][s]).argmax())
            hit = q[np.maximum(t - lag[s], 0), k, val[s]]; W = w[t, k, s]; now["hit"][s], now["n"][s] = (W * hit).sum(), W.sum()
            acc[s] = np.clip((2.8 + old["hit"][s] + now["hit"][s]) / (4 + old["n"][s] + now["n"][s]), .22, .97); P[t, k, s] = acc[s] * hit + (1-acc[s]) / (C-1) * (1-hit)
        if r >= 2:
            for s, (t, k) in enumerate(st):
                for l in range(S):
                    x = B[t, k, l]; ok = x >= 0
                    if l != s: p = np.clip(P[t[ok], k[ok], s], .02, .98); now["cop"][s, l] = np.where(x[ok] == val[s][ok], np.log((.85 + .15*p) / p), np.log(.15)).sum()
            weights()
    return smooth(evidence(o, acc, w, lag), h)[0][-1], now

def still_true(old, new):
    """keep a source's record only if this round, looked at without the record, does not speak against it"""
    keep = {k: v.copy() for k, v in old.items()}; against = 0
    for s in range(len(old["n"])):
        if not old["n"][s] or not new["n"][s]: continue
        a, b = old["hit"][s] / old["n"][s], new["hit"][s] / new["n"][s]; far = abs(a - b) / np.sqrt(.2 / old["n"][s] + .2 / new["n"][s]) > 2.5
        l = int(old["cop"][s].argmax()); other = old["cop"][s, l] > 5 and new["cop"][s, l] < -5
        d = int(old["late"][s].argmax()); moved = new["late"][s, d] < -6
        if far or other or moved: against += 1; keep["hit"][s] = keep["n"][s] = 0; keep["late"][s] = 0; keep["cop"][s] = 0
    return nothing(len(old["n"])) if against >= 3 else keep       # three of ten contradicted: believe none of it

ARMS = ["textbook, new start", "textbook, keeps quality", "with delays, new start", "inherits all, blindly", "inherits all, checked", "told everything"]
def series(seed, changed, K=40, rounds=5):
    g = np.random.default_rng([1080, seed]); src = sources(g); m = {a: nothing(10) for a in ARMS}; out = np.zeros((rounds, len(ARMS), 6))
    for r in range(rounds):
        if changed and r == 3: src = sources(g)
        W = facts(g, src, K); o = W["obs"]; tr = W["truth"][-1]; A = {}
        A[ARMS[0]], _ = learn(o, late=False)
        q, n = learn(o, dict(nothing(10), hit=m[ARMS[1]]["hit"], n=m[ARMS[1]]["n"]), late=False); A[ARMS[1]] = q; m[ARMS[1]] = add(m[ARMS[1]], n)
        A[ARMS[2]], fresh = learn(o)
        A[ARMS[3]], n = learn(o, m[ARMS[3]]); m[ARMS[3]] = add(m[ARMS[3]], n)
        k = still_true(m[ARMS[4]], fresh); A[ARMS[4]], n = learn(o, k); m[ARMS[4]] = add(k, n)
        A[ARMS[5]] = smooth(evidence(o, W["acc"], W["real"].astype(float), W["lag"]), W["change"])[0][-1]
        for i, a in enumerate(ARMS): out[r, i] = score(A[a], tr)
    return out

if __name__ == "__main__":
    n, first, kind = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; K = int(sys.argv[4]) if len(sys.argv) > 4 else 40; t = time.time(); X = np.array([series(first + i, kind == "changed", K) for i in range(n)]); g = np.random.default_rng(0)
    print(f"{kind} sources, {n} series, {K} facts per round, {time.time()-t:.0f} s. Gain per fact (+1 right, -2 wrong, 0 unknown)\n{'':25}" + "".join(f" round {r+1}" for r in range(5)) + "   wrong in round 5")
    for i, a in enumerate(ARMS): print(f"{a:25}" + "".join(f"{X[:, r, i, 0].mean():8.3f}" for r in range(5)) + f"{X[:, 4, i, 2].mean():12.3f}")
    def diff(x, name): B = x[g.integers(0, n, (4000, n))].mean(1); print(f"  {name}: {x.mean():+.3f} [{np.percentile(B, 2.5):+.3f}, {np.percentile(B, 97.5):+.3f}]")
    G = X[..., 0]; diff(G[:, :, 2].mean(1) - G[:, :, 0].mean(1), "delays learned, against textbook, both new start, all rounds")
    for r in (1, 2, 3, 4): diff(G[:, r, 4] - G[:, r, 2], f"round {r+1}: inherits (checked) against the same method without inheritance"); 
    diff(G[:, 4, 4] - G[:, 4, 1], "round 5: inherits (checked) against textbook that keeps quality"); diff((G[:, 4, 4] - G[:, 4, 2]) - (G[:, 1, 4] - G[:, 1, 2]), "does the advantage grow from round 2 to round 5?")
    diff(G[:, 3, 4] - G[:, 3, 3], "round 4: checked against blind")
