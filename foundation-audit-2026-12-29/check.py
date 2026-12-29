"""Compares README.md with its tables and with the claim list. Python 3 only: python3 -I check.py [--write]"""
import collections, csv, sys
from pathlib import Path
H = Path(__file__).resolve().parent; T = lambda n: list(csv.DictReader((H / n).open())); page = (H / "README.md").read_text(); out = []
E = T("e181_steps.csv"); up = sum(float(r["campaign interval low"]) > 0 for r in E); C = collections.defaultdict(list); [C[r["chain"]].append(float(r["gain over parent"])) for r in E]
out.append(f"E181: {len(C)} chains, {len(E)} steps, clearly better than the parent: {up}; sums " + ", ".join(f"{sum(v):.3f}" for v in C.values()) + f"; share of the first three: {100 * sum(sum(v[:3]) for v in C.values()) / sum(map(sum, C.values())):.0f}%")
for r in T("lines.csv"): out.append(f"{r['line']}: {r['better than their parent']} of {r['steps']}, permission: {r['who gave permission']}")
for r in T("parts.csv"): out.append(f"{r['part']}: {r['own tests passed'] or 'none'} passed, connected: {r['connected to the governed loop']}")
K = collections.Counter(r["what the registry says"] for r in T("claims.csv")); out.append("claims: " + ", ".join(f"{k} {v}" for k, v in sorted(K.items()))); R = collections.Counter(r["check program"] for r in T("claims.csv")); out.append("check programs: " + ", ".join(f"{k} {v}" for k, v in sorted(R.items())))
assert up == 18 and "91%" in page and K["SUPPORTED"] == 9 and K["CONTRADICTED"] == 3 and sum(K.values()) == 23 and R["ran without an error"] == 12 and R["none"] == 6
for r in T("parts.csv"): assert f"| {r['part'].replace(' open core', ', open core')} |" in page and (not r["own tests passed"].isdigit() or f"{int(r['own tests passed']):,}" in page), r["part"]
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("DIFFERENT from check.txt")
