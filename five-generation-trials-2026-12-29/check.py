"""Recalculates every number of README.md from the tables. Python 3 only.  python3 -I check.py [--write]"""
import csv, sys
from pathlib import Path
from statistics import mean, stdev
H = Path(__file__).resolve().parent; T = lambda n: list(csv.DictReader(open(H / n, newline=""))); out = []; say = lambda s: out.append(s)
C = T("chains.csv")
for line in ("self-replacing", "fixed"):
    G = [[float(r["solver_score"]) for r in C if r["line"] == line and int(r["chain"]) == c] for c in range(6)]; M = [[float(r["improver_score"]) for r in C if r["line"] == line and int(r["chain"]) == c] for c in range(6)]; steps = [sum(b > a for a, b in zip(g, g[1:])) for g in G]; cpu = [int(r["processor_seconds_whole_line"]) for r in C if r["line"] == line and r["generation"] == "0"]
    say(f"{line}: solver start {min(g[0] for g in G):.2f} to {max(g[0] for g in G):.2f}, end {min(g[-1] for g in G):.2f} to {max(g[-1] for g in G):.2f}; steps up per chain {steps}; improver start {mean(m[0] for m in M):.3f}, end {mean(m[-1] for m in M):.3f}; processor seconds {mean(cpu):.0f}")
P = T("plain_search.csv")
say(f"plain search, {len(P)} searches: " + ", ".join(f"after {n} scores {mean(float(r['best_after_' + n]) for r in P):.3f}" for n in ("300", "1000", "4000")) + f"; textbook solver {mean(float(r['textbook_solver']) for r in P):.3f}")
for f, who in (("improver_retest.csv", "first session"), ("improver_retest_second_session.csv", "second session")):
    R = T(f)
    for line in ("self-replacing", "fixed"):
        d = [mean(float(r[f"{line} {c}"]) - float(r["guessing"]) for r in R) for c in range(6)]; say(f"{who}, {len(R)} pairs, {line} minus guessing: " + " ".join(f"{x:+.3f}" for x in d) + f"; mean {mean(d):+.3f}, standard error over six chains {stdev(d) / 6 ** .5:.4f}")
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("DIFFERENT from check.txt")
else: print("same as check.txt")
