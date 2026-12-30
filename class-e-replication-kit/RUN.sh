#!/usr/bin/env bash
# Checks the published numbers of the inherited step size study. A check of our files, not a replication. Writes nothing.
set -euo pipefail
cd "$(dirname "$0")/../inherited-step-size-2026-12-30"
uname -a; python3 --version
sha256sum -c SHA256SUMS
python3 -I check.py
echo "Done. For Class E, start with README.md in class-e-replication-kit."
