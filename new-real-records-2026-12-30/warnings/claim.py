"""Superseded: one choice of always/never for all events; see first_look.py"""
"""Protect if the chance is above C = 1/(1+c). Cost per case; compared per set with the better of always and never (known only afterwards: a strong rival) and with other ways. Exploratory, open half."""
import numpy as np, futures as F
Cs = {1: .5, 3: .25, 10: 1/11}; WAY = {"bell curve": "bell curve of own past misses", "futures": "futures: own and all", "how often before": "how often before", "share": "counted share of own misses"}
def share(G, k):
    f, Y, last, sc, h, st = G["f"], G["y"], G["last"], G["scale"], int(G["h"]), int(G["step"]); j = k * h // st; P = slice(j + h // st, j + h // st + 24); L = F.limits(last, h)
    d = ((F.margins(Y, L) - F.margins(f, L)) / sc[..., None])[:, P]; ok = ~np.isnan(d); m = (F.margins(f[:, j], L[:, j]) / sc[:, j, None])[:, None]; return (((m + np.where(ok, d, -9e9)) > 0) & ok).sum(1) / np.maximum(ok.sum(1), 1) * .92 + .04      # one half added on each side of 24
if __name__ == "__main__":
    cost = {c: {} for c in Cs}; br = []
    for s in F.SETS:
        G = np.load(f"grid_{s}.npz"); T = [F.chances(G, k) for k in range(4)]; z = np.stack([t for _, t in T])
        for k, (c, _) in enumerate(T): c[WAY["share"]] = share(G, k)
        P = {n: np.stack([c[w] for c, _ in T]) for n, w in WAY.items()}; br.append([((P[n] - z)**2).mean() for n in WAY])
        for c, C in Cs.items():
            for n, p in P.items(): a = p > C; cost[c].setdefault(n, []).append(np.where(a, C, z).mean() / C)
            cost[c].setdefault("always or never", []).append(min(C, z.mean()) / C)
    print("Brier", dict(zip(WAY, np.mean(br, 0).round(4))))
    for c in Cs:
        v = {n: np.array(x) for n, x in cost[c].items()}; r = v["always or never"]; print(f"\nmissed event costs {c} times a needless warning; cost in units of one protection"); [print(f"  {n:18}", np.round(x, 2), f"mean {x.mean():.3f}, saved {100*(1-x.mean()/r.mean()):.0f}%") for n, x in v.items()]
        for b in ("always or never", "how often before", "share", "futures"): d = v["bell curve"] - v[b]; h = 3.7074 * d.std(ddof=1) / 7**.5; print(f"    bell curve minus {b:18} {d.mean():+.3f} ({d.mean()-h:+.3f} to {d.mean()+h:+.3f}, 99%) better in {(d<0).sum()} of 7, spread {d.std(ddof=1):.3f}")
