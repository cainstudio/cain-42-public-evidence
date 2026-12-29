"""Second count of the choosing exam, separate code. python3 -I second.py count | again PART PARTS
count: chooser, switching and tests written again from PLAN.md. again: every problem of the part made again, solved by a different exact method (table over reachable sums in Python), answers compared."""
import glob, json, math, os, random, sys
H = os.path.dirname(os.path.abspath(__file__)); METHODS = ["by_weight", "by_profit", "lists", "halves", "branch"]; TOP = 500000.0
def data(): return [json.loads(l) for p in glob.glob(H + "/exam-rows-?.jsonl") for l in open(p)]
def cost(r, m): v = r["cost"][m]; return TOP if v is None else (v if v > 1 else 1.0)
def mean(v): v = list(v); return math.fsum(v) / len(v)
def parts(r): return r["name"].split("|")
class Look:
    def __init__(s, T): s.T = T; k = range(9); s.a = [mean(t["x"][i] for t in T) for i in k]; s.b = [math.sqrt(mean((t["x"][i] - s.a[i]) ** 2 for t in T)) or 1.0 for i in k]
    def choose(s, r, skip=None):
        D = []
        for i, t in enumerate(s.T):
            if parts(t)[:3] == parts(r)[:3] or (skip and parts(t)[1] == skip): continue
            D.append((sum(((x - y) / b) ** 2 for x, y, b in zip(r["x"], t["x"], s.b)), i))
        near = [s.T[i] for _, i in sorted(D)[:10]]; e = {m: 10 ** mean(math.log10(cost(t, m)) for t in near) for m in ("lists", "halves", "branch")}
        w, p = r["n"] * r["C"] / 1000, r["n"] * r["P"] * 1.6 / 2000; e["by_weight"] = max(w, 1) if w <= 50000 and r["C"] < 5e7 else TOP; e["by_profit"] = max(p, 1) if p <= 50000 and r["P"] / 2 < 5e7 else TOP
        m = min(METHODS, key=lambda m: e[m]); ok = sum(cost(t, m) <= 3 * min(cost(t, q) for q in METHODS) for t in near); return m, e[m], (ok + 1) / 12
def pay(r, m, t): c = cost(r, m); return c if c <= t else t + 5 * min(cost(r, q) for q in METHODS)
def boot(rows, f, tail):
    G = {}
    for r, v in zip(rows, f): G.setdefault(tuple(parts(r)[:3]), []).append(v)
    d = [mean(v) for v in G.values()]; r = random.Random(99); B = sorted(mean(r.choices(d, k=len(d))) for _ in range(4000)); return mean(d), B[int(4000 * tail)], B[-int(4000 * tail) - 1]
def count():
    A = [r for r in data() if r["answer"] is not None]; pick = lambda k: sorted((r for r in A if r["name"].startswith(f"exam-{k}|")), key=lambda r: r["name"]); N, V, F = pick("narrow"), pick("varied"), pick("fresh"); L = {}
    for nm, T in (("narrow", N), ("varied", V)):
        kinds = sorted({parts(t)[1] for t in T}); C = []
        for k in kinds:          # the plan: set the factor by leaving out one training kind at a time; scale from the remaining kinds
            Z = Look([t for t in T if parts(t)[1] != k]); C += [(t, *Z.choose(t)[:2]) for t in T if parts(t)[1] == k]
        L[nm] = Look(T), min((1, 2, 3, 5, 10, 30), key=lambda f: mean(math.log10(pay(t, m, f * e)) for t, m, e in C))
    tau = min((30, 100, 300, 1000, 3000, 10000), key=lambda t: mean(math.log10(pay(r, "branch", t)) for r in N)); print("factors", L["narrow"][1], L["varied"][1], "branch time", tau); lg = math.log10; S = {k: [] for k in "learned switches varied static conf".split()}
    for r in F:
        m, e, c = L["narrow"][0].choose(r); q, g, _ = L["varied"][0].choose(r); S["learned"].append(lg(cost(r, m))); S["switches"].append(lg(pay(r, m, L["narrow"][1] * e))); S["varied"].append(lg(pay(r, q, L["varied"][1] * g))); S["static"].append(lg(pay(r, "branch", tau))); S["conf"].append(c - (cost(r, m) <= 3 * min(cost(r, x) for x in METHODS)))
    for t, a, b in (("T1", "switches", "learned"), ("T2", "switches", "static"), ("T3", "varied", "switches")): m, lo, hi = boot(F, [x - y for x, y in zip(S[a], S[b])], .00625); print(f"{t} {a} / {b}: {10 ** m:.2f} ({10 ** lo:.2f} to {10 ** hi:.2f})")
    print("T4 confidence minus good: %+.3f (%+.3f to %+.3f)" % boot(F, S["conf"], .00625))
def again(k, n):
    sys.path.insert(0, H); import choose as c; bad = done = 0
    for r in sorted(data(), key=lambda r: r["name"])[k::n]:
        p, w, C = c.problem(r["name"]); assert (len(p), C, sum(p)) == (r["n"], r["C"], r["P"])
        if r["answer"] is None: continue
        S = {0: 0}; o = sorted(range(len(p)), key=lambda i: -p[i] / w[i]); left = sum(p); got = 0; rest = C          # greedy gives a lower bound for pruning
        for i in o:
            if w[i] <= rest: rest -= w[i]; got += p[i]
        for i in o:
            left -= p[i]; T = dict(S)
            for a, v in S.items():
                if a + w[i] <= C and T.get(a + w[i], -1) < v + p[i]: T[a + w[i]] = v + p[i]
            S, top = {}, -1
            for a in sorted(T):
                if T[a] > top: top = T[a]; S[a] = top
            j = o.index(i) + 1; nxt = p[o[j]] / w[o[j]] if j < len(o) else 0; S = {a: v for a, v in S.items() if v + min(left, (C - a) * nxt) + 1e-6 * v >= got}
            if len(S) > 20000: break
        else: done += 1; bad += max(S.values()) != r["answer"]
    print(f"part {k}: solved again {done}, different answers {bad}")
if __name__ == "__main__": count() if sys.argv[1] == "count" else again(int(sys.argv[2]), int(sys.argv[3]))
