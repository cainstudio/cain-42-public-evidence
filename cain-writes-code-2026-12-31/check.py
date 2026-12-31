"""Tests every function CAIN wrote on inputs it never saw, and counts the results again. Python 3 only, about a minute.
Runs program text from this folder: formulas of basic list operations, which you can read in written-*.py and results.jsonl first."""
import hashlib, json, random, statistics as st
from itertools import accumulate
from pathlib import Path
import importlib.util
H = Path(__file__).resolve().parent
for l in (H / "SHA256SUMS").read_text().splitlines() if (H / "SHA256SUMS").exists() else []:
    h, f = l.split(None, 1); f = f.lstrip("*./ ")
    if hashlib.sha256((H / f).read_bytes()).hexdigest() != h: raise SystemExit("changed file: " + f)
s = importlib.util.spec_from_file_location("tasks", H / "tasks.py"); T = importlib.util.module_from_spec(s); s.loader.exec_module(T)
NEW = {**T.FINAL, **T.ADVANCED}


def right(fn, task, tag, n=300):
    r = random.Random("public check/" + tag)
    for _ in range(n):
        e = [[r.randint(-40, 40) for _ in range(r.randint(3, 25))] if t == "L" else r.randint(-3, 6) for t in task[0]]
        try:
            if fn(*[list(x) if isinstance(x, list) else x for x in e]) != task[2](*e): return False
        except Exception: return False
    return True


def right_on_all_small(fn, task):
    """Every list of 3 to 5 numbers from -2 to 2 (3,875 lists), with every k from -1 to 2 where the task has one."""
    from itertools import product
    for n in (3, 4, 5):
        for x in product(range(-2, 3), repeat=n):
            for k in ((-1, 0, 1, 2) if len(task[0]) == 2 else (None,)):
                e = [list(x)] + ([] if k is None else [k])
                try:
                    if fn(*[list(v) if isinstance(v, list) else v for v in e]) != task[2](*e): return False
                except Exception: return False
    return True


R = [json.loads(x) for x in (H / "results.jsonl").read_text().splitlines()]; lib = {}; kept = bad = 0
for r in R:
    space = {"__builtins__": {k: __builtins__.__dict__[k] for k in ("sum", "len", "max", "min", "sorted", "set", "abs", "zip", "list")} | {"__import__": __import__}}
    exec((H / f"written-{r['repeat']}.py").read_text(), space); lib[r["repeat"]] = space
    for n, t in T.LEARN.items():
        if n in space: kept += 1; bad += not right(space[n], t, n)
print(f"practice functions kept by CAIN: {kept} in {len(R)} repeats; wrong on fresh inputs: {bad}")
arms = list(R[0]["arms"]); score = {}; again = differ = small = 0; done = {}
for r in R:
    for a in arms:
        for n, x in r["arms"][a].items():
            score[r["repeat"], a, n] = x["correct_on_long_lists"]
            if x["correct_on_long_lists"] and "random_" not in x["code"]:
                again += 1; fn = eval("lambda " + ", ".join(("xs", "k")[t == "I"] for t in NEW[n][0]) + ": " + x["code"], {**lib[r["repeat"]], "accumulate": accumulate}); differ += not right(fn, NEW[n], n)
                if (r["repeat"], n, x["code"]) not in done: done[r["repeat"], n, x["code"]] = right_on_all_small(fn, NEW[n])
                small += not done[r["repeat"], n, x["code"]]
print(f"solutions counted as correct and tested again: {again}; wrong on fresh inputs: {differ}")
print(f"different solutions per repeat: {len(done)}, each tried on every small list; solutions wrong on one: {sum(not v for v in done.values())}")
total = lambda r, a, ts: sum(score[r["repeat"], a, n] for n in ts)
print(f"\nfunctions written correctly, mean of {len(R)} repeats")
for a in arms:
    wrong = st.fmean(sum(x["code"] is not None and not x["correct_on_long_lists"] for x in r["arms"][a].values()) for r in R)
    print(f"{a}: new tasks {st.fmean(total(r, a, T.FINAL) for r in R):.2f} of {len(T.FINAL)}, advanced {st.fmean(total(r, a, T.ADVANCED) for r in R):.2f} of {len(T.ADVANCED)}, wrong although the examples fit {wrong:.2f}")
print("\ndifferences, 95% interval")
for a, b in (("generation 3", "no own functions"), ("generation 3", "no own functions, 5 times the budget"), ("generation 3", "random helpers"), ("generation 1", "no own functions"), ("generation 2", "generation 1"), ("generation 3", "generation 2")):
    d = [total(r, a, NEW) - total(r, b, NEW) for r in R]; m, e = st.fmean(d), {8: 2.365}.get(len(d), 2.4) * st.stdev(d) / len(d) ** .5
    print(f"{a} against {b}: {m:+.2f} tasks ({m - e:+.2f} to {m + e:+.2f}), better in {sum(x > 0 for x in d)}, worse in {sum(x < 0 for x in d)}")
print("\nadvanced tasks: solved in how many repeats by generation 3, and one solution")
for n in T.ADVANCED:
    good = [r["arms"]["generation 3"][n]["code"] for r in R if score[r["repeat"], "generation 3", n]]; print(f"{n}: {len(good)} of {len(R)}" + (f": {min(good, key=len)}" if good else ""))
print("\nprograms tried, mean per repeat")
for a in arms: print(f"{a}: {st.fmean(sum(x['tried'] for x in r['arms'][a].values()) for r in R):,.0f}")
print(f"practice in all three generations: {st.fmean(sum(g['programs_tried'] for g in r['log']) for r in R):,.0f}")
print("practice functions added in generation 1, 2, 3:", *(sum(len(r["log"][g]["wrote"]) for r in R) for g in range(3)))
D = [json.loads(x) for x in (H / "work-diary.jsonl").read_text().splitlines()]
print(f"\nwork diary: {len(D)} rounds, {D[0]['finished']} to {D[-1]['finished']}, {sum(d['correct'] for d in D)} of {sum(len(d['tasks']) for d in D)} functions correct as recorded, {sum(t['correct'] and t['uses_own'] for d in D for t in d['tasks'])} of them use CAIN's own earlier functions (not tested again here)")
if bad or differ or not all(done.values()): raise SystemExit("a function is wrong")
