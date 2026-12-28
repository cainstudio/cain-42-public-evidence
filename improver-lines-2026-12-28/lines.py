"""python3 lines.py evolve OUT LINE...  |  python3 lines.py test OUT      Plan: PLAN.md. The search itself (search.py, archive.py, pack.c) is unchanged from the archive study."""
import json, os, random, statistics as st, sys, time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path
from search import IMPROVER, WORLDS, search, hidden, sha
E = lambda k, d: int(os.environ.get(k, d))       # other values are for trying the program out, never for the study
BUDGET, WORKERS, LINES, TASKS, CONFIRM, SHIFT = E("BUDGET", 1000), E("WORKERS", 6), E("LINES", 12), E("TASKS", 30), E("CONFIRM", 40), E("SHIFT", 0)
ROUNDS, GENERATIONS, PROPOSALS = ((5, 6), (2, 12), (1, 24)), 3, 15

def one(job):
    world, seed, imp, budget = job; a = search("archive", world, seed, budget, imp); e = a.entries[a.best]
    return {"world": world, "seed": seed, "improver": sha(imp), "budget": budget, "train": e["train"], "hidden": hidden(world, seed)(e["program"])[0], "measured": a.calls, "head": a.head}

def vary(imp, r):
    """The same change as in the archive study: ten settings only, never the measurement, the seeds or the rule."""
    q = {k: (min(1.0, max(0.0, v + r.gauss(0, .25))) if k == "elite" else v * 2 ** r.gauss(0, 1.2)) if r.random() < .6 else v for k, v in imp.items()}
    q["depth"], q["steps"], q["sigma"] = min(5.0, max(2.0, q["depth"])), min(5.0, max(1.0, q["steps"])), min(5.0, max(.01, q["sigma"]))
    return {k: round(v, 4) for k, v in q.items()}

def drift(line, task, steps):
    """The control: as many changes as the line adopted, but none of them chosen by results."""
    r, q = random.Random(f"drift/{line}/{task}"), dict(IMPROVER)
    for _ in range(steps): q = vary(q, r)
    return q

def evolve(pool, out, n):
    r, imp, seed, line = random.Random(f"line/{n}"), dict(IMPROVER), SHIFT + 2_000_000 + n * 10_000, []
    for g in range(1, GENERATIONS + 1):
        left = every = [imp] + [vary(imp, r) for _ in range(PROPOSALS)]; scores, runs, d = {}, 0, []
        for keep, more in ROUNDS:
            jobs = [("weibull", seed + i, q, BUDGET) for q in left for i in range(more)]; seed += more; runs += len(jobs)
            for (_, _, q, _), x in zip(jobs, pool.map(one, jobs)): scores.setdefault(sha(q), []).append(x["hidden"])
            left = sorted(left, key=lambda q: st.mean(scores[sha(q)]))[:keep]
        new = left[0]
        if new != imp:
            s = [SHIFT + 5_000_000 + n * 10_000 + g * 1000 + i for i in range(CONFIRM)]
            x = list(pool.map(one, [("weibull", i, q, BUDGET) for q in (imp, new) for i in s])); runs += len(x); d = [a["hidden"] - b["hidden"] for a, b in zip(x[:CONFIRM], x[CONFIRM:])]
        z = st.mean(d) / (st.stdev(d) / len(d) ** .5) if d and st.pstdev(d) else 0.0; ok = z > 1.67
        line.append({"generation": g, "parent": imp, "proposed": new, "proposals": every, "scores": scores, "confirm_differences": d, "t": z, "decision": "ADOPTED" if ok else "REJECTED", "searches": runs})
        if ok: imp = new
        line[-1]["incumbent"] = imp
    (out / f"line_{n:02}.json").write_text(json.dumps({"line": n, "generations": line}, indent=1)); print(n, [x["decision"] for x in line], [round(x["t"], 2) for x in line], flush=True)

def test(pool, out):
    jobs, names = [], []
    for n in range(LINES):
        L = json.loads((out / f"line_{n:02}.json").read_text())["generations"]; k = sum(x["decision"] == "ADOPTED" for x in L)
        for w in WORLDS:
            for i in range(TASKS):
                s = SHIFT + 8_000_000 + n * 10_000 + i
                for name, q, b in (("start", IMPROVER, BUDGET), ("start, double compute", IMPROVER, 2 * BUDGET), ("generation 1", L[0]["incumbent"], BUDGET), ("generation 2", L[1]["incumbent"], BUDGET),
                                   ("generation 3", L[2]["incumbent"], BUDGET), ("random changes", drift(n, i, k), BUDGET)): jobs.append((w, s, q, b)); names.append((n, i, name))
    todo = {}; [todo.setdefault((w, s, sha(q), b), (w, s, q, b)) for w, s, q, b in jobs]      # equal settings give equal results, so they run once
    done = dict(zip(todo, pool.map(one, todo.values(), chunksize=4)))
    with open(out / "rows.jsonl", "w") as f:
        for (n, i, name), (w, s, q, b) in zip(names, jobs): f.write(json.dumps({"line": n, "task": i, "name": name, **done[w, s, sha(q), b]}) + "\n")

if __name__ == "__main__":
    o = Path(sys.argv[2]); o.mkdir(parents=True, exist_ok=True); t = time.time()
    with ProcessPoolExecutor(WORKERS) as pool:
        if sys.argv[1] == "evolve": list(ThreadPoolExecutor(LINES).map(lambda n: evolve(pool, o, n), range(LINES)))   # side by side only to keep the processors busy; no line sees another
        else: test(pool, o)
    print("seconds", round(time.time() - t))
