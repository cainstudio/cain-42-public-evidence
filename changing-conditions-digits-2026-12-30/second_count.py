"""f6865c's own count of row W34, written and fixed before the seed was drawn. own_w34.py ROWS...
Row: stream;agent;case;hidden;answers;right;points1;points3 , plus one e80 row. Points per answer inside a stream, then streams as units."""
import sys, csv, math
from collections import defaultdict
from scipy.stats import t
R = [r for f in sys.argv[1:] for r in csv.reader(open(f), delimiter=";")]; rows = [r for r in R if r[2] != "e80"]
P = defaultdict(lambda: [0.0, 0, 0.0]); seen = set()
for s, a, c, h, n, ok, p1, p3 in rows:
    assert (s, a, c, h) not in seen; seen.add((s, a, c, h)); n, ok, p1, p3 = int(n), int(ok), float(p1), float(p3); assert 0 <= ok <= n and -n <= p1 <= ok and -3 * n <= p3 <= ok
    for key in ((s, a, "all"), (s, a, c), (s, a, "vis" if h == "0" else "hid")): q = P[key]; q[0] += p1; q[1] += n; q[2] += p3
S = sorted({r[0] for r in rows}, key=int); A = sorted({r[1] for r in rows}); assert len(rows) == len(seen)
size = {s: {P[s, a, "all"][1] for a in A} for s in S}; assert all(len(v) == 1 for v in size.values()), "agents answered different numbers"
g = lambda s, a, k, i=0: P[s, a, k][i] / P[s, a, k][1]
def verdict(name, d):
    n = len(d); m = sum(d) / n; h = t.ppf(.995, n - 1) * math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1) / n); print(f"{name}: {m:+.3f} ({m-h:+.3f} to {m+h:+.3f}) {'SUPPORTED' if m-h > 0 else 'CONTRADICTED' if m+h < 0 else 'NOT SHOWN'}")
W, L, N, E = "library that looks", "library", "nearest known pictures", "alarm on errors"; print(len(S), "streams", len(A), "agents")
verdict("C1", [g(s, W, "3") - g(s, L, "3") for s in S]); verdict("C2", [g(s, W, "all") - g(s, N, "all") for s in S]); verdict("C3", [g(s, W, "3") - g(s, N, "3") for s in S]); verdict("C4", [g(s, W, "all") - g(s, E, "all") for s in S]); verdict("C5", [g(s, W, "4") for s in S])
verdict("beside: C2 visible only", [g(s, W, "vis") - g(s, N, "vis") for s in S]); verdict("beside: C5, wrong costs 3", [g(s, W, "4", 2) for s in S])
