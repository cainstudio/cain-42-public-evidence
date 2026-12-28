"""python3 -B status/test_build.py      Each case damages a copy; the check must notice."""
import json, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]


class Damage(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(); self.addCleanup(self.t.cleanup); self.r = Path(self.t.name) / "r"
        shutil.copytree(ROOT, self.r, ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def run_it(self, *a): return subprocess.run([sys.executable, "-I", str(self.r / "status/build.py"), *a], capture_output=True, text=True)

    def claim(self, words, **change):
        p = self.r / "status/claims.json"; d = json.loads(p.read_text()); d["claims"][0].update(change); p.write_text(json.dumps(d)); self.run_it()
        out = self.run_it("--check"); self.assertEqual(out.returncode, 1, out.stdout); self.assertIn(words, out.stdout)

    def test_as_published(self): self.assertEqual(self.run_it("--check").returncode, 0, self.run_it("--check").stdout)
    def test_page_edited_by_hand(self):
        p = self.r / "SUPERORGANISM_STATUS.md"; p.write_text(p.read_text().replace("NOT ESTABLISHED", "ESTABLISHED", 1)); self.assertIn("not what the data", self.run_it("--check").stdout)
    def test_independent_without_report(self): self.claim("without a report from outside", level="INDEPENDENTLY REPLICATED")
    def test_unknown_word(self): self.claim("unknown outcome", outcome="PROVEN")
    def test_supported_without_check(self): self.claim("without a test", check=[])
    def test_supported_plan(self): self.claim("without a test", level="PROPOSED")
    def test_missing_evidence(self): self.claim("evidence file missing", evidence="nowhere.md")
    def test_dead_link(self):
        p = self.r / "README.md"; p.write_text(p.read_text() + "\n[x](nowhere/)\n"); self.assertIn("leads nowhere", self.run_it("--check").stdout)
    def test_dead_heading(self):
        p = self.r / "README.md"; p.write_text(p.read_text() + "\n[x](REGISTRY.md#no-such-part)\n"); self.assertIn("no such heading", self.run_it("--check").stdout)


if __name__ == "__main__": unittest.main()
