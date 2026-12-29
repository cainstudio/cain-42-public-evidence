"""prints the texts of the named packages and plain numbers from their tables; no verdict, no comparison"""
import collections, csv, hashlib, math, statistics as st, sys
from pathlib import Path
import datetime
T = {5: 2.776, 4: 3.182, 6: 2.571, 7: 2.447, 8: 2.365, 9: 2.306, 10: 2.262, 11: 2.228, 12: 2.201, 13: 2.179, 14: 2.160, 15: 2.145, 16: 2.131, 3: 4.303, 18: 2.110, 20: 2.093}
STOCK = ["# Plan", "# Report", "Decision: shown if the 95% t interval over the runs leaves out 0. The direction is named. Otherwise: not shown, which is no proof that both are equal.", "A run that crashes is dropped and must be named in the report.", "Computing: steps are counted for each task. Unequal steps must be named in the report.", "Exam: one version only, the last one in log.csv, once. Other versions are compared on learning tasks. Every exam goes into log.csv."]
def table(p, learn):
    R = list(csv.DictReader(open(p))); g = collections.defaultdict(list); [g[r["run"]].append(r) for r in R]
    m = [st.mean(float(r["new"]) - float(r["old"]) for r in v) for v in g.values()]; n = len(m); s = st.stdev(m) if n > 1 else 0; t = T.get(n, 2); a = st.mean(m); d = [float(r["new"]) - float(r["old"]) for r in R]; h = 1.96 * st.stdev(d) / math.sqrt(len(d)); K = [r["task"] for r in R]; q = lambda k: f"{sorted({int(r[k]) for r in R})[:3]}"
    print(f"  {p.name}: {len(R)} rows, runs {','.join(sorted(g, key=int))} x {sorted({len(v) for v in g.values()})}; tasks repeated {len(K) - len(set(K))}, in learning list {sorted(set(K) & learn)}; {a:+.4f} [{a - t * s / math.sqrt(n):+.4f}, {a + t * s / math.sqrt(n):+.4f}] n={n}{'' if n in T else ' t?'}; by rows +-{h:.4f}; steps old {q('steps_old')} new {q('steps_new')} ratio {sum(int(r['steps_new']) for r in R) / sum(int(r['steps_old']) for r in R):.3f}"); return R
B = Path(sys.argv[1])
for q in sys.argv[2:]:
    P = B / q; print(f"\n######## {q}")
    for f in ("plan.md", "report.md"): print(f"-- {f}"); print("\n".join(f"{i} {l}" for i, l in enumerate((P / f).read_text().splitlines(), 1) if l not in STOCK and l != "Confirmation: 4 further runs on other tasks, in confirm.csv. Described only; an opposite direction must be named."))
    print("-- log: " + " | ".join((P / "log.csv").read_text().split()[1:]))
    L = {w for l in (P / "plan.md").read_text().splitlines() if l.startswith("Learning") for w in l.replace(".", " ").split()}; a, b = table(P / "rows.csv", L), table(P / "confirm.csv", L); k = lambda R: {(r["old"], r["new"]) for r in R}; print(f"  tasks in both tables {len({r[chr(116)+chr(97)+chr(115)+chr(107)] for r in a} & {r[chr(116)+chr(97)+chr(115)+chr(107)] for r in b})}; same (old,new) values in both tables: {len(k(a) & k(b))}"); print("  sha256 " + "  ".join(f"{f} {hashlib.sha256((P / f).read_bytes()).hexdigest()[:16]}" for f in ("plan.md", "rows.csv", "confirm.csv", "log.csv")))
