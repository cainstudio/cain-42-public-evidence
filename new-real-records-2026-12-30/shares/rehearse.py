"""Dress rehearsal: 24 made-up files in the real format, loader -> run -> count, in a throw-away folder. No new data. python3 rehearse.py"""
import json, sys, tempfile, time, zipfile
from pathlib import Path
import numpy as np
import newsets as N, w29 as W
T = Path(tempfile.mkdtemp()); W.OUT = T / "rows"; g = np.random.default_rng(11); real = N.load; W.N.load = lambda r: real(r, T); t0 = time.time()
for r, (src, f) in N.RECORDS.items():
    m, n0 = N.SEASON[f], N.BEFORE[f] + 3 * N.AHEAD[f]; k = 6 if src == "Car parts" else 14; L = []
    for i in range(k):
        n = n0 + int(g.integers(0, 60)); y = 50 + 5 * np.sin(np.arange(n) * 2 * np.pi / max(m, 2)) + np.cumsum(g.standard_normal(n)) * .5
        if src == "Rideshare" and i < 3: y = np.zeros(n)                     # constant series
        if src == "Dominick": y = np.round(np.maximum(0, y - 50))            # many zeros
        L.append(f"s{i}:2015-07-01 00-00-00:" + ",".join("?" if src == "Bitcoin" and i == 0 and j == n - 5 else f"{v:.4f}" for j, v in enumerate(y)))
    with zipfile.ZipFile(T / f"{r}.zip", "w") as z: z.writestr("a.tsf", f"@relation x\n@attribute series_name string\n@attribute start_timestamp date\n@frequency {f}\n@data\n" + "\n".join(L) + "\n")
W.run(list(N.RECORDS)); o, i = W.count(sorted(W.OUT.glob("*.json"))); print(f"{time.time()-t0:.0f} s; sources counted: {o[0][1]}")
for b, n, d, lo, hi, k in o: print(f"  {b:42} {d:+.1f} ({lo:+.1f} to {hi:+.1f}), better in {k} of {n}")
print({k: round(v, 2) for k, v in i.items()})
R = {r: json.loads((W.OUT / f"{r}.json").read_text()) for r in N.RECORDS}; bad = [r for r, x in R.items() if x["error"] and not np.isfinite(list(x["error"].values())).all()]
checks = {"24 records reported": len(R) == 24, "car parts out, too few series": R[4656021]["report"]["out"] and not R[4656021]["error"], "14 sources counted": o[0][1] == 14, "all errors finite": not bad, "missing value counted": R[5122101]["report"]["missing_value"] == 1, "constant series counted": R[5122232]["report"]["constant_history"] == 3}
try: W.run([4656009]); checks["second run refused"] = False
except SystemExit: checks["second run refused"] = True
for k, v in checks.items(): print("ok  " if v else "FAIL", k)
sys.exit(not all(checks.values()))
