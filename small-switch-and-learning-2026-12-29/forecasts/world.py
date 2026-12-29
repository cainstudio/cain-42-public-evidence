"""world.py tune | exam | report | live HOURS | score   (see PLAN.md)"""
import datetime as dt, glob, hashlib, json, math, os, random, subprocess, sys, time
H = os.path.dirname(os.path.abspath(__file__)); NAMES = ["cpu", "load", "memory", "writes"]; HOR = [1, 6, 36]; STEP = 600; DAY = 144
def day(d): return int(dt.datetime(2026, 12, d, tzinfo=dt.timezone.utc).timestamp()) // STEP
def read(files):
    T = {}
    for f in files:
        for flag, name, col, fn in (("-u", "cpu", "%idle", lambda x: 100 - x), ("-q", "load", "ldavg-1", math.log1p), ("-r", "memory", "%memused", lambda x: x), ("-b", "writes", "bwrtn/s", math.log1p)):
            out = subprocess.run(["sadf", "-d", "-U", f, "--", flag], capture_output=True, text=True).stdout; head = None
            for line in out.splitlines():
                p = line.lstrip("# ").split(";")
                if line.startswith("#"): head = p; continue
                if head is None or len(p) != len(head): continue
                r = dict(zip(head, p))
                if r.get("CPU", "-1") not in ("-1", "all"): continue
                T.setdefault(name, {})[round(int(r["timestamp"]) / STEP)] = fn(float(r[col]))
    return T
def grid(T, a, b):
    X, real = {}, {}
    for n in NAMES:
        v, xs, ok = None, [], []
        for t in range(a, b):
            ok.append(t in T[n]); v = T[n].get(t, v); xs.append(v)
        first = next(x for x in xs if x is not None); X[n] = [first if x is None else x for x in xs]; real[n] = ok
    return X, real
def solve(A, b):
    n = len(b); M = [r[:] + [v] for r, v in zip(A, b)]
    for i in range(n):
        k = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[k] = M[k], M[i]
        for r in range(n):
            if r != i:
                f = M[r][i] / M[i][i]; M[r] = [x - f * y for x, y in zip(M[r], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]
LAG = [0, 1, 2, 5]
def feats(x, t, h): return [1.0] + [x[t - l] if t >= l else x[0] for l in LAG] + [x[t + h - DAY] if t + h >= DAY else x[t]]
def fit(x, t, h):
    F = [(feats(x, s, h), x[s + h]) for s in range(5, t - h + 1)]
    if len(F) < 60: return None
    m = len(F[0][0]); A = [[sum(f[i] * f[j] for f, _ in F) + (1.0 if i == j and i else 1e-6 if i == j else 0) for j in range(m)] for i in range(m)]
    return solve(A, [sum(f[i] * y for f, y in F) for i in range(m)])
PARTS = ["last value", "mean of 6 hours", "yesterday", "halfway", "linear"]
def parts(x, h, upto=None):
    """forecast of every part at every origin t, for t+h; uses x[0..t] only"""
    out, w = [], None
    for t in range(upto or len(x)):
        if t % 36 == 0: w = fit(x, t, h)
        l = x[t]; q = x[max(0, t - 35):t + 1]; m = sum(q) / len(q); y = x[t + h - DAY] if t + h >= DAY else l
        out.append([l, m, y, (l + m) / 2, sum(a * b for a, b in zip(w, feats(x, t, h))) if w else l])
    return out
def fuse(P, x, h, sharp, keep, scale):
    out, E = [], [0.0] * len(PARTS); n = 0.0
    for t, p in enumerate(P):
        s = t - h
        if s >= 0: E = [keep * e + abs(q - x[t]) / scale for e, q in zip(E, P[s])]; n = keep * n + 1
        e = [v / n if n else 0 for v in E]; lo = min(e); w = [math.exp(-sharp * (v - lo)) for v in e]; z = sum(w)
        out.append(sum(a * b for a, b in zip(w, p)) / z)
    return out
def quant(v, q): v = sorted(v); return v[min(len(v) - 1, max(0, math.ceil(q * (len(v) + 1)) - 1))]
def ranges(F, x, h, fixed):
    """self-correcting half widths: last day's known errors at a level moved by hits and misses"""
    out, a, err = [], 0.8, []
    for t in range(len(F)):
        s = t - h
        if s >= 0:
            e = abs(F[s] - x[t]); a = min(0.995, max(0.3, a + 0.02 * ((e > out[s]) - 0.2))); err.append(e)
        out.append(quant(err[-DAY:], a) if len(err) >= 36 else fixed)
    return out
def wink(f, w, y): return 2 * w + (2 / 0.2) * max(0, abs(y - f) - w)
def days(): return sorted(glob.glob("/var/log/sysstat/sa2[1-8]"))
def tune():
    X, R = grid(read(days()[:3]), day(21), day(24)); N = DAY * 3; C = {}
    for h in HOR:
        P = {n: parts(X[n], h) for n in NAMES}; O = [t for t in range(DAY, N - h)]
        sc = {n: sum(abs(X[n][t] - X[n][t + h]) for t in O if R[n][t + h]) / sum(R[n][t + h] for t in O) for n in NAMES}
        def loss(G): return sum(sum(abs(G[n][t] - X[n][t + h]) for t in O if R[n][t + h]) / sum(R[n][t + h] for t in O) / sc[n] for n in NAMES) / 4
        one = {p: loss({n: [r[i] for r in P[n]] for n in NAMES}) for i, p in enumerate(PARTS)}
        best = min(((loss({n: fuse(P[n], X[n], h, s, k, sc[n]) for n in NAMES}), s, k) for s in (1, 3, 10, 30) for k in (0.9, 0.97, 0.99, 0.997)))
        G = {n: fuse(P[n], X[n], h, best[1], best[2], sc[n]) for n in NAMES}
        C[h] = dict(scale=sc, single=min(one, key=one.get), parts=one, fused=best[0], sharp=best[1], keep=best[2], fixed={n: quant([abs(G[n][t] - X[n][t + h]) for t in O if R[n][t + h]], 0.8) for n in NAMES})
    json.dump(C, open(H + "/CHOSEN.json", "w"), indent=1); print(json.dumps(C, indent=1))
def rows(X, R, C, a, b):
    out = []
    for h in HOR:
        c = C[str(h)]
        for n in NAMES:
            x = X[n]; P = parts(x, h); F = fuse(P, x, h, c["sharp"], c["keep"], c["scale"][n]); W = ranges(F, x, h, c["fixed"][n])
            for t in range(a - h, b - h):
                if R[n][t + h]: out.append(dict(h=h, series=n, t=t + h, y=x[t + h], parts=P[t], fused=F[t], width=W[t], fixed=c["fixed"][n], scale=c["scale"][n]))
    return out
def exam():
    X, R = grid(read(days()), day(21), day(29)); C = json.load(open(H + "/CHOSEN.json"))
    with open(H + "/rows.jsonl", "x") as f:
        for r in rows(X, R, C, DAY * 3, DAY * 8): f.write(json.dumps(r) + "\n")
def report():
    C = json.load(open(H + "/CHOSEN.json")); D = [json.loads(l) for l in open(H + "/rows.jsonl")]; rnd = random.Random(36)
    def line(name, d, p=True):
        B = {}
        for (n, t), v in d.items(): B.setdefault(t // 36, {}).setdefault(n, []).append(v)
        B = list(B.values())
        def mean(S): return sum(sum(sum(b.get(n, [])) for b in S) / max(1, sum(len(b.get(n, [])) for b in S)) for n in NAMES) / 4
        m = mean(B); z = sorted(mean(rnd.choices(B, k=len(B))) for _ in range(5000)); lo, hi = z[41], z[-42]
        print(f"{name:52s} {m:+.3f} ({lo:+.3f} to {hi:+.3f}) {'better' if hi < 0 else 'worse' if lo > 0 else 'not shown'}")
    for h in HOR:
        Q = [r for r in D if r["h"] == h]; 
        def avg(f): return sum(sum(f(r) for r in Q if r["series"] == n) / sum(r["series"] == n for r in Q) for n in NAMES) / 4
        print(f"\nHORIZON {h * 10} minutes, {len(Q)} forecasts" + (" (planned tests)" if h == 6 else " (described only)"))
        b = min(range(len(PARTS)), key=lambda i: avg(lambda r: abs(r["parts"][i] - r["y"]) / r["scale"])); best = PARTS[b]
        for i, p in enumerate(PARTS): print(f"  {p:18s} error {avg(lambda r: abs(r['parts'][i] - r['y']) / r['scale']):.3f}")
        print(f"  {'fused':18s} error {avg(lambda r: abs(r['fused'] - r['y']) / r['scale']):.3f}")
        for k in ("fixed", "width"): print(f"  80% ranges, {'fixed' if k == 'fixed' else 'self-correcting':16s} held {100 * avg(lambda r: abs(r['fused'] - r['y']) <= r[k]):.1f}%  score {avg(lambda r: wink(r['fused'], r[k], r['y']) / r['scale']):.2f}")
        d = lambda f: {(r["series"], r["t"]): f(r) / r["scale"] for r in Q}
        line("W1 fused - last value", d(lambda r: abs(r["fused"] - r["y"]) - abs(r["parts"][0] - r["y"])))
        line(f"W2 fused - {best} (best part, seen afterwards)", d(lambda r: abs(r["fused"] - r["y"]) - abs(r["parts"][b] - r["y"])))
        line("W3 self-correcting - fixed ranges", d(lambda r: wink(r["fused"], r["width"], r["y"]) - wink(r["fused"], r["fixed"], r["y"])))
def live(hours):
    C = json.load(open(H + "/CHOSEN.json")); L = H + "/live.jsonl"
    for k in range(hours):
        old = open(L).read().splitlines() if os.path.exists(L) else []; T = read(sorted(glob.glob("/var/log/sysstat/sa[23][0-9]"))); now = max(T["cpu"]); X, _ = grid(T, day(21), now + 1); r = dict(written=int(time.time()), last=now, before=hashlib.sha256(old[-1].encode()).hexdigest() if old else "", f={})
        for h in HOR:
            c = C[str(h)]
            for n in NAMES:
                x = X[n]; F = fuse(parts(x, h), x, h, c["sharp"], c["keep"], c["scale"][n]); r["f"][f"{n} {h}"] = [now + h, x[-1], F[-1], ranges(F, x, h, c["fixed"][n])[-1]]
        with open(L, "a") as f: f.write(json.dumps(r) + "\n")
        if k + 1 < hours: time.sleep(3600)
def score():
    L = open(H + "/live.jsonl").read().splitlines(); T = read(sorted(glob.glob("/var/log/sysstat/sa[23][0-9]"))); C = json.load(open(H + "/CHOSEN.json")); S = {}
    for i, l in enumerate(L):
        r = json.loads(l); assert r["before"] == (hashlib.sha256(L[i - 1].encode()).hexdigest() if i else ""), "chain broken"
        for k, (t, x, f, w) in r["f"].items():
            n, h = k.split()
            if t in T[n] and r["written"] < t * STEP: y = T[n][t]; s = C[h]["scale"][n]; S.setdefault(int(h), []).append((abs(f - y) / s, abs(x - y) / s, abs(f - y) <= w))
    for h, v in sorted(S.items()): print(f"{h * 10} minutes: {len(v)} live forecasts, fused {sum(a for a, _, _ in v) / len(v):.3f}, last value {sum(b for _, b, _ in v) / len(v):.3f}, range held {100 * sum(c for _, _, c in v) / len(v):.0f}%")
if __name__ == "__main__":
    c = sys.argv[1]; live(int(sys.argv[2])) if c == "live" else {"tune": tune, "exam": exam, "report": report, "score": score}[c]()
