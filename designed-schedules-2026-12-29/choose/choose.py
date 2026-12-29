"""python3 -I choose.py solve PREFIX PART PARTS | report PREFIX | correct      Plan: PLAN.md
Chooses one of five exact knapsack methods before solving. Cost = counted steps x a fixed time per step (microseconds), so a busy computer changes nothing."""
import ctypes, glob, json, math, os, random, statistics as st, sys, time
H = os.path.dirname(os.path.abspath(__file__)); I = ctypes.c_longlong; LIB = ctypes.CDLL(H + "/solve.so"); LIMIT = 50_000.0
NS = {"by_weight": 1.0, "by_profit": 1.6, "lists": 7.5, "halves": 7.5, "branch": 7.0}; M = list(NS)       # nanoseconds per step, measured before the plan
for m in M: f = getattr(LIB, m); f.restype = I; f.argtypes = [ctypes.POINTER(I)] * 2 + [ctypes.c_int, I, I, ctypes.POINTER(I)]
KNOWN = {"uncorrelated": lambda r, R, w: (r.randint(1, R), w), "weak": lambda r, R, w: (max(1, w + r.randint(-(R // 10), R // 10)), w), "strong": lambda r, R, w: (w + R // 10, w), "subset sum": lambda r, R, w: (w, w)}
NEW = {"similar weights": lambda r, R, w: (w, 10 * R + r.randint(0, R // 10)), "inverse strong": lambda r, R, w: (w, w + R // 10), "almost strong": lambda r, R, w: (w + R // 10 + r.randint(-(R // 500), R // 500), w), "profit in threes": lambda r, R, w: (3 * -(-w // 3), w),
       "few types": None, "heavy tail": lambda r, R, w: (r.randint(1, R), min(R, int(R / 1000 * r.random() ** -1.2) + 1))}
FRESH = {"circle": lambda r, R, w: (int(2 / 3 * math.sqrt(4 * R * R - (w - 2 * R) ** 2)) + 1, w), "two strong groups": lambda r, R, w: (w + (3 if w % 6 == 0 else 2) * R // 10, w), "common factor": lambda r, R, w: (r.randint(1, R), max(2, R // 20) * r.randint(1, 20)), "all scales": lambda r, R, w: (int(R ** r.random()) + 1, int(R ** r.random()) + 1),
         "big and small": lambda r, R, w: (lambda v: (v + r.randint(0, v // 5), v))(r.randint(R // 2, R) if r.random() < .1 else r.randint(1, R // 50 + 1)), "opposite": lambda r, R, w: (R - w + 1, w), "steps": lambda r, R, w: (-(-w // (R // 20 + 1)) * (R // 20 + 1), w), "mostly equal": lambda r, R, w: (r.randint(1, R), R if r.random() < .9 else w)}          # written before any of them was solved
def problem(name):
    kind, group, i = name.split("|")[1:]; g = random.Random(name.rsplit("|", 1)[0]); r = random.Random(name); n = int(math.exp(g.uniform(math.log(20), math.log(500)))); R = int(math.exp(g.uniform(math.log(30), math.log(1e7)))); share = g.uniform(.1, .9)
    if kind == "few types": T = [(r.randint(1, R), r.randint(1, R)) for _ in range(6)]; x = [r.choice(T) for _ in range(n)]
    else: x = [{**KNOWN, **NEW, **FRESH}[kind](r, R, r.randint(1, R)) for _ in range(n)]
    p, w = zip(*x); return p, w, max(max(w), int(share * sum(w)))
def run(m, p, w, C, limit):
    n = len(p); s = I(); r = getattr(LIB, m)((I * n)(*p), (I * n)(*w), n, C, int(limit * 1000 / NS[m]), ctypes.byref(s)); return r, s.value * NS[m] / 1000
def features(p, w, C):
    n = len(p); e = [math.log(a / b) for a, b in zip(p, w)]; mp, mw = st.fmean(p), st.fmean(w); sp, sw = st.pstdev(p), st.pstdev(w)
    return [math.log(n), math.log(C), math.log(sum(p)), math.log(1e-9 + st.pstdev(e)), sum((a - mp) * (b - mw) for a, b in zip(p, w)) / n / (sp * sw) if sp * sw else 1.0, C / sum(w), sw / mw, len(set(zip(p, w))) / n, len({round(x, 9) for x in e}) / n]
def names(prefix):
    a = lambda role, kinds, groups: [f"{prefix}{role}|{k}|{g}|{i}" for k in kinds for g in range(groups) for i in range(4)]; return a("narrow", KNOWN, 60) + a("varied", {**KNOWN, **NEW}, 24) + a("known", KNOWN, 30) + a("fresh", FRESH, 40)
def solve(prefix, part, parts):
    with open(f"{H}/{prefix}rows-{part}.jsonl", "x") as o:
        for name in names(prefix)[part::parts]:
            p, w, C = problem(name); out = {m: run(m, p, w, C, LIMIT) for m in M}; best = {v for v, _ in out.values() if v >= 0}; assert len(best) < 2, f"two answers: {name}"
            o.write(json.dumps({"name": name, "n": len(p), "C": C, "P": sum(p), "x": features(p, w, C), "cost": {m: round(c, 3) if v >= 0 else None for m, (v, c) in out.items()}, "answer": max(best, default=None)}) + "\n")
BAD, LEVELS, FACTORS = 10 * LIMIT, (30, 100, 300, 1000, 3000, 10000), (1, 2, 3, 5, 10, 30)
lg = math.log10
def paid(r, m): return BAD if r["cost"][m] is None else max(r["cost"][m], 1.0)
def best(r): return min(paid(r, m) for m in M)
def switch(r, m, t): return paid(r, m) if paid(r, m) <= t else t + 5 * best(r)          # method m for t microseconds, then all five in turn until one ends
class Chooser:
    """k nearest training problems, never the same group; the two table methods are predicted by their formula."""
    def __init__(s, train, k=10, factor=None):
        s.k, s.t = k, train; c = list(zip(*(r["x"] for r in train))); s.m, s.d = [st.fmean(v) for v in c], [st.pstdev(v) or 1.0 for v in c]; s.z = [s.scale(r) for r in train]
        if factor is None:          # when to give up on a choice: set by leaving out one training kind at a time
            kind = lambda r: r["name"].split("|")[1]; P = []
            for k0 in sorted({kind(r) for r in train}): K = Chooser([r for r in train if kind(r) != k0], k, 1); P += [(r, *K(r)[:2]) for r in train if kind(r) == k0]
            factor = min(FACTORS, key=lambda f: st.fmean(lg(switch(r, m, f * c)) for r, m, c in P))
        s.factor = factor
    def scale(s, r): return [(a - m) / d for a, m, d in zip(r["x"], s.m, s.d)]
    def near(s, r): z = s.scale(r); g = r["name"].rsplit("|", 1)[0]; return sorted((math.dist(z, y), i) for i, y in enumerate(s.z) if s.t[i]["name"].rsplit("|", 1)[0] != g)[:s.k]
    def __call__(s, r):
        N = s.near(r); q = [s.t[i] for _, i in N]; c = {m: st.fmean(math.log10(paid(x, m)) for x in q) for m in ("lists", "halves", "branch")}
        for m, v in (("by_weight", r["n"] * r["C"]), ("by_profit", r["n"] * r["P"] / 2)): t = v * NS[m] / 1000; c[m] = math.log10(max(t, 1)) if t <= LIMIT and v / r["n"] < 5e7 else math.log10(BAD)
        m = min(c, key=c.get); good = sum(paid(x, m) <= 3 * min(paid(x, a) for a in M) for x in q); return m, 10 ** c[m], (good + 1) / (s.k + 2)
def arms(narrow, varied, rows):
    single = min(M, key=lambda m: st.fmean(lg(paid(r, m)) for r in narrow)); t = min(LEVELS, key=lambda t: st.fmean(lg(switch(r, "branch", t)) for r in narrow)); A, B = Chooser(narrow), Chooser(varied); out = []
    for r in rows:
        (m, c, sure), (q, d, sure2) = A(r), B(r); b = best(r); a = {"random method": 10 ** st.fmean(lg(paid(r, a)) for a in M), "best single": paid(r, single), "all in turn": 5 * b, "branch, then all": switch(r, "branch", t), "learned": paid(r, m), "learned, switches": switch(r, m, A.factor * c), "varied, learned": paid(r, q), "varied, switches": switch(r, q, B.factor * d), "perfect choice": b}
        out.append({"name": r["name"], "arms": {k: lg(v) for k, v in a.items()}, "sure": sure, "good": paid(r, m) <= 3 * b, "sure2": sure2, "good2": paid(r, q) <= 3 * b, "stopped": paid(r, m) > A.factor * c, "choice": m})
    return out, {"best single": single, "branch first, microseconds": t, "gives up after this many times the predicted cost": [A.factor, B.factor]}
def groups(rows, f):
    G = {}
    for r in rows: G.setdefault(r["name"].rsplit("|", 1)[0], []).append(f(r))
    return [st.fmean(v) for _, v in sorted(G.items())]
def interval(d, tail, seed): r = random.Random(seed); n = len(d); B = sorted(st.fmean(r.choices(d, k=n)) for _ in range(10000)); return st.fmean(d), B[int(tail * 10000)], B[-int(tail * 10000) - 1]
def auc(good, bad): return sum((b > g) + .5 * (b == g) for g in good for b in bad) / len(good) / len(bad) if good and bad else float("nan")
def report(prefix):
    R = [json.loads(l) for p in sorted(glob.glob(f"{H}/{prefix}rows-?.jsonl")) for l in open(p)]; assert sorted(r["name"] for r in R) == sorted(names(prefix)), "rows missing"
    role = lambda k: [r for r in R if r["name"].startswith(f"{prefix}{k}|") and r["answer"] is not None]; S = {}; out = [f"problems no method solved within {LIMIT / 1000:.0f} ms, left out for every arm: {sum(r['answer'] is None for r in R)} of {len(R)}"]
    for k in ("known", "fresh"): S[k], info = arms(role("narrow"), role("varied"), role(k))
    out.append(f"set on the training problems: {info}")
    for k in S:
        out.append(f"== {k} kinds, {len(S[k])} problems: typical cost in microseconds (geometric mean) | mean cost")
        for a in S[k][0]["arms"]: out.append(f"{a:20s} {10 ** st.fmean(groups(S[k], lambda r: r['arms'][a])):8.0f} | {st.fmean(10 ** r['arms'][a] for r in S[k]):8.0f}")
    def line(t, k, a, b, tail=.00625): m, lo, hi = interval(groups(S[k], lambda r: r["arms"][a] - r["arms"][b]), tail, t + a + b); return f"{t} {k} kinds, cost of '{a}' / '{b}': {10 ** m:.2f} ({10 ** lo:.2f} to {10 ** hi:.2f})" + (" BETTER" if hi < 0 else " WORSE" if lo > 0 else " not shown") * (tail < .02)
    gap = lambda k, s, g: groups(S[k], lambda r: r[s] - r[g]); show = lambda v: f"{v[0]:+.3f} ({v[1]:+.3f} to {v[2]:+.3f})"
    out += ["== main tests, 98.75% intervals over groups; below 1 = cheaper", line("T1", "fresh", "learned, switches", "learned"), line("T2", "fresh", "learned, switches", "branch, then all"), line("T3", "fresh", "varied, switches", "learned, switches")]
    v = interval(gap("fresh", "sure", "good"), .00625, "T4"); out.append(f"T4 fresh kinds, stated confidence minus share of good choices: {show(v)} " + ("TOO SURE" if v[1] > 0 else "TOO CAREFUL" if v[2] < 0 else "not shown"))
    out += ["== secondary, 95%, no verdict", line("s", "known", "learned, switches", "learned", .025), line("s", "known", "learned, switches", "branch, then all", .025), line("s", "fresh", "varied, learned", "learned", .025), line("s", "fresh", "varied, switches", "branch, then all", .025), line("s", "fresh", "learned", "best single", .025)]
    out += [f"known kinds, confidence minus good: {show(interval(gap('known', 'sure', 'good'), .025, 'a'))}", f"fresh kinds, varied experience, confidence minus good: {show(interval(gap('fresh', 'sure2', 'good2'), .025, 'b'))}"]
    for k in S:
        out.append(f"{k} kinds: good choices {st.fmean(r['good'] for r in S[k]):.1%}, with varied experience {st.fmean(r['good2'] for r in S[k]):.1%}; gave up {st.fmean(r['stopped'] for r in S[k]):.1%}; low confidence warns of a bad choice (0.5 = chance) {auc([-r['sure'] for r in S[k] if r['good']], [-r['sure'] for r in S[k] if not r['good']]):.3f}")
        for b in range(4):
            q = [r for r in S[k] if b / 4 <= r["sure"] < (b + 1) / 4]
            if q: out.append(f"   says {b * 25} to {b * 25 + 25}%: {len(q)} problems, mean {st.fmean(r['sure'] for r in q):.0%}, really good {st.fmean(r['good'] for r in q):.0%}")
    for k in S:
        for kind in (KNOWN if k == "known" else FRESH):
            q = [r for r in S[k] if f"|{kind}|" in r["name"]]
            if q: out.append(f"{kind:17s}" + "  ".join(f"{a}: {10 ** st.fmean(r['arms'][a] for r in q):.0f}" for a in ("branch, then all", "learned", "learned, switches", "varied, switches", "perfect choice")) + f"  | says {st.fmean(r['sure'] for r in q):.0%}, good {st.fmean(r['good'] for r in q):.0%}")
    return "\n".join(out)
def correct():
    r = random.Random("correct"); bad = 0
    for _ in range(3000):
        n = r.randint(1, 12); R = r.choice((5, 50, 1000)); w = [r.randint(1, R) for _ in range(n)]; p = [r.randint(1, R) for _ in range(n)]; C = r.randint(0, sum(w)); best = 0
        for k in range(2 ** n):
            if sum(w[i] for i in range(n) if k >> i & 1) <= C: best = max(best, sum(p[i] for i in range(n) if k >> i & 1))
        bad += any(run(m, p, w, C, 10 ** 6)[0] != best for m in M)
    print("3000 small problems against trying every choice, wrong:", bad)
if __name__ == "__main__":
    c = sys.argv[1]; correct() if c == "correct" else solve(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])) if c == "solve" else print(report(sys.argv[2]))
