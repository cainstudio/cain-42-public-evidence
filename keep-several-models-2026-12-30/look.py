"""python3 look.py PUBLISHED_FOLDER PART(0..2) > rows-PART.jsonl  |  python3 look.py table rows-*.jsonl   (see LOOK.md)"""
import sys, json, math, gzip, statistics as st
sys.dont_write_bytecode = True
CHG = ("more", "fewer", "double")
def make(folder, part):
    import csv, numpy as np
    sys.path.insert(0, folder); import twin as T
    old = {(int(r["id"]), r["change"]): r for r in csv.DictReader(open(folder + "/forecasts.csv"))}
    for l in gzip.open(f"{folder}/real-{(8, 40, 72)[part]}.jsonl.gz", "rt"):
        q = json.loads(l); s = q["system"]; i = s["id"]; B = q["runs"]["base"]; A = np.array(B)[:, 0]; rate = T.N / A[-1]
        d, best = T.fit(B, np.random.default_rng(1160 + i)); pick = min(best); assert abs(pick[4] - float(old[i, "more"]["alarm"])) < 1e-3, "other fit than published"
        F = []
        for j, b in enumerate(best):
            g = np.random.default_rng([149, i, j]); par = (b[1], b[2], 1. if b[1] == "plain" else b[3]); m0 = T.tell(d, rate, "base", *par, g)[0]
            F.append(dict(fit=b[0], kind=b[1], p=b[2], alarm=b[4], move={c: T.tell(d, rate, c, *par, g)[0] - m0 for c in CHG}))
        print(json.dumps(dict(id=i, kind=s["kind"], base=float(old[i, "more"]["same"]), true={c: float(old[i, c]["true"]) for c in CHG}, models=F)), flush=True)
def table(files):
    R = [json.loads(l) for f in files for l in open(f)]; assert len({r["id"] for r in R}) == len(R) == 96
    TQ = {96: 1.985, 72: 1.994, 24: 2.069}; W = ("one", "simplest", "weighted", "kinds", "unknown allowed")
    for r in R:
        M = r["models"]; b = min(M, key=lambda m: m["fit"]); w = [math.exp(-(m["fit"] - b["fit"]) / 2) for m in M]; K = [min((m for m in M if m["kind"] == k), key=lambda m: m["fit"]) for k in ("plain", "lock", "slow")]
        P = {c: {"one": b["move"][c], "simplest": M[0]["move"][c], "weighted": sum(x * m["move"][c] for x, m in zip(w, M)) / sum(w), "kinds": st.fmean(m["move"][c] for m in K)} for c in CHG}
        for c in CHG: P[c]["unknown allowed"] = P[c]["simplest" if b["alarm"] > 2 else "one"]
        r["e"] = {x: st.fmean(abs(r["base"] + P[c][x] - r["true"][c]) for c in CHG) for x in W}
        r["gap"] = st.fmean(max(m["move"][c] for m in K) - min(m["move"][c] for m in K) for c in CHG)
        r["in"] = [min(m["move"][c] for m in K) <= r["true"][c] - r["base"] <= max(m["move"][c] for m in K) for c in CHG]; r["top"] = max(w) / sum(w)
    G = {"all 96": R, "72 known": [r for r in R if r["kind"] != "pause"], "24 pause": [r for r in R if r["kind"] == "pause"]}
    print("mean error".ljust(18) + "".join(f"{g:>10}" for g in G) + "".join(f"{k:>10}" for k in ("plain", "lock", "slow")))
    for x in W: print(x.ljust(18) + "".join(f"{st.fmean(r['e'][x] for r in S):10.3f}" for S in list(G.values()) + [[r for r in R if r["kind"] == k] for k in ("plain", "lock", "slow")]))
    for n, a, b in (("Q1", "weighted", "one"), ("Q2", "kinds", "one"), ("Q3", "kinds", "simplest"), ("Q4", "unknown allowed", "simplest")):
        for g, S in G.items(): v = [r["e"][a] - r["e"][b] for r in S]; m = st.fmean(v); h = TQ[len(v)] * st.stdev(v) / len(v) ** .5; print(f"{n} {a} - {b}, {g}: {m:+.3f} ({m - h:+.3f} to {m + h:+.3f})")
    for g in ("all 96", "72 known"):
        S = G[g]; Y = [r["gap"] for r in S if r["e"]["kinds"] > .5]; N = [r["gap"] for r in S if r["e"]["kinds"] <= .5]; print(f"Q5 disagreement warns, {g}: area {st.fmean((y > n) + (y == n) / 2 for y in Y for n in N):.2f}, {len(Y)} bad of {len(S)}")
    for k in ("plain", "lock", "slow", "pause"): v = [x for r in R if r["kind"] == k for x in r["in"]]; print(f"Q6 truth between the models, {k}: {sum(v)} of {len(v)}")
    print(f"largest weight, mean: {st.fmean(r['top'] for r in R):.2f}")
table(sys.argv[2:]) if sys.argv[1] == "table" else make(sys.argv[1], int(sys.argv[2]))
