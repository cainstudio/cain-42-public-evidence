"""python3 -I count.py   compares 54 recorded forecasts with the outcomes of their tests; needs only Python.
It also looks up every forecast in the file where it was published, if the other folders of this repository are there."""
import io, sys
SHOWN, sys.stdout = sys.stdout, io.StringIO()        # keep the output, to compare it at the end
import csv, random, re
from pathlib import Path
H = Path(__file__).resolve().parent
R = [dict(r, p=float(r["forecast"]), y=int(r["came_true"])) for r in csv.DictReader(open(H / "forecasts.csv"))]
E = list(dict.fromkeys(r["experiment"] for r in R))
brier = lambda rows: sum((r["p"] - r["y"]) ** 2 for r in rows) / len(rows)
mean = lambda v: sum(v) / len(v)
def line(name, use):
    S = {e: [r for r in R if r["experiment"] == e] for e in E if use(next(r for r in R if r["experiment"] == e))}
    A = [r for e in S for r in S[e]]; rnd = random.Random(100); B = []
    for _ in range(20000): B.append(brier([r for e in (rnd.choice(list(S)) for _ in S) for r in S[e]]))
    B.sort(); usual = 0
    for e in S:
        q = mean([r["y"] for r in R if r["experiment"] != e]); usual += sum((q - r["y"]) ** 2 for r in S[e])
    print(f"{name}: {len(A)} tests in {len(S)} experiments, average forecast {mean([r['p'] for r in A]):.2f}, came true {sum(r['y'] for r in A)} = {mean([r['y'] for r in A]):.2f}, "
          f"Brier {brier(A):.3f} ({B[500]:.3f} to {B[19500]:.3f}), usual share {usual / len(A):.3f}")
line("all", lambda r: True)
line("without three experiments with a trial seen", lambda r: r["trial_seen"] == "0")
line("made-up problems", lambda r: r["records"] == "made-up")
line("real records", lambda r: r["records"] == "real")
line("real records and the repair study", lambda r: r["records"] == "real" or r["experiment"] == "repair")
for a, b in ((0, .45), (.45, .65), (.65, .8), (.8, .9), (.9, 1.01)):
    g = [r for r in R if a <= r["p"] < b]; print(f"forecast {a:.2f} to {min(b, 1):.2f}: {len(g)} tests, average {mean([r['p'] for r in g]):.2f}, came true {sum(r['y'] for r in g)}")
found = missing = absent = 0
for r in R:
    f = H.parent / r["forecast_in"]
    if not f.exists(): absent += 1; continue
    t = f.read_text(); n = re.escape(r["test"].split()[0]); p = re.escape(f"{r['p']:g}") + "0?(?![0-9])"
    # the name of the test and, in the same line and before the next test's name, its number; or the list in one published sentence
    ok = re.search(rf"\b{n}\b(?:(?!\b[A-Z][0-9]\b)[^\n])*?{p}", t) or (r["experiment"] == "which answers" and re.search(rf"forecasts were too confident:.*{p}", t))
    found += bool(ok); missing += not ok
    if not ok: print("NOT FOUND", r["experiment"], r["test"], r["p"])
print(f"forecasts found in their published files: {found} of {len(R)}, not found {missing}, file not here {absent}")
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "count.txt").read_text(): sys.exit("the output differs from count.txt")
raise SystemExit(1 if missing else 0)
