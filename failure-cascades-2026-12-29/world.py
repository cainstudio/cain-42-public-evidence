"""The simulated networks of the exam: made from their names, so anybody gets the same ones. Needs numpy. Taken unchanged from the frozen program; the learning part is not included."""
import random
import numpy as np
N, SMALL, BIG, LOGS, PROTECT = 50, (1, 2, 3, 4, 5, 6), (8, 10, 12, 15, 18, 22), 480, 4
SHAPES = ("random", "hubs", "small world", "clusters")
def network(r, shape):
    A = np.zeros((N, N), bool)
    if shape == "random": E = [(i, j) for i in range(N) for j in range(i) if r.random() < 10 / N]
    if shape == "hubs":
        E = [(i, j) for i in range(6) for j in range(i)]; ends = [v for e in E for v in e]
        for i in range(6, N):
            for j in {r.choice(ends) for _ in range(5)}: E.append((i, j)); ends += [i, j]
    if shape == "small world": E = [(i, (i + d) % N if r.random() > .1 else r.randrange(N)) for i in range(N) for d in (1, 2, 3, 4, 5)]
    if shape == "clusters": E = [(i, j) for i in range(N) for j in range(i) if r.random() < (.7 if i // 10 == j // 10 else .1)]
    for i, j in E:
        if i != j: A[i, j] = A[j, i] = True
    return A
class System:
    """threshold: a node fails when enough of its neighbours have failed together. contagion: every failed neighbour passes it on alone, once, with a fixed chance."""
    def __init__(s, name):
        r = random.Random(name); s.shape, s.rule = name.split("|")[1:3]; s.A = network(r, s.shape); g = np.random.default_rng(r.randrange(2 ** 62)); s.phi = g.uniform(.3, .5, N); s.p = r.uniform(.03, .08); s.g = g
    def spread(s, start, safe=None, g=None):
        """start: runs x N; returns the list of states over time"""
        g = g or s.g; S = start.copy(); new = S.copy(); T = [S.copy()]; ok = np.ones(N, bool) if safe is None else ~safe; d = np.maximum(s.A.sum(1), 1); S &= ok; new &= ok; T = [S.copy()]
        for _ in range(60):
            if s.rule == "threshold": hit = (S.astype(float) @ s.A.T.astype(float)) / d >= s.phi; fail = hit & (g.random(S.shape) < .9)
            else: fail = g.random(S.shape) < 1 - (1 - s.p) ** (new @ s.A.T.astype(float)); hit = new
            new = fail & ~S & ok; S = S | new; T.append(S.copy())
            if not new.any() and not (hit & ~S & ok).any(): break
            if s.rule == "contagion" and not new.any(): break
        return T
def shocks(g, sizes, n): X = np.zeros((n, N), bool); [X.__setitem__((i, g.choice(N, sizes[i % len(sizes)], replace=False)), True) for i in range(n)]; return X
