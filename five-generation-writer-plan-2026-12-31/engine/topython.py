"""Turns a program found by the search into a plain Python file with one function f(xs). Independent second definition of every building block; checked against the C version."""
import itertools, sys
HELP = '''"""Written by the search of CAIN-42 (building blocks below: written by Claude)."""
LIM, MAXL = 100000, 20
class NoAnswer(Exception): pass
def num(v):
    if not -LIM <= v <= LIM: raise NoAnswer
    return v
def li(v):
    v = [num(int(x)) for x in v]
    if len(v) > MAXL: raise NoAnswer
    return v
def need(c):
    if not c: raise NoAnswer
def same_len(a, b): need(len(a) == len(b))
def add(a, b): return num(a + b)
def sub(a, b): return num(a - b)
def mul(a, b): return num(a * b)
def div(a, b): need(b); return num(a // b)
def mod(a, b): need(b); return num(a % b)
def gt(a, b): return int(a > b)
def eq(a, b): return int(a == b)
def length(x): return len(x)
def total(x): return num(sum(x))
def largest(x): need(x); return max(x)
def smallest(x): need(x); return min(x)
def first(x): need(x); return x[0]
def last(x): need(x); return x[-1]
def at(x, i): need(1 <= i <= len(x)); return x[i - 1]
def count(x, v): return x.count(v)
def rev(x): return x[::-1]
def ordered(x): return sorted(x)
def uniq(x): return list(dict.fromkeys(x))
def tail(x): need(x); return x[1:]
def init(x): need(x); return x[:-1]
def index(x): return list(range(1, len(x) + 1))
def _run(x, f):
    out = []
    for v in x: out.append(num(f(out[-1], v) if out else v))
    return out
def cumsum(x): return _run(x, lambda a, b: a + b)
def cummax(x): return _run(x, max)
def cummul(x): return _run(x, lambda a, b: a * b)
def occ(x): return [x[:i + 1].count(v) for i, v in enumerate(x)]
def prev(x): return ([0] + x)[:len(x)]
def nxt(x): return (x + [0])[1:] if x else []
def upto(n): need(0 <= n <= MAXL); return list(range(1, n + 1))
def one(v): return [v]
def ladd(x, k): return li(v + k for v in x)
def lsub(x, k): return li(v - k for v in x)
def lrsub(x, k): return li(k - v for v in x)
def lmul(x, k): return li(v * k for v in x)
def ldiv(x, k): need(k); return li(v // k for v in x)
def lmod(x, k): need(k); return li(v % k for v in x)
def take(x, k): need(k >= 0); return x[:k]
def drop(x, k): need(k >= 0); return x[k:]
def app(x, v): return li([*x, v])
def pre(x, v): return li([v, *x])
def rep(v, k): need(0 <= k <= MAXL); return [v] * k
def _two(x, y, f): same_len(x, y); return li(f(a, b) for a, b in zip(x, y))
def lladd(x, y): return _two(x, y, lambda a, b: a + b)
def llsub(x, y): return _two(x, y, lambda a, b: a - b)
def llmul(x, y): return _two(x, y, lambda a, b: a * b)
def llmax(x, y): return _two(x, y, max)
def llmin(x, y): return _two(x, y, min)
def absd(x, y): return _two(x, y, lambda a, b: abs(a - b))
def cat(x, y): return li([*x, *y])
def gather(x, p): return [x[i - 1] for i in p if 1 <= i <= len(x)]
def sortby(x, key): same_len(x, key); return [v for _, _, v in sorted(zip(key, range(len(x)), x))]
def mgt(x, k): return [int(v > k) for v in x]
def mlt(x, k): return [int(v < k) for v in x]
def meq(x, k): return [int(v == k) for v in x]
def mmgt(x, y): return _two(x, y, lambda a, b: a > b)
def mmeq(x, y): return _two(x, y, lambda a, b: a == b)
def no(m): return [int(not v) for v in m]
def both(a, b): return _two(a, b, lambda p, q: bool(p and q))
def keep(x, m): same_len(x, m); return [v for v, k in zip(x, m) if k]
def which(m): return [i + 1 for i, v in enumerate(m) if v]
def same(m): return list(m)
def where(m, x, y): same_len(m, x); same_len(m, y); return [a if k else b for k, a, b in zip(m, x, y)]
def choose(c, x, y): return x if c else y
def put(x, i, v): return [v if j == i else w for j, w in enumerate(x, 1)]
def insert(x, i, v): need(1 <= i <= len(x) + 1); return li([*x[:i - 1], v, *x[i - 1:]])
def weave(x, y): same_len(x, y); return li(v for p in zip(x, y) for v in p)
def repeach(x, k): same_len(x, k); return li(v for v, n in zip(x, k) for _ in range(n))
'''
from improver import HERE, OPS, text
PY = {}
for l in open(HERE / "writer.c"):
    if l.startswith(' {"'):
        for part in l.split('{"')[1:]: PY[part.split('"')[0]] = part.split('"')[2]
def expr(t): return t[0] if t[0] == "xs" or t[0].isdigit() else f"{PY[t[0]]}({', '.join(expr(c) for c in t[1:])})"
def source(t): return HELP + f"\n\ndef f(xs):\n    return {expr(t)}\n"
def function(t): space = {}; exec(source(t), space); return space["f"]
