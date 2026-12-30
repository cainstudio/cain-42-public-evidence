"""Counts the tables of this page from the rows. Python 3 only.  python3 -I check.py [--write]"""
import csv, sys
from pathlib import Path
H = Path(__file__).resolve().parent; read = lambda f: list(csv.DictReader(open(H / f, newline=""))); out = []
for name, f in (("evidence checker, tests before", "planted_before.csv"), ("evidence checker repaired, 67 tests", "planted_after.csv")):
    R = read(f); assert [int(r["number"]) for r in R] == list(range(len(R))) and {r["noticed"] for r in R} <= {"0", "1"}; n = sum(r["noticed"] == "1" for r in R); out.append(f"{name}: planted {len(R)}, noticed {n} ({min(round(100*n/len(R)), 100 if n == len(R) else 99)}%), not noticed {len(R)-n}")
    K = {}
    for r in R: k = "part of a condition dropped" if r["change"].startswith("part") else "comparison changed" if " to " in r["change"] else r["change"]; K.setdefault(k, []).append(r["noticed"] == "1")
    out += [f"    {k}: {sum(v)} of {len(v)}" for k, v in sorted(K.items())]
L = read("libraries.csv"); a, b = sum(int(r["planted"]) for r in L), sum(int(r["noticed"]) for r in L)
out += [f"nine other libraries: planted {a}, noticed {b} ({100*b/a:.0f}%); lowest {min(100*int(r['noticed'])/int(r['planted']) for r in L):.0f}%, highest {max(100*int(r['noticed'])/int(r['planted']) for r in L):.0f}%"]
for name, f in (("malformed packages, checker before", "malformed_before.txt"), ("malformed packages, checker repaired", "malformed_after.txt")):
    X = (H / f).read_text().splitlines(); n = {k: int(X[-1].split(k + " ")[1].split(",")[0]) for k in ("refused", "accepted", "checker stopped")}; assert n["accepted"] == sum(x.startswith("  accepted:") for x in X); out.append(f"{name}: {sum(n.values())} in all, " + ", ".join(f"{k} {v}" for k, v in n.items()))
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("differs from check.txt")
