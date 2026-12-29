"""python3 -I truth.py run | report | dev"""
import itertools, json, math, random, sys
from pathlib import Path
H = Path(__file__).resolve().parent; V, Z = 5, 3.29; KINDS = [(b, h) for b in ("linear", "bent") for h in ("no hidden", "hidden")]
class World:
    def __init__(s, seed, bent, hidden):
        s.r = r = random.Random(f"truth {seed} {bent} {hidden}"); s.order = r.sample(range(V), V); w = lambda: r.choice((-1, 1)) * r.uniform(.5, 1.2)
        s.E = {(a, b): (w(), r.choice(("line", "tanh", "ramp")) if bent == "bent" else "line") for i, a in enumerate(s.order) for b in s.order[i + 1:] if r.random() < .4}
        s.U = [(*r.sample(range(V), 2), w(), w()) for _ in range(2 if hidden == "hidden" else 0)]
    def row(s, do=None, x=0.):
        r, v = s.r, {}; e = [r.gauss(0, 1) for _ in range(V)]
        for a, b, p, q in s.U: u = r.gauss(0, 1); e[a] += p * u; e[b] += q * u
        for b in s.order:
            v[b] = x if b == do else e[b] + sum(w * (v[a] if f == "line" else 1.5 * math.tanh(v[a]) if f == "tanh" else max(0, v[a])) for (a, c), (w, f) in s.E.items() if c == b)
        return [v[i] for i in range(V)]
    def causes(s):
        T = set(s.E)
        for k in range(V): T |= {(a, b) for a in range(V) for b in range(V) if (a, k) in T and (k, b) in T}
        return T
def corr(D):
    n = len(D); m = [sum(c) / n for c in zip(*D)]; C = [[sum((d[i] - m[i]) * (d[j] - m[j]) for d in D) / n for j in range(V)] for i in range(V)]
    return [[C[i][j] / math.sqrt(C[i][i] * C[j][j]) for j in range(V)] for i in range(V)]
def part(R, i, j, S):
    if not S: return R[i][j]
    k, S = S[0], S[1:]; a, b, c = part(R, i, j, S), part(R, i, k, S), part(R, j, k, S); return (a - b * c) / math.sqrt((1 - b * b) * (1 - c * c))
def dep(R, n, i, j, S): return abs(math.atanh(max(-.999999, min(.999999, part(R, i, j, S))))) * math.sqrt(n - len(S) - 3) > Z
def pc(R, n):
    A = {(i, j) for i in range(V) for j in range(V) if i != j}; sep = {}
    for k in range(V - 1):
        B = set(A)                                         # stable version: neighbours fixed within one level
        for i, j in sorted(B):
            for S in itertools.combinations([x for x in range(V) if x != j and (i, x) in B], k):
                if (i, j) in A and not dep(R, n, i, j, S): A -= {(i, j), (j, i)}; sep[i, j] = sep[j, i] = S
    D = set()
    for i, k, j in itertools.permutations(range(V), 3):
        if i < j and (i, k) in A and (j, k) in A and (i, j) not in A and k not in sep[i, j]: D |= {(i, k), (j, k)}
    D = {(a, b) for a, b in D if (b, a) not in D}; free = lambda a, b: (a, b) in A and (a, b) not in D and (b, a) not in D
    while True:
        N = {(b, c) for a, b, c in itertools.permutations(range(V), 3) if free(b, c) and (a, b) in D and (a, c) not in A} | {(a, c) for a, b, c in itertools.permutations(range(V), 3) if free(a, c) and (a, b) in D and (b, c) in D}
        N |= {(a, d) for a, b, c, d in itertools.permutations(range(V), 4) if free(a, d) and free(a, b) and free(a, c) and (b, d) in D and (c, d) in D and (b, c) not in A}
        N = {(a, b) for a, b in N if (b, a) not in N}
        if not N: break
        D |= N
    for k in range(V): D |= {(a, b) for a in range(V) for b in range(V) if a != b and (a, k) in D and (k, b) in D}
    return D
def coin(w, n=400):
    out = set()
    for a in range(V):
        G = [[], []]
        for _ in range(n): c = w.r.randrange(2); G[c].append(w.row(a, 1.5 * c))
        for b in range(V):
            if b != a:
                m, s = zip(*((sum(q[b] for q in g) / len(g), g) for g in G)); v = [sum((q[b] - mm) ** 2 for q in g) / (len(g) - 1) / len(g) for mm, g in zip(m, s)]
                if abs(m[1] - m[0]) > Z * math.sqrt(sum(v)): out.add((a, b))
    return out
def one(seed, bent, hidden):
    w = World(seed, bent, hidden); D = [w.row() for _ in range(2000)]; R = corr(D); P = [(a, b) for a in range(V) for b in range(V) if a != b]; rest = lambda a, b: tuple(x for x in range(V) if x not in (a, b))
    M = {"correlation": {p for p in P if dep(R, 2000, *p, ())}, "prediction": {p for p in P if dep(R, 2000, *p, rest(*p))}, "PC": pc(R, 2000), "coin": coin(w)}
    return {"seed": seed, "kind": f"{bent}, {hidden}", "true": sorted(w.causes()), **{k: sorted(v) for k, v in M.items()}}
M = ("correlation", "prediction", "PC", "coin")
def share(X, m): c = sum(len(x[m]) for x in X); return sum(len([p for p in x[m] if p not in x["true"]]) for x in X) / c if c else 0.
def found(X, m): return sum(len([p for p in x[m] if p in x["true"]]) for x in X) / sum(len(x["true"]) for x in X)
def report(X):
    X = [{k: [tuple(p) for p in v] if isinstance(v, list) else v for k, v in x.items()} for x in X]; K = [f"{b}, {h}" for b, h in KINDS]; by = {k: [x for x in X if x["kind"] == k] for k in K}
    print(f"{len(X)} worlds\n{'kind':20}" + "".join(f"{m:>24}" for m in M)); [print(f"{k:20}" + "".join(f"{100 * share(by[k], m):9.1f}% / {100 * found(by[k], m):5.1f}%    " for m in M)) for k in K]; print("first number: false share of the claims; second: true pairs found")
    r = random.Random(9); hid = [x for x in X if ", hidden" in x["kind"]]; no = [x for x in X if ", no" in x["kind"]]
    def ci(f, *G): B = sorted(f(*[r.choices(g, k=len(g)) for g in G]) for _ in range(2000)); return f"{100 * f(*G):+.1f} points ({100 * B[10]:+.1f} to {100 * B[-11]:+.1f})", B[10], B[-11]
    a = max(share(by[k], "coin") for k in K); print(f"K1 worst false share of coin {100 * a:.1f}%:", "YES" if a < .05 else "NO")
    t, lo, hi = ci(lambda h, n: share(h, "PC") - share(n, "PC"), hid, no); print("K2 PC false share, hidden - no hidden", t, "YES" if lo > 0 else "not shown")
    t, lo, hi = ci(lambda x: found(x, "coin") - found(x, "PC"), X); print("K3 found, coin - PC", t, "YES" if lo > 0 else "not shown")
    t, lo, hi = ci(lambda x: share(x, "coin") - share(x, "prediction"), X); print("K4 false share, coin - prediction", t, "YES" if hi < 0 else "not shown")
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "dev": report([one(s, *k) for s in range(5) for k in KINDS])
    elif c == "run":
        with open(H / "rows.jsonl", "x") as f: [f.write(json.dumps(one(s, *k)) + "\n") for s in range(1000, 1050) for k in KINDS]
    else: report([json.loads(l) for l in open(H / "rows.jsonl")])
