"""Counts the five claims from the rows. count.py ROWS...   unit = one stream; 99% t interval per claim (five claims, 5% together)"""
import sys, statistics as st
D = {}; E = {}
for f in sys.argv[1:]:
    for l in open(f):
        s, n, k, h, m, r, a, b = l.rstrip("\n").split(";")
        if k == "e80": E.setdefault(n, {})[s] = float(a)
        else: assert (s, n, k, h) not in D; D[s, n, k, h] = (int(m), int(r), float(a), float(b))
S = sorted({k[0] for k in D}, key=int); T99 = {39: 2.7079, 11: 3.1058, 3: 5.8409}[len(S) - 1]
def v(s, n, K="01234", H="01", i=2):
    q = [D[s, n, k, h] for k in K for h in H if (s, n, k, h) in D]; return sum(x[i] for x in q) / sum(x[0] for x in q) if q else None
def ci(d): m = st.fmean(d); e = T99 * st.stdev(d) / len(d) ** .5; return m, m - e, m + e
W, L, N, A = "library that looks", "library", "nearest known pictures", "alarm on errors"
for name, d in (("C1 old returns: looks against library", [v(s, W, "3") - v(s, L, "3") for s in S]), ("C2 all: looks against nearest known pictures", [v(s, W) - v(s, N) for s in S]), ("C3 old returns: looks against nearest known pictures", [v(s, W, "3") - v(s, N, "3") for s in S]), ("C4 all: looks against alarm on errors", [v(s, W) - v(s, A) for s in S]), ("C5 really new: looks against refusing everything", [v(s, W, "4") for s in S])):
    m, a, b = ci(d); print(f"{name}: {m:+.3f} (99% {a:+.3f} to {b:+.3f}), above 0 in {sum(x > 0 for x in d)} of {len(d)}: {'SUPPORTED' if a > 0 else 'CONTRADICTED' if b < 0 else 'NOT SHOWN'}")
q = [(v(s, W, H="0"), v(s, N, H="0")) for s in S]; m, a, b = ci([x - y for x, y in q]); print(f"beside, C2 for visible changes only: {m:+.3f} (99% {a:+.3f} to {b:+.3f})")
print(f"{len(S)} streams. Beside, no verdict:"); print(f"{'agent':24}{'e80':>7}{'all':>8}{'goes on':>8}{'small ch':>9}{'returns':>8}{'new':>8}{'new, wrong costs 3':>20}{'hidden: goes on':>17}{'returns':>8}{'new':>8}")
for n in E:
    def a(*x, **y): q = [z for z in (v(s, n, *x, **y) for s in S) if z is not None]; return f"{st.fmean(q):+.3f}" if q else "-"
    print(f"{n:24}{st.fmean(E[n].values()):7.3f}{a():>8}{a('1'):>8}{a('2'):>9}{a('3'):>8}{a('4'):>8}{a('4', i=3):>20}{a('1', '1'):>17}{a('3', '1'):>8}{a('4', '1'):>8}")
