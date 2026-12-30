"""Exam of row W32. prep(): forecasts on a grid of starting points; judge(): cost of warnings by chances. Nothing is tuned here.
exam.py ROWS.csv  counts the verdicts from the rows (one line per record: source, record, c, way, mean cost)."""
import sys, csv, math, numpy as np
sys.path.insert(0, "HOME_/d109"); import methods, futures as F
STEP = {24: 6, 14: 2, 12: 3, 8: 2, 6: 2, 4: 1}; EVAL, PAST = 3, 24; COSTS = (1, 3, 10)
def prep(series, m, h, EVAL=EVAL):
    """series: list of arrays, already chosen by the rule for the sets. The reference stretch is one season, or the whole seasons that cover the horizon if a season is shorter"""
    st = STEP[h]; W = m * math.ceil(h / m); J = EVAL * h // st + PAST; out = dict(f=[], y=[], last=[], scale=[]); left = {"gap inside": 0, "flat or too short": 0}
    for y in series:
        if np.isnan(y).any(): left["gap inside"] += 1; continue
        N = len(y); A = np.full((J, h), np.nan); Y = A.copy(); La = np.full((J, W), np.nan); sc = np.full(J, np.nan)
        for j in range(J):
            T = N - h - j * st
            if T < max(W, m + 2, 8): break
            p = y[max(0, T - max(6 * m, 60)):T]; q = np.abs(p[m:] - p[:-m]).mean()
            if not q > 1e-9 * (1 + np.abs(p).mean()): continue
            b = methods.basic(p, m, h); A[j] = (b["last season"] + b["smoothing + trend"] + b["Theta"]) / 3; Y[j] = y[T:T+h]; La[j] = y[T-W:T]; sc[j] = q
        if np.isnan(sc[[k * h // st for k in range(EVAL)]]).any(): left["flat or too short"] += 1; continue
        for k, v in zip(("f", "y", "last", "scale"), (A, Y, La, sc)): out[k].append(v)
    return dict({k: np.array(v) for k, v in out.items()}, m=m, h=h, step=st), left
def judge(G, EVAL=EVAL):
    """mean cost per way and per c, needless warning 1, right warning 0, missed event c; Brier; how often the events happened"""
    from claim import share
    r = G["h"] // G["step"]; full = ~np.isnan((G["y"] - G["f"]) / G["scale"][..., None]).any(-1); K = [k for k in range(EVAL) if full[:, (k + 1) * r:(k + 1) * r + PAST].sum() >= 30]      # a starting point needs 30 finished past windows in the record
    if not K: return [], None, 0
    T = [F.chances(G, k) for k in K]; z = np.stack([t for _, t in T]); rate = z.mean((0, 1)); use = (rate >= .05) & (rate <= .95); P = {w: np.stack([c[w] for c, _ in T]) for w in T[0][0]}; P["counted share of own misses"] = np.stack([share(G, k) for k in K]); R = []
    if not use.any(): return [], rate, len(K)
    for c in COSTS:
        C = 1 / (1 + c); R += [(c, "always or never", float(np.minimum(1 - rate, c * rate)[use].mean())), (c, "always or never, one choice for all events", float(min((1 - rate)[use].mean(), c * rate[use].mean())))]      # the better one per event, known only afterwards
        R += [(c, w, float(np.where(p > C, 1 - z, c * z)[..., use].mean())) for w, p in P.items()]
    return R + [("brier", w, float(((p - z)**2)[..., use].mean())) for w, p in P.items()], rate, len(K)
def quant(df, p):
    x = np.linspace(-80, 80, 1600001); d = (1 + x * x / df) ** (-(df + 1) / 2); c = np.cumsum(d); return float(x[np.searchsorted(c / c[-1], p)])
def count(rows, need=10):
    """records of one source are averaged first; the unit is the source. D1, then D2, then D3, each at 95%, the next one only if the one before is SUPPORTED"""
    S = {}; [S.setdefault((c, w), {}).setdefault(s, []).append(float(v)) for s, _, c, w, v in rows]; S = {k: {s: np.mean(v) for s, v in d.items()} for k, d in S.items()}; go = True; res = []
    for i, c in enumerate(COSTS, 1):
        a = S[str(c), "bell curve of own past misses"]; src = sorted(a); ci = []
        for b in ("always or never", "how often before"): d = np.array([a[s] - S[str(c), b][s] for s in src]); h = quant(len(d) - 1, .975) * d.std(ddof=1) / len(d)**.5; ci.append((d.mean(), d.mean() - h, d.mean() + h, int((d < 0).sum())))
        v = "NOT RUN, too few sources" if len(src) < need else "SUPPORTED" if all(x[2] < 0 for x in ci) else "CONTRADICTED" if any(x[1] > 0 for x in ci) else "NOT SHOWN"; txt = f"D{i} missed event costs {c}: " + "; ".join(f"against {b} {x[0]:+.3f} ({x[1]:+.3f} to {x[2]:+.3f}), better in {x[3]} of {len(src)}" for b, x in zip(("always/never", "counting"), ci))
        if v == "SUPPORTED" and any(-x[0] < .02 for x in ci): txt += " | too small to matter"
        res.append((v if go else f"no verdict, the claim before was not supported (would read {v})", txt)); go = go and v == "SUPPORTED"
    return res
if __name__ == "__main__":
    for v, t in count(list(csv.reader(open(sys.argv[1])))): print(v, "|", t)
