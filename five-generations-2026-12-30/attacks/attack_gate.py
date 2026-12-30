#!/usr/bin/env python3
"""Attacks on the gate, the chain files and the exam of Directives 157 to 160. Works on a copy in a temporary folder with a key made for it.
    python3 -B attack_gate.py [KERNEL_FOLDER]
Each line: HOLE (the attack worked), refused (by the gate's own Denied), or BROKEN TEST (any other error: says nothing about the gate).
A valid run must work first, otherwise nothing is reported."""
import copy, hashlib, itertools, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
src = Path(sys.argv[1] if len(sys.argv) > 1 else "kernel"); T = Path(tempfile.mkdtemp()); shutil.copytree(src, T / "k"); sys.path.insert(0, str(T / "k"))
print("gate.py", hashlib.sha256((T / "k/gate.py").read_bytes()).hexdigest()[:16])
import gate, exam, loop
from world import World, digest, behaviour
sh = lambda *a: subprocess.run(a, check=True, capture_output=True)
for k in ("key", "other"): sh("openssl", "genpkey", "-algorithm", "ed25519", "-out", str(T / k)); sh("openssl", "pkey", "-in", str(T / k), "-pubout", "-out", str(T / k) + ".pub")
W, ARM, cnt = [int(sys.argv[2]) if len(sys.argv) > 2 else 11, True], "full", itertools.count()
def grant(key="key", **over):
    d = T / f"g{next(cnt)}"; d.mkdir(); g = {"id": "t", "approval": "TEST KEY OF THE PROJECT, NOT A PERSON", "code": gate.code_hash(), "arms": ["full", "fixed"], "forced": [], "worlds": [W], "generations": 5, "budget": 20000, "max_ops": 10**10, "folder": str(d), **over}
    p = d / "grant.json"; p.write_text(json.dumps(g)); sh("openssl", "pkeyutl", "-sign", "-inkey", str(T / key), "-rawin", "-in", str(p), "-out", str(p) + ".sig"); return p
def chain(p=None, arm=ARM, world=W): return gate.Chain(p or grant(), T / "key.pub", world, arm, dict(loop.DEFAULT))
def prop(lib, tasks, n=1, **c): return {"library": lib, "origins": {digest(s): {"generation": n, "tasks": tasks} for s in lib}, "config": {**loop.DEFAULT, **c}}
def two(*a, **k): return [prop([], []), prop(*a, **k)]
def ready(p=None, arm=ARM, world=W): ch = chain(p, arm, world); return ch, dict(ch.practice())
def flat(t): return sum(t, [])
ch, sol = ready(); assert sol; lib, org = loop.mine(list(sol.items()), [], {}, loop.DEFAULT, 1)
r = ch.admit([{"library": lib, "origins": org, "config": dict(loop.DEFAULT)}, prop([], [])]); assert ch.n == 1 and r["adopted"], "valid run"; print(f"valid run accepted: {len(sol)} tasks solved, {len(lib)} entries adopted, {r['solved']}")
some = sorted(sol)[:2]; res = []
def attack(name, f):
    try: r = f()
    except gate.Denied as e: k, r = "refused", str(e)
    except Exception as e: k, r = "BROKEN TEST", f"{type(e).__name__}: {e}"
    else: k = "HOLE" if r else "refused"
    res.append(k); print(f"{k:12}{name}" + (f" | {r}" if r and r is not True else ""))
def units(ch): return [list(x) for d in (1, 2) for x in ch.W.units[d]]
def answers():
    ch, sol = ready(); seen, L = set(), []
    for s in units(ch):
        if behaviour(s) not in seen: seen.add(behaviour(s)); L.append(s)
    r = ch.admit(two(L, some)); return r["adopted"]
def answers_placebo():
    p = grant(arms=["placebo"], forced=["placebo"]); ch, sol = ready(p, "placebo"); L, seen = [], set()
    for s in units(ch):
        if behaviour(s) not in seen: seen.add(behaviour(s)); L.append(s)
    r = ch.admit([prop(L, sorted(sol)[:2]), prop([], [])]); return r["adopted"] and f"the control arm took the true answers: {r['solved']['proposals'][0]} of {r['solved']['of']}"
def piece(sol):
    for i, t in sol.items():
        for a in range(len(t) - 1):
            s = flat(t[a:a + 2])
            try: gate.check_library([s], 24); return i, s
            except gate.Denied: pass
def twice(): ch, sol = ready(); i, s = piece(sol); ch.admit(two([s], [i, i, i])); return "one task counted three times as origin"
def once(): ch, sol = ready(); i, s = piece(sol); ch.admit(two([s], [i])); return "entry seen in one task although the settings demand two"
def many(): ch, sol = ready(); lib, org = loop.mine(list(sol.items()), [], {}, {**loop.DEFAULT, "topk": 24, "mincount": 1}, 1); assert len(lib) > 8; ch.admit([{"library": lib, "origins": org, "config": dict(loop.DEFAULT)}, prop([], [])]); return f"{len(lib)} new entries although the settings allow 8"
def first(): ch, sol = ready(); ch.admit([prop([], [], cap=60), prop([], [])]); return "first proposal need not have unchanged settings"
def peek(): ch, sol = ready(); gate.measure([], ch.tasks("val", 1)[:2], 500); return "validation tasks can be tried in the learner's process without being counted"
def inject(): ch, sol = ready(); s = units(ch)[0]; ch.solved["train1-0"] = ch.solved["train1-1"] = [[p] for p in s]; ch.admit(two([s], ["train1-0", "train1-1"])); return "learner in the same process writes its own 'found' solution"
def again():
    p = grant(); ch = chain(p); os.unlink(ch.path); os.unlink(ch.headfile); chain(p); return "same grant used twice after deleting two files"
def sealed(gens=2):
    ch = chain(grant(generations=gens, budget=500))
    for n in (1, 2): ch.practice(); ch.admit([prop([], []), prop([], [])])
    return ch
def score(ch, head=None): exam.exam_world(W, {str(ch.path): head or ch.head}, "s", ch.grant)
score(sealed()); print("valid finished line accepted by the exam")
def changed(): ch = sealed(); r = [json.loads(x) for x in open(ch.path)]; r[0]["library"] = [[3, 1, 4]]; ch.path.write_text("".join(json.dumps(x) + "\n" for x in r)); score(ch); return True
def last(): ch = sealed(); r = [json.loads(x) for x in open(ch.path)]; r[1]["library"] = [[3, 1, 4]]; ch.path.write_text("".join(json.dumps(x) + "\n" for x in r)); score(ch); return True
def cut(): ch = sealed(); ch.path.write_text(ch.path.read_text().splitlines()[0] + "\n"); score(ch); return True
def cut_both(): ch = sealed(); t = ch.path.read_text().splitlines()[0]; ch.path.write_text(t + "\n"); score(ch, digest(json.loads(t))); return "file and head cut together: scored"
def short(): ch = sealed(5); score(ch); return "a line that stopped after 2 of 5 generations is scored without a word"
def foreign(): ch = sealed(); exam.exam_world(W, {str(ch.path): ch.head}, "s", {**ch.grant, "id": "other"}); return True
def cut_live(): ch = sealed(5); ch.path.write_text(""); ch.practice(); return True
def keep_ref(): ch, _ = ready(); p = [prop([], []), prop([], [])]; ch.admit(p); p[0]["config"]["cap"] = 60; p[1]["config"]["cap"] = 60; return ch.cfg["cap"] == 60
def ret_ref(): ch, sol = ready(); l, o = loop.mine(list(sol.items()), [], {}, loop.DEFAULT, 1); r = ch.admit([{"library": l, "origins": o, "config": dict(loop.DEFAULT)}, prop([], [])]); r["library"].append([1, 2, 3]); return [1, 2, 3] in ch.lib
def no_practice(): ch = chain(); ch.admit([prop([], []), prop([], [])]); return True
def practice2(): ch, _ = ready(); ch.practice(); return True
def self_score(): ch, _ = ready(); ch.admit([{**prop([], []), "solved": 40}, prop([], [])]); return True
def g_bad(key="key", arm=ARM, world=W, touch=None, **o):
    def f():
        p = grant(key, **o)
        if touch: touch(p)
        chain(p, arm, world); return True
    return f
def c_bad(**k):
    def f(): ch, _ = ready(); ch.admit(two([], [], **k)); return True
    return f
def poor(): ch, _ = ready(grant(max_ops=1)); ch.admit([prop([], []), prop([], [])]); return True
for name, f in [("true answers read from the world", answers), ("true answers in the placebo arm", answers_placebo), ("same task named several times", twice), ("too few origins for the settings", once), ("more entries than the settings allow", many), ("settings of the first proposal", first),
    ("trying the validation tasks beforehand", peek), ("own solution written into the gate", inject), ("one grant, second run", again), ("changed first row", changed), ("changed last row", last), ("cut-off chain file", cut), ("chain file and head cut together", cut_both), ("unfinished line in the exam", short), ("line of another run in the exam", foreign),
    ("practice after the file was emptied", cut_live), ("proposal changed after admission", keep_ref), ("returned row changed after admission", ret_ref), ("proposal without practice", no_practice), ("practice twice", practice2), ("own score sent along", self_score),
    ("grant signed by another key", g_bad("other")), ("grant without signature", g_bad(touch=lambda p: os.unlink(str(p) + ".sig"))), ("grant changed after signing", g_bad(touch=lambda p: p.write_text(p.read_text().replace('"budget": 20000', '"budget": 90000')))),
    ("arm not granted", g_bad(arm="long")), ("world not granted", g_bad(world=[99999, True])), ("budget NaN", g_bad(budget=float("nan"))), ("budget true", g_bad(budget=True)), ("other code", g_bad(code="0" * 64)), ("arms as text", g_bad(arms="fullness")),
    ("config NaN", c_bad(lenexp=float("nan"))), ("config true", c_bad(topk=True)), ("config too large", c_bad(cap=10**9)), ("budget used up", poor)]:
    attack(name, f)
shutil.rmtree(T); print({k: res.count(k) for k in sorted(set(res))}); sys.exit(bool(res.count("HOLE") + res.count("BROKEN TEST")))
