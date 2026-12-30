"""Counts check.txt again from the rows of forecast-mixtures-2026-12-30. Python 3 only: python3 -I check.py   (see QUESTIONS.md)"""
import csv, gzip, sys, statistics as st
from pathlib import Path
H0 = Path(__file__).resolve().parent; out = []; say = lambda *a, sep=" ": out.append(sep.join(map(str, a)))
D = {}
with gzip.open(H0.parent / "forecast-mixtures-2026-12-30" / "rows.csv.gz", "rt") as z:
    R = csv.reader(z); N = next(R)[5:]
    for r in R: D.setdefault(r[0], []).append((int(r[2]), int(r[3]), float(r[4]), tuple(map(float, r[5:]))))
med = lambda f: sorted(f)[3]; m = st.fmean; P = ("near", "middle", "far")
def ci(d): e = 2.447 * st.stdev(d) / 7 ** .5; return f"{m(d):+6.1f} ({m(d)-e:+.1f} to {m(d)+e:+.1f})"
def quant(x, q): x = sorted(x); p = q * (len(x) - 1); i = int(p); return x[i] + (p - i) * (x[min(i + 1, len(x) - 1)] - x[i])
G = {"last value": [], "last season": []}; C = []
for s, rows in D.items():
    H = max(r[1] for r in rows) + 1; part = lambda h: min(3 * h // H, 2); T = [r for r in rows if r[0] >= 2]
    e = lambda f, k: m(abs(f(r[3]) - r[2]) for r in T if part(r[1]) == k)
    for n in G: G[n].append([(e(med, k) / e(lambda f: f[N.index(n)], k) - 1) * 100 for k in range(3)])
    w = {h: quant([abs(med(r[3]) - r[2]) for r in rows if r[0] < 2 and r[1] == h], .8) for h in range(H)}
    C.append([100 * m(abs(med(r[3]) - r[2]) <= w[r[1]] for r in T if part(r[1]) == k) for k in range(3)])
    say(f"{s:28} {H:3} steps", *(f"{n}: " + " ".join(f"{x:+.1f}" for x in G[n][-1]) for n in G), "held: " + " ".join(f"{x:.0f}" for x in C[-1]), sep="  ")
for n, g in G.items():
    for k in range(3): say(f"median against {n}, {P[k]:6}: {ci([x[k] for x in g])}%, better in {sum(x[k] < 0 for x in g)} of 7")
    say(f"   far minus near: {ci([x[2] - x[0] for x in g])} points")
for k in range(3): say(f"80% range held, {P[k]:6}: {ci([x[k] for x in C])}")
say(f"   far minus near: {ci([x[2] - x[0] for x in C])} points")
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H0 / "check.txt").write_text(t)
elif (H0 / "check.txt").read_text() != t: sys.exit("the output differs from check.txt")
