"""First looks against locked exams, counted from pairs.csv. Python 3 only.  python3 -I check.py [--write]"""
import csv, sys
from pathlib import Path
H = Path(__file__).resolve().parent; R = list(csv.DictReader(open(H / "pairs.csv"))); out = []
for r in R: r["a"], r["b"] = float(r["first"]), float(r["exam"]); out.append(f"{r['study']:27}{r['comparison']:62}{r['a']:+.3f} -> {r['b']:+.3f}" + ("  sign turned" if r["a"] * r["b"] < 0 else ""))
out.append(f"\n{len(R)} pairs from {len({r['study'] for r in R})} studies; {sum(r['a'] * r['b'] < 0 for r in R)} turned their sign; {sum(abs(r['a']) < .01 for r in R)} first looks smaller than .01")
for n, f in (("not the best of many", lambda k: k == "no"), ("looked at afterwards", lambda k: k == "looked at afterwards"), ("best of many", lambda k: k.startswith("best of"))):
    v = sorted(round(r["b"] / r["a"], 2) for r in R if f(r["best_of_many"]) and abs(r["a"]) >= .01); out.append(f"{n}: {len(v)} pairs, share of the first look left in the exam: {' '.join(f'{x:.2f}' for x in v)}")
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("differs from check.txt")
