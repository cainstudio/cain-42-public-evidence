"""Learns the shares again from rows.csv.gz (needs numpy, about a minute) and compares them with shares.csv.  python3 learn.py"""
import csv, gzip, numpy as np
from pathlib import Path
H = Path(__file__).resolve().parent; D = {}
with gzip.open(H / "rows.csv.gz", "rt") as z:
    for r in list(csv.reader(z))[1:]:
        if r[2] in "01": D.setdefault(r[0], []).append(list(map(float, r[4:])))      # learning sees the first two starting points only
D = {s: np.array(v) for s, v in D.items()}
def weights(sets, steps):
    F = np.concatenate([D[s][:, 1:] for s in sets]); Y = np.concatenate([D[s][:, 0] for s in sets]); W = np.concatenate([np.full(len(D[s]), 1 / len(D[s]) / len(sets)) for s in sets]); w = np.full(7, 1 / 7); best = (9e9, w)
    for i in range(steps):
        r = F @ w - Y; l = (W * abs(r)).sum(); best = min(best, (l, w), key=lambda x: x[0]); g = (W * np.sign(r)) @ F; w = w * np.exp(-1.5 / (1 + i / 40) * (g - g @ w)); w = w / w.sum()
    return best[1]
R = list(csv.reader(open(H / "shares.csv")))[1:]; d = [abs(weights(r[2].split(), 200 if r[0].startswith("from") else 400) - np.array(r[3:], float)).max() for r in R]
print(f"{len(R)} sets of shares learned again; largest difference {max(d):.4f}"); raise SystemExit(int(max(d) > .01))
