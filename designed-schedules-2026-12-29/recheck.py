"""python3 -I recheck.py            counts both exams again from the raw rows and saved designs (plain Python, under a minute)
python3 -I recheck.py --solve    makes the problems again, solves a sample with the five exact methods and really executes the best design (needs a C compiler)"""
import ctypes, glob, importlib.util, json, math, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__))
def load(name, path): s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def count():
    J = [(f, subprocess.Popen([sys.executable, "-I", f"{H}/{f}/second.py", "count"], stdout=subprocess.PIPE, text=True)) for f in ("choose", "invent")]
    for f, p in J: print(f"== {f}"); print(p.communicate()[0], end=""); assert p.returncode == 0
    s = load("s", f"{H}/invent/second.py"); R = s.rows(); L = {}
    for p in sorted(glob.glob(f"{H}/invent/design-?.json")):
        for k, v in json.load(open(p)).items(): L.setdefault(k, []).append([math.log10(s.clock(v["design"], r)) for r in R])
    G = {}
    for i, r in enumerate(R): G.setdefault(r["name"].rsplit("|", 1)[0], []).append(i)
    mean = lambda v: math.fsum(v) / len(v)
    print(f"{len(R)} problems in {len(G)} groups; typical cost in microseconds:")
    for k, v in L.items(): a = [mean(c) for c in zip(*v)]; print(f"  {k}: {10 ** mean([mean([a[i] for i in g]) for g in G.values()]):.0f}")
def solve():
    subprocess.run(["cc", "-O2", "-shared", "-fPIC", "-o", f"{H}/choose/solve.so", f"{H}/choose/solve.c"], check=True); c = load("choose", f"{H}/choose/choose.py"); s = load("s", f"{H}/invent/second.py")
    BRAND = {"value steps of weight": lambda r, R, w: (w * r.randint(1, 3), w), "two sizes": lambda r, R, w: (r.randint(1, R), R if r.random() < .5 else R // 2 + 1), "square": lambda r, R, w: (w * w // R + 1, w), "root": lambda r, R, w: (math.isqrt(w * R) + 1, w),
             "odd bonus": lambda r, R, w: (w + (R // 10 if w % 2 else 0), w), "strong, tiny noise": lambda r, R, w: (w + R // 5 + r.randint(0, 3), w), "rare treasures": lambda r, R, w: (min(100 * R, int(R / 100 * r.random() ** -1.1) + 1), w), "valley": lambda r, R, w: (R // 2 + abs(w - R // 2) + 1, w)}
    c.FRESH.update(BRAND); A = [json.loads(l) for f in ("choose", "invent") for p in sorted(glob.glob(f"{H}/{f}/exam-rows-?.jsonl")) for l in open(p)]; A.sort(key=lambda r: r["name"]); same = again = bad = 0
    for i, r in enumerate(A):
        p, w, C = c.problem(r["name"]); same += (len(p), C, sum(p)) == (r["n"], r["C"], r["P"])
        if i % 20 == 0:
            again += 1; o = {m: c.run(m, p, w, C, c.LIMIT) for m in c.M}; bad += {m: round(t, 3) if v >= 0 else None for m, (v, t) in o.items()} != r["cost"] or max((v for v, _ in o.values() if v >= 0), default=None) != r["answer"]
    print(f"made again: {len(A)} problems, equal {same}; solved again {again} with all five methods, different answer or cost {bad}")
    d = min((json.load(open(p))["evolved"] for p in glob.glob(f"{H}/invent/design-?.json")), key=lambda e: e["training score"])["design"]; done = wrong = far = 0
    for r in s.rows()[::6]:
        p, w, C = c.problem(r["name"]); W = dict.fromkeys(c.M, 0.0); used = 0.0; got = None
        for m, t in [[[c.M[m]], t] for m, t in s.side(d, r)] + [[c.M, 2.0 ** i] for i in range(40)]:
            for a in m:
                x, y = c.run(a, p, w, C, W[a] + t)
                if x >= 0: got = (x, used + y - W[a]); break
                W[a] += t; used += t
            if got: break
        done += 1; wrong += got[0] != r["answer"]; far += not .19 <= got[1] / s.clock(d, r) <= 3
    print(f"best design really executed: {done} problems, wrong answers {wrong}, cost outside 0.19 to 3 times the calculated one {far}")
if __name__ == "__main__": solve() if "--solve" in sys.argv else count()
