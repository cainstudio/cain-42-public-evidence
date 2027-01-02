import copy
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from verify_archive import (DOMAINS, FILES, MANIFEST, manifest, parse, safe_url,
                            validate_inventory, validate_offerings)


def row():
    return {"id": "url-" + "a" * 64, "url": "https://cainstudio.online/docs",
            "domain": DOMAINS[0], "classification": "UNCLASSIFIED", "previous_classification": "UNCLASSIFIED",
            "confidence": "LOW", "publication": "PUBLIC_URL", "observation": {"http_status": 200},
            "evidence": {"method": "fixture"}, "canonical_id": None, "unresolved": "Needs review",
            "next_action": "Read source", "exclusion": None}


class Tests(unittest.TestCase):
    def test_missing_inventory_row(self):
        with self.assertRaisesRegex(ValueError, "missing inventory"):
            validate_inventory([], {DOMAINS[0]: 1})

    def test_unclassified_requires_explanation(self):
        a = row()
        validate_inventory([a], {DOMAINS[0]: 1})
        a["next_action"] = ""
        with self.assertRaisesRegex(ValueError, "unexplained unresolved"):
            validate_inventory([a], {DOMAINS[0]: 1})

    def test_duplicate_offer_ids(self):
        sample = {"id": "same"}
        with self.assertRaisesRegex(ValueError, "duplicate offering"):
            validate_offerings([sample, copy.copy(sample)], {}, {})

    def test_invalid_offer_status(self):
        entries = [{"id": str(i), "status": "SHIPPED"} for i in range(231)]
        with self.assertRaisesRegex(ValueError, "invalid offering"):
            validate_offerings(entries, {}, {})

    def test_broken_evidence(self):
        entries = [{"id": str(i), "status": "UNVERIFIED", "source_record_ids": ["absent"]} for i in range(231)]
        with self.assertRaisesRegex(ValueError, "broken offering evidence"):
            validate_offerings(entries, {}, {})

    def test_disclosure_requires_reason(self):
        a = row() | {"url": None, "publication": "REDACTED_RECORD"}
        with self.assertRaisesRegex(ValueError, "unexplained disclosure"):
            validate_inventory([a], {DOMAINS[0]: 1})

    def test_restricted_path_and_url_credentials(self):
        self.assertFalse(safe_url("https://mcpgate.online/admin"))
        self.assertFalse(safe_url("https://reviewer@mcpgate.online/docs"))
        self.assertFalse(safe_url("https://mcpgate.online/docs?secret=value"))

    def test_duplicate_json_fields(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
            parse('{"id":1,"id":2}')

    def test_unexpected_files(self):
        with TemporaryDirectory() as d:
            root = Path(d)
            (root / "unexpected.jpg").touch()
            with self.assertRaisesRegex(ValueError, "unexpected or missing package file"):
                manifest(root)

    def test_manifest_traversal(self):
        with TemporaryDirectory() as d:
            root = Path(d)
            for name in FILES | {MANIFEST}:
                p = root / name
                p.parent.mkdir(parents=True, exist_ok=True)
                p.touch()
            (root / MANIFEST).write_text("0" * 64 + "  ../outside.md\n")
            with self.assertRaisesRegex(ValueError, "manifest path traversal"):
                manifest(root)


if __name__ == "__main__":
    unittest.main()
