import os, random, sys, unittest; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import science as S
def world(seed, n, real): r = random.Random(seed); X = [[r.random() for _ in range(7)] for _ in range(n)]; return [[i, x, [5 + r.gauss(0, 1), 9 + r.gauss(0, 1), 5.6 + r.gauss(0, 1) - (3 if real and x[2] > .7 else 0) + (.9 if real else 0), 20]] for i, x in enumerate(X)]
class T(unittest.TestCase):
    def test_p(self): self.assertAlmostEqual(S.p_less([-1, 1, -1, 1]), .5); self.assertLess(S.p_less([-2, -1, -3, -2.5]), .001); self.assertGreater(S.p_less([2, 1, 3, 2.5]), .99)
    def test_finds_a_planted_exception(self):
        P = S.Truth(world(1, 5000, True)); K = S.refute(S.ten(S.sentences(world(2, 300, True)), 2), world(3, 300, True), .005); self.assertTrue(K); self.assertTrue(all(P(h) for h in K)); self.assertIn((2, 0, 2, True), [(a, b, c[0], c[2]) for a, b, c in K])
    def test_nothing_to_find(self):
        P = S.Truth(world(4, 5000, False)); n = {a: 0 for a in S.ARMS}
        for i in range(20):
            for a, v in S.investigate(world(100 + i, 120, False)).items(): n[a] += sum(not P(h) for h in v)
        self.assertLessEqual(n["try to refute"], 3); self.assertGreaterEqual(n["search and report"], n["try to refute"])
    def test_only_exceptions(self): D = world(5, 200, True); m = [sum(d[2][j] for d in D) for j in range(4)]; self.assertTrue(all(m[b] < m[a] for _, a, b, _ in S.sentences(D)))
if __name__ == "__main__": unittest.main()
