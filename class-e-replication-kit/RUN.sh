#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
# Use the canonical study in this repo (kept single-copy to avoid duplicate evidence-package IDs).
STUDY="$ROOT/inherited-step-size-2026-12-30"
if [ ! -d "$STUDY" ]; then
  echo "Study not found at $STUDY" >&2
  exit 1
fi
cd "$STUDY"
echo "== environment =="
uname -a || true
python3 --version
echo "== verify original kit checksums =="
sha256sum -c SHA256SUMS
echo "== run original check =="
python3 check.py | tee /tmp/class_e_check_original.txt
cp /tmp/class_e_check_original.txt "$ROOT/class-e-replication-kit/check_original.txt" 2>/dev/null || true
echo "== DONE =="
echo "Next: run fresh-seed reproduction per CLASS_E_PROTOCOL.md and complete ATTESTATION_TEMPLATE.json"
