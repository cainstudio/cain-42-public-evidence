"""python3 cycles.py OUT      Plan: PLAN.md. Eight research cycles in a row; what one cycle found out is given to the next, or not."""
import json, os, random, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import search as S
from archive import Archive, sha
from scale import Foreign, FOREIGN
E = lambda k, d: int(os.environ.get(k, d))      # other values are for trying the program out, never for the study
LINES, WORKERS, BASE, BUDGET = E("LINES", 60), E("WORKERS", 5), E("BASE", 90_000_000), E("BUDGET", 1000)
CYCLES, KEEP, CHECK, ABROAD = 8, 5, 5, ("uniform", "two sizes")       # CHECK: a verification costs as much as measuring 5 candidates, twice
ARMS = ("no feedback", "programs", "programs, results ignored", "strategy")

def measure(world, seed, count, n): return S.Measure(world, seed, count, n) if world in S.WORLDS else Foreign(world, seed, count, n)

def search(world, seed, budget, imp, memory):
    """The archive search of the earlier studies. `memory`: programs measured first, each at the price of one candidate. Without them it is that search exactly."""
    r = random.Random(f"{seed}/archive/{sha(S.IMPROVER)}"); m = measure(world, seed, 4, 1000); a = Archive(f"archive/{world}/{seed}"); name = sha(imp); p = S.FIXED["best fit"]; tried = {}
    a.add(p, None, ["start"], *m(p), name)
    for q in memory:
        if sha(q) not in a.seen: a.add(q, None, ["memory"], *m(q), name)
    best = min(range(len(a.entries)), key=lambda i: (a.entries[i]["train"], i))
    while len(a.entries) < budget:
        parent = best if r.random() < imp["elite"] else r.choice(list(a.cells.values())); mate = r.choice(list(a.cells.values()))
        p, how = S.change(a.entries[parent]["program"], r, imp, a.entries[mate]["program"]); kind = how[0]; how += [["mate", mate]] if "cross" in how else []
        if S.size(p) > 32 or sha(p) in a.seen: continue
        n = a.add(p, parent, how, *m(p), name); t = tried.setdefault(kind, [0, 0]); t[0] += 1; t[1] += a.entries[n]["train"] < a.entries[parent]["train"]
        if a.entries[n]["train"] < a.entries[best]["train"]: best = n
    a.best = min(range(len(a.entries)), key=lambda i: (a.entries[i]["train"], i)); assert m.calls == len(a.entries) <= budget
    return a, tried

def verified(world, seed, program):
    """Better than best fit on instances that no search has seen? Only then may it enter the memory as a finding."""
    v = measure(world, 700_000_000 + seed, 4 * CHECK, 1000); return v(S.FIXED["best fit"])[0] - v(program)[0]

def advise(counts):
    """Kinds of change that made a program better more often get more tries, at most four times more and never less than a quarter."""
    rate = {k: (counts.get(k, [0, 0])[1] + 1) / (counts.get(k, [0, 0])[0] + 10) for k in S.KINDS}; mean = sum(rate.values()) / len(rate)
    return {**S.IMPROVER, **{k: round(min(4, max(.25, v / mean)), 4) for k, v in rate.items()}}

def line(job):
    n, arm = job; memory, counts, rows, r = [], {}, [], random.Random(f"placebo/{n}"); price = 2 * CHECK if arm.startswith("programs") else 0
    given = lambda: [p for _, p in sorted(memory, key=lambda x: -x[0])[:KEEP]] if arm == "programs" else r.sample([p for _, p in memory], min(KEEP, len(memory)))
    for c in range(1, CYCLES + 1):
        seed = BASE + n * 100 + c; imp = advise(counts) if arm == "strategy" and counts else S.IMPROVER; use = given()
        a, tried = search("weibull", seed, BUDGET - price, imp, use); win = a.entries[a.best]; gain = None
        root = a.entries[a.lineage(a.best)[0]]["change"][0]
        if arm == "programs":
            gain = verified("weibull", seed, win["program"])
            if gain > 0: memory.append((gain, win["program"]))
        elif arm.startswith("programs"): memory.append((0, a.entries[r.choice(list(a.cells.values()))]["program"]))
        for k, (x, y) in tried.items(): t = counts.setdefault(k, [0, 0]); t[0] += x; t[1] += y
        rows.append({"cycle": c, "world": "weibull", "hidden": S.hidden("weibull", seed)(win["program"])[0], "train": win["train"], "program": win["program"], "given": len(use), "winner descends from": root, "verified_gain": gain, "improver": imp, "head": a.head, "measured": len(a.entries)})
    for i, w in enumerate(ABROAD, 1):          # one cycle in a world the memory does not come from
        seed = BASE + n * 100 + CYCLES + i; a, _ = search(w, seed, BUDGET - price, advise(counts) if arm == "strategy" else S.IMPROVER, given()); win = a.entries[a.best]
        rows.append({"cycle": CYCLES + 1, "world": w, "hidden": measure(w, S.HOLD + seed, 20, 2000)(win["program"])[0], "train": win["train"], "program": win["program"], "winner descends from": a.entries[a.lineage(a.best)[0]]["change"][0], "head": a.head, "measured": len(a.entries)})
    return {"line": n, "arm": arm, "rows": rows}
if __name__ == "__main__":
    o = Path(sys.argv[1]); o.mkdir(parents=True, exist_ok=False); t = time.time()
    with ProcessPoolExecutor(WORKERS) as pool, open(o / "rows.jsonl", "w") as f:
        for k, x in enumerate(pool.map(line, [(n, arm) for n in range(LINES) for arm in ARMS]), 1): f.write(json.dumps(x) + "\n"); f.flush()
    print("rows", k, "seconds", round(time.time() - t), "complete")
