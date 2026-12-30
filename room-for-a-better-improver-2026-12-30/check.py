"""Calculates every number of README.md again from the two tables. Python 3.8 or newer, nothing else: python3 -I check.py
Intervals and p values: Student's t over the 24 runs."""
import csv, itertools, math, statistics as st, sys
from collections import Counter
from pathlib import Path
D = Path(__file__).resolve().parent; OUT = []; say = OUT.append
def table(n): return [(r, [float(v) for k, v in r.items() if k.startswith("task_")]) for r in csv.DictReader(open(D / n))]
def tail(t, df):
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(math.pi); a, b, n = math.atan(t / math.sqrt(df)), math.pi / 2, 2000; h = (b - a) / n; f = lambda u: max(0.0, math.cos(u)) ** (df - 1)
    return c * h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))
def paired(d): m = st.fmean(d); e = st.stdev(d) / math.sqrt(len(d)); return m, m - 2.0686576 * e, m + 2.0686576 * e, 2 * tail(abs(m / e), len(d) - 1)
A, B = table("choosing.csv"), table("measuring.csv"); first = {}
for r, s in A: first.setdefault(r["improver"], []).append(st.fmean(s))
say(f"1. CHOOSING: {len(first)} improvers, {len(A)} runs, {len(A[0][1])} tasks")
order = sorted(first, key=lambda k: -st.fmean(first[k]))
for k in order: say(f"{st.fmean(first[k]):.4f} {k}")
S = {(r["improver"], r["run"]): st.fmean(s) for r, s in B}; runs = sorted({r for _, r in S if r}); new = sorted({k for k, _ in S} - {"standard", "start program"}); start = S["start program", ""]
say(f"2. MEASURING: {len(runs)} new runs each, {len(B[0][1])} new tasks"); res = [(k, paired([S[k, r] - S["standard", r] for r in runs])) for k in new]
if set(new) != set([k for k in order if k != "standard"][:2]): sys.exit("the improvers measured are not the two best of the choosing step")
low = sorted(range(2), key=lambda i: res[i][1][3]); corr = [0, 0]; corr[low[0]] = min(1, 2 * res[low[0]][1][3]); corr[low[1]] = max(corr[low[0]], res[low[1]][1][3])
cpu = lambda k: st.fmean(float(r["cpu_seconds"]) for r, _ in B if r["improver"] == k)
for (k, (m, lo, hi, p)), q in zip(res, corr): say(f"{k} - standard: {m:+.4f} ({lo:+.4f} to {hi:+.4f}), corrected p {q:.3f}, processor time {cpu(k) / cpu('standard'):.2f} times; needed: at least +0.0150 and interval above 0 and p below 0.05: {'reached' if m >= .015 and lo > 0 and q < .05 else 'not reached'}")
n = Counter((r["improver"], int(r["calls"])) for r, _ in A + B if r["calls"]); usual = Counter(c for _, c in n.elements()).most_common(1)[0][0]
say(f"tries per run: {usual} in {sum(v for (_, c), v in n.items() if c == usual)} of {sum(n.values())} runs; others: " + "; ".join(f"{k}, {c} in {v} run" for (k, c), v in sorted(n.items()) if c != usual))
say("3. LOOKED AT AFTERWARDS"); m, lo, hi, _ = paired([S["standard", r] - start for r in runs]); say(f"standard - start program: {m:+.4f} ({lo:+.4f} to {hi:+.4f})")
v = [S["standard", r] for r in runs]; idx = list(itertools.combinations(range(len(v)), 2)); two = [(v[a] + v[b]) / 2 for a, b in idx]
def kept(g): x = [p + g - q >= .008 for (i, p), (j, q) in itertools.product(zip(idx, two), repeat=2) if not set(i) & set(j)]; return 100 * sum(x) / len(x)
for g in (0, .015, .03): say(f"two runs against two, rule 'mean gain at least 0.008', real gain {g:.3f}: kept in {kept(g):.0f} of 100 cases")
TEXT = "\n".join(OUT) + "\n"; print(TEXT, end="")
if "--write" in sys.argv: (D / "check.txt").write_text(TEXT)
elif TEXT != (D / "check.txt").read_text(): sys.exit("the output differs from check.txt")
