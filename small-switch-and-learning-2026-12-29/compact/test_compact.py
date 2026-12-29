import sys, unittest
from pathlib import Path
sys.dont_write_bytecode = True; sys.path.insert(0, str(Path(__file__).resolve().parent)); import compact as K
class T(unittest.TestCase):
    def test_c_equals_python(t):
        for s in (1, 2, 3, 5001, 5002, 5003):
            S = K.stream(s)
            for k, r in enumerate(K.L.RULES):
                N, M = K.BIN(), [0] * 100
                for b in S[:4]: t.assertEqual(K.C.pack(N, K.ROW(*b), 250, k), K.L.pack(M, b, r)); t.assertEqual(list(N)[:100], M)
    def test_feature_shortcut(t):
        D = K.ready(6); seen = []; K.run(D, lambda f, N, x: seen.append((f, K.features(x, list(N)))) or 0); t.assertTrue(all(abs(a - b) < 1e-9 for f, g in seen for a, b in zip(f, g)))
    def test_uses_only_the_past(t):
        D = K.ready(3); a = K.run(D, K.switch(("one", (0, 40, True))))[2]; S = D[1][:10] + [[99] * 250] * 10; b = K.run((3, S, [K.ROW(*x) for x in S], [K.features(x, [0] * 100)[:7] for x in S], 1), K.switch(("one", (0, 40, True))))[2]; t.assertEqual(a[:10], b[:10]); t.assertEqual(a[10][0], b[10][0])
    def test_words(t): f = (50,) * 9; t.assertTrue(K.says(f, ("and", (0, 40, True), (1, 60, False)))); t.assertFalse(K.says(f, ("and", (0, 60, True), (1, 60, False)))); t.assertTrue(K.says(f, ("or", (0, 60, True), (1, 60, False))))
    def test_no_seed_twice(t): t.assertFalse(set(range(3000, 3096)) & set(range(3200, 3296)) or set(range(4000, 4192)) & set(range(3000, 3296)))
if __name__ == "__main__": unittest.main()
