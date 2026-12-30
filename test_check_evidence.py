"""python3 -m unittest test_check_evidence      Honest packages pass; every way of cheating tried here must be refused for the right reason."""
import json, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
import check_evidence as C
XP = {"id": "x-1", "category": "first_order", "question": "q", "outcome": "NOT_SHOWN", "result": "r", "file": "rows.csv", "exploratory": False}
GOOD = {"id": "test-package-1", "initiative": "T", "title": "t", "category": "first_order", "date": "2026-12-28", "question": "q", "result": "r", "status": "REPRODUCIBLE",
        "source_revision": None, "raw_results": ["rows.csv"], "reproduce": ["python3 run.py"], "claims": [{"claim": "gain", "file": "README.md", "contains": "+0.5"}],
        "negative_findings": ["none observed"], "limitations": ["small"], "related": [], "outside_checks": [], "exploratory": False, "experiments": [XP]}
class T(unittest.TestCase):
    def setUp(s): s.root = Path(tempfile.mkdtemp()); s.p = s.make("a")
    def tearDown(s): shutil.rmtree(s.root)
    def make(s, name, rows="x,1\n", **change):
        p = s.root / name; p.mkdir(); (p / "rows.csv").write_text(rows); (p / "run.py").write_text("print(1)\n"); (p / "README.md").write_text("gain +0.5\n")
        (p / "evidence.json").write_text(json.dumps({**GOOD, **change})); C.seal(p); return p
    def edit(s, seal=True, **change):
        (s.p / "evidence.json").write_text(json.dumps({**GOOD, **change}))
        if seal: C.seal(s.p)
    def refused(s, words): E, bad = C.check_all(s.root); found = [x for b in bad.values() for x in b]; s.assertTrue(any(words in x for x in found), (words, found))
    def test_honest(s): s.assertEqual(C.check_all(s.root)[1], {"a": []})
    def test_changed_result(s): (s.p / "rows.csv").write_text("x,9\n"); s.refused("changed: rows.csv")
    def test_forged_list(s): f = s.p / "SHA256SUMS"; f.write_text(f.read_text().replace(C.sha(s.p / "rows.csv"), "0" * 64)); s.refused("changed: rows.csv")
    def test_file_not_listed(s): (s.p / "more.txt").write_text("x"); s.refused("not in the list")
    def test_file_removed(s): (s.p / "rows.csv").unlink(); s.refused("listed but missing"); s.refused("raw result missing")
    def test_removed_and_sealed_again(s): (s.p / "rows.csv").unlink(); C.seal(s.p); s.refused("raw result missing")
    def test_empty_result(s): (s.p / "rows.csv").write_text(""); C.seal(s.p); s.refused("raw result empty")
    def test_no_list(s): (s.p / "SHA256SUMS").unlink(); s.refused("SHA256SUMS: missing")
    def test_list_leads_outside(s): (s.root / "x").write_text("x"); f = s.p / "SHA256SUMS"; f.write_text(f.read_text() + f"{C.sha(s.root / 'x')}  ../x\n"); s.refused("outside")
    def test_link(s): (s.p / "l").symlink_to(s.p / "rows.csv"); s.refused("link instead of file")
    def test_claim_without_file(s): s.edit(claims=[{"claim": "c", "file": "gone.md", "contains": "x"}]); s.refused("claim points to a missing file")
    def test_claim_text_not_there(s): s.edit(claims=[{"claim": "c", "file": "README.md", "contains": "+0.9"}]); s.refused("claim not found")
    def test_claim_without_text(s): s.edit(claims=[{"claim": "c", "file": "README.md", "contains": " "}]); s.refused("claim not found")
    def test_status_too_high(s): s.edit(status="INDEPENDENTLY_VERIFIED"); s.refused("without an outside report")
    def test_own_check_called_outside(s): s.edit(status="INDEPENDENTLY_VERIFIED", outside_checks=[{"by": "us", "kind": "review", "report": "README.md", "same_project": True}]); s.refused("without an outside report")
    def test_review_called_replication(s): s.edit(status="EXTERNALLY_REPLICATED", outside_checks=[{"by": "x", "kind": "review", "report": "README.md", "same_project": False}]); s.refused("without an outside replication")
    def test_invitation_is_no_replication(s): s.edit(status="EXTERNALLY_REPLICATED", outside_checks=[{"by": "x", "kind": "replication", "report": "invited.md", "same_project": False}]); s.refused("without an outside replication")
    def test_no_commands(s): s.edit(reproduce=[]); s.refused("needs commands")
    def test_command_names_nothing(s): s.edit(reproduce=["python3 -I gone.py"]); s.refused("missing program")
    def test_no_limits(s): s.edit(limitations=[]); s.refused("no limitations")
    def test_failures_left_out(s): s.edit(negative_findings=[]); s.refused("negative findings")
    def test_field_missing(s): e = dict(GOOD); del e["negative_findings"]; (s.p / "evidence.json").write_text(json.dumps(e)); s.refused("fields differ")
    def test_unknown_status(s): s.edit(status="PROVEN"); s.refused("unknown status")
    def test_unknown_commit(s): s.edit(source_revision={"repository": "x", "commit": "0" * 40, "public": True, "local": True}); s.refused("unknown commit")
    def test_same_results_twice(s): s.make("b", id="test-package-2"); s.refused("same raw results")
    def test_same_id_twice(s): s.make("b", rows="y\n"); s.refused("id used twice")
    def test_related_unknown(s): s.edit(related=["nothing-here"]); s.refused("related package unknown")
    def test_key_inside(s): (s.p / "k.txt").write_text("gh" + "p_" + "a" * 36); C.seal(s.p); s.refused("key, private path")
    def test_experiment_without_raw_data(s): s.edit(experiments=[{**XP, "file": "README.md"}]); s.refused("experiment without its raw result")
    def test_experiment_twice(s): s.edit(experiments=[XP, XP]); s.refused("every id once")
    def test_experiment_in_two_packages(s): s.make("b", rows="y\n", id="test-package-2"); s.refused("experiment id used twice")
    def test_unknown_outcome(s): s.edit(experiments=[{**XP, "outcome": "PROVEN"}]); s.refused("malformed experiment")
    def test_registry_is_written(s): E, bad = C.check_all(s.root); C.write(s.root, E); s.assertEqual(json.loads((s.root / "REGISTRY.json").read_text())["packages"][0]["id"], "test-package-1")
    def test_empty_root(s): shutil.rmtree(s.p); s.assertEqual(C.check_all(s.root)[1], {})
    def test_known_limit_invented_but_consistent(s): (s.p / "rows.csv").write_text("invented,1\n"); C.seal(s.p); s.assertEqual(C.check_all(s.root)[1], {"a": []})   # not found: only a repeat can find it
    # --- added after planted bugs went unnoticed: exact messages, honest packages at the edge, the program as it is called
    def exactly(s, *words): s.assertEqual(sorted(x for b in C.check_all(s.root)[1].values() for x in b), sorted(words))
    def call(s, *a): return subprocess.run([sys.executable, C.__file__, *map(str, a)], capture_output=True, text=True)
    OUT = {"by": "x", "kind": "review", "report": "README.md", "same_project": False}
    def test_unknown_category(s): s.edit(category="magic"); s.exactly("unknown category")
    def test_malformed_id(s): s.edit(id="A b"); s.exactly("malformed id")
    def test_malformed_date(s): s.edit(date="28 Dec"); s.exactly("malformed date")
    def test_empty_words(s):
        for k in ("question", "result", "title"): s.edit(**{k: " "}); s.exactly(f"empty: {k}")
    def test_not_an_object(s): (s.p / "evidence.json").write_text("[]"); C.seal(s.p); s.exactly("evidence.json: fields differ: not an object")
    def test_listed_twice(s): f = s.p / "SHA256SUMS"; l = f.read_text().splitlines()[0]; f.write_text(f.read_text() + l + "\n"); s.exactly(f"listed twice: {l.split('  ')[1]}")
    def test_status_needs_raw_results(s): s.edit(raw_results=[], experiments=[{**XP, "file": "rows.csv"}]); s.refused("status needs raw results"); s.edit(status="IMPLEMENTED", raw_results=[], reproduce=[]); s.exactly("experiment without its raw result: x-1")
    def test_locally_tested_needs_commands(s): s.edit(status="LOCALLY_TESTED", reproduce=[]); s.exactly("status needs commands to repeat"); s.edit(status="LOCALLY_TESTED"); s.exactly(); s.edit(status="IMPLEMENTED", reproduce=[]); s.exactly()
    def test_malformed_claims(s):
        for c in (["text"], [{"claim": "c", "file": "README.md"}], [{"claim": "c", "file": "README.md", "contains": "+0.5", "more": 1}]): s.edit(claims=c); s.exactly("malformed claim")
    def test_no_experiment(s): s.edit(experiments=[]); s.exactly("experiments: at least one, every id once")
    def test_malformed_experiments(s):
        for x, n in (("text", "text"), ({**XP, "more": 1}, "x-1"), ({**XP, "category": "magic"}, "x-1"), ({**XP, "result": " "}, "x-1")): s.edit(experiments=[{**XP, "id": "x-0"}, x]); s.refused(f"malformed experiment: {n}")
    def test_malformed_experiment_does_not_stop_the_others(s):
        s.make("b", rows="y\n", id="test-package-2", experiments=[{**XP, "id": "x-2"}])
        for x, n in (("text", "text"), ({"question": "q"}, "None")): s.edit(experiments=[x]); E, bad = C.check_all(s.root); s.assertIn(f"malformed experiment: {n}", bad["a"]); s.assertEqual(bad["b"], [])
    def test_malformed_outside_check(s):
        for x in ("text", {**s.OUT, "by": " "}, {**s.OUT, "report": "gone.md"}, {**s.OUT, "same_project": True}, {**s.OUT, "report": 3}): s.edit(outside_checks=[x]); s.exactly("an outside check needs: by, kind, report (a file here), same_project false")
    def test_honest_outside_checks(s): s.edit(status="INDEPENDENTLY_VERIFIED", outside_checks=[s.OUT]); s.exactly(); s.edit(status="EXTERNALLY_REPLICATED", outside_checks=[{**s.OUT, "kind": "replication"}]); s.exactly()
    def test_same_package_id_alone(s): s.make("b", rows="y\n", experiments=[{**XP, "id": "x-2"}]); s.exactly("id used twice: test-package-1")
    def test_two_honest_packages(s): s.make("b", rows="y\n", id="test-package-2", related=["test-package-1"], experiments=[{**XP, "id": "x-2"}]); s.exactly()
    def test_commits(s):
        g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@localhost", "-C", str(s.root), *a], check=True, capture_output=True, text=True).stdout.strip(); g("init", "-q"); g("add", "."); g("commit", "-qm", "x"); h = g("rev-parse", "HEAD"); R = {"repository": "x", "commit": h, "public": True, "local": True}
        s.edit(source_revision=R); s.exactly(); s.edit(source_revision={**R, "commit": "0" * 40}); s.exactly("unknown commit: " + "0" * 40)
        for k in ("public", "local"): s.edit(source_revision={**R, "commit": "0" * 40, k: False}); s.exactly()       # KNOWN LIMIT: a commit elsewhere is not looked up
        s.edit(source_revision={**R, "commit": ""}); s.exactly()
    def test_program_one_level_up(s): (s.root / "up.py").write_text("print(1)\n"); s.edit(reproduce=["python3 -I up.py", "make"]); s.exactly()
    def test_absolute_path_and_link_are_no_file(s):
        s.assertFalse(C.inside(s.p, str((s.p / "rows.csv").resolve()))); (s.p / "l").symlink_to("rows.csv"); s.assertFalse(C.inside(s.p, "l")); s.assertFalse(C.inside(s.p, 3)); (s.p / "3").write_text("x"); s.assertFalse(C.inside(s.p, 3))
    def test_folder_with_list_inside(s): (s.p / "sub").mkdir(); (s.p / "sub" / "SHA256SUMS").write_text("x"); s.exactly("not in the list: sub/SHA256SUMS"); (s.p / "__pycache__").mkdir(); (s.p / "__pycache__" / "a.pyc").write_text("x"); C.seal(s.p); s.exactly()
    def test_link_to_folder_or_nothing(s): (s.p / "l").symlink_to("nowhere"); s.exactly("link instead of file: l")
    def test_called(s):
        r = s.call(s.root); s.assertEqual((r.returncode, r.stdout), (0, "OK   a\n1 packages, 0 refused\n")); s.assertFalse((s.root / "REGISTRY.json").exists())
        r = s.call(s.root, "--write"); s.assertEqual(r.returncode, 0); s.assertTrue((s.root / "REGISTRY.json").exists()); (s.root / "REGISTRY.json").unlink()
        (s.p / "more.txt").write_text("x"); r = s.call(s.root, "--write"); s.assertEqual(r.returncode, 1); s.assertIn("FAIL a", r.stdout); s.assertFalse((s.root / "REGISTRY.json").exists())
        s.assertEqual(s.call("--seal", s.p).returncode, 0); s.assertEqual(s.call(s.root).returncode, 0); shutil.rmtree(s.p); r = s.call(s.root, "--write"); s.assertEqual(r.returncode, 1); s.assertFalse((s.root / "REGISTRY.json").exists())
    def test_registry_counts(s):
        s.make("b", rows="y\n", id="test-package-2", title="Größe", status="EXTERNALLY_REPLICATED", category="negative", outside_checks=[{**s.OUT, "kind": "replication"}, s.OUT], experiments=[{**XP, "id": "x-2", "outcome": "SUPPORTED"}, {**XP, "id": "x-3"}])
        E, bad = C.check_all(s.root); C.write(s.root, E); j, m = (s.root / "REGISTRY.json").read_text(), (s.root / "REGISTRY.md").read_text(); s.assertEqual({p["id"]: p["outside_replications"] for p in json.loads(j)["packages"]}, {"test-package-1": 0, "test-package-2": 1}); s.assertIn("Größe", j)
        for w in ("| NOT SHOWN | 2 |", "| SUPPORTED | 1 |", "| REPRODUCIBLE | 1 |", "| EXTERNALLY REPLICATED | 1 |" if "| EXTERNALLY REPLICATED | 1 |" in m else "| EXTERNALLY_REPLICATED | 1 |", "| negative | 1 |", "Outside replications: **1**"): s.assertIn(w, m)
    def test_list_with_the_right_words_is_no_record(s):
        (s.p / "evidence.json").write_text(json.dumps(list(GOOD))); C.seal(s.p); s.exactly("evidence.json: fields differ: not an object")
        s.edit(claims=[["claim", "file", "contains"]]); s.exactly("malformed claim"); s.edit(experiments=[{**XP}, list(XP)]); s.refused("malformed experiment: ['id'"); s.edit(experiments=["idea"]); s.refused("malformed experiment: idea")
    def test_python_cache_is_ignored(s): (s.p / "__pycache__").mkdir(); (s.p / "__pycache__" / "a.pyc").write_text("x"); s.exactly()
    def test_registry_order_and_uneven_counts(s):
        for k, (d, kind) in enumerate((("2026-12-30", "review"), ("2026-12-29", "review"))): s.make(f"c{k}", rows=f"{k}\n", id=f"test-package-{k+5}", date=d, status="INDEPENDENTLY_VERIFIED", outside_checks=[{**s.OUT, "kind": kind}], experiments=[{**XP, "id": f"y-{k}"}])
        E, bad = C.check_all(s.root); s.exactly(); C.write(s.root, E); p = json.loads((s.root / "REGISTRY.json").read_text())["packages"]; s.assertEqual([x["date"] for x in p], ["2026-12-30", "2026-12-29", "2026-12-28"]); s.assertEqual([x["outside_replications"] for x in p], [0, 0, 0])
        m = (s.root / "REGISTRY.md").read_text(); s.assertRegex(m, r"\| INDEPENDENTLY.VERIFIED \| 2 \|"); s.assertIn("| REPRODUCIBLE | 1 |", m); s.assertIn("| first_order | 3 |", m)
    # --- a value of the wrong kind anywhere: the package is refused by name, the honest one beside it still passes, nothing crashes
    WRONG = (None, 3, True, "", [], {}, [None], [[]], [{}], {"id": 1}, 1.5)
    def beside(s, **change): s.edit(**change); E, bad = C.check_all(s.root); s.assertEqual(bad["b"], [], change); return bad["a"]
    def test_wrong_kind_in_every_field(s):
        s.make("b", rows="y\n", id="test-package-2", experiments=[{**XP, "id": "x-2"}]); fine = [("source_revision", None), ("source_revision", {}), ("source_revision", {"id": 1}), ("claims", []), ("related", []), ("outside_checks", []), ("exploratory", True)]
        for k in GOOD:
            for v in s.WRONG: s.assertEqual(s.beside(**{k: v}) == [], any(k == a and v == b and type(v) is type(b) for a, b in fine), (k, v))
    def test_wrong_kind_inside_the_lists(s):
        s.make("b", rows="y\n", id="test-package-2", experiments=[{**XP, "id": "x-2"}])
        for field, one in (("claims", GOOD["claims"][0]), ("experiments", XP), ("outside_checks", s.OUT)):
            for k in one:
                for v in s.WRONG:
                    if (k, v) == ("exploratory", True): s.beside(**{field: [{**one, k: v}]}); continue      # free words: only no crash
                    s.assertTrue(s.beside(**{field: [{**one, k: v}]}), (field, k, v))
        s.beside(source_revision={"commit": 3}); s.exactly("must be null or a record with a commit: source_revision")
    # --- found by a second look: ways to stop the checker, and names that nobody can see
    def test_odd_characters_and_depth_never_stop_the_check(s):
        s.make("b", rows="y\n", id="test-package-2", experiments=[{**XP, "id": "x-2"}]); claim = GOOD["claims"][0]
        for bad in ("a\0b", "a\ud800b"):
            for change in (dict(claims=[{**claim, "file": bad}]), dict(raw_results=[bad]), dict(outside_checks=[{**s.OUT, "report": bad}]), dict(source_revision={"commit": bad, "public": True, "local": True})): s.assertEqual(len(s.beside(**change)), 1, change); s.assertIn("cannot be checked: ", s.beside(**change)[0])
        s.assertEqual(s.beside(title="Good \ud800"), ["cannot be checked: UnicodeEncodeError"])
        (s.p / "evidence.json").write_text("[" * 200000); C.seal(s.p); E, bad = C.check_all(s.root); s.assertEqual((bad["b"], len(bad["a"])), ([], 1))
    def test_invisible_is_no_text(s):
        for no in ("\u200b", " \u2060 ", "...", ""):
            for k in ("title", "question", "result", "initiative"): s.edit(**{k: no}); s.exactly(f"empty: {k}")
            for k in ("by", "kind"): s.edit(outside_checks=[{**s.OUT, k: no}]); s.exactly("an outside check needs: by, kind, report (a file here), same_project false")
            for k in ("question", "result"): s.edit(experiments=[{**XP, k: no}]); s.exactly("malformed experiment: " + XP["id"])
            s.edit(claims=[{**GOOD["claims"][0], "claim": no}]); s.exactly("malformed claim"); s.edit(limitations=[no]); s.exactly("must be a list of texts: limitations")
    # --- found by a third look: forged rows in the registry, and letters that show nothing
    def test_text_cannot_forge_or_hide_a_row(s):
        for no in ("fine |\n| [Fake](x) | 2026-12-30 | first order | EXTERNALLY REPLICATED | invented", "a | b", "a\n# Heading", "a\u202eb", "a\u200bb", "a\u2028b", "a\u2029b", "a\ue000b", "a\u0378b"):
            for k in ("title", "question", "result", "initiative"): s.edit(**{k: no}); s.exactly(f"characters that could forge or hide a line of the registry: {k}")
            for k in ("question", "result"): s.edit(experiments=[{**XP, k: no}]); s.exactly("malformed experiment: " + XP["id"])
            s.edit(experiments=[{**XP, "id": no}]); s.exactly(f"malformed experiment: {no}")
    def test_letters_that_show_nothing_are_no_text(s):
        for no in "\u3164\u115f\u1160\uffa0\U00013441\U00013442":
            s.edit(title=no); s.exactly("empty: title")
            for k in ("by", "kind"): s.edit(outside_checks=[{**s.OUT, k: no}]); s.exactly("an outside check needs: by, kind, report (a file here), same_project false")
if __name__ == "__main__": unittest.main()
