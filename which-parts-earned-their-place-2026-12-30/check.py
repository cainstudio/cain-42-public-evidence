"""Which parts of our research earned their place? Python 3.8 or newer, nothing else.
python3 -I check.py [--write]   1. compares each outcome in tests.csv with ../REGISTRY.json   2. makes the table again and compares with check.txt.  --write makes check.txt anew.
Rule, fixed before the table was made: EARNED = at least one planned test won and none not won. mixed = both. NOT EARNED = no planned test won.
Exploratory wins never count as wins; exploratory failures count as doubts."""
import csv, json, sys
from pathlib import Path
H = Path(__file__).resolve().parent; T = list(csv.DictReader(open(H / "tests.csv"))); G = {}
E = {e["id"]: e for p in json.load(open(H.parent / "REGISTRY.json"))["packages"] for e in p["experiments"]}
for t in T:
    e = E.get(t["test"])
    if not e or (e["outcome"], "no" if e["exploratory"] else "yes") != (t["outcome"], t["planned"]): sys.exit(f"differs from the registry: {t['test']}")
    won = t["outcome"] == "CONTRADICTED" if t["counts"].startswith("a contradiction") else (t["outcome"] == "SUPPORTED") != t["counts"].startswith("a win")
    g = G.setdefault(t["part"], [0, 0, 0, t["what did as well, or where it holds"]]); g[0 if won and t["planned"] == "yes" else 1 if won else 2] += 1
V = {p: "NOT EARNED" if not w else "mixed" if l else "EARNED" for p, (w, x, l, _) in G.items()}; O = ["EARNED", "mixed", "NOT EARNED"]
out = [f"{len(G)} parts, {len(T)} tests: " + ", ".join(f"{sum(v == o for v in V.values())} {o}" for o in O), "", "| Part | Verdict | Planned tests won | Won, not planned | Not won | What did as well, or where it holds |", "|---|---|---|---|---|---|"]
for o in O: out += [f"| {p} | {o} | {w} | {x} | {l} | {r} |" for p, (w, x, l, r) in G.items() if V[p] == o]
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("differs from check.txt")
