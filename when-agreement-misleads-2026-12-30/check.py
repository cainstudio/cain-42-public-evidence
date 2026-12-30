"""Counts every share again from worlds.csv: share per world, then the mean over worlds, 95% normal interval. Python 3 only: python3 -I check.py"""
import csv, statistics as st, sys
from pathlib import Path
H = Path(__file__).resolve().parent; D = list(csv.DictReader(open(H / "worlds.csv"))); out = []; assert len(D) == 2000
for kind, name in (("0", "known kind"), ("1", "other kind")):
    R = [r for r in D if r["kind"] == kind]; assert len(R) == 1000; out.append(name)
    for f in [k[:-6] for k in D[0] if k.endswith("_count")]:
        x = [int(r[f + "_count"]) / int(r[f + "_of"]) for r in R if int(r[f + "_of"])]; m = st.fmean(x); e = 1.96 * st.stdev(x) / len(x) ** .5
        out.append(f"  {f.replace('_', ' '):40} {100*m:5.1f}% ({100*(m-e):.1f} to {100*(m+e):.1f}), {len(x)} worlds")
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("the output differs from check.txt")
