"""Calculates every number of README.md again from the tables. Python 3.8 or newer, nothing else: python3 -I check.py
It checks the arithmetic, not how the rows came about; the programs are not published."""
import io, sys
SHOWN, sys.stdout = sys.stdout, io.StringIO()        # keep the output, to compare it at the end
import csv, os, statistics as st, sys
H = os.path.dirname(os.path.abspath(__file__)); T = lambda n: list(csv.reader(open(os.path.join(H, n))))
h, *R = T("textbook.csv"); print("1. Textbook method against ours, new problems solved, of 100")
for t in dict.fromkeys(r[0] for r in R):
    Z = [(int(r[3]), int(r[4]), r[2]) for r in R if r[0] == t]; print(f"{t}: {len(Z)} worlds, diagram {2.5*st.fmean(z[0] for z in Z):.1f}, ours {2.5*st.fmean(z[1] for z in Z):.1f}, diagram better in {sum(z[0] > z[1] for z in Z)}")
    for l in sorted({z[2] for z in Z}): Y = [z for z in Z if z[2] == l]; print(f"   layout {l}: {2.5*st.fmean(z[0] for z in Y):.1f} against {2.5*st.fmean(z[1] for z in Y):.1f}")
h, *R = T("generations.csv"); print("2. Gates in twelve circuits, fewer is better"); print("nine generations:", " ".join(r[3] for r in R if r[0] == "nine generations"))
E = {r[1]: int(r[3]) for r in R if r[0] == "five generations" and r[2] == "5"}; O = {r[1]: int(r[3]) for r in R if r[0].startswith("one run")}
for s in E: print(f"seed {s}: five generations {E[s]}, one run with the same work {O[s]}")
print(f"generations better in {sum(E[s] < O[s] for s in E)} of {len(E)}, mean {st.fmean(E.values()):.1f} against {st.fmean(O.values()):.1f}")
def share(n, first): h, *R = T(n); return h, [[float(x) for x in r[first:]] for r in R]
h, R = share("planning_known.csv", 1); print(f"3. Planning, chances known, {len(R)} projects, share of the possible money"); [print(f"   {h[j+1]}: {100*sum(r[j] for r in R)/sum(r[0] for r in R):.1f}") for j in range(len(R[0]))]
h, R = share("planning_changed.csv", 1); print(f"4. Planning, chances learned, {len(R)} projects, share of the possible money")
for a, top in (("same", "same: knows the chances"), ("changed", "changed: knows the change")): t = sum(r[h.index(top) - 1] for r in R); [print(f"   {n}: {100*sum(r[j] for r in R)/t:.1f}") for j, n in enumerate(h[1:]) if n.startswith(a)]
h, *R = T("planning_series.csv"); MAIN = ("no change", "slower", "faster", "two jobs swap", "little by little"); print(f"5. Twelve projects in a row, {len(R)} development worlds, share of the possible money, five kinds of world count equally")
A = sorted(((st.fmean(st.fmean(float(r[j]) for r in R if r[1] == k) for k in MAIN), h[j]) for j in range(2, len(h))), reverse=True); [print(f"   {n}: {v:.1f}") for v, n in A]
for k in ("two changes", "there and back"): print(f"   {k}: ours {st.fmean(float(r[h.index('ours: notices slower or faster')]) for r in R if r[1] == k):.1f}, published change detection {st.fmean(float(r[h.index('published change detection')]) for r in R if r[1] == k):.1f}")
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "check.txt").read_text(): sys.exit("the output differs from check.txt")
