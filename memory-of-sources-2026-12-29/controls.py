"""Controls for INHERIT.md, asked for by session f6865c. python3 controls.py run N FIRST FILE | count FILES..."""
import sys, numpy as np
from inherit import sources, facts, learn, nothing, add, still_true, score
ARMS = ["new start", "new start, double computing", "record, checked", "record, blind", "mixed-up names, checked", "mixed-up names, blind", "all raw statements at once"]
def mixed(m, p): return dict(hit=m["hit"][p], n=m["n"][p], late=m["late"][p], cop=m["cop"][p][:, p])
def series(seed, K=8, rounds=5):
    g = np.random.default_rng([1081, seed]); src = sources(g); S = 10; p = np.roll(np.arange(S), int(g.integers(1, S)))      # every name gets another source's record
    rec, blind, raw, out = nothing(S), nothing(S), [], np.zeros((rounds, len(ARMS), 6))
    for r in range(rounds):
        W = facts(g, src, K); o = W["obs"]; raw.append(o); A = []
        q, fresh = learn(o); A.append(q); A.append(learn(o, rounds=18)[0])
        k = still_true(rec, fresh); q, n = learn(o, k); A.append(q); wrong = still_true(mixed(rec, p), fresh); wrongb = mixed(blind, p); rec = add(k, n)
        q, n = learn(o, blind); A.append(q); blind = add(blind, n)
        A.append(learn(o, wrong)[0]); A.append(learn(o, wrongb)[0]); A.append(learn(np.concatenate(raw, 1))[0][-K:])
        for i, a in enumerate(A): out[r, i] = score(a, W["truth"][-1])
    return out
if __name__ == "__main__":
    if sys.argv[1] == "run": np.save(sys.argv[4], np.array([series(int(sys.argv[3]) + i) for i in range(int(sys.argv[2]))]))
    else:
        X = np.concatenate([np.load(f) for f in sys.argv[2:]]); n = len(X); g = np.random.default_rng(0); M = X[:, 1:].mean(1); print(f"{n} series, mean of rounds 2 to 5\n{'':30}best guess  Brier   gain  wrong")
        for i, a in enumerate(ARMS): print(f"{a:30}{M[:, i, 4].mean():8.3f}{M[:, i, 5].mean():9.3f}{M[:, i, 0].mean():8.3f}{M[:, i, 2].mean():7.3f}")
        for t, a, b in (("Q1 record - all raw at once", 2, 6), ("Q2 record - mixed-up names (checked)", 2, 4), ("Q2 record - mixed-up names (blind both)", 3, 5), ("Q3 record - new start, double computing", 2, 1), ("A  record - new start", 2, 0), ("all raw at once - new start", 6, 0)):
            print(f"{t:42}" + "  ".join(f"{nm} {(x := M[:, a, j] - M[:, b, j]).mean():+.3f} [{np.percentile(B := x[g.integers(0, n, (10000, n))].mean(1), 2.5):+.3f}, {np.percentile(B, 97.5):+.3f}]" for nm, j in (("best guess", 4), ("Brier", 5), ("gain", 0))))
