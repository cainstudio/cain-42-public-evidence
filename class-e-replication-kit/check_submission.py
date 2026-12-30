"""python3 -I check_submission.py results.csv     Python 3.8 or newer, nothing else.
Looks for missing rows, calculates F1 to F5 and applies the rule of CLASS_E_PROTOCOL.md, section 3.
A help for the arithmetic. It cannot see who ran the program, or how, and it awards nothing."""
import csv, math, random, statistics as st, sys
ARMS = ("no_feedback", "programs", "results_ignored", "strategy"); WORLD = {**{c: "home" for c in range(1, 9)}, 9: "foreign_1", 10: "foreign_2"}

def read(path):
    H = {}
    for r in csv.DictReader(open(path, newline="")):
        k = r["line"], r["arm"], int(r["cycle"]); v = float(r["waste_percent"])
        if k[1] not in ARMS or WORLD.get(k[2]) != r["world"]: sys.exit(f"unknown arm, cycle or world: {r}")
        if k in H: sys.exit(f"row given twice: {k}")
        if not math.isfinite(v) or v < 0: sys.exit(f"impossible waste: {r}")
        H[k] = v
    return H

def wilcoxon(d):
    """two-sided, normal approximation, mean ranks for ties, zeros left out"""
    d = sorted((x for x in d if x), key=abs); n = len(d); w = i = ties = 0
    if not n: return 1.0
    while i < n:
        j = i
        while j < n and abs(d[j]) == abs(d[i]): j += 1
        w += sum(x > 0 for x in d[i:j]) * (i + 1 + j) / 2; ties += (j - i) ** 3 - (j - i); i = j
    return math.erfc(abs(w - n * (n + 1) / 4) / math.sqrt(n * (n + 1) * (2 * n + 1) / 24 - ties / 48) / math.sqrt(2))

def analyse(H):
    N = sorted({k[0] for k in H}); m = lambda n, a, cs: st.fmean(H[n, a, c] for c in cs); later = range(2, 9)
    gap = lambda n, cs: m(n, "no_feedback", cs) - m(n, "programs", cs)
    D = {"F1": [gap(n, later) for n in N], "F2": [m(n, "results_ignored", later) - m(n, "programs", later) for n in N], "F3": [gap(n, (6, 7, 8)) - gap(n, (2, 3, 4)) for n in N],
         "F4": [m(n, "no_feedback", later) - m(n, "strategy", later) for n in N], "F5": [gap(n, (9, 10)) for n in N]}
    out, top, rng = {}, 0.0, random.Random(1)
    for i, (k, d) in enumerate(sorted(D.items(), key=lambda x: wilcoxon(x[1]))):
        top = max(top, min(1.0, wilcoxon(d) * (5 - i))); b = sorted(st.fmean(rng.choices(d, k=len(d))) for _ in range(10000))
        out[k] = dict(mean=st.fmean(d), low=b[250], high=b[9749], median=st.median(d), better=sum(x > 0 for x in d), worse=sum(x < 0 for x in d), p=top)
    return {k: out[k] for k in sorted(out)}

def verdict(q, lines, missing):
    if lines < 60 or missing: return "INCOMPLETE"
    sign = lambda f: 0 if q[f]["p"] >= .05 else 1 if min(q[f]["mean"], q[f]["median"]) > 0 else -1 if max(q[f]["mean"], q[f]["median"]) < 0 else 0
    s = sign("F1"), sign("F2"); return "CONTRADICTED" if -1 in s else "REPLICATED" if s == (1, 1) else "NOT REPLICATED"

if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    H = read(sys.argv[1]); N = {k[0] for k in H}; missing = [(n, a, c) for n in sorted(N) for a in ARMS for c in WORLD if (n, a, c) not in H]
    print(f"{len(N)} lines, {len(H)} rows, {len(missing)} missing" + (f", first: {missing[0]}" if missing else ""))
    if missing or not N: sys.exit("result by the rule: INCOMPLETE")
    q = analyse(H)
    for k, x in q.items(): print(f"{k}: {x['mean']:+.3f} [{x['low']:+.3f}, {x['high']:+.3f}], median {x['median']:+.3f}, better:worse {x['better']}:{x['worse']}, corrected p {x['p']:.2g}")
    print("result by the rule:", verdict(q, len(N), missing)); print("Whether this counts as Class E depends on who did it and how, see CLASS_E_PROTOCOL.md.")
