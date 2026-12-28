"""A branching archive of candidates: append-only, hash-chained, every entry names its parent and the change. Nothing is ever deleted."""
import hashlib, json, math
canon = lambda x: json.dumps(x, sort_keys=True, separators=(",", ":"))
sha = lambda x: hashlib.sha256(canon(x).encode()).hexdigest()


class Archive:
    def __init__(self, tag):
        self.tag, self.entries, self.head, self.cells, self.seen = tag, [], "0" * 64, {}, {}

    def add(self, program, parent, change, train, cell, behaviour, improver):
        """Rejected and weak candidates get an entry as well. The best of a cell is what parents are drawn from."""
        n = len(self.entries)
        old = self.cells.get(cell)
        kept = old is None or train < self.entries[old]["train"]
        body = {"tag": self.tag, "n": n, "program": program, "program_sha256": sha(program), "parent": parent, "generation": 0 if parent is None else self.entries[parent]["generation"] + 1,
                "change": change, "train": train, "cell": list(cell), "behaviour": behaviour, "improver_sha256": improver, "decision": "KEPT" if kept else "NOT_KEPT", "prev": self.head}
        self.head = sha(body); self.entries.append({**body, "hash": self.head}); self.seen[body["program_sha256"]] = n
        if kept: self.cells[cell] = n
        return n

    def lineage(self, n):
        out = []
        while n is not None: out.append(n); n = self.entries[n]["parent"]
        return out[::-1]

    def pareto(self):
        """Nobody else is both better and smaller."""
        size = lambda p: 1 + sum(size(a) for a in p[1:] if isinstance(a, list))
        pts = sorted((e["train"], size(e["program"]), e["n"]) for e in self.entries); out, low = [], math.inf
        for q, s, n in pts:
            if s < low: out.append(n); low = s
        return out

    def novelty(self, behaviour, k=10):
        d = sorted(math.dist(behaviour, e["behaviour"]) for e in self.entries); return sum(d[:k]) / max(1, len(d[:k]))

    def rollback(self, length):
        """The state as it was after `length` entries, as a new archive; this one keeps everything."""
        return rebuild(self.entries[:length])


def rebuild(entries, measure=None):
    """Rebuild every table from the entries alone and check the chain; with `measure`, calculate every score again."""
    a = Archive(entries[0]["tag"] if entries else "")
    for e in entries:
        if e["parent"] is not None and not 0 <= e["parent"] < len(a.entries): raise ValueError(f"entry {e['n']}: unknown parent")
        if measure and measure(e["program"]) != (e["train"], tuple(e["cell"]), e["behaviour"]): raise ValueError(f"entry {e['n']}: score does not come out again")
        a.add(e["program"], e["parent"], e["change"], e["train"], tuple(e["cell"]), e["behaviour"], e["improver_sha256"])
        if a.entries[-1] != e: raise ValueError(f"entry {e['n']}: changed")
    return a
