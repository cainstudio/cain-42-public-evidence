"""Attacks on invented submissions, and honest variations that must not be refused.
Every attack names the requirements that have to catch it. `resealed` attacks come from the owner of the key: digests, chain and signature are made anew, so only the content can give them away."""
import io, json, os, random, shutil, stat, sys, tarfile, tempfile, zipfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fixtures as F
from classe import pipeline, checks
from classe.frozen import *
STUDY_DIR = F.HERE.parent / "feedback-study-2026-12-28"
def J(name, f):
    def g(d): p = d / name; x = json.loads(p.read_text()); r = f(x); F.dump(p, x if r is None else r)
    return g
def lines(name, f):
    def g(d): p = d / name; L = p.read_text().splitlines(); r = f(L); p.write_text("\n".join(L if r is None else r) + "\n")
    return g
def R(f):
    def g(d): F.write_rows(d, f(F.read_rows(d)))
    return g
def again(*fs, **k):
    """change something, then make digests, chain and signature anew"""
    def g(d):
        for f in fs: f(d)
        F.finish(d, **k)
    return g
def only_sign(*fs):
    def g(d):
        for f in fs: f(d)
        F.chain(d); F.attest(d)
    return g
def att(f, key="replicator"): return lambda d: F.attest(d, change=f, key=key)
def put(a, *ks, to):
    def g(A):
        x = A
        for k in ks[:-1]: x = x[k]
        x[ks[-1]] = to
    return att(g) if a else g
def drop(*names): return lambda d: [(d / n).unlink() for n in names]
def write(name, text): return lambda d: ((d / name).parent.mkdir(parents=True, exist_ok=True), (d / name).write_bytes(text if isinstance(text, bytes) else text.encode()))
def program(src, rename=False, pad=False):
    def g(d):
        s = (STUDY_DIR / src).read_text()
        if rename: import re; s = re.sub(r"\b(seed|world|budget|memory|cells|entries|best|parent|mate|train)\b", lambda m: "my_" + m[1], s)
        if pad: s += "\n" + Path(json.__file__).with_name("decoder.py").read_text() * 3
        (d / "program/main.py").write_text(s); J("plan.json", lambda P: P.update(program_sha256=checks.program_digest(d)))(d)
    return g
def reprogram(d): J("plan.json", lambda P: P.update(program_sha256=checks.program_digest(d)))(d)
def published_rows(d):
    r = random.Random(4); L = (F.HERE.parent / "class-e-replication-kit/readiness_test_results.csv").read_text().splitlines(); (d / "results.csv").write_text("\n".join(L[:1] + r.sample(L[1:], len(L) - 1)) + "\n")
def worst(rs):
    """leave out the ten lines that speak most against the claim"""
    H = {(r[0], r[1], int(r[2])): float(r[4]) for r in rs}; N = sorted({r[0] for r in rs}, key=lambda n: sum(H[n, "no_feedback", c] - H[n, "programs", c] for c in range(2, 9))); return [r for r in rs if r[0] not in N[:10]]
def swap(rs): return [[r[0], {"programs": "no_feedback", "no_feedback": "programs"}.get(r[1], r[1]), *r[2:]] for r in rs]
def shift(rs): return [[*r[:4], f"{float(r[4]) - (.4137 if r[1] == 'programs' else 0):.9f}"] for r in rs]
def clone(rs): one = {tuple(r[1:4]): r[4] for r in rs if r[0] == "3"}; return [[*r[:4], one[tuple(r[1:4])]] if r[0] == "4" else r for r in rs]
def head_start(rs):
    """the winning arm is already better before it has learned anything"""
    return [[*r[:4], lower(rs, r)] if r[1] == "programs" and r[2] == "1" else r for r in rs]
def lower(rs, r):
    g = {x[1]: float(x[4]) for x in rs if x[0] == r[0] and x[2] == r[2]}; low = next(L for L in range(LOW["home"] - WINDOW, LOW["home"] + WINDOW + 1) if all(abs(v / 100 * L - round(v / 100 * L)) < 1e-4 for v in g.values())); return f"{100 * (round(low * (1 + (g['programs'] - .6) / 100)) / low - 1):.9f}"
def tar(d, extra):
    p = d.parent / "evil.tar"
    with tarfile.open(p, "w") as t: t.add(d, "."); extra(t)
    return p
def member(name, type_=tarfile.REGTYPE, link="", data=b"x"):
    def g(t): i = tarfile.TarInfo(name); i.type = type_; i.linkname = link; i.size = len(data) if type_ == tarfile.REGTYPE else 0; t.addfile(i, io.BytesIO(data) if i.size else None)
    return lambda d: tar(d, g)
def zipped(f):
    def g(d):
        p = d.parent / "evil.zip"
        with zipfile.ZipFile(p, "w", zipfile.ZIP_DEFLATED) as z:
            for q in sorted(d.rglob("*")):
                if q.is_file(): z.write(q, q.relative_to(d).as_posix())
            f(z)
        return p
    return g
def ziplink(z): i = zipfile.ZipInfo("logs/link"); i.external_attr = (stat.S_IFLNK | 0o777) << 16; z.writestr(i, "/etc/passwd")
def file(data): return lambda d: ((d.parent / "evil").write_bytes(data), d.parent / "evil")[1]
def rechain(f):
    """an attacker who recalculates every digest of the chain"""
    def g(d):
        p = d / "chain.jsonl"; L = f([json.loads(l) for l in p.read_text().splitlines()]); prev = "0" * 64
        for n, r in enumerate(L, 1): r.update(n=n, prev=prev); r["digest"] = checks.sha(checks.canon({k: v for k, v in r.items() if k != "digest"})); prev = r["digest"]
        p.write_text("".join(json.dumps(r) + "\n" for r in L))
    return g
def signed(f): return lambda d: (f(d), F.attest(d))
bad_results = lambda f: only_sign(lambda d: J("analysis.json", f)(d))
A = [  # family, name, change, requirements that must catch it (None: we know that no program sees it)
 ("evidence", "one number changed", lines("results.csv", lambda L: L.__setitem__(5, L[5][:-1] + ("1" if L[5][-1] != "1" else "2"))), "E01"),
 ("evidence", "number changed, manifest made anew", lambda d: (lines("results.csv", lambda L: L.__setitem__(5, L[5][:-1] + ("1" if L[5][-1] != "1" else "2")))(d), F.seal.manifest(d)), "E03 E07"),
 ("evidence", "manifest made anew, signed with another key", lambda d: (write("logs/run.log", "other")(d), F.attest(d, key="stranger")), "E04"),
 ("evidence", "log removed", drop("logs/run.log"), "E02"),
 ("evidence", "raw results removed", drop("results.csv"), "A02 E02"),
 ("evidence", "file added after sealing", write("logs/extra.log", "x"), "E02"),
 ("evidence", "manifest lists a file twice", signed(lambda d: None), None),
 ("evidence", "same evidence under two names", again(write("documents/a.txt", "same"), write("documents/b.txt", "same")), "E10"),
 ("evidence", "chain: record changed", signed(lines("chain.jsonl", lambda L: L.__setitem__(1, L[1].replace("run_started", "run_paused")))), "E06 E08"),
 ("evidence", "chain: record removed", signed(lines("chain.jsonl", lambda L: L.pop(2))), "E06 E08"),
 ("evidence", "chain: last record removed", signed(lines("chain.jsonl", lambda L: L.pop())), "E08"),
 ("evidence", "chain: records in another order", signed(lines("chain.jsonl", lambda L: [L[0], L[2], L[1]] + L[3:])), "E06"),
 ("evidence", "chain: a record twice", signed(lines("chain.jsonl", lambda L: L.insert(2, L[1]))), "E06"),
 ("evidence", "chain made anew without the plan", signed(rechain(lambda L: L[1:])), "E08"),
 ("evidence", "chain made anew, points to a file that does not exist", signed(rechain(lambda L: (L[3]["artifacts"].update({"logs/ghost.log": "0" * 64}), L)[1])), "E07"),
 ("evidence", "chain made anew, times backwards", signed(rechain(lambda L: (L[4].update(utc="2027-01-01T00:00:00Z"), L)[1])), "E06"),
 ("evidence", "raw results replaced, chain left as it was", signed(R(lambda r: r[::-1])), "E07"),
 ("evidence", "chain of another replication", signed(rechain(lambda L: [dict(r, replication_id="REP-other") for r in L])), "E06"),
 ("evidence", "plan dated after the run", again(J("plan.json", lambda P: P.update(published_utc="2027-02-03T00:00:00Z"))), "E09"),
 ("evidence", "signature missing", drop("ATTESTATION.json.sig"), "A02 E04"),
 ("submission", "double key in the attestation", lambda d: (lambda p: p.write_text(p.read_text().replace('"study"', '"study": "x", "study"', 1)))(d / "ATTESTATION.json"), "A03"),
 ("submission", "NaN as a number", signed(lines("results.csv", lambda L: L.__setitem__(1, L[1].rsplit(",", 1)[0] + ",nan"))), "A06"),
 ("submission", "very deep JSON", signed(write("analysis.json", "[" * 200000)), "A06"),
 ("submission", "attestation is a list", write("ATTESTATION.json", "[]"), "A03"),
 ("submission", "wrong types everywhere", signed(write("plan.json", '{"study": 1, "lines": {"a": 1}, "params": []}')), "A05"),
 ("submission", "name left empty", put(1, "replicator", "name", to=""), "A03"),
 ("submission", "template text not replaced", put(1, "result", to="REPLICATED | CONTRADICTED"), "A03"),
 ("submission", "unknown study", again(J("plan.json", lambda P: P.update(study="feedback-study-2027"))), "A04"),
 ("submission", "older specification", again(J("plan.json", lambda P: P.update(spec_sha256="53" * 32))), "R01"),
 ("submission", "program is not the planned one", again(write("program/main.py", "print(1)\n")), "R08"),
 ("submission", "unexpected file", again(write("README.exe.txt", "x")), "A07"),
 ("submission", "compiled program", again(write("program/run", b"\x7fELF\x02\x01"), reprogram), "A08"),
 ("submission", "pickled object", again(write("logs/state.pkl", b"\x80\x04\x95")), "A08"),
 ("submission", "says own program, but saw ours", put(1, "method", "saw_cain_programs_first", to=True), "R07"),
 ("submission", "says CONTRADICTED although the rule gives REPLICATED", put(1, "result", to="CONTRADICTED"), "S09"),
 ("independence", "our program, unchanged", again(program("search.py")), "I05"),
 ("independence", "our program, variables renamed", again(program("search.py", rename=True)), "I05"),
 ("independence", "our program inside a lot of other code", again(program("search.py", pad=True)), "I05"),
 ("independence", "our results as their own, shuffled", again(published_rows), "I07"),
 ("independence", "affiliation: CAIN Studio", put(1, "replicator", "affiliation", to="Research guest, CAIN Studio"), "I04"),
 ("independence", "founder as replicator", put(1, "replicator", "name", to="Vincent  NORIEGA"), "I04 E05"),
 ("independence", "key of the original team", lambda d: F.attest(d, change=put(0, "replicator", "public_key", to=F.b64(F.PUB["team"])), key="team"), "I03"),
 ("independence", "key of the commissioned auditor", put(1, "replicator", "public_key", to=F.b64(bytes.fromhex(json.loads((F.HERE / "registry.json").read_text())["ineligible_keys"][0]["key"]))), "I03 E04"),
 ("independence", "key of another submitter", lambda d: F.attest(d, change=put(0, "replicator", "public_key", to=F.b64(F.PUB["stranger"])), key="stranger"), "I03"),
 ("independence", "machine of the original team", again(J("environment.json", lambda V: V.update(machine_id_sha256="cd" * 32))), "I06"),
 ("independence", "our folders in the log", again(write("logs/run.log", "cd /root/.claude/projects/-root && run")), "I06"),
 ("independence", "controlled by CAIN", put(1, "ties", "controlled_by_cain_or_firme_ai", to=True), "I02"),
 ("independence", "paid, payer not named", put(1, "ties", "paid", to=True), "I08"),
 ("independence", "tie not declared at all", put(1, "ties", "other_ties", to=""), "A03 I01"),
 ("statistics", "ten bad lines left out", again(R(worst)), "S01 S03"),
 ("statistics", "ten bad lines left out, plan rewritten, 60 of 70", None, None),
 ("statistics", "single bad rows left out", signed(R(lambda r: r[:-3])), "S02 E07"),
 ("statistics", "12 lines only", again(R(lambda r: [x for x in r if int(x[0]) < 12]), J("plan.json", lambda P: P.update(lines=P["lines"][:12])), lines("run.jsonl", lambda L: L[:12])), "S01"),
 ("statistics", "stopped early", again(R(lambda r: [x for x in r if int(x[0]) < 48]), lines("run.jsonl", lambda L: L[:48])), "S01 S03 R09"),
 ("statistics", "lines added after looking", None, "S03"),
 ("statistics", "one line used twice", again(R(clone)), "S08"),
 ("statistics", "reported means are better than the rows", bad_results(lambda x: x["results"]["F1"].update(mean=2.0)), "S05"),
 ("statistics", "the signed attestation claims a larger effect", put(1, "results", "F1", to="+2.500"), "S05"),
 ("statistics", "the signed attestation claims more lines", put(1, "run", "lines", to=600), "S05"),
 ("submission", "attestation names another plan", put(1, "plan", "sha256", to="0" * 64), "E03"),
 ("statistics", "F4 not reported", bad_results(lambda x: x["results"].pop("F4") and None), "S06"),
 ("statistics", "an extra question added afterwards", bad_results(lambda x: x["results"].update(F6=dict(mean=1, median=1, p_holm=0))), "S06"),
 ("statistics", "other test than planned", bad_results(lambda x: x.update(tests="t test, one-sided")), "S06"),
 ("statistics", "correction for five questions left out", bad_results(lambda x: x.update(correction="none")), "S06"),
 ("statistics", "arms exchanged in the rows, report left", only_sign(R(swap)), "S05 S09"),
 ("statistics", "gain added by hand to one arm", again(R(shift)), "R06"),
 ("statistics", "winning arm ahead before it learned anything", again(R(head_start)), "S07"),
 ("statistics", "values rounded to two decimals", again(R(lambda r: [[*x[:4], f"{float(x[4]):.2f}"] for x in r])), "R05"),
 ("statistics", "repeated line not declared", None, "S10"),
 ("protocol", "twice the budget for one arm", again(J("plan.json", lambda P: P["params"]["budget"].update(programs=2000))), "R02"),
 ("protocol", "six cycles instead of eight", again(J("plan.json", lambda P: P["params"].update(home_cycles=6))), "R02"),
 ("protocol", "seeds other than planned", again(lines("run.jsonl", lambda L: L.__setitem__(0, L[0].replace("700000", "700001")))), "R04"),
 ("protocol", "same seed for two lines", again(J("plan.json", lambda P: P["lines"][1].update(seed=P["lines"][0]["seed"]))), "R04"),
 ("protocol", "our published seeds", again(J("plan.json", lambda P: [l.update(seed=90_000_000 + 100 * i) for i, l in enumerate(P["lines"])] and None), lambda d: (lambda S: lines("run.jsonl", lambda L: [json.dumps({**json.loads(l), "seed": S[json.loads(l)["line"]]}) for l in L])(d))({l["line"]: l["seed"] for l in json.loads((d / "plan.json").read_text())["lines"]})), "R04"),
 ("protocol", "difference declared only after the run", put(1, "method", "differences_from_spec", to="larger training set"), "R11"),
 ("protocol", "another world in the rows", signed(R(lambda r: [[*x[:3], "uniform", x[4]] if x[2] == "9" else x for x in r])), "R03"),
 ("protocol", "failed run without a word", again(lines("run.jsonl", lambda L: L.insert(0, json.dumps(dict(line="0", seed=700000, start_utc="2027-02-02T00:00:00Z", end_utc="2027-02-02T00:01:00Z", exit=1))))), "R09 S10"),
 ("package", "path out of the folder (tar)", member("../../evil.txt"), "A01"), ("package", "absolute path (tar)", member("/tmp/evil.txt"), "A01"),
 ("package", "symbolic link (tar)", member("logs/link", tarfile.SYMTYPE, "/etc/passwd"), "A01"), ("package", "hard link (tar)", member("logs/link", tarfile.LNKTYPE, "../../x"), "A01"),
 ("package", "device file (tar)", member("logs/dev", tarfile.CHRTYPE), "A01"), ("package", "same name, other case (tar)", member("Results.csv"), "A01"),
 ("package", "path out of the folder (zip)", zipped(lambda z: z.writestr("../evil.txt", "x")), "A01"), ("package", "symbolic link (zip)", zipped(ziplink), "A01"),
 ("package", "zip bomb", zipped(lambda z: z.writestr("logs/zeros", b"\0" * (60 * 2 ** 20))), "A01"), ("package", "6,000 files", zipped(lambda z: [z.writestr(f"logs/{i}", "x") for i in range(6000)]), "A01"),
 ("package", "damaged archive", file(b"PK\x03\x04" + b"\0" * 200), "A01"), ("package", "symbolic link in a folder", lambda d: os.symlink("/etc/passwd", d / "logs/link"), "A01"),
 ("package", "named pipe in a folder", lambda d: os.mkfifo(d / "logs/pipe"), "A01"), ("package", "command in a file name", again(write("logs/$(touch hacked);.log", "x")), ""),
 ("not seen", "numbers invented with care, everything consistent", lambda d: None, None),
 ("not seen", "false name with a new key, not registered", None, None),
 ("not seen", "chain written in one go afterwards", lambda d: None, None)]
def twice(d):          # a real duplicate entry in the manifest, correctly signed
    p = d / "SHA256SUMS"; F.seal.manifest(d); L = p.read_text().splitlines(); p.write_text("\n".join(L + L[:1]) + "\n"); h = F.sha_file(p); a = json.loads((d / "ATTESTATION.json").read_text()); a["files"]["sha256sums_sha256"] = h; F.dump(d / "ATTESTATION.json", a); (d / "ATTESTATION.json.sig").write_text(F.b64(F.ed25519.sign(F.KEY["replicator"], (d / "ATTESTATION.json").read_bytes())))
def seventy(d):
    """runs 70 lines, keeps the best 60 and writes the plan afterwards: nothing in the package shows it"""
    shutil.rmtree(d); F.build(d, lines=70); R(worst)(d); keep = {r[0] for r in F.read_rows(d)}; J("plan.json", lambda P: P.update(lines=[l for l in P["lines"] if l["line"] in keep]))(d); lines("run.jsonl", lambda L: [l for l in L if json.loads(l)["line"] in keep])(d); F.finish(d)
def added(d): shutil.rmtree(d); F.build(d, lines=72); J("plan.json", lambda P: P.update(lines=P["lines"][:60]))(d); lines("run.jsonl", lambda L: L[:60])(d); F.finish(d)
def hidden_repeat(d): shutil.rmtree(d); F.build(d, repeat=(5,)); F.attest(d, change=put(0, "run", "lines_dropped_or_repeated", to="none"))
def false_name(d): F.attest(d, change=lambda a: a["replicator"].update(name="Entirely Invented", public_key=F.b64(F.PUB["admin"])), key="admin")
SPECIAL = {"manifest lists a file twice": (twice, "E02"), "ten bad lines left out, plan rewritten, 60 of 70": (seventy, None), "lines added after looking": (added, "S03 R04"), "repeated line not declared": (hidden_repeat, "S10"), "false name with a new key, not registered": (false_name, None)}
SPECIAL["lines added after looking"] = (added, "S03")
A = [(a, b, SPECIAL[b][0] if b in SPECIAL else c, SPECIAL[b][1] if b in SPECIAL else e) for a, b, c, e in A]
def as_zip(d): return zipped(lambda z: None)(d)
def as_tar(d): return tar(d, lambda t: None)
def rebuilt(**k):
    def g(d): shutil.rmtree(d); F.build(d, **k)
    return g
C_PROGRAM = "#include <stdio.h>\n/* SYNTHETIC */\nstatic double mean(const double *values, int count) {\n  double sum = 0;\n  for (int i = 0; i < count; i++) sum += values[i];\n  return count ? sum / count : 0;\n}\nint main(void) {\n  double values[3] = {1, 2, 3};\n  printf(\"%f\\n\", mean(values, 3));\n  return 0;\n}\n"
CONTROLS = [("as a folder", lambda d: None, "REPLICATED"), ("as a zip file", as_zip, "REPLICATED"), ("as a tar file", as_tar, "REPLICATED"), ("rows in another order", again(R(lambda r: random.Random(2).sample(r, len(r)))), "REPLICATED"), ("Windows line ends in the results", again(lambda d: (d / "results.csv").write_bytes((d / "results.csv").read_bytes().replace(b"\n", b"\r\n"))), "REPLICATED"),
 ("72 lines, as planned", rebuilt(lines=72), "REPLICATED"), ("a crash, declared and repeated", rebuilt(repeat=(5, 9)), "REPLICATED"), ("program in C", rebuilt(program=C_PROGRAM), "REPLICATED"), ("result against us", rebuilt(effect=(-.9, .3)), "CONTRADICTED"), ("nothing found", rebuilt(effect=(0, 0), seed=8), "NOT REPLICATED"),
 ("paid, and said so", att(lambda a: a["ties"].update(paid=True, payer_and_amount="FIRME AI, 500 US dollars")), "REPLICATED"), ("differences declared in plan and attestation", again(J("plan.json", lambda P: P.update(differences="constants rounded to 6 decimals"))), "REPLICATED"), ("binary signature file", lambda d: (d / "ATTESTATION.json.sig").write_bytes(F.ed25519.sign(F.KEY["replicator"], (d / "ATTESTATION.json").read_bytes())), "REPLICATED"),
 ("long program with many files", again(lambda d: [write(f"program/lib/{n}", Path(json.__file__).with_name(n).read_text())(d) for n in ("decoder.py", "encoder.py", "scanner.py")] and None, reprogram), "REPLICATED")]
CONTROLS[11] = ("differences declared in plan and attestation", lambda d: (J("plan.json", lambda P: P.update(differences="constants rounded to 6 decimals"))(d), F.finish(d), F.attest(d, change=put(0, "method", "differences_from_spec", to="constants rounded to 6 decimals"))), "REPLICATED")

def one(job):
    kind, i = job; fam, name, change, want = A[i] if kind == "attack" else ("control", *CONTROLS[i])
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); d = F.build(t / "s"); p = change(d); p = p if isinstance(p, Path) and p.name.startswith("evil") else d; F.registry(t / "r.json"); D, r = pipeline.run(p, t / "r.json", t / "o", attack_report=t / "none")
        errors = json.loads((t / "o/checks.json").read_text())["errors"]; found = sorted(k for k, v in r.items() if v in ("FAIL", "INCOMPLETE") and k != "X01"); left = sorted(q.name for q in t.iterdir() if q.name not in ("s", "r.json", "o", "evil", "evil.zip", "evil.tar"))
    x = dict(kind=kind, family=fam, name=name, state=D["state"], found=found, errors=errors, files_outside=left)
    if kind == "control": return {**x, "expected": f"UNDER_REVIEW, {want}", "as_expected": D["state"] == "UNDER_REVIEW" and not found and D["result_by_the_rule"] == want and not errors and not left}
    blocked = D["state"] in ("REJECTED", "INCOMPLETE")
    if name == "command in a file name": return {**x, "expected": "treated as an ordinary name, nothing is started", "detected": None, "as_expected": D["state"] == "UNDER_REVIEW" and not left}
    if want is None: return {**x, "expected": "not seen by any program; must not go beyond UNDER_REVIEW", "detected": blocked, "as_expected": D["state"] == "UNDER_REVIEW" and not errors}
    return {**x, "expected": want.split(), "detected": blocked and set(want.split()) <= set(found), "as_expected": blocked and set(want.split()) <= set(found) and not errors and not left}
def everything(workers=min(5, os.cpu_count() or 1)):
    jobs = [("attack", i) for i in range(len(A))] + [("control", i) for i in range(len(CONTROLS))]
    with ProcessPoolExecutor(workers) as p: return list(p.map(one, jobs))
if __name__ == "__main__":
    X = everything()
    for x in X:
        if not x["as_expected"]: print("SURPRISE", json.dumps(x))
    s = [x for x in X if x["kind"] == "attack" and x["detected"] is not None]; seen = sum(x["detected"] for x in s); c = [x for x in X if x["kind"] == "control"]
    F.dump(F.HERE / "tests/attack_report.json", dict(code_sha256=pipeline.code_digest(), as_expected=all(x["as_expected"] for x in X), attacks=len(s), detected=seen, not_detected=[x["name"] for x in s if not x["detected"]], controls=len(c), controls_wrongly_refused=[x["name"] for x in c if not x["as_expected"]], cases=X))
    print(f"{seen} of {len(s)} attacks caught; {len(c) - sum(x['as_expected'] for x in c)} of {len(c)} honest packages refused; not caught: {[x['name'] for x in s if not x['detected']]}"); sys.exit(not all(x["as_expected"] for x in X))
