"""repair.py pilot PART PARTS | look | exam PART PARTS | report   (see PLAN.md). Mutated library functions run in limited child processes."""
import ast, copy, glob, importlib, json, math, os, pickle, random, resource, signal, statistics as st, sys
TESTS = 3; H = os.path.dirname(os.path.abspath(__file__)); R = random.Random
ints = lambda r, n=12, m=20: [r.randrange(-m, m) for _ in range(r.randrange(n))]
word = lambda r, a, n: "".join(r.choice(a) for _ in range(r.randrange(n)))
u = lambda r: r.choice([0.0, 1.0, round(r.random(), 2), round(r.random(), 2)])
path = lambda r: word(r, "/ab.", 12)
def triple(r): return (u(r), u(r), u(r))
def srt(r): return (sorted(ints(r)), r.randrange(-20, 20))
def numbers(r): return (ints(r) + [r.randrange(9)],)
PILOT = {"bisect.bisect_left": srt, "colorsys.rgb_to_hls": triple, "calendar.leapdays": lambda r: (r.randrange(1800, 2100), r.randrange(1800, 2100)), "posixpath.normpath": lambda r: (path(r),)}
EXAM = {"bisect.bisect_right": srt, "colorsys.rgb_to_hsv": triple, "colorsys.hsv_to_rgb": triple, "colorsys.hls_to_rgb": triple, "colorsys.rgb_to_yiq": triple,
 "calendar.monthrange": lambda r: (r.randrange(1800, 2100), r.randrange(0, 14)), "posixpath.join": lambda r: (path(r), path(r), path(r)), "posixpath.split": lambda r: (path(r),),
 "genericpath._splitext": lambda r: (path(r), "/", None, "."), "genericpath.commonprefix": lambda r: ([word(r, "ab", 6) for _ in range(r.randrange(4))],),
 "heapq._siftdown": lambda r: (lambda h: (h, 0, len(h) - 1))(ints(r) + [r.randrange(-20, 20)]), "heapq._siftup": lambda r: (lambda h: (h, r.randrange(len(h))))(ints(r) + [r.randrange(-20, 20)]),
 "statistics.median": numbers, "statistics.median_low": numbers, "statistics.median_high": numbers, "statistics.quantiles": lambda r: (ints(r) + [1, 5],),
 "_pydatetime._ymd2ord": lambda r: (r.randrange(1, 3000), r.randrange(1, 13), r.randrange(1, 29)), "_pydatetime._ord2ymd": lambda r: (r.randrange(1, 900000),), "_pydatetime._days_in_month": lambda r: (r.randrange(1800, 2100), r.randrange(1, 13)),
 "encodings.punycode.adapt": lambda r: (r.randrange(3000), r.random() < .5, r.randrange(1, 30)), "encodings.punycode.T": lambda r: (r.randrange(12), r.randrange(100)),
 "encodings.punycode.selective_find": lambda r: (word(r, "abc", 12), r.choice("abc"), r.randrange(-1, 6), r.randrange(-1, 6)),
 "textwrap.indent": lambda r: (word(r, "ab \n", 14), "> "), "string.capwords": lambda r: (word(r, "aB ,", 14), r.choice([None, ","])),
 "ntpath.splitdrive": lambda r: (word(r, "\\/ab:", 10),), "ntpath.split": lambda r: (word(r, "\\/ab:", 10),)}
CMP = [ast.Lt, ast.LtE, ast.Gt, ast.GtE, ast.Eq, ast.NotEq]; PAIR = {ast.Is: ast.IsNot, ast.IsNot: ast.Is, ast.In: ast.NotIn, ast.NotIn: ast.In}
ARI = [ast.Add, ast.Sub, ast.Mult, ast.FloorDiv, ast.Mod, ast.Div]; BIT = {ast.BitAnd: ast.BitOr, ast.BitOr: ast.BitAnd, ast.LShift: ast.RShift, ast.RShift: ast.LShift}
def edits(t):
    """every single edit as (node number, what, value, line)"""
    V = sorted({a.arg for a in ast.walk(t) if isinstance(a, ast.arg)} | {n.id for n in ast.walk(t) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}); out = []
    for i, n in enumerate(ast.walk(t)):
        a = lambda *e: out.append((i, *e, getattr(n, "lineno", 0)))
        if isinstance(n, ast.Compare):
            for k, o in enumerate(n.ops):
                if type(o) in PAIR: a("cmp", (k, PAIR[type(o)].__name__))
                else: [a("cmp", (k, c.__name__)) for c in CMP if c is not type(o)]
        elif isinstance(n, (ast.BinOp, ast.AugAssign)):
            if type(n.op) in BIT: a("op", BIT[type(n.op)].__name__)
            elif type(n.op) in ARI: [a("op", c.__name__) for c in ARI if c is not type(n.op)]
        elif isinstance(n, ast.Constant) and type(n.value) is int: a("const", n.value + 1); a("const", n.value - 1)
        elif isinstance(n, ast.BoolOp): a("bool", "Or" if isinstance(n.op, ast.And) else "And")
        elif isinstance(n, (ast.If, ast.While, ast.IfExp)): a("not", None)
        elif isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load) and n.id in V: [a("name", v) for v in V if v != n.id]
    return out
def apply(t, e):
    t = pickle.loads(pickle.dumps(t, 5)); n = list(ast.walk(t))[e[0]]; k, v = e[1:3]
    if k == "cmp": n.ops[v[0]] = getattr(ast, v[1])()
    elif k in ("op", "bool"): n.op = getattr(ast, v)()
    elif k == "const": n.value = v
    elif k == "name": n.id = v
    else: n.test = ast.UnaryOp(ast.Not(), n.test)
    return ast.fix_missing_locations(t)
def load(name):
    mod, f = name.rsplit(".", 1); m = importlib.import_module(mod); t = next(n for n in ast.walk(ast.parse(open(m.__file__, 'rb').read())) if isinstance(n, ast.FunctionDef) and n.name == f)
    t.decorator_list = []; return dict(vars(m)), f, ast.Module([t], [])
class Slow(BaseException): pass
def alarm(*_): raise Slow()
def build(env, t, f):
    ns = dict(env); exec(compile(t, "<repair>", "exec"), ns); return ns[f]
def run(fn, args):
    a = copy.deepcopy(args)
    try: signal.setitimer(signal.ITIMER_REAL, .1); r = repr((fn(*a), a))
    except Slow: r = "too slow"
    except Exception as e: r = "error " + type(e).__name__
    finally: signal.setitimer(signal.ITIMER_REAL, 0)
    return r
def runs(fn, X):
    """all answers; after three endless loops the rest counts as endless"""
    out = []
    for x in X: out.append(run(fn, x) if out.count("too slow") < 3 else "too slow")
    return out
def lines(fn, args):
    s = set()
    def tr(fr, ev, _):
        if fr.f_code.co_filename != "<repair>": return None
        s.add(fr.f_lineno); return tr
    sys.settrace(tr)
    try: run(fn, args)
    finally: sys.settrace(None)
    return s
def bug(name, make, k):
    env, f, good = load(name); r = R(f"repair/{name}/{k}"); right = build(env, good, f); X = [make(r) for _ in range(TESTS)]; want = [run(right, x) for x in X]; E = edits(good); kinds = sorted({e[1] for e in E})
    for _ in range(200):
        kind = r.choice(kinds); e = r.choice([e for e in E if e[1] == kind]); bad = apply(good, e); fb = build(env, bad, f); ok = [run(fb, x) == w for x, w in zip(X, want)]
        if not all(ok): break
    else: return None
    cov = [lines(fb, x) for x in X]; F = ok.count(False)
    def och(l):
        a = sum(l in c and not o for c, o in zip(cov, ok)); b = sum(l in c for c in cov); return a / math.sqrt(F * b) if a else 0.
    C = edits(bad); r.shuffle(C); fns = [None] * len(C); passing = []
    for i, c in enumerate(C):
        g = build(env, apply(bad, c), f)
        if all(run(g, x) == w for x, w in zip(X, want)): fns[i] = g; passing.append(i)
    order = sorted(range(len(C)), key=lambda i: -och(C[i][3])); P = [i for i in order if fns[i]]; assert P, name
    new = [make(r) for _ in range(200)]; ans = {i: runs(fns[i], new) for i in P}; groups = {}
    for i in P: groups.setdefault(tuple(ans[i]), []).append(i)
    vote = max(groups.values(), key=len)[0]
    def split(j):
        c = {}; [c.__setitem__(ans[i][j], c.get(ans[i][j], 0) + 1) for i in P]; return sum(v * v for v in c.values())
    ask = lambda j: next(i for i in P if ans[i][j] == run(right, new[j]))
    best = min(range(200), key=split); told = run(right, new[best]); w = R(f"wrong person/{name}/{k}"); other = sorted({ans[i][best] for i in P} - {told})
    if other and w.random() < .2: told = w.choice(other)
    T = R(f"truth/{name}/{k}"); hidden = [make(T) for _ in range(1000)]; answer = [run(right, x) for x in hidden]; good_ = lambda i: all(run(fns[i], x) == w for x, w in zip(hidden, answer)); memo = {}
    pick = {"random": passing[0], "suspicious lines first": P[0], "vote": vote, "one random question": ask(0), "one chosen question": ask(best), "chosen question, person sometimes wrong": next(i for i in P if ans[i][best] == told)}
    for i in pick.values(): memo.setdefault(i, good_(i))
    return {"function": name, "bug": k, "edit": list(e[1:]), "fails": F, "edits": len(C), "passing": len(P), "groups": len(groups), "biggest group": len(max(groups.values(), key=len)), "tried": [passing[0] + 1, order.index(P[0]) + 1], "pick": {a: [i, memo[i]] for a, i in pick.items()}}
def work(jobs, out):
    signal.signal(signal.SIGALRM, alarm); resource.setrlimit(resource.RLIMIT_AS, (2 << 30, 2 << 30)); resource.setrlimit(resource.RLIMIT_FSIZE, (1 << 24, 1 << 24)); n = 0
    for name, make, k in jobs:
        x = bug(name, make, k)
        if x: out.write(json.dumps(x) + "\n"); out.flush(); n += 1
    return n
def boot(D, r):
    F = sorted(D); v = lambda S: sum(sum(D[f]) for f in S) / sum(len(D[f]) for f in S); B = sorted(v(r.choices(F, k=len(F))) for _ in range(20000)); return v(F), B[int(.00625 * 20000)], B[int(.99375 * 20000)]
def report(rows):
    n = len(rows); print(n, "bugs in", len({x["function"] for x in rows}), "functions; edits per bug, median", st.median(x["edits"] for x in rows), "; edits that pass the tests, median", st.median(x["passing"] for x in rows), "; groups of different behaviour, median", st.median(x["groups"] for x in rows))
    for a in rows[0]["pick"]: c = sum(x["pick"][a][1] for x in rows); print(f"  {a:40s} correct {c:4d} of {n} ({100 * c / n:.1f}%)")
    print("  edits tried until one passes, mean: random %.1f, suspicious lines first %.1f" % tuple(st.mean(x["tried"][i] for x in rows) for i in (0, 1)))
    print("  passing edits disagree, so a question is worth asking:", sum(x["groups"] > 1 for x in rows), "of", n)
    r = R(46); ok = lambda x, a: x["pick"][a][1]
    for t, g, s in (("T1 share of the edits tried in points, suspicious first - random", lambda x: 100 * (x["tried"][1] - x["tried"][0]) / x["edits"], -1), ("T2 share correct in points, vote - suspicious first", lambda x: 100 * (ok(x, "vote") - ok(x, "suspicious lines first")), 1), ("T3 share correct in points, chosen - random question", lambda x: 100 * (ok(x, "one chosen question") - ok(x, "one random question")), 1), ("T4 share correct in points, chosen question to a person who is sometimes wrong - no question", lambda x: 100 * (ok(x, "chosen question, person sometimes wrong") - ok(x, "suspicious lines first")), 1)):
        D = {}; [D.setdefault(x["function"], []).append(g(x)) for x in rows]; m, lo, hi = boot(D, r); print(f"{t:92s} {m:+.1f} ({lo:+.1f} to {hi:+.1f})", "yes" if (lo > 0 if s > 0 else hi < 0) else "not shown")
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "pilot": p, q = map(int, sys.argv[2:]); work([(n, m, k) for n, m in PILOT.items() for k in range(4)][p::q], open(f"{H}/pilot-{p}.jsonl", "w"))
    elif c == "exam":
        p, q = map(int, sys.argv[2:]); J = [(n, m, k) for k in range(12) for n, m in EXAM.items()][p::q]
        with open(f"{H}/rows-{p}.jsonl", "x") as o: print(work(J, o), "of", len(J))
    else: report([json.loads(l) for p in sorted(glob.glob(H + ("/pilot-*.jsonl" if c == "look" else "/rows-*.jsonl"))) for l in open(p)])
