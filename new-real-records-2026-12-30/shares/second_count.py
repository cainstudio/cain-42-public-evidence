"""Own count of W29 part A by f6865c, written before the new sets are opened. own_w29.py FOLDER_WITH_JSON"""
import json, sys, statistics as st
from pathlib import Path
from scipy.stats import t as T
def table(folder):
    A = "shares from 7 old sets"; per, inside, left, seen, sec, big = {}, {}, [], set(), {}, {}
    for p in sorted(Path(folder).glob("*.json")):
        j = json.loads(p.read_text()); s = j["report"]["source"]
        if not j["error"]: left.append((p.stem, s)); continue
        assert p.stem not in seen; seen.add(p.stem); e = j["error"]; assert all(v == v and 0 < v < 1e12 for v in e.values()), p.name
        inside.setdefault(s, []).append(j["in range"]); big[p.stem] = j["largest share of one series"][A]
        for w, v in j["bounded"].items(): assert -1 <= v <= 1; sec.setdefault(w, {}).setdefault(s, []).append(v)
        for w, v in e.items():
            if w != A: per.setdefault(w, {}).setdefault(s, []).append(100 * (e[A] - v) / v)
    out = {}
    for w, d in per.items():
        x = [st.fmean(v) for v in d.values()]; n = len(x); h = T.ppf(.975, n - 1) * st.stdev(x) / n**.5 if n > 1 else float("nan"); m = st.fmean(x); out[w] = (n, m, m - h, m + h, sum(v < 0 for v in x), st.median(x))
    two = {}
    for w, d in sec.items():
        x = [st.fmean(v) for v in d.values()]; n = len(x); h = T.ppf(.975, n - 1) * st.stdev(x) / n**.5 if n > 1 else float("nan"); m = st.fmean(x); a = out[w][1]; two[w] = (m, m - h, m + h, sum(v < 0 for v in x), "gain in both lines" if a < 0 and m < 0 else "loss in both lines" if a > 0 and m > 0 else "the lines disagree: no gain")
    return out, {s: st.fmean(v) for s, v in inside.items()}, left, two, big
if __name__ == "__main__":
    o, i, l, two, big = table(sys.argv[1]); [print(f"{w:42} {n} sources {m:+.2f} ({a:+.2f} to {b:+.2f}), better in {k}, middle source {q:+.2f}") for w, (n, m, a, b, k, q) in o.items()]; print("inside the range:", {k: round(v, 3) for k, v in i.items()}, "| at least half within 70 to 90%:", sum(.7 <= v <= .9 for v in i.values()) * 2 >= len(i)); print("no result:", l)
    for w, (m, a, b, k, x) in two.items(): print(f"second line {w:42} {m:+.4f} ({a:+.4f} to {b:+.4f}), better in {k}: {x}")
    print("largest share of one series:", {k: round(v, 2) for k, v in big.items()})
