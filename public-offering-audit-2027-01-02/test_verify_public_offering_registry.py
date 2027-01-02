import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parent
REGISTRY = "PUBLIC_OFFERING_REGISTRY.json"
ROUTES = "MCPGATE_ROUTE_AND_RATE_RECONCILIATION.json"
MANIFEST = "SHA256SUMS"


class RegistryMutationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "deposit"
        shutil.copytree(ROOT, self.root)

    def run_verifier(self, *args):
        return subprocess.run([sys.executable, "-IB", str(ROOT / "verify_public_offering_registry.py"),
                               "--root", str(self.root), *args], capture_output=True, text=True, check=False)

    def assert_rejected(self, reason, *args):
        result = self.run_verifier(*args)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertEqual(result.stderr.strip(), f"FAIL: {reason}")

    def mutate(self, filename, operation):
        path = self.root / filename
        data = json.loads(path.read_bytes())
        operation(data)
        path.write_text(json.dumps(data) + "\n")
        manifest = self.root / MANIFEST
        checksum = hashlib.sha256(path.read_bytes()).hexdigest()
        manifest.write_text("\n".join(
            f"{checksum}  {filename}" if line.split("  ", 1)[1] == filename else line
            for line in manifest.read_text().splitlines()) + "\n")

    def mutate_record(self, rid, **fields):
        self.mutate(REGISTRY, lambda data: next(row for row in data["records"] if row["record_id"] == rid).update(fields))

    def test_unmodified_package_is_accepted(self):
        actual = self.run_verifier()
        self.assertEqual(actual.returncode, 0, actual.stderr)
        self.assertEqual(json.loads(actual.stdout)["status"], "PASS")

    def test_verified_without_evidence(self):
        self.mutate_record("cain-studio", evidence_references=[])
        self.assert_rejected("record lacks evidence")

    def test_duplicate_id(self):
        self.mutate(REGISTRY, lambda data: data["records"].append(data["records"][0]))
        self.assert_rejected("duplicate or invalid record ID")

    def test_invalid_classification(self):
        self.mutate_record("cain-studio", classification="PUBLIC_SOMETHING")
        self.assert_rejected("invalid classification")

    def test_missing_original_id(self):
        self.mutate_record("cain-studio", original_catalog_id=None)
        self.assert_rejected("missing original catalog ID")

    def test_altered_reference(self):
        data = json.loads((self.root / REGISTRY).read_bytes())
        unrelated = next(row["evidence_references"][0] for row in data["records"] if row["record_id"] == "clawx")
        self.mutate_record("cain-studio", evidence_references=[unrelated])
        self.assert_rejected("invalid or unrelated evidence reference")

    def test_invalid_status(self):
        self.mutate_record("cain-studio", verification_status="READY")
        self.assert_rejected("invalid verification status")

    def test_modified_manifest(self):
        path = self.root / MANIFEST
        original = path.read_bytes()
        expected = hashlib.sha256(original).hexdigest()
        path.write_bytes((b"1" if original[:1] == b"0" else b"0") + original[1:])
        self.assert_rejected("checksum mismatch")
        self.assert_rejected("detached manifest digest mismatch", "--expected-manifest", expected)

    def test_unresolved_silently_removed(self):
        def drop_unresolved(data):
            data["records"] = [row for row in data["records"] if row["record_id"] != "2027-c42-2027-01"]
            counts = data["counts"]
            counts["original_records"] -= 1
            counts["unresolved_original_verification"] -= 1
            counts["verification"]["PARTIALLY_VERIFIED"] -= 1
            counts["classification"]["UNVERIFIED"] -= 1
        self.mutate(REGISTRY, drop_unresolved)
        self.assert_rejected("original catalog lineage missing or changed")

    def test_false_commercial_claim(self):
        self.mutate_record("surface-agent-debugger", commercial_availability_status="VERIFIED_AVAILABLE")
        self.assert_rejected("false commercial availability claim: delivery not tested")

    def test_mismatched_source(self):
        self.mutate_record("cain-studio", source_url="https://cainstudio.online/other-page")
        self.assert_rejected("source URL does not match access evidence")

    def test_false_promotion_with_real_listing(self):
        self.mutate_record("2027-c42-2027-01", classification="VERIFIED_PUBLIC_PRODUCT",
                           verification_status="VERIFIED")
        self.assert_rejected("unsubstantiated verification promotion")

    def test_route_associated_with_existing_wrong_offering(self):
        self.mutate(ROUTES, lambda data: data["routes"][0].update(original_catalog_id="surface-training-sandbox"))
        self.assert_rejected("wrong or duplicated route-to-offering association")

    def test_rate_different_from_evidence(self):
        self.mutate(ROUTES, lambda data: next(route for route in data["routes"] if route["rate"])
                    ["rate"].update(amount=123.00))
        self.assert_rejected("invalid route rate or false purchasing/usage claim")

    def test_unexpected_file(self):
        (self.root / "unexpected.json").write_text("{}")
        self.assert_rejected("unexpected or missing package file")


if __name__ == "__main__":
    unittest.main()
