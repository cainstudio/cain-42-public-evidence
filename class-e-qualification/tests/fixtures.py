"""Builds invented submissions. Everything here is a demonstration: no search was run, the numbers are drawn at random."""
import base64, json, random, shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(HERE))
from classe import checks, ed25519, seal
from classe.frozen import *
from classe.safe import sha_file
KEY = {n: bytes([i]) * 32 for i, n in enumerate(("replicator", "admin", "verifier", "statistician", "adjudicator", "stranger", "team"), 1)}
PUB = {n: ed25519.public(k) for n, k in KEY.items()}; b64 = lambda b: base64.b64encode(b).decode()
WHO = {"submission_administrator": ("admin", "Synthetic Administrator"), EV: ("verifier", "Synthetic Verifier"), ST: ("statistician", "Synthetic Statistician"), AD: ("adjudicator", "Synthetic Adjudicator")}
PROGRAM = '''"""SYNTHETIC. Stands in for the replicator's own program; it does nothing useful."""
import json, sys
def load(path):
    with open(path) as handle:
        return json.load(handle)
def total(values):
    result = 0
    for value in values:
        if value > 0:
            result += value
    return result
def main():
    settings = load(sys.argv[1])
    print("lines", len(settings["lines"]), "sum", total(entry["seed"] for entry in settings["lines"]))
main()
'''
def dump(p, x): Path(p).write_text(json.dumps(x, indent=1) + "\n")
def rows(lines=60, seed=1, effect=(1.1, .35), copy=None):
    """effect: points saved by checked findings and by ignored results, reached step by step"""
    r = random.Random(seed); out = []
    for n in range(lines):
        me = r.gauss(0, .15)
        for c, w in WORLD.items():
            low = LOW[w] + round(r.gauss(0, 30)); grow = 0 if c == 1 else min(1, .45 + .1 * c) if c < 9 else .5; common = r.gauss(0, .3)
            for a in ARMS:
                v = {"home": 3.1, "foreign_1": 3.3, "foreign_2": 8.7}[w] + me + common + r.gauss(0, .25) - grow * {"programs": effect[0], "results_ignored": effect[1]}.get(a, 0)
                out.append([str(n), a, c, w, f"{100 * (round(low * (1 + max(.2, v) / 100)) / low - 1):.9f}"])
    return out
def write_rows(d, R): (Path(d) / "results.csv").write_text(",".join(COLUMNS) + "\n" + "".join(",".join(map(str, r)) + "\n" for r in R))
def read_rows(d): return [l.split(",") for l in (Path(d) / "results.csv").read_text().splitlines()[1:]]
def t(m, day=2): return f"2027-02-{day:02}T{m // 60:02}:{m % 60:02}:00Z"

def analysis(d):
    H = checks.rows(Path(d) / "results.csv")[0]; Q = checks.five(H); N = {k[0] for k in H}
    return Q, checks.rule(Q, len(N), len(H) == 40 * len(N))
def build(d, lines=60, effect=(1.1, .35), synthetic=True, seed=1, program=PROGRAM, repeat=()):
    d = Path(d); (d / "program").mkdir(parents=True); (d / "logs").mkdir(); (d / "documents").mkdir()
    (d / "program/main.py").write_text(program); (d / "documents/statement.txt").write_text("SYNTHETIC statement about affiliation.\n"); (d / "logs/run.log").write_text("SYNTHETIC log\nread the specification from the public kit cain-42-public-evidence\n")
    dump(d / "plan.json", dict(study=STUDY, replication_id="REP-synthetic-1", spec_sha256=SPEC_SHA, protocol_sha256=PROTOCOL_SHA, params=PARAMS, lines=[dict(line=str(n), seed=700_000 + 17 * n) for n in range(lines)], tests="wilcoxon signed-rank, two-sided", correction="holm over F1 to F5", program_sha256=checks.program_digest(d), published_utc="2027-02-01T09:00:00Z", differences="none", synthetic=synthetic))
    (d / "PLAN.md").write_text("# SYNTHETIC plan\nSee plan.json.\n"); dump(d / "environment.json", dict(os="SyntheticOS 1", arch="x86_64", language="Python 3.12", hardware="invented machine", machine_id_sha256="ab" * 32))
    log = []
    for n in range(lines):
        if n in repeat: log.append(dict(line=str(n), seed=700_000 + 17 * n, start_utc=t(10 * n), end_utc=t(10 * n + 1), exit=1, note="invented crash: disk full"))
        log.append(dict(line=str(n), seed=700_000 + 17 * n, start_utc=t(10 * n + 2), end_utc=t(10 * n + 9), exit=0))
    (d / "run.jsonl").write_text("".join(json.dumps(x) + "\n" for x in log)); write_rows(d, rows(lines, seed, effect)); finish(d, repeat=repeat); return d
def finish(d, repeat=(), result=None):
    """analysis, chain, manifest, attestation and signature for what is in the folder now"""
    d = Path(d); Q, v = analysis(d); v = result or v; P = json.loads((d / "plan.json").read_text())
    dump(d / "analysis.json", dict(tests=P["tests"], correction=P["correction"], results={k: {w: round(x[w], 4) if w != "p_holm" else x[w] for w in ("mean", "median", "low", "high", "p_holm")} for k, x in Q.items()}, result=v)); chain(d); attest(d, Q, v, repeat)
def chain(d):
    d = Path(d); (d / "chain.jsonl").unlink(missing_ok=True); L = [json.loads(l) for l in (d / "run.jsonl").read_text().splitlines()]
    a, b = min(r["start_utc"] for r in L), max(r["end_utc"] for r in L)
    for e, u in zip(EVENTS, ("2027-02-01T09:00:00Z", a, b, "2027-02-04T08:00:00Z", "2027-02-04T09:00:00Z", "2027-02-04T10:00:00Z")): seal.add(d, e, u)
def attest(d, Q=None, v=None, repeat=(), key="replicator", change=None):
    d = Path(d); m = seal.manifest(d)
    if Q is not None:
        L = [json.loads(l) for l in (d / "run.jsonl").read_text().splitlines()]
        A = dict(schema="cain42.class_e_attestation.v2", study=STUDY, replicator=dict(name="Synthetic Replicator", affiliation="Invented Institute", contact="nobody@invalid", public_key=b64(PUB["replicator"]), where_the_key_is_published="invented page"),
                 ties=dict(controlled_by_cain_or_firme_ai=False, paid=False, payer_and_amount="none", help_from_cain="none", other_ties="none"), method=dict(own_implementation=True, saw_cain_programs_first=False, ai_assistants="none", differences_from_spec="none", kit_commit="326c850"),
                 plan=dict(sha256=sha_file(d / "plan.json"), timestamp_service="invented service", timestamp_link="invented link", timestamp_utc="2027-02-01T10:00:00Z"), run=dict(first_real_run_utc=min(r["start_utc"] for r in L), last_run_utc=max(r["end_utc"] for r in L), own_machines_and_accounts=True, machine="invented machine", lines=len({r["line"] for r in L}), seeds="see plan.json", lines_dropped_or_repeated="repeated after a crash: " + ", ".join(map(str, repeat)) if repeat else "none"),
                 files=dict(sha256sums_sha256=m, published_at="invented place"), results={k: f"{x['mean']:+.3f}" for k, x in Q.items()}, result=v, statement="SYNTHETIC. No experiment took place.", date_utc="2027-02-05T08:00:00Z")
    else: A = json.loads((d / "ATTESTATION.json").read_text()); A["files"]["sha256sums_sha256"] = m
    if change: change(A)
    dump(d / "ATTESTATION.json", A); (d / "ATTESTATION.json.sig").write_text(b64(ed25519.sign(KEY[key], (d / "ATTESTATION.json").read_bytes())) + "\n")
def registry(p, synthetic=True, **more):
    who = [dict(key=PUB[k].hex(), name=n, roles=[r], obtained_via="invented meeting", belongs_to_cain=r == "submission_administrator") for r, (k, n) in WHO.items()]
    dump(p, {**json.loads((HERE / "registry.json").read_text()), "synthetic": synthetic, "replicator_keys": [dict(key=PUB["replicator"].hex(), name="Synthetic Replicator", obtained_via="invented phone call", synthetic=synthetic)], "reviewer_keys": who, "machines": [dict(id="cd" * 32, who="machine of the original team (invented)")], "earlier_submitters": [dict(key=PUB["stranger"].hex(), name="Somebody Else")],
             "ineligible_keys": json.loads((HERE / "registry.json").read_text())["ineligible_keys"] + [dict(key=PUB["team"].hex(), who="original team (invented)")], **more}); return p
def review(f, sid, change=None, kinds="independent_corroboration", decision="QUALIFY", roles=ROLES):
    f = Path(f); (f / "documents").mkdir(parents=True); p = f / "documents/finding.txt"; p.write_text("SYNTHETIC finding\n"); h = sha_file(p)
    for role in roles:
        k, n = WHO[role]; r = dict(schema="cain42.class_e_review.v1", submission_id=sid, role=role, name=n, public_key=PUB[k].hex(), conflict_present=False, conflicts="none", date_utc="2027-03-01T10:00:00Z", checks={i: dict(result="PASS", statement="SYNTHETIC", evidence=[h]) for i, q in REQ.items() if q[3] == role and i not in ("I09", "Q02")})
        if role == EV: r["independence"] = dict(topics={x: dict(kind=kinds, finding="clear", statement="SYNTHETIC", evidence=[h]) for x in TOPICS})
        if role == AD: r.update(decision=decision, reason="SYNTHETIC reason")
        if change: change(role, r)
        dump(f / f"{role}.json", r); (f / f"{role}.json.sig").write_text(b64(ed25519.sign(KEY[r.pop("_signer", k)], (f / f"{role}.json").read_bytes())))
    return f
