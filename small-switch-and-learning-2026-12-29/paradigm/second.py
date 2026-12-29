"""second count: averages again from the raw rows, running sums fitted by other code (gradient-free elimination on centred data), and why the plain memory fails"""
import json, os, statistics as st, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, "."); import hyper as P
from fractions import Fraction
R = json.load(open("rows.json"))["loss"]; m = lambda a: st.mean(st.mean(k) for k in R[a]); print("again:", {a: round(m(a), 3) for a in R}, " P1", round(m("hyperdimensional") - m("one fixed rule"), 3), " P2", round(m("hyperdimensional") - m("running sums"), 3))
T, E = P.L.load("train"), P.exam_set(); X = [P.poly(d["x"]) for w in T for d in w]; W = []
for k in range(4):                                  # conjugate gradients on the same least-squares problem
    y = [d["e"][k] - sum(d["e"]) / 4 for w in T for d in w]; g = json.load(open("CHOSEN.json"))["ridge"]
    A = lambda v: [a + g * b for a, b in zip([sum(c) for c in zip(*[[q * x for x in r] for r, q in zip(X, [sum(a * b for a, b in zip(r, v)) for r in X])])], v)]
    w = [0.0] * 36; r = [sum(c) for c in zip(*[[q * x for x in p] for p, q in zip(X, y)])]; p = r[:]; rr = sum(a * a for a in r)
    for _ in range(400):
        if rr < 1e-14: break
        q = A(p); al = rr / sum(a * b for a, b in zip(p, q)); w = [a + al * b for a, b in zip(w, p)]; r = [a - al * b for a, b in zip(r, q)]; n = sum(a * a for a in r); p = [a + n / rr * b for a, b in zip(r, p)]; rr = n
    W.append(w)
L = [[P.L.loss(d, min(range(4), key=lambda k: sum(a * b for a, b in zip(W[k], P.poly(d["x"]))))) for d in w] for w in E]; print("running sums solved another way:", round(st.mean(map(st.mean, L)), 3), " choices that differ in loss:", sum(abs(a - b) > 1e-6 for u, v in zip(L, R["running sums"]) for a, b in zip(u, v)), "of 480")
h = P.Hyper(T); c = [h.code(d["x"]) for w in E for d in w][::8]; s = [sum(a * b for a, b in zip(u, v)) / P.D for i, u in enumerate(c) for v in c[:i]]; print(f"likeness of the codes of two different streams: mean {st.mean(s):.2f}, smallest {min(s):.2f} (unrelated would be 0)")
