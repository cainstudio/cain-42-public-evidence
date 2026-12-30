"""dynamics.py pilot | exam PART PARTS | report   (see PLAN.md). Pure Python; no libraries."""
import glob, itertools, json, math, os, random, statistics as st, sys
H = os.path.dirname(os.path.abspath(__file__)); u = lambda r, a, b: r.uniform(a, b)
# family: (inside the library of the program?, maker of right hand side, ranges of start values, time between two observations)
def logistic(r): a, k = u(r, .5, 2), u(r, 1, 3); return lambda s: (a * s[0] * (1 - s[0] / k),)
def spring(r): w, c = u(r, .5, 3), u(r, .05, .5); return lambda s: (s[1], -w * s[0] - c * s[1])
def lotka(r): a, b, c, d = u(r, .6, 1.4), u(r, .6, 1.4), u(r, .6, 1.4), u(r, .6, 1.4); return lambda s: (a * s[0] - b * s[0] * s[1], c * s[0] * s[1] - d * s[1])
def compete(r): a, b, c, d = u(r, .5, 1.5), u(r, .5, 1.5), u(r, .3, 1.5), u(r, .3, 1.5); return lambda s: (a * s[0] * (1 - s[0] - c * s[1]), b * s[1] * (1 - s[1] - d * s[0]))
def sir(r): b, g = u(r, 1, 3), u(r, .2, .8); return lambda s: (-b * s[0] * s[1], b * s[0] * s[1] - g * s[1])
def lorenz(r): p, b = u(r, 20, 35), u(r, 2, 3); return lambda s: (10 * (s[1] - s[0]), s[0] * (p - s[2]) - s[1], s[0] * s[1] - b * s[2])
def rossler(r): a, c = u(r, .1, .25), u(r, 4, 7); return lambda s: (-s[1] - s[2], s[0] + a * s[1], .2 + s[2] * (s[0] - c))
def enzyme(r): a, b, c = u(r, .5, 2), u(r, .2, 1), u(r, .3, 1.5); return lambda s: (-a * s[0] * (1 - s[1]) + b * s[1], a * s[0] * (1 - s[1]) - (b + c) * s[1])
def vdp(r): m = u(r, .5, 2.5); return lambda s: (s[1], m * (1 - s[0] ** 2) * s[1] - s[0])
def nerve(r): i, e = u(r, 0, 1), u(r, .06, .2); return lambda s: (s[0] - s[0] ** 3 / 3 - s[1] + i, e * (s[0] + .7 - .8 * s[1]))
def pendulum(r): w, c = u(r, .8, 3), u(r, .02, .3); return lambda s: (s[1], -w * math.sin(s[0]) - c * s[1])
def holling(r): a, h, d = u(r, 1.5, 3), u(r, .4, 1), u(r, .3, .7); return lambda s: (s[0] * (1 - s[0] / 3) - a * s[0] * s[1] / (1 + h * a * s[0]), a * s[0] * s[1] / (1 + h * a * s[0]) - d * s[1])
def toggle(r): a, b = u(r, 1.5, 4), u(r, 1.5, 4); return lambda s: (a / (1 + s[1] ** 2) - s[0], b / (1 + s[0] ** 2) - s[1])
def brussel(r): a, b = u(r, .8, 1.2), u(r, 1.5, 3); return lambda s: (a + s[0] ** 2 * s[1] - (b + 1) * s[0], b * s[0] - s[0] ** 2 * s[1])
P = (.2, 1.5); F = {"logistic": (1, logistic, [(.1, 1)], .1), "spring": (1, spring, [(-1, 1)] * 2, .1), "lotka": (1, lotka, [P, P], .1), "compete": (1, compete, [P, P], .1), "sir": (1, sir, [(.5, 1), (.01, .3)], .1), "lorenz": (1, lorenz, [(-10, 10), (-10, 10), (10, 30)], .02), "rossler": (1, rossler, [(-5, 5), (-5, 5), (0, 1)], .1), "enzyme": (1, enzyme, [P, (0, .5)], .1),
 "vdp": (0, vdp, [(-2, 2)] * 2, .1), "nerve": (0, nerve, [(-2, 2), (-1, 1)], .2), "pendulum": (0, pendulum, [(-2, 2), (-1, 1)], .1), "holling": (0, holling, [P, P], .1), "toggle": (0, toggle, [(.1, 3)] * 2, .1), "brussel": (0, brussel, [P, P], .1)}
STEPS, SUB, NOISE, CAP, BOOT = 50, 10, .01, 3., 11
def walk(f, s, dt, n, sub=SUB):
    out = [tuple(s)]; h = dt / sub
    for _ in range(n):
        for _ in range(sub):
            try:
                a = f(s); b = f([x + h / 2 * y for x, y in zip(s, a)]); c = f([x + h / 2 * y for x, y in zip(s, b)]); d = f([x + h * y for x, y in zip(s, c)]); s = [x + h / 6 * (p + 2 * q + 2 * v + w) for x, p, q, v, w in zip(s, a, b, c, d)]
            except OverflowError: s = [math.inf] * len(s)
            if not all(abs(x) < 1e6 for x in s): return out + [None] * (n + 1 - len(out))
        out.append(tuple(s))
    return out
def terms(d): return [()] + [c for k in (1, 2) for c in itertools.combinations_with_replacement(range(d), k)]
def value(t, s): return [math.prod(s[i] for i in c) for c in t]
def solve(A, b):
    n = len(b); M = [r[:] + [v] for r, v in zip(A, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda j: abs(M[j][i])); M[i], M[p] = M[p], M[i]
        for j in range(i + 1, n):
            q = M[j][i] / M[i][i]; M[j] = [x - q * y for x, y in zip(M[j], M[i])]
    x = [0.] * n
    for i in reversed(range(n)): x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x
def lsq(X, y, keep):
    A = [[sum(r[i] * r[j] for r in X) + (1e-8 * len(X) if i == j else 0) for j in keep] for i in keep]; return solve(A, [sum(r[i] * v for r, v in zip(X, y)) for i in keep])
def find(rows, t, d, cut):
    """equations: change over a window = integral of the terms; small terms are dropped again and again"""
    out = []; X = [r[0] for r in rows]; size = [math.sqrt(sum(r[i] ** 2 for r in X) / len(X)) + 1e-12 for i in range(len(t))]; Z = [[v / s for v, s in zip(r, size)] for r in X]
    for k in range(d):
        y = [r[1][k] for r in rows]; keep = list(range(len(t))); w = lsq(Z, y, keep)
        for _ in range(6):
            big = max(map(abs, w)); new = [i for i, v in zip(keep, w) if abs(v) >= cut * big]
            if new == keep: break
            keep = new; w = lsq(Z, y, keep)
        c = [0.] * len(t); [c.__setitem__(i, v / size[i]) for i, v in zip(keep, w)]; out.append(c)
    return out
def model(c, t): return lambda s: [sum(a * b for a, b in zip(q, v)) for v in [value(t, s)] for q in c]
def system(name, k):
    lib, make, box, dt = F[name]; r = random.Random(f"dynamics/{name}/{k}"); f = make(r); d = len(box); start = lambda wide: [(a + b) / 2 + (1 if wide == 1 else r.choice([-1, 1])) * (b - a) / 2 * (u(r, -1, 1) if wide == 1 else u(r, 1.3, 2)) for a, b in box]
    true = [walk(f, start(1), dt, 80) for _ in range(4)]; sd = [st.pstdev([s[i] for w in true for s in w]) + 1e-9 for i in range(d)]; seen = [[tuple(x + r.gauss(0, NOISE * q) for x, q in zip(s, sd)) for s in w] for w in true]; t = terms(d)
    def rows(W, span):
        out = []
        for w in W:
            V = [value(t, s) for s in w]
            for i in range(len(w) - span): out.append(([dt * (sum(V[j][q] for j in range(i, i + span + 1)) - (V[i][q] + V[i + span][q]) / 2) for q in range(len(t))], [w[i + span][q] - w[i][q] for q in range(d)]))
        return out
    def fit(W, cut): return model(find(rows(W, 4), t, d, cut), t)
    def err(pred, truth): return min(CAP, st.mean(CAP if p is None else min(CAP, math.sqrt(st.mean(((a - b) / q) ** 2 for a, b, q in zip(p, w, sd)))) for p, w in zip(pred[1:], truth[1:])))
    cuts = (0., .02, .05, .1); best = min(cuts, key=lambda c: sum(err(walk(g, w[0], dt, 80, 2), w) for i, w in enumerate(seen) for g in [fit(seen[:i] + seen[i + 1:], c)])); g = fit(seen, best); full = fit(seen, 0.)
    many = [fit([r.choice(seen) for _ in seen], best) for _ in range(BOOT)]; lin = [i for i, c in enumerate(t) if len(c) < 2]; R = rows(seen, 4); L = []
    for q in range(d): w = lsq([x[0] for x in R], [x[1][q] for x in R], lin); c = [0.] * len(t); [c.__setitem__(i, v) for i, v in zip(lin, w)]; L.append(c)
    line = model(L, t); pairs = [(w[i], w[i + 1]) for w in seen for i in range(80)]
    def near(s, n):
        out = [tuple(s)]
        for _ in range(n):
            s = out[-1]; m = sorted(pairs, key=lambda p: sum(((a - b) / q) ** 2 for a, b, q in zip(p[0], s, sd)))[:3]; out.append(tuple(x + st.mean(b[i] - a[i] for a, b in m) for i, x in enumerate(s)))
        return out
    out = []
    for kind in (1, 1, 1, 2, 2, 2):
        while True:
            s = start(kind); s = [abs(x) for x in s] if min(a for a, _ in box) >= 0 else s; w = walk(f, s, dt, STEPS)
            if None not in w: break
        o = [x + r.gauss(0, NOISE * q) for x, q in zip(s, sd)]; p = walk(g, o, dt, STEPS, 2); E = [walk(m, o, dt, STEPS, 2) for m in many]
        out.append({"new": kind == 2, "found": err(p, w), "all terms": err(walk(full, o, dt, STEPS, 2), w), "linear": err(walk(line, o, dt, STEPS, 2), w), "similar past": err(near(o, STEPS), w), "stays as it is": err([o] * (STEPS + 1), w), "doubt": st.mean(CAP if None in e or None in p else err(e, p) for e in E)})
    return {"system": name, "draw": k, "inside": bool(lib), "cut": best, "tests": out}
A = ("found", "all terms", "linear", "similar past", "stays as it is")
def boot(D, r, g=lambda v: st.mean(v)):
    K = sorted(D); B = sorted(g([x for f in r.choices(K, k=len(K)) for x in D[f]]) for _ in range(4000)); return g([x for f in K for x in D[f]]), B[33], B[-34]
def auc(v): a = [d for d, bad in v if bad]; b = [d for d, bad in v if not bad]; return .5 if not a or not b else sum((x > y) + .5 * (x == y) for x in a for y in b) / len(a) / len(b)
def report(R):
    print(len(R), "systems of", len({x["system"] for x in R}), "kinds; mean error (1 = as large as the usual variation, limit 3)"); T = [(x, t) for x in R for t in x["tests"]]
    for lib in (True, False):
        for new in (False, True): S = [t for x, t in T if x["inside"] == lib and t["new"] == new]; print(f"  right form {'possible' if lib else 'not possible':13s} {'unusual start' if new else 'usual start':14s}", "  ".join(f"{a} {st.mean(t[a] for t in S):.3f}" for a in A))
    r = random.Random(50)
    for n, new, s in (("Y1 usual start: found equations - similar past", False, -1), ("Y2 unusual start: found equations - similar past", True, -1)):
        D = {}; [D.setdefault(x["system"], []).append(t["found"] - t["similar past"]) for x, t in T if t["new"] == new]; m, lo, hi = boot(D, r); print(f"{n:62s} {m:+.3f} ({lo:+.3f} to {hi:+.3f})", "yes" if hi < 0 else "not shown")
    D = {}; [D.setdefault(x["system"], []).append((t["doubt"], t["found"] > .5)) for x, t in T]; m, lo, hi = boot(D, r, auc); print(f"{'Y3 doubt warns of a bad prediction (0.5 = chance, 1 = always)':62s} {m:.3f} ({lo:.3f} to {hi:.3f})", "yes" if lo > .5 else "not shown", "; bad predictions", sum(b for v in D.values() for _, b in v), "of", len(T))
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "report": report([json.loads(l) for p in sorted(glob.glob(H + "/rows-*.jsonl")) for l in open(p)])
    elif c == "look": report([json.loads(l) for p in sorted(glob.glob(H + "/pilot-*.jsonl")) for l in open(p)])
    else:
        p, q = map(int, sys.argv[2:]); J = [(n, k) for k in (range(1000, 1002) if c == "pilot" else range(10)) for n in F][p::q]
        with open(f"{H}/{'pilot' if c == 'pilot' else 'rows'}-{p}.jsonl", "w" if c == "pilot" else "x") as o:
            for n, k in J: o.write(json.dumps(system(n, k)) + "\n"); o.flush()
