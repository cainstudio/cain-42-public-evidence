"""python3 -I reproduce.py same | new START     Needs Python 3.10 or newer, nothing else, no network."""
import hashlib, json, multiprocessing, os, sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(H / "causal")); import causal as C
def job(k): return C.play(*k)
if __name__ == "__main__":
    bad = [l.split(None, 1)[1] for l in (H / "SHA256SUMS").read_text().splitlines() if hashlib.sha256((H / l.split(None, 1)[1]).read_bytes()).hexdigest() != l.split()[0]]; print("changed files:", bad or "none")
    if sys.argv[1:] == ["same"]: first = 2000
    elif len(sys.argv) == 3 and sys.argv[1] == "new" and int(sys.argv[2]) >= 10000: first = int(sys.argv[2])
    else: sys.exit(__doc__ + "\nSTART: your own number, 10000 or more")
    with multiprocessing.Pool(min(4, os.cpu_count() or 1)) as p: R = p.map(job, [(s, a) for s in range(first, first + 96) for a in C.ARMS], chunksize=4)
    if sys.argv[1] == "same":
        O = {(x["seed"], x["arm"]): x for x in map(json.loads, (H / "original/rows.jsonl").read_text().splitlines())}; d = sum(json.loads(json.dumps(x)) != O.get((x["seed"], x["arm"])) for x in R); print(f"{len(R)} rows calculated again, {len(O)} original rows, different: {d}")
    else: print(f"new streams {first} to {first + 95}")
    C.report(R); sys.exit(bool(bad) or (sys.argv[1] == "same" and d > 0))
