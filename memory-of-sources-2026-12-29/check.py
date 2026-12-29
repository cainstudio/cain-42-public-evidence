"""Counts both runs again from the raw rows, with t intervals. Python 3 only.  python3 -I check.py [--write]"""
import csv, hashlib, sys
from pathlib import Path
H = Path(__file__).resolve().parent; out = []; say = out.append; T79 = 1.99045          # 97.5% point of the t distribution, 79 degrees of freedom
for l in ("CONFIRM.sha256", "CONTROLS.sha256"):
    for r in (H / l).read_text().splitlines():
        h, n = r.split(); assert hashlib.sha256((H / n).read_bytes()).hexdigest() == h, f"{n} was changed"
say("programs and questions as fixed before the runs")
COL = {"gain": 0, "wrong": 2, "best guess": 4, "Brier": 5}
def load(f, ways):
    X = {}
    for r in list(csv.reader(open(H / f)))[1:]:
        k = tuple(map(int, r[:3])); assert k not in X; X[k] = list(map(float, r[3:]))
    S = sorted({k[0] for k in X}); assert len(S) == 80 and set(X) == {(s, r, w) for s in S for r in range(1, 6) for w in range(ways)}, "rows missing"
    return S, X
def ci(d):
    n = len(d); m = sum(d) / n; h = T79 * (sum((x - m) ** 2 for x in d) / (n - 1) / n) ** .5
    return f"{m:+.3f} ({m-h:+.3f} to {m+h:+.3f}) " + ("SUPPORTED" if m - h > 0 else "CONTRADICTED" if m + h < 0 else "NOT SHOWN")
def table(S, X, names):
    for w, n in enumerate(names): say(f"  {n:30}" + "  ".join(f"{c} {sum(X[s, r, w][j] for s in S for r in range(2, 6)) / 320:.3f}" for c, j in COL.items()))
def diff(S, X, a, b, col): j = COL[col]; return ci([sum(X[s, r, a][j] - X[s, r, b][j] for r in range(2, 6)) / 4 for s in S])
S, X = load("rows_first.csv", 6); say("first run, 80 series, mean of rounds 2 to 5")
table(S, X, ["textbook, new start", "textbook, keeps quality", "new start", "record, blind", "record, checked", "told everything"])
say("A gain, record against new start: " + diff(S, X, 4, 2, "gain")); say("A best guess, record against new start: " + diff(S, X, 4, 2, "best guess"))
say("B gain, record against textbook that keeps quality: " + diff(S, X, 4, 1, "gain"))
say("C gain, does A grow from round 2 to round 5: " + ci([(X[s, 5, 4][0] - X[s, 5, 2][0]) - (X[s, 2, 4][0] - X[s, 2, 2][0]) for s in S]))
S, X = load("rows_controls.csv", 7); say("control run, 80 other series, mean of rounds 2 to 5")
table(S, X, ["new start", "new start, double computing", "record, checked", "record, blind", "mixed-up names, checked", "mixed-up names, blind", "all raw statements at once"])
for t, a, b in (("Q1 record against all raw statements", 2, 6), ("Q2 record against mixed-up names", 2, 4), ("Q3 record against new start with double computing", 2, 1), ("A again, record against new start", 2, 0)):
    for c in ("best guess", "gain"): say(f"{t}, {c}: " + diff(S, X, a, b, c))
    say(f"{t}, Brier (minus is better): " + diff(S, X, a, b, "Brier").rsplit(")", 1)[0] + ")")
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("differs from check.txt")
