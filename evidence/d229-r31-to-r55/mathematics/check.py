"""Separate checker: shares no code with conjecture.py. Reads the printed relations and tests them on 400 terms with plain integers; repeats the induction step of every certificate at 30 random points of the state space."""
import json, random, re, sys
from fractions import Fraction as Q
def rel(t): t = re.sub(r"\^", "**", t.replace(" = 0", "")); return compile(t, "relation", "eval")
n = bad = steps = badsteps = 0
for x in json.load(open(sys.argv[1])):
    p, q, a0, a1 = x["p,q,a0,a1"]; R = [rel(t) for t in x["proved"]]; al = [a0, a1]
    while len(al) < 402: al.append(p * al[-1] + q * al[-2])
    S = T = U = 0
    for k in range(400):
        S += al[k]; T += al[k] ** 2; U += al[k] * al[k + 1]; e = dict(a=al[k], b=al[k + 1], S=S, T=T, U=U, w=(-q) ** k)
        for c in R: n += 1; bad += eval(c, {}, e) != 0
    # certificate is for relations scaled to leading coefficient 1; the printed ones are multiples, so find each multiple at one random point and test it at the others
    r = random.Random(str(x["p,q,a0,a1"])); C = [[Q(z) for z in row] for row in x["certificate"]]; m = len(R); rows = []
    for _ in range(30 + m):
        s = {v: Q(r.randint(-50, 50)) for v in "abSTUw"}; nb = p * s["b"] + q * s["a"]; t = dict(a=s["b"], b=nb, S=s["S"] + s["b"], T=s["T"] + s["b"] ** 2, U=s["U"] + s["b"] * nb, w=-q * s["w"]); rows.append(([eval(c, {}, s) for c in R], [eval(c, {}, t) for c in R]))
    # is every shifted relation one fixed combination of the relations? solve on m points, test on the other 30
    A = [list(l) + list(z) for l, z in rows[:m]]; ok = True
    for i in range(m):
        j = next((j for j in range(i, m) if A[j][i]), None)
        if j is None: ok = False; break
        A[i], A[j] = A[j], A[i]; f = A[i][i]; A[i] = [z / f for z in A[i]]
        for j in range(m):
            if j != i and A[j][i]: f = A[j][i]; A[j] = [u - f * v for u, v in zip(A[j], A[i])]
    if ok:
        for l, z in rows[m:]:
            for k in range(m): steps += 1; badsteps += sum(l[i] * A[i][m + k] for i in range(m)) != z[k]
    else: badsteps += 1
print(f"{sys.argv[1]}: relation tested on terms {n} times, failures {bad}; induction step tested {steps} times, failures {badsteps}")
