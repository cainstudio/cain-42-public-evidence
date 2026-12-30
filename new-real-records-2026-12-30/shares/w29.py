"""Exam of W29 part A: do shares learned on seven OLD sets help on NEW sources? Descriptive, no verdict. Everything learned is fixed in FIXED.json before any new file exists.
w29.py fix | run RECORD... | count ROWS.csv"""
import csv, itertools, json, math, sys
from pathlib import Path
import numpy as np
import methods, newsets as N
H = Path(__file__).resolve().parent; OUT = H / "w29-rows"; FIX = H / "FIXED.json"
NAMES = ["last value", "last season", "last value + season", "smoothing", "smoothing + trend", "Theta", "pooled regression"]; SEEN = dict(hourly=30, daily=14, weekly=10, monthly=15, quarterly=6, yearly=4)
A, B = [g.ravel() for g in np.meshgrid([.02, .05, .1, .2, .35, .5, .7, .9, .99], [.03, .1, .25, .5], indexing="ij")]
def m4comb(y, m, h):
    """the benchmark of the M4 competition: mean of simple, Holt and damped smoothing, on the series without its season"""
    n = len(y); s, mul = methods.seasonal(y, m); a, b = s[np.arange(n) % m], s[np.arange(n, n+h) % m]; z = y / a if mul else y - a; o = A * 0 + 1
    f = [methods.smooth(z, h, methods.SA, methods.SA * 0, methods.SA * 0 + 1, False)[0], methods.smooth(z, h, A, B, o)[0], np.mean([methods.smooth(z, h, A, B, o * .9)[0]], 0)]; f = np.mean(f, 0); return f * b if mul else f + b
def fix():
    """learned on the open half of the seven old sets, starting points 0 and 1 (as in learnable.py)"""
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()): import learnable as L
    S = list(L.SETS); assert L.NAMES == NAMES; D = {s: [L.data(s, o) for o in (0, 1)] for s in S}; e = lambda s, w: np.mean([abs(np.einsum("nmh,m->nh", f, w) - y).mean() for f, y in D[s]]); med = {s: np.mean([abs(np.median(f, 1) - y).mean() for f, y in D[s]]) for s in S}
    sub = [c for k in range(1, 8) for c in itertools.combinations(range(7), k)]; best = min(sub, key=lambda c: np.mean([e(s, np.isin(range(7), c) / len(c)) / med[s] for s in S]))
    three = [L.weights(list(c), steps=200) for c in itertools.combinations(S, 3)]; one = [L.weights([s]) for s in S]; width = np.quantile(np.concatenate([g for s in S for f, y in D[s] for g in [np.resize(abs(np.median(f, 1) - y)[:, :6].ravel(), 2000)]]), .8)
    FIX.write_text(json.dumps({"shares from 7 old sets": L.weights(S).round(4).tolist(), "shares from 3 old sets (35 choices)": [w.round(4).tolist() for w in three], "shares from 1 old set (7 choices)": [w.round(4).tolist() for w in one], "best equal subset on the old sets": [NAMES[i] for i in best], "half width of the 80% range, scaled": round(float(width), 3)}, indent=0)); print(FIX.read_text()[:300])
def ways(F, fixed):
    """F: series x methods x steps -> {way: list of forecasts, errors of a list are averaged}"""
    mix = lambda w: np.einsum("nmh,m->nh", F, np.array(w) / np.sum(w)); eq = lambda k: mix([n in k for n in NAMES]); D = {n: [F[:, i]] for i, n in enumerate(NAMES)}
    D |= {"plain mean": [F.mean(1)], "median": [np.median(F, 1)], "mean of the methods that know the season": [eq(NAMES[1:])], "best equal subset on the old sets": [eq(fixed["best equal subset on the old sets"])]}
    for k in ("shares from 7 old sets",): D[k] = [mix(fixed[k])]
    for k in ("shares from 3 old sets (35 choices)", "shares from 1 old set (7 choices)"): D[k] = [mix(w) for w in fixed[k]]
    return D
def record(series, f, fixed):
    """rows (way, mean scaled error) and the share of values inside the passed-on range. Every start sees only the values before it"""
    m, h = N.SEASON[f], N.AHEAD[f]; E, IN = {}, []                          # E: way -> starts x series
    for k in range(N.STARTS, 0, -1):
        P = [y[:len(y) - h * k] for _, y in series]; Y = np.array([y[len(y) - h * k:][:h] for _, y in series]); S = np.array([abs(p[m:] - p[:-m]).mean() for p in P])[:, None]; R = methods.pooled(P, m, h, SEEN[f]); B_ = [methods.basic(p, m, h) for p in P]
        F = np.array([[b[n] for n in NAMES[:-1]] + [r] for b, r in zip(B_, R)]); D = ways(F, fixed); D["M4 combination"] = [np.array([m4comb(p, m, h) for p in P])]
        for w, L in D.items(): E.setdefault(w, []).append(np.mean([abs((g - Y) / S).mean(1) for g in L], 0))
        IN.append((abs(np.median(F, 1) - Y) / S <= fixed["half width of the 80% range, scaled"]).mean())
    E = {w: np.array(v) for w, v in E.items()}; a = E[MAIN]; both = lambda b: np.divide(a - b, a + b, out=np.zeros_like(a), where=a + b > 0)
    return {w: float(v.mean()) for w, v in E.items()}, float(np.mean(IN)), {b: float(both(E[b]).mean()) for b in RIVALS}, {w: float((E[w].sum(0) / E[w].sum()).max()) for w in (MAIN, RIVALS[0])}
def run(recs):
    fixed = json.loads(FIX.read_text()); OUT.mkdir(exist_ok=True)
    for r in recs:
        s, rep = N.load(r); src, f = N.RECORDS[r]; p = OUT / f"{r}.json"
        if p.exists(): raise SystemExit(f"{r} has been run already")
        e, inside, bound, big = record(s, f, fixed) if s else ({}, None, {}, {}); p.write_text(json.dumps({"report": rep, "error": e, "in range": inside, "bounded": bound, "largest share of one series": big}, indent=0)); print(rep, flush=True)
def tq(df, p=.975): x = np.linspace(-80, 80, 1600001); d = (1 + x * x / df) ** (-(df + 1) / 2); c = np.cumsum(d); return float(x[np.searchsorted(c / c[-1], p)])
MAIN = "shares from 7 old sets"; RIVALS = ["best equal subset on the old sets", "mean of the methods that know the season", "M4 combination", "Theta", "plain mean", "median", "shares from 3 old sets (35 choices)", "shares from 1 old set (7 choices)"]
def count(files):
    """per record: per cent more error than the rival; records of one source averaged; the unit is the source"""
    J = [json.loads(Path(p).read_text()) for p in files]; J = [j for j in J if j["error"]]; out = []
    for b in RIVALS:
        S = {}; [S.setdefault(j["report"]["source"], []).append((j["error"][MAIN] / j["error"][b] - 1) * 100) for j in J]; d = np.array([np.mean(v) for v in S.values()]); n = len(d); w = tq(n - 1) * d.std(ddof=1) / n**.5 if n > 1 else math.nan; out.append((b, n, d.mean(), d.mean() - w, d.mean() + w, int((d < 0).sum())))
    I = {}; [I.setdefault(j["report"]["source"], []).append(j["in range"]) for j in J]; return out, {k: float(np.mean(v)) for k, v in I.items()}
def bounded(files):
    """second line: (a - b) / (a + b) per series and start, between -1 and 1, so that no single series can decide; averaged over series, starts, records, sources"""
    J = [json.loads(Path(p).read_text()) for p in files]; J = [j for j in J if j["error"]]; out = {}
    for b in RIVALS:
        S = {}; [S.setdefault(j["report"]["source"], []).append(j["bounded"][b]) for j in J]; d = np.array([np.mean(v) for v in S.values()]); n = len(d); w = tq(n - 1) * d.std(ddof=1) / n**.5 if n > 1 else math.nan; out[b] = (n, float(d.mean()), float(d.mean() - w), float(d.mean() + w), int((d < 0).sum()))
    return out, {j["report"]["record"]: j["largest share of one series"][MAIN] for j in J}
def word(first, second): return "gain in both lines" if first < 0 and second < 0 else "loss in both lines" if first > 0 and second > 0 else "the lines disagree: no gain"
if __name__ == "__main__":
    c, a = sys.argv[1], sys.argv[2:]
    if c == "fix": fix()
    if c == "run": N.go(); run(map(int, a))
    if c == "count":
        o, i = count(sorted(OUT.glob("*.json"))); print(f"{MAIN}, per cent more error than the rival; below 0 is better")
        q, big = bounded(sorted(OUT.glob("*.json")))
        for b, n, d, lo, hi, k in o: x = q[b]; print(f"  {b:42} {d:+.1f} ({lo:+.1f} to {hi:+.1f}), better in {k} of {n} sources | bounded {x[1]:+.4f} ({x[2]:+.4f} to {x[3]:+.4f}), better in {x[4]} | {word(d, x[1])}")
        print("largest share of one series in the error of a record:", {k: round(v, 2) for k, v in big.items()})
        print("values inside the passed-on 80% range:", {k: round(v, 2) for k, v in i.items()})
