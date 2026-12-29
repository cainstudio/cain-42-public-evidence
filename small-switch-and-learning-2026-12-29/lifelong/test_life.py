import os, sys, random, unittest; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import life as L
def world(k, n=60): r = random.Random(k); return [dict(x=[r.gauss(k % 2, .1) for _ in range(7)], e=[10.0 * (j != k) for j in range(4)]) for _ in range(n)]
class T(unittest.TestCase):
    def test_gradient(self):
        n = L.Net(1); d = dict(x=[.3, .2, .1, .5, .4, .9, .1], e=[1, 2, 3, 6]); f = lambda: sum((q - (e - 3) / 10) ** 2 for q, e in zip(n.out(d["x"])[2], d["e"])) / 2; b = n.A[0][2]; h = 1e-5
        n.A[0][2] = b + h; u = f(); n.A[0][2] = b - h; v = f(); n.A[0][2] = b; n.step(d, 1e-6); self.assertAlmostEqual((b - n.A[0][2]) / 1e-6, (u - v) / (2 * h), 4)
    def test_learns_and_forgets(self):
        W = [world(k) for k in range(4)]; W[2] = [dict(d, e=[10., 10., 0., 10.]) for d in W[0]]; G = {}  # world 2 contradicts world 0 on the same inputs
        for a in ("plain", "own net"): L.course(W, (0, 1, 2, 3), a, 1, lambda s, p, a=a: G.__setitem__((a, s), [sum(v) / len(v) for v in L.tab(W, p)]))
        self.assertEqual(G["plain", 0][0], 0); self.assertGreater(G["plain", 2][0], 5)
    def test_keeping_old_streams_helps_when_worlds_are_apart(self):
        W = [world(0), world(1)] + [world(0)] * 2; W[2] = W[3] = W[1]; e = {}
        for a in ("plain", "keep 10"): L.course(W, (0, 1, 2, 3), a, 2, lambda s, p, a=a: e.__setitem__(a, sum(L.tab(W, p)[0])))
        self.assertLessEqual(e["keep 10"], e["plain"])
    def test_sets_do_not_overlap(self): R = [set(range(a, a + n)) for a, n in L.SETS.values()]; self.assertFalse(R[0] & R[1] or R[0] & R[2] or R[1] & R[2])
if __name__ == "__main__": unittest.main()
