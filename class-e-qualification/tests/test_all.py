"""Unit, integration and end-to-end tests. python3 -B tests/test_all.py [name]"""
import contextlib, io, itertools, json, os, random, statistics as st, subprocess, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fixtures as F
from classe import checks, decide, ed25519, execute, pipeline, safe
from classe.frozen import *
import qualify
KNOWN = ('CE-df0475b3ca6f3f4766ae5472c2eab449', '2e91e53c7d052d8955612ea5c4a31de6ec3f461004d172fe51cab517bfbc03b2')
KIT = F.HERE.parent / "class-e-replication-kit"
class Base(unittest.TestCase):
    def setUp(s): s._t = tempfile.TemporaryDirectory(); s.t = Path(s._t.name); s.k = 0; s.rep = s.t / "attacks.json"; F.dump(s.rep, dict(code_sha256=pipeline.code_digest(), as_expected=True))
    def tearDown(s): s._t.cleanup()
    def run_(s, d, reg=None, rev=None, **k): s.k += 1; return pipeline.run(d, reg or s.reg, s.t / f"o{s.k}", rev, attack_report=k.get("rep", s.rep))
    def one(s, synthetic=True, **k): d = F.build(s.t / "s", synthetic=synthetic, **k); s.reg = F.registry(s.t / "r.json", synthetic); D, R = s.run_(d); return d, D, R
class Signatures(unittest.TestCase):
    def test_rfc8032_vectors(s):
        for sk, pk, m, sig in (("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60", "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a", "", "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e065224901555fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b"),
                               ("4ccd089b28ff96da9db6c346ec114e0f5b8a319f35aba624da8cf6ed4fb8a6fb", "3d4017c3e843895a92b70aa74d1b7ebc9c982ccf2ec4968cc0cd55f12af4660c", "72", "92a009a9f0d4cab8720e820b5f642540a2b27b5416503f8fb3762223ebdb69da085ac1e43e15996e458f3613d0f11d8c387b2eaeb4302aeeb00d291612bb0c00")):
            p, m, g = bytes.fromhex(pk), bytes.fromhex(m), bytes.fromhex(sig); s.assertEqual(ed25519.public(bytes.fromhex(sk)), p); s.assertEqual(ed25519.sign(bytes.fromhex(sk), m), g); s.assertTrue(ed25519.verify(p, m, g)); s.assertFalse(ed25519.verify(p, m + b"x", g))
    def test_refuses_tricks(s):
        k = bytes(32); p = ed25519.public(k); g = ed25519.sign(k, b"m"); more = g[:32] + (int.from_bytes(g[32:], "little") + ed25519.L).to_bytes(32, "little")
        for q, m, x in ((p, b"m", more), (p, b"m", g[:-1]), (p, b"m", bytes(64)), (b"\1" + bytes(31), b"m", b"\1" + bytes(63)), (b"\xff" * 32, b"m", g), (b"", b"m", g)): s.assertFalse(ed25519.verify(q, m, x))
    def test_real_audit_signature(s):          # our Scan 23 files: checks the program against something it did not make
        d = F.HERE.parent / "audits/scan-23"; import base64; k = base64.b64decode((d / "auditor_scan23_ed25519.pub").read_text().split("\n")[1])[-32:]
        for n in ("SCAN23_VERDICT.json", "SCAN23_PROTOCOL.md"): s.assertTrue(ed25519.verify(k, (d / n).read_bytes(), (d / f"{n}.sig").read_bytes()))
class Compatible(unittest.TestCase):
    """nothing of the kit was changed, and its own numbers come out"""
    def test_frozen_files(s): s.assertEqual((safe.sha_file(KIT / "SPEC.md"), safe.sha_file(KIT / "CLASS_E_PROTOCOL.md")), (SPEC_SHA, PROTOCOL_SHA))
    def test_kit_as_in_baseline(s):
        for l in (F.HERE / "D201_BASELINE.txt").read_text().splitlines()[1:]: h, n = l.split(None, 1); s.assertEqual(safe.sha_file(F.HERE.parent / n), h, n)
    def test_columns_arms_worlds(s): t = (KIT / "CLASS_E_PROTOCOL.md").read_text(); [s.assertIn(x, t) for x in (",".join(COLUMNS), *ARMS, *set(WORLD.values()))]
    def readiness(s): return checks.rows(KIT / "readiness_test_results.csv")[0]
    def test_readiness_numbers(s): Q = checks.five(s.readiness()); s.assertEqual([round(Q[k]["mean"], 2) for k in Q], [1.15, .81, .36, .02, .58]); s.assertEqual(checks.rule(Q, 60, True), "REPLICATED")
    def test_published_numbers(s):
        A = {"no feedback": "no_feedback", "programs, results ignored": "results_ignored"}; H = {}
        for l in (checks.REPO / f"{STUDY}/results/rows.jsonl").read_text().splitlines(): r = json.loads(l); H.update({(str(r["line"]), A.get(r["arm"], r["arm"]), i, WORLD[i]): 100 * y["hidden"] for i, y in enumerate(r["rows"], 1)})
        Q = checks.five(H); P = json.loads((checks.REPO / f"{STUDY}/results/analysis.json").read_text())["main"]
        for k, v in P.items(): q = Q[k[:2]]; s.assertAlmostEqual(q["mean"], v["mean"], 4); s.assertAlmostEqual(q["median"], v["median"], 4); s.assertLess(abs(q["p_holm"] / v["p_holm"] - 1), 1e-6); s.assertEqual((q["better"], q["worse"]), (v["better"], v["worse"]))
        for g in {(n, c) for n, _, c, _ in H}: s.assertTrue(checks.whole([H[g[0], a, g[1], WORLD[g[1]]] for a in ARMS], WORLD[g[1]]))
    def test_real_rows_are_whole_bins_invented_are_not(s):
        H = s.readiness(); s.assertTrue(all(checks.whole([H[n, a, c, w] for a in ARMS], w) for n in {k[0] for k in H} for c, w in WORLD.items())); r = random.Random(5)
        s.assertEqual(sum(checks.whole([round(r.uniform(1, 5), 9) for _ in ARMS], "home") for _ in range(300)), 0)
class Statistics(unittest.TestCase):
    def test_wilcoxon_by_hand(s):          # n = 10 without ties, W+ = 50: z = 22.5 / sqrt(96.25)
        import math; s.assertAlmostEqual(checks.wilcoxon([-1, 2, 3, -4, 5, 6, 7, 8, 9, 10]), math.erfc(22.5 / math.sqrt(96.25) / math.sqrt(2)), 12); s.assertEqual(checks.wilcoxon([0, 0]), 1.0); s.assertAlmostEqual(checks.wilcoxon([1, -1, 1, -1]), 1.0)
    def test_agrees_with_kit_on_many_data_sets(s):
        kit = checks.kit()
        for seed in range(6):
            H = {(r[0], r[1], r[2], r[3]): float(r[4]) for r in F.rows(20, seed, (seed / 5, .1))}; a, b = checks.five(H), kit.analyse({k[:3]: v for k, v in H.items()})
            for f in a: s.assertAlmostEqual(a[f]["mean"], b[f]["mean"], 10); s.assertAlmostEqual(a[f]["p_holm"], b[f]["p"], 10)
    def test_false_positives_of_the_rule(s):
        """without any effect the rule must rarely say REPLICATED or CONTRADICTED"""
        r = random.Random(9); hits = 0
        for _ in range(400):
            p = sorted(((checks.wilcoxon(d), d) for d in ([r.gauss(0, 1) for _ in range(60)] for _ in range(5))), key=lambda x: x[0]); hits += p[0][0] * 5 < .05
        s.assertLess(hits / 400, .085)
    def test_balance_check_on_real_data(s):
        """our two real studies must not be refused by S07"""
        A = {"no feedback": "no_feedback", "programs, results ignored": "results_ignored"}; pub = {(r["line"], A.get(r["arm"], r["arm"])): 100 * r["rows"][0]["hidden"] for r in map(json.loads, (checks.REPO / f"{STUDY}/results/rows.jsonl").read_text().splitlines())}
        for H in (pub, {(k[0], k[1]): v for k, v in checks.rows(KIT / "readiness_test_results.csv")[0].items() if k[2] == 1}): N = {k[0] for k in H}; [s.assertGreater(checks.wilcoxon([H[n, a] - H[n, "no_feedback"] for n in N]), BALANCE_ALPHA) for a in ARMS[1:]]
    def test_ties_do_not_depend_on_noise(s):
        """the same coarse rows, lines and arms shifted by a constant: every p stays as it is"""
        H = {(r[0], r[1], r[2], r[3]): round(float(r[4]), 2) for r in F.rows(30, 3, (.1, .1))}; a = checks.five(H)
        for z in (.1, .3, 7.7): b = checks.five({k: v + z for k, v in H.items()}); s.assertEqual([x["p_raw"] for x in a.values()], [x["p_raw"] for x in b.values()])
    def test_rule(s):
        q = lambda m, p: dict(mean=m, median=m, p_holm=p); s.assertEqual([checks.rule(dict(F1=q(*a), F2=q(*b)), n, w) for a, b, n, w in (((1, .01), (1, .01), 60, True), ((1, .01), (1, .06), 60, True), ((1, .01), (-1, .01), 60, True), ((1, .01), (1, .01), 59, True), ((1, .01), (1, .01), 60, False))], ["REPLICATED", "NOT REPLICATED", "CONTRADICTED", "INCOMPLETE", "INCOMPLETE"])
class Decision(Base):
    def test_requirements_table(s): s.assertTrue(all(len(q) == 5 and q[3] in (None, *ROLES) for q in REQ.values()))
    def test_states_cannot_be_skipped(s):
        for a, b in itertools.product(STATES, STATES):
            x = decide.States("x"); x.state = a
            if b in MOVES[a]: x.to(b, "")
            else: s.assertRaises(ValueError, x.to, b, "")
    def test_qualified_can_be_reached_and_every_single_gap_blocks_it(s):
        """Uses an invented package WITHOUT the synthetic mark, in a temporary folder only: otherwise nobody could know that the door opens at all."""
        d, D, _ = s.one(synthetic=False); s.assertEqual(D["state"], "UNDER_REVIEW"); f = F.review(s.t / "rev", D["submission_id"]); D, R = s.run_(d, rev=f); s.assertEqual((D["state"], D["blockers"], D["independence"]["level"]), ("QUALIFIED", [], "I3")); s.assertEqual(D["designation"], f"Class E for {STUDY} only"); s.assertEqual(set(R.values()), {"PASS"})
        reg = safe.load_json(s.reg); n = 0
        for i, bad in itertools.product(REQ, ("FAIL", "INCOMPLETE", "NOT_VERIFIABLE", None)):
            c = checks.Case(d, reg); c.x = dict(att=json.loads((d / "ATTESTATION.json").read_text()), key=F.PUB["replicator"].hex(), rule="REPLICATED"); recs, notes = decide.records(c, f, D["submission_id"])
            for j, q in REQ.items():
                if q[3] is None and j != "Q01" and j != i: c.put(j, "PASS", "")
            if REQ[i][3]:
                if i == "I09": recs[EV]["independence"]["topics"].pop("ownership")
                elif i == "Q02": recs[AD].update(decision={"FAIL": "REFUSE"}.get(bad, "RETURN"))
                else: recs[REQ[i][3]]["checks"].pop(i) if bad is None else recs[REQ[i][3]]["checks"][i].update(result=bad)
            elif i == "Q01": recs.pop("submission_administrator")
            elif bad: c.put(i, bad, "")
            s.assertNotEqual(decide.decide(c, "x", False, recs, notes)["state"], "QUALIFIED", (i, bad)); n += 1
        s.assertEqual(n, 4 * len(REQ))
    def test_synthetic_never_qualifies(s): d, D, _ = s.one(); D, _ = s.run_(d, rev=F.review(s.t / "rev", D["submission_id"])); s.assertEqual((D["state"], D["designation"]), ("VERIFIED", None)); s.assertFalse(any(v for k, v in D["five_separate_questions"].items() if k not in ("infrastructure_ready", "submission_accepted")))
    def test_a_result_against_us_can_qualify(s): d, D, _ = s.one(synthetic=False, effect=(-.9, .3)); D, _ = s.run_(d, rev=F.review(s.t / "rev", D["submission_id"])); s.assertEqual((D["state"], D["result_by_the_rule"], D["positive_statistical_conclusion_allowed"]), ("QUALIFIED", "CONTRADICTED", False))
    def test_attack_report_must_fit(s): d, D, _ = s.one(synthetic=False); f = F.review(s.t / "rev", D["submission_id"]); F.dump(s.t / "old", dict(code_sha256="0", as_expected=True)); [s.assertEqual(s.run_(d, rev=f, rep=s.t / n)[0]["state"], "UNDER_REVIEW") for n in ("old", "none")]
class Reviewers(Base):
    def test_attacks_on_the_review(s):
        d, D, _ = s.one(synthetic=False); sid = D["submission_id"]; reg = json.loads(s.reg.read_text()); no = lambda *_: None
        def for_(role, **k): return lambda r, x: x.update(k) if r == role else None
        def topic(**k): return lambda r, x: x["independence"]["topics"]["affiliation"].update(k) if r == EV else None
        cases = {"record for another submission": dict(sid="CE-other"), "forged signature": dict(change=for_(EV, _signer="stranger")), "conflict of interest": dict(change=for_(ST, conflict_present=True)), "conflict not declared": dict(change=for_(ST, conflict_present=None)),
                 "adjudicator signs as verifier": dict(change=lambda r, x: x.update(name="Synthetic Adjudicator", public_key=F.PUB["adjudicator"].hex(), _signer="adjudicator") if r == EV else None), "evidence that nobody can find": dict(change=lambda r, x: x["checks"]["R10"].update(evidence=["0" * 64]) if r == EV else None), "nothing but declarations": dict(kinds="self_declaration"), "documents only": dict(kinds="documentary_evidence"),
                 "one topic open": dict(change=topic(finding="unresolved")), "one topic a concern": dict(change=topic(finding="concern")), "no statistician": dict(roles=[r for r in ROLES if r != ST]), "adjudicator refuses": dict(decision="REFUSE"), "adjudicator without reason": dict(change=for_(AD, reason="")), "reviewer finds a failure": dict(change=lambda r, x: x["checks"]["R10"].update(result="FAIL") if r == EV else None)}
        want = {"nothing but declarations": "I1", "documents only": "I2", "one topic open": "I2", "one topic a concern": "I2"}
        for n, (name, k) in enumerate(cases.items()):
            D, _ = s.run_(d, rev=F.review(s.t / f"v{n}", k.pop("sid", sid), **k)); s.assertNotEqual(D["state"], "QUALIFIED", name); s.assertTrue(D["blockers"], name)
            if name in want: s.assertEqual(D["independence"]["level"], want[name], name)
        f = F.review(s.t / "good", sid); keys = reg["reviewer_keys"]
        for name, ks in {"reviewers not in the trust store": [], "adjudicator belongs to CAIN": [dict(k, belongs_to_cain=True) for k in keys], "not said whether they belong to CAIN": [{a: b for a, b in k.items() if a != "belongs_to_cain"} for k in keys], "not said how the key was obtained": [dict(k, obtained_via="") for k in keys]}.items(): s.assertNotEqual(s.run_(d, F.registry(s.t / "x.json", False, reviewer_keys=ks), f)[0]["state"], "QUALIFIED", name)
        s.assertNotEqual(s.run_(d, F.registry(s.t / "x.json", False, replicator_keys=[]), f)[0]["state"], "QUALIFIED")
        both = [dict(k, roles=list(ROLES)) for k in keys] + [dict(key=F.PUB["replicator"].hex(), name="Synthetic Replicator", roles=list(ROLES), obtained_via="x", belongs_to_cain=False)]; g = F.registry(s.t / "x.json", False, reviewer_keys=both)
        for n, (name, k) in enumerate({"one person, two roles": ("adjudicator", "Synthetic Adjudicator"), "replicator reviews own work": ("replicator", "Synthetic Replicator")}.items()): D, R = s.run_(d, g, F.review(s.t / f"w{n}", sid, lambda r, x: x.update(name=k[1], public_key=F.PUB[k[0]].hex(), _signer=k[0]) if r == EV else None)); s.assertEqual(R["Q01"], "FAIL", name); s.assertNotEqual(D["state"], "QUALIFIED")
class Damage(Base):
    def test_random_damage(s):
        """200 packages with one changed, removed or added byte: always noticed, never a crash"""
        d = F.build(s.t / "s"); reg = safe.load_json(F.registry(s.t / "r.json")); r = random.Random(11); fs = sorted(p for p in d.rglob("*") if p.is_file())
        for _ in range(200):
            p = r.choice(fs); b = p.read_bytes(); i = r.randrange(len(b)); how = r.randrange(3); p.write_bytes(b[:i] + (bytes([b[i] ^ 1 << r.randrange(8)]) if how == 0 else b"" if how == 1 else bytes([r.randrange(256)]) + b[i:i + 1]) + b[i + 1:]); c = checks.Case(d, reg); c.put("A01", "PASS", ""); checks.intake(c); checks.evidence(c)
            if p.name == "ATTESTATION.json.sig" and c.res["E04"]["result"] == "PASS": s.assertEqual(p.read_bytes().split(), b.split())          # only white space differs
            else: s.assertTrue(any(x["result"] in ("FAIL", "INCOMPLETE") for x in c.res.values()), (p.name, i, how))
            p.write_bytes(b)
    def test_rubbish(s):
        s.reg = F.registry(s.t / "r.json"); (s.t / "e").mkdir(); (s.t / "f").write_bytes(b""); (s.t / "l").symlink_to(s.t / "e")
        for n in "efl": s.assertIn(s.run_(s.t / n)[0]["state"], ("INCOMPLETE", "REJECTED"))
        for x in ({}, [], None, 1, "x", {"a": {"b": []}}, {"study": STUDY, "lines": [{"line": "0", "seed": True}]}):
            d = s.t / f"q{s.k}"; d.mkdir(); [(d / n).write_text(json.dumps(x)) for n in FILES]; s.assertIn(s.run_(d)[0]["state"], ("INCOMPLETE", "REJECTED"))
    def test_kit_only_package(s):
        """a package made with the kit alone, without the files this standard adds: INCOMPLETE with a list, no crash"""
        d = F.build(s.t / "s"); s.reg = F.registry(s.t / "r.json"); [(d / n).unlink() for n in ("plan.json", "environment.json", "run.jsonl", "chain.jsonl", "analysis.json")]; F.attest(d); D, R = s.run_(d); s.assertEqual((D["state"], R["A02"], R["S02"], R["E04"]), ("INCOMPLETE", "INCOMPLETE", "PASS", "PASS"))
class Whole(Base):
    def test_same_input_same_bytes(s):
        d, _, _ = s.one(); s.run_(d); a, b = (sorted((p.relative_to(s.t / f"o{i}").as_posix(), p.read_bytes()) for p in (s.t / f"o{i}").rglob("*") if p.is_file()) for i in (1, 2)); s.assertEqual(a, b); s.assertGreater(len(a), 7)
    def test_incomplete_package_gives_the_same_bytes_too(s):
        d = F.build(s.t / "s"); s.reg = F.registry(s.t / "r.json"); [(d / n).unlink() for n in ("results.csv", "run.jsonl", "plan.json")]; s.run_(d); s.run_(d); a, b = (sorted((p.relative_to(s.t / f"o{i}").as_posix(), p.read_bytes()) for p in (s.t / f"o{i}").rglob("*") if p.is_file()) for i in (1, 2)); s.assertEqual(a, b)
        import tempfile as t; s.assertFalse([n for n, x in a if not n.startswith("original/") and t.gettempdir().encode() in x])
    def test_known_identifier(s):
        """fixed on 30 December 2026: another Python or C library must give the same package and the same report"""
        d, D, _ = s.one(); s.assertEqual((D["submission_id"], safe.sha_file(s.t / "o1/statistics.json")), KNOWN)
    def test_folder_zip_and_order_give_the_same_id(s): import attacks; d, D, _ = s.one(); s.assertEqual(s.run_(attacks.as_zip(d))[0]["submission_id"], D["submission_id"])
    def test_the_submission_is_not_touched(s): d = F.build(s.t / "s"); a = pipeline.tree(d); s.reg = F.registry(s.t / "r.json"); s.run_(d); s.assertEqual(pipeline.tree(d), a); s.assertEqual(pipeline.tree(s.t / "o1/original"), a)
    def test_submitted_code_is_never_started(s): d = F.build(s.t / "s", program=f"open({str(s.t / 'started')!r}, 'w')\n"); s.reg = F.registry(s.t / "r.json"); s.run_(d); s.assertFalse((s.t / "started").exists())
    def test_an_error_in_a_check_blocks(s):
        d, _, _ = s.one(synthetic=False); old = checks.statistics; checks.statistics = lambda c: 1 / 0
        try: D, R = s.run_(d)
        finally: checks.statistics = old
        s.assertEqual((D["state"], R["S04"]), ("INCOMPLETE", "INCOMPLETE"))
    def test_real_registry_and_offline(s):
        d = F.build(s.t / "s"); r = subprocess.run((["unshare", "-rn"] if subprocess.run(["unshare", "-rn", "true"], capture_output=True).returncode == 0 else []) + [sys.executable, "-I", "-B", str(F.HERE / "qualify.py"), "check", str(d), "--out", str(s.t / "o")], capture_output=True, text=True, cwd=s.t, env={}); s.assertEqual(r.returncode, 3, r.stdout + r.stderr); s.assertIn("UNDER_REVIEW (demonstration)", r.stdout)
    def test_command_line(s):
        def go(*a):
            with contextlib.redirect_stdout(io.StringIO()) as o: return qualify.main(list(a)), o.getvalue()
        d = F.build(s.t / "s"); s.assertEqual(go()[0], 2); s.assertEqual(go("check", "nowhere", "--out", str(s.t / "x"))[0], 2); s.assertEqual(go("check", str(d), "--out", str(s.t))[0], 2); s.assertEqual(go("record", str(d), "x", "yesterday")[0], 2); s.assertEqual(go("program-digest", str(d))[1].strip(), checks.program_digest(d)); s.assertEqual(go("compare", str(d / "results.csv"), str(d / "results.csv"))[0], 0)
class Execute(Base):
    def test_needs_permission(s): s.assertRaises(PermissionError, execute.run, ["true"], s.t, "CE-1", None); s.assertRaises(PermissionError, execute.run, ["true"], s.t, "CE-1", "EXECUTE CE-2")
    def test_not_as_root(s):
        if os.geteuid() == 0: s.assertRaises(PermissionError, execute.run, ["true"], s.t, "CE-1", "EXECUTE CE-1")
        else: s.assertEqual(execute.run(["true"], s.t, "CE-1", "EXECUTE CE-1")["exit"], 0)
    def test_limits(s):
        """as an ordinary user: empty environment, time and file size limits"""
        os.chmod(s.t, 0o777); code = f"import sys; sys.path.insert(0, {str(F.HERE)!r}); from classe import execute as e; r = lambda c, **k: e.run([sys.executable, '-c', c], {str(s.t)!r}, 'I', 'EXECUTE I', **k); print(r('import os; print(sorted(os.environ))')['stdout'].strip()); print(r('while True: pass', cpu=1)['exit'] != 0); print(r('open(\"big\", \"wb\").write(bytes(9999999))', size=1000)['exit'] != 0)"
        with tempfile.TemporaryDirectory() as t:
            import shutil; os.chmod(t, 0o755); shutil.copytree(F.HERE / "classe", Path(t) / "classe"); code = code.replace(str(F.HERE), t); pre = ["setpriv", "--reuid=65534", "--regid=65534", "--clear-groups"] if os.geteuid() == 0 else []
            r = subprocess.run(pre + [sys.executable, "-B", "-c", code], capture_output=True, text=True, env={"SECRET": "x", "PATH": "/usr/bin:/bin"}, cwd="/"); L = r.stdout.split("\n"); s.assertNotIn("SECRET", L[0], r.stderr); s.assertEqual(L[1:3], ["True", "True"], r.stderr)
    def test_compare(s):
        R = F.rows(3); F.write_rows(s.t, R); a = s.t / "a.csv"; (s.t / "results.csv").rename(a); F.write_rows(s.t, R[:40]); s.assertEqual(execute.compare(a, s.t / "results.csv")["result"], "PASS"); F.write_rows(s.t, R[:5]); s.assertEqual(execute.compare(a, s.t / "results.csv")["result"], "INCOMPLETE"); F.write_rows(s.t, [[*r[:4], "1.5"] for r in R[:40]]); s.assertEqual(execute.compare(a, s.t / "results.csv")["result"], "FAIL")
class Ancestry(unittest.TestCase):
    def test_foreign_code_is_not_accused(s):
        fs = sorted(Path(json.__file__).parents[1].glob("*.py")); bad = [p.name for p in fs if max(checks.ancestry([p]), key=lambda x: x[1])[1] >= ANCESTRY_LIMIT]; s.assertGreater(len(fs), 100); s.assertEqual(bad, [])
if __name__ == "__main__": unittest.main()
