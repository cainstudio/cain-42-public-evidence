"""Does correcting its confidence help an agent to refuse in really new conditions? Python 3.8 or newer, nothing else.
python3 -I check.py [--write]   counts every number of README.md from rows.csv and compares with check.txt.  --write makes check.txt anew."""
import csv, statistics as st, sys
from pathlib import Path
H = Path(__file__).resolve().parent; D = {}
for r in csv.DictReader(open(H / "rows.csv")): D[int(r["stream"]), r["agent"], int(r["condition"])] = (int(r["answers"]), float(r["points"]), float(r["points_if_a_wrong_answer_costs_3"]))
S = sorted({k[0] for k in D}); N = list(dict.fromkeys(k[1] for k in D)); T = 2.201; assert len(S) == 12     # t value for 12 streams, 95%
C = [("all conditions", range(5), 1), ("all, a wrong answer costs 3", range(5), 2), ("an old condition returns", [3], 1), ("really new", [4], 1), ("really new, a wrong answer costs 3", [4], 2)]
def v(s, n, K, i): q = [D[s, n, k] for k in K if (s, n, k) in D]; return sum(x[i] for x in q) / sum(x[0] for x in q)
def ci(d): m = st.fmean(d); e = T * st.stdev(d) / len(d) ** .5; return f"{m:+.3f} (95% {m-e:+.3f} to {m+e:+.3f})"
out = [f"{len(S)} streams, points per picture; refusing everything = 0"]
for t, K, i in C:
    out.append(t); out += [f"  {n:34} {ci([v(s, n, K, i) for s in S])}" for n in N]
    out += [f"  {n} against the published agent: {ci([v(s, n, K, i) - v(s, N[0], K, i) for s in S])}" for n in N[1:]]
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("differs from check.txt")
