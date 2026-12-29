"""Tunes every method again on the tuning worlds and counts again on the test worlds, from the raw rows. Python 3 only.  python3 -I check.py [--write]"""
import csv, gzip, hashlib, sys
from concurrent.futures import ProcessPoolExecutor as Pool
from pathlib import Path
H = Path(__file__).resolve().parent; T119 = 1.98010                # 97.5% point of the t distribution, 119 degrees of freedom
NAMES = ["vote", "newest", "learned weights", "time and copies, earlier textbook", "our earlier delay method", "strong usual method", "limit that can be reached", "told each copied statement"]
BETA, NEED = (.3, .45, .6, .8, 1, 1.3), (.4, .5, .6, .667, .75, .85)
def load(f, worlds):
    X = {}
    with gzip.open(H / f, "rt") as z:
        for r in list(csv.reader(z))[1:]:
            w, m, k, y = map(int, r[:4]); p = list(map(float, r[4:])); d = X.setdefault(m, {}).setdefault(w, []); assert len(d) == k and abs(sum(p) - 1) < 1e-3; d.append((y, p))
    assert sorted(X) == list(range(8)) and all(len(v) == worlds and all(len(d) == 40 for d in v.values()) for v in X.values()); return X
def count(W, b, need=None):
    """for every world: points, wrong, best guess right, squared error of the sureness"""
    out = {n: [] for n in ([need] if need else NEED)}
    for w in sorted(W):
        S = []
        for y, p in W[w]: q = [v ** b for v in p]; m = max(q); S.append((m / sum(q), q.index(m) == y))
        for n in out:
            ok = sum(s >= n and o for s, o in S); bad = sum(s >= n and not o for s, o in S); out[n].append((ok / 40 - 2 * bad / 40, bad / 40, sum(o for _, o in S) / 40, sum((s - o) ** 2 for s, o in S) / 40))
    return out
mean = lambda x: sum(x) / len(x)
def ci(d): m = mean(d); h = T119 * (sum((v - m) ** 2 for v in d) / (len(d) - 1) / len(d)) ** .5; return m, m - h, m + h
def part(s):
    tu, te = load(f"rows_strong_tune{s}.csv.gz", 50), load(f"rows_strong_test{s}.csv.gz", 120); out = [f"{'few' if s == 12 else 'more'} statements: tuned on 50 worlds, counted on 120 others, 40 facts each"]; G = {}
    for m, name in enumerate(NAMES):
        best = None
        for b in BETA:
            for n, r in count(tu[m], b).items():
                g = mean([x[0] for x in r])
                if best is None or g > best[0] + 1e-12: best = (g, b, n)
        r = count(te[m], best[1], best[2])[best[2]]; G[name] = [x[0] for x in r]
        out.append(f"  {name:34} damping {best[1]:<4} threshold {best[2]:<5}  points {mean(G[name]):+.3f}  wrong {mean([x[1] for x in r]):.3f}  best guess {mean([x[2] for x in r]):.3f}  Brier {mean([x[3] for x in r]):.3f}")
    d = lambda a, b: ci([x - y for x, y in zip(G[a], G[b])]); f = lambda c: "%+.3f (%+.3f to %+.3f)" % c
    L = d("limit that can be reached", "strong usual method"); out.append(f"  limit minus strong usual method: {f(L)}, upper end {'below' if L[2] < .05 else 'NOT below'} 0.05")
    out.append("  strong usual method minus earlier textbook: " + f(d("strong usual method", "time and copies, earlier textbook"))); out.append("  our earlier delay method minus strong usual method: " + f(d("our earlier delay method", "strong usual method")))
    return out, L[2] < .05
if __name__ == "__main__":
    for l in (H / "STRONG.sha256").read_text().splitlines():
        h, n = l.split(); assert hashlib.sha256((H / n).read_bytes()).hexdigest() == h, f"{n} was changed"
    with Pool(2) as p: R = list(p.map(part, (12, 30)))
    t = "\n".join(["programs and rule as fixed before the count"] + R[0][0] + R[1][0] + ["RULE: " + ("met in both, the textbook is enough here" if all(r[1] for r in R) else "NOT met")]) + "\n"; print(t, end="")
    if "--write" in sys.argv: (H / "check.txt").write_text(t)
    elif (H / "check.txt").read_text() != t: sys.exit("differs from check.txt")
