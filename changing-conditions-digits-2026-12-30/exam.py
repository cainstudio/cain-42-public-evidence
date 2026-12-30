"""Directive 115 with 111, row W34. One agent, changing conditions, answers that come late, "I do not know" allowed.
exam.py FILE SEED FIRST COUNT > rows : one row per stream, agent, case (0 start, 1 old goes on, 2 old with a small change, 3 old returns, 4 really new) and hidden (1 = the change is only in the answers):
stream, agent, case, hidden, answers, right, points if a wrong answer costs 1, points if 3; and one row with case "e80": share wrong among the 80% surest answers of the stream.
All methods are known ones: ridge regression on random features, fixed share, calibration by one number, nearest neighbour, comparison of means."""
import sys, numpy as np
A = np.loadtxt(sys.argv[1], delimiter=","); X0, y0 = A[:, :64] / 16, A[:, 64].astype(int); B, D, K = 20, 150, 10
def ways(g):
    p, q = g.permutation(64), g.permutation(10); I = np.arange(64).reshape(8, 8)
    return [lambda x, y: (x, y), lambda x, y: (x[:, np.rot90(I).ravel()], y), lambda x, y: (x[:, I[:, ::-1].ravel()], y), lambda x, y: (1 - x, y), lambda x, y: (x[:, p], y), lambda x, y: (x, (y + 1) % 10), lambda x, y: (x, q[y]), lambda x, y: (x[:, I.T.ravel()], y)]
def soft(z): z = np.exp(4 * (z - z.max(1, keepdims=True))); return z / z.sum(1, keepdims=True)
class Model:
    """ridge regression on fixed random features; old examples can fade"""
    def __init__(s, fade=1.): s.G, s.b, s.f, s.n = np.eye(D) * 2., np.zeros((D, K)), fade, 0; s.w = s.b.copy()
    def learn(s, x, t): s.G = s.f * s.G + x.T @ x + (1 - s.f) * 2 * np.eye(D); s.b = s.f * s.b + x.T @ t; s.w = np.linalg.solve(s.G, s.b); s.n += len(x)
    def p(s, x): return soft(x @ s.w) if s.n else np.full((len(x), K), 1 / K)
like = lambda p, y: np.log(np.maximum(.02 / K + .98 * p[np.arange(len(y)), y], 1e-9)).sum()
class Always:
    def __init__(s, fade): s.m = Model(fade)
    def p(s, x): return s.m.p(x)
    def learn(s, x, y, t): s.m.learn(x, t)
class Never(Always):
    def learn(s, x, y, t):
        if s.m.n < 600: s.m.learn(x, t)
class Alarm(Always):
    """starts again when the last batch is much worse than usual"""
    def __init__(s): super().__init__(1.); s.h = []
    def learn(s, x, y, t):
        r = (s.m.p(x).argmax(1) == y).mean()
        if len(s.h) >= 5 and r < np.mean(s.h[-10:]) - .3: s.m, s.h = Model(), []
        s.h.append(r); s.m.learn(x, t)
class Library:
    """older models are kept; share of trust by how well each foretold the last batches (fixed share). A fresh model is always among them; only the most trusted one learns"""
    def __init__(s, share=.05, most=12): s.M, s.w, s.a, s.most = [Model()], np.array([1.]), share, most
    def p(s, x): return sum(w * m.p(x) for w, m in zip(s.w, s.M))
    def learn(s, x, y, t):
        l = np.log(s.w) + [like(m.p(x), y) for m in s.M]; w = np.exp(l - l.max()); w /= w.sum(); i = int(w.argmax())
        if s.M[i].n == 0 and len(s.M) < s.most: s.M.append(Model()); w = np.append(w, 0)
        s.M[i].learn(x, t); s.w = (1 - s.a) * w + s.a / len(w)
class Known:
    """limit: is told the condition of every batch"""
    def __init__(s): s.M = {}
    def p(s, x): return s.M.setdefault(s.c, Model()).p(x)
    def learn(s, x, y, t): s.M.setdefault(s.last, Model()).learn(x, t)
SH = np.array([.5, 1, 1.5, 2, 3, 4, 6])
def sharpen(p, a): q = np.maximum(p, 1e-9) ** a; return q / q.sum(1, keepdims=True)
class Honest:
    """wraps an agent; its probabilities are raised to the power that would have been best so far (older batches fade)"""
    def __init__(s, a): s.a, s.s = a, np.zeros(len(SH)); s.s[1] = 1
    def p(s, x): s.q = s.a.p(x); return sharpen(s.q, SH[s.s.argmax()])
    def learn(s, x, y, t): s.s = .97 * s.s + [like(sharpen(s.q, a), y) for a in SH]; s.a.learn(x, y, t)
class Sees(Library):
    """like Library, and every model also knows how its own pictures look (mean and spread of each feature); pictures of the new batch move the trust before any label is known"""
    def __init__(s, power=.1): super().__init__(); s.I = [None]; s.power = power
    def look(s, x):
        r = []
        for i in s.I:
            if i is None: r.append(np.nan); continue
            n, m, q = i; v = np.maximum(q / n - (m / n) ** 2, 1e-4); d = x.mean(0) - m / n; r.append(-.5 * (d * d / (v * (1 / len(x) + 1 / n)))[:-1].mean())
        r = np.array(r); r[np.isnan(r)] = -4.; return r            # a fresh model: "looks like nothing known"
    def p(s, x): l = np.log(np.maximum(s.w, 1e-12)) + s.power * 100 * s.look(x) / 10; w = np.exp(l - l.max()); s.v = w / w.sum(); return sum(w * m.p(x) for w, m in zip(s.v, s.M))
    def learn(s, x, y, t):
        l = np.log(np.maximum(s.v, 1e-12)) + [like(m.p(x), y) for m in s.M]; w = np.exp(l - l.max()); w /= w.sum(); i = int(w.argmax())
        if s.M[i].n == 0 and len(s.M) < s.most: s.M.append(Model()); s.I.append(None); w = np.append(w, 0)
        s.M[i].learn(x, t); a = s.I[i] or (0, 0, 0); s.I[i] = (a[0] + len(x), a[1] + x.sum(0), a[2] + (x * x).sum(0)); s.w = (1 - s.a) * w + s.a / len(w)
LATE, FEW = 3, 5
class Late(Honest):
    """answers for a batch come LATE batches later; what the agent thought of it is worked out again just before learning from it"""
    def learn(s, x, y, t): Honest.p(s, x); Honest.learn(s, x, y, t)
class LateKnown(Late):
    def p(s, x): s.a.c = s.c; return Honest.p(s, x)
    def learn(s, x, y, t): s.a.c = s.a.last = s.last; super().learn(x, y, t)
class Doubt(Always):
    """starts again when its own mean confidence in a batch falls below limit times the usual one; answers still to come from before are not used"""
    def __init__(s, limit): super().__init__(1.); s.l, s.h, s.skip, s.fresh = limit, [], 0, True
    def p(s, x):
        q = s.m.p(x)
        if s.fresh:
            v = q.max(1).mean()
            if len(s.h) >= 8 and v < s.l * np.mean(s.h[-10:]): s.m, s.h, s.skip = Model(), [], LATE; q = s.m.p(x)
            elif s.m.n: s.h.append(v)
        return q
    def learn(s, x, y, t):
        if s.skip: s.skip -= 1
        else: s.m.learn(x, t)
class LateDoubt(Late):
    def learn(s, *z): s.a.fresh = False; super().learn(*z); s.a.fresh = True
def stream(seed):
    g = np.random.default_rng([*np.atleast_1d(seed)]); W = ways(g); P = np.c_[g.standard_normal((64, D - 1)) * .5]; o = g.uniform(-1, 1, D - 1); f = lambda x: np.c_[np.maximum((x - .3) @ P + o, 0), np.ones(len(x))] / 4
    a, b, c, d, e = g.permutation(8)[:5]; plan = [(a, 0), (b, 0), (a, 0), (a, 1), (c, 0), (b, 0), (b, 1), (d, 0), (a, 0), (e, 0), (c, 0)]; seen, last = set(), None; todo = {q: list(g.permutation(len(X0))) for q in (a, b, c, d, e)}      # within a condition no picture comes twice
    for c, z in plan:
        kind = "old, small change" if z else "old returns" if c in seen else "really new"; seen.add(c)
        for k in range(int(g.integers(15, 30))): i = [todo[c].pop() for _ in range(B)]; x, y = W[c](X0[i], y0[i]); yield f(x + .15 * z * g.standard_normal(x.shape)), y, (c, z), "old goes on" if k >= FEW else kind if last is not None else "start"
        last = c
def play(agents, seeds):
    out = {}
    for s in seeds:
        A = {n: m() for n, m in agents.items()}; wait = []
        for x, y, c, kind in stream(s):
            if len(wait) == LATE:
                q = wait.pop(0)
                for a in A.values(): a.last = q[3]; a.learn(*q[:3])
            for n, a in A.items(): a.c = c; p = a.p(x); out.setdefault((n, s), []).append(np.c_[p.max(1), p.argmax(1) == y, np.full(B, CASES.index(kind))])
            wait.append((x, y, np.eye(K)[y], c))
    return {k: np.concatenate(v) for k, v in out.items()}
CASES = ["start", "old goes on", "old, small change", "old returns", "really new"]
def pts(z, c): return np.where(z[:, 0] > c / (1 + c), np.where(z[:, 1] > 0, 1., -c), 0).mean()
class Near(Library):
    """known rule: distance from the new pictures to the nearest known ones (200 kept per condition). Nearer than limit times the usual distance: that condition's model alone. Otherwise new: a fresh model, which knows nothing and so refuses"""
    def __init__(s, limit): s.l, s.M, s.X, s.u = limit, [], [], []
    def which(s, x):
        d = [np.sqrt(np.maximum((x * x).sum(1)[:, None] + (X * X).sum(1) - 2 * x @ X.T, 0)).min(1).mean() / u for X, u in zip(s.X, s.u)]
        return int(np.argmin(d)) if d and min(d) < s.l else -1
    def p(s, x): i = s.which(x); return s.M[i].p(x) if i >= 0 else np.full((len(x), K), 1 / K)
    def learn(s, x, y, t):
        i = s.which(x)
        if i < 0: s.M.append(Model()); s.X.append(x); s.u.append(0); i = len(s.M) - 1
        else: s.X[i] = np.r_[s.X[i], x][-200:]
        X = s.X[i]; h = len(X) // 2; s.u[i] = np.sqrt(np.maximum((X[:h] ** 2).sum(1)[:, None] + (X[h:] ** 2).sum(1) - 2 * X[:h] @ X[h:].T, 0)).min(1).mean(); s.M[i].learn(x, t)

AG = {"always learns, fades": lambda: Late(Always(.9)), "alarm on errors": lambda: Late(Alarm()), "alarm on own doubt": lambda: LateDoubt(Doubt(.8)), "library": lambda: Late(Library()), "nearest known pictures": lambda: Late(Near(1.35)), "library that looks": lambda: Late(Sees()), "told the condition": lambda: LateKnown(Known())}
if __name__ == "__main__":
    seed, first, count = map(int, sys.argv[2:5])
    for s in range(first, first + count):
        hid = np.concatenate([np.full(B, c[0] in (5, 6)) for _, _, c, _ in stream((seed, s))])
        for n, z in play(AG, [(seed, s)]).items():
            for k in range(5):
                for h in (0, 1):
                    m = z[(z[:, 2] == k) & (hid == h)]
                    if len(m): print(s, n[0], k, h, len(m), int(m[:, 1].sum()), repr(float(pts(m, 1) * len(m))), repr(float(pts(m, 3) * len(m))), sep=";")
            print(s, n[0], "e80", "", "", "", repr(float(1 - z[np.argsort(-z[:, 0], kind="stable")][:int(.8 * len(z)), 1].mean())), "", sep=";", flush=True)
