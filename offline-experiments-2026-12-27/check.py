#!/usr/bin/env python3
"""python3 -I check.py     Calculates the numbers of README.md again from data/. Exit code 0: all agree. Python 3.8+ only.
It checks the arithmetic. It cannot show that the private engine really produced these scores."""
import csv, math, sys
from collections import defaultdict
from pathlib import Path
D = Path(__file__).resolve().parent / "data"
read = lambda n: list(csv.DictReader(open(D / (n + ".csv"), newline="")))
mean = lambda x: math.fsum(x) / len(x)
T = {59: 2.0010, 19: 2.0930, 159: 1.9750, 5: 2.5706, 29: 2.0452}
bad = 0
def interval(d):
    m = mean(d); h = T[len(d) - 1] * math.sqrt(math.fsum((x - m) ** 2 for x in d) / (len(d) - 1) / len(d)); return m, m - h, m + h
def line(what, d, said, digits=4):
    global bad
    got = interval(d) if len(said) == 3 else (mean(d),)
    ok = all(abs(a - b) <= .6 * 10 ** -digits for a, b in zip(got, said)); bad += not ok
    print("OK  " if ok else "FAIL", f"{what:<62}", " ".join(f"{x:+.4f}" for x in got), f" n={len(d)}")
def fact(what, got, said):
    global bad; bad += got != said; print("OK  " if got == said else "FAIL", f"{what:<62}", got)
def pairs(rows, unit, arm, value, a, b, keep=lambda r: True):
    s = defaultdict(lambda: defaultdict(list))
    for r in rows:
        if keep(r): s[r[unit]][r[arm]].append(float(r[value]))
    return [mean(v[a]) - mean(v[b]) for v in s.values()]
r = read("learned_way_8_generations"); p = lambda a, b: pairs(r, "line", "arm", "quality", a, b)
line("learned way: generation 8 - original", p("generation 8", "original"), (.0038, .0033, .0043))
line("learned way: generation 8 - scrambled knowledge", p("generation 8", "scrambled"), (.0042, .0036, .0048))
line("learned way: generation 8 - same compute, no learning", p("generation 8", "all the computing"), (.0016, .0012, .0021))
line("growth: generation 4 - 2", p("generation 4", "generation 2"), (.0003, -.0002, .0008))
line("growth: generation 8 - 4", p("generation 8", "generation 4"), (.0004, -.0000, .0009))
r = read("retention"); w = lambda a, b, late: pairs(r, "line", "arm", "quality", a, b, lambda x: x["kind"].startswith("late") == late)
line("kept after learning new kinds, on old kinds", w("old, new", "old, old", False), (.0001, -.0003, .0004))
line("still better than the original, on old kinds", w("old, new", "original", False), (.0025, .0021, .0029))
line("second learning added, on new kinds", w("old, new", "old", True), (.0002, -.0001, .0005))
r = read("causes_of_the_gain")
line("repeat on 60 new lines: learned all - nothing", p("learned all", "learned nothing"), (.0036, .0032, .0041))
line("without the learned frequencies (part 1): loss", p("learned all", "learned part 2 + part 3 + rest"), (.0008, .0003, .0012))
line("three settings by hand - nothing learned", p("three settings by hand", "learned nothing"), (.0030, .0025, .0035))
r = read("crossover_legal_children"); q = lambda a, b: pairs(r, "seed", "arm", "quality_search_kinds", a, b)
line("crossover with legal children - old crossover", q("dataflow", "legacy"), (-.0084, -.0155, -.0013))
line("crossover with legal children - new programs only", q("dataflow", "new only"), (-.0134, -.0209, -.0058))
r = read("crossover_same_operator"); line("two crossovers that turned out to be the same", q("preserving", "legacy"), (0.0,))
line("mutation - new programs only", q("mutation", "new only"), (-.0056, -.0121, .0009))
r = read("research_strategy"); s = lambda a, b: pairs(r, "group", "strategy", "gain", a, b)
line("choosing the next experiment - fixed schedule", s("E most informative", "A fixed schedule"), (.0061, .0028, .0094))
line("tuning that choice", s("I tuned", "E most informative"), (-.0002, -.0027, .0022))
line("knowledge - scrambled knowledge", s("N knowledge", "K scrambled knowledge"), (-.0002, -.0022, .0018))
r = read("reused_parts_whole_engine"); line("repaired reuse of parts, whole engine", pairs(r, "line", "arm", "quality", "new", "old"), (.0007, -.0032, .0045))
r = read("teams_pilot"); m = defaultdict(list)
for x in r: m[x["organisation"]].append(float(x["score"]))
line("silent team - one searcher", [mean(m["silent"]) - mean(m["solo"])], (-.0126,))
line("lying member believed - no liar", [mean(m["often_liar_trust"]) - mean(m["often"])], (-.2488,))
fact("honest teams that beat one searcher", [a for a, v in m.items() if a != "solo" and mean(v) > mean(m["solo"])], [])
fact("ordering kinds with enough room, second scan", sum(x["passes"] == "True" for x in read("room_ordering_second_scan")), 13)
fact("ordering kinds with enough room, first scan", sum(x["passes"] == "True" for x in read("room_ordering_first_scan")), 3)
g = [float(x["optimum"]) - float(x["best_known_program"]) for x in read("room_choice_80_kinds")]
fact("choice kinds with room above 0.03", sum(x > .03 for x in g), 0); line("largest room of a choice kind", [max(g)], (.0239,))
r = read("champion_memory_6_lines"); line("testing champions again - delivering the luckiest", pairs(r, "line", "arm", "quality", "memory", "luck"), (.0291, .0032, .0549))
sys.exit(bool(bad))
