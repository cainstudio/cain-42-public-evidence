"""Second count, own code: true terms typed in by hand from the formulas; sizes of the false terms (counted afterwards)."""
import glob, json, statistics as st
from collections import Counter, defaultdict
# order of terms: 2 variables: 1 x y xx xy yy ; 3 variables: 1 x y z xx xy xz yy yz zz ; 1 variable: 1 x xx
W = {"logistic": ["x xx"], "spring": ["y", "x y"], "lotka": ["x xy", "xy y"], "compete": ["x xx xy", "y yy xy"], "sir": ["xy", "xy y"], "lorenz": ["y x", "x xz y", "xy z"], "rossler": ["y z", "x y", "1 xz z"], "enzyme": ["x xy y", "x xy y"]}
N = {1: "1 x xx".split(), 2: "1 x y xx xy yy".split(), 3: "1 x y z xx xy xz yy yz zz".split()}
R = [json.loads(l) for f in glob.glob("laws-*.jsonl") for l in open(f)]; C = Counter(); D = defaultdict(lambda: ([], []))
for r in R:
    T = r["tests"]; use = sum(t["found"] for t in T[:3]) / 3; odd = sum(t["found"] for t in T[3:]) / 3; C["well", r["inside"]] += use < .1
    if not r["inside"]: continue
    n = N[len(r["law"])]; F = [{n[i] for i, v in enumerate(c) if v != 0} for c in r["law"]]; G = [set(s.split()) for s in W[r["system"]]]; ok = F == G
    C["law"] += ok; C["well and wrong"] += use < .1 and not ok; D[r["system"]][ok].append(odd)
    if ok: continue
    lost = any(g - f for f, g in zip(F, G)); large = any(abs(v) > .05 * max(map(abs, c)) for c, f, g in zip(r["law"], F, G) for x, v in zip(n, c) if x in f - g); C["well, and a term lost or a false one above 5%"] += use < .1 and (lost or large)
    C["wrong, nothing dropped at all (cut 0)"] += r["cut"] == 0
    big = max([abs(v) / max(map(abs, c)) for c, f, g in zip(r["law"], F, G) for x, v in zip(n, c) if x in f - g] or [0]); C["wrong, largest false number above 5% of the largest number in its equation"] += big > .05; C["same and predicts well"] += big > .05 and use < .1
    C["wrong, a true term lost"] += any(g - f for f, g in zip(F, G))
for k, v in C.items(): print(k, v)
both = {k: (st.mean(b), st.mean(a)) for k, (a, b) in D.items() if a and b}; print("right law better at unusual starts in", sum(x < y for x, y in both.values()), "of", len(both), "kinds that have both"); print("mean of kinds, wrong - right", f"{st.mean(y - x for x, y in both.values()):+.3f}; without rossler {st.mean(y - x for k, (x, y) in both.items() if k != 'rossler'):+.3f}")
