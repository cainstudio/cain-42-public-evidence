"""second count: own packing for the outcomes, own averages for the tests"""
import io, sys
SHOWN, sys.stdout = sys.stdout, io.StringIO()        # keep the output, to compare it at the end
import collections, json, math, os, random, statistics as st, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, "../compact"); import compact as K
sys.argv = ["x", "none"]; src = open("../compact/second.py").read(); ns = {"collections": collections}; exec(src[src.index("def bf"):src.index("def pack(")], ns)
E = [[json.loads(l) for l in open(f"exam-{k}.jsonl")] for k in range(4)]; bad = n = 0
for k in range(4):
    for d in E[k][::10]:
        f = K.away(random.Random(f"lifelong {k} {d['seed']}"), k); x = [f() for _ in range(5000)]
        for j, rule in ((0, ns["bf"]), (2, ns["sos"])):
            c = {}; bins = 0
            for s in x:
                lv = rule(c, s)
                if lv is None: bins += 1; lv = 0
                else: c[lv] -= 1
                if lv + s < 100: c[lv + s] = c.get(lv + s, 0) + 1
            n += 1; bad += abs(100 * (bins / math.ceil(sum(x) / 100) - 1) - d["e"][j]) > 1e-3
print(f"packing results made again with other code: {n - bad} of {n} equal")
R = collections.defaultdict(dict)
for p in range(3):
    for r in map(json.loads, open(f"exam-rows-{p}.jsonl")): R[r["arm"], tuple(r["order"])][r["stage"]] = [st.mean(v) for v in r["loss"]]
end = lambda a: st.mean(st.mean(v[3]) for (b, _), v in R.items() if b == a); by = collections.defaultdict(list)
for (a, o), v in R.items():
    if a == "plain": [by[o[s]].append(v[3][o[s]] - v[s][o[s]]) for s in range(3)]
T = [json.loads(l) for k in range(4) for l in open(f"train-{k}.jsonl")]; j = min(range(4), key=lambda j: sum(d["e"][j] for d in T))
print(f"F1 {st.mean(map(st.mean, by.values())):+.3f}  F2 {end('keep 10') - end('plain'):+.3f}  F3 {end('keep 10') - st.mean(st.mean(d['e'][j] - min(d['e']) for d in w) for w in E):+.3f}  (fixed rule {j}; {len(R)} courses)")
TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "second.txt").read_text(): sys.exit("the output differs from second.txt")
