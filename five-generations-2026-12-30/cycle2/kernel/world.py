"""Worlds, tasks and the link to the C search. A task is a hidden program, seen only through input/output examples."""
import ctypes, hashlib, json, random
from pathlib import Path
N, MAXSEQ, PRIMS = 8, 64, 8
L = ctypes.CDLL(str(Path(__file__).with_name("search.so")))
U8 = ctypes.c_uint16 * N

def run(seq, xs):
    a = (ctypes.c_uint16 * len(xs))(*xs); L.run_seq((ctypes.c_int * max(1, len(seq)))(*seq), len(seq), a, len(xs)); return tuple(a)

def digest(o): return hashlib.sha256(json.dumps(o, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
def rng(*k): return random.Random(digest(list(k)))
PROBE = tuple(rng("probe").sample(range(65536), N))
def behaviour(seq): return run(seq, PROBE)

class World:
    """shared=True: units of depth d are pairs of units of depth d-1 (lengths 3, 6, 12, 24, 48); a task of level d joins
    two units of depth d. shared=False: same lengths and loose operation, but nothing recurs."""
    DEPTH, UNITS = 5, 4
    def __init__(self, seed, shared=True):
        r = rng("world", seed); self.seed, self.shared = seed, shared
        self.units = {1: [[r.randrange(PRIMS) for _ in range(3)] for _ in range(self.UNITS)]}
        for d in range(2, self.DEPTH + 1): self.units[d] = [sum(r.sample(self.units[d - 1], 2), []) for _ in range(self.UNITS)]
    def program(self, r, level):
        if self.shared: s = r.choice(self.units[level]) + r.choice(self.units[level])
        else: s = [r.randrange(PRIMS) for _ in range(6 * 2 ** (level - 1))]
        s.insert(r.choice((0, len(s))), r.randrange(PRIMS))   # one loose operation, so that no task is a bare unit
        return s
    def tasks(self, stream, n, avoid=frozenset(), levels=(1, 2, 3, 4, 5)):
        """avoid: behaviours that must not come up again (exam tasks are new in what they do, not only in their inputs)."""
        out = []
        for i in range(n):
            r = rng("task", self.seed, self.shared, stream, i); lv = levels[i % len(levels)]
            for _ in range(1000):
                s = self.program(r, lv)
                if behaviour(s) not in avoid: break
            else: raise RuntimeError("no new task left")
            xs = r.sample(range(65536), 40); ys = run(s, xs)
            out.append({"id": f"{stream}-{i}", "level": lv, "x": xs, "y": list(ys), "does": behaviour(s)})
        return out

class Solver:
    """G1. Reads only t["x"] and t["y"]. Library entries are flat sequences of primitives. Knows only the examples of a task."""
    def __init__(self, library):
        self.ops = [list(s) for s in library] + [[p] for p in range(PRIMS)]
        self.k = len(self.ops); self.lens = (ctypes.c_int * self.k)(*map(len, self.ops))
        self.flat = (ctypes.c_int * (self.k * MAXSEQ))()
        for i, s in enumerate(self.ops):
            for j, p in enumerate(s): self.flat[i * MAXSEQ + j] = p
    PLAIN = 0.0     # share of the same budget that is first spent without the library (cycle 2: "safe")
    def solve(self, t, budget):
        q = int(budget * self.PLAIN)
        if not q or self.k == PRIMS: return self.search(t, budget)
        p, c = _plain().search(t, q)
        if p is not None: return p, c
        p, c2 = self.search(t, budget - c); return p, c + c2
    def search(self, t, budget):
        path = (ctypes.c_int * 512)(); c = ctypes.c_long()
        n = L.search(U8(*t["x"][:N]), U8(*t["y"][:N]), self.k, self.lens, self.flat, ctypes.c_long(int(budget)), path, ctypes.byref(c))
        if n == -3: raise MemoryError('node limit reached before the budget')
        if n < 0: return None, c.value
        toks = [self.ops[path[i]] for i in range(n)]; flat = sum(toks, [])
        return (toks if list(run(flat, t["x"][N:])) == t["y"][N:] else None), c.value

_P = []
def _plain():
    if not _P: _P.append(Solver([]))
    return _P[0]
