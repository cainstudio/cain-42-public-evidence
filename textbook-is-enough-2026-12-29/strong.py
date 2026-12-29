"""Directive 108, W28: room check with STRONG usual methods and a limit that can be reached. MADE-UP facts and sources, no AI model.
python3 strong.py run WORLDS FIRST FILE [say] | python3 strong.py count TUNING TEST..."""
import sys, numpy as np
import room as R, inherit as I
from room import C, T, before
PAIR = [(v, u) for v in range(C) for u in range(C) if u != v]; V = np.array([p[0] for p in PAIR]); U = np.array([p[1] for p in PAIR]); N = len(PAIR); D = 11; COPY = .9
def smooth(L, h):
    """state = (true value, popular wrong value); a change draws a new pair"""
    E = np.exp(L - L.max(2, keepdims=True)); f = np.empty_like(E); b = np.ones_like(E); mv = lambda x: x * (1 - h) + h * x.mean(-1, keepdims=True) * 1.0
    for t in range(len(E)): f[t] = E[t] * (mv(f[t-1]) if t else 1/N); f[t] /= f[t].sum(-1, keepdims=True)
    for t in range(len(E)-2, -1, -1): b[t] = mv(b[t+1] * E[t+1]); b[t] /= b[t].sum(-1, keepdims=True)
    q = f * b; return f, q / q.sum(-1, keepdims=True)
values = lambda q: np.stack([q[..., V == v].sum(-1) for v in range(C)], -1)

def fit(o, h=.04, rounds=14, told=None):
    """One model for everything: quality of each source, its delay (all delays weighed by their chance), whom it copies (weighed too), popular wrong answers.
    told: qualities, delays, who copies whom and the share of popular errors are given; which single statement was copied is NOT."""
    T_, K, S = o.shape; B = before(o); st = [np.nonzero(o[:, :, s] >= 0) for s in range(S)]; x = [o[t, k, s] for s, (t, k) in enumerate(st)]
    right = [x[s][:, None] == V for s in range(S)]; pop = [x[s][:, None] == U for s in range(S)]; has = [B[t, k] >= 0 for t, k in st]; same = [has[s] & (B[st[s]] == x[s][:, None]) for s in range(S)]
    acc = np.full(S, .7); tau = .3; rho = np.zeros((S, D)); rho[:, 0] = 1; pd = np.full(D, .4/(D-1)); pd[0] = .6; pi = np.zeros((S, S))
    if told: acc = told["acc"].copy(); tau = told["trap"]; rho = np.eye(D)[told["lag"]]; pi = np.zeros((S, S)); [pi.__setitem__((s, l), 1.) for s, l in enumerate(told["who"]) if l >= 0]
    def own(s): return np.where(right[s], acc[s], (1-acc[s]) * ((1-tau)/(C-1) + tau * pop[s]))
    def parts(s): return COPY * (same[s] * pi[s]).sum(1)[:, None], 1 - COPY * (has[s] * pi[s]).sum(1)[:, None]
    def ev(s):
        L = np.zeros((T_, K, N)); t, k = st[s]; a, b = parts(s); l = np.log(np.maximum(a + b * own(s), 1e-9))
        for d in np.nonzero(rho[s] > .01)[0]: np.add.at(L, (np.maximum(t-d, 0), k), rho[s, d] * l)
        return L
    Ls = [ev(s) for s in range(S)]
    if told: return values(smooth(sum(Ls), h)[0][-1])
    for r in range(rounds):
        E = sum(Ls); _, q = smooth(E, h); tn = td = 0.; ll = np.zeros((S, D))
        for s, (t, k) in enumerate(st):
            if not len(t): continue
            if r >= 3 and r % 2:
                _, qo = smooth(E - Ls[s], h); a, b = parts(s); m = a + b * own(s)          # delay judged by the others alone
                ll[s] = [np.log(np.maximum((qo[np.maximum(t-d, 0), k] * m).sum(1), 1e-9)).sum() for d in range(D)]; z = ll[s] + np.log(pd); rho[s] = np.exp(z - z.max()); rho[s] /= rho[s].sum()
            Q = sum(rho[s, d] * q[np.maximum(t-d, 0), k] for d in np.nonzero(rho[s] > .01)[0]); O = own(s); a, b = parts(s); G = Q * b * O / np.maximum(a + b*O, 1e-9)
            hit, n = (G * right[s]).sum(), G.sum(); acc[s] = np.clip((2.8 + hit) / (4 + n), .15, .98); pw = (1-tau)/(C-1) + tau; tn += (G * pop[s]).sum() * tau / pw; td += n - hit
            if r >= 2:                          # whom does it copy? every other source, or nobody
                g = np.maximum((Q * O).sum(1), 1e-6)[:, None]; LR = np.where(has[s], np.log((COPY * same[s] + (1-COPY) * g) / g), 0).sum(0) + np.log(.4/(S-1)); LR[s] = -99; z = np.r_[LR, np.log(.6)]; z = np.exp(z - z.max()); pi[s] = (z / z.sum())[:-1]
        tau = np.clip((1 + tn) / (3 + td), .02, .95)
        if r >= 3 and r % 2: pd = rho.sum(0) + .1; pd[0] += 1; pd /= pd.sum()
        Ls = [ev(s) for s in range(S)]
    return values(smooth(sum(Ls), h)[0][-1])

NAMES = ["vote", "newest", "learned weights", "time + copies (earlier textbook)", "my delays (earlier)", "STRONG usual method", "limit that can be reached", "told each copied statement"]
def one(seed, say):
    W = R.world(seed, say=say); o = W["obs"]; m = R.methods(W)
    return np.array([m["vote"], m["newest"], m["learned weights"], m["+ time, copies"], I.learn(o)[0], fit(o), fit(o, told=dict(acc=W["acc"], lag=W["lag"], who=W["who"], trap=.6)), m["told: everything"]]), W["truth"][-1]
def gains(P, Y, beta, need):
    q = P ** beta; q = q / q.sum(-1, keepdims=True); a, p = q.argmax(-1), q.max(-1); say = p >= need; ok = a == Y; return (say & ok).mean(-1) - 2 * (say & ~ok).mean(-1), (say & ~ok).mean(-1), ok.mean(-1), ((p - ok)**2).mean(-1)
if __name__ == "__main__":
    if sys.argv[1] == "run":
        say = float(sys.argv[5]) if len(sys.argv) > 5 else .12; X = [one(int(sys.argv[3]) + i, say) for i in range(int(sys.argv[2]))]; np.savez(sys.argv[4], P=np.array([a for a, _ in X]), Y=np.array([b for _, b in X]))
    else:
        tu = np.load(sys.argv[2]); L = [np.load(f) for f in sys.argv[3:]]; P = np.concatenate([l["P"] for l in L]); Y = np.concatenate([l["Y"] for l in L]); n = len(P); g = np.random.default_rng(0); G = {}
        print(f"tuned on {len(tu['P'])} other worlds, counted on {n} x {Y.shape[1]} facts\n{'':34}damping need |  gain  wrong | best guess | Brier")
        for i, m in enumerate(NAMES):
            b, t = max(((b, t) for b in (.3, .45, .6, .8, 1, 1.3) for t in (.4, .5, .6, .667, .75, .85)), key=lambda z: gains(tu["P"][:, i], tu["Y"], *z)[0].mean()); G[m] = gains(P[:, i], Y, b, t); z = [v.mean() for v in G[m]]
            print(f"{m:34}{b:6} {t:5} | {z[0]:+.3f} {z[1]:.3f} | {z[2]:.3f} | {z[3]:.3f}")
        for a, b in (("limit that can be reached", "STRONG usual method"), ("STRONG usual method", "time + copies (earlier textbook)"), ("my delays (earlier)", "STRONG usual method"), ("told each copied statement", "limit that can be reached")):
            print(f"  {a} minus {b}: " + "  ".join(f"{nm} {(x := G[a][j] - G[b][j]).mean():+.3f} [{np.percentile(B := x[g.integers(0, n, (10000, n))].mean(1), 2.5):+.3f}, {np.percentile(B, 97.5):+.3f}]" for nm, j in (("gain", 0), ("best guess", 2))))
