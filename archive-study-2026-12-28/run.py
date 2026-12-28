"""python run.py evolve OUT | python run.py test OUT      The plan is PLAN.md. Seeds: 1..: improver search, 500000..: confirmation, 700000..: final test."""
import json, os, random, statistics as st, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from search import IMPROVER, KINDS, FIXED, WORLDS, search, hidden, sha
E = lambda k, d: int(os.environ.get(k, d))       # other values are for trying the program out, never for the study
BUDGET, WORKERS, PAIRS, CONFIRM, TEST_SEED, CONFIRM_SEED = E("BUDGET", 1000), E("WORKERS", 5), E("PAIRS", 100), E("CONFIRM", 60), E("TEST_SEED", 700000), E("CONFIRM_SEED", 500000)

def one(job):
    arm, world, seed, imp, keep = job; t = time.process_time(); h = hidden(world, seed)
    if arm in FIXED: return {"arm": arm, "world": world, "seed": seed, "hidden": h(FIXED[arm])[0], "program": FIXED[arm]}
    a = search(arm, world, seed, BUDGET, imp); e = a.entries[a.best]
    return {"arm": arm, "world": world, "seed": seed, "improver": sha(imp), "train": e["train"], "hidden": h(e["program"])[0], "program": e["program"], "generation": e["generation"],
            "cells": len(a.cells), "measured": a.calls, "tries": a.tries, "head": a.head, "cpu_seconds": round(time.process_time() - t, 2), **({"entries": a.entries} if keep else {})}

def vary(imp, r):
    """The improver's change to itself. Weights and step sizes only; it can reach neither the measurement nor the seeds nor the rule."""
    q = {k: (min(1.0, max(0.0, v + r.gauss(0, .25))) if k == "elite" else v * 2 ** r.gauss(0, 1.2)) if r.random() < .6 else v for k, v in imp.items()}
    q["depth"], q["steps"], q["sigma"] = min(5.0, max(2.0, q["depth"])), min(5.0, max(1.0, q["steps"])), min(5.0, max(.01, q["sigma"]))
    return {k: round(v, 4) for k, v in q.items()}

def evolve(out):
    line, r, imp, seed = [], random.Random("improver-search-1"), dict(IMPROVER), 1
    with ProcessPoolExecutor(WORKERS) as pool:
        for g in (1, 2, 3):
            t, left, scores, runs = time.time(), [imp] + [vary(imp, r) for _ in range(39)], {}, 0
            pool_of = list(left)
            for keep, more in ((12, 6), (4, 12), (1, 24)):                       # cheap look at all, closer look at few
                jobs = [("archive", "weibull", seed + i, q, False) for q in left for i in range(more)]; seed += more; runs += len(jobs)
                for (_, _, _, q, _), x in zip(jobs, pool.map(one, jobs)): scores.setdefault(sha(q), []).append(x["hidden"])
                left = sorted(left, key=lambda q: st.mean(scores[sha(q)]))[:keep]
            new = left[0]; d = []
            if new != imp:                                                       # confirmation on seeds nobody has used, old against new
                s = [CONFIRM_SEED + 1000 * g + i for i in range(CONFIRM)]
                x = list(pool.map(one, [("archive", "weibull", i, q, False) for q in (imp, new) for i in s])); runs += len(x)
                d = [a["hidden"] - b["hidden"] for a, b in zip(x[:CONFIRM], x[CONFIRM:])]
            z = st.mean(d) / (st.stdev(d) / len(d) ** .5) if d else 0.0; ok = z > 1.67
            line.append({"generation": g, "parent_sha256": sha(imp), "proposed": new, "proposed_sha256": sha(new), "confirm_differences": d, "t": z, "decision": "ADOPTED" if ok else "REJECTED",
                         "all_proposals": pool_of, "scores": scores, "searches": runs, "seconds": round(time.time() - t)})
            print(g, line[-1]["decision"], round(z, 2), round(st.mean(d), 5) if d else None, new, flush=True)
            if ok: imp = new
            (out / "improvers.json").write_text(json.dumps({"start": IMPROVER, "final": imp, "final_sha256": sha(imp), "line": line}, indent=1))

def test(out):
    final = json.loads((out / "improvers.json").read_text())["final"]; r = random.Random("random-improvers-1"); rand = [vary(IMPROVER, r) for _ in range(PAIRS)]
    jobs = []
    for w in WORLDS:
        for i in range(PAIRS):
            s, keep = TEST_SEED + i, i < 2
            jobs += [(a, w, s, IMPROVER, keep) for a in ("random", "greedy", "restarts", "archive")] + [("archive", w, s, final, keep), ("archive", w, s, rand[i], keep)] + [(f, w, s, None, False) for f in FIXED]
    names = ["random", "greedy", "restarts", "archive", "archive, final improver", "archive, randomly changed improver", *FIXED]
    with ProcessPoolExecutor(WORKERS) as pool, open(out / "rows.jsonl", "w") as f, open(out / "archives.jsonl", "w") as g:
        for n, x in enumerate(pool.map(one, jobs)):
            x["name"] = names[n % len(names)]; e = x.pop("entries", None); f.write(json.dumps(x) + "\n")
            if e: g.write(json.dumps({"name": x["name"], "world": x["world"], "seed": x["seed"], "entries": e}) + "\n")
if __name__ == "__main__":
    o = Path(sys.argv[2]); o.mkdir(parents=True, exist_ok=True); {"evolve": evolve, "test": test}[sys.argv[1]](o)
