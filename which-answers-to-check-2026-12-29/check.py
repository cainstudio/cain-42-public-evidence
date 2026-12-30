"""Calculates every number of README.md again from days.csv. Python 3.8 or newer, nothing else: python3 -I check.py
Intervals: 95%, Student's t over the days of one world."""
import io, sys
SHOWN, sys.stdout = sys.stdout, io.StringIO()        # keep the output, to compare it at the end
import csv, os, statistics as st
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "days.csv")))); Q = {16: 2.1314, 11: 2.2281}
for t, a, b in (("T1 10 chosen checks against 10 random", "10 checks: most to learn", "10 checks: random"), ("T2 20 chosen checks against the plain vote", "20 checks: most to learn", "vote"), ("T3 copies counted once against weights alone", "weights, copies once", "weights"), ("beside: 10 checks, most to learn against most disputed", "10 checks: most to learn", "10 checks: most disputed")):
    ok = []
    for w in ("flights", "stocks"):
        d = [100 * (float(r[a]) - float(r[b])) for r in R if r["world"] == w]; m = st.fmean(d); e = Q[len(d)] * st.stdev(d) / len(d) ** .5; ok.append(m - e > 0); print(f"{t}, {w}: {m:+.2f} ({m-e:+.2f} to {m+e:+.2f}), better on {sum(x > 0 for x in d)} of {len(d)} days")
    if t[0] == "T": print(f"   {t[:2]}: {'SUPPORTED' if all(ok) else 'NOT SUPPORTED, both worlds were needed'}")
for w in ("flights", "stocks"): print(f"{w}: " + ", ".join(f"{k} {100*st.fmean(float(r[k]) for r in R if r['world'] == w):.1f}%" for k in ("vote", "weights", "ask 3: accurate and wide", "ceiling")))
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "check.txt").read_text(): sys.exit("the output differs from check.txt")
