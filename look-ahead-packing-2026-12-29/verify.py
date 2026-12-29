"""Second checker with its own packing and its own statistics.  python3 -I verify.py [ROWS_FILE]     Shares only the stream generator with the original."""
import bisect, collections, json, statistics, sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(H / "closed_loop"))
ARMS = {"best fit", "sum of squares", "mix", "look ahead", "once", "sham", "cheap"}
class Bins:
    """Every open bin is kept as a number in a sorted list."""
    def __init__(s): s.b, s.n = [], [0] * 100
    def put(s, x, rule):
        ok = s.b[:bisect.bisect_right(s.b, 100 - x)]
        if rule == "best fit": h = ok[-1] if ok else 0
        elif rule == "worst fit": h = ok[0] if ok else 0
        elif rule == "careful fit": good = [q for q in ok if q + x == 100 or q + x <= 90]; h = good[-1] if good else ok[-1] if ok else 0
        else:
            N = s.n; up = lambda k: (N[k] + 1) ** 2 - N[k] ** 2 if k < 100 else 0; down = lambda k: (N[k] - 1) ** 2 - N[k] ** 2 if k else 0
            total = lambda q: up(q + x) + down(q)          # change of the sum of all squares
            h = min([0] + sorted(set(ok), reverse=True), key=total)
        if h: s.b.remove(h); s.n[h] -= 1
        if h + x < 100: bisect.insort(s.b, h + x); s.n[h + x] += 1
        return h == 0
def main(path):
    import loop; bad = []; R = []
    for n, l in enumerate(Path(path).read_text().splitlines()):
        try: R.append(json.loads(l))
        except ValueError: bad.append(f"line {n + 1} cannot be read")
    seen = collections.Counter((x["seed"], x["arm"]) for x in R); seeds = sorted({s for s, _ in seen})
    if len(seeds) != 96 or set(seen) != {(s, a) for s in seeds for a in ARMS} or max(seen.values()) > 1: bad.append(f"not complete: {len(R)} rows, {len(seeds)} streams, 96 x 7 = 672 needed, each once")
    S = {s: loop.stream(s) for s in seeds}
    for x in R:
        n = f"stream {x['seed']}, {x['arm']}"; I = S[x["seed"]]
        if [l[2] for l in x["log"]] != [sum(b) for b in I]: bad.append(n + ": items differ from the stream")
        if x["bins"] != sum(l[1] for l in x["log"]): bad.append(n + ": bins do not add up")
        if x["least"] != (sum(map(sum, I)) + 99) // 100: bad.append(n + ": least number is wrong")
        if x["arm"] in ("best fit", "sum of squares") and {l[0] for l in x["log"]} != {x["arm"]}: bad.append(n + ": fixed arm changed its rule")
    pick = [] if bad else R
    for x in pick:                                          # other packing program with the recorded choices, every row
        B = Bins()
        for k, (l, items) in enumerate(zip(x["log"], S[x["seed"]])):
            if sum(B.put(i, l[0]) for i in items) != l[1]: bad.append(f"stream {x['seed']}, {x['arm']}: block {k + 1} opens another number of bins"); break
    E = {(x["seed"], x["arm"]): x["bins"] * 100 / x["least"] - 100 for x in R}
    print(f"{len(R)} rows read, {len(pick)} packed again with other code; problems: {len(bad)}"); [print("  PROBLEM", b) for b in bad[:12]]
    if not bad:
        for n, a, b in (("C0", "look ahead", "best fit"), ("C1", "look ahead", "once"), ("C2", "look ahead", "sham"), ("C3", "mix", "best fit"), ("C4", "cheap", "best fit")):
            d = [E[s, a] - E[s, b] for s in seeds]; m = statistics.fmean(d); w = 2.629 * statistics.stdev(d) / len(d) ** .5; print(f"{n} {a} - {b}: {m:+.2f} ({m - w:+.2f} to {m + w:+.2f})  {'first is better' if m + w < 0 else 'first is worse' if m - w > 0 else 'not shown'}")
    return bool(bad)
if __name__ == "__main__": sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else H / "original/rows.jsonl"))
