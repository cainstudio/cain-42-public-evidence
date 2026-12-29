"""python3 confirm.py run N FIRST FILE | python3 confirm.py count FILE FILE"""
import sys, numpy as np
from inherit import series, ARMS
if sys.argv[1] == "run": np.save(sys.argv[4], np.array([series(int(sys.argv[3]) + i, False, 8) for i in range(int(sys.argv[2]))]))
else:
    X = np.concatenate([np.load(f) for f in sys.argv[2:]]); G = X[..., 0]; n = len(G); g = np.random.default_rng(0); print(n, "series")
    for i, a in enumerate(ARMS): print(f"{a:25}" + "".join(f"{G[:, r, i].mean():8.3f}" for r in range(5)) + f"   wrong, rounds 2 to 5: {X[:, 1:, i, 2].mean():.3f}")
    def d(x, t): B = x[g.integers(0, n, (10000, n))].mean(1); print(f"{t}: {x.mean():+.3f} [{np.percentile(B, 2.5):+.3f}, {np.percentile(B, 97.5):+.3f}]")
    m = G[:, 1:].mean(1); d(m[:, 4] - m[:, 2], "A inherits against new start"); d(m[:, 4] - m[:, 1], "B inherits against textbook that keeps quality")
    d((G[:, 4, 4] - G[:, 4, 2]) - (G[:, 1, 4] - G[:, 1, 2]), "C growth of A from round 2 to 5"); d(m[:, 5] - m[:, 4], "still missing to the upper limit"); d(m[:, 2] - m[:, 0], "delays learned, without inheritance, against textbook")
