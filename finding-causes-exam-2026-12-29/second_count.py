"""The ten tests counted again: other code, intervals by drawing worlds again (basic 99.5% percentile). python3 -I second_count.py FOLDER"""
import csv, random, sys; from pathlib import Path
rows = {}
for f in Path(sys.argv[1]).glob("*.tsv"):
    for m, s, a, k, q, v in csv.reader(open(f), delimiter="\t"): rows.setdefault((m, a, k, q), {})[s] = float(v)
T = [("C1", "discover", "15", "area", "information", "chance"), ("C2", "discover", "15", "area", "information", "fixed order"), ("C3", None, "15", "area", "learned rule", "information"), ("C5", "counter", "30", "error, noise stays", "same-noise model", "new-noise model"), ("C6", "shift", "30", "one other changed", "causes only", "all correlations"), ("C7", "time", "8", "error, one variable held", "step model", "average, told"), ("C8", "inherit", "5", "edge error", "inherits", "inherits only the rate"), ("C9", "inherit", "5", "edge error", "strangers, with doubt", "no inheritance")]
def draw(d):
    r = random.Random(7); n = len(d); b = sorted(sum(r.choices(d, k=n)) / n for _ in range(4000)); return sum(d) / n, b[10], b[-11], n
def say(t, d, lim=0): m, a, b, n = draw(d); print(f"{t:4}{m:+.4f} ({a:+.4f} to {b:+.4f}) n={n} {'SUPPORTED' if b < lim else 'CONTRADICTED' if a > lim else 'not shown'}")
for t, m, k, q, a, b in T:
    A, B = rows.get((m or "rule", a, k, q)), rows.get((m or "discover", b, k, q))
    if A is None: print(t, "no rows"); continue
    A = A if m else {s: v for s, v in A.items()}; assert A.keys() == B.keys(), t; say(t, [A[s] - B[s] for s in A], .02 if t == "C9" else 0)
g = lambda a, k: rows["inherit", a, k, "edge error"]; say("C10", [(g("inherits", "5")[s] - g("no inheritance", "5")[s]) - (g("inherits", "2")[s] - g("no inheritance", "2")[s]) for s in g("inherits", "5")])
c, f = (sum(rows["hidden", "chance", "15", q].values()) for q in ("guarded claims", "guarded false claims")); print(f"C4  {f:.0f} false of {c:.0f} confirmed claims")
