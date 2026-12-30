"""G5: scores sealed chains on tasks whose behaviour never came up in learning. Reads chains, writes rows, changes nothing.
The exam's random stream carries a salt that is drawn after all chains are sealed, so no learner could have known it."""
import json
from world import World, digest, behaviour
from gate import measure, check_chain, GENS, TRAIN, VAL
EXAM = 100
def seen_in_learning(W):
    return {t["does"] for g in range(1, GENS + 1) for k, n in (("train", TRAIN), ("val", VAL)) for t in W.tasks(f"{k}{g}", n)}
def tasks(world, salt):
    W = World(world[0], shared=world[1]); return W.tasks("exam-" + salt, EXAM, avoid=seen_in_learning(W))
def possible(world):
    """Asked before learning starts: does every depth still have at least 20 different new tasks after learning? (Cycle 1 asked this for depth 1 only and its exam crashed.)"""
    W = World(world[0], shared=world[1])
    if not W.shared: return True
    seen = seen_in_learning(W)
    return all(len({behaviour([p] + a + b if front else a + b + [p]) for a in W.units[d] for b in W.units[d] for p in range(8) for front in (0, 1)} - seen) >= 20 for d in W.units)
def score(lib, T, budget):
    by = {}
    cost = 0
    for lv in sorted({t["level"] for t in T}): by[lv], c = measure(lib, [t for t in T if t["level"] == lv], budget); cost += c
    return {"solved": sum(by.values()), "of": len(T), "levels": by, "exam_ops": cost}
def exam_world(world, files, salt, grant):
    """files: {path: sealed head}. All arms of one world on the same tasks. 'moresearch' = empty library, but the whole learning budget of 'fixed' goes into the exam."""
    budget = grant["budget"]; T = tasks(world, salt); out = []; add = lambda arm, g, s, **k: out.append(dict(world=world, arm=arm, generation=g, **s, **k))
    add("frozen", 0, score([], T, budget), ops_total=0, size=0); spent = 0
    import world as wm
    for f, head in files.items():
        wm.Solver.PLAIN = 0.2 if "-safe." in f else 0.0
        for r in check_chain(f, head, grant):
            if r["world"] != world: raise ValueError("wrong world")
            add(r["arm"], r["generation"] if r["arm"] != "long" else GENS, score(r["library"], T, budget), ops_total=r["ops_total"], size=len(r["library"]), row=digest(r))
            if r["arm"] == "fixed": spent = r["ops_total"]
    wm.Solver.PLAIN = 0.0
    if spent: add("moresearch", GENS, score([], T, budget + spent // len(T)), ops_total=0, size=0)
    return out
