"""Exploratory: eight skills, one budget of labelled examples. Which skill to practise next?
Real handwritten digits (optdigits, TRAINING file only). Skill = a yes/no question about digits, some with blurred pictures, one with labels by chance (cannot be learned).
Learner: ridge regression on fixed random features. Deciding costs: rules that look at results pay for their check examples out of the same budget."""
import sys, numpy as np
import csv
from pathlib import Path
HERE = Path(__file__).resolve().parent
def save(name, head, rows):
    with open(HERE / name, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows([[f"{x:.6f}" if isinstance(x, float) else x for x in r] for r in rows])
A = np.loadtxt(sys.argv[1], delimiter=","); X0, y0 = A[:, :64] / 16, A[:, 64].astype(int); SEEDS = int(sys.argv[2]); BATCH = 20; SKILLS = 8; CHECK = .3; EPS = 1e-9
def skills(g):
    out = []
    for i in range(SKILLS):
        d = g.permutation(10); k = [1, 1, 2, 3, 5, 5, 5, 5][i]; pos, neg = d[:k], d[k:2*k]; out.append((pos, neg, [0, 0, .2, .3, 0, .3, .6, 0][i], i == 7))
    return [out[i] for i in g.permutation(SKILLS)]
def pool(sk, g, B, idx):
    pos, neg, noise, chance = sk; ok = idx[np.isin(y0[idx], np.r_[pos, neg])]; ok = g.permutation(ok); x = X0[ok] + noise * g.standard_normal((len(ok), 64)); y = np.where(np.isin(y0[ok], pos), 1., -1.)
    if chance: y = g.choice([-1., 1.], len(y))
    return np.c_[np.maximum(x @ B[0] + B[1], 0), np.ones(len(x))], y
class Learner:
    def __init__(s, P, T, check): s.P, s.T, s.c, s.n, s.m, s.v = P, T, check, 0, 0, []; d = P[0].shape[1]; s.G = np.eye(d) * 3.; s.b = np.zeros(d); s.w = np.zeros(d); s.V = []
    def left(s): return len(s.P[1]) - s.n >= BATCH
    def practise(s):
        x, y = s.P[0][s.n:s.n+BATCH], s.P[1][s.n:s.n+BATCH]; s.n += BATCH; k = round(BATCH * (1 - max(s.c, 0)))
        if s.c < 0:                                  # free check: guess the new batch first, then learn from all of it; last three batches count
            s.V.append(((np.sign(x @ s.w + EPS) == y)).sum()); q = s.V[-3:]; s.v.append((sum(q) + 1) / (len(q) * BATCH + 2))
        s.G += x[:k].T @ x[:k]; s.b += x[:k].T @ y[:k]; s.w = np.linalg.solve(s.G, s.b)
        if s.c > 0: s.V.append((x[k:], y[k:])); vx, vy = (np.concatenate(q) for q in zip(*s.V)); r = (np.sign(vx @ s.w) == vy); s.v.append((r.sum() + 1) / (len(r) + 2))
    def score(s): return (np.sign(s.T[0] @ s.w + EPS) == s.T[1]).mean()
def curve(v):
    """expected gain of the next batch from a usual learning curve: error = floor + a / sqrt(batches), fitted by least squares"""
    e = 1 - np.array(v); n = np.arange(1, len(e) + 1); z = n ** -.5; a = max(0., np.cov(z, e, bias=True)[0, 1] / (z.var() + EPS)) if len(e) > 1 else .3; a = (a * len(e) + .3 * 2) / (len(e) + 2); return a * (n[-1] ** -.5 - (n[-1] + 1) ** -.5)
def run(name, Ps, Ts, budget, g, true=None):
    free = name.endswith(" (free check)"); name = name.replace(" (free check)", "")
    L = [Learner(P, T, 0 if name in ("equal shares", "chance", "all known afterwards") else -1 if free else CHECK) for P, T in zip(Ps, Ts)]; used = 0; start = 2 if name != "all known afterwards" else 1; pulls = 0
    while used + BATCH <= budget:
        can = [i for i, l in enumerate(L) if l.left()]; low = [i for i in can if L[i].n < start * BATCH]
        if low: i = low[0]
        elif name in ("equal shares", "equal shares, but with check examples"): i = min(can, key=lambda i: L[i].n)
        elif name == "chance": i = g.choice(can)
        elif name == "weakest skill first": i = min(can, key=lambda i: L[i].v[-1])
        elif name == "where progress was seen": i = g.choice(can) if g.random() < .2 else max(can, key=lambda i: L[i].v[-1] - np.mean(L[i].v[-4:-1]))
        elif name == "usual learning curve": i = max(can, key=lambda i: curve(L[i].v))
        elif name == "weakest, unless stuck": i = min(can, key=lambda i: L[i].v[-1] + 9 * (len(L[i].v) >= 5 and L[i].v[-1] < .6))
        else: i = max(can, key=lambda i: max((true[i][k] - true[i][L[i].n // BATCH]) / (k - L[i].n // BATCH) for k in range(L[i].n // BATCH + 1, len(true[i]))) if L[i].n // BATCH + 1 < len(true[i]) else -9)
        L[i].practise(); used += BATCH
    return np.mean([l.score() for l in L]), min(l.score() for i, l in enumerate(L) if not Ps[i][2]), [l.n for l in L]
RULES = ["equal shares", "chance", "equal shares, but with check examples", "weakest skill first", "weakest, unless stuck", "where progress was seen", "usual learning curve", "weakest skill first (free check)", "weakest, unless stuck (free check)", "where progress was seen (free check)", "usual learning curve (free check)", "all known afterwards"]
if __name__ == "__main__":
    R = {}
    for s in range(SEEDS):
        g = np.random.default_rng([111, s]); idx = g.permutation(len(y0)); B = (g.standard_normal((64, 100)) * .4, g.standard_normal(100) * .5); sk = skills(g); Ps = [pool(k, g, B, idx[:2600]) + (k[3],) for k in sk]; Ts = [pool(k, g, B, idx[2600:]) for k in sk]
        for budget in (640, 1600, 3200):
            true = []
            for P, T in zip(Ps, Ts):
                l = Learner(P, T, 0); c = [.5]
                while l.left() and l.n < budget: l.practise(); c.append(l.score())
                true.append(c)
            for r in RULES: R.setdefault((budget, r), []).append(run(r, Ps, Ts, budget, np.random.default_rng([s, 5]), true)[:2])
    for b in (640, 1600, 3200):
        print(f"\nbudget {b} examples, {SEEDS} sets of 8 skills | mean share correct | difference from equal shares, points (95%) | weakest learnable skill"); e = np.array(R[b, "equal shares"])
        for r in RULES: v = np.array(R[b, r]); d = (v[:, 0] - e[:, 0]) * 100; print(f"{r:40} {v[:,0].mean()*100:6.2f} | {d.mean():+6.2f} [{d.mean()-1.96*d.std(ddof=1)/SEEDS**.5:+.2f}, {d.mean()+1.96*d.std(ddof=1)/SEEDS**.5:+.2f}] | {v[:,1].mean()*100:6.2f}")
    save("rows_skills.csv", ["budget", "rule", "skill_set", "mean_correct", "weakest_learnable"], [(b, r, i, float(x[0]), float(x[1])) for (b, r), v in R.items() for i, x in enumerate(v)])
