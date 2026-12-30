#!/usr/bin/env python3
"""After the run: the exam checks the chains of its own worlds, but not those of the donor worlds whose settings the arm 'given' starts with. This does.
    python3 donors.py run"""
import json, sys
from pathlib import Path
sys.path.insert(0, "kernel"); import gate
d = Path(sys.argv[1]); seal = json.loads((d / "SEALED.json").read_text()); G = json.loads((d / "grant.json").read_text()); bad = n = 0
for name, head in seal["heads"].items():
    try: rows = gate.check_chain(d / "chains" / (name + ".jsonl"), head, G); n += 1
    except gate.Denied as e: bad += 1; print("BAD", e)
shared = lambda w: "shared" if w[1] else "none"; worlds = G["worlds"]; last = lambda f: json.loads((d / "chains" / f).read_text().splitlines()[-1])
donors, main = [w for w in worlds if "-donor-" in w[0]], [w for w in worlds if "-donor-" not in w[0]]; assert len(donors) == len(main)
for w, o in zip(main, donors):
    start = json.loads((d / "chains" / f"{w[0]}-{shared(w)}-given.jsonl").read_text().splitlines()[0])["start"]
    if start != last(f"{o[0]}-{shared(o)}-full.jsonl")["config"]: bad += 1; print("BAD start of", w)
print(f"{n} chains checked, {len(main)} handed-on settings compared, {bad} bad"); sys.exit(bool(bad))
