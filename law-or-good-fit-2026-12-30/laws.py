"""laws.py run PART PARTS | report"""
import glob, json, os, random, statistics as st, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dynamics as D
def truth(name, k):
    lib, make, box, dt = D.F[name]; r = random.Random(f"dynamics/{name}/{k}"); f = make(r); d = len(box); t = D.terms(d); q = random.Random(1)
    P = [[q.uniform(-2, 2) for _ in range(d)] for _ in range(300)]; X = [D.value(t, p) for p in P]; Y = [f(p) for p in P]; return [D.lsq(X, [y[i] for y in Y], list(range(len(t)))) for i in range(d)]
def one(name, k):
    calls = []; old = D.model; D.model = lambda c, t: (calls.append(c), old(c, t))[1]
    try: row = D.system(name, k)
    finally: D.model = old
    row["law"] = calls[16]; row["true"] = truth(name, k) if D.F[name][0] else None; return row
if sys.argv[1] == "run":
    p, q = int(sys.argv[2]), int(sys.argv[3]); J = [(n, k) for k in range(10) for n in D.F][p::q]
    with open(f"laws-{p}.jsonl", "x") as o:
        for n, k in J: o.write(json.dumps(one(n, k)) + "\n"); o.flush()
else:
    R = [json.loads(l) for p in sorted(glob.glob("laws-*.jsonl")) for l in open(p)]; O = {(r["system"], r["draw"]): r for r in map(json.loads, open("old_rows.jsonl"))}
    assert len(R) == 140 and all(O[r["system"], r["draw"]]["tests"] == r["tests"] and O[r["system"], r["draw"]]["cut"] == r["cut"] for r in R); print("140 systems, all errors equal the published rows")
    e = lambda r, new: st.mean(t["found"] for t in r["tests"] if t["new"] == new)
    for r in R:
        r["use"], r["odd"] = e(r, False), e(r, True)
        if r["inside"]:
            a = [{i for i, v in enumerate(c) if v} for c in r["law"]]; b = [{i for i, v in enumerate(c) if abs(v) > .005} for c in r["true"]]
            r["lost"] = sum(len(y - x) for x, y in zip(a, b)); r["false"] = sum(len(x - y) for x, y in zip(a, b)); r["ok"] = a == b
            r["off"] = max(abs(c[i] / g[i] - 1) for c, g, s in zip(r["law"], r["true"], b) for i in s) if r["ok"] else None
    I = [r for r in R if r["inside"]]; X = [r for r in R if not r["inside"]]; good = [r for r in I if r["use"] < .1]
    print("(a) law found", sum(r["ok"] for r in I), "of", len(I)); print("(b) predict well at usual starts", len(good), "; of these wrong law", sum(not r["ok"] for r in good))
    for n in dict.fromkeys(r["system"] for r in I):
        S = [r for r in I if r["system"] == n]; m = lambda v: f"{st.mean(v):.3f}" if v else "  -  "
        print(f"  {n:9s} law {sum(r['ok'] for r in S):2d}/10  lost {sum(r['lost'] for r in S):2d} false {sum(r['false'] for r in S):3d}  true terms {sum(len([v for v in c if abs(v) > .005]) for r in S for c in r['true'])/10:.1f}  cuts {sorted(r['cut'] for r in S)}  unusual start: right law {m([r['odd'] for r in S if r['ok']])}, wrong {m([r['odd'] for r in S if not r['ok']])}")
    for w, S in (("right", [r for r in I if r["ok"]]), ("wrong", [r for r in I if not r["ok"]])): print(f"(c) {w} law: {len(S)}, mean error usual {st.mean(r['use'] for r in S):.3f}, unusual {st.mean(r['odd'] for r in S):.3f}, median unusual {st.median(r['odd'] for r in S):.3f}, well at unusual {sum(r['odd'] < .1 for r in S)}")
    G = [r for r in good if r["odd"] >= .1]; print("    well at usual, not at unusual:", len(G), "; wrong law", sum(not r["ok"] for r in G))
    print("(d) terms lost", sum(r["lost"] for r in I), "false kept", sum(r["false"] for r in I), "; wrong only by false terms", sum(r["lost"] == 0 and r["false"] > 0 for r in I), "; worst coefficient of right laws, median", f"{st.median(r['off'] for r in I if r['ok']):.3f}")
    print("(e) out of reach: predict well at usual starts", sum(r["use"] < .1 for r in X), "of", len(X), "; at unusual", sum(r["odd"] < .1 for r in X), {n: sum(r["use"] < .1 for r in X if r["system"] == n) for n in dict.fromkeys(r["system"] for r in X)})
