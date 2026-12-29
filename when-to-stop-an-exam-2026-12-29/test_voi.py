import math, random, unittest
import numpy as np, voi
class T(unittest.TestCase):
    def test_gain_of_against_simulation(self):
        r = np.random.default_rng(0)
        for m, v, s, k in ((-.1, .04, 1, 16), (.2, .1, .5, 8), (0, .01, 2, 64)):
            d = r.normal(m, math.sqrt(v), 400000); x = r.normal(d, math.sqrt(s / k)); post = (m / v + x * k / s) / (1 / v + k / s)
            self.assertAlmostEqual(np.mean(d * (post > 0)) - max(m, 0), float(voi.gain_of(m, v, s, k)), delta=.0015)
    def test_rules_match_a_plain_second_program(self):
        r = np.random.default_rng(3); D = r.normal(r.normal(-.1, .3, (40, 1)), .8, (40, 24)); idx = np.random.default_rng(5).integers(0, 24, (40, 3, 96)); E = voi.exams(D, 3, 5); P = dict(mu=-.1, tau2=.09, s2=.6, nu=4.); c = .001
        W = voi.value(E, P, c); B = voi.bound(E, -.5, 1.5, 8, 48, .25); F = voi.fixed(E, 16, 2)
        Phi = lambda u: .5 * math.erfc(-u / math.sqrt(2))
        def worth(a, v, s, left):
            best = -1
            for k in (4, 8, 16, 32, 64, 92):
                if k <= left:
                    sd = v / math.sqrt(v + s / k); u = a / sd; best = max(best, sd * math.exp(-u * u / 2) / math.sqrt(2 * math.pi) + a * Phi(u) - max(a, 0) - c * k)
            return best
        for i in range(40):
            for j in range(3):
                x = [float(D[i][t]) for t in idx[i][j]]; w = b = None
                for n in range(4, 97, 4):
                    y = x[:n]; m = sum(y) / n; q = sum((z - m) ** 2 for z in y); t = m / math.sqrt(q / (n - 1) / n); s = (4 * .6 + q) / (4 + n - 1); pr = 1 / .09 + n / s; a = (-.1 / .09 + n * m / s) / pr
                    if w is None and (n == 96 or worth(a, 1 / pr, s, 96 - n) <= 0): w = (a > 0, n)
                    if b is None and n >= 8 and (n == 48 or t > 1.5 or t < -.5): b = (t > 1.5 or (t >= -.5 and t > .25), n)
                    if n == 16: self.assertEqual(bool(F[0][i][j]), t > 2)
                self.assertEqual((bool(W[0][i][j]), int(W[1][i][j])), w); self.assertEqual((bool(B[0][i][j]), int(B[1][i][j])), b)
    def test_no_exam_when_it_costs_too_much_and_long_when_free(self):
        D = np.random.default_rng(1).normal(-.1, 1, (30, 24)); E = voi.exams(D, 2, 1); P = dict(mu=-.1, tau2=.04, s2=1., nu=5.)
        self.assertEqual(voi.value(E, P, 1)[1].max(), 0); self.assertGreaterEqual(voi.value(E, P, 0)[1].min(), 80)  # the last few tasks add less than a float can show
    def test_true_gain_and_price(self):
        D = np.full((1, 24), .5); self.assertAlmostEqual(voi.net(D, np.array([[True]]), np.array([[10.]]), .01)[0, 0], .4); self.assertAlmostEqual(voi.net(D, np.array([[False]]), np.array([[10.]]), .01)[0, 0], -.1)
unittest.main()
