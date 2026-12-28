"""python recheck.py OUT      Second program. Shares only the seeds and archive.py's format: own formula reader, own packing with a plain list of bins."""
import hashlib, json, math, sys
from pathlib import Path
import numpy as np
o = Path(sys.argv[1]); CAP = {"weibull": 100, "uniform": 150}
def f(p, s, room, cap):
    k = p[0]
    if k == "c": return float(p[1])
    if k in ("item", "room", "left", "cap"): return float({"item": s, "room": room, "left": room - s, "cap": cap}[k])
    a = f(p[1], s, room, cap)
    if k == "abs": return abs(a)
    if k == "sq": return a * a
    if k == "sqrt": return math.sqrt(abs(a))
    if k == "exp": return math.exp(min(30, max(-30, a)))
    b = f(p[2], s, room, cap)
    return {"+": lambda: a + b, "-": lambda: a - b, "*": lambda: a * b, "/": lambda: a / (1e-9 if abs(b) < 1e-9 else b), "max": lambda: max(a, b), "min": lambda: min(a, b), "<": lambda: float(a < b)}[k]()
def waste(p, world, seed, count, n):
    rng, cap, bins, low, memo = np.random.default_rng([seed, 7]), CAP[world], 0, 0, {}
    for _ in range(count):
        x = [int(min(100, max(1, z))) for z in rng.weibull(3, n) * 45] if world == "weibull" else [int(z) for z in rng.integers(20, 101, n, dtype=np.int32)]
        low += -(-sum(x) // cap); rooms = []
        for s in x:
            best = None
            for room in sorted({r for r in rooms if r >= s} | {cap}):
                if (s, room) not in memo: memo[s, room] = f(p, s, room, cap)
                if best is None or memo[s, room] > memo[s, best]: best = room
            if best == cap: rooms.append(cap - s)
            else: rooms[rooms.index(best)] -= s
            if s and rooms and 0 in rooms: rooms.remove(0); bins += 1            # full bins are put away
        bins += len(rooms)
    return bins / low - 1
rows = [json.loads(l) for l in open(o / "rows.jsonl")]; bad = 0; pick = [x for x in rows if x["seed"] % 20 == 0]
for x in pick: bad += waste(x["program"], x["world"], 10_000_000 + x["seed"], 20, 2000) != x["hidden"]
print(f"hidden scores calculated again: {len(pick)}, different: {bad}")
sha = lambda y: hashlib.sha256(json.dumps(y, sort_keys=True, separators=(",", ":")).encode()).hexdigest(); heads = {(x["name"], x["world"], x["seed"]): x.get("head") for x in rows}; chains = broken = 0
for l in open(o / "archives.jsonl"):
    a = json.loads(l); prev = "0" * 64; chains += 1
    for i, e in enumerate(a["entries"]):
        h = e["hash"]; body = {k: v for k, v in e.items() if k != "hash"}
        broken += body["prev"] != prev or sha(body) != h or sha(body["program"]) != body["program_sha256"] or e["n"] != i or not (e["parent"] is None or e["parent"] < i); prev = h
    broken += prev != heads[a["name"], a["world"], a["seed"]]
print(f"archives read: {chains}, broken links: {broken}"); sys.exit(bool(bad or broken))
