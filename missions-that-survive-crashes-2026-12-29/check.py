"""Counts every number of README.md again from missions.csv. Python 3.8 or newer, nothing else: python3 -I check.py
Letters: F finished correctly, X said finished but something is missing, A stopped and asked a person; small letter: something irreversible was done twice."""
import io, sys
SHOWN, sys.stdout = sys.stdout, io.StringIO()        # keep the output, to compare it at the end
import collections, csv, os
R = list(csv.reader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "missions.csv")))); h, R = R[0], R[1:]; n = len(R)
print(f"{n} missions, each with 1 to 3 planned faults"); assert len({r[0] for r in R}) == n
for j, w in enumerate(h[2:], 2):
    c = collections.Counter(r[j] for r in R); print(f"{w}: correct {100*c['F']/n:.1f}%, false finish {100*(c['X']+c['x'])/n:.1f}%, twice {100*sum(v for k, v in c.items() if k.islower())/n:.1f}% ({sum(v for k, v in c.items() if k.islower())}), asks {100*(c['A']+c['a'])/n:.1f}%")
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "check.txt").read_text(): sys.exit("the output differs from check.txt")
