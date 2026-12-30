"""second count: truth and shares again with other code; why findings were false; a twentieth of the pool packed again"""
import io, sys
SHOWN, sys.stdout = sys.stdout, io.StringIO()        # keep the output, to compare it at the end
import collections, json, math, os, random, statistics as st, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, "../compact"); import compact as K
src = open("../compact/second.py").read(); ns = {"collections": collections}; exec(src[src.index("def bf"):src.index("def pack(")], ns)
P = {}
for p in range(3):
    for l in open(f"pool-{p}.jsonl"): s, x, e = json.loads(l); P[s] = (x, e)
other = [P[s] for s in sorted(P)[6000:]]; mean = [st.mean(e[j] for _, e in other) for j in range(4)]; R = [json.loads(l) for l in open("rows.jsonl")]; memo = {}; tab = collections.defaultdict(collections.Counter)
def why(h):
    a, b, (f, v, up) = h; k = json.dumps(h)
    if k not in memo:
        d = [e[a] - e[b] for x, e in other if (x[f] > v) == up]; memo[k] = "false under the condition" if not d or sum(d) >= 0 else "not an exception: A is better overall too" if mean[a] <= mean[b] else "true"
    return memo[k]
wrong = 0
for r in R:
    for arm, F in r.items():
        for h, t in F: w = why(h); tab[arm][w] += 1; wrong += (w == "true") != t
print("truth decided differently:", wrong); print("overall waste of the four rules in the 6,000 other streams:", [round(m, 3) for m in mean])
for a, c in tab.items(): n = sum(c.values()); print(f"{a}: {n} findings, false {100 * (n - c['true']) / n:.1f}%, true per investigation {c['true'] / 300:.2f};", dict(c))
bad = n = 0
for s in random.Random(9).sample(sorted(P), 40):
    r = random.Random(f"science {s}"); k = r.randrange(7); g = K.L.source(r) if k < 3 else K.away(r, k - 3); x = [g() for _ in range(5000)]
    for j, rule in ((0, ns["bf"]), (2, ns["sos"])):
        c = {}; bins = 0
        for i in x:
            lv = rule(c, i)
            if lv is None: bins += 1; lv = 0
            else: c[lv] -= 1
            if lv + i < 100: c[lv + i] = c.get(lv + i, 0) + 1
        n += 1; bad += abs(100 * (bins / math.ceil(sum(x) / 100) - 1) - P[s][1][j]) > 2e-3
print(f"packing results made again with other code: {n - bad} of {n} equal")
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "second.txt").read_text(): sys.exit("the output differs from second.txt")
