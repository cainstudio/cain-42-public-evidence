"""python3 recheck.py scaling|feedback FOLDER     Written before any result was known. Shares no code with analyse.py:
recalculates every planned number from the raw rows, repeats scores with a plain packer, and repeats some whole searches."""
import json, math, random, sys
from statistics import mean, median
which, folder = sys.argv[1:3]; sys.path.insert(0, folder)
import scale, search as S
from sanity import pack
rows = [json.loads(l) for l in open(f"{folder}/results/rows.jsonl")]; want = json.load(open(f"{folder}/results/analysis.json"))["main"]
def signed_rank(d):
    """Two-sided Wilcoxon, normal approximation with tie correction, zeros dropped (no scipy)."""
    d = [x for x in d if x]; n = len(d); o = sorted(range(n), key=lambda i: abs(d[i])); r = [0.0] * n; i = 0; ties = 0
    while i < n:
        j = i
        while j + 1 < n and abs(d[o[j + 1]]) == abs(d[o[i]]): j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2 + 1
        t = j - i + 1; ties += t ** 3 - t; i = j + 1
    w = sum(x for x, y in zip(r, d) if y > 0); s = math.sqrt(n * (n + 1) * (2 * n + 1) / 24 - ties / 48)
    return math.erfc(abs(w - n * (n + 1) / 4) / s / math.sqrt(2)) if n else 1.0
got = {}
if which == "scaling":
    lev, f_, bf = {}, {}, {}
    for x in rows:
        if x["part"] == "improver": continue
        for y in x["levels"]:
            k = (x["part"], x["world"], x["task"], x["stream"], x["instances"], y["level"]); assert k not in lev; lev[k] = y
        if x["part"] == "compute": bf[x["world"], x["task"]] = mean(x["best_fit_foreign"].values())
    T = range(60); W = ("weibull", "uniform"); own = lambda w, t, l: lev["compute", w, t, 0, 4, l]["hidden"]; far = lambda w, t, l: mean(lev["compute", w, t, 0, 4, l]["foreign"].values())
    def eight(w, t): return min([lev["compute", w, t, 0, 4, 1000]] + [lev["split", w, t, s, 4, 1000] for s in range(1, 8)], key=lambda y: y["train"])["hidden"]
    F = {"P1": lambda w, t: own(w, t, 1000) - own(w, t, 16000), "P2": lambda w, t: (own(w, t, 1000) - 2 * own(w, t, 4000) + own(w, t, 16000)) / 2, "P3": lambda w, t: bf[w, t] - far(w, t, 16000),
         "P4": lambda w, t: far(w, t, 1000) - far(w, t, 16000), "P5": lambda w, t: own(w, t, 8000) - eight(w, t), "P6": lambda w, t: own(w, t, 4000) - lev["exam", w, t, 0, 16, 1000]["hidden"]}
    for k, f in F.items(): got[k] = [100 * (f("weibull", t) + f("uniform", t)) / 2 for t in T]
    assert len(rows) == 60 * 2 * 11 + 5 * 40, len(rows)
else:
    import cycles as C
    v = {(x["arm"], x["line"], y["cycle"], y["world"]): 100 * y["hidden"] for x in rows for y in x["rows"]}; N = range(60); assert len(rows) == 240 and len(v) == 2400
    A, B, Q, G = C.ARMS; h = lambda a, n, cs: sum(v[a, n, c, "weibull"] for c in cs) / len(cs); L = list(range(2, 9)); ab = lambda a, n: (v[a, n, 9, "uniform"] + v[a, n, 9, "two sizes"]) / 2
    got = {"F1": [h(A, n, L) - h(B, n, L) for n in N], "F2": [h(Q, n, L) - h(B, n, L) for n in N], "F3": [h(A, n, [6, 7, 8]) - h(B, n, [6, 7, 8]) - h(A, n, [2, 3, 4]) + h(B, n, [2, 3, 4]) for n in N],
           "F4": [h(A, n, L) - h(G, n, L) for n in N], "F5": [ab(A, n) - ab(B, n) for n in N]}
    for x in rows:          # the rules of the memory were kept
        if x["arm"] == B:
            ok = 0
            for y in x["rows"][:8]: assert y["given"] == min(5, ok); ok += y["verified_gain"] > 0
wrong = 0
for k, d in got.items():
    w = next(c for n, c in want.items() if n.startswith(k)); p = signed_rank(d); same = abs(mean(d) - w["mean"]) < 1e-4 and abs(median(d) - w["median"]) < 1e-4 and abs(p - w["p"]) < max(.005, .2 * w["p"]); wrong += not same
    print(k, f"mean {mean(d):+.4f} median {median(d):+.4f} p {p:.3g} (analysis {w['p']:.3g})", "same" if same else "DIFFERENT")
g = random.Random(75); bad = n = 0
if which == "scaling":
    for x in g.sample([x for x in rows if x["part"] == "compute"], 6):
        y = g.choice(x["levels"]); seed = scale.BASE + x["task"]
        for k, m in ({"home": S.hidden(x["world"], seed)} | {f: scale.Foreign(f, S.HOLD + seed) for f in scale.FOREIGN}).items(): n += 1; bad += abs(pack(y["program"], m.inst, m.cap) / m.low - 1 - (y["hidden"] if k == "home" else y["foreign"][k])) > 1e-12
    again = [(x, scale.run(x["world"], scale.BASE + x["task"], x["stream"], [y["level"] for y in x["levels"]][:3], train=(x["instances"], 1000))) for x in g.sample([x for x in rows if x["part"] in ("compute", "split")], 4)]
    broken = sum(a["head"] != b["head"] for x, z in again for a, b in zip(x["levels"], z)); searches = len(again)
else:
    for x in g.sample(rows, 12):
        y = g.choice(x["rows"]); i = 1 + C.ABROAD.index(y["world"]) if y["cycle"] == 9 else 0; seed = C.BASE + x["line"] * 100 + (8 + i if i else y["cycle"]); m = C.measure(y["world"], S.HOLD + seed, 20, 2000)
        n += 1; bad += abs(pack(y["program"], m.inst, m.cap) / m.low - 1 - y["hidden"]) > 1e-12
    again = [(x, C.line((x["line"], x["arm"]))) for x in (g.choice([r for r in rows if r["arm"] == a]) for a in C.ARMS)]; broken = sum(a["head"] != b["head"] for x, z in again for a, b in zip(x["rows"], z["rows"])); searches = len(again) * 10
print(f"planned numbers different: {wrong}; scores repeated {n}, different {bad}; searches repeated {searches}, different {broken}"); raise SystemExit(bool(wrong or bad or broken))
