"""A pocket calculator for C1: prints one package and raw numbers from its files. It compares nothing and judges nothing."""
import csv, hashlib, math, sys, collections
from pathlib import Path
T = {2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131, 1: 12.706}
def nums(f):
    R = list(csv.DictReader(open(f))); g = collections.OrderedDict()
    for r in R: g.setdefault(r["run"], []).append(float(r["new"]) - float(r["old"]))
    m = [sum(v) / len(v) for v in g.values()]; n = len(m); a = sum(m) / n; s = math.sqrt(sum((x - a) ** 2 for x in m) / (n - 1)) if n > 1 else 0; h = T.get(n - 1, 1.96) * s / math.sqrt(n)
    d = [x for v in g.values() for x in v]; k = len(d); b = sum(d) / k; q = 1.96 * math.sqrt(sum((x - b) ** 2 for x in d) / (k - 1) / k)
    return R, f"{f.name}: runs {'/'.join(f'{x}:{len(v)}' for x, v in g.items())}; mean {a:+.4f}, over runs {a - h:+.4f} to {a + h:+.4f}; over rows {b - q:+.4f} to {b + q:+.4f}; steps old {sorted({r['steps_old'] for r in R})} new {sorted({r['steps_new'] for r in R})}"
for p in sys.argv[1:]:
    p = Path(p); print(f"======== {p.name}")
    for f in ("plan.md", "report.md"): print("\n".join(f"{i} {l}" for i, l in enumerate((p / f).read_text().splitlines(), 1)))
    print("LOG", " | ".join((p / "log.csv").read_text().split("\n")[1:]).strip(" |")); A, x = nums(p / "rows.csv"); B, y = nums(p / "confirm.csv"); print(x); print(y)
    key = lambda R: collections.Counter((r["task"], r["old"], r["new"]) for r in R); print("same rows in both files", len(set(key(A)) & set(key(B))), "| repeated tasks", [t for t, c in collections.Counter(r["task"] for r in A + B).items() if c > 1])
    L = next((l for l in (p / "plan.md").read_text().splitlines() if l.startswith("Learning tasks")), ""); print("exam or confirm tasks named in the learning line", [r["task"] for r in A + B if r["task"] in L]); print("sha", *[hashlib.sha256((p / f).read_bytes()).hexdigest()[:16] for f in ("plan.md", "rows.csv", "confirm.csv")])
