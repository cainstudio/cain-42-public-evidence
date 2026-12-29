"""python3 -I second.py count | run PART PARTS     Separate code, no numpy.
count: costs by a step-by-step clock from the saved designs, tests T1 to T4 again. run: the design with the best training score really executed with the exact methods, answer and cost compared."""
import glob, json, math, os, random, sys
H = os.path.dirname(os.path.abspath(__file__)); N = ["by_weight", "by_profit", "lists", "halves", "branch"]
rows = lambda: sorted((r for p in glob.glob(H + "/exam-rows-?.jsonl") for r in map(json.loads, open(p)) if r["answer"] is not None), key=lambda r: r["name"])
def side(d, r): x = r["x"] + [math.log(r["n"] * r["C"]), math.log(r["n"] * r["P"] / 2)]; return d[2] if d[0] is None or x[d[0]] <= d[1] else d[3]
def clock(d, r):
    need = [math.inf if r["cost"][m] is None else max(1.0, r["cost"][m]) for m in N]; t = 0.0
    for m, s in side(d, r):
        if need[m] <= s: return t + need[m]
        need[m] -= s; t += s
    return t + 5 * min(need)
def count():
    R = rows(); L = {}
    for p in sorted(glob.glob(H + "/design-?.json")):
        for k, v in json.load(open(p)).items(): L.setdefault(k, []).append([math.log10(clock(v["design"], r)) for r in R])
    A = {k: [math.fsum(c) / len(c) for c in zip(*v)] for k, v in L.items()}
    for t, b in (("T1", "fixed rule"), ("T2", "greedy schedule"), ("T3", "random design"), ("T4", "best two-way rule")):
        G = {}
        for r, x, y in zip(R, A["evolved"], A[b]): G.setdefault(r["name"].rsplit("|", 1)[0], []).append(x - y)
        v = [math.fsum(g) / len(g) for g in G.values()]; q = random.Random(5); B = sorted(math.fsum(q.choices(v, k=len(v))) / len(v) for _ in range(8000)); print(f"{t} evolved / {b}: {10 ** (math.fsum(v) / len(v)):.3f} ({10 ** B[50]:.3f} to {10 ** B[-51]:.3f})")
def run(k, n):
    sys.path.insert(0, H); sys.path.insert(0, H + "/../choose"); import types
    try: import invent as v
    except ImportError: sys.exit("needs the Python with numpy")
    c = v.c; d = min((json.load(open(p))["evolved"] for p in glob.glob(H + "/design-?.json")), key=lambda e: e["training score"])["design"]; done = wrong = far = 0
    for r in rows()[k::n]:
        p, w, C = c.problem(r["name"]); W = dict.fromkeys(N, 0.0); used = 0.0; got = None
        for m, s in side(d, r) + [[None, 2.0 ** i] for i in range(40)]:          # after the schedule: all five, time doubling
            for a in ([N[m]] if m is not None else N):
                x, t = c.run(a, p, w, C, W[a] + s)
                if x >= 0: got = (x, used + t - W[a]); break
                W[a] += s; used += s
            if got: break
        done += 1; wrong += got[0] != r["answer"]; far += not .19 <= got[1] / clock(d, r) <= 3
    print(f"part {k}: really run {done}, wrong answers {wrong}, cost far from the calculated one {far}")
if __name__ == "__main__": count() if sys.argv[1] == "count" else run(int(sys.argv[2]), int(sys.argv[3]))
