"""python3 -I recheck.py      Calculates every number of README.md again from the raw rows (plain Python, no other packages, under a minute)."""
import io, sys
SHOWN, sys.stdout = sys.stdout, io.StringIO()        # keep the output, to compare it at the end
import json, math, os, random, statistics as st
H = os.path.dirname(os.path.abspath(__file__)); rows = lambda f: [json.loads(l) for l in open(f"{H}/{f}")]
def show(name, d, tail=.025, unit=""):
    r = random.Random(name); n = len(d); B = sorted(st.fmean(r.choices(d, k=n)) for _ in range(5000)); k = int(tail * 5000)
    print(f"{name}: {st.fmean(d):+.3f} ({B[k]:+.3f} to {B[-k - 1]:+.3f}){unit}; above 0 in {sum(v > 1e-12 for v in d)}, below 0 in {sum(v < -1e-12 for v in d)}, of {n}")
print("== 1. G2: points of waste, minus = G2 better, mean of two kinds of items")
R = rows("g2/rows.jsonl"); G = {(x["arm"], x["task"], x["world"]): 100 * x["hidden"] for x in R}; assert len(G) == len(R) == 5760; G.update({(x["rule"], x["task"], x["world"]): 100 * x["hidden"] for x in rows("g2/known-rules.jsonl")})
g = lambda a, t: (G[a, t, "weibull"] + G[a, t, "uniform"]) / 2; W = 560
for b, n in (("greedy", W), ("archive (G1)", W), ("fresh only", 150), ("meta", 150), ("clan", 150), ("shinka", 150), ("openevolve", 150), ("openevolve cells", 150), ("dgm", 150), ("dgm rescaled", 150), ("best fit", W), ("sum of squares", W)): show(f"G2 - {b}", [g("G2", t) - g(b, t) for t in range(n)])
show("greedy - archive (G1)", [g("greedy", t) - g("archive (G1)", t) for t in range(W)]); print("mean waste %:", {a: round(st.fmean(g(a, t) for t in range(W)), 3) for a in ("sum of squares", "archive (G1)", "G2", "greedy", "best fit")})
print("== 2. Compounding study: points of waste, plus = better")
R = rows("compounding/rows.jsonl"); C = {(x["arm"], x["line"]): x for x in R}; assert len(C) == len(R) == 460; assert min(sum(x["spent"].values()) / x["budget"] for x in R) > .98; N = range(40); rec = lambda n: C["recursive", n]; mean = lambda d: st.fmean(d.values())
at = lambda n, c: ([rec(n)["best_fit_home"]] + rec(n)["home_by_cycle"])[c]; show("gate 1: gain in cycles 7 to 9", [100 * (at(n, 6) - at(n, 9)) for n in N]); show("gate 1: that minus half the gain in cycles 4 to 6", [100 * (at(n, 6) - at(n, 9) - .5 * (at(n, 3) - at(n, 6))) for n in N])
for t, a in (("gate 2: against one long search", "flat"), ("gate 2: against a plain search with fresh examples", "fixed_no_memory"), ("gate 3: against a fixed improver", "fixed_improver"), ("gate 3: against the first improver put back", "reset_improver"), ("beside: against random changes of the improver", "random_improver"), ("beside: against shuffled memory", "shuffled_memory")): show(t, [100 * (C[a, n]["home"] - rec(n)["home"]) for n in N])
m = lambda n, k: mean(rec(n)["mechanism"][k]); show("gate 3: way of searching, generation 1 against the first", [100 * (m(n, "M0") - m(n, "M1")) for n in N]); show("gate 3: way of searching, generation 2 against generation 1", [100 * (m(n, "M1") - m(n, "M2")) for n in N])
same = [n for n in N if 4 not in rec(n)["improver_adopted_in_cycles"]]; show("beside: generation 1 against the first, only lines whose improver did not change", [100 * (m(n, "M0") - m(n, "M1")) for n in same]); print("lines that ever adopted a new improver:", sum(bool(rec(n)["improver_adopted_in_cycles"]) for n in N), "of 40; compute spent on its exams:", f"{st.fmean(rec(n)['spent']['meta'] / rec(n)['budget'] for n in N):.0%}")
show("gate 4: finished formula against best fit, foreign worlds", [100 * (mean(rec(n)["best_fit_foreign"]) - mean(rec(n)["foreign"])) for n in N]); F = [w for w in rec(0)["fresh_start"] if w != "covering"]
fs = lambda n, w: rec(n)["fresh_start"][w]; show("gate 4: new search with against without knowledge, foreign packing", [100 * st.fmean(fs(n, w)["empty"] - fs(n, w)["knowledge"] for w in F) for n in N]); show("gate 4: the same, covering", [100 * (fs(n, "covering")["empty"] - fs(n, "covering")["knowledge"]) for n in N])
show("beside: real against shuffled knowledge, foreign packing", [100 * st.fmean(C["shuffled_memory", n]["fresh_start"][w]["knowledge"] - fs(n, w)["knowledge"] for w in F) for n in N]); print("mean waste % by cycle:", [round(100 * st.fmean(at(n, c) for n in N), 3) for c in range(10)])
R = rows("policy-search/rows.jsonl"); assert len(R) == 720; Q = {(x["test"], x["arm"], x["chain"]): x for x in R}
def end(t, a, n): x = Q[t, a, n]; return x["gains"][-1] if t == "exam1" else x["gain"]
def pair(t, N, a, b, tail=.025, label=""): show(f"{label}{a} - {b}", [end(t, a, n) - end(t, b, n) for n in N], tail)
print("== 3. Exam test 1: gain over the original policy"); N = range(201, 297); pair("exam1", N, "exam1", "exam2", .0125, "T1 "); pair("exam1", N, "raw", "flat", .025, "T2 "); pair("exam1", N, "exam1", "raw")
for a in ("exam2", "exam1", "raw", "flat"): show(a, [end("exam1", a, n) for n in N])
for a in ("exam2", "exam1", "raw"): s = [y - x for n in N for v in [[0.] + Q["exam1", a, n]["gains"]] for ok, x, y in zip(Q["exam1", a, n]["accepted"], v, v[1:]) if ok]; print(f"{a}: accepted {len(s)} of 384; worse on the final tasks {sum(v < 0 for v in s)}, worse by more than 0.05 {sum(v < -.05 for v in s)}; steps", [round(st.fmean(([0.] + Q["exam1", a, n]["gains"])[i + 1] - ([0.] + Q["exam1", a, n]["gains"])[i] for n in N), 3) for i in range(4)])
print("== 4. Outside test 1: gain over the original policy"); N = range(401, 449); pair("outside1", N, "cain", "racing", .025, "main "); pair("outside1", N, "cain", "random"); pair("outside1", N, "racing", "random"); [show(a, [end("outside1", a, n) for n in N]) for a in ("racing", "random", "cain")]
print("== 5. Sound start test 1: gain over the old start"); N = range(501, 549); pair("sound1", N, "evolve", "stay", .0125, "main "); pair("sound1", N, "evolve", "random", .0125, "main "); pair("sound1", N, "evolve", "blind"); pair("sound1", N, "random", "stay"); [show(a, [end("sound1", a, n) for n in N]) for a in ("evolve", "stay", "random", "blind")]
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "recheck.txt").read_text(): sys.exit("the output differs from recheck.txt")
