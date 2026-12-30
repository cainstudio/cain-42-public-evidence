"""python3 twin.py ROWS... : the twin sees only the BASE run of each system, never its kind, and foretells the mean time in the system after each change."""
import heapq, json, math, sys, numpy as np
CH = dict(base=(3, 1.0), more=(3, 1.4), fewer=(2, 1.0), double=(6, 2.0)); N = 300
def sim(A, S, c, kind, p):
    """own event model: returns start, end, busy at start"""
    n = len(A); free = [0.] * c; heapq.heapify(free); running, lock, pend = [], 0., []; st, en, bz = np.zeros(n), np.zeros(n), np.zeros(n)
    if kind != "lock":
        for j in range(n):
            t = max(A[j], heapq.heappop(free))
            while running and running[0] <= t: heapq.heappop(running)
            b = len(running) + 1; d = S[j] * (1 + p * (b - 1)) if kind == "slow" else S[j]
            st[j], en[j], bz[j] = t, t + d, b; heapq.heappush(running, t + d); heapq.heappush(free, t + d)
        return st, en, bz
    ev = [(a, 0, j) for j, a in enumerate(A)]; heapq.heapify(ev); wait, idle, h = [], c, 0
    while ev:                                                                        # 0 arrives, 1 asks for the lock, 2 is done
        t, k, j = heapq.heappop(ev)
        if k == 0: wait.append(j)
        elif k == 1: lock = max(lock, t) + S[j] * p; heapq.heappush(ev, (lock, 2, j))
        else: en[j] = t; idle += 1
        while idle and h < len(wait): i = wait[h]; h += 1; idle -= 1; st[i] = t; bz[i] = c - idle; heapq.heappush(ev, (t + S[i] * (1 - p), 1, i))
    return st, en, bz
def look(A, st, en, bz):
    d, r = en - st, en - A; m = d.mean(); return np.array([math.log(m)] + [math.log(d[bz == b].mean() / m) if (bz == b).sum() > 5 else 0. for b in (1, 2, 3)] + [math.log(r.mean()), math.log(np.quantile(r, .9)), math.log((st - A).mean() + 1e-3)])
CAND = [("plain", 0)] + [("lock", f) for f in (.1, .2, .3, .4, .5)] + [("slow", a) for a in (.07, .14, .21, .28, .35)]
def fit(R, rng, reps=16):
    A, st, en, bz = np.array(R).T; o = look(A, st, en, bz); d = en - st; best = []
    for k, p in CAND:
        scale = 1.
        for turn in range(3):
            L = []
            for _ in range(reps if turn == 2 else 5): S = rng.choice(d, N) * scale; L.append(look(A, *sim(A, S, 3, k, p)))
            L = np.array(L)
            if turn < 2: scale *= math.exp(o[0] - L[:, 0].mean())
        z = (o - L.mean(0)) / (L.std(0) + .03); best.append((float((z[1:4] ** 2).sum() + (z[4:] ** 2).sum() / 2), k, p, scale, float(np.abs(z[4:]).max())))
    return d, best
def tell(d, rate, change, k, p, scale, rng, reps=40):
    c, x = CH[change]; v = []
    for _ in range(reps): A = np.cumsum(rng.exponential(1 / (rate * x), N)); st, en, _ = sim(A, rng.choice(d, N) * scale, c, k, p); v.append(math.log((en - A).mean()))
    return float(np.mean(v)), float(np.std(v))
def formula(m, cv2, lam, c):                                                         # textbook: Erlang C with the Allen-Cunneen correction
    u = lam * m; r = u / c
    if r >= .98: r = .98; u = r * c
    top = u ** c / math.factorial(c) / (1 - r); pw = top / (sum(u ** i / math.factorial(i) for i in range(c)) + top); return m + pw * m / (c * (1 - r)) * (1 + cv2) / 2
def main(files):
    for f in files:
        for l in open(f):
            q = json.loads(l); s = q["system"]; rng = np.random.default_rng(1160 + s["id"]); B = q["runs"]["base"]; A, st, en, bz = np.array(B).T; r = en - A; rate = N / A[-1]; d, best = fit(B, rng)
            plain = best[0]; pick = min(best); base = math.log(r.mean()); X = np.array([(A[max(0, j - 9):j + 1][-1] - A[max(0, j - 9)]) for j in range(9, N)]); g = 9 / np.maximum(X, 1e-4); b1, b0 = np.polyfit(np.log(g), np.log(r[9:]), 1)
            for c in ("more", "fewer", "double"):
                w, x = CH[c]; T = np.array(q["runs"][c]); true = math.log((T[:, 2] - T[:, 0]).mean()); m1, s1 = tell(d, rate, c, "plain", 0, 1., rng); m2, s2 = tell(d, rate, c, *pick[1:4], rng); real = dict(plain=("plain", 0), lock=("lock", s["f"]), slow=("slow", s["a"]), pause=("plain", 0))[s["kind"]]
                Q = s["mean"] * rng.lognormal(-s["sigma"] ** 2 / 2, s["sigma"], 4000); m3 = tell(Q, 3 * s["load"] / s["mean"], c, *real, 1., rng)[0] if s["kind"] != "pause" else None
                print(json.dumps(dict(id=s["id"], kind=s["kind"], change=c, true=true, same=base, formula=math.log(formula(d.mean(), d.var() / d.mean() ** 2, rate * x, w)), correlation=base + b1 * math.log(x * 3 / w), plain=m1, plain_sd=s1, chosen=m2, chosen_sd=s2, told=m3, choice=pick[1], alarm=pick[4], alarm_plain=plain[4], fit=pick[0])), flush=True)
if __name__ == "__main__": main(sys.argv[1:])
