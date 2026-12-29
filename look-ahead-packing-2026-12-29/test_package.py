"""Damages copies of the package; every damage must be noticed. python3 -I test_package.py"""
import json, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
P = Path(__file__).resolve().parent; ROWS = (P / "original/rows.jsonl").read_text().splitlines()
def edit(i, f): x = json.loads(ROWS[i]); f(x); L = list(ROWS); L[i] = json.dumps(x); return L
def bins(x): x["bins"] -= 5
def seed(x): x["seed"] += 1
def both(x): x["bins"] -= 5; x["log"][3][1] -= 5
def verify(L):
    with tempfile.TemporaryDirectory() as t: q = Path(t) / "r"; q.write_text("\n".join(L) + "\n"); r = subprocess.run([sys.executable, "-I", P / "verify.py", q], capture_output=True, text=True); return r.returncode, r.stdout
def reproduce(damage):
    with tempfile.TemporaryDirectory() as t: q = Path(t) / "p"; shutil.copytree(P, q); damage(q); r = subprocess.run([sys.executable, "-I", q / "reproduce.py", "nonsense"], capture_output=True, text=True); return r.returncode, r.stdout + r.stderr
V = {"untouched": (ROWS, 0), "one row missing": (ROWS[:-1], 1), "cut in the middle of a line": (ROWS[:-1] + [ROWS[-1][:50]], 1), "row twice": (ROWS + ROWS[:1], 1), "better score written in": (edit(3, bins), 1), "other stream number": (edit(3, seed), 1), "score and log changed together": (edit(3, both), 1), "rows of a changed name": (edit(3, lambda x: x.update(arm="cheap")), 1)}
if __name__ == "__main__":
    ok = True
    with ThreadPoolExecutor(3) as e:
        for (n, (L, want)), (c, o) in zip(V.items(), e.map(lambda v: verify(v[0]), V.values())): good = c == want; ok &= good; print("OK  " if good else "FAIL", n, "->", "problem reported" if c else "clean")
    for n, d in (("changed program", lambda q: (q / "closed_loop/loop.py").write_text((q / "closed_loop/loop.py").read_text() + "\n# x\n")), ("changed plan", lambda q: (q / "original/PLAN.md").write_text("x"))): c, o = reproduce(d); good = c != 0 and "changed files: none" not in o and "changed files" in o; ok &= good; print("OK  " if good else "FAIL", n, "-> named" if good else o[:200])
    print("ALL OK" if ok else "FAILED"); sys.exit(not ok)
