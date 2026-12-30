"""python3 -I recheck.py    Calculates every number of README.md from the raw rows. Plain Python."""
import io, sys
SHOWN, sys.stdout = sys.stdout, io.StringIO()        # keep the output, to compare it at the end
import json, math
from pathlib import Path
H = Path(__file__).resolve().parent; mean = lambda v: sum(v) / len(v)
def fisher(a, n, c, m): return sum(math.comb(n, i) * math.comb(m, a + c - i) for i in range(a, min(n, a + c) + 1) if 0 <= a + c - i <= m) / math.comb(n + m, a + c)
for name, key in (("B5", "has_library_reuse"), ("B6", "has_library_reuse"), ("B7", "has_library_reuse")):
    print(name)
    for arm, v in json.loads((H / f"{name}_RESULTS.json").read_text()).items():
        R = v["raw"]; print(f"  {arm:18} seeds {len(R)}  solved {mean([r['held_solve_rate'] for r in R]):.3f}  rule found {sum(r[key] for r in R)}/{len(R)}  improver operations {mean([r['improver_ops'] for r in R]):>7.0f}" + (f"  all operations {mean([r['total_ops'] for r in R]):>7.0f}" if "total_ops" in R[0] else ""))
D = json.loads((H / "L2_L3_RESULTS.json").read_text())
for level, key, good in (("l2", "use_library_final", True), ("l3", "improver_probe_levels_final", "hard")):
    print(level.upper())
    for arm, v in D[level].items():
        R = v["raw"]; print(f"  {arm:24} seeds {len(R)}  solved {mean([r['held_solve_rate'] for r in R]):.3f}  change adopted {sum(r[key] == good for r in R)}/{len(R)}  all operations {mean([r['total_ops'] for r in R]):>7.0f}")
print(f"chance of a difference this large by luck, one-sided exact test: 8/8 against 3/8 {fisher(8, 8, 3, 8):.3f}; 3/8 against 0/8 {fisher(3, 8, 0, 8):.3f}; 2/8 against 0/8 {fisher(2, 8, 0, 8):.3f}")
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "recheck.txt").read_text(): sys.exit("the output differs from recheck.txt")
