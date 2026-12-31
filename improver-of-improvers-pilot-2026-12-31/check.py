#!/usr/bin/env python3
"""Checks the hashes and counts every number of the README again from scores.csv and generations.csv. Python 3 only: python3 -I check.py"""
import csv, hashlib, math, statistics as st
from pathlib import Path
HERE = Path(__file__).resolve().parent
for line in (HERE / "SHA256SUMS").read_text().splitlines():
    h, n = line.split("  ", 1); assert hashlib.sha256((HERE / n).read_bytes()).hexdigest() == h, f"changed: {n}"
S, L = {}, set()
for r in csv.DictReader((HERE / "scores.csv").open()):
    S[r["way"], int(r["lineage"])] = {"known": float(r["known_kinds"]), "new": float(r["new_kinds"])}; L.add(int(r["lineage"]))
L = sorted(L); assert L == list(range(10)) and len(S) == 10 * len({w for w, _ in S})


def p_value(t, df):
    """two-sided, by Simpson's rule"""
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi); a, n = math.atan(abs(t)), 4000; h = (math.pi / 2 - a) / n
    f = lambda u: c * (1 + math.tan(u) ** 2 / df) ** (-(df + 1) / 2) / math.cos(u) ** 2 if u < math.pi / 2 - 1e-12 else 0.0
    return min(1.0, 2 * h / 3 * (f(a) + f(a + n * h) + 4 * sum(f(a + h * i) for i in range(1, n, 2)) + 2 * sum(f(a + h * i) for i in range(2, n, 2))))


G = "generation "
TESTS = [("whole gain", G + "1", G + "0", "known"), ("last against first generation", G + "5", G + "1", "known"), ("the same, new kinds of problems", G + "5", G + "1", "new"), ("last generation against fixed reuse", G + "5", "fixed reuse", "known"), ("the same, new kinds of problems (reuse)", G + "5", "fixed reuse", "new"),
         *[(f"step {g - 1} to {g}", G + str(g), G + str(g - 1), "known") for g in range(2, 6)],
         *[(x, G + "5", G + "5, " + y, "known") for x, y in (("knowledge against none", "no knowledge"), ("against scrambled solvers", "scrambled solvers"), ("against scrambled results", "scrambled results"), ("against scrambled descriptions", "scrambled problem descriptions"), ("all knowledge against that of generation 1", "first-generation knowledge only"),
                                                            ("knowledge from evolving against from fixed improver", "knowledge from generation 0 improver"), ("failures kept against removed", "failures removed"), ("learned against blind choice", "blind choice"), ("learned against blind choice, each with its own knowledge", "blind choice with its own knowledge"))],
         ("against generation 1 with 2x computing", G + "5", G + "1, 2x computing", "known"), ("against generation 1 with 4x computing", G + "5", G + "1, 4x computing", "known"),
         ("maker: 5 generations of knowledge against none", "made with knowledge of 5 generations", "made without such knowledge", "known"), ("maker: 5 generations against 1", "made with knowledge of 5 generations", "made with knowledge of 1 generation", "known"), ("maker: learned against blind", "made with knowledge of 5 generations", "made by blind choice", "known")]
out = []
for name, a, b, k in TESTS:
    d = [S[a, i][k] - S[b, i][k] for i in L]; m, se = st.fmean(d), st.stdev(d) / math.sqrt(len(d)); out.append([name, m, 2.262157 * se, p_value(m / se, 9) if se else 1.0, st.median(d), sum(x > 0 for x in d), sum(x < 0 for x in d)])
high = 0.0
for i, r in enumerate(sorted(out, key=lambda r: r[3])):
    high = max(high, min(1.0, r[3] * (len(out) - i))); r.append(high)
for n, m, w, p, med, up, down, holm in out:
    print(f"{n}: {m:+.4f} ({m - w:+.4f} to {m + w:+.4f}), median {med:+.4f}, better {up}, worse {down}, p {p:.4f}, corrected {holm:.4f}")
R = list(csv.DictReader((HERE / "generations.csv").open()))
for c in ("learned", "blind"):
    x = [r for r in R if r["choice"] == c]; late = [r for r in x if int(r["generation"]) > 1]
    print(f"{c}: adopted by generation {[sum(int(r['adopted']) for r in x if int(r['generation']) == g) for g in range(1, 6)]} of 10; after generation 1: {sum(int(r['reached_exam']) for r in late)} exams, {sum(int(r['adopted']) for r in late)} passed; task runs per chain {sum(int(r['task_runs']) for r in x) // 10}")
