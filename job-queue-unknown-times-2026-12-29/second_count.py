"""Own count of Directive 107 (queue), written before the seed was drawn. own.py ROWFILE...   Unit: world, paired, t interval 99.58%; below 0.01 = too small to matter."""
import sys, numpy as np; from scipy.stats import t as T
D = {}
for f in sys.argv[1:]:
    for l in open(f): a = l.rstrip("\n").split("|"); k = (a[1], int(a[0]), int(a[2])); assert len(a) == 14 and k not in D; D[k] = [float(x) for x in a[3:]]
TESTS = (("C1", "textbook ATC learned", "textbook ATC as said"), ("C2", "S2 learns machines too", "textbook ATC learned"), ("C3", "S3 weighs the chance", "S2 learns machines too"), ("C4", "S4 keeps big machine free", "S3 weighs the chance"), ("C5", "ATC, switches jobs", "S2 learns machines too"), ("C6", "S5 stops the hopeless", "ATC, all of it"))
for f in (0, 1):
    W = {w for w, g, _ in D if g == f}; I = sorted(i for w, g, i in D if w == "ATC, all of it" and g == f); assert all((w, f, i) in D for w in W for i in I); print("known kind" if f == 0 else "other kind", len(I), "worlds,", len(W), "ways")
    def line(n, a, b, c=0):
        d = np.array([D[a, f, i][c] - D[b, f, i][c] for i in I]); h = T.ppf(1 - .0042 / 2, len(d) - 1) * d.std(ddof=1) / len(d) ** .5; lo, hi = d.mean() - h, d.mean() + h; print(f"{n} {d.mean():+.4f} ({lo:+.4f} to {hi:+.4f})" + (f": {'SUPPORTED' if lo > 0 else 'CONTRADICTED' if hi < 0 else 'NOT SHOWN'}{', too small to matter' if abs(d.mean()) < .01 else ''}" if c == 0 else ""))
    for x in TESTS: line(*x)
    line("  beside: full plan minus textbook with swaps", "full plan", "ATC, all of it"); line("  beside: wasted share, swaps minus without", "ATC, switches jobs", "S2 learns machines too", 4); print("  means:", {w: round(float(np.mean([D[w, f, i][0] for i in I])), 3) for w in sorted(W)})
