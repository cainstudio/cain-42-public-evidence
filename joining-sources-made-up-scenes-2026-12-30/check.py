"""Joining sound, pictures, table, chart and notes in made-up scenes. Python 3.8 or newer, nothing else.
python3 -I check.py [--write]   scores the raw answers with both scoring programs, makes the five planned comparisons and compares with check.txt.  --write makes check.txt anew."""
import gzip, importlib.util, json, math, sys, types
from pathlib import Path
H = Path(__file__).resolve().parent
def quantile(p, df):
    """Student's t, by Simpson's rule and bisection, so that scipy is not needed"""
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi); f = lambda x: c * (1 + x * x / df) ** (-(df + 1) / 2)
    def P(x): n = 400; h = x / n; return .5 + h / 3 * sum(f(i * h) * (1 if i in (0, n) else 4 if i % 2 else 2) for i in range(n + 1))
    a, b = 0., 50.
    for _ in range(60): m = (a + b) / 2; a, b = (m, b) if P(m) < p else (a, m)
    return a
stub = types.ModuleType("scipy.stats"); stub.t = types.SimpleNamespace(ppf=quantile); sys.modules["scipy"] = types.ModuleType("scipy"); sys.modules["scipy.stats"] = stub     # the second program asks scipy for this one function
def load(n): s = importlib.util.spec_from_file_location(n, H / f"{n}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
A, B = load("score_first_count"), load("score_second_count"); Q = [json.loads(l) for l in gzip.open(H / "raw" / "answers.jsonl.gz", "rt")]
def first(q, w): v = [sum(x) for x in zip(*A.score(q["runs"][w]["answer"] or {}, q["truth"])[0].values())]; return v[0] - v[1], v[1]
def second(q, w): g = [x[1] for x in B.grade(q["truth"], q["runs"][w]["answer"])]; return g.count("right") - g.count("wrong"), g.count("wrong")
T = {}
def ci(d):
    n = len(d); m = math.fsum(d) / n; T.setdefault(n, quantile(.995, n - 1)); h = T[n] * math.sqrt(math.fsum((x - m) ** 2 for x in d) / (n - 1) / n); return m, m - h, m + h
show = lambda i: "%+.3f (%+.3f to %+.3f)" % i
PLANTED = ("clock", "conflict", "wrong table", "wrong notes"); out = [f"{len(Q)} scenes; points = right minus wrong per scene; 99% intervals over scenes"]
for group in (False, True):
    G = [q for q in Q if q["truth"]["outside"] == group]; kind = [q["truth"]["fault"] in PLANTED for q in G]
    out.append(f"\n{'OUTSIDE THE FORMAT, no verdict planned' if group else 'INSIDE THE FORMAT'}, {len(G)} scenes")
    for name, f in (("first count", first), ("second count", second)):
        R = {w: [f(q, w) for q in G] for w in G[0]["runs"]}; out.append(f" {name}: points per scene " + ", ".join(f"{w} {sum(x[0] for x in r) / len(r):.2f}" for w, r in R.items()))
        for c, a, b in (("C1", "3", "textbook"), ("C2", "3", "2"), ("C3", "4", "3"), ("C4", "5", "4"), ("C5", "5", "random")):
            d = [x[0] - y[0] for x, y in zip(R[a], R[b])]; g, w = ci(d), ci([x[1] - y[1] for x, y in zip(R[a], R[b])]); t = ci([x for x, k in zip(d, kind) if not k]); p = ci([x for x, k in zip(d, kind) if k])
            v = "worse" if g[2] < 0 else "not shown" if g[1] <= 0 else "useful gain" if g[0] >= .5 and w[0] <= .1 else "no useful gain"
            if c in ("C1", "C2") and v == "useful gain" and t[1] <= 0: v = "useful only where sources contradict each other"
            out.append(f"  {c} {a} against {b}: {show(g)}, wrong answers {show(w)}" + ("" if group else f" -> {v}"))
            if c in ("C1", "C2"): out.append(f"     with a planted contradiction {show(p)}; all other scenes {show(t)}")
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("differs from check.txt")
