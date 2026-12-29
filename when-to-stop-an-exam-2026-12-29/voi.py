"""When does an exam know enough to decide? Directive 45, tests E02 and E15. Replay of finished records; no search is run again.
  voi.py tune   choose the settings on pilot 1 only -> SETTINGS.json
  voi.py test   use them on fusion test 1 and pilot 2 -> cells.json, printed report
A decision: replace a policy (parent) by a candidate? Both were scored on the same 24 tasks. The 24 paired differences are the population;
their mean is the TRUE gain, known exactly. An exam draws tasks from them with replacement, 4 at a time, at most 96.
Net value = true gain if accepted, else 0, minus price x tasks used."""
import gzip, json, sys
from pathlib import Path
import numpy as np
from scipy.special import ndtr
H = Path(__file__).resolve().parent; REC = H / "records"; STEP, TOP = 4, 96; NS = np.arange(STEP, TOP + 1, STEP)
PRICES = (0.0001, 0.0003, 0.0006); MAIN = 0.0003

def items(folder, per_run, seed):
    """(cluster, 24 differences) for candidates that differ from their parent; at most per_run a run, drawn at random"""
    rng = np.random.default_rng(seed); C, D = [], []
    for name, d in json.loads(gzip.open(REC / f"{folder}.json.gz").read()):       # public copy: the differences themselves; the search records stay private
        d = [np.array(x) for x in d]; num = [p for p in name.split("-") if p.isdigit()]
        for i in sorted(rng.choice(len(d), min(per_run, len(d)), replace=False)) if d else []: C.append(num[0]); D.append(d[i])
    return np.array(C), np.array(D)

def exams(D, reps, seed):
    """running mean and sum of squares after 4, 8 ... 96 tasks: arrays (decision, repeat, look)"""
    rng = np.random.default_rng(seed); x = np.take_along_axis(D[:, None, :], rng.integers(0, 24, (len(D), reps, TOP)), 2)
    m = np.cumsum(x, 2)[:, :, STEP - 1::STEP] / NS; q = np.cumsum(x * x, 2)[:, :, STEP - 1::STEP] - NS * m * m
    return m, np.maximum(q, 0)

def tval(m, q): return m / np.sqrt(np.maximum(q / (NS - 1) / NS, 1e-12))
def net(D, take, n, price): return D.mean(1)[:, None] * take - price * n            # (decision, repeat)

def fixed(E, n, z, P=None):
    """n tasks, accept if t > z; z = "belief": accept if the believed gain (same prior as below) is above 0"""
    if z == "belief": return belief(E, P)[0][:, :, n // STEP - 1] > 0, np.full(E[0].shape[:2], float(n))
    if n == 0: return np.full(E[0].shape[:2], z < 0), np.zeros(E[0].shape[:2])     # no exam: accept all or none
    k = n // STEP - 1; return tval(*E)[:, :, k] > z, np.full(E[0].shape[:2], float(n))

def first(stop):                                                                    # index of the first True on the last axis (last look always stops)
    stop = stop.copy(); stop[:, :, -1] = True; return stop.argmax(2)
def pick(a, k): return np.take_along_axis(a, k[:, :, None], 2)[:, :, 0]

def bound(E, low, high, start, top, z, t=None):
    """from `start` tasks on: refuse as soon as t < low, accept as soon as t > high; after `top` tasks accept if t > z"""
    t = tval(*E) if t is None else t; s = (t < low) | (t > high); s[:, :, :start // STEP - 1] = False; s[:, :, top // STEP - 1:] = True; k = first(s); v = pick(t, k)
    return np.where(v > high, True, np.where(v < low, False, v > z)), NS[k].astype(float)

def gain_of(mean, var, noise, k):
    """expected gain in decision value from k more tasks (normal model)"""
    sd = var / np.sqrt(var + noise / k); u = mean / sd
    return sd * np.exp(-u * u / 2) / np.sqrt(2 * np.pi) + mean * ndtr(u) - np.maximum(mean, 0)

def belief(E, P):
    m, q = E; s2 = (P["nu"] * P["s2"] + q) / (P["nu"] + NS - 1); w = 1 / P["tau2"] + NS / s2
    return (P["mu"] / P["tau2"] + NS * m / s2) / w, 1 / w, s2

def value(E, P, price):
    """stop when no further number of tasks is expected to repay its price; accept if the believed gain is above 0"""
    worth = lambda a, v, s, left: np.max([np.where(k <= left, gain_of(a, v, s, k) - price * k, -1) for k in (4, 8, 16, 32, 64, 92)], 0)
    if worth(P["mu"], P["tau2"], P["s2"], TOP) <= 0: return np.full(E[0].shape[:2], P["mu"] > 0), np.zeros(E[0].shape[:2])
    a, v, s2 = belief(E, P); k = first(worth(a, v, s2, TOP - NS) <= 0); return pick(a, k) > 0, NS[k].astype(float)

def prior(D):
    s2 = D.var(1, ddof=1); mu = D.mean(); tau2 = max(D.mean(1).var(), 1e-6)   # the true gain here IS the mean of the 24
    r = s2.var() / s2.mean() ** 2; return dict(mu=float(mu), tau2=float(tau2), s2=float(s2.mean()), nu=float(max(2 / r, 0.5)))

GRID_F = [(0, -1), (0, 0)] + [(n, z) for n in (4, 8, 12, 16, 24, 32, 48, 64, 96) for z in (-.5, 0, .25, .5, .75, 1, 1.25, 1.5, 2, "belief")]
GRID_B = [(a, b, start, top, z) for a in (-1, -.5, 0, .25, .5) for b in (1.5, 2, 2.5, 3) for start in (4, 8, 12) for top in (24, 48, 96) for z in (.5, 1, 1.5)]

def tune():
    C, D = items("pilot1", 12, 1); E = exams(D, 60, 2); out = dict(decisions=len(D), prior=prior(D), price={})
    t = tval(*E); part = lambda take, n: (float(net(D, take, n, 0).mean()), float(n.mean())); F = {g: part(*fixed(E, *g, out["prior"])) for g in GRID_F}; B = {g: part(*bound(E, *g, t)) for g in GRID_B}
    for p in PRICES:
        f, b = (max(T, key=lambda g: T[g][0] - p * T[g][1]) for T in (F, B))
        out["price"][str(p)] = dict(fixed=f, bound=b)
    (H / "SETTINGS.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out)); report("pilot1 (used for tuning, no evidence)", C, D, E, out)

def rules(E, S, p):
    s = S["price"][str(p)]; none = np.zeros(E[0].shape[:2])
    return {"never change": (none > 0, none), "CAIN exam: 16 tasks, 2 SE": fixed(E, 16, 2), "fixed exam, tuned": fixed(E, *s["fixed"], S["prior"]), "two limits, tuned": bound(E, *s["bound"]), "value of information": value(E, S["prior"], p)}

def by_cluster(C, x): return np.array([x[C == c].mean() for c in np.unique(C)])
def interval(d, level, B=20000, seed=9):
    r = np.random.default_rng(seed); m = d[r.integers(0, len(d), (B, len(d)))].mean(1); a = (1 - level) / 2; return float(d.mean()), *map(float, np.quantile(m, (a, 1 - a)))

def report(name, C, D, E, S):
    cells = {}; true = D.mean(1); print(f"\n{name}: {len(D)} decisions, {len(np.unique(C))} seeds; {np.mean(true > 0):.0%} of the candidates are truly better; noise of one task {np.sqrt(D.var(1).mean()):.2f}, spread of true gains {true.std():.2f}")
    for p in PRICES:
        R = rules(E, S, p); best = np.maximum(true, 0)[:, None] + np.zeros(E[0].shape[:2]); print(f" price {p}   knowing the truth for nothing: {best.mean():+.4f}")
        for k, (take, n) in R.items():
            v = net(D, take, n, p); cells[f"{p}|{k}"] = by_cluster(C, v.mean(1)).tolist()
            print(f"   {k:28s} net {v.mean():+.4f}  tasks {n.mean():5.1f}  accepted {take.mean():.0%}  wrong decisions {np.mean(take != (true > 0)[:, None]):.0%}")
        for other in ("fixed exam, tuned", "two limits, tuned", "CAIN exam: 16 tasks, 2 SE"):
            d = np.array(cells[f"{p}|value of information"]) - np.array(cells[f"{p}|{other}"]); print("      value of information - %s: %+.4f (97.5%% interval %+.4f to %+.4f)" % (other, *interval(d, .975)))
    return cells

def test():
    S = json.loads((H / "SETTINGS.json").read_text()); out = {}
    for folder, per, seed in (("fusion1", 10, 11), ("pilot2", 10, 21)):
        C, D = items(folder, per, seed); E = exams(D, 60, seed + 1); out[folder] = report(folder, C, D, E, S)
        D2 = D.mean(1)[:, None] + 2 * (D - D.mean(1)[:, None]); out[folder + ", noise doubled"] = report(folder + ", noise doubled (changed on purpose)", C, D2, exams(D2, 60, seed + 1), S)
        a, v, _ = belief(E, S["prior"]); pr = ndtr(a / np.sqrt(v))[:, :, 3]; y = (D.mean(1) > 0)[:, None] + np.zeros_like(pr); print(" stated certainty after 16 tasks (stated / observed):", ", ".join(f"{pr[g].mean():.2f}/{y[g].mean():.2f}" for g in [(pr >= lo) & (pr < lo + .2) for lo in (0, .2, .4, .6, .8)] if g.any()), f"; Brier {np.mean((pr - y) ** 2):.3f} against base rate {y.mean() * (1 - y.mean()):.3f}")
    (H / "cells.json").write_text(json.dumps(out) + "\n")
if __name__ == "__main__": {"tune": tune, "test": test}[sys.argv[1]]()
