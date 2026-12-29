"""tries to break the compact switch. Exploratory, written after the exam. break.py 0|1|2|long|sum"""
import random, sys, json, statistics as st
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H)); import compact as K
rule = K.switch(json.loads((H / "RULE.json").read_text())["rule"])
def go(S, choose):
    N = K.BIN(); bins = 0
    for b, x in enumerate(S):
        k = choose(K.features(S[b - 1], list(N)), N, S[b - 1]) if b else 0; bins += K.C.pack(N, K.ROW(*x), 250, k)
    return 100 * (bins / -(-sum(map(sum, S)) // 100) - 1)
P = sys.argv[1]; A = []
if P == "sum": A = [tuple(x) for p in H.glob("break-*.json") for x in json.loads(p.read_text())]; assert len(A) == 4851
elif P != "long":
  for a in range(1, 99):
    for b in range(a + 1, 100):
        if (a + b) % 3 != int(P): continue
        r = random.Random(f"break {a} {b}"); S = [[r.randint(a, b) for _ in range(250)] for _ in range(20)]; A.append((go(S, rule) - go(S, lambda *_: 0), a, b))
if P in "012": (H / f"break-{P}.json").write_text(json.dumps(A))
if P == "sum":
  A.sort(); print(f"uniform sizes from a to b, all {len(A)} ranges: mean {st.mean(x[0] for x in A):+.2f}; better {sum(x[0] < 0 for x in A)}, same {sum(x[0] == 0 for x in A)}, worse {sum(x[0] > 0 for x in A)}, worse by 1 or more {sum(x[0] >= 1 for x in A)}")
print("  best:", [(round(d, 1), a, b) for d, a, b in A[:4]], "\n  worst:", [(round(d, 1), a, b) for d, a, b in A[-8:]])
for name, base in (("home", 4000), ("away", 5000)) if P == "long" else ():
    D = {}
    for s in range(base, base + 48):
        S = K.stream(s); r = random.Random(f"long {s}"); L = [r.sample(b, 250) for _ in range(4) for b in S]
        for k, f in (("best fit", lambda *_: 0), ("sum of squares", lambda *_: 2), ("switch", rule)): D.setdefault(k, []).append(go(L, f))
    print(f"{name}, 20,000 items instead of 5,000 (each stream run through four times, shuffled):", {k: round(st.mean(v), 2) for k, v in D.items()}, " switch - best fit", K.ci([a - b for a, b in zip(D["switch"], D["best fit"])]))
