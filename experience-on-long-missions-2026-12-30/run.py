"""run.py tune | run.py main OUT WORLDS NAME"""
import json, statistics as st, sys
from multiprocessing import Pool
from world import *
GENS, TRAIN, EXAM = 5, 40, 40
def exam(w, way, eps, mem=None, g=0):
    O = [play(w, w.mission("exam", i), way, eps, mem) for i in range(EXAM)]
    return dict(score=100 * st.mean(map(value, O)), twice=100 * st.mean(o["twice"] for o in O), asks=100 * st.mean(o["end"] == "asks" for o in O), ok=100 * st.mean(o["end"] == "finished" and not o["twice"] for o in O), time=st.mean(o["time"] for o in O), rep=sum(o["rep"] for o in O), bad=sum(o["bad"] for o in O), **({"error": foresight(w, mem.view)} if mem else {}))
def chain(w, arm, eps, a, base, gens=GENS, all_gens=True):
    """inherit, lump: memory handed on. wiped: empty at the start of every generation. foreign: five generations of experience from another world, nothing learned here."""
    out = []; pr = (a, *base); src = World("foreign " + str(w.seed)) if arm == "foreign" else w; mem = Memory(pr, arm == "lump")
    for g in range(1, gens + 1):
        if arm == "wiped": mem = Memory(pr)
        for i in range(TRAIN): play(src, src.mission(f"train{g}", i), "mem", eps, mem, True)
        if all_gens or g == gens: out.append(dict(gen=g, **exam(w, "mem", eps, mem)))
    return out
def tune_one(j):
    arm, eps, a, base, s = j; w = World(f"dev{s}")
    if arm == "average": return exam(w, "mem", eps, Memory((1, *base)))["score"]
    return (exam(w, eps, 0) if arm == "fixed" else exam(w, "know", eps) if arm == "know" else chain(w, arm, eps, a, base, all_gens=False)[-1])["score"]
EPS, PRI = (.003, .006, .01, .015, .02, .03, .05), (.5, 2, 5)
def prior():
    n = d = z = 0
    for s in range(200):
        w = World(f"prior{s}"); r = random.Random(s)
        for t in range(TOOLS):
            if not w.keyed[t]: n += w.p[t][1]; d += w.p[t][1] * w.mean[t]; z += w.p[t][0]
    return d / n, n / (n + z)
def tune():
    base = prior(); S = 60; C = {"fixed": [(x, 0) for x in (45, 60, 75, 85, 95, 105, 115)], "know": [(e, 0) for e in EPS], "average": [(e, 0) for e in EPS], **{a: [(e, p) for e in EPS for p in PRI] for a in ("inherit", "wiped", "lump", "foreign")}}; best = {"base": base}
    J = [(arm, *c, base, s) for arm, cs in C.items() for c in cs for s in range(S)]
    with Pool(6) as P: R = dict(zip(J, P.map(tune_one, J, 20)))
    for arm, cs in C.items():
        m = {c: st.mean(R[(arm, *c, base, s)] for s in range(S)) for c in cs}; b = max(m, key=m.get); best[arm] = b; print(arm, b, round(m[b], 1), "| all", [round(v, 1) for v in m.values()])
    json.dump(best, open("tuned.json", "w")); print(best)
def main_one(a):
    s, name = a
    T = json.load(open("tuned.json")); w = World(f"{name}-{s}"); out = []; add = lambda arm, rows: out.extend(dict(world=s, arm=arm, **r) for r in rows)
    add("ask", [dict(gen=5, **exam(w, "ask", 0))]); add("fixed", [dict(gen=5, **exam(w, T["fixed"][0], 0))]); add("know", [dict(gen=5, **exam(w, "know", T["know"][0]))])
    add("average", [dict(gen=5, **exam(w, "mem", T["average"][0], Memory((1, *T["base"]))))])
    for arm in ("inherit", "wiped", "lump", "foreign"): add(arm, chain(w, arm, *T[arm], T["base"]))
    return out
if __name__ == "__main__":
    if sys.argv[1] == "tune": tune()
    else:
        import os; assert not os.path.exists(sys.argv[2]); n = int(sys.argv[3])
        with Pool(6) as P: R = P.map(main_one, [(i, sys.argv[4]) for i in range(n)], 2)
        open(sys.argv[2], "w").write("".join(json.dumps(r) + "\n" for x in R for r in x)); print(n, "worlds")
