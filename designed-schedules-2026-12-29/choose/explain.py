"""python3 -I explain.py PREFIX      Directive 55: which inputs drive the choice? Looks important (correlation) against is important (input replaced). Plan: PLAN.md"""
import glob, json, math, random, statistics as st, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import choose as c
F = ["size", "capacity", "total profit", "spread of value per weight", "profit follows weight", "capacity share", "spread of weights", "different items", "different values per weight"]
def rank(v): o = sorted(range(len(v)), key=v.__getitem__); r = [0.0] * len(v); i = 0; return [sum(1 for b in v if b < a) + (sum(1 for b in v if b == a) - 1) / 2 for a in v]
def corr(a, b): a, b = rank(a), rank(b); p, q = st.fmean(a), st.fmean(b); d = math.sqrt(sum((x - p) ** 2 for x in a) * sum((y - q) ** 2 for y in b)); return sum((x - p) * (y - q) for x, y in zip(a, b)) / d if d else 0.0
def main(prefix):
    R = [json.loads(l) for p in sorted(glob.glob(f"{c.H}/{prefix}rows-?.jsonl")) for l in open(p)]; role = lambda k: [r for r in R if r["name"].startswith(f"{prefix}{k}|") and r["answer"] is not None]
    T, Q = role("narrow"), role("known"); K = c.Chooser(T, factor=1); base = [K(r)[0] for r in Q]; r0 = random.Random("explain"); G = {}
    for i, r in enumerate(Q): G.setdefault(r["name"].rsplit("|", 1)[0], []).append(i)
    looks, real, sham = [], [], []
    for f in range(9):
        looks.append(abs(corr([r["x"][f] for r in T], [c.lg(c.paid(r, "branch")) - c.lg(c.paid(r, "halves")) for r in T])))
        def swapped(donor): q = [{**r, "x": [Q[donor(i)]["x"][g] if g == f else v for g, v in enumerate(r["x"])]} for i, r in enumerate(Q)]; ch = [K(r)[0] for r in q]; return st.fmean(a != b for a, b in zip(ch, base)), 10 ** st.fmean(c.lg(c.paid(r, a)) - c.lg(c.paid(r, b)) for r, a, b in zip(Q, ch, base))
        real.append(swapped(lambda i: r0.randrange(len(Q)))); sham.append(swapped(lambda i: r0.choice(G[Q[i]["name"].rsplit("|", 1)[0]])))
    print(f"{len(Q)} problems of known kinds, {len(T)} training problems\n{'input':28s} looks important | choices changed, cost factor when replaced | the same, sham (value of a sister problem)")
    for f in sorted(range(9), key=lambda f: -real[f][0]): print(f"{F[f]:28s} {looks[f]:.2f} | {real[f][0]:6.1%} {real[f][1]:.2f} | {sham[f][0]:6.1%} {sham[f][1]:.2f}")
    a, b = looks, [x[0] for x in real]; s = corr(a, b); q = random.Random("p"); p = sum(corr(q.sample(a, 9), b) >= s for _ in range(20000)) / 20000
    print(f"T5 rank agreement of 'looks important' with 'changes the choice': {s:+.2f}, one-sided p {p:.3f}: " + ("AGREES" if p < .05 else "not shown"))
if __name__ == "__main__": main(sys.argv[1])
