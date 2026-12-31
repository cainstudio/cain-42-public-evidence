"""D229-R36 and R46: conjectures about number sequences, found, attacked and proved by exact arithmetic. Program written by Claude; the statements come out of the program.
World: a(n+2) = p a(n+1) + q a(n) with whole-number starts, and running sums built from it. A conjecture is a polynomial relation that fits the first few terms.
 1 GUESS   all relations up to a given weight that hold on a short stretch of data (exact elimination)
 2 ATTACK  first later term that breaks a guess = smallest counterexample
 3 PROVE   way A, induction: the surviving relations hold at n=0, and one step turns each into a combination of them (matrix printed as certificate)
           way B, order bound: every term obeys a linear recurrence; a combination that vanishes for as many terms as the sum of the orders vanishes for ever
"""
import itertools, json, random, sys, time
from fractions import Fraction as Q
VARS = ["a", "b", "S", "T", "U", "w"]; WT = [1, 1, 1, 2, 2, 2]      # a(n), a(n+1), sum of a, sum of squares, sum of a(k)a(k+1), (-q)^n
MEAN = {"a": "a(n)", "b": "a(n+1)", "S": "sum a(k), k<=n", "T": "sum a(k)^2, k<=n", "U": "sum a(k)a(k+1), k<=n", "w": "(-q)^n"}
def monos(w): return [m for m in itertools.product(*[range(w // x + 1) for x in WT]) if sum(e * x for e, x in zip(m, WT)) <= w]
def states(p, q, a, b, n):
    S, T, U, w = a, a * a, a * b, 1; out = []
    for _ in range(n): out.append((a, b, S, T, U, w)); a, b = b, p * b + q * a; S += a; T += a * a; U += a * b; w *= -q
    return out
def ev(m, s):
    r = 1
    for e, x in zip(m, s): r *= x ** e
    return r
def nullspace(rows, n):
    piv, R = [], []
    for row in rows:
        r = [Q(x) for x in row]
        for c, z in zip(piv, R):
            if r[c]: f = r[c]; r = [x - f * y for x, y in zip(r, z)]
        c = next((i for i, x in enumerate(r) if x), None)
        if c is None: continue
        f = r[c]; r = [x / f for x in r]; R = [[x - z[c] * y for x, y in zip(z, r)] if z[c] else z for z in R]; R.append(r); piv.append(c)
    out = []
    for f in (i for i in range(n) if i not in piv):
        v = [Q(0)] * n; v[f] = Q(1)
        for c, z in zip(piv, R): v[c] = -z[f]
        out.append(v)
    return out
def pmul(A, B):
    r = {}
    for m, x in A.items():
        for k, y in B.items(): t = tuple(i + j for i, j in zip(m, k)); r[t] = r.get(t, 0) + x * y
    return r
def shift(p, q, M):
    """the monomials after one step n -> n+1, as combinations of monomials of the same weight"""
    e = [tuple(int(i == j) for j in range(6)) for i in range(6)]; a, b, S, T, U, w = e; nb = {b: p, a: q}; one = {(0,) * 6: 1}
    new = [{b: 1}, nb, {S: 1, b: 1}, {T: 1, pmul({b: 1}, {b: 1}).popitem()[0]: 1}, {**{U: 1}, **pmul({b: 1}, nb)}, {w: -q}]; ix = {m: i for i, m in enumerate(M)}; rows = []
    for m in M:
        r = one
        for v, k in zip(new, m):
            for _ in range(k): r = pmul(r, v)
        z = [Q(0)] * len(M)
        for k, x in r.items():
            if x: z[ix[k]] += x
        rows.append(z)
    return rows
def induction(p, q, s0, M, V):
    """certificate: V holds at n=0 and shift(V_j) = sum C[j][k] V_k"""
    if any(sum(c * ev(m, s0) for c, m in zip(v, M)) for v in V): return None
    SH = shift(p, q, M); free = [next(i for i in range(len(M)) if v[i] == 1 and all(u[i] == 0 for u in V if u is not v)) for v in V]; C = []
    for v in V:
        w = [sum(v[i] * SH[i][k] for i in range(len(M)) if v[i]) for k in range(len(M))]; c = [w[f] for f in free]
        if any(w[k] - sum(x * u[k] for x, u in zip(c, V)) for k in range(len(M))): return None
        C.append(c)
    return C
def order(m): # distinct products of the characteristic roots: a,b 2; S 3 (with 1); T,U 4; w 1. Upper bound on the order of a monomial
    r = 1
    for e, k in zip(m, (2, 2, 3, 4, 4, 1)): r *= k ** e
    return r
def show(v, M):
    d = 1
    for x in v: d = d * x.denominator // __import__("math").gcd(d, x.denominator)
    t = []
    for x, m in zip(v, M):
        if x: t.append(f"{int(x * d):+d}" + "".join("*" + n + (f"^{e}" if e > 1 else "") for n, e in zip(VARS, m) if e))
    return " ".join(t) + " = 0"
def study(p, q, a, b, w, short):
    M = monos(w); X = states(p, q, a, b, len(M) + 60); F = lambda k: [[ev(m, s) for m in M] for s in X[:k]]; guess = nullspace(F(short), len(M)); refuted = []
    for v in guess:
        n = next((i for i, s in enumerate(X) if sum(c * ev(m, s) for c, m in zip(v, M))), None)
        if n is not None: refuted.append({"claim": show(v, M), "smallest counterexample n": n})
    V = nullspace(F(len(M) + 60), len(M)); C = induction(p, q, X[0], M, V) if V else []; D = sum(order(m) for m in M); LX = states(p, q, a, b, D)
    B = all(sum(c * ev(m, s) for c, m in zip(v, M) if c) == 0 for v in V for s in LX)
    traps = caught = 0 # planted false statements: a true relation with one coefficient changed by 1; neither proof may accept it
    for j, v in enumerate(V):
        k = next(i for i in range(len(M)) if v[i] and any(ev(M[i], s) for s in X[:3])); z = list(v); z[k] += 1; bad = V[:j] + [z] + V[j + 1:]; traps += 1; caught += (induction(p, q, X[0], M, bad) is None) and any(sum(c * ev(m, s) for c, m in zip(z, M) if c) for s in LX)
    return {"planted false statements": [traps, caught], "p,q,a0,a1": [p, q, a, b], "terms possible": len(M), "data used for guessing": short, "guesses from short data": len(guess), "refuted": len(refuted), "example refuted": sorted(refuted, key=lambda z: -z["smallest counterexample n"])[:1], "proved": [show(v, M) for v in V], "proof A (induction)": C is not None, "certificate": [[str(x) for x in r] for r in C or []], "proof B (first terms checked)": D if B else False}
if __name__ == "__main__":
    t = time.time(); r = random.Random("d229-r46"); W = int(sys.argv[1]) if len(sys.argv) > 1 else 2; named = [(1, 1, 0, 1), (1, 1, 2, 1), (2, 1, 0, 1), (1, 2, 0, 1), (3, -1, 0, 1)]; cases = named + [(r.choice([-3, -2, -1, 1, 2, 3, 4]), r.choice([-3, -2, -1, 1, 2, 3]), r.randint(-4, 5), r.randint(-4, 5)) for _ in range(35 if W == 2 else 3)]; cases = [c for c in cases if c[2] or c[3]]
    short = [2, 3, 4, 5, 8] if W == 2 else [6, 9, 12, 16]; out = [study(*c, W, short[i % len(short)]) for i, c in enumerate(cases)]; json.dump(out, open(f"result_w{W}.json", "w"), indent=1)
    for k in short: x = [o for o in out if o["data used for guessing"] == k]; print(f"guessed from {k} terms: {sum(o['guesses from short data'] for o in x)} guesses, {sum(o['refuted'] for o in x)} refuted by a counterexample")
    print("weight", W, "sequences", len(out), "relations proved", sum(len(o["proved"]) for o in out), "| not provable by A:", sum(not o["proof A (induction)"] for o in out), "by B:", sum(not o["proof B (first terms checked)"] for o in out), "| planted false statements caught", [sum(o["planted false statements"][i] for o in out) for i in (1, 0)], round(time.time() - t, 1), "s"); print("example refuted:", next(o["example refuted"] for o in out if o["example refuted"]))
