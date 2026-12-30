"""second.py count | again PART PARTS   count: shares again with other code, t interval over functions, causes. again: 60 bugs redone with other hidden inputs"""
import io, sys
COMPARE, SHOWN = sys.argv[1:] == ["count"], sys.stdout
if COMPARE: sys.stdout = io.StringIO()        # keep the output, to compare it at the end
import collections, glob, json, os, random, statistics as st, sys
H = os.path.dirname(os.path.abspath(__file__)); X = {}
for p in glob.glob(H + "/rows-*.jsonl"):
    for l in open(p): d = json.loads(l); X[d["function"], d["bug"]] = d
B = "suspicious lines first"
if sys.argv[1] == "count":
    n = len(X); print(n, "bugs"); A = list(next(iter(X.values()))["pick"])
    for a in A: print(f"  {a:40s} {sum(1 for d in X.values() if d['pick'][a][1])}")
    for t, a, b in (("T2", "vote", B), ("T3", "one chosen question", "one random question"), ("T4", "chosen question, person sometimes wrong", B)):
        w = sum(d["pick"][a][1] and not d["pick"][b][1] for d in X.values()); l = sum(d["pick"][b][1] and not d["pick"][a][1] for d in X.values()); f = collections.defaultdict(list); [f[k[0]].append(d["pick"][a][1] - d["pick"][b][1]) for k, d in X.items()]; m = [100 * st.mean(v) for v in f.values()]; se = st.stdev(m) / len(m) ** .5
        print(f"{t} {a} - {b}: better {w}, worse {l}; mean over functions {st.mean(m):+.1f} ({st.mean(m) - 2.7 * se:+.1f} to {st.mean(m) + 2.7 * se:+.1f})")
    bad = [d for d in X.values() if not d["pick"][B][1]]; print("wrong fixes that pass (first one):", len(bad), "; there the passing edits agree with each other, so no question helps:", sum(d["groups"] == 1 for d in bad))
    ask = [d for d in X.values() if d["groups"] > 1]; print("a question is possible in", len(ask), "; without question correct", sum(d["pick"][B][1] for d in ask), "; right answer", sum(d["pick"]["one chosen question"][1] for d in ask), "; person sometimes wrong", sum(d["pick"]["chosen question, person sometimes wrong"][1] for d in ask))
    print("vote: biggest group has more than half of the passing edits in", sum(2 * d["biggest group"] > d["passing"] for d in ask), "of these; vote correct there", sum(d["pick"]["vote"][1] for d in ask if 2 * d["biggest group"] > d["passing"]))
    k = collections.defaultdict(lambda: [0, 0]); [(k[d["edit"][0]].__setitem__(0, k[d["edit"][0]][0] + 1), k[d["edit"][0]].__setitem__(1, k[d["edit"][0]][1] + d["pick"][B][1])) for d in X.values()]; print("first fix correct by kind of bug:", {a: f"{v[1]} of {v[0]}" for a, v in sorted(k.items())})
else:
    sys.path.insert(0, H); sys.dont_write_bytecode = True; import repair as K, signal; signal.signal(signal.SIGALRM, K.alarm); p, q = map(int, sys.argv[2:]); S = random.Random(7).sample(sorted(X), 60)[p::q]; K.R = lambda s: random.Random(s.replace("truth/", "other truth/") if isinstance(s, str) else s); same = truth = tot = 0
    for f, k in S: d = K.bug(f, K.EXAM[f], k); o = X[f, k]; same += all(d[i] == o[i] for i in ("edit", "tried", "passing", "groups")) and [v[0] for v in d["pick"].values()] == [v[0] for v in o["pick"].values()]; tot += 6; truth += sum(d["pick"][a][1] == o["pick"][a][1] for a in o["pick"])
    print(len(S), "bugs again: same choice", same, "; same verdict with other hidden inputs", truth, "of", tot)
if COMPARE:
    TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
    if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "second.txt").read_text(): sys.exit("the output differs from second.txt")
