"""python3 -m unittest test_check_evidence      Honest packages pass; every way of cheating tried here must be refused for the right reason."""
import json, shutil, tempfile, unittest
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
if __name__ == "__main__": unittest.main()
