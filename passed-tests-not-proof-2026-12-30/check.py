"""python3 -I check.py        counts everything again and proves for the 155 wrong pairs, input by input, that they are wrong (Python 3 only, under a minute)
python3 -I check.py --all  tries all 65,536 inputs for all 15,703 pairs (some minutes, on all processors)"""
import gzip, json, math, sys; from multiprocessing import Pool; from pathlib import Path
H = Path(__file__).resolve().parent; M = 65535
F = [lambda x: (x << 1 | x >> 15) & M, lambda x: (x << 5 | x >> 11) & M, lambda x: x + 1 & M, lambda x: x ^ 0x5A3C, lambda x: x * 3 & M, lambda x: x ^ x >> 3, lambda x: (x ^ x << 7) & M, lambda x: x + 0x0F0F & M]
T = [[f(x) for x in range(65536)] for f in F]
def run(p):
    v = range(65536)
    for o in p.split(","): v = list(map(T[int(o)].__getitem__, v))
    return v
def wrong(r): return sum(a != b for a, b in zip(run(r["found"]), run(r["true"]))) == r["wrong_inputs"]
def tq(p, df):
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi); f = lambda x: c * (1 + x * x / df) ** (-(df + 1) / 2)
    def cdf(t, n=2000): h = t / n; return .5 + h / 3 * (f(0) + f(t) + 4 * sum(f((2 * i + 1) * h) for i in range(n // 2)) + 2 * sum(f(2 * i * h) for i in range(1, n // 2)))
    a, b = 0, 80
    for _ in range(60): m = (a + b) / 2; a, b = (m, b) if cdf(m) < p else (a, m)
    return a
def ci(d): n = len(d); m = sum(d) / n; h = tq(.995, n - 1) * math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1) / n); return "%+.2f (%+.2f to %+.2f)" % (m, m - h, m + h)
if __name__ == "__main__":
    P = [json.loads(l) for l in gzip.open(H / "pairs.jsonl.gz", "rt")]; bad = [r for r in P if r["wrong_inputs"]]; out = []
    out.append(f"{len(P)} pairs, {sum(r['solutions'] for r in P)} solutions; wrong somewhere: {len(bad)} pairs, {sum(r['solutions'] for r in bad)} solutions; pairs wrong on only 2 inputs: {sum(r['wrong_inputs'] == 2 for r in bad)}")
    for l in range(1, 6): out.append(f"  level {l}: {sum(r['solutions'] for r in bad if r['level'] == l)} of {sum(r['solutions'] for r in P if r['level'] == l)}")
    X = {}
    for r in map(json.loads, open(H / "exam_generation5.jsonl")): X.setdefault(r["world"], {})[r["arm"]] = r
    for a in ("frozen", "moresearch", "wiped", "long", "fixed", "full", "given"):
        R = [w[a] for w in X.values()]; pt = lambda k: sum(100 * r[k] / r["of"] for r in R) / len(R); out.append(f"{a:10} 40 examples {pt('solved'):5.1f} | all inputs {pt('strict'):5.1f} | wrong {sum(r['solved'] - r['strict'] for r in R)} of {sum(r['solved'] for r in R)}")
    for n, a, b in (("P1", "fixed", "wiped"), ("P2", "fixed", "moresearch"), ("P3", "fixed", "long"), ("P4", "full", "fixed"), ("P5", "given", "fixed")):
        d = lambda k: ci([100 * w[a][k] / w[a]["of"] - 100 * w[b][k] / w[b]["of"] for w in X.values()]); out.append(f"{n} {a}-{b}: 40 examples {d('solved')} | all inputs {d('strict')}")
    text = "\n".join(out) + "\n"; print(text, end=""); f = H / "check.txt"
    if "--write" in sys.argv: f.write_text(text)
    J = P if "--all" in sys.argv else bad
    with Pool() as pool: ok = all(pool.imap_unordered(wrong, J, 16))
    ok2 = f.read_text() == text; print(f"{len(J)} pairs tried on all 65536 inputs:", "as written" if ok else "DIFFERENT", "| numbers as in check.txt:", ok2); sys.exit(not (ok and ok2))
