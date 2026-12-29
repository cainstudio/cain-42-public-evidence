"""One generation against two in E179. Reads one_generation/campaigns.csv; Python 3 only."""
import csv, os, statistics as s
H = os.path.dirname(os.path.abspath(__file__)); D = {}
for r in csv.DictReader(open(os.path.join(H, "one_generation", "campaigns.csv"))): D.setdefault(int(r["line"]), []).append(float(r["one_minus_two"]))
worse = 0; T = 2.13145                                    # t, 15 degrees of freedom, 95%
for i, x in sorted(D.items()):
    assert len(x) == 16; m = s.mean(x); h = T * s.stdev(x) / 4; worse += m + h < 0
    print(f"line {i}: one generation minus two {m:+.3f} [{m - h:+.3f}, {m + h:+.3f}]  campaigns better/worse {sum(v > 0 for v in x)}/{sum(v < 0 for v in x)}")
print(f"worse in {worse} of {len(D)} lines; READING FIXED BEFORE THE RUN:", "Going through two generations mattered in E179." if worse >= 5 else "One generation with half the computing found as much." if len(D) - worse >= 5 else "Not settled.")
