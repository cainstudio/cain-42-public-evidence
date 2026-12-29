"""Recalculates every number of README.md. Every circuit is tried on every possible input; no engine code is needed. Python 3 only.  python3 -I check.py [--write]"""
import hashlib, json, sys
from pathlib import Path
H = Path(__file__).resolve().parent; out = []; say = out.append
def number(v): return sum(b << i for i, b in enumerate(v))
WANT = {
    "add 3+3 bit 2": (6, lambda v: (number(v[:3]) + number(v[3:])) // 4 % 2), "add 4+4 carry": (8, lambda v: number(v[:4]) + number(v[4:]) >= 16),
    "times 3x3 bit 2": (6, lambda v: number(v[:3]) * number(v[3:]) // 4 % 2), "times 3x3 bit 3": (6, lambda v: number(v[:3]) * number(v[3:]) // 8 % 2),
    "times 4x4 bit 3": (8, lambda v: number(v[:4]) * number(v[4:]) // 8 % 2), "majority of 7": (7, lambda v: sum(v) >= 4), "count of 7 bit 1": (7, lambda v: sum(v) % 4 >= 2),
    "divisible by 3, 7 bits": (7, lambda v: number(v) % 3 == 0), "divisible by 5, 7 bits": (7, lambda v: number(v) % 5 == 0), "square of 6 bits, bit 5": (6, lambda v: number(v) ** 2 // 32 % 2),
    "less, 4 bits": (8, lambda v: number(v[:4]) < number(v[4:])), "three 2-bit numbers, sum bit 1": (6, lambda v: (number(v[:2]) + number(v[2:4]) + number(v[4:])) // 2 % 2)}
GATE = {0: lambda a, b: a and b, 1: lambda a, b: a or b, 2: lambda a, b: not (a and b), 3: lambda a, b: not (a or b)}
def wrong(program):
    """names of the tasks for which some input gives a wrong answer"""
    bad = []
    for name, (n, want) in WANT.items():
        for x in range(2 ** n):
            v = [bool(x >> i & 1) for i in range(n)]; w = v[:]
            for o, a, b in program[name]: w.append(bool(GATE[o](w[a], w[b])))
            if w[-1] != bool(want(v)): bad.append(name); break
    return bad
R = json.loads((H / "record.json").read_text())["generations"]; before = None
for r in R:
    b = (H / f"generation_{r['generation']}.json").read_bytes().strip(); c = json.loads(b); assert set(c) == set(WANT)
    n = sum(map(len, c.values())); assert n == r["gates"]; assert hashlib.sha256(b).hexdigest() == r["program_sha256"], "another program"
    assert before in (None, r["parent_sha256"]), "does not start from the generation before"; before = r["program_sha256"]
    say(f"generation {r['generation']}: {len(c)} circuits, {n} gates, wrong circuits: {len(wrong(c))}, recorded steps: {len(r['states'])}, last: {r['states'][-1]}")
say(f"gates saved by generation 2: {R[0]['gates'] - R[1]['gates']}")
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("DIFFERENT from check.txt")
else: print("same as check.txt")
