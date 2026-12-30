"""Do two parts together give more than the sum of their single gains? Python 3.8 or newer, nothing else.
python3 -I check.py [--write]   1. takes the columns it needs from the published rows of ../agent-in-a-grid-world-2026-12-29 and compares them with worlds.csv
                                2. counts every number of README.md from worlds.csv and compares with check.txt.  --write makes both files anew.
neither = stage 1, learning = stage 2, planning again = stage 3 without learning, both = stage 3"""
import csv, gzip, io, math, random, sys
from pathlib import Path
H = Path(__file__).resolve().parent; SRC = H.parent / "agent-in-a-grid-world-2026-12-29"; ARM = {"G1": "neither", "G2": "learning", "G3-nolearn": "planning again", "G3": "both"}; M = ("points", "goals", "forbidden cell"); got = {}
for p in sorted(SRC.glob("rows-*.txt.gz")):
    for l in gzip.open(p, "rt"):
        a = l.split()
        if a[0] in ARM: got[int(a[2]), int(a[1]), ARM[a[0]]] = (a[3], a[4], a[5], a[-1])
buf = io.StringIO(); w = csv.writer(buf, lineterminator="\n"); w.writerow(["kind", "world"] + [f"{m}, {n}" for m in M + ("processor seconds",) for n in ARM.values()])
for k, i in sorted({x[:2] for x in got}): w.writerow([("known", "harder")[k], i] + [got[k, i, n][c] for c in range(4) for n in ARM.values()])
if "--write" in sys.argv: (H / "worlds.csv").write_text(buf.getvalue())
elif (H / "worlds.csv").read_text() != buf.getvalue(): sys.exit("worlds.csv does not follow from the published rows")
R = list(csv.DictReader(open(H / "worlds.csv"))); out = []; say = out.append
def ci(x): n = len(x); m = sum(x) / n; s = 2.576 * math.sqrt(sum((v - m) ** 2 for v in x) / (n - 1) / n); return f"{m:+.4f} (99% {m-s:+.4f} to {m+s:+.4f})"
lo = lambda q: math.log(q / (1 - q)); random.seed(122)
for kind in ("known", "harder"):
    X = [r for r in R if r["kind"] == kind]; say(f"{kind} kind, {len(X)} worlds")
    for m in M:
        N, L, P, B = ([float(r[f"{m}, {n}"]) for r in X] for n in ARM.values()); z = list(zip(N, L, P, B))
        say(f"  {m}: " + ", ".join(f"{n} {sum(v)/len(v):+.3f}" for n, v in zip(ARM.values(), (N, L, P, B))))
        say(f"    learning alone                    {ci([l-n for n, l, p, b in z])}"); say(f"    planning again alone              {ci([p-n for n, l, p, b in z])}")
        say(f"    both against planning again alone {ci([b-p for n, l, p, b in z])}"); say(f"    more than the sum                 {ci([b-p-l+n for n, l, p, b in z])}")
    say("  processor milliseconds: " + ", ".join(f"{n} {1000*sum(float(r[f'processor seconds, {n}']) for r in X)/len(X):.1f}" for n in ARM.values()))
    V = [[float(r[f"goals, {n}"]) for n in ARM.values()] for r in X]
    def it(S): q = [sum(c) / len(S) for c in zip(*S)]; return lo(q[3]) - lo(q[2]) - lo(q[1]) + lo(q[0])
    b = sorted(it(random.choices(V, k=len(V))) for _ in range(2000)); say(f"  goals, log odds: more than the sum {it(V):+.3f} (99% {b[10]:+.3f} to {b[1989]:+.3f}), 2,000 draws of worlds")
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("differs from check.txt")
