"""python3 run.py main|trial OUT PROCESSES. See PLAN.md. Reads the sealed libraries in ../five-generations-2026-12-30, writes only OUT.
Only the paths and the reading of the packed chains differ from the program that made main.jsonl; it gives the same file."""
import gzip, json, sys; from pathlib import Path; from multiprocessing import Pool
sys.dont_write_bytecode = True; R = Path(__file__).resolve().parents[1] / "five-generations-2026-12-30"; sys.path.insert(0, str(R / "kernel"))
from world import World, Solver, behaviour, digest, rng, PRIMS; from loop import mine, DEFAULT; from gate import measure, check_chain
B, TRAIN, VAL, EXAM = 20000, 60, 50, 100
def world(donor, kind, prefix):
    W = World(donor); T = World(f"{prefix}-{donor}-{kind}")            # T: own parts, own task stream
    if kind == "same": T.units = {d: [list(u) for u in us] for d, us in W.units.items()}
    if kind == "kin":
        r = rng("kin", T.seed)
        for d in (1, 2): T.units[d] = [list(u) for u in W.units[d]]
        for d in (3, 4, 5): T.units[d] = [sum(r.sample(T.units[d - 1], 2), []) for _ in range(T.UNITS)]
    return T
def fresh(W, stream, n, avoid):
    """Same draws as World.tasks; a task that cannot be new is left out instead of stopping the program (DEVIATION.md)."""
    from world import run; out = []
    for i in range(n):
        r = rng("task", W.seed, W.shared, stream, i); lv = i % 5 + 1
        for _ in range(1000):
            s = W.program(r, lv)
            if behaviour(s) not in avoid:
                xs = r.sample(range(65536), 40); out.append({"id": f"{stream}-{i}", "level": lv, "x": xs, "y": list(run(s, xs)), "does": behaviour(s)}); break
    return out
def practice(lib, tasks):
    S = Solver(lib); sol, ops = [], 0
    for t in tasks:
        p, c = S.solve(t, B); ops += c
        if p: sol.append((t["id"], p))
    return sol, ops
def one(a):
    donor, lib0, prefix = a; out = []
    for kind in ("foreign", "kin", "same"):
        W = world(donor, kind, prefix); tr = W.tasks("train", TRAIN); seen = {t["does"] for t in tr}; va = fresh(W, "val", VAL, seen); ex = fresh(W, "exam", EXAM, seen | {t["does"] for t in va} | {t["does"] for g in (2, 3) for t in W.tasks(f"train{g}", TRAIN)})
        s0, o0 = practice([], tr); empty = mine(s0, [], {}, DEFAULT, 1)[0]
        s1, o1 = practice(lib0, tr); org = {digest(s): 0 for s in lib0}
        carry = mine(s1, lib0, org, dict(DEFAULT, cap=99), 1)[0]; used = {behaviour(t) for _, p in s1 for t in p if len(t) > 1}; old = {behaviour(s) for s in lib0}
        drop = [s for s in carry if behaviour(s) not in old or behaviour(s) in used]
        (ve, c1), (vd, c2) = measure(empty, va, B), measure(drop, va, B); pick = "drop" if vd > ve else "empty"
        more, org2, o3 = empty, {digest(s): 0 for s in empty}, o0
        for g in (2, 3):
            sg, og = practice(more, W.tasks(f"train{g}", TRAIN)); o3 += og; more = mine(sg, more, org2, DEFAULT, g)[0]; org2 = {digest(s): 0 for s in more}
        L = {"more": (more, o3), "nothing": ([], 0), "only": (lib0, 0), "empty": (empty, o0), "carry": (carry, o1), "drop": (drop, o1), "choose": (drop if pick == "drop" else empty, o0 + o1 + c1 + c2)}
        for arm, (l, ops) in L.items():
            by, c = {}, 0
            for lv in range(1, 6): by[lv], k = measure(l, [t for t in ex if t["level"] == lv], B); c += k
            out.append(dict(donor=donor, kind=kind, arm=arm, solved=100 * sum(by.values()) / len(ex), of=len(ex), levels=by, size=len(l), learn_ops=ops, exam_ops=c, **({"pick": pick, "val": [ve, vd]} if arm == "choose" else {})))
    return out
def donors(mode):
    d = R / ("run" if mode == "main" else "cycle2/run3"); S = json.loads((d / "SEALED.json").read_text()); out = []; CH = {}
    for l in gzip.open(d / "chains.jsonl.gz", "rt"): r = json.loads(l); CH.setdefault(r["line"], []).append(r["row"])
    for n in sorted(k for k in S["heads"] if k.endswith("-shared-fixed") and "-donor-" not in k):
        rows = CH[n]; h = "0" * 64
        for r in rows: assert r["parent"] == h; h = digest(r)
        assert h == S["heads"][n] and len(rows) == 5; out.append((rows[-1]["world"][0], rows[-1]["library"]))
    return out
if __name__ == "__main__":
    mode, o = sys.argv[1], Path(sys.argv[2]); D = [(a, b, "main176" if mode == "main" else "trial176") for a, b in donors(mode)]
    if mode == "trial": D = D[:6]
    if o.exists(): sys.exit("exists")
    with Pool(int(sys.argv[3])) as P: rows = P.map(one, D, 1)
    o.write_text("".join(json.dumps(r) + "\n" for R_ in rows for r in R_)); print(len(D), "donors", sum(map(len, rows)), "rows")
