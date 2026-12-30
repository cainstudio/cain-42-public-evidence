"""G4: the only way from one generation to the next. The gate makes the validation tasks, measures parent and proposals
itself, decides itself, and writes the result to a hash-linked file. What a proposer says about its own score is not even read.
Limits: same machine, same administrator; code in the same process can go around it. The grant is signed with a TEST key of ours."""
import hashlib, json, math, os, subprocess
from pathlib import Path
from world import World, Solver, behaviour, digest, run, PRIMS, MAXSEQ

class Denied(Exception): pass
HERE = Path(__file__).parent
CODE = ("search.c", "search.so", "world.py", "gate.py", "loop.py", "exam.py")
CONFIG = {"maxtok": (2, 5), "topk": (1, 24), "cap": (4, 64), "mincount": (1, 4), "lenexp": (0.0, 3.0)}
TRAIN, VAL, GENS = 60, 50, 5
def is_int(x): return type(x) is int
def code_hash(): return digest({f: hashlib.sha256((HERE / f).read_bytes()).hexdigest() for f in CODE})

def open_grant(path, pub):
    """Signature first, then content. Returns the grant or refuses."""
    path = Path(path)
    if not path.is_file() or not Path(str(path) + ".sig").is_file(): raise Denied("no authorization")
    raw = path.read_bytes()
    r = subprocess.run(["openssl", "pkeyutl", "-verify", "-pubin", "-inkey", str(pub), "-rawin", "-in", str(path), "-sigfile", str(path) + ".sig"], capture_output=True)
    if r.returncode or path.read_bytes() != raw: raise Denied("signature of the grant is not valid")
    g = json.loads(raw)
    if not isinstance(g, dict) or set(g) != {"id", "approval", "code", "arms", "forced", "worlds", "generations", "budget", "max_ops", "folder"}: raise Denied("grant fields")
    if g["approval"] != "TEST KEY OF THE PROJECT, NOT A PERSON": raise Denied("approval kind")
    for k in ("generations", "budget", "max_ops"):
        if not is_int(g[k]) or g[k] <= 0: raise Denied(f"grant {k}")
    if not all(isinstance(g[k], list) for k in ("arms", "forced", "worlds")): raise Denied("grant lists")
    if g["generations"] > GENS: raise Denied("grant generations")
    if g["code"] != code_hash(): raise Denied("code is not the code that was authorized")
    return g

def check_library(lib, cap):
    if not isinstance(lib, list) or len(lib) > cap: raise Denied("library size")
    seen = {behaviour([])} | {behaviour([p]) for p in range(PRIMS)}
    for s in lib:
        if not isinstance(s, list) or not 2 <= len(s) <= MAXSEQ or not all(is_int(p) and 0 <= p < PRIMS for p in s): raise Denied("entry is not a program")
        b = behaviour(s)
        if b in seen: raise Denied("entry does nothing new")
        seen.add(b)

def check_config(c):
    if not isinstance(c, dict) or set(c) != set(CONFIG): raise Denied("config fields")
    for k, (lo, hi) in CONFIG.items():
        v = c[k]
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or not lo <= v <= hi: raise Denied(f"config {k}")
        if isinstance(lo, int) and not is_int(v): raise Denied(f"config {k}")

def measure(library, tasks, budget):
    S = Solver(library); ok = cost = 0
    for t in tasks:
        p, c = S.solve(t, budget); ok += p is not None; cost += c
    return ok, cost

class Chain:
    def __init__(self, grant_path, pub, world, arm, start):
        g = self.grant = open_grant(grant_path, pub); self.world, self.arm, self.start = list(world), arm, start
        if arm not in g["arms"]: raise Denied("arm not authorized")
        if self.world not in g["worlds"]: raise Denied("world not authorized")
        check_config(start)
        self.W = World(world[0], shared=world[1]); self.head, self.n, self.ops, self.learn = "0" * 64, 0, 0, 0
        self.lib, self.org, self.cfg, self.solved = [], {}, dict(start), None
        d = Path(g["folder"]); (d / "chains").mkdir(parents=True, exist_ok=True); (d / "heads").mkdir(exist_ok=True); (d / "solutions").mkdir(exist_ok=True)
        name = f"{world[0]}-{'shared' if world[1] else 'none'}-{arm}"; self.path, self.headfile = d / "chains" / (name + ".jsonl"), d / "heads" / name
        self.solfile = d / "solutions" / (name + ".jsonl")
        try: os.close(os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY))     # one grant, one run of each line
        except FileExistsError: raise Denied("this line was already run under this grant")
        self.headfile.write_text(self.head)
    def reread(self):
        """The file must still say what this gate wrote."""
        h = "0" * 64; n = 0
        for l in self.path.read_text().splitlines():
            row = json.loads(l)
            if row["parent"] != h: raise Denied("chain file was changed")
            h = digest(row); n += 1
        if (h, n) != (self.head, self.n) or self.headfile.read_text() != self.head: raise Denied("chain file was changed")
    def tasks(self, kind, g): return self.W.tasks(f"{kind}{g}", TRAIN if kind == "train" else VAL)
    def practice(self, rounds=1):
        """G1 at work, under the gate's own eyes: the gate runs the solver and counts; the learner gets the solved programs."""
        self.reread(); n = self.n + 1
        if self.solved is not None: raise Denied("practice was already done")
        if n > self.grant["generations"]: raise Denied("generation not authorized")
        if rounds != 1 and (self.arm != "long" or n != 1 or rounds != GENS): raise Denied("rounds")
        self.rounds, self.gens = rounds, list(range(n, n + rounds)); self.solved, self.spent = {}, 0
        S = Solver([] if self.arm in ("wiped", "setonly") else self.lib)
        for k in self.gens:
            for t in self.tasks("train", k):
                p, c = S.solve(t, self.grant["budget"]); self.spent += c
                if p: self.solved[t["id"]] = p
        return json.loads(json.dumps(list(self.solved.items())))
    def pieces(self):
        """task id -> behaviours of all contiguous pieces of the solution found by the gate"""
        out = {}
        for i, toks in self.solved.items():
            out[i] = {behaviour(sum(toks[a:b], [])) for a in range(len(toks)) for b in range(a + 2, min(len(toks), a + CONFIG["maxtok"][1]) + 1)}
        return out
    def admit(self, proposals):
        """proposals: [{library, origins, config}], the first one with settings unchanged."""
        proposals = json.loads(json.dumps(proposals)); self.reread(); n = self.n + 1; g = self.grant
        if self.solved is None: raise Denied("no practice before the proposal")
        if not isinstance(proposals, list) or len(proposals) != 2: raise Denied("two proposals")
        solutions, spent, gens, rounds, pcs = self.solved, self.spent, self.gens, self.rounds, self.pieces()
        wiped = self.arm in ("wiped", "setonly"); lib, org = ([], {}) if wiped else (self.lib, self.org)
        want = dict(self.cfg if self.arm in ("full", "setonly", "nogate") else self.start)
        if self.arm == "keepall": want["cap"] = CONFIG["cap"][1]
        if not isinstance(proposals[0], dict) or proposals[0].get("config") != want: raise Denied("first proposal must keep the settings")
        for p in proposals:
            if not isinstance(p, dict) or set(p) != {"library", "origins", "config"}: raise Denied("wrong fields")
            check_config(p["config"]); check_library(p["library"], p["config"]["cap"]); o = p["origins"]; text = {digest(s): s for s in p["library"]}
            if not isinstance(o, dict) or set(o) != set(text): raise Denied("entry without origin")
            if sum(k not in org for k in o) > p["config"]["topk"]: raise Denied("more new entries than the settings allow")
            for k, v in o.items():
                if k in org:
                    if v != org[k]: raise Denied("origin of an inherited entry was changed")
                    continue
                if not isinstance(v, dict) or set(v) != {"generation", "tasks"} or not is_int(v["generation"]) or v["generation"] != n: raise Denied("origin is not usable")
                if not isinstance(v["tasks"], list) or not v["tasks"] or not all(isinstance(i, str) and i in solutions for i in v["tasks"]): raise Denied("origin names an unsolved task")
                if len(set(v["tasks"])) != len(v["tasks"]) or len(v["tasks"]) < p["config"]["mincount"]: raise Denied("origin names too few tasks")
                hit = [behaviour(text[k]) in pcs[i] for i in v["tasks"]]
                if any(hit) if self.arm == "placebo" else not all(hit): raise Denied("entry is not a piece of the solutions it names")
        val = [t for k in gens for t in self.tasks("val", k)]; B = g["budget"]
        base, c = measure(lib, val, B); cost = c; got = []
        for p in proposals: ok, c = measure(p["library"], val, B); cost += c; got.append(ok)
        self.learn += spent; self.ops += spent + cost
        if self.ops > g["max_ops"]: raise Denied("budget used up")
        forced = self.arm in g["forced"]; i = len(got) - 1 if forced and self.arm != "placebo" else max(range(len(got)), key=lambda j: (got[j], -j))
        if self.arm == "placebo": i = 0
        took = forced or got[i] > base
        if took: lib, org, cfg = proposals[i]["library"], proposals[i]["origins"], proposals[i]["config"]
        else: cfg = dict(self.cfg, cap=max(self.cfg["cap"], len(lib)))
        sols = {"world": self.world, "arm": self.arm, "generation": n, "solved": solutions}; line = json.dumps(sols, sort_keys=True, separators=(",", ":")) + "\n"
        with open(self.solfile, "a") as f: f.write(line)
        row = {"solutions": digest(sols), "world": self.world, "arm": self.arm, "generation": n, "rounds": rounds, "parent": self.head, "grant": g["id"], "code": g["code"], "start": self.start,
               "library": lib, "origins": org, "config": cfg, "adopted": took, "forced": forced, "solved": {"parent": base, "proposals": got, "of": len(val)},
               "refused": [{"library": p["library"], "config": p["config"], "solved": got[j]} for j, p in enumerate(proposals) if not (took and j == i)],
               "train_solved": len(solutions), "ops_learn": self.learn, "ops_total": self.ops}
        with open(self.path, "a") as f: f.write(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n")
        self.head, self.n = digest(row), n; self.headfile.write_text(self.head)
        self.lib, self.org, self.cfg = json.loads(json.dumps([lib, org, cfg])); self.solved = None; return row

def check_chain(path, head, grant):
    """Links, order, grant, code, full length and the head that was noted elsewhere. Returns the rows or refuses."""
    rows, h = [], "0" * 64
    for l in Path(path).read_text().splitlines():
        r = json.loads(l)
        if r["parent"] != h or r["generation"] != len(rows) + 1: raise Denied(f"chain broken: {path}")
        h = digest(r); rows.append(r)
        if r["grant"] != grant["id"] or r["code"] != grant["code"]: raise Denied(f"row of another run: {path}")
    if len(rows) != (1 if rows and rows[0]["arm"] == "long" else grant["generations"]): raise Denied(f"line not finished: {path}")
    if h != head: raise Denied(f"chain does not end at its sealed head: {path}")
    return rows
