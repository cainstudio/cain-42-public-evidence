"""Puts a value of a wrong kind in every field of a good package, one at a time, and asks the checker: refused, accepted, or did the checker itself stop with an error?
malformed.py COMMIT|here       COMMIT: checker from the history; here: the file in the folder above. Python 3 and git only. Works on a throwaway copy."""
import copy, json, subprocess, sys, tempfile, shutil, importlib.util
from collections import Counter
from pathlib import Path
R = Path(__file__).resolve().parents[1]; GOOD = R / "two-abilities-2026-12-29"; VALUES = [None, True, 7, 1.5, "", "text", [], [7], [None], [[]], [{}], {}, {"a": 1}]
def places(e):
    for k in e:
        yield (k,)
        if isinstance(e[k], list) and e[k] and isinstance(e[k][0], dict): yield from ((k, 0, j) for j in e[k][0])
def main(v):
    src = (R / "check_evidence.py").read_text() if v == "here" else subprocess.run(["git", "-C", str(R), "show", f"{v}:check_evidence.py"], check=True, capture_output=True, text=True).stdout
    with tempfile.TemporaryDirectory() as d:
        d = Path(d); (d / "c.py").write_text(src); s = importlib.util.spec_from_file_location("c", d / "c.py"); c = importlib.util.module_from_spec(s); s.loader.exec_module(c); root = d / "repo"; f = root / GOOD.name; shutil.copytree(GOOD, f); good = json.loads((f / "evidence.json").read_text()); n = Counter(); stop = Counter()
        good["related"] = []; good["outside_checks"] = [{"by": "Somebody", "kind": "review", "report": "README.md", "same_project": False}]
        def ask(e): (f / "evidence.json").write_text(json.dumps(e)); c.seal(f); return [b for x in c.check_all(root)[1].values() for b in x]   # complaints
        assert not ask(good)
        for p in places(good):
            for x in VALUES:
                e = copy.deepcopy(good); t = e
                for k in p[:-1]: t = t[k]
                if type(t[p[-1]]) is type(x) and x not in ("", []): continue                 # the right kind
                t[p[-1]] = x
                try: r = "refused" if ask(e) else "accepted"
                except Exception as err: r = "checker stopped"; stop[type(err).__name__] += 1
                n[r] += 1
                if r == "accepted": print("  accepted:", ".".join(map(str, p)), "=", json.dumps(x))
        print(f"checker {v}: {sum(n.values())} malformed packages: " + ", ".join(f"{k} {n[k]}" for k in ("refused", "accepted", "checker stopped")))
main(sys.argv[1])
