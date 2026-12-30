"""python3 -B demo.py NEW_FOLDER     Three invented submissions through the whole pipeline. A demonstration of the machinery: no experiment took place."""
import json, sys, tempfile
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H / "tests"))
import attacks as X, fixtures as F
from classe import pipeline
def main(out):
    out = Path(out); out.mkdir(); S = []
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); reg = F.registry(t / "registry.json"); a = F.build(t / "a"); b = F.build(t / "b"); c = F.build(t / "c")
        # B: ten bad lines left out, one arm improved by hand, chain not made anew, a foreign file named in it, better numbers reported
        X.R(X.worst)(b); X.R(X.shift)(b); X.J("analysis.json", lambda x: x["results"]["F1"].update(mean=2.4))(b); X.rechain(lambda L: (L[3]["artifacts"].update({"logs/ghost.log": "0" * 64}), L)[1])(b); F.attest(b); X.lines("logs/run.log", lambda L: L + ["added after signing"])(b)
        # C: no raw results, no run log, ties not declared
        X.drop("results.csv", "run.jsonl", "documents/statement.txt")(c); F.attest(c, change=lambda A: A["ties"].update(other_ties="", controlled_by_cain_or_firme_ai=None))
        for name, d, rev in (("A_valid", a, None), ("A_valid_with_invented_reviewers", a, "yes"), ("B_manipulated", b, None), ("C_incomplete", c, None)):
            if rev: rev = F.review(t / "review", S[0]["submission_id"])
            D, R = pipeline.run(d, reg, t / name, rev); (out / name).mkdir()
            for n in ("REPORT.md", "decision.json", "checks.json", "statistics.json", "conflicts.json", "intake.json"): (out / name / n).write_bytes((t / name / n).read_bytes())
            S.append(dict(scenario=name, submission_id=D["submission_id"], state=D["state"], designation=D["designation"], independence=D["independence"]["level"], passed=sum(r == "PASS" for r in R.values()), of=len(R), failed=[i for i, r in R.items() if r == "FAIL"], incomplete=[i for i, r in R.items() if r == "INCOMPLETE"], not_verifiable=[i for i, r in R.items() if r == "NOT_VERIFIABLE"]))
    F.dump(out / "summary.json", dict(note="Invented submissions. Not replications.", scenarios=S))
    for s in S: print(f"{s['scenario']}: {s['state']}, {s['independence']}, {s['passed']} of {s['of']} passed; FAIL {s['failed']}; INCOMPLETE {s['incomplete']}; NOT_VERIFIABLE {s['not_verifiable']}")
    good = [s["state"] for s in S] == ["UNDER_REVIEW", "VERIFIED", "REJECTED", "INCOMPLETE"] and not any(s["designation"] for s in S); print("as expected" if good else "NOT as expected"); return 0 if good else 1
if __name__ == "__main__": sys.exit(main(sys.argv[1]) if len(sys.argv) == 2 else __doc__)
