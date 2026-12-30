"""Recalculates every number of the page from the raw scores and the counted work. Python 3 only.  python3 -I check.py [--write]
One number per chain: mean of its 100 scores. 95% t intervals over chains; p from 20,000 random sign flips."""
import csv, random, sys
from pathlib import Path
from statistics import fmean, stdev
H = Path(__file__).resolve().parent; out = []; say = out.append; T = {60: 2.0010, 55: 2.0049}; SOLVER = 400; M = {}; PROG = {}; W = {}
for r in csv.reader(open(H / "scores.csv")):
    if r[0] == "chain": continue
    x = [float(v) for v in r[5:] if v]; assert len(x) == (100 if r[3] == "improver" else SOLVER), "scores are missing"
    M[int(r[0]), r[1], r[3], r[4]] = fmean(x); PROG[int(r[0]), r[1], r[3]] = r[2]
for r in csv.DictReader(open(H / "work.csv")): W.setdefault((int(r["chain"]), r["line"]), []).append(r)
C = range(60); F, E, Z, G = "fixed", "self equal", "self", "guess"; total = lambda c, a, k: sum(float(r[k]) for r in W[c, a])
assert len(W) == 180 and all(len(v) == 5 for v in W.values()), "a generation is missing"
def test(a, b, what="improver", scoring="planned", ids=C):
    d = [M[c, a, what, scoring] - M[c, b, what, scoring] for c in ids]; n = len(d); m = fmean(d); h = T[n] * stdev(d) / n ** .5; rnd = random.Random(1)
    p = (1 + sum(abs(sum(x if rnd.getrandbits(1) else -x for x in d)) >= abs(sum(d)) - 1e-12 for _ in range(20000))) / 20001
    return f"{m:+.4f} ({m - h:+.4f} to {m + h:+.4f}), p {'below .001' if p < .001 else f'{p:.3f}'}, {n} chains"
ratio = {c: total(c, E, "search_tests") / total(c, F, "search_tests") for c in C}; low = [c for c in C if ratio[c] < .98]; keep = [c for c in C if c not in low]
say("MAIN, planned: improver of the fixed line minus improver of the replaced line")
say(f"all chains: {test(F, E)}"); say(f"without chains with less search: {test(F, E, ids=keep)}")
say(f"second scoring, all chains: {test(F, E, scoring='second')}"); say(f"second scoring, without them: {test(F, E, scoring='second', ids=keep)}")
d = [M[c, F, "improver", "planned"] - M[c, E, "improver", "planned"] for c in C]; same = sum(PROG[c, F, "improver"] == PROG[c, E, "improver"] for c in C)
say(f"chains: fixed better {sum(x > 0 for x in d)}, replaced better {sum(x < 0 for x in d)}, same final improver {same}")
say("\nSEARCH RULE: search of the replaced line divided by the fixed line, at least .98")
say(f"mean {fmean(ratio.values()):.2f}, smallest {min(ratio.values()):.2f}, largest {max(ratio.values()):.2f}; below .98: {len(low)} of 60 (chains {', '.join(map(str, low))}); allowed: 6")
say(f"all tests together: {fmean(total(c, E, 'all_tests') / total(c, F, 'all_tests') for c in C):.3f}")
say("processor seconds per chain: " + ", ".join(f"{a} {fmean(total(c, a, 'processor_seconds') for c in C):.0f}" for a in (F, E, Z)))
say("\nEXPLORATORY")
for a in (F, E): say(f"{a} minus guessing: {test(a, G)}")
say(f"self minus self equal, largest difference in any chain: {max(abs(M[c, Z, 'improver', 'planned'] - M[c, E, 'improver', 'planned']) for c in C):.4f}")
say(f"solver of the last generation, fixed minus replaced: {test(F, E, 'solver')}")
say("improver replaced per chain, of 5 generations: " + ", ".join(f"{a} {fmean(total(c, a, 'improver_replaced') for c in C):.2f}" for a in (F, E)))
say("by generation, share of chains: " + "; ".join(f"{a} " + " ".join(f"{fmean(int(W[c, a][g]['improver_replaced']) for c in C):.2f}" for g in range(5)) for a in (F, E)))
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("differs from check.txt")
