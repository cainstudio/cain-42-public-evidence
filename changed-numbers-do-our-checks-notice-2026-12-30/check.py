"""Counts the tables of README.md again from before.jsonl and after.jsonl. Python 3 only: python3 -I check.py"""
import collections, json, sys
from pathlib import Path
H = Path(__file__).resolve().parent; out = []; say = out.append; KINDS = ("noticed", "only visible", "not noticed", "undecided")
read = lambda n: [json.loads(l) for l in (H / n).read_text().splitlines()]; key = lambda r: (r["package"], r["change"], r["file"], r["line"], r["old"], r["new"])
R = {n: read(n + ".jsonl") for n in ("before", "after")}; X = {n: {key(r): r["result"] for r in v if "result" in r} for n, v in R.items()}; seen = {r["package"] for r in R["before"] if "result" not in r}
tested = {k[0] for k in X["before"]}; say(f"{len(seen)} packages, {len(tested)} testable, {len(X['before'])} changes")
same = set(X["before"]) & set(X["after"]); say(f"the same changes were made again after the repair: {len(same)} of {len(X['before'])}")
for n in ("before", "after"): c = collections.Counter(X[n][k] for k in same); say(f"{n:7}" + "".join(f"  {k} {c[k]} ({100 * c[k] / len(same):.0f}%)" for k in KINDS))
say("moves: " + ", ".join(f"{a} -> {b} {n}" for (a, b), n in sorted(collections.Counter((X["before"][k], X["after"][k]) for k in same).items()) if a != b))
full = lambda n: sum(all(X[n][k] == "noticed" for k in same if k[0] == p) for p in tested); say(f"packages where every change was noticed: before {full('before')}, after {full('after')}")
say(""); say(f"{'package':50} noticed, only visible, not noticed, undecided: before | after")
for p in sorted(tested): f = lambda n: "%d %d %d %d" % tuple(sum(X[n][k] == w for k in same if k[0] == p) for w in KINDS); say(f"{p:50} {f('before')} | {f('after')}")
say(""); say("not testable: " + ", ".join(sorted(seen - tested)))
t = "\n".join(out) + "\n"; print(t, end="")
if "--write" in sys.argv: (H / "check.txt").write_text(t)
elif (H / "check.txt").read_text() != t: sys.exit("the output differs from check.txt")
