"""Calculates every number of README.md again from the three tables. Python 3.8 or newer, nothing else: python3 -I check.py
Intervals: 95%, Student's t over the 16 seeds, or normal over the 480 tasks."""
import io, sys
SHOWN, sys.stdout = sys.stdout, io.StringIO()        # keep the output, to compare it at the end
import csv, math, statistics as st
from collections import Counter, defaultdict
from pathlib import Path
D = Path(__file__).resolve().parent; T = lambda n: list(csv.DictReader(open(D / n))); Q15 = 2.131449546
def holm(p):
    o = sorted(range(len(p)), key=lambda i: p[i]); out = [0] * len(p); top = 0
    for k, i in enumerate(o): top = max(top, min(1, (len(p) - k) * p[i])); out[i] = top
    return out
def flip(d):
    """exact sign-flip test; equal results count as they are"""
    d = [round(x * 1e6) for x in d]; sums = Counter({0: 1})
    for x in d:
        new = Counter()
        for s, n in sums.items(): new[s + x] += n; new[s - x] += n
        sums = new
    return sum(n for s, n in sums.items() if abs(s) >= abs(sum(d))) / 2 ** len(d)
C = T("candidates.csv"); F = {(r["way"], int(r["seed"]), int(r["generation"])): float(r["score"]) for r in T("final.csv")}; seeds = sorted({k[1] for k in F}); W = ("settings", "random", "directed")
print("1. FINAL TASKS, last generation, 16 seeds")
pairs = [("settings", "start"), ("random", "start"), ("directed", "start"), ("directed", "settings"), ("directed", "random")]; diff = [[F[a, s, 3] - F[b, s, 3] for s in seeds] for a, b in pairs]; H = holm([flip(d) for d in diff])
for (a, b), d, h in zip(pairs, diff, H): m = st.fmean(d); e = Q15 * st.stdev(d) / 4; print(f"{a} - {b}: {m:+.4f} ({m-e:+.4f} to {m+e:+.4f}), corrected p {h:.2f}; better {sum(x > 0 for x in d)}, worse {sum(x < 0 for x in d)}, same {sum(x == 0 for x in d)}")
print("2. ACCEPTED STEPS")
acc = [r for r in C if r["decision"] == "accepted"]; print(f"candidates {len(C)}, accepted {len(acc)}, of these made straight from the start program {sum(r['parent'] == 'start' for r in acc)}, from {len({r['seed'] for r in acc})} seeds")
for w in W:
    n = Counter(len({r["generation"] for r in acc if r["way"] == w and int(r["seed"]) == s}) for s in seeds); print(f"{w}: lines with 0 / 1 / 2 or more accepted steps {n[0]} / {n[1]} / {n[2] + n[3]}; accepted {sum(r['way'] == w for r in acc)} of {sum(r['way'] == w for r in C)}; calls {sum(int(r['calls']) for r in C if r['way'] == w)}")
ch = Counter(r["way"] for r in T("final.csv") if r["strategy_changed"] == "1"); print("changes of the way of improving:", dict(ch))
print("3. HOW OFTEN WOULD A REAL GAIN BE ACCEPTED? (rule: gain at least 0.008 and interval above 0; normal approximation)")
sd = [float(r["spread"]) for r in C if float(r["spread"]) > 0]; phi = lambda z: .5 * (1 + math.erf(z / math.sqrt(2)))
for g in (.015, .03): print(f"real gain {g}: " + ", ".join(f"{n} tasks {100 * st.fmean(1 - phi((max(.008, 1.96 * s / math.sqrt(n)) - g) / (s / math.sqrt(n))) for s in sd):.0f}%" for n in (30, 120, 300, 480)))
print("4. ACCEPTED PROGRAMS THAT WERE ALSO SCORED IN OTHER SEEDS OR GENERATIONS (looked at afterwards)")
at = defaultdict(set); [at[r["program"]].add((r["seed"], r["generation"])) for r in acc]; gain = {r["program"]: float(r["gain"]) for r in acc}; other = defaultdict(dict)
for r in C:
    if r["program"] in at and r["parent"] == "start" and (r["seed"], r["generation"]) not in at[r["program"]]: other[r["program"]][r["seed"], r["generation"]] = float(r["gain"])
print(f"different accepted programs {len(at)}, also scored elsewhere {len(other)}, {sum(map(len, other.values()))} times")
for p in sorted(other, key=lambda p: gain[p]): print(f"  gain where accepted {gain[p]:+.4f}, elsewhere {st.fmean(other[p].values()):+.4f} ({len(other[p])} times)")
print("5. FIVE HAND-WRITTEN PROGRAMS AGAINST THE START, 480 other tasks (exploratory)")
X = T("fixed_programs.csv"); S = {(r["program"], r["task"]): r for r in X}; tasks = sorted({r["task"] for r in X}, key=int); P = [p for p in dict.fromkeys(r["program"] for r in X) if p != "start"]; out = []
for p in P: d = [float(S[p, t]["score"]) - float(S["start", t]["score"]) for t in tasks]; m = st.fmean(d); e = st.stdev(d) / math.sqrt(len(d)); out.append((p, m, e, math.erfc(abs(m / e) / math.sqrt(2)), d))
cpu = lambda p: st.fmean(float(S[p, t]["cpu_seconds"]) for t in tasks)
for (p, m, e, q, d), h in zip(out, holm([o[3] for o in out])): print(f"{p}: {m:+.4f} ({m-1.96*e:+.4f} to {m+1.96*e:+.4f}), corrected p {h:.3f}, processor time {cpu(p) / cpu('start'):.0f} times the start")
d = next(o[4] for o in out if o[0] == "quadratic model")
for f in sorted({r["family"] for r in X}): v = [x for x, t in zip(d, tasks) if S["start", t]["family"] == f]; print(f"  quadratic model on {f} tasks: {st.fmean(v):+.4f} ({len(v)} tasks)")
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if "--write" in sys.argv: (D / "check.txt").write_text(TEXT)
elif TEXT != (D / "check.txt").read_text(): sys.exit("the output differs from check.txt")
