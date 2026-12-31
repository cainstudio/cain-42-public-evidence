"""Compares the hashes and counts every number of the page again from the raw tables. Python 3 only."""
import hashlib, statistics as st
from pathlib import Path
H = Path(__file__).resolve().parent
for l in (H / "SHA256SUMS").read_text().splitlines() if (H / "SHA256SUMS").exists() else []:
    h, f = l.split(None, 1); f = f.lstrip("*./ ")
    if hashlib.sha256((H / f).read_bytes()).hexdigest() != h: raise SystemExit("changed file: " + f)
T = lambda f, k: [list(map(float, l.split())) for l in (H / f).read_text().splitlines() if len(l.split()) == k]
se = lambda d: st.stdev(d) / len(d) ** .5
N = ["ROUTE", "COVER", "MACHINES", "SITES"]
print("TRANSFER: solver tuned on one family, used on another; gain over the start rule, mean (standard error), 8 rounds")
A = [l.split() for l in (H / "transfer.txt").read_text().splitlines()]; neg = 0
for g in range(4):
    x = [list(map(float, [r[3], *r[6:]])) for r in A if int(r[1]) == g]; o = []
    for f in range(5):
        d = [r[1 + f] - r[0] for r in x]; m = st.fmean(d); neg += f < 4 and f != g and m < 0; o.append(f"{(N + ['ALL FOUR'])[f]} {m:+.4f} ({se(d):.4f})")
    print(f"used on {N[g]}: tuned on " + ", ".join(o))
print(f"pairs of different families below the start rule: {neg} of 12")
R = {}
for r in T("combinations.txt", 17): R.setdefault(r[0], []).append(r[2:])
def g(n, f):
    d = [st.fmean(f(r) for r in v) for v in R.values()]; m, s = st.fmean(d), se(d)
    print(f"{n}: {m:+.4f} ({m - 2.179 * s:+.4f} to {m + 2.179 * s:+.4f}), better in {sum(x > 0 for x in d)} of {len(d)} rounds")
print("COMBINING AND TRYING: mean over four families, 95% interval")
assert len(R) == 13
g("two foreign solvers combined against one", lambda r: st.fmean(r[4:7]) - st.fmean(r[1:4]))
for i, n in ((9, 16), (10, 64), (11, 256)): g(f"best of eight options minus the one chosen after {n} runs", lambda r: r[8] - r[i])
g("head start from transfer after 2,560 runs", lambda r: r[13] - r[12])
W = ["true rules known, best experiments", "true rules known, random experiments", "all ways of acting equally likely", "causes add up", "learns the rules, 36 settings", "learns the rules, fine-grained"]
for f, k in (("hidden-rules-40.txt", 11), ("hidden-rules-120.txt", 11), ("hidden-rules-fine.txt", 13)):
    X = T(f, k); print(f"HIDDEN RULES {f}: {len(X)} worlds, 12 tasks each")
    for i in range((k - 1) // 2): a = [100 * x[1 + 2 * i] for x in X]; b = [x[2 + 2 * i] for x in X]; print(f"{W[i]}: network right {st.fmean(a):.1f}% ({se(a):.1f}), error {st.fmean(b):.4f} ({se(b):.4f})")
    j = (k - 1) // 2 - 1; d = [x[2 + 2 * j] - x[2] for x in X]; print(f"room left above '{W[j]}': {st.fmean(d):.4f} ({se(d):.4f})")
D = {k: [r for r in T("broken-assumptions.txt", 4) if r[0] == k] for k in range(3)}
print(f"BROKEN ASSUMPTIONS: {len(D[0])} tasks of each kind; monitor set to 5% false alarms")
for k, n in enumerate(("assumptions hold", "hidden common cause", "strengths changed")):
    e = [r[3] for r in D[k]]; q = [sorted(abs(r[j]) for r in D[0])[int(.95 * len(D[0]))] for j in (1, 2)]
    print(f"{n}: error {st.fmean(e):.4f} ({se(e):.4f}), noticed after 20 samples {100 * sum(abs(r[1]) > q[0] for r in D[k]) / len(e):.0f}%, after 40 {100 * sum(abs(r[2]) > q[1] for r in D[k]) / len(e):.0f}%")
print((H / "same-cause-or-lookalike.txt").read_text().rstrip())
