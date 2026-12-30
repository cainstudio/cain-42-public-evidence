"""python3 -I recheck.py           counts the five planned tests again from the raw rows (plain Python, seconds)
python3 -I recheck.py --world   makes 16 of the 160 networks again and lets failures spread part by part (needs numpy, about a minute)"""
import io, sys
COMPARE, SHOWN = "--world" not in sys.argv, sys.stdout
if COMPARE: sys.stdout = io.StringIO()        # keep the output, to compare it at the end
import glob, json, math, os, random, statistics as st, sys
H = os.path.dirname(os.path.abspath(__file__)); R = sorted((json.loads(l) for p in glob.glob(f"{H}/exam-rows-?.jsonl") for l in open(p)), key=lambda r: r["name"]); assert len({r["name"] for r in R}) == len(R) == 160
def show(t, d): m, s = st.fmean(d), st.stdev(d) / math.sqrt(len(d)); print(f"{t}: {m:+.3f} ({m - 2.61 * s:+.3f} to {m + 2.61 * s:+.3f}), n {len(d)}")
if "--world" not in sys.argv:
    e = [r["error"] for r in R]; tip = lambda r, k: abs(r["half"][k] - r["half"]["true"]); show("T1 damage error, learned - best simple", [x["learned"] - x[r["simple choice"]] for x, r in zip(e, R)]); show("T2 tipping error, learned - best simple", [tip(r, "learned") - tip(r, r["simple choice"]) for r in R])
    show("T3 damage after protection, learned plan - worst when hit", [r["protected"]["learned plan"] - r["protected"]["worst when hit"] for r in R]); show("T4 right world minus 0.75", [(r["name"].split("|")[2] == r["says"]) - .75 for r in R]); show("T5 damage error, learned - size curve", [x["learned"] - x["size curve"] for x in e])
    for w in ("threshold", "contagion"):
        Q = [r for r in R if r["name"].split("|")[2] == w]; print(f"{w}: right world {sum(r['says'] == w for r in Q)} of {len(Q)}; damage small {st.fmean(r['small damage'] for r in Q):.2f}, large {st.fmean(r['big damage'] for r in Q):.2f}")
        for n, k in (("damage error", "error"), ("damage after protection", "protected")): print(f"  {n}: " + ", ".join(f"{a} {st.fmean(r[k][a] for r in Q):.3f}" for a in R[0][k]))
else:
    sys.path.insert(0, H); import world as v; gap = []
    for r in R[::10]:
        s = v.System(r["name"]); nb = [[j for j in range(v.N) if s.A[i][j]] for i in range(v.N)]; q = random.Random(r["name"] + "again"); c = []
        for z in v.BIG:
            D = []
            for _ in range(60):
                bad = set(q.sample(range(v.N), z)); fresh = set(bad); quiet = 0
                while quiet < (4 if s.rule == "threshold" else 1):
                    if s.rule == "threshold": new = {i for i in range(v.N) if i not in bad and nb[i] and sum(j in bad for j in nb[i]) >= s.phi[i] * len(nb[i]) and q.random() < .9}
                    else: new = {i for i in range(v.N) if i not in bad and any(j in fresh and q.random() < s.p for j in nb[i])}
                    bad |= new; fresh = new; quiet = 0 if new else quiet + 1
                D.append(len(bad) / v.N)
            c.append(st.fmean(D))
        gap += [a - b for a, b in zip(c, r["curve"])]
    print(f"{len(R[::10])} networks, {len(gap)} points: mean difference {st.fmean(gap):+.4f}, mean absolute {st.fmean(map(abs, gap)):.4f}, largest {max(map(abs, gap)):.3f}")
if COMPARE:
    TEXT, sys.stdout = sys.stdout.getvalue(), SHOWN; print(TEXT, end="")
    if TEXT != (__import__("pathlib").Path(__file__).resolve().parent / "recheck.txt").read_text(): sys.exit("the output differs from recheck.txt")
