"""Groups of exactly 4 of 7, alone largest: is the difference with/without copies the copying, or who is in the group? Seed 143143143. Exploratory, asked after the counts were known."""
import numpy as np, advisers as A
N, Q, SEED = 1000, 200, 143143143
for fam in (0, 1):
    r = np.random.default_rng([SEED, fam]); r.uniform(.25, .6, (N, 7, 4)); best = r.integers(0, 7, (N, 4)); [r.uniform(.8, .95, N) for _ in range(4)]; lead = r.integers(0, 7, N); F = np.zeros((N, 7), bool)
    for k in range(3 if fam == 0 else 4): F[np.arange(N), (lead + k) % 7] = 1
    w = A.worlds(SEED, N, Q, fam); a, tr = w["ans"], w["truth"]; c = np.stack([(a == v).sum(2) for v in range(5)], 2); top = c.max(2); alone = (c == top[:, :, None]).sum(2) == 1; g = c.argmax(2); ok = g == tr
    ing = a == g[:, :, None]; copies = (ing & F[:, None, :]).sum(2) >= 2; ex = np.take_along_axis(ing, best[np.arange(N)[:, None], w["subj"]][:, :, None], 2)[:, :, 0]
    print("KIND", fam)
    for k in (4, 5):
        m = alone & (top == k)
        for lab, s in (("with copies", copies), ("without", ~copies)):
            q = m & s
            if q.sum() < 50: print(f"  {k} agree {lab}: only {q.sum()} questions"); continue
            print(f"  {k} agree {lab:12} right {100*ok[q].mean():5.1f}% | subject expert in the group {100*ex[q].mean():5.1f}% | right if he is in: {100*ok[q&ex].mean():5.1f}% ({(q&ex).sum()}) | if not: {100*ok[q&~ex].mean():5.1f}% ({(q&~ex).sum()})")
    base = np.isin(a, a)  # follower alone vs others
    acc = (a == tr[:, :, None]).mean(1); print(f"  mean share of right answers: copying group {100*acc[F].mean():.1f}%, others {100*acc[~F].mean():.1f}%")
