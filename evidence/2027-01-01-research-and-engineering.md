# CAIN-42 verified research and engineering — January 1, 2027

CAIN-42 is an AGI research and development platform by FIRME AI CORPORATION.
**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. Sustained second-order RSI: NOT
ESTABLISHED. Class E independent external scientific replication: OPEN
(none verified in the current evidence record).**

## What was checked

The benchmarks below are separate internal studies under their own frozen
controls. This update verified 38/38, 23/23, 33/33, 31/31 and 46/46 SHA-256
manifest entries at the D230, D231 P1/P2/P3 and D233 pins respectively.
It ran D230's seven integration/adversarial tests and three ClawX
hash-chain checks, and D233's integrity verifier (including two ClawX
chains of 1,010 and 14 entries). It did not rerun candidate campaigns or
access sealed holdouts. Integrity results are not new solver results.

| Study and exact source pin | Implementation and frozen benchmark | Negative result or limit |
| --- | --- | --- |
| D230 unified architecture `fd016d5698b36ad704d6a4d5c28e931590156621` | One orchestrator registers learner, solver, engineer, research and RSI-X with gated actions and evidence. In the structured-text study, seeds 101/202/303/404/505, 60 held-out cases each: 100% verified-text accuracy vs 6.67% no-text (difference 93.33 percentage points, 95% CI 90.41–96.26) and 66.67% raw text. A separate transfer study used 12 target domains × seeds 1001–1010; negative-transfer rates were 0.292 selective, 0.500 similarity and 0.667 unfiltered. The generational study used seeds 11/22/33/44/55/66/77/88, 24 shifted 8D synthetic cases per seed, budget 35. | G1/G2/G4 accepted, G3 rejected without gain, G5 rejected for regression; updates were scaffolded. Neither sustained compounding nor independent reproduction was established. |
| D231 discovery P1 `1781509c3dc78ac76810492955af0464a261575a` | Verified extraction from constrained technical prose: six subject families, 90 held-out cases per seed, seeds 401–405 (450 per arm). Verified full pipeline 100%; raw text 50.44%; the other controls achieved 1.56% and 0%. | 13/15 adversarial cases passed; idiomatic multi-clause algebra and nested cross-sentence references failed. Not general natural-language reasoning. |
| D231 representation P2 `5aaa4e5ad47f6c7895ed6d6f9ba5941254af15db` | Fixed budget 18; six synthetic subject families × seeds 501–505 × 20 held-out cases (600 per representation). Flat atoms 22.50%; compositional macros and hybrid both 100%, with mean steps 1.783 and 1.025 respectively. | No hybrid accuracy gain over macros; some numerical cases needed graph fallback. The two P1 failures persisted. |
| D231 synthesis P3 `8d2ac94bc11417f5c8a9e4605ae65376d94cbc7a` | Finite-grammar program synthesis. Nine controls, six families × three tiers, seeds 601–605; 450 held-out evaluations per control. Full control C9 98.44% vs C8 98.22%; 1.90 vs 4.17 mean candidates evaluated, at a matched cap of six. | Accuracy difference was not established (95% paired bootstrap CI 0.00 to +0.67 percentage points); constraints/scheduling include failures. This is not open-ended algorithm discovery. |
| D233 deductive synthesis `3ada0b5226759157e598e28e45936e302dccd291` | Formal specifications, typed synthesis and counterexample-guided refinement; five matched-budget arms across 24 problems and seeds 801–805. Full arm 96.67%; controls 54.83% random typed AST, 40.50% prior emitter, 39.33% specification-only, 10.00% parameter-only. | Minimum exact paired two-sided sign-flip p=0.0625, Holm-adjusted p=0.25; not significant at 0.05. Two nonlinear cases scored 52% and 76%; a scheduling case scored 92% vs 100% for the prior emitter. Symbolic proof, bounded verification and empirical evidence are distinct. |

Reproduction for a reviewer with authorized copies of the exact commits:
`sha256sum --strict -c evidence/<study>-SHA256SUMS.txt` at each source
pin; at D230 run `python3 -I -B verify_d230.py`; at D233 run
`python3 -E -B scripts/verify_d233_all.py` with the pinned D230 checkout at
the location expected by the verifier. Those are integrity/fixture checks.
The source, raw experiments and proprietary assets are not attached to
this public summary. Do not rerun candidate campaigns on the strength of
these instructions. D6 trusted execution, D7-R1 research evidence
eligibility and D8 scientific evaluation remain blocked; the new
matched-compute study is design only.

## Governed execution and product boundaries

- **MCPGate:** The core documents stdio and Streamable HTTP adapters,
  tenant-bound approval, replay checks and offline receipts. The
  [Directive 004 fixture](https://github.com/cainstudio/cain-42-public-evidence/tree/ae943e11b104888554714cc51a96fee5e1ddfad7/evidence/2027-01-01-directive-004)
  tested a scoped permit, mutually authenticated witness transport, a
  signed receipt and offline validation for one harmless operation.
  D004: 15 new tests, 26 witness regressions, 24 Phase 1 regressions,
  29/29 local package hashes; local report
  `96177ec2646212a0086517a0f6e4e6da0907088a`. The result was Level 3:
  witness-observed completion. Witness and evaluator shared one
  administrator. No Level 4, independent administrative trust, or
  customer production deployment. Compromised-executor and out-of-band
  execution risks remain unresolved.
- **Directive 005:** The [published local checkpoint fixture](https://github.com/cainstudio/cain-42-public-evidence/tree/9c38976da41465c2f224f69bf8360aeb01cd31d9/evidence/2027-01-01-directive-005)
  adds signed registration/closure, trust revisions, replay checks and
  revocation cutoff tests. Local source seal
  `496036fe06841e425b0c22d835351b7795b93f88`; 27 local defensive cases.
  Clean offline verification accepted Level 3 and refused Level 4.
  It did not establish external checkpoint custody or time, or observe
  arbitrary host actions. Reproduction commands and published file
  hashes are provided with each public fixture.
- **ClawX:** Local research workflows have an implemented hash-chained
  ledger (D230/D233 verifier evidence). The products' proposal → permit
  → dispatch → observation → result → evaluation → publication linkage is
  a proposed contract; it is not a validated independent registry
  deployment. Hash-chain integrity does not prove truth or completeness.
- **PROOFLOOP:** The [open-core CLI](https://github.com/cainstudio/cain42-proofloop)
  captures before/after reproduction and checks local evidence bundles.
  It is distinct from the [historical signed evidence collection](https://github.com/cainstudio/cain-42-proofloop).
  A before/after bundle is not proof of general correctness. The D004/D005
  external-evaluator handoff remains a design/local fixture, not a
  deployed PROOFLOOP connector.

## Evidence labels

Local tests and internal benchmark artifacts are not CI attestations. CI
verification checks the configured jobs and pinned evidence, not an
unaffiliated experiment. A signed external Class D frozen-engine rerun for
KSR-81R is recorded in [the attestation](https://zenodo.org/records/25246277);
it is not an independent reimplementation on fresh holdouts (Class E).
Grokbot's Scan 23 passed 7/7 on December 30, 2026, on the narrowed public
evidence scope. The owner commissioned it. It is not a security or release
certification or scientific replication, and private engines were not
tested. See the [pinned public audit record](https://github.com/cainstudio/cain-42-public-evidence/blob/ae943e11b104888554714cc51a96fee5e1ddfad7/README.md#external-ai-audit-scan-23-30-december-2026).

Next: independently provision the witness, evaluator, checkpoint and
trust material; rerun the fixed operation before any claim of Level 4.
Clear the separate research gates before a matched-compute experiment.
