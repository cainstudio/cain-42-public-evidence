"""count.py FOLDER : all planned numbers from exam.jsonl; unit = world. Writes nothing."""
import json, sys, math, statistics as st
from pathlib import Path
F = Path(sys.argv[1]); R = [json.loads(l) for l in open(F / "exam.jsonl")]; R = [r for r in R if r["world"][0] not in sys.argv[2:]]
X = {(r["world"][1], r["world"][0], r["arm"], r["generation"]): 100 * r["solved"] / r["of"] for r in R}
def betacf(a, b, x):
    c, d = 1.0, 1 - (a + b) * x / (a + 1); d = 1 / d; h = d
    for m in range(1, 300):
        for aa in (m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m)), -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1))): d = 1 / (1 + aa * d); c = 1 + aa / c; h *= d * c
    return h
def tcdf2(t, n):                                   # two-sided p of Student's t
    x = n / (n + t * t); a, b = n / 2, 0.5; f = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x)) if 0 < x < 1 else 0
    return f * betacf(a, b, x) / a if x < (a + 1) / (a + b + 2) else 1 - f * betacf(b, a, 1 - x) / b
def tq(alpha, n):
    lo, hi = 0.0, 100.0
    for _ in range(80): m = (lo + hi) / 2; lo, hi = (m, hi) if tcdf2(m, n) > alpha else (lo, m)
    return lo
def iv(d, alpha=0.05):
    m = st.mean(d); s = st.stdev(d); h = tq(alpha, len(d) - 1) * s / math.sqrt(len(d)); p = tcdf2(m / s * math.sqrt(len(d)), len(d) - 1) if s else float(m == 0)
    return m, m - h, m + h, p, s
W = {k: sorted({w for q, w, _, _ in X if q == k}) for k in (True, False)}
def diff(k, f): return [f(lambda a, g=5: X[k, w, a, 0 if a == "frozen" else g]) for w in W[k]]
def show(name, d, alpha=0.05): m, lo, hi, p, s = iv(d, alpha); print(f"  {name:58} {m:+7.2f} ({lo:+.2f} to {hi:+.2f})  p {p:.2g}  sd {s:.1f}  n {len(d)}"); return m, lo, hi
def main():
    print("CONTROLS, 95%"); c1 = show("C1 shared fixed - frozen", diff(True, lambda x: x("fixed") - x("frozen"))); c2 = show("C2 none fixed - frozen", diff(False, lambda x: x("fixed") - x("frozen"))); c3 = show("C3 shared placebo - frozen", diff(True, lambda x: x("placebo") - x("frozen")))
    ok = [c1[0] > 10 and c1[1] > 0, -2 <= c2[1] and c2[2] <= 2, c3[0] <= 2]; print("  hold:", ok)
    print("FIVE PLANNED TESTS, 1 - 0.05/5"); a = 0.05 / 5; f = lambda n, g: (diff(True, g), show(n, diff(True, g), a))
    f("P1 inheritance: fixed - wiped", lambda x: x("fixed") - x("wiped")); f("P2 more than search: fixed - moresearch", lambda x: x("fixed") - x("moresearch")); f("P3 more than data: fixed - long", lambda x: x("fixed") - x("long"))
    f("P4 generation 3: full - fixed", lambda x: x("full") - x("fixed")); f("P5 improver carried over: given - fixed", lambda x: x("given") - x("fixed"))
    print("NOT A TEST (cannot come out above 0 in this world, see plan):"); show("next gain from inherited minus from nothing", diff(True, lambda x: st.mean((x("fixed", g) - (x("fixed", g - 1) if g > 1 else x("frozen"))) - (x("wiped", g) - x("frozen")) for g in range(2, 6))))
    for k in (True, False):
        print("DESCRIBED, 95%,", "shared" if k else "none")
        for b in ("tuned", "randset", "nogate", "keepall", "full", "given", "placebo"): show(f"{b} - fixed", diff(k, lambda x: x(b) - x("fixed")))
        show("setonly - wiped", diff(k, lambda x: x("setonly") - x("wiped"))); show("interaction full - fixed - setonly + wiped", diff(k, lambda x: x("full") - x("fixed") - x("setonly") + x("wiped")))
        for n in ("fixed", "full"):
            for g in range(1, 6): show(f"step {g} of {n}", diff(k, lambda x: x(n, g) - (x(n, g - 1) if g > 1 else x("frozen"))))
            runs = [sum(1 for _ in [0]) and all(X[k, w, n, g] > (X[k, w, n, g - 1] if g > 1 else X[k, w, "frozen", 0]) for g in range(1, 6)) for w in W[k]]; print(f"  lines with five gains in a row, {n}: {sum(runs)} of {len(runs)}")
        for n in ("fixed", "full", "wiped"): print(f"  depth-1 tasks still solved by {n} at generation 5, of 20: ", round(st.mean(r["levels"]["1"] for r in R if r["world"][1] == k and r["arm"] == n and r["generation"] == 5), 2), " frozen:", round(st.mean(r["levels"]["1"] for r in R if r["world"][1] == k and r["arm"] == "frozen"), 2))
        print("  means at generation 5 and cost"); T = {}
        for w, a, s in (json.load(open(F / "times.json")) if (F / "times.json").exists() else []): T.setdefault((w[1], a), []).append(s)
        for a in dict.fromkeys(r["arm"] for r in R):
            q = [r for r in R if r["world"][1] == k and r["arm"] == a and r["generation"] in (0, 5) and (r["generation"] == 5 or a == "frozen")]
            print(f"  {a:10} {st.mean(100 * r['solved'] / r['of'] for r in q):5.1f}  learning {st.mean(r['ops_total'] for r in q) / 1e6:5.1f}M ops, {st.mean(T.get((k, a), [0])):.2f} s cpu; exam {st.mean(r['exam_ops'] for r in q) / 1e6:5.2f}M ops; size {st.mean(r['size'] for r in q):4.1f}; per depth", [round(5 * st.mean(r["levels"][str(l)] for r in q if str(l) in r["levels"])) for l in range(1, 6)])
main()
