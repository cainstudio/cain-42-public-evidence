"""python3 -I check.py [--again N]
Checks the hashes, follows all chains to their sealed ends and counts all three cycles again from the raw rows. Python 3 only.
--again N : also builds the search program (needs gcc) and measures the exam of the first N worlds of cycle 1 anew, one after another."""
import gzip, hashlib, json, subprocess, sys, tempfile
from pathlib import Path
H = Path(__file__).resolve().parent; out = []; say = lambda s: (out.append(s), print(s, flush=True)); sha = lambda b: hashlib.sha256(b).hexdigest()
digest = lambda o: sha(json.dumps(o, sort_keys=True, separators=(",", ":")).encode())
gz = lambda p: gzip.decompress((H / p).read_bytes()).decode()
def lock(p, base):
    n = 0
    for l in (H / p).read_text().splitlines():
        h, f = l.split()
        if f.endswith("search.so"): continue
        n += 1; assert sha((H / base / f).read_bytes()) == h, f"{f} was changed"
    say(f"{p}: {n} files as locked before the run (the compiled search.so is not included)")
lock("LOCKED.sha256", "."); lock("cycle2/LOCKED.sha256", "cycle2")
def chains(d):
    S = json.loads((H / d / "SEALED.json").read_text()); C = {}
    for l in gz(d + "/chains.jsonl.gz").splitlines(): r = json.loads(l); C.setdefault(r["line"], []).append(r["row"])
    assert set(C) == set(S["heads"]) and digest(S["heads"]) == S["all"], "lines missing"
    for name, rows in C.items():
        h = "0" * 64
        for g, r in enumerate(rows, 1): assert r["parent"] == h and r["generation"] == g and r["code"] == S["code"], name; h = digest(r)
        assert h == S["heads"][name], f"{name} does not end at its sealed head"
    known = {digest(r) for rows in C.values() for r in rows}; E = [json.loads(l) for l in gz(d + "/exam.jsonl.gz").splitlines()]
    assert all(r["row"] in known for r in E if "row" in r); say(f"{d}: {len(C)} chains unbroken to their sealed ends, {len(E)} exam rows"); return S, C, E
D = {d: chains(d) for d in ("run", "cycle2/run2", "cycle2/run3")}
with tempfile.TemporaryDirectory() as t:
    for d, prog, res, extra in (("run", "experiment/count_repaired.py", "experiment/result.txt", []), ("run", "experiment/count_repaired.py", "experiment/result_without_two.txt", ["main157-26", "main157-41"]),
                                ("cycle2/run2", "cycle2/count2.py", "cycle2/result2.txt", []), ("cycle2/run3", "cycle2/count3.py", "cycle2/result3.txt", [])):
        f = Path(t) / d; f.mkdir(parents=True, exist_ok=True); (f / "exam.jsonl").write_text(gz(d + "/exam.jsonl.gz"))
        r = subprocess.run([sys.executable, str(H / prog), str(f), *extra], capture_output=True, text=True, check=True).stdout
        assert r == (H / res).read_text(), f"{res} differs"; say(f"{res}: counted again, same text")
if "--again" in sys.argv:
    n = int(sys.argv[sys.argv.index("--again") + 1]); import shutil
    with tempfile.TemporaryDirectory() as t:
        for f in ("kernel", "experiment"): shutil.copytree(H / f, Path(t) / f)
        k = Path(t) / "kernel"; subprocess.run(["gcc", "-O3", "-march=native", "-shared", "-fPIC", "-o", str(k / "search.so"), str(k / "search.c")], check=True)
        sys.path[:0] = [str(Path(t) / "experiment"), str(k)]; import exam_repaired, exam
        S, C, E = D["run"]; same = 0
        for w in list(dict.fromkeys(json.dumps(r["world"]) for r in E))[:n]:
            w = json.loads(w); T = exam.tasks(w, S["salt_drawn_after_sealing"]); nm = f"{w[0]}-{'shared' if w[1] else 'none'}-"
            for r in E:
                if r["world"] != w or r["arm"] == "moresearch": continue
                lib = next((x["library"] for x in C.get(nm + r["arm"], []) if digest(x) == r["row"]), None) if "row" in r else []
                s = exam.score(lib, T, 20000); assert s["solved"] == r["solved"] and s["exam_ops"] == r["exam_ops"], (w, r["arm"], r["generation"]); same += 1
        say(f"{same} exam results of {n} worlds measured again: same number solved, same operations")
say("ALL CHECKS PASSED")
