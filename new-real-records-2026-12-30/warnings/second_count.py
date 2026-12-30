"""Own count of W32 by f6865c, written before the new sets are opened. own_w32.py ROWS.csv [min sources]   rows: source, record, c, way, mean cost"""
import sys, csv, statistics as st
from collections import defaultdict
from scipy.stats import t as T
def verdicts(path, need=10):
    seen = {}
    for s, rec, c, w, v in csv.reader(open(path)):
        k = (s, rec, c, w); assert k not in seen, f"row twice: {k}"; x = float(v); assert x == x and abs(x) < 1e9, f"no number: {k}"; seen[k] = x
    out = []; open_ = True
    for c in ("1", "3", "10"):
        per = {w: defaultdict(list) for w in ("bell curve of own past misses", "always or never", "how often before")}; recs = {w: set() for w in per}
        for (s, rec, cc, w), v in seen.items():
            if cc == c and w in per: per[w][s].append(v); recs[w].add((s, rec))
        a, *R = per.values(); assert len(set(map(frozenset, recs.values()))) == 1, "a record is missing for one of the ways"
        res = []
        for r in R:
            d = [st.fmean(a[s]) - st.fmean(r[s]) for s in a]; n = len(d)
            if n < 2: res.append((0, -9, 9, 0)); continue
            m = st.fmean(d); h = T.ppf(.975, n - 1) * st.stdev(d) / n**.5; res.append((m, m - h, m + h, sum(x < 0 for x in d)))
        v = "too few sources" if len(a) < need else "SUPPORTED" if max(x[2] for x in res) < 0 else "CONTRADICTED" if max(x[1] for x in res) > 0 else "NOT SHOWN"
        small = v == "SUPPORTED" and max(x[0] for x in res) > -.02
        out.append((c, v if open_ else "no verdict", len(a), res, small)); open_ = open_ and v == "SUPPORTED"
    return out
if __name__ == "__main__":
    for c, v, n, res, small in verdicts(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 10):
        print(f"c={c}: {v}{' (too small to matter)' if small else ''}, {n} sources; " + "; ".join(f"{b} {m:+.4f} ({lo:+.4f} to {hi:+.4f}), better in {k}" for b, (m, lo, hi, k) in zip(("always/never", "counting"), res)))
