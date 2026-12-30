"""Tasks, tests, proof gate and the five generations. See PLAN.md."""
import ctypes as C, random, sys, time, hashlib
from pathlib import Path
# here stood the path of our copy of z3; install it with: pip install z3-solver==5.5.0
import z3
H = Path(__file__).resolve().parent; L = C.CDLL(str(H / "engine.so")); ML = 40; M = 2**32
class P(C.Structure): _fields_ = [("n", C.c_int), ("op", C.c_int8 * ML), ("a", C.c_int16 * ML), ("b", C.c_int16 * ML)]
OPS = "add sub and or xor shl shr sar ltu lts eq".split(); U = lambda v: (C.c_uint32 * len(v))(*[x % M for x in v])
L.all.restype = C.c_long; L.all.argtypes = [C.POINTER(P), C.POINTER(P), C.c_void_p, C.c_int, C.c_uint64, C.c_uint64, C.c_void_p]
L.many.argtypes = [C.POINTER(P), C.POINTER(P), C.c_void_p, C.c_int, C.c_long, C.c_uint64, C.c_void_p]
PIECES = 4
FIX = [0, 1, M - 1, 2, 31, 2**31, 2**31 - 1]
class Task:
    """Four everyday pieces of bit arithmetic, one after the other, each written out plainly with its own random constant."""
    KINDS = ["cap", "floor", "abs", "sign", "roundup", "rounddown", "satadd", "merge", "eqswap", "lowbit"]
    def __init__(s, name):
        r = random.Random("d174-" + name); s.name = name; code = []; cs = list(FIX); s.kinds = [r.choice(s.KINDS) for _ in range(PIECES)]
        def k(v):
            v %= M
            if v not in cs: cs.append(v)
            return ("c", v)
        def e(o, a, b): code.append((OPS.index(o), a, b)); return ("t", len(code) - 1)
        def pick(cond, a, b): m = e("sub", k(0), cond); return e("or", e("and", a, m), e("and", b, e("xor", m, k(-1))))    # cond ? a : b
        x = ("x",)
        for kind in s.kinds:
            c = r.choice([r.randrange(1, 256), r.randrange(256, 65536), r.randrange(65536, M)]); j = r.randrange(1, 12)
            if kind == "cap": x = pick(e("ltu", x, k(c)), x, k(c))
            elif kind == "floor": x = pick(e("lts", x, k(c)), k(c), x)
            elif kind == "abs": x = pick(e("lts", x, k(0)), e("sub", k(0), x), x)
            elif kind == "sign": x = e("sub", e("lts", k(0), x), e("lts", x, k(0)))
            elif kind == "roundup": x = e("shl", e("shr", e("add", x, k(2**j - 1)), k(j)), k(j))
            elif kind == "rounddown": x = e("sub", x, e("and", x, k(2**j - 1)))
            elif kind == "satadd": t = e("add", x, k(c)); x = pick(e("ltu", t, x), k(-1), t)
            elif kind == "merge": x = e("or", e("and", x, k(c)), e("and", k(r.randrange(M)), e("xor", k(c), k(-1))))
            elif kind == "eqswap": x = pick(e("eq", x, k(c)), k(r.randrange(M)), x)
            elif kind == "lowbit": x = e("and", x, e("add", e("xor", x, k(-1)), k(1)))
        for v in [v for v in cs[7:]]:
            for w in (v + 1, v - 1, -v): k(w)
        s.cs = cs; s.nc = len(cs); s.c = U(cs); at = lambda q: 0 if q[0] == "x" else 1 + cs.index(q[1]) if q[0] == "c" else 1 + s.nc + q[1]
        s.p = P(); s.p.n = len(code)
        for i, (o, a, b) in enumerate(code): s.p.op[i], s.p.a[i], s.p.b[i] = o, at(a), at(b)
    def out(s, xs): y = (C.c_uint32 * len(xs))(); L.out(C.byref(s.p), U(xs), len(xs), s.c, s.nc, y); return y
def text(p): return [[OPS[p.op[i]], p.a[i], p.b[i]] for i in range(p.n)]
def copy(p): q = P(); C.pointer(q)[0] = p; return q
def formula(t, p, x, k):
    v = [x] + [z3.BitVecVal(c, 32, k) for c in t.cs]; one = lambda b: z3.If(b, z3.BitVecVal(1, 32, k), z3.BitVecVal(0, 32, k))
    for i in range(p.n):
        a, b = v[p.a[i]], v[p.b[i]]; o = OPS[p.op[i]]; h = b & 31
        v.append({"add": lambda: a + b, "sub": lambda: a - b, "and": lambda: a & b, "or": lambda: a | b, "xor": lambda: a ^ b, "shl": lambda: a << h, "shr": lambda: z3.LShR(a, h),
                  "sar": lambda: a >> h, "ltu": lambda: one(z3.ULT(a, b)), "lts": lambda: one(a < b), "eq": lambda: one(a == b)}[o]())
    return v[-1]
RLIMIT = 30000000   # Z3's own step count, so that a busy computer changes nothing; five minutes of clock time is only an emergency stop
def prove(t, p):
    """('proven', None), ('refuted', input) or ('unknown', None). Unknown counts as refused."""
    k = z3.Context(); x = z3.BitVec("x", 32, k); s = z3.Solver(ctx=k);   # a fresh context, so that the answer does not depend on earlier proofs
    s.set("timeout", 300000); s.set("rlimit", RLIMIT); s.add(formula(t, p, x, k) != formula(t, t.p, x, k)); a = time.time(); r = s.check()
    if r == z3.unknown and time.time() - a > 290: raise RuntimeError("emergency stop: clock time used up, run void")
    return ("proven", None) if r == z3.unsat else ("refuted", s.model().eval(x, True).as_long()) if r == z3.sat else ("unknown", None)
def edges(t):
    e = []
    for v in t.cs + [2**i for i in range(32)]:
        for w in (v, v - 1, v + 1, -v):
            if w % M not in e: e.append(w % M)
    return e
TESTS = 480   # inputs used while searching, the same number in every arm
GATES = 4     # proofs or million-input checks per generation, the same limit in every arm that has a second check
ARMS = ["random", "edges", "million", "proof", "forget", "learn", "mixed", "given", "corner", "cornerproof", "once"]
def line(name, arm, steps, gens=5, gift=()):
    """Gate = the tests themselves: random (480 random inputs), edges (corner values of the constants among the 480).
    Gate = tests, then 1,000,000 fresh random inputs: million (corner values as well).
    Gate = tests, then a proof by Z3. Search tests: 480 random inputs, and
      proof: counterexamples thrown away; forget: used within the generation; learn: kept and handed on;
      given: like learn, starting with 60 counterexamples from other tasks; mixed: like learn, starting with 60 other random inputs;
      corner: like learn, starting with the corner values;
      cornerproof: corner values, counterexamples thrown away;
      once: like learn, but one single run with the steps and proofs of all generations."""
    t = Task(name); r = random.Random(f"tests-{name}"); seed = C.c_uint64(r.randrange(1, 2**64)); pad = [r.randrange(M) for _ in range(TESTS)]
    base = edges(t) if arm in ("edges", "million", "corner", "cornerproof") else []
    assert len(base) < TESTS - 60
    if arm == "given": base = list(gift) + base
    if arm == "mixed": base = [r.randrange(M) for _ in gift] + base
    cur = copy(t.p); limit = GATES
    if arm == "once": steps, limit, gens = steps * gens, limit * gens, 1
    rows = []; own = []; found = []; st = dict(gate=0, refuted=0, unknown=0, gate_s=0.0)
    for g in range(1, gens + 1):
        left = C.c_long(steps); w = copy(cur); calls = 0
        if arm == "forget": own = []
        while left.value > 0:
            xs = (own + base + pad)[:TESTS]
            if not L.shorten(C.byref(w), U(xs), t.out(xs), TESTS, t.c, t.nc, C.byref(seed), C.byref(left)): break
            if arm in ("random", "edges"): cur = copy(w); continue
            if calls == limit: break
            calls += 1; st["gate"] += 1; a = time.process_time()
            if arm == "million":
                bad = C.c_uint32(); v, cx = ("refuted", None) if L.many(C.byref(w), C.byref(t.p), t.c, t.nc, 1000000, r.randrange(1, 2**64), C.byref(bad)) else ("passed", None)
            else: v, cx = prove(t, w)
            st["gate_s"] += time.process_time() - a
            if v in ("proven", "passed"): cur = copy(w)
            else:
                st["refuted" if v == "refuted" else "unknown"] += 1; w = copy(cur)
                if cx is not None:
                    found.append(cx)
                    if arm in ("learn", "forget", "given", "mixed", "corner", "once"): own.insert(0, cx)
        rows.append(dict(gen=g, n=cur.n, prog=text(cur), **st))
    return dict(task=name, kinds=t.kinds, arm=arm, start=t.p.n, rows=rows, cex=found)
def truth(name, prog, folder):
    """All 2^32 inputs, without the prover and without the search engine: both programs are written out as C, compiled and compared. (number of wrong inputs, first wrong input)"""
    import subprocess, os
    t = Task(name); sym = dict(add="+", sub="-", **{"and": "&"}, xor="^", ltu="<", eq="=="); sym["or"] = "|"
    def c(p, v):
        val = lambda i: "x" if i == 0 else f"{t.cs[i-1]}u" if i <= t.nc else f"{v}{i-t.nc-1}"; o = ""
        for i, (q, a, b) in enumerate(p):
            a, b = val(a), val(b)
            e = f"{a}{sym[q]}{b}" if q in sym else f"(int32_t){a}<(int32_t){b}" if q == "lts" else f"{a}<<({b}&31)" if q == "shl" else f"{a}>>({b}&31)" if q == "shr" else f"(uint32_t)((int32_t){a}>>({b}&31))"
            o += f"uint32_t {v}{i}={e};"
        return o, (f"{v}{len(p)-1}" if p else "x")
    (p, a), (q, b) = c(text(t.p), "p"), c(prog, "q"); f = Path(folder) / f"truth_{os.getpid()}"
    f.with_suffix(".c").write_text("#include <stdint.h>\n#include <stdio.h>\nint main(){uint64_t bad=0;uint32_t first=0;for(uint32_t h=0;h<65536;h++){uint32_t n=0;for(uint32_t l=0;l<65536;l++){uint32_t x=h<<16|l;"
        + p + q + f"n+={a}!={b};" + "}if(n&&!bad)for(uint32_t l=0;l<65536;l++){uint32_t x=h<<16|l;" + p + q + f"if({a}!={b})" + '{first=x;break;}}bad+=n;}printf("%llu %u",(unsigned long long)bad,first);}')
    subprocess.run(["gcc", "-O3", "-march=native", "-w", "-o", str(f), str(f.with_suffix(".c"))], check=True)
    n, w = subprocess.run([str(f)], capture_output=True, text=True, check=True).stdout.split(); return int(n), int(w)
