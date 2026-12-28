"""Evolves small formulas for online bin packing. Every arm gets the same number of measured candidates and the same way of making them."""
import ctypes, json, math, os, random, subprocess, sys, time
from pathlib import Path
import numpy as np
from archive import Archive, sha
HERE = Path(__file__).resolve().parent
SO = Path(os.environ.get("PACK_SO", "/var/tmp/cm067/pack.so"))
if not SO.exists():
    SO.parent.mkdir(parents=True, exist_ok=True); subprocess.run(["gcc", "-O2", "-shared", "-fPIC", "-o", str(SO), str(HERE / "pack.c"), "-lm"], check=True)
LIB = ctypes.CDLL(str(SO)); DP, IP = ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int)

WORLDS = {"weibull": 100, "uniform": 150}          # sizes: Weibull(3)*45 in bins of 100 (FunSearch); uniform 20..100 in bins of 150 (OR-Library)
def instances(world, seed, count, n):
    rng, cap = np.random.default_rng([seed, 7]), WORLDS[world]
    x = [np.clip(rng.weibull(3, n) * 45, 1, 100).astype(np.int32) if world == "weibull" else rng.integers(20, 101, n, dtype=np.int32) for _ in range(count)]
    return cap, [np.ascontiguousarray(i) for i in x], sum(math.ceil(int(i.sum()) / cap) for i in x)

# formula: ["item"], ["room"], ["left"], ["cap"], ["c", number], ["+", a, b] ...
BIN = {"+": np.add, "-": np.subtract, "*": np.multiply, "/": lambda a, b: a / np.where(np.abs(b) < 1e-9, 1e-9, b), "max": np.maximum, "min": np.minimum, "<": lambda a, b: (a < b) * 1.0}
UN = {"abs": np.abs, "sq": lambda a: a * a, "sqrt": lambda a: np.sqrt(np.abs(a)), "exp": lambda a: np.exp(np.clip(a, -30, 30))}
LEAF = ("item", "room", "left", "cap", "c")
GRID = {}
def grid(cap):
    if cap not in GRID:
        s, r = np.meshgrid(np.arange(cap + 1.0), np.arange(cap + 1.0), indexing="ij"); GRID[cap] = {"item": s, "room": r, "left": r - s, "cap": np.full_like(s, cap)}
    return GRID[cap]
def value(p, g):
    if p[0] == "c": return np.full_like(g["item"], p[1])
    if p[0] in g: return g[p[0]]
    return BIN[p[0]](value(p[1], g), value(p[2], g)) if p[0] in BIN else UN[p[0]](value(p[1], g))
def size(p): return 1 + sum(size(a) for a in p[1:] if isinstance(a, list))

class Measure:
    def __init__(self, world, seed, count, n): self.cap, self.inst, self.low = instances(world, seed, count, n); self.n = n * count; self.calls = 0
    def __call__(self, p):
        """(share of bins above the lower bound, cell, behaviour)"""
        self.calls += 1
        with np.errstate(all="ignore"): t = np.ascontiguousarray(np.nan_to_num(value(p, grid(self.cap)), nan=-1e300, posinf=1e300, neginf=-1e300), dtype=np.float64)
        bins = early = 0; e = ctypes.c_int()
        for x in self.inst: bins += LIB.pack(t.ctypes.data_as(DP), x.ctypes.data_as(IP), len(x), self.cap, ctypes.byref(e)); early += e.value
        q, a = bins / self.low - 1, early / self.n
        return q, (min(7, int(size(p) // 4)), min(9, int(math.sqrt(a) * 14))), [round(a, 9), size(p) / 32]

FIXED = {"best fit": ["-", ["c", 0.0], ["left"]], "worst fit, old bins first": ["-", ["room"], ["*", ["c", 1e6], ["<", ["-", ["cap"], ["c", 0.5]], ["room"]]]]}
# the improver: how changes are made and where parents come from. This is what the second level may change.
IMPROVER = {"subtree": 1.0, "point": 1.0, "constant": 1.0, "grow": 1.0, "shrink": 1.0, "cross": 1.0, "depth": 3.0, "sigma": 0.5, "steps": 1.0, "elite": 0.0}

def leaf(r):
    k = r.choice(LEAF); return ["c", round(r.choice((r.uniform(-2, 2), r.uniform(-100, 100))), 4)] if k == "c" else [k]
def tree(r, d):
    if d <= 0 or r.random() < .2: return leaf(r)
    if r.random() < .75: return [r.choice(list(BIN)), tree(r, d - 1), tree(r, d - 1)]
    return [r.choice(list(UN)), tree(r, d - 1)]
def paths(p, at=()): return [at] + [q for i, a in enumerate(p[1:], 1) if isinstance(a, list) for q in paths(a, at + (i,))]
def get(p, at):
    for i in at: p = p[i]
    return p
def put(p, at, new):
    if not at: return new
    q = list(p); q[at[0]] = put(p[at[0]], at[1:], new); return q
KINDS = ("subtree", "point", "constant", "grow", "shrink", "cross")
def change(p, r, imp, mate):
    done = []
    for _ in range(1 + (r.random() < imp["steps"] - 1) if imp["steps"] < 2 else int(imp["steps"])):
        k = r.choices(KINDS, [imp[k] for k in KINDS])[0]; at = r.choice(paths(p)); x = get(p, at); d = round(imp["depth"])
        if k == "subtree": p = put(p, at, tree(r, d - 1))
        elif k == "point": p = put(p, at, [r.choice(list(BIN)), *x[1:]] if x[0] in BIN else [r.choice(list(UN)), x[1]] if x[0] in UN else leaf(r))
        elif k == "constant":
            cs = [a for a in paths(p) if get(p, a)[0] == "c"]
            if cs: at = r.choice(cs); c = get(p, at)[1]; p = put(p, at, ["c", round(c + r.gauss(0, 1) * imp["sigma"] * (abs(c) + .1), 4)])
            else: p = put(p, at, ["+", x, ["c", round(r.gauss(0, imp["sigma"]), 4)]])
        elif k == "grow": p = put(p, at, r.choice(([b := r.choice(list(BIN)), x, tree(r, 1)], [b, tree(r, 1), x])))
        elif k == "shrink" and len(x) > 1 and isinstance(x[1], list): p = put(p, at, r.choice([a for a in x[1:]]))
        elif k == "cross": p = put(p, at, get(mate, r.choice(paths(mate))))
        done.append(k)
    return p, done

def search(arm, world, seed, budget, imp=IMPROVER, train=(4, 1000)):
    """Returns the archive. `random` never looks at results, `greedy` changes only the best, `restarts` does so five times from the start with a fifth of the budget each, `archive` draws parents from all kept kinds."""
    r, m, a, name = random.Random(f"{seed}/{arm}/{sha(imp)}"), Measure(world, seed, *train), Archive(f"{arm}/{world}/{seed}"), sha(imp)
    p = FIXED["best fit"]; a.add(p, None, ["start"], *m(p), name); best = 0; tries = 0
    while len(a.entries) < budget:
        parent = None; tries += 1
        if arm == "random": p, how = tree(r, round(IMPROVER["depth"]) + 1), ["fresh"]
        else:
            if arm in ("greedy", "restarts"): parent = best
            else: parent = best if r.random() < imp["elite"] else r.choice(list(a.cells.values()))
            mate = best if arm in ("greedy", "restarts") else r.choice(list(a.cells.values()))
            p, how = change(a.entries[parent]["program"], r, imp, a.entries[mate]["program"]); how += [["mate", mate]] if "cross" in how else []
        if size(p) > 32 or sha(p) in a.seen: continue          # known or too large: no measurement, in every arm
        n = a.add(p, parent, how, *m(p), name)
        if arm == "restarts" and n % (budget // 5) == 0: best = n = a.add(FIXED["best fit"], None, ["start again"], *m(FIXED["best fit"]), name) if len(a.entries) < budget else n
        if a.entries[n]["train"] < a.entries[best]["train"] or (arm in ("greedy", "restarts") and a.entries[n]["train"] == a.entries[best]["train"]): best = n
    a.best, a.tries, a.calls = min(range(len(a.entries)), key=lambda i: (a.entries[i]["train"], i)), tries, m.calls
    return a
HOLD = 10_000_000
def hidden(world, seed): return Measure(world, HOLD + seed, 20, 2000)
