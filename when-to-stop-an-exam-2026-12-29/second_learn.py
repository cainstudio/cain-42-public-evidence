"""Second check of the learning rule, plain Python without numpy and with its own random order and exams. Usage: second_learn.py WORLD REPEATS -> one JSON line"""
import json, math, random, statistics as St, sys
S = json.load(open("LEARN.json")); P = S["prior"]; W, PROBE = S["learn"]; lo, hi, start, top, z = S["bound"]; c = .0003
WORLDS = [("as it is", 1, 0.), ("noise x1.5", 1.5, 0.), ("noise x3", 3, 0.), ("noise x0.4", .4, 0.), ("gains -0.15", 1, -.15), ("gains +0.15", 1, .15)]
Phi = lambda u: .5 * math.erfc(-u / math.sqrt(2))
def worth(a, v, s, left):
    b = -1
    for k in (4, 8, 16, 32, 64, 92):
        if k <= left: sd = v / math.sqrt(v + s / k); u = a / sd; b = max(b, sd * math.exp(-u * u / 2) / math.sqrt(2 * math.pi) + a * Phi(u) - max(a, 0) - c * k)
    return b
def looks(x):
    out = []; s = q = 0
    for i, v in enumerate(x, 1):
        s += v; q += v * v
        if i % 4 == 0: out.append((i, s / i, max(q - s * s / i, 0)))
    return out
def exam(L, mu, tau, s0, must):
    if not must and worth(mu, tau, s0, 96) <= 0: return mu > 0, 0, None
    for n, m, q in L:
        s = (P["nu"] * s0 + q) / (P["nu"] + n - 1); w = 1 / tau + n / s; a = (mu / tau + n * m / s) / w
        if n == 96 or (not (must and n == 4) and worth(a, 1 / w, s, 96 - n) <= 0): return a > 0, n, (a, 1 / w, q / (n - 1))
def limits(L):
    for n, m, q in L:
        t = m / math.sqrt(max(q / (n - 1) / n, 1e-12))
        if n >= start and (t < lo or t > hi or n >= top): return t > hi or (t >= lo and t > z), n
name, k, g = WORLDS[int(sys.argv[1])]; rnd = random.Random("d45/second_learn/" + name); out = {}
for seed in range(9101, 9125):
    D = [d for d in json.load(open(f"new/{seed}.json"))["d"] if any(d)]; r = {x: [] for x in ("learning", "not learning", "limits", "never")}
    for _ in range(int(sys.argv[2])):
        order = rnd.sample(D, 40) if len(D) >= 40 else [rnd.choice(D) for _ in range(40)]; H = []; mu, tau, s0 = P["mu"], P["tau2"], P["s2"]
        for i, d in enumerate(order):
            mean = sum(d) / len(d); d = [mean + g + k * (v - mean) for v in d]; gain = mean + g; L = looks(rnd.choices(d, k=96))
            a, n, h = exam(L, mu, tau, s0, i % PROBE == 0); r["learning"].append(gain * a - c * n)
            a, n, _ = exam(L, P["mu"], P["tau2"], P["s2"], False); r["not learning"].append(gain * a - c * n)
            a, n = limits(L); r["limits"].append(gain * a - c * n); r["never"].append(0.)
            if h: H.append(h); N = W + len(H); mu = (W * P["mu"] + sum(x[0] for x in H)) / N; tau = max((W * (P["tau2"] + P["mu"] ** 2) + sum(x[1] + x[0] ** 2 for x in H)) / N - mu ** 2, 1e-4); s0 = (W * P["s2"] + sum(x[2] for x in H)) / N
    out[seed] = {x: St.mean(v) for x, v in r.items()}
print(json.dumps({"world": name, "seeds": out}))
