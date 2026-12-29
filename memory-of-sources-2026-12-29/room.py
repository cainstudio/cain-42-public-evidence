"""Directive 108, row W28, room check. MADE-UP facts that change with time, told by made-up sources that copy each other (also in circles) or report late.
Nobody here reads text; no AI model. python3 room.py WORLDS FIRST_SEED [ONE KIND OF WORLD]"""
import sys, time, numpy as np
C, T = 5, 24                                   # possible values, time steps

def world(seed, S=10, K=40, say=.12, change=.04, copy=.9, copiers=4, late=True, trap=.6):
    g = np.random.default_rng([108, seed]); acc = g.uniform(.5, .95, S); lag = g.choice([0, 0, 0, 4, 8], S) if late else np.zeros(S, int)
    truth = np.zeros((T, K), int); truth[0] = g.integers(0, C, K)
    for t in range(1, T): truth[t] = np.where(g.random(K) < change, (truth[t-1] + g.integers(1, C, K)) % C, truth[t-1])
    pop = (truth + g.integers(1, C, (1, K))) % C         # a popular wrong answer
    who = np.full(S, -1); p = g.permutation(S)
    if copiers >= 2: who[p[0]], who[p[1]] = p[1], p[0]    # two that copy each other: a circle
    for s in p[2:copiers]: who[s] = p[g.integers(copiers, S)]
    obs = np.full((T, K, S), -1); real = np.zeros((T, K, S), bool); last = np.full((K, S), -1)
    for t in range(T):
        new = last.copy()
        for s in range(S):
            on = g.random(K) < say; tt = max(0, t - lag[s]); wrong = np.where(g.random(K) < trap, pop[tt], (truth[tt] + g.integers(1, C, K)) % C)
            own = np.where(g.random(K) < acc[s], truth[tt], wrong); c = (who[s] >= 0) & (g.random(K) < copy) & (last[:, who[s]] >= 0)
            v = np.where(c, last[:, who[s]], own); obs[t, on, s] = v[on]; real[t, on, s] = ~c[on]; new[on, s] = v[on]
        last = new
    return dict(obs=obs, truth=truth, acc=acc, lag=lag, who=who, real=real, change=change)

def smooth(L, h):
    """chances of every value at every time, from evidence L[t,k,v] (logs) and chance h of a change per step"""
    E = np.exp(L - L.max(2, keepdims=True)); f = np.empty_like(E); b = np.ones_like(E); move = lambda x: x * (1 - h - h/(C-1)) + x.sum(-1, keepdims=True) * h/(C-1)
    for t in range(len(E)): f[t] = E[t] * (move(f[t-1]) if t else 1/C); f[t] /= f[t].sum(-1, keepdims=True)
    for t in range(len(E)-2, -1, -1): b[t] = move(b[t+1] * E[t+1]); b[t] /= b[t].sum(-1, keepdims=True)
    q = f * b; return f, q / q.sum(-1, keepdims=True)

def evidence(o, acc, w, lag):
    T_, K, S = o.shape; L = np.zeros((T_, K, C))
    for s in range(S):
        t, k = np.nonzero(o[:, :, s] >= 0); a = np.clip(acc[s], .22, .98); np.add.at(L, (np.maximum(t - lag[s], 0), k, o[t, k, s]), w[t, k, s] * np.log(a * (C-1) / (1-a)))
    return L

def before(o):
    """for every statement: what each source had said last before it"""
    T_, K, S = o.shape; B = np.full((T_, K, S), -1); last = np.full((K, S), -1)
    for t in range(T_): B[t] = last; last = np.where(o[t] >= 0, o[t], last)
    return B

def learn(o, time_=True, copy=False, lags=False, h=.04, rounds=12):
    """textbook truth finding: estimate the truth and how good each source is in turn (Dawid and Skene), with a time model, with copy detection (after Dong and others)"""
    T_, K, S = o.shape; acc = np.full(S, .7); w = (o >= 0).astype(float); lag = np.zeros(S, int); B = before(o) if copy else None
    for r in range(rounds):
        f, q = smooth(evidence(o, acc, w, lag), h if time_ else 1e-6); P = np.full(o.shape, 1/C)
        for s in range(S):
            t, k = np.nonzero(o[:, :, s] >= 0)
            if not len(t): continue
            if lags and r >= 3:
                sc = [np.log(np.clip(acc[s] * (x := q[np.maximum(t-d, 0), k, o[t, k, s]]) + (1-acc[s]) / (C-1) * (1-x), 1e-9, 1)).sum() for d in range(0, 11)]; lag[s] = int(np.argmax(sc))
            tt = np.maximum(t - lag[s], 0); hit = q[tt, k, o[t, k, s]]; W = w[t, k, s]; acc[s] = np.clip((2.8 + (W * hit).sum()) / (4 + W.sum()), .22, .97)
            P[t, k, s] = acc[s] * hit + (1-acc[s]) / (C-1) * (1-hit)
        if copy and r >= 2:
            w = (o >= 0).astype(float)
            for s in range(S):
                t, k = np.nonzero(o[:, :, s] >= 0); keep = np.ones(len(t)); LR = np.full(S, -99.)
                for l in range(S):
                    if l == s: continue
                    x = B[t, k, l]; ok = x >= 0; m = x[ok] == o[t[ok], k[ok], s]; p = np.clip(P[t[ok], k[ok], s], .02, .98)
                    LR[l] = np.where(m, np.log((.85 + .15*p) / p), np.log(.15)).sum() - np.log(20)
                l = int(LR.argmax()); pc = 1 / (1 + np.exp(-np.clip(LR[l], -30, 30))); x = B[t, k, l]; m = (x >= 0) & (x == o[t, k, s]); p = np.clip(P[t, k, s], .02, .98)
                keep = np.where(m, 1 - pc * .85 / (.85 + .15*p), 1); w[t, k, s] = keep
    return smooth(evidence(o, acc, w, lag), h if time_ else 1e-6)[0][-1]

def methods(W):
    o = W["obs"]; T_, K, S = o.shape; out = {}
    last = np.full((K, S), -1); when = np.full((K, S), -1)
    for t in range(T_): last = np.where(o[t] >= 0, o[t], last); when = np.where(o[t] >= 0, t, when)
    n = np.stack([(last == v).sum(1) for v in range(C)], 1) + .25; out["vote"] = n / n.sum(1, keepdims=True)
    k = when.argmax(1); q = np.full((K, C), .08); q[np.arange(K), last[np.arange(K), k]] = .68; out["newest"] = q
    out["learned weights"] = learn(o, time_=False); out["+ time"] = learn(o); out["+ time, copies"] = learn(o, copy=True); out["+ time, copies, delay"] = learn(o, copy=True, lags=True)
    told = lambda w, lag: smooth(evidence(o, W["acc"], w, lag), W["change"])[0][-1]; z = np.zeros(S, int); every = (o >= 0).astype(float)
    out["told: quality"] = told(every, z); out["told: quality, copies"] = told(W["real"].astype(float), z); out["told: everything"] = told(W["real"].astype(float), W["lag"])
    return out

def score(q, truth, need=2/3):
    a = q.argmax(1); p = q.max(1); say = p >= need; ok = a == truth
    return np.array([(say & ok).mean() - 2 * (say & ~ok).mean(), (say & ok).mean(), (say & ~ok).mean(), (~say).mean(), ok.mean(), ((p - ok) ** 2).mean()])

if __name__ == "__main__":
    n, first = int(sys.argv[1]), int(sys.argv[2]); g = np.random.default_rng(0)
    ALL = {"main world": {}, "no copying, no delay": dict(copiers=0, late=False), "copying only": dict(late=False), "delay only": dict(copiers=0), "much copying (6 of 10)": dict(copiers=6), "more statements": dict(say=.3)}
    for title, kw in ({sys.argv[3]: ALL[sys.argv[3]]} if len(sys.argv) > 3 else ALL).items():
        R = {}; t = time.time()
        for i in range(n):
            W = world(first + i, **kw)
            for m, q in methods(W).items(): R.setdefault(m, []).append(score(q, W["truth"][-1]))
        print(f"\n{title}: {n} worlds x 40 facts, {time.time()-t:.0f} s\n{'':24}  gain  right wrong unkn. | best guess | Brier"); R = {k: np.array(v) for k, v in R.items()}
        for m, v in R.items(): x = v.mean(0); print(f"{m:24} {x[0]:+.3f}  {x[1]:.3f} {x[2]:.3f} {x[3]:.3f} | {x[4]:.3f} | {x[5]:.3f}")
        usual = max(list(R)[:5], key=lambda m: R[m][:, 0].mean())
        for a, b in ((usual, "told: everything"), (usual, "+ time, copies, delay")):
            d = R[b][:, 0] - R[a][:, 0]; B = d[g.integers(0, n, (4000, n))].mean(1); print(f"   {b} minus {a}: {d.mean():+.3f} [{np.percentile(B, 2.5):+.3f}, {np.percentile(B, 97.5):+.3f}]")
