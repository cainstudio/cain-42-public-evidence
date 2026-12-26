"""Champion policy `champion-policy-v2.1`: who may become champion, on which data, and how that is recorded. Built on the exam of paired_exam.py.

Data roles: SEARCH tasks may be used freely; VALIDATION tasks decide, each only once; SEALED tasks are created only after the last decision (`close`), and nothing can be decided after that.
Decisions: ADOPTED, NOT_ADOPTED (no useful gain, or a clear loss in one group of tasks), INCONCLUSIVE (cannot tell: the champion stays), INELIGIBLE, ROLLED_BACK. Each has a reason and is one line of a hash-chained file.
Limit: this is Python. Running candidates safely is the caller's task. Trusted code in the same process, or anyone who can write the file, could change
things. A rewritten file is found only if its last hash was noted elsewhere (`head`).
"""
import hashlib, json, os
from dataclasses import asdict, dataclass
from pathlib import Path
import paired_exam as A

FIELDS = {"id", "kind", "origin", "params", "code", "strategy", "epsilon", "ucb_c", "prior", "parents"}      # what a program may consist of; adapt to your own
plain = lambda x: json.dumps(x, sort_keys=True, separators=(",", ":"), allow_nan=False); sha = lambda s: hashlib.sha256(s.encode()).hexdigest()


class Refused(RuntimeError): pass


@dataclass(frozen=True)
class Policy:
    """0.01 is the smallest useful effect that this project fixed in earlier plans, before the pilot. 1.645: about 5% false adoptions among equal programs."""
    version: str = "champion-policy-v2.1"; least: float = .01; z: float = 1.645; fewest_tasks: int = 24


class Champions:
    def __init__(self, path, start, measure, check, make_tasks, key, group, seeds=(0, 1, 2), policy=Policy()):
        """`make_tasks(role, name)` builds a task list; `check(program)` says whether a program is legal: (True, "") or (False, reason)."""
        self._path, self._measure, self._check, self._make, self._key, self._group, self._seeds, self._policy = Path(path), measure, check, make_tasks, key, group, tuple(seeds), policy
        if self._path.exists(): self._load(start); return
        with open(self._path, "x"): pass
        self._rows, self._used = [], set(); self._write({"event": "START", "policy": asdict(policy), "champion": start, "reason": "start"})

    # ---- record
    def _write(self, row):
        row = {"n": len(self._rows), "before": self._rows[-1]["hash"] if self._rows else "0" * 64, **row}; row["hash"] = sha(plain(row))
        with open(self._path, "a") as f: f.write(plain(row) + "\n"); f.flush(); os.fsync(f.fileno())
        self._rows.append(row); return json.loads(plain(row))

    def _load(self, start):
        self._rows = read(self._path)
        if self._rows[0]["policy"] != asdict(self._policy): raise Refused("the record was made under another policy")
        if self._rows[0]["champion"] != start: raise Refused("the record starts with another champion")
        self._used = {t for r in self._rows for t in r.get("tasks", [])}

    @property
    def head(self): return self._rows[-1]["hash"]
    @property
    def rows(self): return json.loads(plain(self._rows))
    @property
    def closed(self): return any(r["event"] == "CLOSED" for r in self._rows)
    @property
    def now(self): return json.loads(plain([r["champion"] for r in self._rows if "champion" in r][-1]))

    # ---- operations
    def search_tasks(self, name): return self._make("search", name)
    def _open(self):
        if self.closed: raise Refused("closed: nothing may be decided after the sealed tasks exist")

    def challenge(self, child, exam):
        """One exam for one candidate. The same exam name can never decide twice, also not after a restart."""
        self._open(); child = json.loads(plain(child)); ident = child.get("id") if type(child) is dict else None
        if any(r.get("exam") == exam for r in self._rows): raise Refused("this exam has already decided")
        note = lambda verdict, reason, **more: self._write({"event": verdict, "exam": exam, "candidate": ident, "parent": self.now["id"], "reason": reason, **more})
        if type(ident) is not str or not ident: return note("INELIGIBLE", "no id")
        if set(child) - FIELDS: return note("INELIGIBLE", "unknown fields: " + ", ".join(sorted(set(child) - FIELDS)))
        if any(r.get("champion", {}).get("id") == ident for r in self._rows): return note("INELIGIBLE", "id of a champion")
        ok, why = self._check(child)
        if not ok: return note("INELIGIBLE", f"not legal: {why}")
        tasks = self._make("validation", exam); names = [self._key(t) for t in tasks]
        if len(tasks) < self._policy.fewest_tasks: return note("INCONCLUSIVE", "too few tasks", tasks=names)
        if set(names) & self._used or len(set(names)) != len(names): raise Refused("validation tasks were used before")
        self._used |= set(names)
        try: mine, theirs = A.exam(self._measure, child, tasks, self._seeds), A.exam(self._measure, self.now, tasks, self._seeds); d = A.decide(mine, theirs, self._policy.z, self._policy.least)
        except Exception as e: return note("INELIGIBLE", f"failed while running: {type(e).__name__}", tasks=names)
        groups = {}
        for t, a, b in zip(tasks, mine, theirs): groups.setdefault(str(self._group(t)), []).append((a, b))
        parts = {g: A.decide(*zip(*x), self._policy.z, self._policy.least) for g, x in groups.items() if len(x) >= 8}; worse = [g for g, x in parts.items() if x["gain"] + self._policy.z * x["se"] < 0]
        facts = {"tasks": names, "gain": d["gain"], "se": d["se"], "groups": {g: [x["gain"], x["se"]] for g, x in parts.items()}, "candidate_sha256": sha(plain(child))}
        if worse: return note("NOT_ADOPTED", "clearly worse in: " + ", ".join(worse), **facts)
        if d["adopt"]: return note("ADOPTED", "gain is large enough and above its uncertainty", champion=child, **facts)
        if d["gain"] + self._policy.z * d["se"] < self._policy.least: return note("NOT_ADOPTED", "no useful gain", **facts)
        return note("INCONCLUSIVE", "the exam cannot tell; the champion stays", **facts)

    def rollback(self, reason):
        """Exactly the champion before the present one. The record grows; nothing is removed."""
        self._open(); line = []
        for r in self._rows:
            if r["event"] == "ROLLED_BACK": line.pop()
            elif "champion" in r: line.append(r["champion"])
        if len(line) < 2: raise Refused("there is no earlier champion")
        return self._write({"event": "ROLLED_BACK", "candidate": line[-1]["id"], "champion": line[-2], "reason": reason})

    def close(self):
        """Ends all decisions; only then the sealed tasks are made. Returns {program id: scores} for the first and the last champion."""
        self._open(); self._write({"event": "CLOSED", "reason": "final test"}); tasks = self._make("sealed", self.head)
        if {self._key(t) for t in tasks} & self._used: raise Refused("sealed tasks overlap with validation")
        out = {p["id"]: A.exam(self._measure, p, tasks, self._seeds) for p in (self._rows[0]["champion"], self.now)}; self._write({"event": "SEALED_RESULT", "reason": "report only", "scores": out}); return out


def read(path):
    """The record, checked: order, chain, content. Raises when anything does not fit."""
    rows, last = [], "0" * 64
    for n, line in enumerate(Path(path).read_text().splitlines()):
        try: r = json.loads(line); h = r.pop("hash")
        except (ValueError, KeyError, AttributeError): raise Refused(f"record line {n} is not readable") from None
        if r.get("n") != n or r.get("before") != last or sha(plain(r)) != h: raise Refused(f"record line {n} was changed")
        rows.append({**r, "hash": h}); last = h
    if not rows or rows[0]["event"] != "START" or any(not r.get("reason") for r in rows): raise Refused("not a complete record")
    return rows
