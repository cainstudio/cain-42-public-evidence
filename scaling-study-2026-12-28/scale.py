"""python3 scale.py OUT      Plan: PLAN.md. search.py, archive.py and pack.c are unchanged from the twelve-line study."""
import json, os, random, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import search as S
from archive import Archive, sha
E = lambda k, d: int(os.environ.get(k, d))      # other values are for trying the program out, never for the study
TASKS, WORKERS, BASE, UNIT = E("TASKS", 60), E("WORKERS", 5), E("BASE", 40_000_000), E("UNIT", 1000)
LEVELS = [UNIT // 4, UNIT // 2, UNIT, 2 * UNIT, 4 * UNIT, 8 * UNIT, 16 * UNIT]
HERE = Path(__file__).resolve().parent

def draw(kind, rng, n):
    if kind == "weibull": return np.clip(rng.weibull(3, n) * 45, 1, 100)
    if kind == "uniform": return rng.integers(20, 101, n)
    if kind == "two sizes": return np.where(rng.random(n) < .5, rng.normal(30, 5, n), rng.normal(70, 8, n)).clip(5, 110)
    return (rng.lognormal(3.2, .6, n)).clip(3, 120)
# name: (sizes, bin). None of these four is ever used in a search.
FOREIGN = {"weibull, larger bins": ("weibull", 150), "uniform, smaller bins": ("uniform", 120), "two sizes": ("two sizes", 120), "many small": ("many small", 180)}
class Foreign(S.Measure):
    def __init__(self, name, seed, count=20, n=2000):
        kind, self.cap = FOREIGN[name]; rng = np.random.default_rng([seed, 11, sorted(FOREIGN).index(name)])
        self.inst = [np.ascontiguousarray(draw(kind, rng, n).astype(np.int32)) for _ in range(count)]
        self.low = sum(-(-int(i.sum()) // self.cap) for i in self.inst); self.n = n * count; self.calls = 0

def run(world, seed, stream, levels, imp=S.IMPROVER, train=(4, 1000)):
    """S.search("archive", ...) with a mark at every level. Stream 0 is exactly that search; other streams differ only in the random numbers."""
    r = random.Random(f"{seed}/archive/{sha(imp)}" + (f"/{stream}" if stream else "")); m = S.Measure(world, seed, *train); a = Archive(f"archive/{world}/{seed}"); name = sha(imp)
    p = S.FIXED["best fit"]; a.add(p, None, ["start"], *m(p), name); best = 0; out = []
    while True:
        if len(a.entries) == levels[len(out)]:      # each mark once, also when the next candidate is skipped
            b = min(range(len(a.entries)), key=lambda i: (a.entries[i]["train"], i)); e = a.entries[b]
            out.append({"level": len(a.entries), "program": e["program"], "train": e["train"], "generation": e["generation"], "cells": len(a.cells), "kept": sum(x["decision"] == "KEPT" for x in a.entries), "head": a.head})
            if len(out) == len(levels): return out
        parent = best if r.random() < imp["elite"] else r.choice(list(a.cells.values())); mate = r.choice(list(a.cells.values()))
        p, how = S.change(a.entries[parent]["program"], r, imp, a.entries[mate]["program"]); how += [["mate", mate]] if "cross" in how else []
        if S.size(p) > 32 or sha(p) in a.seen: continue
        n = a.add(p, parent, how, *m(p), name)
        if a.entries[n]["train"] < a.entries[best]["train"]: best = n

def job(j):
    part, world, task, stream, levels, imp, train = j; seed = BASE + task; t = time.process_time(); L = run(world, seed, stream, levels, imp, train); cpu = time.process_time() - t
    own = S.hidden(world, seed); far = {n: Foreign(n, S.HOLD + seed) for n in FOREIGN} if part == "compute" else {}
    done = {}
    for x in L:
        k = sha(x["program"])
        if k not in done: done[k] = (own(x["program"])[0], {n: f(x["program"])[0] for n, f in far.items()})
        x["hidden"], x["foreign"] = done[k]
    b = S.FIXED["best fit"]
    return {"part": part, "world": world, "task": task, "stream": stream, "instances": train[0], "improver": sha(imp), "cpu_seconds": round(cpu, 3), "best_fit": own(b)[0], "best_fit_foreign": {n: f(b)[0] for n, f in far.items()}, "levels": L}

def jobs():
    J = []
    for t in range(TASKS):
        for w in S.WORLDS:
            J.append(("compute", w, t, 0, LEVELS, S.IMPROVER, (4, 1000)))
            J += [("split", w, t, s, [x for x in (UNIT, 2 * UNIT, 4 * UNIT) if x <= top], S.IMPROVER, (4, 1000)) for s, top in ((1, 4 * UNIT), (2, 2 * UNIT), (3, 2 * UNIT), (4, UNIT), (5, UNIT), (6, UNIT), (7, UNIT))]
            J += [("exam", w, t, 0, [16 * UNIT // n], S.IMPROVER, (n, 1000)) for n in (1, 16, 64)]
        if t < TASKS * 2 // 3:
            for f in sorted((HERE / "lines").glob("line_*.json")): J.append(("improver", "weibull", t, 0, LEVELS[:-1], json.loads(f.read_text())["generations"][-1]["incumbent"], (4, 1000)))
    return J
if __name__ == "__main__":
    o = Path(sys.argv[1]); o.mkdir(parents=True, exist_ok=False); t = time.time()
    with ProcessPoolExecutor(WORKERS) as pool, open(o / "rows.jsonl", "w") as f:
        for n, x in enumerate(pool.map(job, jobs())):
            f.write(json.dumps(x) + "\n"); f.flush()
    print("rows", n + 1, "seconds", round(time.time() - t), "complete")
