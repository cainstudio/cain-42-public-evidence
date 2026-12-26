"""Paired exam: does a new program replace the champion?

1. New exam tasks for every decision, and the champion takes the same exam. 2. Both are measured under one neutral name, because noise may depend on the name.
3. The mean gain must be at least `least` AND `z` standard errors above zero. 4. Old champions are kept; `rollback` returns to one.
"""
import math, statistics as St


def exam(measure, program, tasks, seeds):
    """Mean score per task. measure(program, task, seed) -> score. The neutral id removes the influence of a program's name on its noise."""
    return [St.fmean(measure({**program, "id": "exam"}, t, s) for s in seeds) for t in tasks]


def rank(rows):
    """Best selection score first; equal scores by id, so the order never depends on chance."""
    return sorted(rows, key=lambda r: (-r["score"], r["id"]))


def decide(child, champion, z=1.645, least=0.01):
    """`child`, `champion`: scores on the same tasks in the same order."""
    if len(child) != len(champion) or len(child) < 8: raise ValueError("needs at least 8 paired tasks")
    if not all(math.isfinite(x) for x in (*child, *champion)): raise ValueError("score is not a number")
    d = [a - b for a, b in zip(child, champion)]; gain, se = St.fmean(d), St.stdev(d) / len(d) ** .5
    return {"rule": "paired-exam-v2", "tasks": len(d), "gain": gain, "se": se, "lower": gain - z * se, "adopt": gain >= least and gain - z * se > 0}


class Champion:
    def __init__(self, program): self.line = [{"program": program, "why": "start"}]; self.used = set()
    @property
    def now(self): return self.line[-1]["program"]

    def challenge(self, child, measure, tasks, seeds, key, **limits):
        """One exam per task set: tasks that decided once may not decide again."""
        names = {key(t) for t in tasks}
        if names & self.used or len(names) != len(tasks): raise ValueError("exam tasks were used before")
        self.used |= names; d = decide(exam(measure, child, tasks, seeds), exam(measure, self.now, tasks, seeds), **limits)
        if d["adopt"]: self.line.append({"program": child, "why": d})
        return d

    def rollback(self, ident, why):
        """Back to an earlier champion. The history grows; nothing is removed."""
        old = [x["program"] for x in self.line if x["program"]["id"] == ident]
        if not old or ident == self.now["id"]: raise ValueError("not an earlier champion")
        self.line.append({"program": old[-1], "why": {"rollback": why, "from": self.now["id"]}})
