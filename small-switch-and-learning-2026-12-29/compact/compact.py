"""python3 -I compact.py search | exam PART PARTS | report | check"""
import ctypes, json, math, random, subprocess, sys, tempfile, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
sys.dont_write_bytecode = True; H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent / "closed_loop")); import loop as L
_d = tempfile.mkdtemp(); subprocess.run(["gcc", "-O2", "-shared", "-fPIC", "-o", _d + "/p.so", str(H / "pack.c")], check=True); C = ctypes.CDLL(_d + "/p.so"); ROW = ctypes.c_int * 250; BIN = ctypes.c_int * 101
NAMES = ("mean", "spread", "share over 50", "share over 33", "share up to 20", "different sizes", "share of commonest size", "open bins", "mean room of open bins")
def away(r, kind):
    if kind == 0: a = r.randint(1, 20); b = r.randint(50, 95); c = r.randint(a, b); return lambda: min(99, max(1, round(r.triangular(a, b, c))))
    if kind == 1: a, b, p = r.uniform(12, 30), r.uniform(45, 70), r.uniform(.3, .8); return lambda: min(99, max(1, round(r.gauss(a, 4) if r.random() < p else r.gauss(b, 6))))
    if kind == 2: m = r.uniform(6, 20); return lambda: min(99, 1 + int(r.expovariate(1 / m)))
    a = r.uniform(30, 37); d = r.uniform(1, 5); return lambda: min(99, max(1, round(r.gauss(a, d))))
AWAY = ("triangle", "two humps", "many tiny items", "near a third")
def stream(s):
    if s < 5000: return L.stream(s)
    r = random.Random(f"away {s}"); k = s % 4; out, f = [], away(r, k)
    for b in range(20):
        if s // 4 % 2 and b and b % 5 == 0: f = away(r, k)
        out.append([f() for _ in range(250)])
    return out
def features(x, N):
    m = sum(x) / 250; c = {}; o = sum(N[1:100])
    for i in x: c[i] = c.get(i, 0) + 1
    return (m, math.sqrt(sum((i - m) ** 2 for i in x) / 250), sum(i > 50 for i in x) / 250, sum(i > 33 for i in x) / 250, sum(i <= 20 for i in x) / 250, len(c), max(c.values()) / 250, o, sum((100 - h) * N[h] for h in range(1, 100)) / o if o else 0.)
def item(f, c): return f[c[0]] > c[1] if c[2] else f[c[0]] <= c[1]
def says(f, rule):
    if rule[0] == "one": return item(f, rule[1])
    a, b = item(f, rule[1]), item(f, rule[2]); return a and b if rule[0] == "and" else a or b
def ready(s): S = stream(s); return s, S, [ROW(*b) for b in S], [features(b, [0] * 100)[:7] for b in S], -(-sum(map(sum, S)) // 100)
def run(D, choose):
    s, S, R, F, least = D; N = BIN(); bins = 0; log = []
    for b in range(20):
        k = 0
        if b:
            o = sum(N); k = choose(F[b - 1] + (o, sum((100 - h) * N[h] for h in range(1, 100)) / o if o else 0.), N, S[b - 1])
        n = C.pack(N, R[b], 250, k); bins += n; log.append([k, n])
    return 100 * (bins / least - 1), bins, log
def switch(rule): return lambda f, N, x: 2 if says(f, rule) else 0
def ahead(seed):
    r = random.Random(f"ahead {seed}")
    def go(f, N, x):
        T = ROW_500(*r.choices(x, k=500)); g = [C.pack(BIN(*N), T, 500, k) for k in range(4)]; return min((2, 0, 1, 3), key=lambda k: g[k])
    return go
ROW_500 = ctypes.c_int * 500
def simple(train):
    X = [features(b, [0] * 100) for _, S, *_ in train for b in S]; Z = []                 # thresholds: tenths of what is seen in training
    for D in train: 
        N = BIN()
        for b in range(20): C.pack(N, D[2][b], 250, 0); f = features(D[1][b], list(N)); Z.append(f)
    out = []
    for j in range(9): v = sorted(z[j] if j > 6 else x[j] for x, z in zip(X, Z)); out += [(j, round(v[len(v) * q // 10], 3), up) for q in range(1, 10) for up in (True, False)]
    return out
_T = None
def _init(seeds): global _T; _T = [ready(s) for s in seeds]
def _score(rule): return sum(run(D, switch(rule))[0] for D in _T) / len(_T)
def search():
    t = time.time(); train = [ready(s) for s in range(3000, 3096)]; one = [("one", c) for c in simple(train)]
    with ProcessPoolExecutor(3, initializer=_init, initargs=(range(3000, 3096),)) as p:
        a = sorted(zip(p.map(_score, one, chunksize=9), one)); two = [(j, x[1], y[1]) for _, x in a[:12] for y in one for j in ("and", "or") if x != y]; b = sorted(zip(p.map(_score, two, chunksize=20), two))
    best = sorted(a + b)[:10]
    with ProcessPoolExecutor(3, initializer=_init, initargs=(range(3200, 3296),)) as p: v = list(p.map(_score, [r for _, r in best])); bf = _score_fixed(range(3200, 3296))
    i = min(range(10), key=v.__getitem__); mem = [[list(map(float, [sum(f[j] for f in D[3]) / 20 for j in range(7)])), 2 if run(D, lambda *_: 2)[0] < run(D, lambda *_: 0)[0] else 0] for D in train]
    (H / "RULE.json").write_text(json.dumps({"rule": best[i][1], "training": best[i][0], "second set": v[i], "best fit on second set": bf, "tried": len(one) + len(two), "conditions": one, "memory": mem}) + "\n")
    print(f"tried {len(one) + len(two)} switches in {time.time() - t:.0f} s; training: best fit {_score_fixed(range(3000, 3096)):.2f}, best simple {a[0][0]:.2f}, best {best[0][0]:.2f}; second set: best fit {bf:.2f}, chosen {v[i]:.2f}\nrule: {text(best[i][1])}")
def _score_fixed(seeds): return sum(run(ready(s), lambda *_: 0)[0] for s in seeds) / len(seeds)
def text(r): c = lambda c: f"{NAMES[c[0]]} {'>' if c[2] else '<='} {c[1]}"; return "sum of squares if " + (c(r[1]) if r[0] == "one" else f"{c(r[1])} {r[0]} {c(r[2])}") + ", else best fit"
def arms(s):
    K = json.loads((H / "RULE.json").read_text()); D = ready(s); r = random.Random(f"random switch {s}"); one = [c[1] for c in K["conditions"]]; rnd = (r.choice(("and", "or")), r.choice(one), r.choice(one)); M = K["memory"]
    sd = [max(1e-9, math.sqrt(sum((m[0][j] - sum(q[0][j] for q in M) / len(M)) ** 2 for m in M) / len(M))) for j in range(7)]
    def remember(f, N, x): near = sorted(M, key=lambda m: sum(((m[0][j] - f[j]) / sd[j]) ** 2 for j in range(7)))[:5]; return 2 if sum(m[1] == 2 for m in near) >= 3 else 0
    out = {"seed": s}
    for n, f in (("best fit", lambda *_: 0), ("sum of squares", lambda *_: 2), ("compact", switch(K["rule"])), ("random switch", switch(rnd)), ("memory", remember), ("look ahead", ahead(s))): t = time.perf_counter(); e, b, l = run(D, f); out[n] = {"over": e, "bins": b, "log": l, "seconds": round(time.perf_counter() - t, 6)}
    return out
def rows(): return [json.loads(l) for p in sorted(H.glob("exam-*.jsonl")) for l in open(p)]
def ci(d, z=2.522): m = sum(d) / len(d); w = z * math.sqrt(sum((x - m) ** 2 for x in d) / (len(d) - 1) / len(d)); return m, m - w, m + w
def report(R):
    G = {"home": [x for x in R if x["seed"] < 5000], "away": [x for x in R if x["seed"] >= 5000]}; A = ("best fit", "sum of squares", "compact", "random switch", "memory", "look ahead")
    print(text(json.loads((H / "RULE.json").read_text())["rule"])); print("bins above the least possible number, percent:" + "".join(f"\n  {a:15}" + "".join(f" {g} {sum(x[a]['over'] for x in X) / len(X):6.2f}" for g, X in G.items()) + f"   seconds {sum(x[a]['seconds'] for x in R) / len(R):.4f}" for a in A))
    show = lambda t, X, a, b: (c := ci([x[a]["over"] - x[b]["over"] for x in X]), print(f"{t:44}{c[0]:+.2f} ({c[1]:+.2f} to {c[2]:+.2f})"))[0]
    for t, g, b in (("D1 compact - best fit, home", "home", "best fit"), ("D2 compact - best fit, away", "away", "best fit"), ("D3 compact - random switch, home", "home", "random switch"), ("D4 compact - memory, home", "home", "memory")): c = show(t, G[g], "compact", b); print("   ->", ("no loss" if c[2] < .1 else "not shown") if t[:2] == "D4" else "yes" if c[2] < 0 else "WORSE" if c[1] > 0 else "not shown")
    for k in range(4): show(f"   away kind {AWAY[k]}: compact - best fit", [x for x in G["away"] if x["seed"] % 4 == k], "compact", "best fit")
    w = [x["compact"]["bins"] - x["best fit"]["bins"] for x in G["away"]]; print(f"away streams: better {sum(i < 0 for i in w)}, same {sum(i == 0 for i in w)}, worse {sum(i > 0 for i in w)}")
    for g in G: show(f"   reading: compact - look ahead, {g}", G[g], "compact", "look ahead")
    show("   reading: look ahead - best fit, away", G["away"], "look ahead", "best fit"); show("   reading: random switch - best fit, home", G["home"], "random switch", "best fit")
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "search": search()
    elif c == "exam":
        with open(H / f"exam-{sys.argv[2]}.jsonl", "x") as f: [f.write(json.dumps(arms(s)) + "\n") for s in [*range(4000, 4192), *range(5000, 5192)][int(sys.argv[2])::int(sys.argv[3])]]
    elif c == "check":
        T = lambda x: {k: v if k == "seed" else [v["bins"], v["log"]] for k, v in x.items()}; R = rows()[::16]; print(len(R), "streams repeated, different:", sum(T(json.loads(json.dumps(arms(x["seed"])))) != T(x) for x in R))
    else: report(rows())
