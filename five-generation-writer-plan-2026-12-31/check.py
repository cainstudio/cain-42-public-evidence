"""python3 -I check.py : checks the frozen files and recounts the pilot. No result of the planned test is here yet."""
import collections, csv, hashlib
from pathlib import Path
H = Path(__file__).resolve().parent; here = {"SPEC.md": "PLAN.md"}; missing = []; same = 0
for l in (H / "FROZEN.sha256").read_text().splitlines():
    h, n = l.split("  ", 1); p = H / here.get(n, n)
    if not p.exists(): missing.append(n); continue
    assert hashlib.sha256(p.read_bytes()).hexdigest() == h, "changed since the freeze: " + n
    same += 1
print(same, "files are exactly as frozen; not in this folder:", ", ".join(missing))
c = collections.defaultdict(lambda: [0, 0])
for x in csv.DictReader(open(H / "pilot.csv")): k = c[x["engine"].split(" #")[0]]; k[0] += int(x["correct"]); k[1] += 1
print("pilot, two runs, 140 practice tasks, share solved (NOT a result):")
for a, (r, n) in c.items(): print(f"  {a:34}{100 * r / n:5.1f}%")
