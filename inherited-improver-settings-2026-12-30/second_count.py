"""Own count of Directive 105 part B, written before the seed was drawn. own_b.py ROWFILE...   Unit: whole chain, paired, t interval 98.75%, known kind decides."""
import sys, numpy as np; from scipy.stats import t as T
D = {}
for f in sys.argv[1:]:
    for l in open(f):
        a = l.split(); assert a[0] == "line" and a[6] == "adopted", l[:60]; k = (a[2], int(a[1]), int(a[3])); assert k not in D or D[k][:2] == [float(a[4]), float(a[5])], "two different rows for one chain"; D[k] = [float(a[4]), float(a[5]), float(a[9]), float(a[11]), int(a[7])]
W = sorted({w for w, _, _ in D}); L = sorted({i for _, i, _ in D}); I = [i for i in L if all((w, i, g) in D for w in W for g in range(6))]; print(len(I), "whole chains of", len(L), "|", len(W), "ways"); assert len(W) == 7
A = lambda w, g=5, c=0: np.array([D[w, i, g][c] for i in I])
def line(n, d, verdict=False):
    h = T.ppf(1 - .0125 / 2, len(d) - 1) * d.std(ddof=1) / len(d) ** .5; lo, hi = d.mean() - h, d.mean() + h; print(f"{n} {d.mean():+.4f} ({lo:+.4f} to {hi:+.4f})" + (f": {'SUPPORTED' if lo > 0 else 'CONTRADICTED' if hi < 0 else 'NOT SHOWN'}" if verdict else ""))
for n, a, b in (("B1", "generations", "onelong"), ("B2", "generations", "restart"), ("B3", "selfimproving", "notinherited"), ("B4", "generations", "random")): line(n, A(a) - A(b), True); line("   other kind of world, apart", A(a, 5, 1) - A(b, 5, 1))
line("beside: long search, last fifth of the budget", A("onelong", 5) - A("onelong", 4)); line("beside: self-changing minus generations", A("selfimproving") - A("generations"))
for w in W: print(f"{w:16}", " ".join(f"{A(w, g).mean():+.3f}" for g in range(6)), "| other", f"{A(w, 5, 1).mean():+.3f}", "| runs", sorted(set(A(w, 5, 2)))[:3], "| cpu", round(A(w, 5, 3).mean(), 1), "| adopted", round(sum(A(w, g, 4).sum() for g in range(1, 6)) / len(I), 2))
