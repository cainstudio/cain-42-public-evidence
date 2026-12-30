"""retention.py FOLDER : described only, written after the main count. Tasks solved per depth and generation (points of 100), and what was lost."""
import json, sys, statistics as st, math
R = [r for r in map(json.loads, open(sys.argv[1] + "/exam.jsonl")) if r["world"][1]]; m = st.mean
V = {(r["world"][0], r["arm"], r["generation"]): r["levels"] for r in R}; W = sorted({k[0] for k in V})
print("shared worlds:", len(W), "| arm fixed | rows: generation, columns: depth 1 to 5")
g0 = lambda w, g: V[w, "frozen", 0] if g == 0 else V[w, "fixed", g]
for g in range(6): print(g, *[f"{5 * m(g0(w, g)[l] for w in W if l in g0(w, g)):6.1f}" for l in "12345"])
d = [5 * (g0(w, 5)["1"] - g0(w, 0)["1"]) for w in W]; s = st.stdev(d) / math.sqrt(len(d))
print(f"depth 1, generation 5 minus frozen: {m(d):+.2f} (about {m(d) - 2 * s:+.2f} to {m(d) + 2 * s:+.2f}, 95%); lower in {sum(x < 0 for x in d)}, higher in {sum(x > 0 for x in d)} of {len(d)} worlds")
n = back = 0
for w in W:
    for g in range(1, 6):
        for l in "12345":
            if l in g0(w, g): n += 1; back += g0(w, g)[l] < g0(w, g - 1)[l]
print(f"steps backwards in one depth from one generation to the next: {back} of {n}")
t = [100 * sum(g0(w, g).values()) / (20 * len(g0(w, g))) for w in W for g in range(6)]; b = sum(t[i * 6 + g] < t[i * 6 + g - 1] for i in range(len(W)) for g in range(1, 6)); print(f"steps backwards in the whole score: {b} of {5 * len(W)}")
