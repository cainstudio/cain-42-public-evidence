"""hyper.py make KIND | tune | exam | report   (see PLAN.md)"""
import json, math, os, random, sys, time
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../lifelong"); import life as L
D = 2048; LEV = 21; MASK = (1 << D) - 1
def make(kind): L.SETS["paradigm"] = (5000, 120); old, L.H = L.H, H; sys.path.insert(0, old + "/../compact"); L.make("paradigm", kind)
def exam_set(): return [[json.loads(l) for l in open(f"{H}/paradigm-{k}.jsonl")] for k in range(4)]
class Hyper:
    """vectors of signs are kept as numbers of D bits; multiplying signs = exclusive or"""
    def __init__(s, T):
        r = random.Random("hyper"); s.key = [r.getrandbits(D) for _ in range(7)]; a = r.getrandbits(D); order = list(range(D)); r.shuffle(order); s.level = [a]
        for l in range(1, LEV):
            for b in order[(l - 1) * D // 2 // (LEV - 1):l * D // 2 // (LEV - 1)]: a ^= 1 << b
            s.level.append(a)
        X = [d["x"] for d in T[0]]; s.lo = [0.0] * 7; s.hi = [1.0, 1.0, 1.0, 1.0, 1.0, 2.0, 5.0]        # fixed ranges, nothing read from data
        s.mem = [[0.0] * D for _ in range(4)]
    def code(s, x):
        c = [0] * D
        for j in range(7):
            v = s.key[j] ^ s.level[min(LEV - 1, max(0, round((x[j] - s.lo[j]) / (s.hi[j] - s.lo[j]) * (LEV - 1))))]
            for i, ch in enumerate(bin(v | 1 << D)[3:]): c[i] += 1 if ch == "1" else -1
        return [1 if q > 0 else -1 for q in c]
    def match(s, c): return [sum(a * b for a, b in zip(m, c)) for m in s.mem]
    def add(s, k, c, w): s.mem[k] = [a + w * b for a, b in zip(s.mem[k], c)]
    def learn(s, d, c):
        m = sum(d["e"]) / 4
        for k in range(4): s.add(k, c, m - d["e"][k])
    def pick(s, c): q = s.match(c); return max(range(4), key=q.__getitem__)
def poly(x): z = [1.0] + x; return [z[i] * z[j] for i in range(8) for j in range(i, 8)]
class Sums:
    def __init__(s): s.A = [[0.0] * 36 for _ in range(36)]; s.b = [[0.0] * 36 for _ in range(4)]
    def learn(s, d):
        p = poly(d["x"]); m = sum(d["e"]) / 4
        for i in range(36): s.A[i] = [a + p[i] * q for a, q in zip(s.A[i], p)]
        for k in range(4): s.b[k] = [a + (d["e"][k] - m) * q for a, q in zip(s.b[k], p)]
    def fit(s, ridge):
        n = 36; M = [r[:] + [s.b[k][i] for k in range(4)] for i, r in enumerate(s.A)]
        for i in range(n): M[i][i] += ridge
        for i in range(n):
            k = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[k] = M[k], M[i]; v = M[i][i]; M[i] = [q / v for q in M[i]]
            for r in range(n):
                if r != i and M[r][i]: f = M[r][i]; M[r] = [a - f * b for a, b in zip(M[r], M[i])]
        s.w = [[M[i][n + k] for i in range(n)] for k in range(4)]
    def pick(s, d): p = poly(d["x"]); q = [sum(a * b for a, b in zip(w, p)) for w in s.w]; return min(range(4), key=q.__getitem__)
def sums(T):
    S = Sums(); [S.learn(d) for w in T for d in w]; return S
def av(M): return sum(sum(k) / len(k) for k in M) / 4
def tune():
    S, E = sums(L.load("train")), L.load("dev"); r = {}
    for g in (0.001, 0.1, 10): S.fit(g); r[g] = av(L.tab(E, S.pick))
    json.dump({"ridge": min(r, key=r.get), "development loss": r}, open(H + "/CHOSEN.json", "w")); print(r)
def exam():
    T, E = L.load("train"), exam_set(); out, sec = {}, {}; K = {}
    def note(name, t, pick): K[name] = pick; sec[name] = round(time.time() - t, 2); out[name] = L.tab(E, pick)
    t = time.time(); h = Hyper(T); code = [[h.code(d["x"]) for d in w] for w in T]; ex = {id(d): h.code(d["x"]) for w in E for d in w}; [h.learn(d, c) for w, q in zip(T, code) for d, c in zip(w, q)]; note("hyperdimensional", t, lambda d: h.pick(ex[id(d)]))
    t = time.time(); r = random.Random("passes")
    for w, q in zip(T, code):
        for _ in range(5):
            for i in r.sample(range(len(w)), len(w)):
                k = h.pick(q[i]); g = min(range(4), key=w[i]["e"].__getitem__)
                if k != g: z = 5 * (w[i]["e"][k] - w[i]["e"][g]); h.add(g, q[i], z); h.add(k, q[i], -z)
    note("hyperdimensional, corrected", t, lambda d: h.pick(ex[id(d)]))
    t = time.time(); S = sums(T); S.fit(json.load(open(H + "/CHOSEN.json"))["ridge"]); note("running sums", t, S.pick)
    A = [d for w in T for d in w]; sd = [max(1e-9, math.sqrt(sum((d["x"][j] - sum(q["x"][j] for q in A) / len(A)) ** 2 for d in A) / len(A))) for j in range(7)]
    def near(d): N = sorted(A, key=lambda q: sum(((a - b) / s) ** 2 for a, b, s in zip(q["x"], d["x"], sd)))[:5]; return min(range(4), key=lambda j: sum(q["e"][j] for q in N))
    t = time.time(); note("five nearest", t, near)
    t = time.time(); L.course(T, (0, 1, 2, 3), "keep 10", "paradigm", lambda s, p: s == 3 and note("keep 10", t, p))
    j = min(range(4), key=lambda j: sum(d["e"][j] for d in A)); note("one fixed rule", time.time(), lambda d: j)
    with open(H + "/rows.json", "x") as f: json.dump({"loss": out, "seconds": sec}, f)
def report():
    R = json.load(open(H + "/rows.json")); O = R["loss"]; rnd = random.Random(41); n = 120; print(f"{'LOSS above the best of four rules':32s}{'all':>7s}" + "".join(f"{k:>14s}" for k in L.KIND))
    for a, M in O.items(): print(f"{a:32s}{av(M):7.3f}" + "".join(f"{sum(k) / n:14.3f}" for k in M))
    def ci(name, a, b):
        X = [[p - q for p, q in zip(u, v)] for u, v in zip(O[a], O[b])]; z = sorted(av([rnd.choices(k, k=n) for k in X]) for _ in range(5000)); lo, hi = z[62], z[-63]; print(f"{name:52s}{av(X):+.3f} ({lo:+.3f} to {hi:+.3f}) {'below 0' if hi < 0 else 'above 0' if lo > 0 else 'not shown'}")
    print("\nPLANNED"); ci("P1 hyperdimensional - one fixed rule", "hyperdimensional", "one fixed rule"); ci("P2 hyperdimensional - running sums", "hyperdimensional", "running sums")
    print("\nDESCRIBED ONLY"); [ci(f"{a} - running sums", a, "running sums") for a in ("hyperdimensional, corrected", "five nearest", "keep 10")]
if __name__ == "__main__": c, *a = sys.argv[1:]; make(int(a[0])) if c == "make" else {"tune": tune, "exam": exam, "report": report}[c]()
