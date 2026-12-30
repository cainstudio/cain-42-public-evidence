"""The five measures of LOOK.md, written by a second session without seeing the first results, on new worlds (seed 143143143). Needs numpy, advisers.py and tuned.json from advisers-with-common-errors-2026-12-29 in this folder: python3 five.py"""
import json, numpy as np, advisers as A
T = json.load(open("tuned.json")); N, Q, SEED = 1000, 200, 143143143
def ci(x):
    x = x[~np.isnan(x)]; h = 1.96 * x.std(ddof=1) / len(x) ** .5; return f"{100*x.mean():5.1f}% ({100*(x.mean()-h):.1f} to {100*(x.mean()+h):.1f})"
def sh(x, m): k = m.sum(1); return np.where(k > 0, (x & m).sum(1) / np.maximum(k, 1), np.nan)
def family(fam):                                   # the same draws as the first lines of worlds(): who leads, who follows
    r = np.random.default_rng([SEED, fam]); r.uniform(.25, .6, (N, 7, 4)); r.integers(0, 7, (N, 4))
    for _ in range(4): r.uniform(.8, .95, N)
    lead = r.integers(0, 7, N); f = np.zeros((N, 7), bool)
    for k in range(0, 3 if fam == 0 else 4): f[np.arange(N), (lead + k) % 7] = True
    return f
for fam in (0, 1):
    w = A.worlds(SEED, N, Q, fam); a, tr = w["ans"], w["truth"]; c = np.stack([(a == v).sum(2) for v in range(5)], 2); top = c.max(2); alone = (c == top[:, :, None]).sum(2) == 1; g = c.argmax(2); ok = g == tr
    F = family(fam); inn = ((a == g[:, :, None]) & F[:, None, :]).sum(2)
    print("\nKIND", fam, "| ties", ci(sh(~alone, np.ones_like(ok))))
    pair = np.array([(a[i][:, F[i]] == a[i][:, F[i]][:, :1]).all(1).mean() for i in range(N)]).mean(); print(f"  check of the copiers: the whole copying group says the same in {100*pair:.1f}% of questions")
    for k in range(3, 8): print(f"  1. largest group {k}, alone: right {ci(sh(ok, alone & (top == k)))}  questions {(alone & (top == k)).sum()}")
    for k in (3, 4): m = alone & (top == k); print(f"  2. group of {k}: with copies right {ci(sh(ok, m & (inn >= 2)))} | without {ci(sh(ok, m & (inn < 2)))}")
    print("  3. false agreement of 4 or more, share of all questions", ci(sh(alone & (top >= 4) & ~ok, np.ones_like(ok))))
    bad, good = alone & ~ok, alone & ok; print("  4. largest group wrong: somebody else right", ci(sh((a == tr[:, :, None]).any(2), bad)))
    for n in ("S4 common errors", "same knowledge", "S1 asks back", "chooses+damped"):
        r = A.run(w, A.STAGES[n], T[n])["right"]; print(f"     {n:17} right there {ci(sh(r, bad))} | 5. largest group right, but not this way {ci(sh(~r, good))}")
