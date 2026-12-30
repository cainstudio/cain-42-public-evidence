"""Directive 173, ROOM only (exploratory, no plan): how much could a PERFECT choice of the way of searching gain per task, over the best single way?
Sealed libraries and exam tasks of test 157, 48 worlds with recurring parts. Same limit of 20,000 operations per task for every way. "quarter": cycle 3, 40 worlds, 5,000 operations."""
import gzip, json, sys; from pathlib import Path; from multiprocessing import Pool
FIVE = Path(__file__).resolve().parents[1] / "five-generations-2026-12-30"; Q = sys.argv[1:] == ["quarter"]; sys.dont_write_bytecode = True      # python3 room.py normal | quarter
sys.path[:0] = [str(FIVE / "cycle2/kernel")] if Q else [str(FIVE / "kernel"), str(FIVE / "experiment")]
import exam
if not Q: import exam_repaired as exam
from world import Solver
d = FIVE / ("cycle2/run3" if Q else "run"); S = json.loads((d / "SEALED.json").read_text()); G = json.loads((d / "grant_without_folder.json").read_text()); B = 5000 if Q else 20000
CH = {}
for l in gzip.open(d / "chains.jsonl.gz", "rt"): r = json.loads(l); CH.setdefault(r["line"], []).append(r["row"])
def one(w):
    C = CH[f"{w[0]}-shared-fixed"]; lib = {r["generation"]: r["library"] for r in C}
    L = sorted(lib[5], key=len); h = len(L) // 2
    ways = {"none": [], **{f"g{g}": lib[g] for g in lib}, "short half": L[:h], "long half": L[h:]}; sol = {k: Solver(v) for k, v in ways.items()}; out = []
    for t in exam.tasks(w, S["salt_drawn_after_sealing"]):
        o = {}
        for k, s in sol.items():
            p, c = s.solve(t, B); o[k] = [int(p is not None), c]
        out.append(dict(world=w[0], level=t["level"], **{"ways": o}))
    return out
if __name__ == "__main__":
    W = [w for w in G["worlds"] if w[1] and "-donor-" not in w[0]]
    with Pool(4) as P: rows = sum(P.imap(one, W, 1), [])
    gzip.GzipFile(("quarter" if Q else "normal") + ".jsonl.gz", "wb", mtime=0).write("".join(json.dumps(r) + "\n" for r in rows).encode()); print(len(W), "worlds", len(rows), "tasks")
