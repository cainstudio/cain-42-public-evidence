"""Repair of the crashed exam (see DEVIATION.md). Same sealed chains, same salt, same tasks. Only new rule: a depth for which a world has no new
task left is dropped in that world, for all arms alike. exam_repaired.py FOLDER list | FOLDER run"""
import sys, json; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kernel"))
from multiprocessing import Pool
import exam; from world import World
def tasks(world, salt):
    W = World(world[0], shared=world[1]); seen = exam.seen_in_learning(W)
    try: return W.tasks("exam-" + salt, exam.EXAM, avoid=seen)
    except RuntimeError: pass
    out, orig = [], World.program
    for d in range(1, 6):                                   # draw the same tasks depth by depth; other depths are not asked for
        def program(self, r, level, d=d): return orig(self, r, level) if level == d else [0, 0]
        World.program = program
        try: out += [t for t in W.tasks("exam-" + salt, exam.EXAM, avoid=seen - {exam.behaviour([0, 0])}) if t["level"] == d]
        except RuntimeError: pass
        finally: World.program = orig
    return out
exam.tasks = tasks
def missing(a): return a[0], sorted(set(range(1, 6)) - {t["level"] for t in tasks(*a)})
def ex(a): return exam.exam_world(*a)
if __name__ == "__main__":
    d = Path(sys.argv[1]); S = json.loads((d / "SEALED.json").read_text()); G = json.loads((d / "grant.json").read_text()); salt = S["salt_drawn_after_sealing"]
    worlds = [w for w in G["worlds"] if "-donor-" not in w[0]]; nm = lambda w, a: f"{w[0]}-{'shared' if w[1] else 'none'}-{a}"
    with Pool(5) as P:
        if sys.argv[2] == "list": print([m for m in P.map(missing, [(w, salt) for w in worlds]) if m[1]], "of", len(worlds)); sys.exit()
        rows = P.map(ex, [(w, {str(d / "chains" / (nm(w, a) + ".jsonl")): S["heads"][nm(w, a)] for a in G["arms"]}, salt, G) for w in worlds], 1)
    with open(d / "exam.jsonl", "w") as f: [f.write(json.dumps(r) + "\n") for R in rows for r in R]
