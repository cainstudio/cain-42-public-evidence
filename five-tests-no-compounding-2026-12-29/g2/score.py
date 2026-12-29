"""Scores every G2 row again: own formula reader, own packer. Needs numpy (only to make the item streams) and gcc.
gcc -O2 -shared -fPIC -o own.so own.c && python3 score.py PART PARTS      writes own-PART.jsonl; prints the number of different scores"""
import ctypes, json, math, os, sys
import numpy as np                       # only to make the same item streams from the published seeds
H = os.path.dirname(os.path.abspath(__file__)); L = ctypes.CDLL(H + "/own.so"); ROWS = H + "/rows.jsonl"; CAP = {"weibull": 100, "uniform": 150}; nan = math.isnan
def div(a, b): b = b if nan(b) or abs(b) >= 1e-9 else 1e-9; return a / b
OP = {"+": lambda a, b: a + b, "-": lambda a, b: a - b, "*": lambda a, b: a * b, "/": div, "max": lambda a, b: a if nan(a) else b if nan(b) else max(a, b), "min": lambda a, b: a if nan(a) else b if nan(b) else min(a, b), "<": lambda a, b: 1. if a < b else 0., "abs": abs, "sq": lambda a: a * a, "sqrt": lambda a: math.sqrt(abs(a)), "exp": lambda a: a if nan(a) else math.exp(max(-30., min(30., a)))}
def reader(p):
    o = p[0]
    if o == "c": v = float(p[1]); return lambda s, r, c: v
    if o in ("item", "room", "left", "cap"): return {"item": lambda s, r, c: float(s), "room": lambda s, r, c: float(r), "left": lambda s, r, c: float(r - s), "cap": lambda s, r, c: float(c)}[o]
    f = OP[o]; a = [reader(q) for q in p[1:]]; return (lambda s, r, c: f(a[0](s, r, c))) if len(a) == 1 else (lambda s, r, c: f(a[0](s, r, c), a[1](s, r, c)))
def table(p, cap):
    f = reader(p); t = (ctypes.c_double * ((cap + 1) ** 2))()
    for s in range(1, 101):
        for r in range(s, cap + 1): v = f(s, r, cap); t[s * (cap + 1) + r] = -1e300 if nan(v) else max(-1e300, min(1e300, v))
    return t
def streams(w, task):
    g = np.random.default_rng([210_000_000 + task, 7]); X = [np.clip(g.weibull(3, 2000) * 45, 1, 100).astype(np.int32) if w == "weibull" else g.integers(20, 101, 2000, dtype=np.int32) for _ in range(20)]
    return [(ctypes.c_int * 2000)(*map(int, x)) for x in X], sum(-(-int(x.sum()) // CAP[w]) for x in X)
if __name__ == "__main__":
    k, n = map(int, sys.argv[1:]); room = (ctypes.c_int * 2001)(); last = None
    with open(f"{H}/own-{k}.jsonl", "w") as o:
        for l in open(ROWS):
            x = json.loads(l)
            if x["task"] % n != k: continue
            w, c = x["world"], CAP[x["world"]]
            if last != (x["task"], w):
                last = x["task"], w; X, low = streams(w, x["task"]); bf = table(["-", ["c", 0], ["left"]], c)
                for a, b in (("best fit", sum(L.own_pack(bf, i, 2000, c, room) for i in X)), ("sum of squares", sum(L.own_squares(i, 2000, c) for i in X))): o.write(json.dumps([x["task"], w, a, b / low - 1, None]) + "\n")
            t = table(x["program"], c); o.write(json.dumps([x["task"], w, x["arm"], sum(L.own_pack(t, i, 2000, c, room) for i in X) / low - 1, x["hidden"]]) + "\n")
    R = [json.loads(l) for l in open(f"{H}/own-{k}.jsonl")]; R = [r for r in R if r[4] is not None]; print(len(R), "scores,", sum(abs(r[3] - r[4]) > 1e-9 for r in R), "different, largest difference in points:", round(100 * max(abs(r[3] - r[4]) for r in R), 4))
