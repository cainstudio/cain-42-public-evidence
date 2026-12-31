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
L = sorted(L); assert L == list(range(60)) and len(S) == 60 * len({w for w, _ in S})


def p_value(t, df):
    """two-sided, by Simpson's rule"""
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi); a, n = math.atan(abs(t)), 4000; h = (math.pi / 2 - a) / n
    f = lambda u: c * (1 + math.tan(u) ** 2 / df) ** (-(df + 1) / 2) / math.cos(u) ** 2 if u < math.pi / 2 - 1e-12 else 0.0
    return min(1.0, 2 * h / 3 * (f(a) + f(a + n * h) + 4 * sum(f(a + h * i) for i in range(1, n, 2)) + 2 * sum(f(a + h * i) for i in range(2, n, 2))))


G, K = "generation ", "known"
T975 = 2.0009954  # t, 59 degrees of freedom


def compare(a, b, k=K):
    d = [S[a, i][k] - S[b, i][k] for i in L]; m, se = st.fmean(d), st.stdev(d) / math.sqrt(len(d))
    return [m, T975 * se, p_value(m / se, len(d) - 1) if se else 1.0, st.median(d), sum(x > 0 for x in d), sum(x < 0 for x in d)]


def show(title, tests, holm=True):
    print(f"\n{title}"); out = [[n, *compare(*t)] for n, *t in tests]; high = 0.0
    for i, r in enumerate(sorted(out, key=lambda r: r[3])):
        high = max(high, min(1.0, r[3] * (len(out) - i))); r.append(high)
    for n, m, w, p, med, up, down, h in out: print(f"{n}: {m:+.4f} ({m - w:+.4f} to {m + w:+.4f}), median {med:+.4f}, better {up}, worse {down}, p {p:.4f}" + (f", corrected {h:.4f}" if holm else ""))


show("PRIMARY, both must hold", [("last against first generation", G + "6", G + "1"), ("last generation against fixed reuse", G + "6", "fixed reuse")], False)
show("Each generation against the one before", [(f"step {g - 1} to {g}", G + str(g), G + str(g - 1)) for g in range(2, 7)])
M = "made with knowledge of 6 generations"
show("Better at making improvers?", [("6 generations of knowledge against none", M, "made without such knowledge"), ("6 generations against 1", M, "made with knowledge of 1 generation"), ("learned against blind", M, "made by blind choice")])
show("Parts and rivals", [("whole gain of generation 1", G + "1", G + "0"), ("last generation against the original", G + "6", G + "0"), ("last against second generation", G + "6", G + "2"), ("evolved solver, original improver", G + "0 with evolved solver", G + "0"),
    ("knowledge against none", G + "6", G + "6, no knowledge"), ("against scrambled solvers", G + "6", G + "6, scrambled solvers"), ("against scrambled results", G + "6", G + "6, scrambled results"), ("against scrambled descriptions", G + "6", G + "6, scrambled problem descriptions"),
    ("all knowledge against that of generation 1", G + "6", G + "6, first-generation knowledge only"), ("failures kept against removed", G + "6", G + "6, failures removed"), ("knowledge from evolving against from fixed improver", G + "6", G + "6, knowledge from fixed improver"),
    ("learned against blind choice, same knowledge", G + "6", "blind choice"), ("against generation 1 with 2x computing", G + "6", G + "1, 2x computing"), ("against generation 1 with 4x computing", G + "6", G + "1, 4x computing"),
    ("last against first, new kinds of problems", G + "6", G + "1", "new"), ("last against fixed reuse, new kinds", G + "6", "fixed reuse", "new"), ("against without its first part", G + "6", G + "6 without its first part"), ("against without its second part", G + "6", G + "6 without its second part")])
show("Whole system, generation 1 to 6, and where it comes from (described, not tested)", [("whole system", "state after generation 6", "state after generation 1"), ("from more knowledge alone", "generation 1 with knowledge of 6 generations", "generation 1 with knowledge of 1 generation"), ("from changed improvers", "state after generation 6", "generation 1 with knowledge of 6 generations"), ("whole system, new kinds of problems", "state after generation 6", "state after generation 1", "new")], False)
d = sorted((S[G + "6", i][K] - S[G + "1", i][K] for i in L), reverse=True); print(f"\nlast against first: the best five lineages give {sum(d[:5]) / sum(d):.0%} of the sum; {sum(x == 0 for x in d)} of 60 lineages show exactly 0")
R = list(csv.DictReader((HERE / "generations.csv").open()))
for c in ("learned", "blind"):
    x = [r for r in R if r["choice"] == c]; late = [r for r in x if int(r["generation"]) > 1]
    print(f"{c}: adopted by generation {[sum(int(r['adopted']) for r in x if int(r['generation']) == g) for g in range(1, 7)]} of 60; after generation 1: {sum(int(r['reached_exam']) for r in late)} exams, {sum(int(r['adopted']) for r in late)} passed; task runs per chain {sum(int(r['task_runs']) for r in x) // 60}")
