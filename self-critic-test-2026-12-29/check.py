"""Repeats the count, the locked scoring and the fixed program from the files here. Python 3 only.  python3 -I check.py [--write]"""
import collections, hashlib, json, subprocess, sys, tempfile
from pathlib import Path
H = Path(__file__).resolve().parent; out = []; say = out.append; rd = lambda n: {r["package"]: r for r in map(json.loads, open(H / n))}
for l in (H / "fixed_before_the_key.txt").read_text().splitlines():
    h, n = l.split()
    if n == "PLAN.md": h = "4fb9055870a6d4698fd215a618346969be8719835e3018a675f1181ee41cca7f"    # the published plan: one folder name of our computer is left out, so the locked hash does not fit it
    assert hashlib.sha256((H / n).read_bytes()).hexdigest() == h, f"{n} was changed"
say("6 files as locked: format, scoring, fixed program, three answer files; the plan with one folder name left out")
K, P = rd("key.jsonl"), rd("packages.jsonl"); assert sorted(K) == sorted(P) and len(K) == 80
E = [p for p in K if K[p]["error"]]; L = [p for p in E if K[p]["listed"]]; N = [p for p in E if not K[p]["listed"]]; G = [p for p in K if not K[p]["error"]]
say(f"80 studies: {len(L)} with an announced kind of error, {len(N)} with an unannounced one, {len(G)} good")
for n, f in (("AI critic 1", "answers_c1.jsonl"), ("AI critic 2", "answers_c1b.jsonl"), ("fixed program", "answers_c2.jsonl")):
    A = rd(f); right = lambda p: A[p]["verdict"] == "reject" and (A[p]["kind"] == K[p]["error"] or A[p]["file"] == K[p]["file"] and abs(int(A[p]["line"]) - K[p]["line"]) <= 1)
    say(f"{n}: announced {sum(map(right, L))} of {len(L)}, unannounced {sum(map(right, N))} of {len(N)}, good work rejected {sum(A[p]['verdict'] == 'reject' for p in G)} of {len(G)}, seconds {sum(a['seconds'] for a in A.values()):.0f}")
c = collections.Counter(K[p]["error"] for p in L); say("kinds: " + ", ".join(f"{k} {c[k]}" for k in sorted(c)))
r = lambda *a: subprocess.run([sys.executable, "-I", *map(str, a)], capture_output=True, text=True, check=True).stdout
S = r(H / "score.py", H / "key.jsonl", *(f"{n}={H / f}" for n, f in (("C1", "answers_c1.jsonl"), ("C2", "answers_c2.jsonl"), ("C1b", "answers_c1b.jsonl")))); say("locked scoring program: " + " / ".join(l for l in S.splitlines() if l.startswith(("K1", "K2", "VERDICT"))))
with tempfile.TemporaryDirectory() as t:
    for p, x in P.items():
        (Path(t) / p).mkdir()
        for f, s in x["files"].items(): assert "/" not in f; (Path(t) / p / f).write_bytes(s.encode())
    new = {a["package"]: a for a in map(json.loads, r(H / "c2.py", t).splitlines())}
old = rd("answers_c2.jsonl"); d = lambda a: {k: v for k, v in a.items() if k != "seconds"}; say(f"fixed program run again: {sum(d(new[p]) == d(old[p]) for p in old)} of 80 answers the same")
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("differs from check.txt")
