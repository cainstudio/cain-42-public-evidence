"""How many real improvements did one line of generations ever make? Counts from the published rows of ../generation-history-2026-12-28.
An improvement = adopted AND a higher mean held-out score than the parent (the rule of that package).
Compares lines.csv with the rows and the output with check.txt. Python 3 only: python3 -I check.py"""
import csv, io, sys
from collections import Counter, defaultdict
from pathlib import Path
H = Path(__file__).resolve().parent; D = H.parent / "generation-history-2026-12-28/data"; SHOWN, sys.stdout = sys.stdout, io.StringIO(); ROWS = {}
START = {"p11_greedy": "p11_bc314d238684", "p11_ucb1": "p11_cbe55ccde2e5"}   # the two fixed start programs        # the two starting programs, from the package's own check
T = lambda n: list(csv.DictReader(open(D / n, newline="")))
S = {(r["campaign"], r["program"]): r for r in T("held_out_scores.csv")}; L = defaultdict(list)
for r in T("generations.csv"):
    if r["campaign"] != "stage14": L[r["campaign"], r["phase"], r["arm"], int(r["lineage"])].append(r)
def score(c, ph, prog):
    a, b = ("T_transfer", "T_transfer_b36") if ph == "phase_b" else ("T_orig", "T_budget"); t = S[c, prog]; return (float(t[a]) + float(t[b])) / 2
def show(name, keys):
    n, run, down, length = Counter(), Counter(), 0, Counter(); held = Counter()
    for k in keys:
        c, ph, arm, rep = k; v = sorted(L[k], key=lambda r: int(r["generation"])); before = start = score(c, ph, START["p11_ucb1" if ph == "phase_b" and rep % 2 else "p11_greedy"])
        ups = []
        for r in v:
            now = score(c, ph, r["champion"]); up = r["adopted"] == "yes" and now > before; ups.append(up); down += r["adopted"] == "yes" and now < before; before = now
        best = cur = 0
        for u in ups: cur = cur + 1 if u else 0; best = max(best, cur)
        ROWS[k] = [c, ph, arm, str(rep), L[k][0]["role"], str(len(v)), str(sum(ups)), str(best), f"{start:.6f}", f"{before:.6f}"]
        n[sum(ups)] += 1; run[best] += 1; length[len(v)] += 1; held["end above start"] += before > start; held["end below start"] += before < start
    print(f"{name}: {len(keys)} lines, generations per line {dict(sorted(length.items()))}")
    print("  improvements in one line:   ", ", ".join(f"{i}: {n[i]}" for i in range(max(n) + 1)))
    print("  longest run without a break:", ", ".join(f"{i}: {run[i]}" for i in range(max(run) + 1)))
    print(f"  steps adopted although worse on held-out tasks: {down};  lines ending above their start: {held['end above start']}, below: {held['end below start']}")
K = sorted(L); roles = {k: L[k][0]["role"] for k in K}; print("roles:", Counter(roles.values()))
show("all arms", K)
for ro in sorted(set(roles.values())): show(ro, [k for k in K if roles[k] == ro])
show("Stage 13 only", [k for k in K if k[0] == "stage13"])
HEAD = ["campaign", "phase", "arm", "lineage", "role", "generations", "improvements", "longest run", "score at the start", "score at the end"]
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if "--write" in sys.argv:
    with open(H / "lines.csv", "w", newline="") as f: csv.writer(f, lineterminator="\n").writerows([HEAD] + [ROWS[k] for k in K])
    (H / "check.txt").write_text(TEXT)
if list(csv.reader(open(H / "lines.csv", newline=""))) != [HEAD] + [ROWS[k] for k in K]: sys.exit("lines.csv differs from the published generations")
if TEXT != (H / "check.txt").read_text(): sys.exit("the output differs from check.txt")
