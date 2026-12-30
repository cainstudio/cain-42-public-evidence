#!/usr/bin/env python3
"""Class E qualification tool. Python 3.8 or newer, nothing else, no network.

  qualify.py doctor                                              is this computer ready?
  qualify.py check PACKAGE --out NEW_FOLDER [--registry FILE] [--review FOLDER]
                                                                 all checks; PACKAGE is a folder, zip or tar
  qualify.py record FOLDER EVENT TIME                            replicator: add an event to the evidence chain
  qualify.py seal FOLDER                                         replicator: write the manifest, print what to enter and sign
  qualify.py program-digest FOLDER                               replicator: digest of FOLDER/program for plan.json
  qualify.py compare SUBMITTED.csv RERUN.csv                     verifier: compare a rerun
  qualify.py execute FOLDER ID --authorize TEXT -- COMMAND...    verifier: start a submitted program, with limits
  qualify.py selftest                                            all tests and attacks of this version

check ends with 0 for QUALIFIED, 3 for UNDER_REVIEW or VERIFIED, 4 for INCOMPLETE, 5 for REJECTED, 2 for wrong use."""
import json, os, sys
from pathlib import Path
sys.dont_write_bytecode = True; HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
if sys.version_info < (3, 8): sys.exit("Python 3.8 or newer is needed")
from classe import checks, ed25519, execute, frozen, pipeline, seal
from classe.safe import Malformed, sha_file

def doctor():
    kit, study = HERE.parent / "class-e-replication-kit", HERE.parent / "feedback-study-2026-12-28"; seed = bytes(32)
    T = {"Python " + sys.version.split()[0]: True, "specification is the frozen one": (kit / "SPEC.md").is_file() and sha_file(kit / "SPEC.md") == frozen.SPEC_SHA, "protocol is the frozen one": (kit / "CLASS_E_PROTOCOL.md").is_file() and sha_file(kit / "CLASS_E_PROTOCOL.md") == frozen.PROTOCOL_SHA,
         "study rows present": (study / "results/rows.jsonl").is_file(), "signature test": ed25519.verify(ed25519.public(seed), b"x", ed25519.sign(seed, b"x"))}
    try: a = json.loads((HERE / "tests/attack_report.json").read_text()); T["attack report fits this code"] = a["code_sha256"] == pipeline.code_digest() and a["as_expected"]
    except (OSError, ValueError, KeyError): T["attack report fits this code"] = False
    for k, v in T.items(): print("ok     " if v else "PROBLEM", k)
    return 0 if all(T.values()) else 1

def main(a):
    opt = lambda k, d=None: a.pop(a.index(k) + 1) if k in a[:-1] else d
    if not a or a[0] in ("-h", "--help"): print(__doc__); return 0 if a else 2
    cmd = a.pop(0)
    try:
        if cmd == "doctor": return doctor()
        if cmd == "check":
            out, reg, rev = opt("--out"), opt("--registry", str(HERE / "registry.json")), opt("--review"); p = [x for x in a if not x.startswith("--")]
            if not out or len(p) != 1: print(__doc__); return 2
            if not Path(p[0]).exists(): print(f"not found: {p[0]}"); return 2
            if Path(out).exists(): print(f"{out} exists already. Reports are never overwritten: choose a new folder."); return 2
            D, _ = pipeline.run(p[0], reg, out, rev); print(f"{D['submission_id']}: {D['state']}" + (" (demonstration)" if D["synthetic"] else ""))
            for b in D["blockers"]: print(f"  {b['id']} {b['result']}: {b['requirement']}\n      seen: {b['observed'][:200]}\n      needs: {b['needs']}")
            print(f"full report: {Path(out) / 'REPORT.md'}"); return {"QUALIFIED": 0, "UNDER_REVIEW": 3, "VERIFIED": 3, "INCOMPLETE": 4, "REJECTED": 5}[D["state"]]
        if cmd == "record": checks.when(a[2]); seal.add(a[0], a[1], a[2]); return 0
        if cmd == "seal": print("Enter this in ATTESTATION.json as files.sha256sums_sha256, then sign ATTESTATION.json with your Ed25519 key into ATTESTATION.json.sig:\n" + seal.manifest(a[0])); return 0
        if cmd == "program-digest": print(checks.program_digest(Path(a[0]))); return 0
        if cmd == "compare": r = execute.compare(a[0], a[1]); print(json.dumps(r, indent=1)); return 0 if r["result"] == "PASS" else 1
        if cmd == "execute": auth = opt("--authorize"); i = a.index("--"); print(json.dumps(execute.run(a[i + 1:], a[0], a[1], auth), indent=1)); return 0
        if cmd == "selftest": return __import__("subprocess").call([sys.executable, "-I", "-B", str(HERE / "tests/run_all.py")])
    except (Malformed, PermissionError, FileNotFoundError, IndexError, ValueError, UnicodeDecodeError) as e: print(f"{cmd}: {type(e).__name__}: {e}"); return 2
    print(__doc__); return 2
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
