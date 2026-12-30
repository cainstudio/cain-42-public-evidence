"""Counts the tables again from the rows. Python 3 only: python3 -I check.py"""
import io, sys
SHOWN, sys.stdout = sys.stdout, io.StringIO()        # keep the output, to compare it at the end
import csv
from pathlib import Path
H = Path(__file__).resolve().parent; rd = lambda n: list(csv.DictReader(open(H / n, newline=""))); T7 = 2.447            # t value for seven sets
mean = lambda v: sum(v) / len(v)
def ci(v, t): m = mean(v); h = t * (sum((x - m) ** 2 for x in v) / (len(v) - 1) / len(v)) ** .5; return f"{m:+.1f} [{m-h:+.1f}, {m+h:+.1f}]"
G = {}
for r in rd("rows_group.csv"): G.setdefault(r["rule"], {})[r["set"]] = float(r["error"])
S = list(G["all seven, equal shares"]); vs = lambda a, b: [(G[a][s] / G[b][s] - 1) * 100 for s in S]; F = "always smoothing with trend (picked afterwards)"; B = "best single engine, chosen beforehand"
print("GROUP: percent error against a rival, seven sets")
for a, b in (("all seven, learned shares", F), ("all seven, equal shares", F), ("all seven, learned shares", B), ("all seven, equal shares", B), ("best pair, equal shares, chosen beforehand", B), ("routing: each series to its best engine so far", B)): v = vs(a, b); print(f"  {a} | against {b}: {ci(v, T7)}, better in {sum(x < 0 for x in v)} of 7")
print("COPIES: 80% range built on the spread of the votes")
C = {}
for r in rd("rows_copies.csv"): C.setdefault(int(r["copies"]), []).append(r)
for k, x in C.items(): print(f"  {k} copies: held {mean([float(r['held_all_votes']) for r in x]):.0%}, one vote per source {mean([float(r['held_one_vote']) for r in x]):.0%}, error of the plain mean {mean([float(r['mean']) for r in x]):.3f}")
P = [(float(r["change_percent"]), float(r["trial_percent"])) for r in rd("rows_pairs.csv")]
print(f"EXPERIENCE FROM ONE OTHER SET: helps in {sum(c < 0 for c, _ in P)} of {len(P)} pairs, harms by more than 2% in {sum(c > 2 for c, _ in P)}, worst {max(c for c, _ in P):+.1f}%; trial on the own past: {sum(c > 0 and t > 0 for c, t in P)} of {sum(c > 0 for c, _ in P)} harmful pairs noticed, {sum(c <= 0 and t > 0 for c, t in P)} false alarms among {sum(c <= 0 for c, _ in P)}")
R = {}
for r in rd("rows_teachers.csv"): R.setdefault(r["rule"], []).append(float(r["change_percent"]))
for k, v in R.items(): print(f"  {k}: {ci(v, T7)}, worst {max(v):+.1f}")
print("WARNING OF A POOR FORECAST: score of a limit on the error, percent against the same doubt for all")
W = {}
for r in rd("rows_warning.csv"): W.setdefault(r["sign"], []).append(float(r["limit_score"]))
N = "no warning (same doubt for all)"; pc = lambda a, b: [(x / y - 1) * 100 for x, y in zip(W[a], W[b])]
for k in W:
    if k != N: print(f"  {k}: {ci(pc(k, N), T7)}")
print("  all five signs against mean past error:", ci(pc("all five signs", "mean past error of the same series"), T7))
print("PLANTED BAD VALUES: mean scaled error, mean over the sets")
V = {}
for r in rd("rows_bad_values.csv"): V.setdefault(r["kind"], {}).setdefault(r["set"], []).append([float(r[c]) for c in ("nothing_done", "repair_always", "repair_guarded")])
for k, x in V.items(): a = [mean([mean([z[i] for z in v]) for v in x.values()]) for i in range(3)]; print(f"  {k}: nothing done {a[0]:.3f}, repaired always {a[1]:.3f}, repaired unless several in a row {a[2]:.3f}")
print("NEXT SKILL: points of correct answers against equal shares, 40 sets of 8 skills (95%)")
K = {}
for r in rd("rows_skills.csv"): K.setdefault((r["budget"], r["rule"]), []).append(float(r["mean_correct"]))
best = []
for (b, r), v in K.items():
    if r != "equal shares": d = [(x - y) * 100 for x, y in zip(v, K[b, "equal shares"])]; m = mean(d); h = 1.96 * (sum((x - m) ** 2 for x in d) / 39 / 40) ** .5; print(f"  {b} examples, {r}: {m:+.2f} [{m-h:+.2f}, {m+h:+.2f}]"); r != "all known afterwards" and m - h > 0 and best.append((b, r))
print("  rules better than equal shares beyond doubt:", best or "none")
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "check.txt").read_text(): sys.exit("the output differs from check.txt")
