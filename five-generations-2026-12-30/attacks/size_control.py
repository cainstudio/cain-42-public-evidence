"""Is the library size a confound? fixed can collect 24 entries, wiped and long get at most 8 (topk) in one round. Pilot worlds only, exploratory."""
import sys, json, tempfile, shutil, subprocess
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
T = Path(tempfile.mkdtemp()); shutil.copytree("kernel", T / "k"); sys.path.insert(0, str(T / "k"))
import gate, loop, exam
def one(w):
    d = T / f"w{w}"; d.mkdir(); out = {}
    sh = lambda *a: subprocess.run(a, check=True, capture_output=True); sh("openssl", "genpkey", "-algorithm", "ed25519", "-out", str(d / "k")); sh("openssl", "pkey", "-in", str(d / "k"), "-pubout", "-out", str(d / "p"))
    for k in (8, 24):
        f = d / str(k); f.mkdir(); g = f / "g.json"; W = [f"sizecheck-{w}", True]; arms = ["fixed", "wiped", "long"]
        g.write_text(json.dumps({"id": "t", "approval": "TEST KEY OF THE PROJECT, NOT A PERSON", "code": gate.code_hash(), "arms": arms, "forced": [], "worlds": [W], "generations": 5, "budget": 20000, "max_ops": 10**12, "folder": str(f)}))
        sh("openssl", "pkeyutl", "-sign", "-inkey", str(d / "k"), "-rawin", "-in", str(g), "-out", str(g) + ".sig"); TT = exam.tasks(W, "pilot")
        for a in arms: ch = loop.lineage(g, d / "p", W, a, {**loop.DEFAULT, "topk": k}); out[f"{a} topk {k}"] = (exam.score(ch.lib, TT, 20000)["solved"], len(ch.lib))
    return out
if __name__ == "__main__":
    with ProcessPoolExecutor(3) as ex: R = list(ex.map(one, range(6)))
    for a in R[0]: print(f"{a:16} solved of 100: {[r[a][0] for r in R]} mean {sum(r[a][0] for r in R)/len(R):.1f} | entries {[r[a][1] for r in R]}")
    shutil.rmtree(T)
