"""Exploratory count over public rows (small-switch-and-learning-2026-12-29/compact/exam-*.jsonl): the one-line rule minus the memory of all training streams, in points of bins above the least possible; minus means the rule is better. Asked after the table had been seen. Only Python. count.py FOLDER"""
import json, sys, random, statistics as st
from pathlib import Path
R = [json.loads(l) for p in sorted(Path(sys.argv[1]).glob("exam-*.jsonl")) for l in open(p)]; assert len({x["seed"] for x in R}) == len(R) == 384
KIND = ("triangle", "two humps", "many tiny items", "near a third"); r = random.Random(147)
def line(name, d):
    m = sorted(sum(r.choices(d, k=len(d))) / len(d) for _ in range(10000)); print(f"{name:28} {st.mean(d):+.2f} ({m[250]:+.2f} to {m[9749]:+.2f}), {len(d)} streams, first better {sum(x < 0 for x in d)}, equal {sum(x == 0 for x in d)}, worse {sum(x > 0 for x in d)}")
for a, b in (("compact", "memory"), ("memory", "best fit"), ("compact", "best fit")):
    d = lambda S: [x[a]["over"] - x[b]["over"] for x in S]; print(f"{a} - {b}, 95% bootstrap over streams"); H = [x for x in R if x["seed"] < 5000]; A = [x for x in R if x["seed"] >= 5000]
    line("known kinds", d(H)); line("unseen kinds", d(A))
    for k, n in enumerate(KIND): line("  " + n, d([x for x in A if x["seed"] % 4 == k]))
