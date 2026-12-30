"""Calculates every number of README.md again from worlds.csv. Needs Python 3.8 or newer and nothing else: python3 -I check.py
Layouts count equally; 99% interval: the wider of a normal one and a resampling one. It checks the arithmetic, not how the scores came about."""
import io, sys
SHOWN, sys.stdout = sys.stdout, io.StringIO()        # keep the output, to compare it at the end
import csv, math, os, random, statistics as st, sys
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "worlds.csv")))); r = random.Random(1); bad = len(R) != 45
n = lambda x, a: int(x["exam solved of 40: " + a]); pts = lambda x, a: 100 * n(x, a) / 40; odd = lambda x, a: math.log((n(x, a) + .5) / (40 - n(x, a) + .5)); more = lambda f: lambda x: f(x, "A and B") - f(x, "A") - f(x, "B") + f(x, "neither"); minus = lambda a, b: lambda x: pts(x, a) - pts(x, b)
for a, e, l in (("neither", 15.6, 17.9), ("A", 15.3, 15.0), ("B", 43.7, 17.9), ("A and B", 54.2, 53.0)):
    p, q = st.fmean(pts(x, a) for x in R), st.fmean(int(x["learning solved of 150: " + a]) / 1.5 for x in R); ok = abs(p - e) < .051 and abs(q - l) < .051; bad += not ok; print("OK  " if ok else "FAIL", f"{a:8} exam {p:.1f} of 100, learning problems {q:.1f} of 100")
for name, f, said, above in (("I1 more than the sum, points", more(pts), 10.778, True), ("I2 more than the sum, log odds", more(odd), .484, True), ("I3 both minus B alone, points", minus("A and B", "B"), 10.444, True), ("I4 A alone minus neither", minus("A", "neither"), -.333, False), ("I5 B alone minus neither", minus("B", "neither"), 28.111, True), ("I7 both minus A alone", minus("A and B", "A"), 38.889, True)):
    G = {}; [G.setdefault(x["layout"], []).append(f(x)) for x in R]; m = st.fmean(map(st.fmean, G.values())); s = math.sqrt(sum(st.variance(v) / len(v) for v in G.values())) / len(G)
    B = sorted(st.fmean(st.fmean(r.choices(v, k=len(v))) for v in G.values()) for _ in range(10000)); lo, hi = min(B[50], m - 2.5758 * s), max(B[9949], m + 2.5758 * s); ok = abs(m - said) < 6e-4 and (lo > 0) == above; bad += not ok; V = [y for v in G.values() for y in v]
    print("OK  " if ok else "FAIL", f"{name:31} {m:+7.2f} [{lo:+.2f}, {hi:+.2f}]", {k: round(st.fmean(v), 2) for k, v in sorted(G.items())}, "worlds above/equal/below", sum(y > 1e-9 for y in V), sum(abs(y) <= 1e-9 for y in V), sum(y < -1e-9 for y in V))
print("All numbers follow from the table." if not bad else f"{bad} do NOT follow.")
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "check.txt").read_text(): sys.exit("the output differs from check.txt")
sys.exit(bool(bad))
