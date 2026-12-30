#!/usr/bin/env python3
"""Counts the planned tests again from main.jsonl. Python 3 only; own code, not count.py (which needs scipy)."""
import hashlib, json, math
from pathlib import Path
H = Path(__file__).resolve().parent; bad = 0
def say(ok, *a):
    global bad
    bad += not ok; print(*a, "" if ok else "  DIFFERS")
for l in (H / "LOCKED.sha256").read_text().splitlines(): h, n = l.split(); say(hashlib.sha256((H / n).read_bytes()).hexdigest() == h, "as locked before the run:", n)
R = {}
for l in open(H / "main.jsonl"): r = json.loads(l); R[r["world"], r["arm"], r["gen"]] = r
W = sorted({k[0] for k in R}); say(W == list(range(300)) and len(R) == 300 * 24, len(W), "worlds,", len(R), "rows")
say(all(abs(r["score"] - (r["ok"] - 5 * r["twice"])) < 1e-9 for r in R.values()), "score = finished without a doubled action - 5 x missions with one, in every row")
def crit(p, n):
    c = math.exp(math.lgamma((n + 1) / 2) - math.lgamma(n / 2)) / math.sqrt(n * math.pi); g = lambda x: c * (1 + x * x / n) ** (-(n + 1) / 2); lo, hi = 0., 20.
    for _ in range(45):
        m = (lo + hi) / 2; h = m / 1000; s = .5 + h / 3 * (g(0) + g(m) + sum((4 if i % 2 else 2) * g(i * h) for i in range(1, 1000))); lo, hi = (m, hi) if s < p else (lo, m)
    return lo
T = crit(1 - .05 / 12, 299); T95 = crit(.975, 299); mean = lambda x: sum(x) / len(x)
def ci(x, t): m = mean(x); h = t * math.sqrt(sum((v - m) ** 2 for v in x) / (len(x) - 1) / len(x)); return m, m - h, m + h
said = (H / "result.txt").read_text(); d = lambda a, b, k, f=1: [f * (R[w, a, 5][k] - R[w, b, 5][k]) for w in W]
for q, x in (("Q1 inherit - wiped", d("inherit", "wiped", "score")), ("Q2 inherit - average", d("inherit", "average", "score")), ("Q3 inherit - fixed", d("inherit", "fixed", "score")), ("Q4 inherit - lump", d("inherit", "lump", "score")), ("Q5 average - foreign", d("average", "foreign", "score")), ("Q6 error x 100: average - inherit", d("average", "inherit", "error", 100))):
    c = ci(x, T); line = q + " %+.2f (%+.2f to %+.2f) " % c + ("SUPPORTED" if c[1] > 0 else "CONTRADICTED" if c[2] < 0 else "NOT SHOWN"); say(line in said, line)
for b in ("wiped", "average", "fixed", "lump"):
    a, t = ci(d("inherit", b, "asks"), T95), ci(d("inherit", b, "twice"), T95); say(a[2] < 0 and t[2] < .5, f"fewer questions without more doubled actions, against {b}: %+.2f (%+.2f to %+.2f) and %+.2f (%+.2f to %+.2f)" % (a + t))
print("score by generation, record handed on:", *["%.1f" % mean([R[w, "inherit", g]["score"] for w in W]) for g in range(1, 6)])
print("everything agrees" if not bad else f"{bad} differences"); raise SystemExit(bool(bad))
