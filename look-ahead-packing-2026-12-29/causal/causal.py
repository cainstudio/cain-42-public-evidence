"""python3 -I causal.py run PART PARTS | check | report | dev"""
import json, random, sys
from pathlib import Path
sys.dont_write_bytecode = True; H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent / "closed_loop")); import loop as L
ARMS = ("best fit", "sum of squares", "mix", "look ahead", "once", "sham", "cheap"); TWO = ("best fit", "sum of squares"); T99 = 2.629
def play(seed, arm):
    S, N, r, bins, log, stay = L.stream(seed), [0] * L.CAP, random.Random(f"choice {seed}"), 0, [], None
    other = L.stream(seed + 50000) if arm == "sham" else None
    for b, items in enumerate(S):
        if arm in TWO: rule = arm
        elif arm == "mix": rule = r.choice(TWO)
        elif b == 0: rule = "sum of squares"
        elif arm == "once" and stay: rule = stay
        else:
            R, k = (TWO, 60) if arm == "cheap" else (L.RULES, 2 * L.BLOCK); T = r.choices((other or S)[b - 1], k=k)
            g = {x: L.pack(list(N), T, x) for x in R}; rule = stay = min(R, key=lambda x: (g[x], x != "sum of squares"))
        new = L.pack(N, items, rule); bins += new; log.append([rule, new, sum(items)])
    return {"seed": seed, "arm": arm, "bins": bins, "least": -(-sum(map(sum, S)) // L.CAP), "log": log}
def rows(): return [json.loads(l) for p in sorted(H.glob("rows-*.jsonl")) for l in open(p)]
def ci(D): m = sum(D) / len(D); w = T99 * (sum((d - m) ** 2 for d in D) / (len(D) - 1) / len(D)) ** .5; return f"{m:+.2f} ({m - w:+.2f} to {m + w:+.2f})", m + w < 0
def report(R):
    E = {(x["seed"], x["arm"]): 100 * (x["bins"] / x["least"] - 1) for x in R}; S = sorted({s for s, _ in E}); assert len(R) == len(E) == len(S) * len(ARMS)
    print(len(S), "streams; bins above the least possible number, percent:"); [print(f"  {a:15}{sum(E[s, a] for s in S) / len(S):6.2f}") for a in ARMS]
    for t, a, b in (("C0", "look ahead", "best fit"), ("C1", "look ahead", "once"), ("C2", "look ahead", "sham"), ("C3", "mix", "best fit"), ("C4", "cheap", "best fit")): c, y = ci([E[s, a] - E[s, b] for s in S]); print(f"{t} {a + ' - ' + b:26}{c}  {'YES' if y else 'not shown'}")
    print("reading, C1 by kind of stream:", *(f"{n} {ci([E[s, 'look ahead'] - E[s, 'once'] for s in S if s % 2 == k])[0]}" for k, n in ((0, "steady"), (1, "changing"))))
    for a in ("look ahead", "mix"):
        W = {k: [n - z / L.CAP for x in R if x["arm"] == a for q, n, z in x["log"][1:] if q == k] for k in TWO}; m = {k: sum(v) / len(v) for k, v in W.items()}
        print(f"waste per block in the log of {a}: best fit {m[TWO[0]]:.2f} ({len(W[TWO[0]])} blocks), sum of squares {m[TWO[1]]:.2f} ({len(W[TWO[1]])}); best fit - sum of squares {m[TWO[0]] - m[TWO[1]]:+.2f} bins")
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "run":
        p, n = int(sys.argv[2]), int(sys.argv[3])
        with open(H / f"rows-{p}.jsonl", "x") as f: [f.write(json.dumps(play(s, a)) + "\n") for s in range(2000, 2096)[p::n] for a in ARMS]
    elif c == "dev": report([play(s, a) for s in range(6) for a in ARMS])
    elif c == "check": R = rows()[::29]; print(len(R), "rows replayed, different:", sum(play(x["seed"], x["arm"]) != x for x in R))
    else: report(rows())
