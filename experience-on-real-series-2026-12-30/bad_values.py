"""Exploratory, open half: bad last values. A fault is put into the last season of the past of real series; does noticing and repairing help the forecast, and what does it cost on untouched data?
Forecast: smoothing with trend and season (methods.py). Detector: usual robust rule on the change against the last season, limit chosen on origin 0, counted on origin 4."""
import numpy as np
import csv
from pathlib import Path
HERE = Path(__file__).resolve().parent
def save(name, head, rows):
    with open(HERE / name, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows([[f"{x:.6f}" if isinstance(x, float) else x for x in r] for r in rows])
from series import SETS, load
from methods import basic
g = np.random.default_rng(3); USE = {"tourism_monthly": 60, "hospital": 60, "fred_md": 48, "electricity_weekly": 60, "nn5_weekly": 50, "traffic_weekly": 60, "cif_2016": 60}
KINDS = ["none", "one wild value", "wrong unit (x10)", "stuck at one value (4)", "missing written as 0 (2)", "true lasting shift"]
def harm(y, k, S):
    x = y.copy(); n = len(x); i = n - 1 - g.integers(0, 4)
    if k == 1: x[i] += g.choice([-1, 1]) * 8 * S
    if k == 2: x[i] *= 10
    if k == 3: x[-4:] = x[-5]
    if k == 4: x[[n-3, n-2]] = 0
    if k == 5: x[-4:] += 4 * S
    return x
def look(x, m):
    """score of each of the last 6 values: distance from last season's value plus the usual recent change, in robust spreads"""
    d = x[m:] - x[:-m]; h = d[:-6][-3*m:]; c = np.median(h); s = 1.4826 * np.median(abs(h - c)) + 1e-9 + 1e-3 * abs(x).mean(); return abs(d[-6:] - c) / s, c
def stuck(x): return np.ptp(x[-4:]) == 0 and np.ptp(x[:-4][-24:]) > 0 and not (np.diff(x[:-4]) == 0).any()
def repair(x, m, lim, guard):
    z, c = look(x, m); f = z > lim; q = x.copy(); k = np.zeros(6, bool)
    if guard and f[-3:].all(): f[:] = False                     # several in a row to the end: rather a true change, leave it
    if stuck(x): f[-3:] = True
    for j in np.where(f)[0]: q[len(x)-6+j] = x[len(x)-6+j-m] + c
    return q, f.any()
def fcst(x, m, h): return basic(x, m, h)["smoothing + trend"]
out = {}
for s, cap in USE.items():
    m, h = SETS[s]; D, _ = load(s); k = [n for n, v in D.items() if len(v) >= (4*m if m == 12 else m + 30) + 5*h]; k = [k[i] for i in g.permutation(len(k))[:cap]]
    if len(k) < 20: print(s, "left out, only", len(k), "series long enough"); continue
    base = [D[n][:len(D[n]) - 5*h] for n in k]; lim = max(4., np.quantile([look(y, m)[0].max() for y in base], .95))       # 5% false alarms per series on origin 0
    for y0 in (D[n] for n in k):
        y, t = y0[:-h], y0[-h:]; gg = m if len(y) > 2*m else 1; S = abs(y[gg:] - y[:-gg]).mean()
        if S < 1e-9: continue
        for kd in range(6):
            x = harm(y, kd, S); tt = t + 4 * S if kd == 5 else t; a = abs(fcst(x, m, h) - tt).mean() / S; r1, f1 = repair(x, m, lim, False); r2, f2 = repair(x, m, lim, True)
            b, c = (abs(fcst(r, m, h) - tt).mean() / S if f else a for r, f in ((r1, f1), (r2, f2))); out.setdefault((s, kd), []).append((a, b, c, f1, f2))
print("mean scaled error over the sets long enough | nothing done | repair always | repair unless several in a row | noticed (always, guarded) | sets where the guarded repair is better")
for kd, n in enumerate(KINDS):
    v = np.array([np.mean(out[s, kd], 0) for s in USE if (s, kd) in out]); print(f"{n:26} | {v[:,0].mean():6.3f} | {v[:,1].mean():6.3f} | {v[:,2].mean():6.3f} | {v[:,3].mean():.0%}, {v[:,4].mean():.0%} | {(v[:,2] < v[:,0]).sum()} of {len(v)}")
print("series:", sum(len(v) for (s, kd), v in out.items() if kd == 0))
save("rows_bad_values.csv", ["set", "kind", "series", "nothing_done", "repair_always", "repair_guarded", "noticed_always", "noticed_guarded"], [(s, KINDS[k], i, float(v[0]), float(v[1]), float(v[2]), int(v[3]), int(v[4])) for (s, k), x in out.items() for i, v in enumerate(x)])
