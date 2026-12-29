import json, math, unittest
import numpy as np, learn as L, voi as V
P = dict(mu=-.15, tau2=.035, s2=.75, nu=2.7)
def world(mu, sd, noise, seeds=4, seed=0, n=60):
    r = np.random.default_rng(seed); C = np.repeat(np.arange(seeds), n); D = r.normal(r.normal(mu, sd, (len(C), 1)), noise, (len(C), 64)); return L.exams(D, L.streams(C, D, 1), 2)
class T(unittest.TestCase):
    def test_without_learning_it_is_the_old_rule(self):
        E = world(-.1, .2, .8); a, n, _ = L.learning(E, P, 1e9, 0); b, k = V.value(L.flat(E), P, L.PRICE); self.assertTrue(np.array_equal(a.reshape(b.shape), b) and np.array_equal(n.reshape(k.shape), k))
    def test_beliefs_move_towards_the_truth(self):
        for mu, sd, noise in ((-.1, .2, 2.4), (.1, .2, .8), (-.3, .1, .4)):
            _, _, (m, t, s) = L.learning(world(mu, sd, noise), P, 4, 5); self.assertLess(abs(np.log(s.mean() / noise ** 2)), abs(math.log(.75 / noise ** 2)) + .1); self.assertLess(abs(m.mean() - mu), abs(-.15 - mu) + .05)
    def test_never_sees_the_truth_or_the_future(self):
        E = world(0, .2, .8); a, n, _ = L.learning(E, P, 4, 5); self.assertTrue(np.array_equal(a, L.learning((E[0] * 0 + 9, *E[1:]), P, 4, 5)[0]))
        m, q = E[1].copy(), E[2].copy(); m[:, 20:] = 5; b, k, _ = L.learning((E[0], m, q), P, 4, 5); self.assertTrue(np.array_equal(a[:, :20], b[:, :20]) and np.array_equal(n[:, :20], k[:, :20]))
        used = NS_index(n[:, 7]); m = E[1].copy(); late = np.arange(24)[None, None] > used[..., None]; m[:, 7][late] = 7.; b, k, _ = L.learning((E[0], m, E[2]), P, 4, 5); self.assertTrue(np.array_equal(n[:, 7][used >= 0], np.minimum(k[:, 7], n[:, 7])[used >= 0]))
    def test_plain_second_program(self):
        E = world(-.05, .2, 1.2, 2); a, n, _ = L.learning(E, P, 4, 5); Phi = lambda u: .5 * math.erfc(-u / math.sqrt(2))
        def w(a, v, s, left):
            b = -1
            for k in L.KS:
                if k <= left: sd = v / math.sqrt(v + s / k); u = a / sd; b = max(b, sd * math.exp(-u * u / 2) / math.sqrt(2 * math.pi) + a * Phi(u) - max(a, 0) - L.PRICE * k)
            return b
        for s in range(2):
            for r in range(3):
                mu, tau, s0, H = P["mu"], P["tau2"], P["s2"], []
                for i in range(L.LEN):
                    must = i % 5 == 0
                    if not must and w(mu, tau, s0, 96) <= 0: self.assertEqual((bool(a[s, i, r]), n[s, i, r]), (mu > 0, 0)); continue
                    for j in range(24):
                        c = 4 * j + 4; q = E[2][s, i, r, j]; v = (P["nu"] * s0 + q) / (P["nu"] + c - 1); z = 1 / tau + c / v; b = (mu / tau + c * E[1][s, i, r, j] / v) / z
                        if c == 96 or (w(b, 1 / z, v, 96 - c) <= 0 and not (must and j == 0)): break
                    self.assertEqual((bool(a[s, i, r]), n[s, i, r]), (b > 0, c)); H.append((b, 1 / z, q / (c - 1))); N = 4 + len(H)
                    mu = (4 * P["mu"] + sum(h[0] for h in H)) / N; tau = max((4 * (P["tau2"] + P["mu"] ** 2) + sum(h[1] + h[0] ** 2 for h in H)) / N - mu ** 2, 1e-4); s0 = (4 * P["s2"] + sum(h[2] for h in H)) / N
def NS_index(n): return (n / 4).astype(int) - 1
unittest.main()
