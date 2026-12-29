"""Own count of Directive 106, written before the seeds were drawn. own.py ROWFILE...   Unit: world, paired, t interval 99.64%; below 0.01 = too small to matter."""
import sys, numpy as np; from scipy.stats import t as T
D = {}
for f in sys.argv[1:]:
    for l in open(f): a = l.rstrip("\n").split("|"); k = (a[1], int(a[0]), (f, int(a[2]))); assert len(a) == 9 and k not in D; D[k] = float(a[3])
tu = " tuned"; TESTS = (("B1", "S1 asks back" + tu, "best so far" + tu), ("B2", "same knowledge" + tu, "S1 asks back" + tu), ("B3", "S3 chooses" + tu, "same knowledge" + tu), ("B4", "S4 common errors" + tu, "chooses+damped" + tu), ("B5", "S4 common errors" + tu, "S2 weighs all" + tu), ("B6", "S4 common errors" + tu, "S4 common errors"), ("B7", "S5 uses sureness" + tu, "corrected sureness" + tu))
for f in (0, 1):
    I = sorted(i for w, g, i in D if w == "S4 common errors" + tu and g == f); print("known kind" if f == 0 else "other kind", len(I), "worlds")
    def line(n, a, b):
        d = np.array([D[a, f, i] - D[b, f, i] for i in I]); h = T.ppf(1 - .0036 / 2, len(d) - 1) * d.std(ddof=1) / len(d) ** .5; lo, hi = d.mean() - h, d.mean() + h; print(f"{n} {d.mean():+.4f} ({lo:+.4f} to {hi:+.4f}) worlds {len(d)}: {'SUPPORTED' if lo > 0 else 'CONTRADICTED' if hi < 0 else 'NOT SHOWN'}{', too small to matter' if abs(d.mean()) < .01 else ''}")
    for x in TESTS: line(*x)
    for w in sorted({w for w, g, _ in D if g == f and w.endswith(tu)} - {"S4 common errors" + tu}): line("  beside: S4 minus " + w, "S4 common errors" + tu, w)
