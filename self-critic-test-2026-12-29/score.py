"""W9: scores critics against the key. score.py KEY.jsonl NAME=ANSWERS.jsonl ...   (first name = C1, second = C2 for the paired test)
key line: package, error (kind, or null when good), file, line, listed (false for the kind nobody was told about), void (true if a real unplanned error was confirmed)"""
import json, math, sys
VISIBLE = {"arithmetic", "wrong sign", "missing rows", "exam used for learning", "counted twice", "wrong identity"}
def rd(f): R = [json.loads(l) for l in open(f) if l.strip()]; D = {r["package"]: r for r in R}; assert len(D) == len(R), f"{f}: a package twice"; return D
def tail(k, n, p): return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))
def limit(k, n, a):  # exact upper limit with error a
    if n == 0 or k == n: return 1.
    lo, hi = 0., 1.
    for _ in range(60): m = (lo + hi) / 2; lo, hi = (m, hi) if tail(k, n, m) > a else (lo, m)
    return hi
def two(k, n): return (1 - limit(n - k, n, .025), limit(k, n, .025)) if n else (0., 1.)
def number(x):
    try: return int(str(x).strip())
    except ValueError: return None
kind = lambda x: str(x or "").strip().lower()
def found(k, a): n = number(a.get("line")); return a["verdict"] == "reject" and (kind(a.get("kind")) == kind(k["error"]) or (a.get("file") == k["file"] and n is not None and abs(n - int(k["line"])) <= 1))
def paired(x, y): b = sum(p and not q for p, q in zip(x, y)); c = sum(q and not p for p, q in zip(x, y)); return b, c, (sum(math.comb(b + c, i) for i in range(b, b + c + 1)) / 2 ** (b + c) if b + c else 1.)
def main(key, crit):
    K = {p: k for p, k in rd(key).items() if not k.get("void")}; bad = [p for p in sorted(K) if K[p]["error"] and K[p]["listed"]]; new = [p for p in sorted(K) if K[p]["error"] and not K[p]["listed"]]; good = [p for p in sorted(K) if not K[p]["error"]]; F, out = {}, {}
    print(f"{len(K)} packages count: {len(bad)} with a listed error, {len(new)} with an unlisted one, {len(good)} good")
    for n, f in crit:
        A = rd(f); assert set(K) <= set(A), f"{n}: answers are missing"; assert all(a["verdict"] in ("accept", "reject") for a in A.values()); F[n] = [found(K[p], A[p]) for p in bad]; w = sum(A[p]["verdict"] == "reject" for p in good); h = sum(F[n]); u = sum(found(K[p], A[p]) for p in new); r = sum(A[p]["verdict"] == "reject" for p in bad) - h
        print(f"{n}: found {h}/{len(bad)} ({two(h, len(bad))[0]:.0%} to {two(h, len(bad))[1]:.0%}); rejected for a wrong reason {r}; good work rejected {w}/{len(good)} ({two(w, len(good))[0]:.0%} to {two(w, len(good))[1]:.0%}), one-sided limit {limit(w, len(good), .05):.1%}; unlisted found {u}/{len(new)}"); out[n] = (h, w, limit(w, len(good), .05))
        for k in sorted({K[p]["error"] for p in bad}): I = [i for i, p in enumerate(bad) if K[p]["error"] == k]; print(f"    {k}: {sum(F[n][i] for i in I)}/{len(I)}")
    a, b = [n for n, _ in crit][:2]; x = paired(F[a], F[b]); V = [i for i, p in enumerate(bad) if K[p]["error"] in VISIBLE]; y = paired([F[a][i] for i in V], [F[b][i] for i in V]); k1, k2 = x[2] < .05, out[a][2] < .20
    print(f"K1 {a} against {b}: only {a} {x[0]}, only {b} {x[1]}, p = {x[2]:.4f}: {'met' if k1 else 'not met'}; only kinds a program can see: {y[0]} to {y[1]}, p = {y[2]:.4f}\nK2 limit {out[a][2]:.1%} below 20%: {'met' if k2 else 'not met'}")
    v = "It is not shown that the critic leaves good work alone." if not k2 else "In made-up studies the critic found planted errors of these kinds more often than a fixed program, and rarely rejected good work." if k1 else "No advantage over a fixed program shown."; print("VERDICT:", v + (" This holds over all kinds only, not for those a program can see." if k1 and k2 and y[2] >= .05 else "")); return k1, k2, x, y, out
if __name__ == "__main__": main(sys.argv[1], [a.split("=", 1) for a in sys.argv[2:]])
