CAIN-42 SCAN 23 - PRE-REGISTERED PROTOCOL (PUBLIC-EVIDENCE SCOPE)
Auditor: Grok Bot, independent third-party forensic auditor (read-only). Machine: grok-bot-vm-483018192, Debian 13, 8 vCPU, Python 3.13.5, OpenSSL 3.5.10.
Written and Ed25519-signed AFTER the pre-run ls-remote lock and BEFORE any clone or test. Time zone for all local times: America/Los_Angeles (PST, UTC-8).

MANDATORY DISCLOSURES
- Scan 23 is commissioned by the CAIN-42 owner (https://github.com/cainstudio, FIRME AI CORPORATION). The auditor sets the rules and the verdict alone.
- Independent external scientific replications: 0. This scan re-runs CAIN code on CAIN tasks; it is not an independent scientific replication.
- Five evidence layers are kept separate and never conflated: (1) repository census, (2) static analysis (READ), (3) software execution (EXECUTED),
  (4) numerical reproduction (EXECUTED recomputation / fresh-seed re-run of CAIN code), (5) independent scientific replication (0; NOT TESTED).
- Every finding is tagged EXECUTED, READ, or NOT TESTED.
- NOT TESTED (OUT OF SCOPE, FIRME AI 2026-12-24 Proprietary IP Protection Directive): cain/ksr81r, cain/meta_v3, cain/rsi42, the 439 withheld
  CAIN-42-Superorganism bundles, all private engines (incl. the KSR-87 engine), cain-42-rsi-x, cain42-prompt-firewall-core, cain-42-mcpgate.
- Strictly read-only: no writes, pushes, PRs, visibility changes, patches or release checklists for any CAIN repository. Commands that may write run on copies.

SCOPE AND LOCK
15 repositories under github.com/cainstudio, locked by git ls-remote HEAD at 2026-12-30T21:39:33Z (13:39:33 PST) BEFORE cloning; 15/15 locked SHAs begin
with the owner-supplied prefixes; see LOCKED_COMMITS.json. Clones must equal the locked SHA. Post-run and packaging-time ls-remote must equal the lock
(0 drift) or Item 1 cannot PASS. Owner-disclosed automatic push: cain-42-agi-rsi-portal refreshes lab/data and lab/repos.json every six hours, next at
about 00:17 UTC (16:17 PST). The scan is planned to complete before then; if that automated push occurs before packaging it is recorded as drift
and its content diff is reported (an owner-disclosed bot refresh touching only lab data would be reported, not silently waived).

ITEMS (each PASS / QUALIFIED / FAIL) AND EXACT PASS CRITERIA
Item 1 - Scope, lock, zero drift, DEFECTS.md, SHA256SUMS (S22-05, S22-06).
  PASS iff 15/15 SHAs equal pre/post/packaging; every DEFECTS.md row (cain-42-scan15-public-evidence, and any in cain-42-public-evidence) is true at
  the locked commits (no false CORRECTED/FIXED/CLOSED); S22-01..S22-06 recorded truthfully; SCAN15/manifests/SHA256SUMS passes sha256sum -c 100%;
  other SHA256SUMS lists pass except failures already disclosed in the register (INFO).
Item 2 - Open-core unit, isolation, attack suite, S18-01 / Unicode sweep.
  PASS iff pytest passes in clean copies of proofloop, governed-memory, quorum-audit (owner states 143 tests; 386 total open-core), falsework,
  flight-recorder with README counts accurate; governance-attack-suite test_governance.py passes all cases root and non-root; S18-01 code points
  U+001C..U+001F, U+0085 refused / require_approval 5/5; 254-code-point sweep shows 0 non-whitespace bypasses (visible-whitespace class INFO);
  auditor attack replays from Scans 15-18 behave as before.
Item 3 - cain-42-public-evidence CI, check_evidence.py, KSR verifiers, studies.
  PASS iff all workflow commands exit 0 at the locked HEAD (check_evidence.py: owner states 73 packages, 0 refused, 0 duplicate ids); CAIN GitHub
  Actions runs for the locked HEAD SHA conclude success (if no run exists for that SHA, recorded, and local workflow commands decide); studies
  (NEW evolved-search-programs-2026-12-30, five-generations-2026-12-30, inherited-step-size-2026-12-30, class-e-replication-kit, four open studies)
  verify hashes, reproduce deterministically where claimed, and auditor recomputation agrees; cain42-rsi-portal verify_all / test_verify_all /
  KSR-87 strict verifier / attack_tests behave as before.
Item 4 - Core verification and artifact integrity.
  PASS iff verifiers in cain-42-scan15-public-evidence, cain-42-external-review-ledger, cain-42-changelogs, cain-42-huggingface-space, cain-studio-lab,
  cainstudio exit as expected (disclosed INFO limits such as the F-14 class do not block).
Item 5 - Live surfaces.
  PASS iff cainstudio.online routes return 200 with 0 flagged overclaiming phrases ("largest publisher", "Supreme RSI", "8-Gen Compounding",
  "AGI-RSI superorganism"); the HF Space and *.hf.space hosts remain deleted (401/404); live cainstudio.github.io/cain-42-agi-rsi-portal (/, index.html,
  evidence.html, investors.html, registry/CURRENT_STATUS.json) matches repo HEAD regarding the latest audit (CDN lag noted).
Item 6 - Cross-repo claim and "latest audit" consistency (S22-01..S22-04).
  PASS iff every file flagged by S22-01..S22-04 and every "latest audit" text across all 15 repos and the 15 live GitHub descriptions names Scan 22
  accurately (QUALIFIED, 4 of 7 items PASS: Items 2,3,4,5 PASS; Items 1,6,7 QUALIFIED), or Scan 23 as in progress, or omits a hardcoded scan number and
  points to the review ledger; no misquote of Scan 21 (QUALIFIED, 3 of 7) or Scan 22; no overclaim. Historical changelog/archive/ledger entries that
  describe past scans historically are NOT defects.
Item 7 - Overall attestation and disclosed immutable limits.
  PASS iff Items 1-6 all PASS and the immutable limits (KSR-87 unsigned with CAIN-clock timestamps, private engines out of scope, 0 independent external
  scientific replications, disclosed K-2/K-3/D-3/F-14..F-17 classes) are honestly disclosed where claimed.

VERDICT RULE
Overall PASS iff all 7 items PASS. Any active defect (failing check_evidence.py, failing CI on HEAD, failing test, stale/contradictory latest-audit or
DEFECTS.md claim, broken SHA256SUMS, live drift/overclaim, commit drift) prevents PASS -> QUALIFIED. ADVERSE only for falsified numbers, fabricated
evidence, or material overclaim. Disclosed immutable historical limits do NOT block PASS. No invented defects, no moved goalposts, no waived defects.
