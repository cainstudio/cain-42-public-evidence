"""Own simulation of test 178, written from PLAN.md with own random numbers and own learning code. It cannot give equal numbers, only the same picture.
Not fixed by the plan and chosen here as in the maker's settings: tuned limits and prior weights, shares 25% keyed, lost answers left out (the runner always looks)."""
import functools, json, math, random, statistics as st
from multiprocessing import Pool
T = json.load(open("../tuned.json")); MU0, Q0 = T["base"]; K = 24
def world(r): return [dict(key=r.random() < .25, none=.15 * r.random(), late=.15 * r.random(), mean=r.choice((2, 6, 20, 50))) for _ in range(K)]
def mission(r): return [(r.randrange(K), [(r.random(), r.random()) for _ in range(4)]) for _ in range(r.randint(8, 20))]
def limit(q, mu, eps):                       # search the shortest wait after which the chance of a coming effect is below eps
    lo, hi = 0., 4000.; f = lambda x: q * math.exp(-x / mu) / (1 - q + q * math.exp(-x / mu))
    if f(0) <= eps: return 0.
    for _ in range(34): lo, hi = ((lo + hi) / 2, hi) if f((lo + hi) / 2) > eps else (lo, (lo + hi) / 2)
    return hi
def play(W, m, wait, seen=None):
    """wait(tool) -> units; None = ask at once. seen: list for (tool, delay or None)"""
    clock, double = 0., False
    for t, tries in m:
        w = W[t]; ok = False
        for u, z in tries:
            clock += 1; late = w["none"] <= u < w["none"] + w["late"]; none = u < w["none"]; d = max(1., -w["mean"] * math.log(1 - z))
            if not late and not none: ok = True; break
            if w["key"]: continue
            if seen is not None: seen.append((t, d if late else None))
            x = wait(t)
            if x is None: return "ask", double
            if late and d <= x and clock + d <= 1e9 and not (d > x): clock += d; ok = True; break
            if clock + x > 120: return "ask", double
            clock += x; double |= late
        if not ok or clock > 120: return "ask", double
    return "done", double
def rule(obs, a, eps, lump=False):
    c = {}
    for t, d in obs:
        for k in ("all" if lump else t,): e = c.setdefault(k, [0, 0., 0]); e[0] += d is not None; e[1] += d or 0; e[2] += d is None
    tab = {}
    def f(t):
        k = "all" if lump else t
        if k not in tab: n, s, z = c.get(k, (0, 0., 0)); tab[k] = limit((a * Q0 + n) / (a + n + z), (a * MU0 + s) / (a + n), eps)
        return tab[k]
    return f
def one(i):
    r = random.Random(f"own178 {i}"); W, F = world(r), world(r); E = [mission(r) for _ in range(40)]; obs = {"inherit": [], "foreign": []}
    for a, w in (("inherit", W), ("foreign", F)):
        for g in range(5):
            new = []
            for _ in range(40): play(w, mission(r), rule(obs[a] + new, T[a][1], T[a][0]), new)
            if g == 4 and a == "inherit": last = new
            obs[a] += new
    G = dict(inherit=rule(obs["inherit"], T["inherit"][1], T["inherit"][0]), wiped=rule(last, T["wiped"][1], T["wiped"][0]), average=rule([], 1, T["average"][0]), lump=rule(obs["inherit"], T["lump"][1], T["lump"][0], True), foreign=rule(obs["foreign"], T["foreign"][1], T["foreign"][0]),
             fixed=lambda t: T["fixed"][0], know=functools.lru_cache(None)(lambda t: limit(W[t]["late"] / (W[t]["late"] + W[t]["none"]), W[t]["mean"], T["know"][0])), ask=lambda t: None)
    out = {}
    for a, f in G.items(): O = [play(W, m, f) for m in E]; out[a] = tuple(100 * st.mean(x) for x in zip(*[(-5 if d else e == "done", e == "ask", d) for e, d in O]))
    return out
if __name__ == "__main__":
    with Pool(2) as P: R = P.map(one, range(200), 5)
    for a in R[0]: print(f"{a:8} score {st.mean(r[a][0] for r in R):6.2f} asks {st.mean(r[a][1] for r in R):6.2f} twice {st.mean(r[a][2] for r in R):5.2f}")
    for a, b in (("inherit", "wiped"), ("inherit", "average"), ("inherit", "fixed"), ("inherit", "lump"), ("average", "foreign")): d = [r[a][0] - r[b][0] for r in R]; m, s = st.mean(d), st.stdev(d) / len(d) ** .5; print(f"{a}-{b} {m:+.2f} ({m - 2.67 * s:+.2f} to {m + 2.67 * s:+.2f})")
