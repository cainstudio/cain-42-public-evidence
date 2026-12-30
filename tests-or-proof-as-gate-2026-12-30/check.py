#!/usr/bin/env python3
"""Runs both counts again from the raw rows, compares them with the published texts, and compares the two checks on all 2^32 inputs. Python 3 only."""
import gzip, hashlib, json, re, subprocess, sys, tempfile
from pathlib import Path
H = Path(__file__).resolve().parent; bad = 0
def say(ok, *a):
    global bad
    bad += not ok; print(*a, "" if ok else "  DIFFERS")
for l in (H / "LOCKED.sha256").read_text().splitlines():
    h, n = l.split()
    if n == "engine.so": print("not here:", n, "(built from engine.c)")
    elif n == "core.py": print("one line altered:", n, "(the private path of our copy of z3)")
    else: say(hashlib.sha256((H / n).read_bytes()).hexdigest() == h, "as locked before the run:", n)
raw = gzip.decompress((H / "lines.jsonl.gz").read_bytes()); say(hashlib.sha256(raw).hexdigest() == "ce77d1e996ce7b3e5d615a7980f9731e2cc052c88955dcc4f37995e1f80dfa4c", "raw rows as written down before any score was read:", raw.count(b"\n"), "rows")
rows = lambda f, w: {(r["task"], a): w(r["wrong"]) for r in map(json.loads, (H / f).read_text().splitlines()) for a in r["arms"]}
A, B = rows("truth.jsonl", lambda w: w[0]), rows("second_count/truth_0.jsonl", lambda w: w); say(len(A) == 1440 and len(B) == 2640 and all(B[k] == v for k, v in A.items()), "wrong inputs found by two different programs are equal for", len(A), "of", len(B), "end programs; the others were checked by the second one only")
say(not any(v for (t, a), v in B.items() if a not in ("random", "edges", "million")), "no proven program is wrong on any input:", sum(a not in ("random", "edges", "million") for t, a in B), "end programs")
with tempfile.TemporaryDirectory() as d:
    (Path(d) / "lines.jsonl").write_bytes(raw); (Path(d) / "truth_0.jsonl").write_bytes((H / "truth.jsonl").read_bytes()); run = lambda *a: subprocess.run([sys.executable, "-I", *map(str, a)], capture_output=True, text=True).stdout
    one = run(H / "count.py", d); two = run(H / "second_count/count174.py", Path(d) / "lines.jsonl", H / "second_count/truth")
say(one == (H / "result.txt").read_text(), "first count gives result.txt again"); say(two == (H / "second_count/count174.txt").read_text(), "second count gives its text again")
a, b = [re.findall(r"([+-]\d+\.\d\d) \(([+-]\d+\.\d\d) to ([+-]\d+\.\d\d)\) (SUPPORTED|CONTRADICTED|NOT SHOWN)", s)[:6] for s in (one, two)]; say(len(a) == 6 and a == b, "both counts agree on tests 3 to 8")
for l in one.splitlines():
    if l.startswith("test "): print(l)
print("everything agrees" if not bad else f"{bad} differences"); raise SystemExit(bool(bad))
