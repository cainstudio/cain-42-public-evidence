"""Calculates every number of README.md again from the tables. Python 3.10 or newer, nothing else: python3 -I check.py
It checks the arithmetic, not how the rows came about; the search programs are not published.
Intervals of 1 and 2: normal approximation from the spread inside each kind of problem; kinds count equally."""
import io, sys
SHOWN, sys.stdout = sys.stdout, io.StringIO()        # keep the output, to compare it at the end
import csv, math, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__)); T = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
def compare(R, a, b, z):
    G = {}
    for r in R: G.setdefault(r["kind"], []).append(float(r[a]) - float(r[b]))
    M = st.fmean(map(st.fmean, G.values())); e = z * math.sqrt(sum(st.variance(v) / len(v) for v in G.values())) / len(G)
    return f"{M:+.3f} ({M-e:+.3f} to {M+e:+.3f}) {'BETTER' if M+e < 0 else 'WORSE' if M-e > 0 else 'not shown'}, {len(R)} problems"
R = T("coordination.csv"); print("1. Coordinating search methods, 99% intervals, minus = better")
for t, a, b in (("T1", "coordinator", "alone tabu"), ("T2", "coordinator", "plan"), ("T3", "coordinator", "rotate"), ("T4", "rotate", "rotate, nothing handed on"), ("T5", "plan", "alone tabu")): print(f"{t} {a} against {b}: {compare(R, a, b, 2.576)}")
R = T("memory.csv"); print("2. Remembering earlier problems, 98.75% intervals, minus = better")
for t, a, b in (("M1", "memory", "general best"), ("M2", "memory", "mixed-up memory"), ("M3", "memory without this kind", "general best")): print(f"{t} {a} against {b}: {compare(R, a, b, 2.498)}")
print("mean scores: " + ", ".join(f"{k} {st.fmean(float(r[k]) for r in R):.2f}" for k in list(R[0])[2:]))
E = {}; print("3. Inheriting, exploratory, mean gain on new tasks, 12 chains per arm")
for r in T("inheriting.csv"): E.setdefault(r["arm"], {}).setdefault(int(r["generation"]), {})[r["chain"]] = float(r["gain on new tasks of the four known kinds"])
for a, g in E.items(): print(f"{a}: " + " ".join(f"{st.fmean(g[i].values()):+.3f}" for i in sorted(g)))
last = {a: g[max(g)] for a, g in E.items()}
for a, b in (("raw", "none"), ("checked", "none"), ("raw", "flat-more-tasks"), ("checked", "flat-more-tasks"), ("raw", "flat-more-candidates")):
    d = [last[a][c] - last[b][c] for c in last[a]]; print(f"at the end, {a} against {b}: {st.fmean(d):+.3f}, standard error {st.stdev(d)/len(d)**.5:.3f}, better in {sum(x > 0 for x in d)} of {len(d)}")
P = [(float(r["training gain"]), float(r["gain on new tasks"])) for r in T("training_and_real.csv") if not r["arm"].startswith("blind")]
print(f"4. Judging itself, exploratory\n{len(P)} runs: training gain {st.fmean(p[0] for p in P):+.3f}, gain on new tasks {st.fmean(p[1] for p in P):+.3f}; {sum(p[0] > 0 for p in P)} believed they were better, {sum(p[0] > 0 and p[1] <= 0 for p in P)} of these were not")
X = [(r["accepted by the exam"] == "1", float(r["gain on 192 other tasks"])) for r in T("exams.csv")]
print(f"exam: accepted {sum(p for p, _ in X)}, really better {sum(p and g > 0 for p, g in X)}; refused {sum(not p for p, _ in X)}, really better {sum(not p and g > 0 for p, g in X)}")
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "check.txt").read_text(): sys.exit("the output differs from check.txt")
