"""How much could the right arrangement for each kind of problem bring? Python 3.8 or newer, nothing else, about ten seconds.
python3 -I check.py [--write]   1. compares arrangements.csv with the published rows of ../coordination-and-memory-2026-12-29
                                2. counts the table of README.md again and compares with check.txt.  --write makes both files anew.
The arrangement is chosen on nine tenths of the problems of a kind and scored on the rest. The choice is made again in every one of 2,000 draws; copies of one problem always stay in the same tenth."""
import csv, io, math, random, sys
from pathlib import Path
H = Path(__file__).resolve().parent; Q = list(csv.DictReader(open(H.parent / "coordination-and-memory-2026-12-29" / "coordination.csv"))); K9 = [k for k in Q[0] if not k.startswith("any")]
buf = io.StringIO(); w = csv.writer(buf, lineterminator="\n"); w.writerow(K9); w.writerows([r[k] for k in K9] for r in Q); SAVE = "--write" in sys.argv
if SAVE: (H / "arrangements.csv").write_text(buf.getvalue())
elif (H / "arrangements.csv").read_text() != buf.getvalue(): sys.exit("arrangements.csv does not follow from the published rows")
R = list(csv.DictReader(open(H / "arrangements.csv"))); O = [k for k in R[0] if k not in ("kind", "problem")]; G = {}; out = []
for r in R: G.setdefault(r["kind"], []).append([float(r[o]) for o in O])
S1 = [O.index(o) for o in ("alone annealing", "alone tabu", "alone kick")]; ALL = list(range(len(O))); ORG = [j for j in ALL if j not in S1]; T, C = O.index("alone tabu"), O.index("coordinator"); SETS = {"all": ALL, "one": S1, "org": ORG}
def once(rnd, draw):
    tot = dict.fromkeys(SETS, 0.); t = c = 0
    for v in G.values():
        n = len(v); p = rnd.sample(range(n), n); fold = {i: k % 10 for k, i in enumerate(p)}; idx = [rnd.randrange(n) for _ in range(n)] if draw else list(range(n))
        s = [[0.] * len(O) for _ in range(10)]; m = [0] * 10
        for i in idx:
            f = fold[i]; m[f] += 1; s[f] = [a + b for a, b in zip(s[f], v[i])]
        full = [sum(x) for x in zip(*s)]; t += full[T] / n; c += full[C] / n
        for k, J in SETS.items():
            tot[k] += sum(s[f][min(J, key=lambda j: full[j] - s[f][j])] for f in range(10) if m[f]) / n     # same number of rows for every j, so sums rank like means
    K = len(G); a, o, g = (tot[k] / K for k in ("all", "one", "org")); t /= K; c /= K
    return a - t, o - t, a - o, g - o, c - o
N = ("any arrangement per kind, against tabu", "right single method per kind, against tabu", "any arrangement, against right single", "organisations only, against right single", "coordinator, against right single")
r = random.Random(123); P = [once(r, False) for _ in range(300)]; B = [once(r, True) for _ in range(2000)]
for i, n in enumerate(N):
    b = sorted(x[i] for x in B); out.append(f"{n:45} {sum(x[i] for x in P) / len(P):+.3f}   99% {b[10]:+.3f} to {b[1989]:+.3f}   95% {b[50]:+.3f} to {b[1949]:+.3f}")
F = O.index("coordinator, no feedback"); D = [[v[C] - v[F] for v in g] for g in G.values()]; m = [sum(d) / len(d) for d in D]; e = 2.576 * math.sqrt(sum(sum((x - a) ** 2 for x in d) / (len(d) - 1) / len(d) for d, a in zip(D, m))) / len(D); a = sum(m) / len(m)
out.append(f"{'coordinator with feedback, against without':45} {a:+.3f}   99% {a-e:+.3f} to {a+e:+.3f}   (no choice involved, normal interval)")
out.append("best arrangement on these rows, by kind: " + ", ".join(f"{k}: {O[min(ALL, key=lambda j: sum(x[j] for x in g))]}" for k, g in G.items()))
t = "\n".join(out) + "\n"; print(t, end="")
if SAVE: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("differs from check.txt")
