"""run.py lines FOLDER  |  run.py truth FOLDER PART PARTS"""
import json, random, sys, core
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor as X
N, D, STEPS = 240, 120, 3000; CHECKED = ["random", "edges", "million", "learn", "corner", "once"]
def f(a): return core.line(a[0], a[1], STEPS, gift=a[2])
def g(a): return dict(task=a[0], arms=a[1], prog=a[2], wrong=core.truth(a[0], a[2], a[3]))
if __name__ == "__main__":
    d = Path(sys.argv[2]); d.mkdir(exist_ok=True)
    if sys.argv[1] == "lines":
        assert not (d / "lines.jsonl").exists(), "already run"
        with X(5) as ex:
            don = list(ex.map(f, [(f"donor174b-{i}", "learn", ()) for i in range(D)])); pool = sorted({c for r in don for c in r["cex"]})
            gift = random.Random("gift174b").sample(pool, 60); (d / "gift.json").write_text(json.dumps(dict(pool=len(pool), gift=gift)))
            with open(d / "lines.jsonl", "w") as o:
                for r in ex.map(f, [(f"main174b-{i}", a, gift) for i in range(N) for a in core.ARMS], chunksize=4): o.write(json.dumps(r) + "\n")
    else:
        k, n = int(sys.argv[3]), int(sys.argv[4]); J = {}
        for l in open(d / "lines.jsonl"):
            r = json.loads(l)
            if r["arm"] in CHECKED and int(r["task"].split("-")[1]) % n == k: J.setdefault((r["task"], json.dumps(r["rows"][-1]["prog"])), []).append(r["arm"])
        t = d / "tmp"; t.mkdir(exist_ok=True)
        with X(4) as ex, open(d / f"truth_{k}.jsonl", "w") as o:
            for r in ex.map(g, [(a, arms, json.loads(p), str(t)) for (a, p), arms in J.items()]): o.write(json.dumps(r) + "\n")
