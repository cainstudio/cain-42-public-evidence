import os, random, sys, unittest; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import hyper as P
r = random.Random(4); W = [[dict(x=[r.random() for _ in range(7)], e=[0, 0, 0, 0]) for _ in range(30)] for _ in range(4)]
for w in W:
    for d in w: d["e"] = [10 * d["x"][0], 5, 10 * (1 - d["x"][0]), 9]
class T(unittest.TestCase):
    def test_near_levels_are_alike(self):
        h = P.Hyper(W); d = [bin(h.level[0] ^ l).count("1") for l in h.level]; self.assertEqual(d, sorted(d)); self.assertAlmostEqual(d[-1], P.D // 2, delta=2)
    def test_order_does_not_matter(self):
        a, b = P.Hyper(W), P.Hyper(W); X = [d for w in W for d in w]; [a.learn(d, a.code(d["x"])) for d in X]; [b.learn(d, b.code(d["x"])) for d in reversed(X)]
        self.assertTrue(all(abs(p - q) < 1e-6 for m, n in zip(a.mem, b.mem) for p, q in zip(m, n)))
    def test_both_learn_a_simple_world(self):
        h = P.Hyper(W); [h.learn(d, h.code(d["x"])) for w in W for d in w]; S = P.sums(W); S.fit(.1); f = P.av(P.L.tab(W, lambda d: 0))
        self.assertLess(P.av(P.L.tab(W, lambda d: h.pick(h.code(d["x"])))), f); self.assertLess(P.av(P.L.tab(W, S.pick)), f / 5)
if __name__ == "__main__": unittest.main()
