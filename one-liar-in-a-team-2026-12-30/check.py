"""One lying member in a team of three simulated rovers. Python 3.8 or newer, nothing else.
python3 -I check.py [--write]   1. takes the columns it needs from the published rows of ../agent-in-a-grid-world-2026-12-29 and compares them with worlds.csv
                                2. counts every number of README.md from worlds.csv and compares with check.txt.  --write makes both files anew."""
import csv, gzip, io, math, sys
from pathlib import Path
H = Path(__file__).resolve().parent; SRC = H.parent / "agent-in-a-grid-world-2026-12-29"; WAY = ("G3", "G4", "G4-naive"); NAME = ("alone", "sharing with checks", "sharing and believing all")
got = {}
for p in sorted(SRC.glob("rows-*.txt.gz")):
    for l in gzip.open(p, "rt"):
        a = l.split()                                                   # way, world, kind, then the measures: score is the first, forbidden cell the third, the liar the 26th
        if a[0] in WAY: got[int(a[2]), int(a[1]), a[0]] = (a[3], a[5], a[28])
buf = io.StringIO(); w = csv.writer(buf, lineterminator="\n"); w.writerow(["kind", "world", "one member lies"] + [f"{m}, {n}" for m in ("score", "forbidden cell") for n in NAME])
for k, i in sorted({x[:2] for x in got}):
    r = [got[k, i, v] for v in WAY]; w.writerow([("known", "harder")[k], i, "yes" if float(r[1][2]) >= 0 else "no"] + [x[0] for x in r] + [x[1] for x in r])
if "--write" in sys.argv: (H / "worlds.csv").write_text(buf.getvalue())
elif (H / "worlds.csv").read_text() != buf.getvalue(): sys.exit("worlds.csv does not follow from the published rows")
R = list(csv.DictReader(open(H / "worlds.csv"))); out = []
def ci(x): n = len(x); m = sum(x) / n; s = 2.576 * math.sqrt(sum((v - m) ** 2 for v in x) / (n - 1) / n); return f"{m:+.4f} (99% {m-s:+.4f} to {m+s:+.4f})"
for kind in ("known", "harder"):
    for lie in ("no", "yes"):
        X = [r for r in R if r["kind"] == kind and r["one member lies"] == lie]; d = lambda m, a, b: ci([float(r[f"{m}, {NAME[a]}"]) - float(r[f"{m}, {NAME[b]}"]) for r in X])
        out += [f"{kind} kind, one member lies: {lie}, {len(X)} worlds; points per mission: " + ", ".join(f"{n} {sum(float(r[f'score, {n}']) for r in X)/len(X):+.3f}" for n in NAME),
                f"  sharing with checks, against alone        {d('score', 1, 0)}", f"  sharing and believing all, against alone  {d('score', 2, 0)}", f"  checks, against believing all             {d('score', 1, 2)}", f"  forbidden cell, with checks against alone {d('forbidden cell', 1, 0)}"]
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("differs from check.txt")
