"""Shared helpers: engine files, running the writer, judging answers, translating programs to plain Python."""
import json, os, subprocess, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; WRITER = str(HERE / "writer")

def load(path): return [json.loads(x) for x in open(path)]
def lst(v): return "[" + ",".join(map(str, v)) + "]"
def line(t, visible=10): return f"{t['id']} | " + " ; ".join(f"{lst(a)} {lst(b)}" for a, b in t["train"][:visible]) + " | " + " ; ".join(lst(a) for a, _ in t["test"]) + "\n"

def run(engine_text, tasks, budget, visible=10):
    """Returns {id: {correct, share, fits, steps, program}}. The writer gets the test inputs but never the test answers."""
    with tempfile.TemporaryDirectory() as d:
        e, t = Path(d) / "e", Path(d) / "t"; e.write_text(engine_text); t.write_text("".join(line(x, visible) for x in tasks))
        p = subprocess.run([WRITER, str(e), str(t), str(budget)], capture_output=True, text=True)
    if p.returncode: raise RuntimeError(p.stderr or p.returncode)
    by = {t["id"]: t for t in tasks}; out = {}
    for row in p.stdout.splitlines():
        i, fits, steps, prog, ans = (row.split("\t") + [""] * 5)[:5]; got = ans.split(";") if ans else []; want = [lst(b) for _, b in by[i]["test"]]
        share = sum(g == w for g, w in zip(got, want)) / len(want); out[i] = {"correct": prog != "-" and share == 1.0, "share": share, "fits": int(fits), "steps": int(steps), "program": None if prog == "-" else prog.strip(), "answers": ans if prog != "-" else None}
    return out
