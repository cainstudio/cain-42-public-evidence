"""Attacks on the generation history. Every one must be found, even when the attacker writes SHA256SUMS again.   python3 -B test_verify_generations.py"""
import csv, hashlib, json, shutil, tempfile, unittest
from pathlib import Path
import verify_generations as V
HERE = Path(__file__).resolve().parent

class Attacks(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory(); self.r = Path(self.d.name) / "p"; shutil.copytree(HERE, self.r, ignore=shutil.ignore_patterns("__pycache__"))
    def tearDown(self): self.d.cleanup()
    def seal(self): (self.r / "SHA256SUMS").write_text("".join(f"{V.sha(p.read_bytes())}  {p.relative_to(self.r).as_posix()}\n" for p in sorted(self.r.rglob("*")) if p.is_file() and p.name != "SHA256SUMS"))
    def rows(self, change, name="generations"):
        p = self.r / f"data/{name}.csv"; rows = V.table(p); rows = change(rows) or rows
        with p.open("w", newline="") as f: w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(rows)
        self.seal()
    def lines(self, change, name="stage13_ledger.jsonl"):
        p = self.r / "data" / name; l = p.read_text().splitlines(); l = change(l) or l; p.write_text("\n".join(l) + "\n"); self.seal()
    def found(self, text): bad = V.check(self.r, measure=False)["problems"]; self.assertTrue(any(text in b for b in bad), bad[:3])
    def test_untouched_package_passes(self): self.assertEqual(V.check(self.r, measure=False)["problems"], [])
    def test_changed_file(self): (self.r / "data/generations.csv").open("a").write("x\n"); self.found("file changed")
    def test_damaged_table_with_correct_checksums(self): (self.r / "data/generations.csv").open("a").write("x\n"); self.seal(); self.found("cannot be read")
    def test_wrong_checksum(self): p = self.r / "SHA256SUMS"; p.write_text("0" * 64 + p.read_text()[64:]); self.found("file changed")
    def test_cut_list_of_checksums(self): p = self.r / "SHA256SUMS"; p.write_text("\n".join(p.read_text().splitlines()[:-1]) + "\n"); self.found("not listed")
    def test_missing_generation(self): self.rows(lambda r: [x for x in r if not (x["campaign"] == "stage13" and x["arm"] == "B13_FULL" and x["lineage"] == "3" and x["generation"] == "4")]); self.found("generations missing")
    def test_missing_lineage(self): self.rows(lambda r: [x for x in r if not (x["arm"] == "S11" and x["lineage"] == "7")]); self.found("lineages missing")
    def test_missing_control_arm(self): self.rows(lambda r: [x for x in r if x["arm"] != "RAND"]); self.found("an arm is missing")
    def test_generation_listed_twice(self): self.rows(lambda r: r + [dict(r[5])]); self.found("listed twice")
    def test_same_record_for_two_generations(self):
        def f(r): r[9]["record_sha256"] = r[1]["record_sha256"]
        self.rows(f); self.found("one record used for two")
    def test_wrong_parent(self):
        def f(r): r[3]["previous_sha256"] = r[0]["record_sha256"]
        self.rows(f); self.found("link broken")
    def test_forged_lineage_with_correct_links(self):
        def f(r):
            v = [x for x in r if x["campaign"] == "stage13" and x["arm"] == "B13_FULL" and x["lineage"] == "0"]
            for i, x in enumerate(v):
                x["record_sha256"] = hashlib.sha256(b"forged%d" % i).hexdigest()
                if i: x["previous_sha256"] = v[i - 1]["record_sha256"]
        self.rows(f); self.found("not in the ledger")
    def test_added_generation(self):
        def f(r): x = dict(r[7]); x.update(generation="8", previous_sha256=x["record_sha256"], record_sha256="a" * 64); r.insert(8, x)
        self.rows(f); self.found("generations missing")
    def test_adoption_hidden(self):
        def f(r): next(x for x in r if x["campaign"] == "stage13" and x["adopted"] == "yes" and x["generation"] != "0")["adopted"] = "no"
        self.rows(f); self.found("without an adoption")
    def test_ledger_entry_changed(self): self.lines(lambda l: l[:50] + [l[50].replace('"oracle_runs": 1824', '"oracle_runs": 1')] + l[51:]); self.found("ledger broken")
    def test_ledger_cut_at_the_end(self): self.lines(lambda l: l[:-1]); self.found("without its closing entry")
    def test_ledger_entry_repeated(self): self.lines(lambda l: l[:60] + [l[59]] + l[60:]); self.found("ledger broken")
    def relink(self, l):
        out = []; prev = json.loads(l[0])["prev_hash"]
        for i, x in enumerate(l): b = {k: v for k, v in json.loads(x).items() if k != "hash"}; b.update(seq=i, prev_hash=prev); prev = V.sha(V.canon(b)); out.append(json.dumps({**b, "hash": prev}, sort_keys=True))
        return out
    def test_receipt_replayed_in_a_ledger_linked_again(self): self.lines(lambda l: self.relink(l[:60] + [l[59]] + l[60:])); self.found("committed twice")
    def test_record_replayed_under_another_name(self):
        def f(l): x = json.loads(l[59]); x["detail"]["slot"] = "phase_a|S12|rep99|G0"; return self.relink(l[:60] + [json.dumps(x)] + l[60:])
        self.lines(f); self.found("record used twice")
    def test_grant_changed(self): p = self.r / "data/stage13_grant.json"; g = json.loads(p.read_text()); g["max_generations"] = 9999; p.write_text(json.dumps(g)); self.seal(); self.found("signature of the grant")
    def test_grant_signed_by_nobody(self): p = self.r / "data/stage13_grant.json"; g = json.loads(p.read_text()); g["signature"] = "00" * 64; p.write_text(json.dumps(g)); self.seal(); self.found("signature of the grant")
    def test_main_line_parent(self):
        def f(r): r[6]["parent"] = "3"
        self.rows(f, "main_line"); self.found("main line broken")
    def test_known_limit_consistent_new_score_is_not_found(self):
        """Not a success: whoever changes a held-out score and all checksums is found only by comparing with the published commit."""
        def f(r): r[-1]["T_orig"] = "0.99"
        self.rows(f, "held_out_scores"); self.assertEqual(V.check(self.r, measure=False)["problems"], [])

if __name__ == "__main__": unittest.main()
