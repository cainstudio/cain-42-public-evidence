"""Chances of events over a whole stretch of time: several ways, same middle forecast, same data. futures.py [SET...]"""
import sys, warnings, numpy as np
warnings.filterwarnings("ignore", "Mean of empty slice")
SETS = ["tourism_monthly", "hospital", "fred_md", "cif_2016", "nn5_weekly", "traffic_weekly", "electricity_weekly"]; EVAL = 4; GRID = "grid2" if "second" in sys.argv else "grid"; APART = "apart" in sys.argv          # second middle forecast; past windows that do not overlap
EVENTS = ("above last year's highest of these weeks", "above the highest of the last year", "below the lowest of the last year", "mean above last year's of these weeks")
def limits(last, h):                       # last: (..., m) -> four limits, known at the start
    a = last[..., :h]; return np.stack([a.max(-1), last.max(-1), last.min(-1), a.mean(-1)], -1)
def margins(path, L):                      # path (..., h), L (..., 4) -> how far beyond the limit, > 0 means that the event happens
    return np.stack([path.max(-1) - L[..., 0], path.max(-1) - L[..., 1], L[..., 2] - path.min(-1), path.mean(-1) - L[..., 3]], -1)
sig = lambda x: 1 / (1 + np.exp(-np.clip(x, -30, 30)))
def logit_fit(X, y, ridge=1.):
    w = np.zeros(X.shape[1])
    for _ in range(25):
        p = sig(X @ w); g = X.T @ (p - y) + ridge * w; H = (X * (p * (1 - p) + 1e-9)[:, None]).T @ X + ridge * np.eye(len(w)); d = np.linalg.solve(H, g); w -= d
        if abs(d).max() < 1e-6: break
    return w
def chances(G, k, seed=1):
    """all ways for judged starting point k; uses only windows that ENDED before it. Returns {way: (series, 4)} and what happened"""
    f, Y, last, sc, h, step = G["f"], G["y"], G["last"], G["scale"], int(G["h"]), int(G["step"]); j0 = k * h // step; P = slice(j0 + h // step, j0 + h // step + 24)
    L = limits(last, h); Z = (margins(Y, L) > 0).astype(float); Z[np.isnan(sc)] = np.nan; f0, L0, s0 = f[:, j0], L[:, j0], sc[:, j0]; n = len(f0); out = {}; truth = Z[:, j0]
    E = (Y[:, P] - f[:, P]) / sc[:, P, None]; good = ~np.isnan(E).any(-1); good = good & (np.arange(E.shape[1]) % (h // step) == 0) if APART else good; cnt = good.sum(1)
    past = np.where(good[..., None], Z[:, P], np.nan); mean_all = np.nanmean(past, (0, 1)); rate = (np.nansum(past, 1) + 4 * mean_all) / (cnt[:, None] + 4)
    out["how often before"] = rate; out["middle forecast alone"] = np.where(margins(f0, L0) > 0, .9, .1)
    size = np.sqrt((np.nansum(E**2, (1, 2)) + 4 * h * np.nanmean(E**2)) / (cnt * h + 4 * h)); own = np.sqrt(np.nanmean(E**2, 2)); bank = (E / size[:, None, None])[good]; rng = np.random.default_rng(seed)
    def share(paths, i): return (margins(paths, L0[i]) > 0).mean(0)
    A, B, C, I = [], [], [], []
    for i in range(n):
        e = E[i][good[i]] if cnt[i] else np.zeros((1, h)); e = np.concatenate([e, bank[rng.integers(0, len(bank), 4)] * size[i]]); A.append(share(f0[i] + e * s0[i], i))
        b = bank[rng.integers(0, len(bank), 1000)] * size[i]; B.append(share(f0[i] + b * s0[i], i))
        t = np.take_along_axis(b, np.argsort(rng.random(b.shape), 0), 0); I.append(share(f0[i] + t * s0[i], i))        # the same errors for each step, but steps mixed: independent steps
        C.append((share(f0[i] + b * s0[i], i) + A[-1]) / 2)
    out["futures: own past errors"] = np.array(A); out["steps as if independent"] = np.array(I); out["futures: errors of all series"] = np.array(B); out["futures: own and all"] = np.array(C)
    M = margins(f, L) / (sc[..., None] * size[:, None, None]); lr = np.log(rate / (1 - rate)); X0, D = [], np.zeros((n, 4))                    # direct rule: no futures, logistic regression on the margin of the middle forecast
    for q in range(4):
        x = np.stack([M[:, P, q], np.repeat(lr[:, None, q], M[:, P].shape[1], 1), np.ones(M[:, P, q].shape)], -1)[good]; w = logit_fit(np.clip(x, -20, 20), past[..., q][good]); D[:, q] = sig(np.clip(np.stack([M[:, j0, q], lr[:, q], np.ones(n)], -1), -20, 20) @ w)
    out["direct rule, no futures"] = D
    # stronger direct rule: the middle forecast is first corrected by the series' own mean error, as known at each starting point; logistic regression on margin and frequency
    J = f.shape[1]; e_all = (Y - f) / sc[..., None]; e_all[np.isnan(e_all).any(-1)] = np.nan; g, sz = f.copy(), np.full(f.shape[:2], np.nan)
    for j in range(j0, J):
        w = e_all[:, j + h // step:j + h // step + 24]
        if w.shape[1] < 1: continue
        c = (~np.isnan(w[..., 0])).sum(1); mu = np.nansum(w, 1) / (c[:, None] + 2); v = np.nansum((w - mu[:, None])**2, (1, 2)); sz[:, j] = np.sqrt((v + 4 * h * np.nanmean(e_all[:, P]**2)) / (c * h + 4 * h)); g[:, j] = f[:, j] + mu * sc[:, j, None]
    M2 = margins(g, L) / (sc * sz)[..., None]; D2 = np.zeros((n, 4)); g2 = good & ~np.isnan(sz[:, P])
    for q in range(4):
        x = np.stack([M2[:, P, q], np.repeat(lr[:, None, q], M2[:, P].shape[1], 1), np.ones(M2[:, P, q].shape)], -1)[g2]; w = logit_fit(np.clip(x, -20, 20), past[..., q][g2]); D2[:, q] = sig(np.clip(np.stack([M2[:, j0, q], lr[:, q], np.ones(n)], -1), -20, 20) @ w)
    out["direct rule, own bias corrected"] = D2
    # one bell curve for the whole stretch per event: own past misses of the margin itself, no path needed
    dm = ((margins(Y, L) - margins(f, L)) / sc[..., None])[:, P]; dm = np.where(good[..., None], dm, np.nan); m0 = np.nansum(dm, 1) / (cnt[:, None] + 1); sd = np.sqrt((np.nansum((dm - m0[:, None])**2, 1) + 4 * np.nanmean(dm**2, (0, 1))) / (cnt[:, None] + 4)); u = (margins(f0, L0) / s0[:, None] + m0) / sd; out["bell curve of own past misses"] = .5 * (1 + np.vectorize(__import__("math").erf)(u / 2**.5))
    out["direct and futures, mean"] = (D + out["futures: own and all"]) / 2
    return {a: np.clip(p, .01, .99) for a, p in out.items()}, truth
def ece(p, z): b = np.minimum((p * 10).astype(int), 9); return sum(abs(p[b == i].mean() - z[b == i].mean()) * (b == i).mean() for i in range(10) if (b == i).any())
if __name__ == "__main__":
    S = [x for x in sys.argv[1:] if x in SETS] or SETS; R = {}; base = []
    for s in S:
        G = np.load(f"{GRID}_{s}.npz"); T = [chances(G, k) for k in range(EVAL)]; z = np.stack([t for _, t in T]); base.append(z.mean((0, 1)))
        for w in T[0][0]: p = np.stack([c[w] for c, _ in T]); R.setdefault(w, []).append(((p - z)**2).mean((0, 1)).tolist() + [((p - z)**2).mean(), -(z * np.log(p) + (1 - z) * np.log(1 - p)).mean(), ece(p.ravel(), z.ravel())])
    print("how often the events happened:", *(f"{s} {np.round(b, 2)}" for s, b in zip(S, base)), sep="\n  "); ref = np.array(R["how often before"])
    print(f"{'Brier score, less is better':32}", *(s[:9].rjust(9) for s in S), "    mean  better than 'how often before'  log  miscalibration | per event")
    for w, r in R.items(): r = np.array(r); print(f"{w:32}", *(f"{x:9.4f}" for x in r[:, 4]), f"{r[:, 4].mean():9.4f} {100*(1 - r[:, 4].mean()/ref[:, 4].mean()):6.1f}%  in {int((r[:, 4] < ref[:, 4]).sum())} of {len(S)}  {r[:, 5].mean():.3f}  {r[:, 6].mean():.3f} |", np.round(r[:, :4].mean(0), 3))
