"""Calculates the E172 numbers of README.md again from e172/campaigns.csv (mean quality for each campaign, wording and process). Python 3 only: python3 -I recalc_e172.py
The full 60,480 rows are in the original bundle, linked in README.md. Intervals are 95% over campaigns, because tasks of one campaign share random numbers."""
import io, sys
SHOWN, sys.stdout = sys.stdout, io.StringIO()        # keep the output, to compare it at the end
import csv, math, os, statistics as st
from collections import defaultdict
H = os.path.dirname(os.path.abspath(__file__)); V = defaultdict(dict); REPS = {"A": 3, "B": 2, "C": 1, "struct": 1}
for x in csv.DictReader(open(H + "/e172/campaigns.csv")): V[x["part"], int(x["campaign"]), x["wording"]][x["arm"]] = float(x["mean quality"])
def show(part, name, a, b, words, t):
    c = [sum(REPS[w] * (V[part, k, w][a] - V[part, k, w][b]) for w in words) / sum(REPS[w] for w in words) for k in sorted({k for p, k, w in V if p == part})]
    m = st.fmean(c); h = t * st.stdev(c) / math.sqrt(len(c)); print(f"{part:11} {name:42} {m:+.4f} [{m-h:+.4f}, {m+h:+.4f}]  campaigns better/equal/worse {sum(x > 1e-9 for x in c)}/{sum(abs(x) <= 1e-9 for x in c)}/{sum(x < -1e-9 for x in c)}")
for part, t in (("meta_test", 2.0227), ("replication", 2.0930)):
    allw = list(REPS)
    show(part, "chosen process - first process", "theta_star", "theta0", allw, t); show(part, "chosen process - random process", "theta_star", "theta_random", allw, t)
    for w in allw: show(part, f"chosen - first, wording {w}", "theta_star", "theta0", [w], t)
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "recalc_e172.txt").read_text(): sys.exit("the output differs from recalc_e172.txt")
