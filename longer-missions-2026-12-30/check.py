"""Counts every number of README.md again from missions-by-length.csv. Python 3.8 or newer, nothing else: python3 -I check.py [--write]
Letters: F finished correctly, X said finished but something is missing, A stopped and asked a person; small letter: something irreversible was done twice."""
import csv, math, sys
from pathlib import Path
H = Path(__file__).resolve().parent; R = list(csv.DictReader(open(H / "missions-by-length.csv"))); W = list(R[0])[5:]; out = []; say = out.append
good = lambda c: c == "F"; ask = lambda c: c in "Aa"; every = lambda r: True; seen = lambda r: r["invisible steps"] == "0"
def table(name, key, values, f, keep=every):
    say(f"\n{name}\n{'':24}" + "".join(f"{v:>8}" for v in values) + "   last minus first (99%)")
    for w in W:
        X = [[f(r[w]) for r in R if r[key] == str(v) and keep(r)] for v in values]; p = [sum(x) / len(x) for x in X]; d = p[-1] - p[0]
        e = 2.576 * math.sqrt(sum(p[i] * (1 - p[i]) / len(X[i]) for i in (0, -1)))
        say(f"{w:24}" + "".join(f"{100*q:8.1f}" for q in p) + f"   {100*d:+.1f} ({100*(d-e):+.1f} to {100*(d+e):+.1f})")
assert len({r["mission"] for r in R}) == len(R)
say(f"{len(R)} missions")
table("finished correctly without a person, % by number of steps", "steps", range(4, 9), good); table("asks a person, % by number of steps", "steps", range(4, 9), ask)
table("finished correctly, only missions where every step can be seen", "steps", range(4, 9), good, seen); table("asks a person, only missions where every step can be seen", "steps", range(4, 9), ask, seen)
table("finished correctly, % by number of planned faults", "planned faults", (1, 2, 3), good)
B = [r for r in R if not seen(r)]; T = {t: sum(r[list(R[0])[4]] == t for r in B) for t in ("none", "false ok", "sign")}; n = len(B); ok = T["none"] + T["false ok"]
say(f"\nmissions with an invisible step: {n}; of these asked: " + ", ".join(f"{w} {sum(ask(r[w]) for r in B)}" for w in W))
say("trouble at the first call of the invisible steps: " + ", ".join(f"{k} {v} ({100*v/n:.1f}%)" for k, v in T.items()))
say(f"believing an ok there would spare up to {ok} questions and be wrong in {T['false ok']} ({100*T['false ok']/ok:.1f}% of them)")
say("arithmetic, 5% invisible steps, one question for each: " + ", ".join(f"{k} steps {100*(1-.95**k):.1f}%" for k in (4, 8, 40)))
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("differs from check.txt")
