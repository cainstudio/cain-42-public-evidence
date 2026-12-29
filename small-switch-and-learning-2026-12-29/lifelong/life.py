"""life.py make SET [KIND] | tune | exam PART PARTS | report   (see PLAN.md)"""
import itertools, json, math, os, random, sys
H = os.path.dirname(os.path.abspath(__file__)); KIND = ("triangle", "two humps", "tiny items", "near a third"); SETS = {"train": (1000, 150), "dev": (2000, 50), "exam": (3000, 120)}; Q = 12
def make(name, kind):
    sys.path.insert(0, H + "/../compact"); import compact as K
    a, n = SETS[name]
    with open(f"{H}/{name}-{kind}.jsonl", "x") as out:
        for s in range(a, a + n):
            f = K.away(random.Random(f"lifelong {kind} {s}"), kind); S = [[f() for _ in range(250)] for _ in range(20)]; least = -(-sum(map(sum, S)) // 100); e = []
            for k in range(4): N = K.BIN(); e.append(round(100 * (sum(K.C.pack(N, K.ROW(*b), 250, k) for b in S) / least - 1), 4))
            m, sd, *sh, dif, com = K.features(S[0], [0] * 100)[:7]; out.write(json.dumps(dict(kind=kind, seed=s, x=[m / 50, sd / 25, *sh, dif / 50, com * 5], e=e)) + "\n")
def load(name): return [[json.loads(l) for l in open(f"{H}/{name}-{k}.jsonl")] for k in range(4)]
class Net:
    def __init__(s, seed): r = random.Random(f"net {seed}"); s.A = [[r.gauss(0, .5) for _ in range(8)] for _ in range(Q)]; s.B = [[r.gauss(0, .1) for _ in range(Q + 1)] for _ in range(4)]; s.hold = None
    def out(s, x):
        x = x + [1.0]; z = [math.tanh(sum(a * b for a, b in zip(r, x))) for r in s.A] + [1.0]; return x, z, [sum(a * b for a, b in zip(r, z)) for r in s.B]
    def step(s, d, lr=0.03):
        x, z, y = s.out(d["x"]); m = sum(d["e"]) / 4; g = [max(-1, min(1, q - (e - m) / 10)) for q, e in zip(y, d["e"])]
        back = [sum(g[i] * s.B[i][j] for i in range(4)) * (1 - z[j] ** 2) for j in range(Q)]
        for M, G, V in ((s.B, g, z), (s.A, back, x)):
            for r, a in zip(M, G):
                if a: c = lr * a; r[:] = [p - c * v for p, v in zip(r, V)]
        if s.hold:
            lam, terms = s.hold
            for M, T in zip((s.A, s.B), terms):
                for r, (imp, mean) in zip(M, T): r[:] = [p - min(.5, lr * lam * i) * (p - o) for p, i, o in zip(r, imp, mean)]
    def important(s, D):
        FA = [[0.0] * 8 for _ in range(Q)]; FB = [[0.0] * (Q + 1) for _ in range(4)]
        for d in D:
            x, z, _ = s.out(d["x"])
            for i in range(4):
                for j in range(Q + 1): FB[i][j] += z[j] ** 2 / len(D)
            for j in range(Q):
                w = sum(s.B[i][j] ** 2 for i in range(4)) * (1 - z[j] ** 2) ** 2
                for k in range(8): FA[j][k] += w * x[k] ** 2 / len(D)
        return FA, FB
    def pick(s, d): y = s.out(d["x"])[2]; return min(range(4), key=y.__getitem__)
def loss(d, k): return d["e"][k] - min(d["e"])
def tab(E, pick): return [[loss(d, pick(d)) for d in K] for K in E]
STEPS = 3000
def course(T, order, arm, seed, look, lam=1.0):
    """teaches the worlds in this order; look(stage, pick) is called after each world"""
    net = Net(seed); r = random.Random(f"course {seed} {arm}"); kept = []; own = {}; imp = None
    for stage, k in enumerate(order):
        D = T[k]
        if arm == "own net":
            net = Net(f"{seed} {k}"); 
        if arm == "all at once": D = [d for K in T for d in K] if stage == 0 else []
        if not (arm == "only first" and stage) and D:
            for i in range(STEPS * (4 if arm in ("all at once", "only first") else 1)): net.step(r.choice(kept) if arm == "keep 10" and kept and i % 2 else r.choice(D))
        if arm == "keep 10": kept += r.sample(D, 10)
        if arm == "hold on":
            F = net.important(D); imp = F if imp is None else tuple([[a + b for a, b in zip(p, q)] for p, q in zip(P, G)] for P, G in zip(imp, F))
            net.hold = (lam, [[(i, m[:]) for i, m in zip(I, M)] for I, M in zip(imp, (net.A, net.B))])
        if arm == "own net":
            own[k] = (net, [sum(d["x"][j] for d in D) / len(D) for j in range(7)]); pick = lambda d: min(own.values(), key=lambda v: sum((a - b) ** 2 for a, b in zip(v[1], d["x"])))[0].pick(d)
        else: pick = net.pick
        look(stage, pick)
def tune():
    T, E = load("train"), load("dev"); S = {}
    for lam in (0.03, 0.3, 3, 30):
        tot = []
        for o in ((0, 1, 2, 3), (3, 2, 1, 0), (1, 3, 0, 2)): course(T, o, "hold on", f"tune {o}", lambda s, p: s == 3 and tot.append(sum(sum(v) / len(v) for v in tab(E, p)) / 4), lam)
        S[lam] = sum(tot) / len(tot)
    json.dump({"hold strength": min(S, key=S.get), "development loss": S}, open(H + "/CHOSEN.json", "w")); print(S)
ARMS = ("plain", "keep 10", "hold on", "own net", "all at once", "only first")
def exam(part, parts):
    T, E = load("train"), load("exam"); lam = json.load(open(H + "/CHOSEN.json"))["hold strength"]
    with open(f"{H}/exam-rows-{part}.jsonl", "x") as f:
        for n, o in enumerate(itertools.permutations(range(4))):
            if n % parts != part: continue
            for arm in ARMS: course(T, o, arm, n, lambda s, p: f.write(json.dumps(dict(order=o, arm=arm, stage=s, loss=[[round(v, 4) for v in k] for k in tab(E, p)])) + "\n"), lam)
def report():
    T, E = load("train"), load("exam"); R = [json.loads(l) for p in range(3) for l in open(f"{H}/exam-rows-{p}.jsonl")]; assert len(R) == 24 * 6 * 4; rnd = random.Random(37); n = len(E[0])
    best = lambda W: min(range(4), key=lambda j: sum(d["e"][j] for w in W for d in T[w])); fixed = tab(E, lambda d: best(range(4)))
    def mean(L): return [[sum(l[k][i] for l in L if l[k]) / max(1, sum(bool(l[k]) for l in L)) for i in range(n)] for k in range(4)]
    end = {a: mean([r["loss"] for r in R if r["arm"] == a and r["stage"] == 3]) for a in ARMS}; av = lambda M: sum(sum(k) / n for k in M) / 4
    print(f"LOSS AT THE END (points above the best of four rules)\n{'arm':26s}{'all':>7s}" + "".join(f"{k:>14s}" for k in KIND))
    for a, M in [*end.items(), (f"one fixed rule ({best(range(4))})", fixed)]: print(f"{a:26s}{av(M):7.3f}" + "".join(f"{sum(k) / n:14.3f}" for k in M))
    def ci(name, D):
        z = []
        for _ in range(5000): z.append(sum(sum(rnd.choices(k, k=n)) / n for k in D) / 4)
        z.sort(); print(f"{name:58s}{av(D):+.3f} ({z[41]:+.3f} to {z[-42]:+.3f}) {'below 0' if z[-42] < 0 else 'above 0' if z[41] > 0 else 'not shown'}")
    sub = lambda A, B: [[a - b for a, b in zip(p, q)] for p, q in zip(A, B)]
    def forget(a):
        G = {(tuple(r["order"]), r["stage"]): r["loss"] for r in R if r["arm"] == a}; L = []
        for (o, s), l in G.items():
            if s < 3: k = o[s]; x = [[], [], [], []]; x[k] = [p - q for p, q in zip(G[o, 3][k], l[k])]; L.append(x)
        return mean(L)
    print("\nPLANNED TESTS"); ci("F1 forgetting of plain, earlier worlds", forget("plain")); ci("F2 keep 10 - plain", sub(end["keep 10"], end["plain"])); ci("F3 keep 10 - one fixed rule", sub(end["keep 10"], fixed))
    print("\nDESCRIBED ONLY"); [ci(f"forgetting of {a}", forget(a)) for a in ("keep 10", "hold on", "own net")]; ci("hold on - plain", sub(end["hold on"], end["plain"])); ci("own net - keep 10", sub(end["own net"], end["keep 10"])); ci("keep 10 - all at once", sub(end["keep 10"], end["all at once"]))
    L = []
    for r in R:
        if r["arm"] == "keep 10" and r["stage"] == 2: k = r["order"][3]; j = best(r["order"][:3]); x = [[], [], [], []]; x[k] = [p - loss(d, j) for p, d in zip(r["loss"][k], E[k])]; L.append(x)
    ci("untaught world: keep 10 - fixed rule of the first three", mean(L))
if __name__ == "__main__":
    c, *a = sys.argv[1:]; make(a[0], int(a[1])) if c == "make" else exam(int(a[0]), int(a[1])) if c == "exam" else {"tune": tune, "report": report}[c]()
