"""science.py make PART PARTS | exam | report | last   (see PLAN.md)"""
import json, math, os, random, statistics as st, sys
H = os.path.dirname(os.path.abspath(__file__)); RULES = ("best fit", "worst fit", "sum of squares", "careful fit"); FEAT = ("mean", "spread", "share over 50", "share over 33", "share up to 20", "different sizes", "share of commonest size")
def make(part, parts, n=12000):
    sys.path.insert(0, H + "/../compact"); import compact as K
    with open(f"{H}/pool-{part}.jsonl", "x") as f:
        for s in range(part, n, parts):
            r = random.Random(f"science {s}"); k = r.randrange(7); g = K.L.source(r) if k < 3 else K.away(r, k - 3); S = [[g() for _ in range(250)] for _ in range(20)]; least = -(-sum(map(sum, S)) // 100); e = []
            for j in range(4): N = K.BIN(); e.append(round(100 * (sum(K.C.pack(N, K.ROW(*b), 250, j) for b in S) / least - 1), 3))
            f.write(json.dumps([s, [round(v, 4) for v in K.features(S[0], [0] * 100)[:7]], e]) + "\n")
def pool(): return sorted(json.loads(l) for p in range(3) for l in open(f"{H}/pool-{p}.jsonl"))
def p_less(d):
    """one-sided p that the mean is below 0 (normal approximation)"""
    n = len(d); m = sum(d) / n; v = sum((x - m) ** 2 for x in d) / (n - 1)
    return (0.0 if m < 0 else 1.0) if v == 0 else .5 * math.erfc(-m / math.sqrt(v / n) / math.sqrt(2))
def meets(x, c): return x[c[0]] > c[1] if c[2] else x[c[0]] <= c[1]
def sentences(D):
    """every exception the program can state from these streams, with its p"""
    out = []; mean = [sum(d[2][j] for d in D) / len(D) for j in range(4)]; C = set()
    for f in range(7): v = sorted(d[1][f] for d in D); C |= {(f, v[len(v) * q // 10], up) for q in range(1, 10) for up in (True, False)}
    for c in sorted(C):
        E = [d[2] for d in D if meets(d[1], c)]
        if len(E) < 15: continue
        for a in range(4):
            for b in range(4):
                if a != b and mean[b] < mean[a]: out.append((p_less([e[a] - e[b] for e in E]), a, b, c))
    return sorted(out)
def ten(S, limit):
    """the best ten, one per pair of rules, feature and direction, so that near copies do not count twice"""
    out, seen = [], set()
    for p, a, b, c in S:
        k = (a, b, c[0], c[2])
        if p < limit and k not in seen: seen.add(k); out.append((a, b, c))
        if len(out) == 10: break
    return out
def refute(H10, D, limit): return [h for h in H10 if len(E := [d[2][h[0]] - d[2][h[1]] for d in D if meets(d[1], h[2])]) >= 10 and p_less(E) < limit]
class Truth:
    def __init__(s, D): s.D = D; s.m = [sum(d[2][j] for d in D) / len(D) for j in range(4)]; s.know = {}
    def __call__(s, h):
        h = (h[0], h[1], tuple(h[2]))
        if h not in s.know: E = [d[2][h[0]] - d[2][h[1]] for d in s.D if meets(d[1], h[2])]; s.know[h] = bool(E) and sum(E) < 0 and s.m[h[1]] < s.m[h[0]]
        return s.know[h]
ARMS = ("search and report", "strict search", "try to refute")
def investigate(D):
    S = sentences(D); return dict(zip(ARMS, (ten(S, .05), ten(S, .05 / max(1, len(S))), refute(ten(sentences(D[:60]), 2), D[60:], .005))))
def exam():
    P = pool(); T = Truth(P[6000:]); r = random.Random("investigations")
    with open(H + "/rows.jsonl", "x") as f:
        for i in range(300): D = r.sample(P[:6000], 120); f.write(json.dumps({a: [[h, T(h)] for h in v] for a, v in investigate(D).items()}) + "\n")
def report():
    R = [json.loads(l) for l in open(H + "/rows.jsonl")]; r = random.Random(42)
    n = lambda Q, a: sum(len(q[a]) for q in Q); wrong = lambda Q, a: sum(not t for q in Q for _, t in q[a]); share = lambda Q, a: wrong(Q, a) / max(1, n(Q, a)); true = lambda Q, a: (n(Q, a) - wrong(Q, a)) / len(Q)
    print(f"{len(R)} investigations\n{'':24s}{'findings':>10s}{'false':>8s}{'share false':>13s}{'true per investigation':>25s}")
    for a in ARMS: print(f"{a:24s}{n(R, a):10d}{wrong(R, a):8d}{100 * share(R, a):12.1f}%{true(R, a):25.2f}")
    def ci(name, f, k=1): z = sorted(f(r.choices(R, k=len(R))) for _ in range(3000)); lo, hi = z[37], z[-38]; print(f"{name:62s}{k * f(R):+.2f} ({k * lo:+.2f} to {k * hi:+.2f}) {'below 0' if hi < 0 else 'above 0' if lo > 0 else 'not shown'}")
    print("\nPLANNED"); ci("S1 share of false findings in points, refute - report", lambda Q: share(Q, ARMS[2]) - share(Q, ARMS[0]), 100); ci("S2 true findings per investigation, refute - strict", lambda Q: true(Q, ARMS[2]) - true(Q, ARMS[1]))
    print("\nDESCRIBED ONLY"); ci("share of false findings in points, refute - strict", lambda Q: share(Q, ARMS[2]) - share(Q, ARMS[1]), 100)
def last():
    P = pool(); T = Truth(P[6000:]); h = ten(sentences(P[:3000]), 2); k = refute(h, P[3000:6000], .005); print(f"one large investigation: {len(h)} written down, {len(k)} survived the attempt to refute them")
    for a, b, c in h:
        E = [d[2][a] - d[2][b] for d in P[3000:6000] if meets(d[1], c)]; print(f"  {'KEPT   ' if (a, b, c) in k else 'REFUTED'} {RULES[a]} beats {RULES[b]} when {FEAT[c[0]]} is {'above' if c[2] else 'at most'} {c[1]}: {sum(E) / len(E):+.2f} points on {len(E)} new streams; true in the 6,000 others: {T((a, b, c))}")
if __name__ == "__main__": c, *a = sys.argv[1:]; make(*map(int, a)) if c == "make" else {"exam": exam, "report": report, "last": last}[c]()
