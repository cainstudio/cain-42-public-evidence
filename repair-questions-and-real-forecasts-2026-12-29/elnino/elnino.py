"""elnino.py train | exam | report   (see PLAN.md)   real records: sea temperature (Nino 3.4) and warm water volume, NOAA"""
import json, math, os, random, statistics as st, sys
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../dynamics"); import dynamics as D
T = {int(a[0]) * 100 + int(a[1]): float(a[9]) for a in (l.split() for l in open(H + "/nino.txt")) if a and a[0].isdigit()}; W = {int(a[0]): float(a[2]) / 1e14 for a in (l.split() for l in open(H + "/wwv.txt")) if len(a) == 3 and a[0].isdigit() and len(a[0]) == 6}
M = sorted(set(T) & set(W)); S = [(T[m], W[m]) for m in M]; assert all((b // 100 * 12 + b % 100) - (a // 100 * 12 + a % 100) == 1 for a, b in zip(M, M[1:]))
N = sum(m < 200501 for m in M); LEADS = (3, 6, 9); t = D.terms(2); SPAN = 3; dt = 1.
def rows(B):
    out = []
    for w in B:
        V = [D.value(t, s) for s in w]
        for i in range(len(w) - SPAN): out.append(([sum(V[j][q] for j in range(i, i + SPAN + 1)) - (V[i][q] + V[i + SPAN][q]) / 2 for q in range(len(t))], [w[i + SPAN][q] - w[i][q] for q in range(2)]))
    return out
def go(f, s, n): return [(4., 0.) if x is None else (max(-4., min(4., x[0])), x[1]) for x in D.walk(f, s, dt, n, 4)]
def fit(B, cut): return D.find(rows(B), t, 2, cut)
def learn(X):
    B = [X[i:i + 60] for i in range(0, len(X), 60)]
    def loss(cut):
        e = []
        for i, b in enumerate(B): f = D.model(fit(B[:i] + B[i + 1:], cut), t); e += [(go(f, b[j], 6)[6][0] - b[j + 6][0]) ** 2 for j in range(len(b) - 6)]
        return st.mean(e)
    L = {c: loss(c) for c in (0., .02, .05, .1, .2, .4)}; cut = min(L, key=L.get); r = random.Random("elnino"); eq = fit(B, cut); lin = [i for i, c in enumerate(t) if len(c) < 2]; R = rows(B); line = []
    for q in range(2): w = D.lsq([x[0] for x in R], [x[1][q] for x in R], lin); c = [0.] * len(t); [c.__setitem__(i, v) for i, v in zip(lin, w)]; line.append(c)
    damp = {}
    for k in LEADS: x = [a[0] for a in X[:-k]]; y = [a[0] for a in X[k:]]; mx, my = st.mean(x), st.mean(y); b = sum((p - mx) * (q - my) for p, q in zip(x, y)) / sum((p - mx) ** 2 for p in x); damp[k] = (my - b * mx, b)
    return {"loss": L, "cut": cut, "eq": eq, "line": line, "damp": damp, "many": [fit([r.choice(B) for _ in B], cut) for _ in range(11)], "sd": [st.pstdev(a[i] for a in X) for i in (0, 1)]}
def forecast(m, X, s):
    a = go(D.model(m["eq"], t), s, 9); b = go(D.model(m["line"], t), s, 9); E = [go(D.model(e, t), s, 9) for e in m["many"]]; near = sorted(range(len(X) - 9), key=lambda i: sum(((X[i][q] - s[q]) / m["sd"][q]) ** 2 for q in (0, 1)))[:10]
    return {k: {"found": a[k][0], "straight line": b[k][0], "similar past": s[0] + st.mean(X[i + k][0] - X[i][0] for i in near), "fades away": m["damp"][k][0] + m["damp"][k][1] * s[0], "stays as it is": s[0], "average": 0., "doubt": st.mean(abs(e[k][0] - a[k][0]) for e in E)} for k in LEADS}
def show(m): return ["; ".join(["dT/dt =", "dW/dt ="][q] + " " + " ".join(f"{v:+.3f}{'*'.join('TW'[i] for i in c) and '*' + '*'.join('TW'[i] for i in c)}" for v, c in zip(e, t) if v) for q, e in enumerate(m["eq"]))]
A = ("found", "straight line", "similar past", "fades away", "stays as it is", "average")
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "train":
        X = S[:N][:240]; m = learn(X); print("only 1980 to 1999 used for learning, 2000 to 2004 for a look; cut", m["cut"], show(m)); Y = S[:N]
        for k in LEADS: print(k, {a: round(st.mean(abs(forecast(m, X, Y[i])[k][a] - Y[i + k][0]) for i in range(240, N - k)), 3) for a in A})
    elif c == "exam":
        X = S[:N]; m = learn(X); json.dump({"cut": m["cut"], "equations": show(m), "loss": m["loss"]}, open(H + "/model.json", "w"), indent=1)
        with open(H + "/rows.jsonl", "x") as f:
            for i in range(N, len(S) - 3): F = forecast(m, X, S[i]); [f.write(json.dumps({"start": M[i], "lead": k, "truth": S[i + k][0], **F[k]}) + "\n") for k in LEADS if i + k < len(S)]
    else:
        R = [json.loads(l) for l in open(H + "/rows.jsonl")]; print("learned on", N, "months to 2004;", json.load(open(H + "/model.json"))["equations"][0]); r = random.Random(50); Y = lambda x: x["start"] // 100 // 2
        for k in LEADS: Q = [x for x in R if x["lead"] == k]; print(f"  {k} months ahead, {len(Q)} forecasts, mean error in degrees:", "  ".join(f"{a} {st.mean(abs(x[a] - x['truth']) for x in Q):.3f}" for a in A))
        def boot(D, g):
            K = sorted(D); B = sorted(g([v for y in r.choices(K, k=len(K)) for v in D[y]]) for _ in range(4000)); return g([v for y in K for v in D[y]]), B[33], B[-34]
        for n, k, b in (("R1 6 months: found - fades away", 6, "fades away"), ("R2 6 months: found - similar past", 6, "similar past")):
            D_ = {}; [D_.setdefault(Y(x), []).append(abs(x["found"] - x["truth"]) - abs(x[b] - x["truth"])) for x in R if x["lead"] == k]; m, lo, hi = boot(D_, st.mean); print(f"{n:60s} {m:+.3f} ({lo:+.3f} to {hi:+.3f})", "yes" if hi < 0 else "not shown")
        D_ = {}; [D_.setdefault(Y(x), []).append((x["doubt"], abs(x["found"] - x["truth"]) > .75)) for x in R if x["lead"] == 6]; m, lo, hi = boot(D_, D.auc); print(f"{'R3 6 months: doubt warns of an error above 0.75 degrees':60s} {m:.3f} ({lo:.3f} to {hi:.3f})", "yes" if lo > .5 else "not shown")
