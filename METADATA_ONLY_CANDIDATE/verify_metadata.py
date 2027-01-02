"""Check only the sanitized metadata package; never fetch a URL or read a body."""
from collections import Counter
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

HOSTS = ("cainstudio.online", "clawx.click", "mcpgate.online")
FILES = {"README.md", "coverage.json", "verify_metadata.py"} | {h + ".jsonl" for h in HOSTS}
HEX = re.compile(r"[0-9a-f]{64}\Z")
URL_PATH = re.compile(r"/[A-Za-z0-9_.\-/]*\Z")
FIELDS = {"url", "domain", "disposition", "attempted", "http_status", "content_type", "retrieved_at_utc", "capture"}
CAPTURE_FIELDS = {"sha256", "byte_length", "ownership", "recommended_disposition", "redistribution_documented", "security_status"}
DISPOSITIONS = {"EXCLUDED_PRIVATE", "EXCLUDED_RESTRICTED", "EXCLUDED_LICENSE_UNCLEAR", "EXCLUDED_NONCONTENT",
                "EXCLUDED_DUPLICATE", "UNRESOLVED"}


def check(condition, detail):
    if not condition:
        raise ValueError(detail)


def parse(raw):
    def pairs(entries):
        values = dict(entries)
        check(len(values) == len(entries), "duplicate JSON key")
        return values
    return json.loads(raw, object_pairs_hook=pairs)


def verify(root):
    observed = {p.name for p in root.iterdir()}
    check(observed == FILES | {"SHA256SUMS"}, "unexpected or missing package file")
    check(all(p.is_file() and not p.is_symlink() for p in root.iterdir()), "directory or symlink in package")
    checksums = [(line[:64], line[66:]) for line in (root / "SHA256SUMS").read_text().splitlines()]
    check(len(checksums) == len(FILES) and {name for _, name in checksums} == FILES, "invalid manifest coverage")
    for d, name in checksums:
        check(HEX.fullmatch(d) and d == sha256((root / name).read_bytes()).hexdigest(), f"checksum mismatch: {name}")

    coverage = parse((root / "coverage.json").read_bytes())
    check(coverage["publication"] == "LOCAL_CANDIDATE_NOT_PUBLISHED", "unexpected publication status")
    check(set(coverage["domains"]) == set(HOSTS), "coverage domains differ")
    all_totals = {}
    for host in HOSTS:
        totals = Counter()
        seen = set()
        for line in (root / (host + ".jsonl")).read_bytes().splitlines():
            row = parse(line)
            check(set(row) == FIELDS, "unexpected URL metadata field")
            parsed = urlsplit(row["url"])
            check(parsed.scheme == "https" and parsed.netloc == host == row["domain"] and not parsed.query
                  and not parsed.fragment and URL_PATH.fullmatch(parsed.path)
                  and ".." not in parsed.path.split("/") and row["url"] not in seen, "invalid or duplicate URL")
            seen.add(row["url"])
            check(row["disposition"] in DISPOSITIONS and type(row["attempted"]) is bool, "invalid URL disposition")
            if row["attempted"]:
                stamp = datetime.fromisoformat(row["retrieved_at_utc"])
                check(type(row["http_status"]) is int and (row["http_status"] == 0 or 100 <= row["http_status"] <= 599)
                      and stamp.utcoffset() is not None and stamp.utcoffset().total_seconds() == 0,
                      "invalid attempt receipt")
                totals["attempted"] += 1
            else:
                check(all(row[field] is None for field in ("http_status", "content_type", "retrieved_at_utc", "capture")),
                      "unattempted record contains retrieval data")
            if row["content_type"] is not None:
                check(re.fullmatch(r"[a-zA-Z0-9.+-]+/[a-zA-Z0-9.+-]+(?:;\s*charset=[A-Za-z0-9._-]+)?",
                                   row["content_type"]), "invalid MIME field")
            if row["capture"] is not None:
                d = row["capture"]
                check(set(d) == CAPTURE_FIELDS and row["http_status"] == 200 and HEX.fullmatch(d["sha256"])
                      and type(d["byte_length"]) is int and d["byte_length"] > 0 and d["redistribution_documented"] is False
                      and d["security_status"] == "SCREENED_NOT_HUMAN_APPROVED"
                      and d["ownership"] in {"APPEARS_FIRST_PARTY", "MIXED", "UNKNOWN"}
                      and d["recommended_disposition"] in {"ELIGIBLE_PENDING_OWNER_APPROVAL", "METADATA_ONLY", "UNKNOWN_OWNERSHIP"},
                      "invalid capture receipt")
                totals["metadata_capture_receipts"] += 1
        summary = coverage["domains"][host]
        check(summary["rows_included"] == len(seen)
              and summary["rows_withheld"] == sum(summary["withheld_reasons"].values())
              and summary["rows_included"] + summary["rows_withheld"] == summary["discovered"]
              and 0 <= summary["unresolved"] <= summary["discovered"]
              and summary["metadata_capture_receipts"] == totals["metadata_capture_receipts"]
              and totals["metadata_capture_receipts"] <= summary["private_captures"] <= summary["attempted"]
              and totals["attempted"] <= summary["attempted"] <= summary["discovered"]
              and summary["published_bodies"] == 0, "coverage reconciliation mismatch")
        all_totals[host] = {"rows": len(seen), "metadata_capture_receipts": totals["metadata_capture_receipts"],
                            "attempted_rows": totals["attempted"]}
    return {"status": "PASS", "files_checked": len(FILES), "domain_checks": all_totals, "response_bodies": 0,
            "verification_scope": "LOCAL_METADATA_INTEGRITY"}


if __name__ == "__main__":
    try:
        print(json.dumps(verify(Path(__file__).resolve().parent), sort_keys=True, indent=2))
    except (ValueError, KeyError, TypeError, OSError, AttributeError) as error:
        print(json.dumps({"status": "FAIL", "error": str(error)}, sort_keys=True))
        sys.exit(1)
