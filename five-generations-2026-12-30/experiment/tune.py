"""Upper limit for G3: random search over the improver's settings on tuning worlds of their own, then a second round for the best ones.
Score: validation tasks solved by the last generation. Writes tuned.json."""
import sys, json, tempfile, subprocess, secrets; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kernel"))
from multiprocessing import Pool
import loop, gate
from world import rng, Solver, World
B = 20000
def one(a):
    """the same loop without files and signature: settings fixed, five generations"""
    cfg, i = a; W = World(f"tune-{i}"); lib, org, cost = [], {}, 0
    for n in range(1, 6):
        S = Solver(lib); sol = [(t["id"], p) for t in W.tasks(f"train{n}", gate.TRAIN) for p in [S.solve(t, B)[0]] if p]
        l, o = loop.mine(sol, lib, org, cfg, n); V = W.tasks(f"val{n}", gate.VAL)
        if gate.measure(l, V, B)[0] > gate.measure(lib, V, B)[0]: lib, org = l, o
    return gate.measure(lib, W.tasks("last", 50), B)[0] / 50
def draw(j):
    r = rng("tune", j); return {k: r.randint(lo, hi) if isinstance(lo, int) else r.choice((0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0)) for k, (lo, hi) in gate.CONFIG.items()}
if __name__ == "__main__":
    with Pool(3) as P:
        def rate(C, W): r = P.map(one, [(c, i) for c in C for i in W], 4); return [sum(r[k * len(W):(k + 1) * len(W)]) / len(W) for k in range(len(C))]
        C = [loop.DEFAULT] + [draw(j) for j in range(36)]; a = rate(C, range(3)); best = sorted(range(1, 37), key=lambda j: -a[j])[:6]
        D = [loop.DEFAULT] + [C[j] for j in best]; b = rate(D, range(100, 112))
    for c, x in sorted(zip(D, b), key=lambda q: -q[1]): print(f"{x:.3f}", c, "<- default" if c == loop.DEFAULT else "")
    print("first round: default %.3f, all others from %.3f to %.3f" % (a[0], min(a[1:]), max(a[1:])))
    json.dump(D[max(range(1, 7), key=lambda j: b[j])], open(Path(__file__).with_name("tuned.json"), "w"))
