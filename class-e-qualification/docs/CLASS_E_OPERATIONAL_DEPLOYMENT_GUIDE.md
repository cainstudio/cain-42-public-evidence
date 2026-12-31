# Use
Needs a copy of this repository and Python 3.8 or newer. No packages, no network, no access to CAIN.

    git clone https://github.com/cainstudio/cain-42-public-evidence && cd cain-42-public-evidence/class-e-qualification
    python3 qualify.py doctor
    python3 qualify.py check PACKAGE --out NEW_FOLDER
    python3 qualify.py selftest

**End codes of check:** 0 QUALIFIED, 3 UNDER_REVIEW or VERIFIED, 4 INCOMPLETE, 5 REJECTED, 2 wrong use.

**A report** has REPORT.md, decision.json, checks.json, intake.json, statistics.json, conflicts.json, the original package (read-only) and SHA256SUMS. The same input gives the same bytes. Reports have no date for that reason.

| Trouble | What to do |
|---|---|
| "exists already" | choose a new folder; reports are never overwritten |
| INCOMPLETE | add what the list names, seal and sign again; this is a new submission |
| REJECTED although honest | open an issue with checks.json; the check may be wrong |
| X01 is not PASS | `qualify.py selftest`; do not decide anything before |
| doctor: a frozen file differs | get a fresh copy; never change SPEC.md |

**Needs from outside, for people only:** the time stamp service (E11), the place of publication (E12), a machine for the rerun (R10). `execute` needs Linux or macOS.
