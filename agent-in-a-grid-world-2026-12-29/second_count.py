"""Own count of Directive 105 part A, written before the seed was drawn. own_a.py ROWFILE...   Unit: world, paired, t interval 99.64%."""
import sys, numpy as np; from scipy.stats import t as T
C = dict(score=3, n=10, mapF=12, mapFix=13, m=16, own=17, pooled=19, permits=25, refused=26, broken=27, liar=28); D = {}; double = 0
for f in sys.argv[1:]:
    for l in open(f):
        a = l.split(); assert len(a) == 32, l[:80]; k = (a[0], int(a[2]), int(a[1])); double += k in D; D[k] = np.array([0.] * 3 + [float(x) for x in a[3:]])
val = lambda w, f, i, c: D[w, f, i][C[c]]
def line(name, d, lower=False):
    d = np.array(d); h = T.ppf(1 - .0036 / 2, len(d) - 1) * d.std(ddof=1) / len(d) ** .5; lo, hi = d.mean() - h, d.mean() + h; g, b = (hi < 0, lo > 0) if lower else (lo > 0, hi < 0); print(f"{name} {d.mean():+.4f} ({lo:+.4f} to {hi:+.4f}) worlds {len(d)}: {'SUPPORTED' if g else 'CONTRADICTED' if b else 'NOT SHOWN'}")
print("rows", len(D), "repeated", double, "| moves without permit", int(sum(v[C["broken"]] for v in D.values())), "refused", int(sum(v[C["refused"]] for v in D.values())))
for f in (0, 1):
    I = sorted(i for w, g, i in D if w == "G3" and g == f); ways = {w for w, g, _ in D if g == f}; assert all((w, f, i) in D for w in ways for i in I); print("known kind" if f == 0 else "other kind", len(I), "worlds,", len(ways), "ways")
    pair = lambda a, b, J=I: [val(a, f, i, "score") - val(b, f, i, "score") for i in J]
    line("A1", [(val("G3", f, i, "mapF") - val("G3", f, i, "mapFix")) / val("G3", f, i, "n") for i in I if val("G3", f, i, "n") > 0]); line("A2", [(val("G3", f, i, "own") - val("G3", f, i, "pooled")) / val("G3", f, i, "m") for i in I if val("G3", f, i, "m") > 0], True)
    for n, a, b in (("A3", "G3", "G2"), ("A4", "G3", "G3-nolearn"), ("A5", "G4", "G3"), ("A6", "G4", "single24")): line(n, pair(a, b))
    line("A7", pair("G4", "G4-naive", [i for i in I if val("G4", f, i, "liar") >= 0]))
