"""Calculates every number of README.md again from worlds.csv. Needs Python 3.8 or newer and nothing else: python3 -I check.py
Layouts count equally. The interval is the wider of a normal one and a resampling one, 99%. It checks the arithmetic, not how the scores came about."""
import io, sys
SHOWN, sys.stdout = sys.stdout, io.StringIO()        # keep the output, to compare it at the end
import csv, math, os, random, statistics as st, sys
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "worlds.csv")))); E = "exam solved of 40: "; r = random.Random(1)
T = [("T1", "half", .0317), ("T2", "early", .0456), ("T3", "none", .0894), ("T4", "random", .2633), ("T5", None, .1419), ("T6", "round 3", .0461), ("T7", "direct", .21)]
bad = len(R) != 45; print(len(R), "worlds")
for t, a, said in T:
    G = {}
    for x in R: G.setdefault(x["layout"], []).append((int(x[E + "growing"]) - int(x[E + a])) / 40 if a else (int(x["learning solved of 150, growing, round 6"]) - int(x["learning solved of 150, half, end"])) / 150)
    m = st.fmean(map(st.fmean, G.values())); s = math.sqrt(sum(st.variance(v) / len(v) for v in G.values())) / len(G)
    B = sorted(st.fmean(st.fmean(r.choices(v, k=len(v))) for v in G.values()) for _ in range(10000)); lo, hi = min(B[50], m - 2.5758 * s), max(B[9949], m + 2.5758 * s)
    ok = abs(m - said) < 6e-5 and lo > 0; bad += not ok; V = [y for v in G.values() for y in v]
    print("OK  " if ok else "FAIL", t, f"growing minus {a or 'half, learning problems':24} {100*m:+6.2f} points [{100*lo:+.2f}, {100*hi:+.2f}]", {k: round(100 * st.fmean(v), 1) for k, v in sorted(G.items())}, "better/equal/worse", sum(y > 0 for y in V), sum(y == 0 for y in V), sum(y < 0 for y in V))
print("Control with the same six rounds for everybody"); Q = {x["world"]: x for x in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "control.csv")))}
for t, arm, what, said in (("K1", "handed over once", "exam", .0367), ("K2", "handed over once", "learning", .1764), ("K3", "nothing handed over", "exam", .1133), ("K4", "nothing handed over", "learning", .3714)):
    n = 40 if what == "exam" else 150; G = {}
    for x in R: G.setdefault(x["layout"], []).append((int(x[E + "growing"] if what == "exam" else x["learning solved of 150, growing, round 6"]) - int(Q[x["world"]][f"{what} solved of {n}: six rounds, {arm}"])) / n)
    m = st.fmean(map(st.fmean, G.values())); s = math.sqrt(sum(st.variance(v) / len(v) for v in G.values())) / len(G)
    B = sorted(st.fmean(st.fmean(r.choices(v, k=len(v))) for v in G.values()) for _ in range(10000)); lo, hi = min(B[50], m - 2.5758 * s), max(B[9949], m + 2.5758 * s); ok = abs(m - said) < 6e-5 and lo > 0; bad += not ok; V = [y for v in G.values() for y in v]
    print("OK  " if ok else "FAIL", t, f"growing minus {arm}, {what:8}", f"{100*m:+6.2f} points [{100*lo:+.2f}, {100*hi:+.2f}]", {k: round(100 * st.fmean(v), 1) for k, v in sorted(G.items())}, "better/equal/worse", sum(y > 0 for y in V), sum(y == 0 for y in V), sum(y < 0 for y in V))
print("Control for processor time: one hand-over at half time with 35% more computing"); Q = {x["world"]: x for x in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "control_time.csv")))}; bad += len(Q) != 45
for t, what, said, above in (("H1", "exam", 0, False), ("H2", "learning", .0919, True)):
    n = 40 if what == "exam" else 150; G = {}
    for x in R: G.setdefault(x["layout"], []).append((int(x[E + "growing"] if what == "exam" else x["learning solved of 150, growing, round 6"]) - int(Q[x["world"]][f"{what} solved of {n}: half time, 35% more computing"])) / n)
    m = st.fmean(map(st.fmean, G.values())); s = math.sqrt(sum(st.variance(v) / len(v) for v in G.values())) / len(G)
    B = sorted(st.fmean(st.fmean(r.choices(v, k=len(v))) for v in G.values()) for _ in range(10000)); lo, hi = min(B[50], m - 2.5758 * s), max(B[9949], m + 2.5758 * s); ok = abs(m - said) < 6e-5 and (lo > 0) == above; bad += not ok; V = [y for v in G.values() for y in v]
    print("OK  " if ok else "FAIL", t, f"growing minus the rival with more computing, {what:8}", f"{100*m:+6.2f} points [{100*lo:+.2f}, {100*hi:+.2f}]", {k: round(100 * st.fmean(v), 1) for k, v in sorted(G.items())}, "better/equal/worse", sum(y > 0 for y in V), sum(y == 0 for y in V), sum(y < 0 for y in V), "" if above else "NOT above zero")
M = [(float(q["processor seconds: growing (measured in six worlds)"]), float(q["processor seconds: half time, 35% more"])) for q in Q.values() if q["processor seconds: growing (measured in six worlds)"]]; print(f"processor seconds in {len(M)} worlds: growing {sum(a for a, _ in M):.0f}, the rival with more computing {sum(b for _, b in M):.0f}")
print("growing, learning problems solved after each round:", [round(st.fmean(int(x[f"learning solved of 150, growing, round {i}"]) for x in R), 1) for i in range(1, 7)])
print("All numbers follow from the table." if not bad else f"{bad} do NOT follow.")
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "check.txt").read_text(): sys.exit("the output differs from check.txt")
sys.exit(bool(bad))
