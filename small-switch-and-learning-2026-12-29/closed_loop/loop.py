"""Closed loop on a simulated packing stream: observe, predict each rule, choose, act, compare. python3 -I loop.py run PART PARTS | check | report | dev"""
import hashlib, json, math, random, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CAP, BLOCK, BLOCKS, STREAMS = 100, 250, 20, 96
RULES = ("best fit", "worst fit", "sum of squares", "careful fit"); ARMS = RULES + ("random", "look back", "look ahead")
def pack(N, items, rule):
    """N[h] = number of open bins filled to h. Changes N, returns the number of new bins."""
    new = 0
    for s in items:
        H_ = [h for h in range(CAP - s, 0, -1) if N[h]]                    # fullest bin that fits first
        if rule == "best fit": h = H_[0] if H_ else 0
        elif rule == "worst fit": h = H_[-1] if H_ else 0
        elif rule == "careful fit": h = next((h for h in H_ if CAP - h - s == 0 or CAP - h - s >= 10), H_[0] if H_ else 0)     # avoids leaving a room of 1 to 9
        else:
            best, h = 2 * N[s] + 1, 0
            for g in H_:
                d = 1 - 2 * N[g] + (2 * N[g + s] + 1 if g + s < CAP else 0)
                if d < best: best, h = d, g
        if h: N[h] -= 1
        else: new += 1
        if h + s < CAP: N[h + s] += 1
    return new
def source(r):
    k = r.randrange(3)
    if k == 0: a, b = r.randint(1, 30), r.randint(35, 80); return lambda: r.randint(a, b)
    if k == 1: m, c = r.uniform(20, 50), r.uniform(1.5, 4); return lambda: min(99, max(1, round(r.weibullvariate(m, c))))
    S = [r.randint(5, 70) for _ in range(r.randint(3, 7))]; return lambda: r.choice(S)
def stream(seed):
    """Even seeds: one source. Odd seeds: a new source every five blocks. The loop is not told."""
    r = random.Random(f"closed loop {seed}"); out, f = [], source(r)
    for b in range(BLOCKS):
        if seed % 2 and b and b % 5 == 0: f = source(r)
        out.append([f() for _ in range(BLOCK)])
    return out
def play(seed, arm):
    S, N, r, bins, log = stream(seed), [0] * CAP, random.Random(f"choice {seed}"), 0, []; old = None
    for b, items in enumerate(S):
        state = hashlib.sha256(json.dumps([b, N]).encode()).hexdigest()[:16]; guess = None
        if arm in RULES: rule = arm
        elif arm == "random": rule = r.choice(RULES)
        elif b == 0: rule = "sum of squares"
        else:
            start = N if arm == "look ahead" else old                      # look ahead: from the bins of now, two blocks drawn from the last block; look back: the last block again from its own start
            T = r.choices(S[b - 1], k=2 * BLOCK) if arm == "look ahead" else S[b - 1]
            guess = {k: pack(list(start), T, k) for k in RULES}; rule = min(RULES, key=lambda k: (guess[k], k != "sum of squares"))
        old = list(N); new = pack(N, items, rule); bins += new; log.append([state, rule, guess, new])
    return {"seed": seed, "arm": arm, "bins": bins, "least": math.ceil(sum(map(sum, S)) / CAP), "log": log}
def run(seeds, name):
    with open(H / name, "x") as f:
        for s in seeds:
            for a in ARMS: f.write(json.dumps(play(s, a)) + "\n")
def rows(): return [json.loads(l) for p in sorted(H.glob("rows-*.jsonl")) for l in open(p)]
def report(R):
    E = {(x["seed"], x["arm"]): 100 * (x["bins"] / x["least"] - 1) for x in R}; seeds = sorted({s for s, _ in E}); assert len(E) == len(seeds) * len(ARMS) == len(R)
    def line(t, D, z): m = sum(D) / len(D); w = z * (sum((d - m) ** 2 for d in D) / (len(D) - 1) / len(D)) ** .5; print(f"{t:58}{m:+7.2f}  ({m - w:+.2f} to {m + w:+.2f})")
    print(f"{len(seeds)} streams; bins above the least possible number, in percent")
    for a in ARMS: print(f"  {a:16} all {sum(E[s, a] for s in seeds) / len(seeds):6.2f}   steady {sum(E[s, a] for s in seeds if s % 2 == 0) / (len(seeds) // 2):6.2f}   changing {sum(E[s, a] for s in seeds if s % 2) / (len(seeds) // 2):6.2f}")
    print("difference, negative = first is better")
    for t, a, b in (("L1", "look ahead", "sum of squares"), ("L2", "look ahead", "random"), ("L3", "look ahead", "look back")): line(f"{t} {a} - {b} (98.3%)", [E[s, a] - E[s, b] for s in seeds], 2.44)
    P = [(g[x_r] / 2, n) for x in R if x["arm"] == "look ahead" for _, x_r, g, n in x["log"] if g]; print(f"forecast of new bins in the next block: mean error {sum(abs(p - n) for p, n in P) / len(P):.1f} bins; same number as in the last block: {sum(abs(a[3] - b[3]) for x in R if x['arm'] == 'look ahead' for a, b in zip(x['log'], x['log'][1:])) / len(P):.1f}")
    print("choices of look ahead:", {k: sum(l[1] == k for x in R if x["arm"] == "look ahead" for l in x["log"]) for k in RULES})
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "run": p, n = int(sys.argv[2]), int(sys.argv[3]); run(range(1000, 1000 + STREAMS)[p::n], f"rows-{p}.jsonl")
    elif c == "dev": report([play(s, a) for s in range(8) for a in ARMS])
    elif c == "check": R = rows()[::29]; print(len(R), "rows replayed, different:", sum(play(x["seed"], x["arm"]) != x for x in R))
    else: report(rows())
