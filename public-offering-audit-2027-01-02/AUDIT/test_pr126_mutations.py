"""Run independent process-level tests of the pinned predecessor verifier."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from reconcile_pr126 import MANIFEST, PR126, git


INVENTORY = "INVENTORY/MASTER_URL_INVENTORY.jsonl"
OFFER = "CATALOGS/OFFERING_MASTER_REGISTRY.json"
ROUTES = "REGISTRIES/MCPGATE_SERVICE_ROUTE_INVENTORY.json"
MANIFEST_PATH = "EVIDENCE/SHA256SUMS"


def json_mutation(root, path, transform, jsonl=False):
    p = root / path
    with p.open() as stream:
        rows = [json.loads(line) for line in stream] if jsonl else json.load(stream)
    transform(rows)
    p.write_text("".join(json.dumps(row) + "\n" for row in rows) if jsonl else json.dumps(rows) + "\n")
    manifest = root / MANIFEST_PATH
    content = manifest.read_text().splitlines()
    digest = sha256(p.read_bytes()).hexdigest()
    manifest.write_text("\n".join(f"{digest}  {path}" if line.split("  ", 1)[1] == path else line
                                  for line in content) + "\n")


def edit_inventory(root, transform):
    json_mutation(root, INVENTORY, transform, jsonl=True)


def public_row(rows):
    return next(row for row in rows if row["url"] is not None)


def wrong_domain(rows):
    row = public_row(rows)
    row["domain"] = next(d for d in ("cainstudio.online", "mcpgate.online", "clawx.click") if d != row["domain"])


def unexpected_link(rows):
    first, second = rows[:2]
    first["review_id"] = second["review_id"]


CASES = {
    "modified_record": (INVENTORY, "checksum mismatch", None),
    "modified_manifest": (MANIFEST_PATH, "checksum mismatch", None),
    "missing_file": ("README.md", "unexpected or missing package file", lambda root: (root / "README.md").unlink()),
    "unexpected_file": ("unexpected.txt", "unexpected or missing package file",
                        lambda root: (root / "unexpected.txt").touch()),
    "duplicate_record": (INVENTORY, "duplicate or invalid inventory ID",
                         lambda root: edit_inventory(root, lambda rows: rows.append(rows[0]))),
    "wrong_domain": (INVENTORY, "unsafe or inconsistent public URL",
                     lambda root: edit_inventory(root, wrong_domain)),
    "malformed_url": (INVENTORY, "unsafe or inconsistent public URL",
                      lambda root: edit_inventory(root, lambda rows: public_row(rows).update(url="https://["))),
    "altered_redaction": (INVENTORY, "unexplained disclosure exclusion",
                          lambda root: edit_inventory(root, lambda rows: next(
                              r for r in rows if r["url"] is None).update(exclusion=None))),
    "missing_evidence_reference": (OFFER, "broken external evidence reference",
                                   lambda root: json_mutation(root, OFFER, lambda rows:
                                                             rows[0]["evidence"].append("synthetic-nonexistent"))),
    "incorrect_record_count": (INVENTORY, "missing inventory records",
                               lambda root: edit_inventory(root, lambda rows: rows.pop())),
}


def test(repo):
    source = repo / "three-domain-portfolio"
    if (git(repo, "rev-parse", "HEAD").decode().strip() != PR126
            or sha256((source / MANIFEST_PATH).read_bytes()).hexdigest() != MANIFEST):
        raise ValueError("wrong predecessor checkout")
    results = {}
    with TemporaryDirectory(prefix="pr126-mutations-") as directory:
        root = Path(directory) / "copy"
        shutil.copytree(source, root)
        for case, (path, expected, mutate) in CASES.items():
            candidate = root / path
            original = candidate.read_bytes() if candidate.exists() else None
            manifest = (source / MANIFEST_PATH).read_bytes()
            if case == "modified_record":
                with candidate.open("ab") as stream:
                    stream.write(b"\n")
            elif case == "modified_manifest":
                candidate.write_bytes((b"1" if original[:1] == b"0" else b"0") + original[1:])
            else:
                mutate(root)
            run = subprocess.run([sys.executable, "-IB", str(root / "verify_archive.py"), "--root", str(root)],
                                 capture_output=True, text=True, check=False)
            if run.returncode != 1 or run.stderr.strip() != f"FAIL: {expected}":
                raise ValueError(f"{case}: expected {expected!r}; got {run.returncode}: {run.stderr}")
            results[case] = {"exit": run.returncode, "diagnostic": run.stderr.strip()}
            if original is None:
                candidate.unlink()
            else:
                candidate.write_bytes(original)
            (root / MANIFEST_PATH).write_bytes(manifest)
        json_mutation(root, ROUTES, unexpected_link)
        result = subprocess.run([sys.executable, "-IB", str(root / "verify_archive.py")],
                                capture_output=True, text=True, check=False)
        if result.returncode != 0:
            raise ValueError("expected predecessor route/offer association gap was not reproduced")
        results["additional_route_offer_gap"] = {
            "exit": 0, "diagnostic": "Predecessor accepts an existing but unrelated offering ID after rehash.",
            "assessment": "KNOWN_FALSE_ACCEPT",
        }
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    print(json.dumps(test(parser.parse_args().baseline.resolve()), indent=2, sort_keys=True))
