"""Second count of test 174, from PLAN.md only.   count174.py ROWS TRUTH_PREFIX"""
import json, math, sys, glob, statistics as st
R = [json.loads(l) for l in open(sys.argv[1])]; X = {(r["task"], r["arm"]): r for r in R}; T = sorted({r["task"] for r in R}); A = list(dict.fromkeys(r["arm"] for r in R)); assert len(X) == len(R) == len(T) * len(A)
W = {}
for f in glob.glob(sys.argv[2] + "_*.jsonl"):
    for l in open(f):
        r = json.loads(l)
        for a in r["arms"]: W[r["task"], a] = r["wrong"]
assert set(W) == set(X), "truth incomplete"
def tq(p, n):
    c = math.exp(math.lgamma((n + 1) / 2) - math.lgamma(n / 2)) / math.sqrt(n * math.pi); f = lambda x: c * (1 + x * x / n) ** (-(n + 1) / 2)
    cdf = lambda x, m=2000: .5 + x / m / 3 * sum((1 if i in (0, m) else 4 if i % 2 else 2) * f(x * i / m) for i in range(m + 1)); a, b = 0, 20
    for _ in range(50): a, b = ((a + b) / 2, b) if cdf((a + b) / 2) < p else (a, (a + b) / 2)
    return a
Q = tq(1 - .05 / 16, len(T) - 1); raw = lambda t, a, g=-1: 100 * (1 - X[t, a]["rows"][g]["n"] / X[t, a]["start"]); sc = lambda t, a: 0. if W[t, a] else raw(t, a)
print(len(T), "tasks", len(A), "arms; t =", round(Q, 3)); assert all(len(r["rows"]) == (1 if r["arm"] == "once" else 5) for r in R)
for a in A: k = [X[t, a]["rows"][-1] for t in T]; bad = sorted(W[t, a] for t in T if W[t, a]); print(f"{a:12} wrong {len(bad):3} | score {st.mean(sc(t, a) for t in T):6.2f} raw {st.mean(raw(t, a) for t in T):6.2f} | checks {sum(x['gate'] for x in k)} refused {sum(x['refuted'] for x in k)} unknown {sum(x['unknown'] for x in k)} | check s per task {st.mean(x['gate_s'] for x in k):.2f} | wrong inputs, median {st.median(bad) if bad else '-'}")
print("PROVEN BUT WRONG:", [(t, a) for t in T for a in A if W[t, a] and a not in ("random", "edges", "million")])
def mc(n, a, b):
    x = sum(bool(W[t, a]) and not W[t, b] for t in T); y = sum(bool(W[t, b]) and not W[t, a] for t in T); p = min(1, 2 * sum(math.comb(x + y, i) for i in range(min(x, y) + 1)) / 2 ** (x + y)); print(f"{n} {a} against {b}: only first wrong {x}, only second {y}, p = {p:.2g}, limit .00625:", "SUPPORTED" if p < .00625 and x > y else "NOT SHOWN")
def iv(n, d):
    m, s = st.mean(d), st.stdev(d) / math.sqrt(len(d)); a, b = m - Q * s, m + Q * s; print(f"{n}: {m:+.2f} ({a:+.2f} to {b:+.2f})", "SUPPORTED" + (", useful" if m >= 1 else ", small") if a > 0 else "CONTRADICTED" if b < 0 else "NOT SHOWN")
mc("1", "edges", "corner"); mc("2", "million", "corner")
D = lambda a, b: [sc(t, a) - sc(t, b) for t in T]
iv("3 corner-million", D("corner", "million")); iv("4 learn-proof", D("learn", "proof")); iv("5 learn-forget", D("learn", "forget"))
av = lambda t, a: st.mean(raw(t, a, g) for g in range(5))
iv("6 given-mixed, mean of generations 1-5", [av(t, "given") - av(t, "mixed") for t in T]); iv("7 learn-once", D("learn", "once")); iv("8 corner-cornerproof", D("corner", "cornerproof"))
print("described"); iv("interaction (corner-cornerproof)-(learn-proof)", [sc(t, "corner") - sc(t, "cornerproof") - sc(t, "learn") + sc(t, "proof") for t in T]); iv("given-corner", D("given", "corner"))
for a in A:
    if a != "once": print(f"  raw saving by generation {a:12}", *[f"{st.mean(raw(t, a, g) for t in T):6.2f}" for g in range(5)])
