"""One submission through all engines. The same input gives the same reports, byte for byte."""
import json, os, shutil, tempfile
from pathlib import Path
from . import checks, decide
from .frozen import REQ, STANDARD
from .safe import Unsafe, Malformed, canon, load_json, sha, sha_file, unpack
HERE = Path(__file__).resolve().parents[1]
def code_digest():
    """The engine, its command and the kit files it relies on."""
    fs = sorted((HERE / "classe").glob("*.py")) + [HERE / "qualify.py", HERE.parent / "class-e-replication-kit/check_submission.py", HERE.parent / "class-e-replication-kit/ATTESTATION_TEMPLATE.json"]
    return sha(canon([[p.name, sha_file(p)] for p in fs]))
def tree(d): return [[p.relative_to(d).as_posix(), sha_file(p)] for p in sorted(Path(d).rglob("*")) if p.is_file()]
def dump(p, x): Path(p).write_text(json.dumps(x, indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
def rounded(x): return {k: rounded(v) for k, v in x.items()} if isinstance(x, dict) else [rounded(v) for v in x] if isinstance(x, list) else float(f"{x:.6g}") if isinstance(x, float) else x

def run(package, registry, out, review=None, attack_report=HERE / "tests/attack_report.json"):
    out = Path(out); out.mkdir(parents=True, exist_ok=False); package = Path(package); reg = load_json(registry)
    with tempfile.TemporaryDirectory(prefix="classe-") as tmp:
        d = Path(tmp) / "opened"; d.mkdir(); c = checks.Case(d, reg)
        try: unpack(package, d); before = tree(d); sid = "CE-" + sha(canon(before))[:32]; c.put("A01", "PASS", f"{len(before)} files")
        except Unsafe as e:
            sid = "CE-" + (sha_file(package) if package.is_file() and not package.is_symlink() else sha(str(e).encode()))[:32]; shutil.rmtree(d); d.mkdir(); before = []; c.put("A01", "FAIL", e); c.x = dict.fromkeys(("att", "plan", "env", "log", "chain", "rows", "ana", "sums", "key"))
        if c.res["A01"]["result"] == "PASS":
            for f in (checks.intake, checks.evidence, checks.independence, checks.reproducibility, checks.statistics):
                try: f(c)
                except Exception as e:              # an error in a check never counts as passed
                    c.x.setdefault("errors", []).append(f"{f.__name__}: {type(e).__name__}: {str(e)[:200]}")
                    for i in REQ:
                        if REQ[i][0] == f.__name__ and i not in c.res: c.put(i, "INCOMPLETE", f"the check stopped with an error: {type(e).__name__}")
        for i in REQ:
            if i[0] in "EIRS" and i not in c.res and i not in ("I09", "S11"): c.put(i, "INCOMPLETE", "the check did not run")
        try: a = load_json(attack_report); good = a.get("code_sha256") == code_digest() and a.get("as_expected") is True; c.put("X01", "PASS" if good else "FAIL", "report fits this code" if good else "report is for other code or had surprises")
        except Malformed: c.put("X01", "INCOMPLETE", "no attack report")
        synthetic = checks.at(c.x.get("plan"), "synthetic") is not None and checks.at(c.x.get("plan"), "synthetic") is not False or any(k.get("synthetic") for k in reg.get("replicator_keys", []) if k.get("key") == c.x.get("key")) or reg.get("synthetic") is True
        recs, notes = decide.records(c, review, sid); D = decide.decide(c, sid, bool(synthetic), recs, notes)
        if tree(d) != before: raise RuntimeError("the opened copy changed during the checks")
        table = [dict(id=i, component=q[0], requirement=q[1], method=q[2], settled_by=q[3] or "program", **c.res[i], limitation=q[4]) for i, q in REQ.items()]
        keep = out / "original"
        if package.is_file() and not package.is_symlink(): keep.mkdir(); shutil.copyfile(package, keep / "package"); os.chmod(keep / "package", 0o400)
        elif before:
            shutil.copytree(d, keep)
            for p in keep.rglob("*"):
                if p.is_file(): os.chmod(p, 0o400)
        errors = c.x.get("errors", []); dump(out / "intake.json", dict(standard=STANDARD, submission_id=sid, files=[dict(name=n, sha256=h) for n, h in before], checks=[t for t in table if t["component"] == "intake"], errors=errors))
        dump(out / "checks.json", dict(standard=STANDARD, submission_id=sid, code_sha256=code_digest(), registry_sha256=sha_file(registry), checks=table, errors=errors)); dump(out / "statistics.json", rounded(dict(submission_id=sid, results=c.x.get("five"), result_by_the_rule=D["result_by_the_rule"])))
        dump(out / "conflicts.json", dict(submission_id=sid, declared=checks.at(c.x.get("att"), "ties"), found=[t for t in table if t["component"] == "independence" and t["result"] == "FAIL"], reviewers={r: dict(name=x["name"], conflict_present=x["conflict_present"], conflicts=x.get("conflicts"), belongs_to_cain=x["_cain"]) for r, x in recs.items()}, not_accepted=notes)); dump(out / "decision.json", D)
        (out / "REPORT.md").write_text(report(D, table, c.x.get("five")), encoding="utf-8")
        (out / "SHA256SUMS").write_text("".join(f"{h}  {n}\n" for n, h in tree(out)))
    return D, {t["id"]: t["result"] for t in table}

def report(D, table, Q):
    q = D["five_separate_questions"]; say = lambda b: "yes" if b else "no"; esc = lambda s: str(s).replace("|", "/").replace("\n", " ").replace("<", "&lt;").replace("[", "(").replace("]", ")")[:220]
    L = [f"# Submission {D['submission_id']}", "**A demonstration with invented data. Not a replication.**\n" if D["synthetic"] else "", f"**State: {D['state']}.** Designation: {D['designation'] or 'none'}. Independence: {D['independence']['level']}.\n", "| Question | Answer |", "|---|---|"] + [f"| {k.replace('_', ' ')} | {say(v)} |" for k, v in q.items()]
    L += [f"\nResult by the rule of the protocol: **{D['result_by_the_rule']}**. This is about the numbers, not about who produced them.\n"]
    if Q: L += ["| | Mean [95% interval] | Median | Better : worse | Corrected p | Effect in standard deviations | Smallest effect found 4 times in 5 |", "|---|---|---|---|---|---|---|"] + [f"| {k} | {x['mean']:+.3f} [{x['low']:+.3f}, {x['high']:+.3f}] | {x['median']:+.3f} | {x['better']} : {x['worse']} | {x['p_holm']:.2g} | {x['effect_dz']:+.2f} | {x['smallest_effect_found_in_80_percent']:.3f} |" for k, x in Q.items()] + [""]
    L += [f"## What stands in the way ({len(D['blockers'])})", "| Id | Requirement | Result | Seen | Needs |", "|---|---|---|---|---|"] + [f"| {b['id']} | {esc(b['requirement'])} | {b['result']} | {esc(b['observed'])} | {b['needs']} |" for b in D["blockers"]]
    L += ["\n## All checks", "| Id | Requirement | Result | Seen |", "|---|---|---|---|"] + [f"| {t['id']} | {esc(t['requirement'])} | {t['result']} | {esc(t['observed'])} |" for t in table] + ["\n## Limits"] + [f"- {x}" for x in D["limitations"]]
    return "\n".join(L) + "\n"
