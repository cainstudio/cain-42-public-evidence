#!/usr/bin/env python3
"""Computes the published CAIN-42 RSI-X numbers again from the score tables in data/. Needs only Python 3.8+.

    python3 -I check.py      exit code 0: every published number follows from the tables; 1: at least one does not

It checks the arithmetic. It cannot show that the engine really produced these scores: the engine is private.
"""
import csv, math, sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def table(name):
    with open(HERE / "data" / name, newline="") as f:
        return list(csv.DictReader(f))


def mean(xs):
    return math.fsum(xs) / len(xs)


def t_point(df):
    """Two-sided 95% point of Student's t, by Simpson integration and bisection."""
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)
    f = lambda x: c * (1 + x * x / df) ** (-(df + 1) / 2)
    inside = lambda t, n=2000: 2 * t / n / 3 * (f(0) + f(t) + sum((4 if i % 2 else 2) * f(i * t / n) for i in range(1, n)))
    lo, hi = 0.0, 60.0
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if inside(m) < .95 else (lo, m)
    return hi


def interval(xs):
    m = mean(xs)
    h = t_point(len(xs) - 1) * math.sqrt(math.fsum((x - m) ** 2 for x in xs) / (len(xs) - 1) / len(xs))
    return m, m - h, m + h


bad = 0


def line(what, xs, published):
    global bad
    got = interval(xs)
    ok = all(abs(round(a, 4) - b) < 1e-9 for a, b in zip(got, published))
    bad += not ok
    print(f"{'OK  ' if ok else 'FAIL'} {what:<56} {got[0]:+.4f} [{got[1]:+.4f}, {got[2]:+.4f}]  n={len(xs)}")


T = table("learned_search.csv")
seen = [r for r in T if r["family"] in ("PACK", "JOBS", "LINK") and r["shift"] == "False"]
held = [r for r in T if r["family"] not in ("PACK", "JOBS", "LINK")]
print("Learned search, 5 lineages")
for name, rows, published in (
        ("seen families", seen, {"original": (.0186, .0139, .0233), "original x2 compute": (-.0084, -.0131, -.0037), "original x4 compute": (-.0164, -.0211, -.0117), "random search": (.0229, .0183, .0276)}),
        ("held-out families", held, {"original": (.0146, .0104, .0187), "original x2 compute": (-.0051, -.0092, -.0009), "original x4 compute": (-.0179, -.0221, -.0138), "random search": (.0256, .0215, .0298)})):
    for other, p in published.items():
        line(f"{name}: learned minus {other}", [mean([float(r[f"learn:{i}"]) - float(r[other]) for r in rows]) for i in range(5)], p)

print("Recursion, 16 lineages")
groups = defaultdict(list)
for r in table("recursion.csv"):
    groups[r["lineage"]].append(r)
for other, p in {"fixed": (.0018, -.0008, .0044), "random": (.0056, .0025, .0087), "original x2 compute": (-.0029, -.0047, -.0011), "original x4 compute": (-.0151, -.0172, -.0130)}.items():
    line(f"recursive minus {other}", [mean([float(r["recursive"]) - float(r[other]) for r in g]) for g in groups.values()], p)

print("First engine, 120 pairs of the two kinds of tasks it had learned from (PACK, JOBS)")
A = [r for r in table("first_engine.csv") if r["family"] != "LINK"]
for other, p in {"empty": (.0119, .0028, .0210), "shuffled": (-.0002, -.0082, .0078)}.items():
    line(f"learned minus {other} knowledge", [float(r["learned"]) - float(r[other]) for r in A], p)

print("First engine, 60 pairs of the kind of task it had never seen (LINK)")
B = [r for r in table("first_engine.csv") if r["family"] == "LINK"]
line("learned minus empty knowledge", [float(r["learned"]) - float(r["empty"]) for r in B], (-.0141, -.0257, -.0025))

print("Five-generation pilot, one seed")
R = table("five_generation_pilot.csv")
champion, line_ = R[0], ["start"]
for g in "12345":          # the rule that was used: the best selection score of the generation wins if it is higher at all
    best = max((r for r in R if r["generation"] == g), key=lambda r: float(r["selection_score"]))
    if float(best["selection_score"]) > float(champion["selection_score"]):
        champion = best
        line_.append(best["program"])
quality = {r["program"]: float(r["quality_on_1200_new_tasks"]) for r in R}
for what, got, published in (
        ("adopted programs, in order", line_, ["start"] + [r["program"] for r in R if r["decision"] == "adopted"]),
        ("their quality on new tasks", [round(quality[p], 3) for p in line_], [.497, .579, .660, .616]),
        ("mean quality of each generation's programs", [round(mean([quality[r["program"]] for r in R if r["generation"] == g]), 3) for g in "12345"], [.578, .595, .573, .586, .588]),
        ("best program: generation and quality", max((round(quality[r["program"]], 3), r["generation"]) for r in R), (.695, "1"))):
    bad += got != published
    print("OK  " if got == published else "FAIL", what, got)

print("Comparison of four searches, five seeds")
R = table("five_seed_comparison.csv")
def of(f, a, s=None, g=None):
    return [r for r in R if (r["family"], r["arm"]) == (f, a) and s in (None, r["seed"]) and g in (None, r["generation"])]
SEED, ARM = ("101", "103", "107", "109", "113"), ("frozen", "adaptive", "recursive", "random")
def share(f, a, s):
    return sum(int(r["useful_programs"]) for r in of(f, a, s)) / sum(int(r["new_programs"]) for r in of(f, a, s))
def signs(d):              # exact two-sided test: all 32 ways to flip the signs of the five differences
    m = [abs(sum(x if k >> i & 1 else -x for i, x in enumerate(d))) for k in range(32)]
    return sum(x >= abs(sum(d)) - 1e-9 for x in m) / 32
def gain(f, a, last, start):
    return round(mean([float(r[last]) - float(r[start]) for r in of(f, a, g="5")]), 3)
changes = worse = 0
for a in ARM:
    for s in SEED:
        before = float(of("bandit", a, s)[0]["start_heldout"])
        for r in of("bandit", a, s):
            now = float(r["champion_heldout"])
            if r["champion_changed"] == "yes":
                changes += 1
                worse += now < before - 1e-6
            before = now
def difference(f):
    d = [share(f, "recursive", s) - share(f, "frozen", s) for s in SEED]
    return round(mean(d), 3), signs(d)
for what, got, published in (
        ("useful programs, bandit", [round(mean([share("bandit", a, s) for s in SEED]), 3) for a in ARM], [.28, .205, .23, .215]),
        ("useful programs, scheduling", [round(mean([share("scheduling", a, s) for s in SEED]), 3) for a in ARM], [.995, .99, 1, 1]),
        ("recursive minus frozen and p, bandit", difference("bandit"), (-.05, .25)),
        ("recursive minus frozen and p, scheduling", difference("scheduling"), (.005, 1)),
        ("last champion minus start, held-out, bandit", [gain("bandit", a, "champion_heldout", "start_heldout") for a in ARM], [-.048, -.033, -.05, -.052]),
        ("last champion minus start, sealed, bandit", [gain("bandit", a, "last_champion_sealed", "start_sealed") for a in ARM], [.028, .006, .061, .059]),
        ("champion changes, bandit: all and worse on held-out tasks", (changes, worse), (27, 14))):
    bad += got != published
    print("OK  " if got == published else "FAIL", what, got)

print("All published numbers follow from the tables." if not bad else f"{bad} numbers do NOT follow from the tables.")
sys.exit(bool(bad))
