"""run.py FOLDER PREFIX WORLDS BUDGET : WORLDS with shared parts and half as many without. Makes a grant signed with a test key, runs all lines, then seals (hash of all heads).
Then the exam salt is drawn from the operating system and the exam is written to exam.jsonl."""
import sys, os, json, subprocess, secrets, time; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kernel"))
from multiprocessing import Pool
import loop, gate, exam
from world import digest, rng
T = Path(__file__).with_name("tuned.json"); TUNED = json.loads(T.read_text()) if T.exists() else loop.DEFAULT
def line(a):
    grant, pub, w, arm, start = a; t = time.process_time(); loop.lineage(grant, pub, w, arm, start); return [w, arm, round(time.process_time() - t, 3)]
def ex(a): return exam.exam_world(*a)
def pick(prefix, shared, n):
    """the first n worlds, in order, for which an exam of new tasks exists; decided before any learning"""
    out, i = [], 0
    while len(out) < n:
        if exam.possible([f"{prefix}-{i}", shared]): out.append([f"{prefix}-{i}", shared])
        i += 1
    return out
def rand_settings(w):
    r = rng("randset", w); return {k: r.randint(lo, hi) if isinstance(lo, int) else r.choice((0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0)) for k, (lo, hi) in gate.CONFIG.items()}
def main(folder, prefix, nw, budget, arms, kinds):
    d = Path(folder); d.mkdir(parents=True); worlds = [w for k in kinds for w in pick(prefix, k, nw if k else nw // 2)]
    base = [a for a in arms if a != "given"]; donors = [w for k in kinds for w in pick(prefix + "-donor", k, nw if k else nw // 2)] if "given" in arms else []; twin = dict(zip(map(str, worlds), donors))
    G = {"id": f"{prefix}-{secrets.token_hex(4)}", "approval": "TEST KEY OF THE PROJECT, NOT A PERSON", "code": gate.code_hash(), "arms": arms, "forced": ["placebo", "nogate"],
         "worlds": worlds + donors, "generations": 5, "budget": budget, "max_ops": 5 * (gate.TRAIN + 3 * gate.VAL) * budget, "folder": str(d.resolve())}
    gp, key, pub = d / "grant.json", d / "test.key", d / "test.pub"; gp.write_text(json.dumps(G))
    for c in (["genpkey", "-algorithm", "ed25519", "-out", key], ["pkey", "-in", key, "-pubout", "-out", pub], ["pkeyutl", "-sign", "-inkey", key, "-rawin", "-in", gp, "-out", str(gp) + ".sig"]):
        subprocess.run(["openssl", *map(str, c)], check=True, capture_output=True)
    pubhash = digest(pub.read_text()); key.unlink()                                                     # the test key signs once
    times = []
    with Pool(5) as P:
        times += P.map(line, [(gp, pub, w, a, rand_settings(w) if a == "randset" else TUNED if a == "tuned" else loop.DEFAULT) for w in worlds for a in base] + [(gp, pub, w, "full", loop.DEFAULT) for w in donors], 2)
        if "given" in arms:                                          # settings that 'full' ended with in a separate donor world
            last = lambda w: json.loads(open(d / "chains" / f"{w[0]}-{'shared' if w[1] else 'none'}-full.jsonl").readlines()[-1])["config"]
            times += P.map(line, [(gp, pub, w, "given", last(twin[str(w)])) for w in worlds], 2)
        heads = {f.name: f.read_text() for f in sorted((d / "heads").iterdir())}; salt = secrets.token_hex(16)
        (d / "SEALED.json").write_text(json.dumps({"heads": heads, "all": digest(heads), "salt_drawn_after_sealing": salt, "code": G["code"], "public_key": pubhash}, indent=1))
        nm = lambda w, a: f"{w[0]}-{'shared' if w[1] else 'none'}-{a}"; files = lambda w: {str(d / "chains" / (nm(w, a) + ".jsonl")): heads[nm(w, a)] for a in arms}
        rows = P.map(ex, [(w, files(w), salt, G) for w in worlds], 1)
    (d / "times.json").write_text(json.dumps(times))
    with open(d / "exam.jsonl", "w") as f: [f.write(json.dumps(r) + "\n") for R in rows for r in R]
ARMS = ["full", "fixed", "setonly", "wiped", "keepall", "long", "placebo", "nogate", "randset", "given", "tuned"]
if __name__ == "__main__":
    t = time.time(); main(sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), ARMS, [True, False]); print(f"{time.time() - t:.0f} s")
