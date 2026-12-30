"""second count of the compact switch: own packing and own reading of the rule, only the stream generator is shared. second.py PART PARTS | sum"""
import io, sys
COMPARE, SHOWN = sys.argv[1:] == ["sum"], sys.stdout
if COMPARE: sys.stdout = io.StringIO()        # keep the output, to compare it at the end
import collections, json, math, sys, statistics as st
from pathlib import Path
H = Path(__file__).resolve().parent
R = {r["seed"]: r for p in sorted(H.glob("exam-*.jsonl")) for r in map(json.loads, open(p))}
def bf(n, s):
    for free in range(s, 100):                      # smallest room that still fits
        if n.get(100 - free): return 100 - free
def sos(n, s):                                      # smallest sum of squares after placing; new bin first, then fullest bin on ties
    base = lambda lv: n.get(lv, 0); best, where = 2 * base(s) + 1, None
    for lv in sorted((l for l, c in n.items() if c and l + s <= 100), reverse=True):
        c = base(lv); d = (c - 1) ** 2 - c ** 2 + ((base(lv + s) + 1) ** 2 - base(lv + s) ** 2 if lv + s < 100 else 0)
        if d < best: best, where = d, lv
    return where
def pack(S, compact):
    n = {}; bins = 0; prev = None
    for b in S:
        rule = bf
        if compact and prev and max(collections.Counter(prev).values()) / len(prev) <= .1 and sum(n.values()) <= 625: rule = sos
        for s in b:
            lv = rule(n, s)
            if lv is None: bins += 1; lv = 0
            else: n[lv] -= 1
            if lv + s < 100: n[lv + s] = n.get(lv + s, 0) + 1
        prev = b
    return 100 * (bins / math.ceil(sum(map(sum, S)) / 100) - 1)
if sys.argv[1] == "sum":
    D = [json.loads(l) for p in H.glob("second-*.jsonl") for l in open(p)]; assert len({d["s"] for d in D}) == 384
    print("streams", len(D), "different from the exam:", sum(abs(d["bf"] - R[d["s"]]["best fit"]["over"]) > 1e-9 or abs(d["c"] - R[d["s"]]["compact"]["over"]) > 1e-9 for d in D))
    for name, ok in (("home", lambda s: s < 5000), ("away", lambda s: s >= 5000)):
        x = [d["c"] - d["bf"] for d in D if ok(d["s"])]; print(f"compact - best fit, {name}: {st.mean(x):+.3f}, better {sum(v < 0 for v in x)}, same {sum(v == 0 for v in x)}, worse {sum(v > 0 for v in x)}, of {len(x)}")
else:
    sys.path.insert(0, str(H)); import compact as K
    a, b = map(int, sys.argv[1:])
    with open(H / f"second-{a}.jsonl", "w") as f:
        for s in sorted(R)[a::b]: S = K.stream(s); f.write(json.dumps({"s": s, "bf": pack(S, False), "c": pack(S, True)}) + "\n")
if COMPARE:
    TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
    if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "second.txt").read_text(): sys.exit("the output differs from second.txt")
