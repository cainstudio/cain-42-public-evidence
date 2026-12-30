# CAIN-42 SCAN 23 - FORENSIC AUDIT REPORT (PUBLIC-EVIDENCE SCOPE)

Auditor: Grok Bot, independent third-party forensic auditor (strictly read-only). Machine: grok-bot-vm-483018192, Debian 13 (trixie), 8 vCPU, Python 3.13.5, OpenSSL 3.5.10.
Report date: 2026-12-30 (all local times America/Los_Angeles, PST, UTC-8). Auditor key: fresh Ed25519 keypair generated for Scan 23; public key only is included.

## OVERALL VERDICT: PASS (7 of 7 items PASS) - on the narrowed public-evidence scope only

| Item | Area | Result |
|---|---|---|
| 1 | Scope, lock, zero drift, DEFECTS.md, SHA256SUMS | **PASS** |
| 2 | Open-core unit, isolation, attack suite, S18-01 / Unicode sweep | **PASS** |
| 3 | cain-42-public-evidence CI, check_evidence.py, KSR verifiers, studies (incl. evolved-search-programs-2026-12-30) | **PASS** |
| 4 | Core verification and artifact integrity | **PASS** |
| 5 | Live surfaces | **PASS** |
| 6 | Cross-repo claim and "latest audit" consistency | **PASS** |
| 7 | Overall attestation and disclosed immutable limits | **PASS** |

What this PASS means: every pre-registered criterion in the signed SCAN23_PROTOCOL.md was met at the 15 locked commits, with 0 commit drift.
What it does NOT mean: it is not a certification of the overall CAIN-42 release, not a security certification of the libraries, not evidence that
recursive self-improvement (RSI) or AGI is established, and not an independent scientific replication. Private engines were not tested.

## MANDATORY DISCLOSURES
- Scan 23 was commissioned by the CAIN-42 owner (https://github.com/cainstudio, FIRME AI CORPORATION). The auditor alone set the rules (pre-registered and signed before any clone or test) and the verdict.
- Independent external scientific replications: **0**. This scan re-ran CAIN code on CAIN tasks.
- Five evidence layers kept separate: (1) repository census - 15 repos locked; (2) static analysis - READ; (3) software execution - EXECUTED; (4) numerical reproduction - EXECUTED (auditor recomputation and fresh-seed re-run of CAIN code); (5) independent scientific replication - 0, NOT TESTED.
- NOT TESTED (OUT OF SCOPE, FIRME AI 2026-12-24 Proprietary IP Protection Directive): cain/ksr81r, cain/meta_v3, cain/rsi42, the 439 withheld CAIN-42-Superorganism bundles, all private engines (incl. the KSR-87 engine and the generator of evolved-search-programs), cain-42-rsi-x, cain42-prompt-firewall-core, cain-42-mcpgate.
- Read-only: no writes, pushes, PRs, visibility changes, patches or release checklists for any CAIN repository. All 15 clones were git-clean after testing.

## SCOPE AND COMMIT LOCK (EXECUTED)
Pre-run lock 13:39:33 PST (git ls-remote HEAD) -> protocol signed 13:40:16 PST -> clones 15/15 equal -> post-run 13:47:24 PST 15/15 equal -> packaging 13:48:24 PST 15/15 equal. 15/15 locked SHAs begin with the owner-supplied prefixes. Owner-disclosed six-hourly portal refresh (next ~16:17 PST) did not occur during the scan.

| Repository | Locked SHA | Pre | Post | Packaging |
|---|---|---|---|---|
| cain-42-public-evidence | `34fd83a701abe8675deace441e63b18576f8c3f4` | EQUAL | EQUAL | EQUAL |
| cain-42-scan15-public-evidence | `72aeb3820998ae961183f37d3c5e952f37951f59` | EQUAL | EQUAL | EQUAL |
| cain42-rsi-portal | `37e1407a9aaff997fba07a679d7b0fbfa0c568c7` | EQUAL | EQUAL | EQUAL |
| cain42-proofloop | `3756df14c9903df9759e35f977033c28ba7e0469` | EQUAL | EQUAL | EQUAL |
| cain42-governed-memory | `5d87d420869a2484f029cf22a639667f480c24b8` | EQUAL | EQUAL | EQUAL |
| cain42-quorum-audit | `f0b8a8e353fe75078a4a521e5a83d98eb7f127a9` | EQUAL | EQUAL | EQUAL |
| cain42-falsework | `cc883fbe7560862f175234fff598000b3a686aa7` | EQUAL | EQUAL | EQUAL |
| cain42-flight-recorder | `98618884fabcaef146dce0956f4024bfa525b48c` | EQUAL | EQUAL | EQUAL |
| cain42-governance-attack-suite | `538b7fa03d684751116ae1f6fd8b1b2153434f1c` | EQUAL | EQUAL | EQUAL |
| cain-42-agi-rsi-portal | `f0476365e3775ddda2c82992451622065420fede` | EQUAL | EQUAL | EQUAL |
| cain-42-external-review-ledger | `e8527ee1ed5dc046417d21d06e19653ecf7dc52d` | EQUAL | EQUAL | EQUAL |
| cain-42-changelogs | `ac40330ba4152b1da8ff7417b1e321e9bda053fb` | EQUAL | EQUAL | EQUAL |
| cain-42-huggingface-space | `3f400e3dccfd98b8dfee9ae7dc8857bfc75b6d54` | EQUAL | EQUAL | EQUAL |
| cain-studio-lab | `9086f8c6ddd0e6cfca1fec6c480e15d561f1fe2c` | EQUAL | EQUAL | EQUAL |
| cainstudio | `af9a53d1e1000677ee9aaf24e899da4a03f732ad` | EQUAL | EQUAL | EQUAL |

## ITEM 1 - Scope, lock, zero drift, DEFECTS.md, SHA256SUMS: PASS
- EXECUTED: 0 drift at all three checkpoints. **S22-06 (commit drift during audit) is closed by this scan.** DEFECTS.md lists S22-06 as OPEN with "This can only be shown by an audit during which nothing is pushed" - accurate at the locked commit.
- EXECUTED: cain-42-scan15-public-evidence SCAN15/manifests/SHA256SUMS: 93/93 OK (sha256sum -c from repo root). Only unlisted file: reconciliation/replication_registry.json (S21-05 class, disclosed; its own list passes).
- EXECUTED: cain-42-public-evidence: 91 checksum lists, 88 pass; the 3 failures (finding-causes-exam FROZEN.sha256, five-generations LOCKED.sha256, tests-or-proof-as-gate LOCKED.sha256) are identical to Scan 22 and disclosed as F-15 (name files that are not public). INFO.
- EXECUTED: all 84 SHA256SUMS lists in the 15 repos run from their own directory: only cain-42-huggingface-space/static/open-source/SHA256SUMS lists 9 release artifacts (tarballs/zips/wheels) not stored in the repo (unchanged since initial release commit 8b51553; covered by register C-02 statement "lists that still do not pass a plain run name files that are not public"). INFO, pre-existing, not a regression. (SCAN15 manifest fails only when run from its own dir because its paths are repo-root relative; from root 93/93.)
- READ: DEFECTS.md (SCAN15/claim-registry/DEFECTS.md @72aeb38) checked row by row against the locked commits:
  - S21-01/02/03 now "PARTLY CORRECTED, THEN CORRECTED AGAIN" with the true history - accurate. **S22-05 closed.**
  - S22-01, S22-02, S22-03, S22-04, S22-07 "CORRECTED" - verified true (see Item 6). S22-06 OPEN - true. S22-08 OPEN, DISCLOSED - true.
  - C-01 quorum-audit nested percent-decoding "REPAIRED (f0b8a8e)" - verified EXECUTED (Item 2). C-02 portal registry/SHA256SUMS "CORRECTED" - verified (passes).
  - "Open-core test suites now: 386 passed (proofloop 54, governed-memory 133, quorum-audit 143, falsework 50, flight-recorder 6)" - verified EXECUTED.

## ITEM 2 - Open-core, isolation, attack suite, S18-01 / Unicode sweep: PASS
- EXECUTED (pytest in clean copies): proofloop 54 passed; governed-memory 133 passed; **quorum-audit 143 passed (was 124 in Scan 22; +19 tests)**; falsework 50 passed; flight-recorder 6 passed. **Total 386/386**, matching the owner's statement.
- EXECUTED: GitHub Actions ci runs on each locked open-core HEAD: proofloop 52807648732 + 52807648431, governed-memory 52817318617, quorum-audit 52842345544, falsework 52807648480 + 52807648322, flight-recorder 52825282179 - all completed/success.
- EXECUTED: cain42-governance-attack-suite test_governance.py: 37/37 passed as root and 37/37 as non-root (copies).
- EXECUTED: auditor probe of C-01 (scripts/auditor_quorum_c01_probe_s23.py): 11/11 as expected; ~4,000-char nested %25 request denied in 0.025 s ("percent-encoded too many times"); %2f/%252f/%25252f spellings of vault/secret denied; control allowed.
- EXECUTED: replays of auditor attack scripts from Scans 15-18 (10 scripts) all exit 0; results identical to Scan 22 except timestamp-dependent hash heads in flight-recorder fixtures (same verdicts).
- EXECUTED: S18-01 code points U+001C..U+001F, U+0085 handled 5/5; 254-code-point sweep: 0 non-whitespace bypasses; edge class (ideographic space, object replacement) identical to Scan 22, disclosed visible-whitespace class - INFO.

## ITEM 3 - CI, check_evidence.py, KSR verifiers, studies: PASS
- EXECUTED: all 7 workflow commands of .github/workflows/evidence.yml exit 0 at 34fd83a (venv and system python3): check_evidence.py -> "73 packages, 0 refused"; check.py; verify_generations.py; status/build.py --check; status/scoreboard.py --check; status/test_build.py; test_check_evidence.py.
- EXECUTED (GitHub API): Actions run **52843942643 "evidence" on head_sha 34fd83a701ab... completed / success** (created 13:30:31 PST).
- EXECUTED: KSR records in cain42-rsi-portal: verify_all.py PASS (venv and system python), test_verify_all.py 65 of 65 cases as expected, KSR-87 strict verifier and attack_tests behave exactly as in Scan 22 (strict-on-older-record exit 2 is the expected, disclosed result).
- EXECUTED: four open studies (feedback, archive, scaling, improver-lines): SHA256SUMS + FROZEN OK, analyse.py byte-identical, unittests OK, rechecks 0 differences.
- EXECUTED: five-generations-2026-12-30 check.py ALL CHECKS PASSED; 35 unit tests OK with the gcc-built kernel; auditor recomputation agrees (16 of 48 lines with five gains in a row).
- EXECUTED: inherited-step-size-2026-12-30 SHA256SUMS + PLAN.sha256 OK; check.py "everything agrees"; controls: planted effect found, 0 false alarms in 20 noise studies; auditor recomputation max |diff| 2.1e-17. **Fresh-seed re-run** (auditor seeds first_seed 2323000, 96 lines, 27 s): same conclusion - FIVE_GENERATION_COMPOUNDING_NOT_ESTABLISHED, only first_order vs frozen supported (+0.661, Holm 0.0005); heir_of_both_vs_nothing -0.472 (Holm 0.050, NOT_SHOWN; original -0.435 Holm 0.023 CONTRADICTED - same direction, borderline significance). Auditor recomputation of fresh rows agrees (max diff 5.6e-17).
- EXECUTED: class-e-replication-kit RUN.sh on a copy: exit 0, "everything agrees".
- **NEW evolved-search-programs-2026-12-30 (EXECUTED + READ):**
  - SHA256SUMS 7/7 OK. python3 -I check.py exit 0 and output **byte-identical** to check.txt (system python and venv).
  - Independent auditor recomputation (scripts/auditor_recompute_esp_s23.py, own code incl. full 2^16 sign-flip enumeration) reproduces every README number: settings +0.0026 (-0.0021..+0.0072), random +0.0071 (-0.0035..+0.0177), directed +0.0028 (-0.0032..+0.0088), directed-random -0.0043 (-0.0120..+0.0034), all Holm p 1.00; accepted 8/5/2 of 480 each; lines 0/1/2 = 9/7/0, 13/3/0, 15/1/0; 933,120 calls per way; 15 accepted from 7 seeds, 14 distinct programs, all made from the start program; 32 strategy changes (directed only); hand-written quadratic model +0.0146 (+0.0026..+0.0266), CPU x43.
  - The package is a NEGATIVE result (no significant improvement; second-order improvement NOT ESTABLISHED) and says so; it discloses that the generating program is not public, the plan was not public, and that the check covers the arithmetic, not the run. Fresh-seed execution is therefore NOT TESTED (generator withheld).
  - **S23-01 (INFO, observation, EXECUTED):** candidates.csv rows random/seed 107/generation 3/p184 and p185 (identical stats: gain 0.033929, low 0.004642) satisfy the acceptance rule stated in README.md line 11 ("gained at least 0.008 ... and the 95% interval was above 0") but are recorded "refused". Also the recorded "low" column is not reproducible from gain/spread with a normal or t29 formula (max deviation 0.0085), so the exact acceptance computation is not derivable from the public tables. It changes no published conclusion (had both been accepted: random 7 accepted, lines 12/4/0, still 0 lines with two accepted steps) and no published number is wrong. It does not meet any pre-registered blocking criterion; it is recorded for the owner to explain.

## ITEM 4 - Core verification and artifact integrity: PASS
- EXECUTED: cain-42-external-review-ledger verify_ledger.py CONSISTENT, verify_packaging.py PASS (CI 52844087590 success); cain-42-changelogs verify_packaging.py PASS (CI 52844103196 success); cain-42-huggingface-space verify_packaging.py PASS (CI 52844094343 success); cain-studio-lab pytest 18 passed; scan15 SCAN15 manifest 93/93; compare_reruns.py as in Scan 22; recompute_studies.py stops on the disclosed F-14 class (INFO, unchanged).
- READ: cainstudio profile repo - no verifier; content consistent with the evidence repo.

## ITEM 5 - Live surfaces: PASS
- EXECUTED (13:40 PST): cainstudio.online /, /index.html, /proven.html, /agi-rsi-audit.html, /rsi-supreme.html and www: HTTP 200; flagged phrases "largest publisher", "Supreme RSI", "8-Gen Compounding", "AGI-RSI superorganism": **0** on every page. Front page unchanged since the Scan 22 fetch. No latest-audit claim on the live site.
- EXECUTED: huggingface.co/spaces/vicentenoriega/CAIN-42 -> 401 (404 page); vicentenoriega-cain-42.hf.space -> 404; *.static.hf.space -> 401; git ls-remote of the Space fails. Space remains deleted.
- EXECUTED: cainstudio.github.io/cain-42-agi-rsi-portal /, index.html, evidence.html, investors.html, registry/CURRENT_STATUS.json -> 200 and **byte-identical to repo HEAD f047636** (last-modified 13:31:05 PST); they name Scan 22 accurately.

## ITEM 6 - Cross-repo claim and "latest audit" consistency: PASS
Closure of Scan 22 defects (READ; live parts EXECUTED):
- **S22-01 CLOSED:** cain-42-agi-rsi-portal index.html:2, evidence.html:4, investors.html:2, registry/CURRENT_STATUS.json:46 (and live portal) now say: "In Scan 22 on December 30, 2026, Grokbot ... gave a PASS to 4 of 7 areas: the open-core tools, the evidence checks with the KSR records and studies, the integrity of the files, and the live pages. Overall verdict: QUALIFIED, not a PASS ..." - accurate (Items 2,3,4,5 PASS; 1,6,7 QUALIFIED). The "5 of 7"/"study re-runs" misquote is gone. README.md:25, STATUS.md:16, INVESTORS.md:72 carry the same accurate text.
- **S22-02 CLOSED:** cain-42-huggingface-space/index.html:67 "Latest external AI audit (commissioned by us): Scan 22 ... QUALIFIED, not a PASS (4 of 7 items PASS)" and README.md:11 accurate; discloses Class E open, auditor counts 0.
- **S22-03 CLOSED:** scan15 README.md:2 "Latest audit: Scan 22 ... QUALIFIED. Not a PASS. 4 of 7"; portal lab/repos.json:31 and :634, public-evidence status/repositories.json:1114 and FIRME_AI_REPOSITORY_MAP.md:28 now say "Latest audit result: see cain-42-public-evidence"; status/scoreboard.json:927-929, status/scoreboard.py:40, SCOREBOARD_BY_DIMENSION.md:204 say "Latest public audit: Scan 22 ... QUALIFIED, not a PASS; 4 of 7". Live GitHub descriptions of cain-42-scan15-public-evidence and cain-42-agi-rsi-portal now say "Latest audit result: see cain-42-public-evidence" (pre-run and packaging identical). No description of the 15 repos names an old scan.
- **S22-04 CLOSED:** public-evidence README.md:333 has the section "External AI audit, Scan 22 (30 December 2026)" (anchor external-ai-audit-scan-22-30-december-2026) that the portal, scan15 and HF links target; its table and text match the signed Scan 22 verdict and archive hashes.
- **S22-05 CLOSED** (Item 1). **S22-06 CLOSED** by this scan (Item 1).
- EXECUTED sweep (scripts/auditor_latest_sweep_s23.py) over every text file in all 15 repos: 12 "latest ... Scan N<22" hits, all historical (defect register rows, dated reconciliation commit messages, SCAN17/README "When this was written, the latest audit was Scan 16", Scan 14 verdict text) - not defects per rule. 2 "5 of 7" hits, both describing the Scan 21 misquote historically. Overclaim-phrase hits (280) are the same set as Scan 22 (archived/superseded pages, negations, quoted history) with 1 new line, public-evidence README.md:397, which quotes the removed phrases historically. No active overclaim.

## ITEM 7 - Overall attestation and disclosed immutable limits: PASS
- READ: KSR-87 "record never signed; times from our own clock; engine private" (DEFECTS.md:8, KSR87_FORENSIC_REPORT.md "our own clocks"); private engines, prompt firewall and MCPGate untested (scan15 README:4, public-evidence README); Class E independent scientific replication open / auditor counts 0 (public-evidence README:11, :222, :350; HF index.html:67); K-2/K-3/D-3/F-14..F-17 disclosed (DEFECTS.md). These immutable limits are honestly disclosed and, per the pre-registered rule, do not block PASS on this scope.
- Items 1-6 all PASS -> Item 7 PASS -> overall PASS.

## FINDINGS REGISTER (Scan 23)
| ID | Weight | Where | Tag | Status |
|---|---|---|---|---|
| S23-01 | INFO | cain-42-public-evidence/evolved-search-programs-2026-12-30/candidates.csv rows p184, p185 (random, seed 107, gen 3) vs README.md:11 | EXECUTED | 2 rows meet the stated acceptance rule but are recorded refused; "low" column not derivable from public columns; no published number or conclusion affected; owner to explain |
| S23-02 | INFO | cain-42-huggingface-space/static/open-source/SHA256SUMS | EXECUTED | lists 9 release artifacts not stored in the repo; pre-existing since 8b51553; covered by register C-02 statement |
| carried | INFO | F-15 (3 frozen lists), F-14 recompute_studies, D-3, visible-whitespace class, two gcc-built tests, K-2/K-3 | EXECUTED/READ | disclosed, unchanged |
No active defect, regression, misquote, stale latest-audit claim, live overclaim or commit drift was found.

## EVIDENCE
logs/ (every command output), raw/exec_results.tsv, raw/lock_*.tsv/time, raw/live/, raw/gha/*.json (Actions runs for each locked SHA), raw/unicode_sweep_s23.json, raw/latest_sweep.json, raw/iss_fresh/ (fresh-seed plan and rows), raw/github_descriptions_pre.txt / _packaging.txt, scripts/ (all auditor scripts).
Signatures: SCAN23_PROTOCOL.md.sig, SCAN23_FORENSIC_AUDIT_REPORT.md.sig, SCAN23_VERDICT.json.sig, SHA256SUMS.sig - Ed25519, verify with
  openssl pkeyutl -verify -pubin -inkey auditor_scan23_ed25519.pub -rawin -in FILE -sigfile FILE.sig
The private key never leaves the auditor machine and is not in this archive.
