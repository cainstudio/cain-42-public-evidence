<!-- Written by status/build.py from the data files. Do not edit by hand. -->

# The public repositories of FIRME AI Corporation (cainstudio)

**795 public repositories**, read from GitHub on 2026-12-28. The groups follow from names and descriptions. **No code was inspected or run for this list**, and a repository in it is not a verified result. Many are small records of one study. Private repositories are not listed.

| Group | Repositories |
| --- | --- |
| [Start here](#start-here) | 8 |
| [Checks, audits, claims and limits](#checks-audits-claims-and-limits) | 64 |
| [Tools and open-core parts](#tools-and-open-core-parts) | 29 |
| [Products and services](#products-and-services) | 28 |
| [Benchmarks and outside tasks](#benchmarks-and-outside-tasks) | 36 |
| [Experiments and studies](#experiments-and-studies) | 460 |
| [Agentic 75 samples](#agentic-75-samples) | 148 |
| [Copies of other people's projects](#copies-of-other-peoples-projects) | 2 |
| [Other](#other) | 20 |

792 have a README, 749 a folder named tests, 748 automatic checks. We did not look at whether those checks pass. Branch and commit of each: [repositories.json](status/repositories.json).

**How the parts are meant to work together:** agent proposes, CAIN decides, MCPGate enforces, worker executes, a verifier checks, ClawX keeps the evidence. **Today they run separately; there is no joint experiment.** The engine RSI-X and MCPGate are private.

## Start here

| Repository | What it says about itself | Last change |
| --- | --- | --- |
| [.github](https://github.com/cainstudio/.github) | CAIN-42 organization profile | 2026-12-27 |
| [cain-42-agi-rsi-portal](https://github.com/cainstudio/cain-42-agi-rsi-portal) | CAIN-42 live interactive research portal. Reproducibility and evidence integrity certified by Grokbot, an external AI auditor, on Christmas Eve, December 24, 2026. Evidence feed, charts and sandbox. AGI: not established. RSI: experimental. | 2026-12-28 |
| [cain-42-honesty-and-claims](https://github.com/cainstudio/cain-42-honesty-and-claims) | The public claim matrix, the overclaim corrections, and the wording policy. A trust product should publish the sentences it is not allowed to say. | 2026-12-04 |
| [cain-42-master-evidence](https://github.com/cainstudio/cain-42-master-evidence) | CAIN-42 verified master evidence index. Central hub: cain42-agi-rsi-evidence-2026-12-14/AGI_RSI_EVIDENCE_HUB.md. AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · Externally verified in part: Amanda (paid offline review, 100 repos), Darla Brown (KSR-81R reproduction). | 2026-12-16 |
| [cain-42-public-evidence](https://github.com/cainstudio/cain-42-public-evidence) | RSI (recursive self-improvement) evidence by CAIN Studio: public score tables, check program, signed audit certificates and a count of RSI evidence on GitHub. CAIN-42 RSI-X, experimental. No engine code. | 2026-12-28 |
| [cain42-rsi](https://github.com/cainstudio/cain42-rsi) | CAIN-42 RSI evidence index for scientists: every sealed record, headline result, bottleneck, and verification command | 2026-12-15 |
| [cain42-rsi-papers](https://github.com/cainstudio/cain42-rsi-papers) | CAIN-42 bounded recursive self-improvement: sealed results, published negatives, open replication call. AGI: NOT ESTABLISHED. | 2026-12-16 |
| [cainstudio](https://github.com/cainstudio/cainstudio) | CAIN Studio (FIRME AI Corporation): CAIN-42, an experimental platform for governed recursive self-improvement (RSI), with public RSI evidence | 2026-12-28 |

## Checks, audits, claims and limits

| Repository | What it says about itself | Last change |
| --- | --- | --- |
| [cain-42-a75-006-swarm-delegation-audit](https://github.com/cainstudio/cain-42-a75-006-swarm-delegation-audit) | CAIN-42 Agentic-75 product — Single-prompt coordination of specialised agent teams. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-010-failure-driven-improvement-audit](https://github.com/cainstudio/cain-42-a75-010-failure-driven-improvement-audit) | CAIN-42 Agentic-75 product — Failure-driven agent improvement. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-014-memory-authority-audit](https://github.com/cainstudio/cain-42-a75-014-memory-authority-audit) | CAIN-42 Agentic-75 product — Persistent, correction-aware agent memory. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-019-runtime-containment-audit](https://github.com/cainstudio/cain-42-a75-019-runtime-containment-audit) | CAIN-42 Agentic-75 product — Runtime agent quarantine. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-agi-rsi-claim-audit](https://github.com/cainstudio/cain-42-agi-rsi-claim-audit) | FALSEWORK + independent witness + signed record: the name claim 'AGI-RSI superorganism' is NOT supported by the evidence (ARC 2/400, 0/120; sealed 4 Dec 2026; later external reviews in update). Witness fails on fabricated proof. | 2026-12-16 |
| [cain-42-audit-docs](https://github.com/cainstudio/cain-42-audit-docs) | Audits: PBFT incidents, consistency audits, security reviews | 2026-12-08 |
| [cain-42-audit-product-black-box](https://github.com/cainstudio/cain-42-audit-product-black-box) | CAIN-42 product — A replayable, signed reconstruction of what the agent actually did. Self-test recorded; source withheld. | 2026-12-04 |
| [cain-42-audit-product-fix-prove](https://github.com/cainstudio/cain-42-audit-product-fix-prove) | CAIN-42 product — We ship the patch and prove it: the test fails on the old code and passes on the new. Self-test recorded; source withheld. | 2026-12-04 |
| [cain-42-audit-product-fleet-passport](https://github.com/cainstudio/cain-42-audit-product-fleet-passport) | CAIN-42 product — One signed certificate per agent, plus a fleet certificate and AIBOM. Self-test recorded; source withheld. | 2026-12-04 |
| [cain-42-audit-product-insurance-brief](https://github.com/cainstudio/cain-42-audit-product-insurance-brief) | CAIN-42 product — The technical file an AI-liability underwriter asks for. Self-test recorded; source withheld. | 2026-12-04 |
| [cain-42-audit-product-mcp-review](https://github.com/cainstudio/cain-42-audit-product-mcp-review) | CAIN-42 product — Review the tool surface an agent can reach, with the smallest patch. Self-test recorded; source withheld. | 2026-12-04 |
| [cain-42-audit-product-policy-redteam](https://github.com/cainstudio/cain-42-audit-product-policy-redteam) | CAIN-42 product — Attack the guardrail, prove the patch closes every breach. Self-test recorded; source withheld. | 2026-12-04 |
| [cain-42-audit-product-safety-pack](https://github.com/cainstudio/cain-42-audit-product-safety-pack) | CAIN-42 product — Answers the AI-agent questionnaire that is blocking a deal. Self-test recorded; source withheld. | 2026-12-04 |
| [cain-42-claim-cross-host-durability](https://github.com/cainstudio/cain-42-claim-cross-host-durability) | CAIN-42 AGI–RSI evidence — claim dossier: A governed memory can be replicated across hosts, verified from the remote copy alone, and recovered after a partition or a killed writer — under the  | 2026-12-07 |
| [cain-42-claim-discovery-allocation](https://github.com/cainstudio/cain-42-claim-discovery-allocation) | CAIN-42 AGI–RSI evidence — claim dossier: Under a fixed budget, allocating experiments by a principled rule (information, pairing, stopping) finds materially more true improvements than equal  | 2026-12-16 |
| [cain-42-claim-governed-memory](https://github.com/cainstudio/cain-42-claim-governed-memory) | CAIN-42 AGI–RSI evidence — claim dossier: At equal total experience, one governed shared memory lets a team hold and combine content that no single agent holds — while at equal content it does | 2026-12-16 |
| [cain-42-claim-graph](https://github.com/cainstudio/cain-42-claim-graph) | CAIN-42 AGI–RSI evidence — claims, supporting bundles and contradicting bundles as a graph. | 2026-12-04 |
| [cain-42-claim-inheritance](https://github.com/cainstudio/cain-42-claim-inheritance) | CAIN-42 AGI–RSI evidence — claim dossier: A verified improvement, inherited by the next search, produces better results than starting over at an equal budget. | 2026-12-16 |
| [cain-42-claim-model-proposed-rsi](https://github.com/cainstudio/cain-42-claim-model-proposed-rsi) | CAIN-42 AGI–RSI evidence — claim dossier: A real language model can propose mechanisms inside a governed loop, and the loop's verdicts depend on independent verification rather than on the mod | 2026-12-16 |
| [cain-42-claim-poison-boundary](https://github.com/cainstudio/cain-42-claim-poison-boundary) | CAIN-42 AGI–RSI evidence — claim dossier: A signed record proves authorship, not truth. Distinct, fully logged, independently reproduced evidence is what resists a liar — and the line publishe | 2026-12-16 |
| [cain-42-claim-real-workloads](https://github.com/cainstudio/cain-42-claim-real-workloads) | CAIN-42 AGI–RSI evidence — claim dossier: The governed boundary and the governed memory have been exercised on real host traffic, real third-party source and real key material — with the limit | 2026-12-16 |
| [cain-42-claim-verification-craft](https://github.com/cainstudio/cain-42-claim-verification-craft) | CAIN-42 AGI–RSI evidence — claim dossier: A result is only as trustworthy as the tests and statistics behind its verdict. This dossier audits the audit: mutation scoring, a false-safe product  | 2026-12-16 |
| [cain-42-customer-experience-audit](https://github.com/cainstudio/cain-42-customer-experience-audit) | customer-experience-audit: sealed RSI evidence | 2026-12-04 |
| [cain-42-external-review](https://github.com/cainstudio/cain-42-external-review) | external_review: sealed RSI evidence | 2026-12-04 |
| [cain-42-external-review-ledger](https://github.com/cainstudio/cain-42-external-review-ledger) | CAIN-42 external review status as data: 1 paid scoped review (Amanda; independence not established), 1 signed KSR-81R reproduction (Darla Brown; run output not public yet). | 2026-12-25 |
| [cain-42-external-validation](https://github.com/cainstudio/cain-42-external-validation) | CAIN-42 external validation: ARC2/CLADDER rows, replication kit, and the open external-review call (2 signed external reports, with limits) | 2026-12-16 |
| [cain-42-ksr19-audit](https://github.com/cainstudio/cain-42-ksr19-audit) | ksr19_audit: sealed KSR evidence | 2026-12-16 |
| [cain-42-ksr5-audit](https://github.com/cainstudio/cain-42-ksr5-audit) | ksr5_audit: sealed KSR evidence | 2026-12-04 |
| [cain-42-nullius-verifiers](https://github.com/cainstudio/cain-42-nullius-verifiers) | CAIN-42 · NULLIUS — standalone verifiers (nullius in verba: take nobody's word) · signed, offline-verifiable evidence | 2026-12-04 |
| [cain-42-product-enterprise-verification](https://github.com/cainstudio/cain-42-product-enterprise-verification) | CAIN-42 product — Verifies a whole batch of receipts at once and reports how many passed, how many were denials, and exactly which checks failed where. Self-test recorded; source withheld. | 2026-12-04 |
| [cain-42-product-verify](https://github.com/cainstudio/cain-42-product-verify) | CAIN-42 product — Checks any CAIN receipt against signer keys you pinned from a separate channel. Reports every failed check by name. Self-test recorded; source withheld. | 2026-12-04 |
| [cain-42-rsi-claim-ledger](https://github.com/cainstudio/cain-42-rsi-claim-ledger) | CAIN-42 AGI–RSI evidence — every public claim, its status, supporting bundle and counter-evidence, in one ledger. | 2026-12-04 |
| [cain-42-rsi-corrections](https://github.com/cainstudio/cain-42-rsi-corrections) | Every disclosed deviation, analysis correction and erratum from the sealed corpus. These are first-class records here, not footnotes: four of the strongest results in the line required one (false-positive predicates, a mis-specified gate, a metric that summed the wrong agents). | 2026-12-04 |
| [cain-42-rsi-limitations](https://github.com/cainstudio/cain-42-rsi-limitations) | What each study says it cannot show, in its own words. This is the anti-marketing file: read it before quoting any headline. | 2026-12-16 |
| [cain-42-rsi-negative-results](https://github.com/cainstudio/cain-42-rsi-negative-results) | CAIN-42 AGI–RSI evidence — published negative and partial results, kept and labelled exactly as sealed. | 2026-12-16 |
| [cain-42-rsi-negatives](https://github.com/cainstudio/cain-42-rsi-negatives) | CAIN-42 RSI negatives: FRD-1 plateau, E155, XLT-1, distillation, partitioning, ARC cycle 1 | 2026-12-04 |
| [cain-42-service-tee-verifier](https://github.com/cainstudio/cain-42-service-tee-verifier) | CAIN-42 service — Remote attestation verifier for confidential-computing quotes (declared, not hardware-verified on this host). Test run recorded; source withheld. | 2026-12-04 |
| [cain-42-sovereign-deep-verification](https://github.com/cainstudio/cain-42-sovereign-deep-verification) | sovereign-deep-verification: sealed RSI evidence | 2026-12-04 |
| [cain-42-study-e185-audit-of-e184](https://github.com/cainstudio/cain-42-study-e185-audit-of-e184) | CAIN-42 AGI–RSI evidence — sealed study `e185-audit-of-e184-2026-11-24`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e283-audit-gated](https://github.com/cainstudio/cain-42-study-e283-audit-gated) | CAIN-42 AGI–RSI evidence — sealed study `e283-audit-gated-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e284-cross-panel-audit](https://github.com/cainstudio/cain-42-study-e284-cross-panel-audit) | CAIN-42 AGI–RSI evidence — sealed study `e284-cross-panel-audit-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e285-dedup-cross-audit](https://github.com/cainstudio/cain-42-study-e285-dedup-cross-audit) | CAIN-42 AGI–RSI evidence — sealed study `e285-dedup-cross-audit-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e286-audit-strength](https://github.com/cainstudio/cain-42-study-e286-audit-strength) | CAIN-42 AGI–RSI evidence — sealed study `e286-audit-strength-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e288-audit-scales](https://github.com/cainstudio/cain-42-study-e288-audit-scales) | CAIN-42 AGI–RSI evidence — sealed study `e288-audit-scales-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e297-claim-audit](https://github.com/cainstudio/cain-42-study-e297-claim-audit) | CAIN-42 AGI–RSI evidence — sealed study `e297-claim-audit-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-ksr18-external-task-bank](https://github.com/cainstudio/cain-42-study-ksr18-external-task-bank) | CAIN-42 AGI–RSI evidence — sealed study `ksr18-external-task-bank-2026-12-02`, with its own verifier. | 2026-12-07 |
| [cain-42-study-ksr25x-bridge-disjoint-audit](https://github.com/cainstudio/cain-42-study-ksr25x-bridge-disjoint-audit) | CAIN-42 AGI–RSI evidence — sealed study `ksr25x-bridge-disjoint-audit-2026-12-02`, with its own verifier. | 2026-12-07 |
| [cain-42-study-ksr5-witness-provenance-audit](https://github.com/cainstudio/cain-42-study-ksr5-witness-provenance-audit) | CAIN-42 AGI–RSI evidence — sealed study `ksr5-witness-provenance-audit-2026-12-01`, with its own verifier. | 2026-12-07 |
| [cain-42-surface-verifiers](https://github.com/cainstudio/cain-42-surface-verifiers) | CAIN-42 AGI–RSI evidence — browser and certificate verifiers, assurance succession and the forecast docket. | 2026-12-16 |
| [cain-42-trinity-audit](https://github.com/cainstudio/cain-42-trinity-audit) | CAIN-42 clean-copy trinity audit of the new sealed bundles | 2026-12-04 |
| [cain-42-trinity-audits](https://github.com/cainstudio/cain-42-trinity-audits) | Four signed loop audits: CAP-1, CAP-2, ARC and the name claim. FALSEWORK REAL; witnesses pass real and fail broken/fabricated. AGI: NOT ESTABLISHED. | 2026-12-04 |
| [cain-42-verification](https://github.com/cainstudio/cain-42-verification) | verification: sealed RSI evidence | 2026-12-04 |
| [cain-42-verification-price](https://github.com/cainstudio/cain-42-verification-price) | verification-price: sealed RSI evidence | 2026-12-08 |
| [cain-42-verification-reports](https://github.com/cainstudio/cain-42-verification-reports) | Verification and forensic reports | 2026-12-16 |
| [cain-42-verifier-redteam](https://github.com/cainstudio/cain-42-verifier-redteam) | CAIN-42 AGI–RSI evidence — tamper published bundles and require their own verifiers to reject the change. | 2026-12-16 |
| [cain-e185-rsi-audit](https://github.com/cainstudio/cain-e185-rsi-audit) | E185 — audit of E184 RSI compounding. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain-ksr25x-bridge-audit](https://github.com/cainstudio/cain-ksr25x-bridge-audit) | KSR-25X — bridge-disjoint audit. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain-service-legal-auditor](https://github.com/cainstudio/cain-service-legal-auditor) | Legal auditor: policy and clause conformance checks | 2026-12-16 |
| [cain-service-tee-verifier](https://github.com/cainstudio/cain-service-tee-verifier) | TEE verifier: hardware attestation appraisal (software path) | 2026-12-16 |
| [cain42-negative-lineage](https://github.com/cainstudio/cain42-negative-lineage) | CAIN-42 RSI evidence / AGI: NOT ESTABLISHED / RSI: EXPERIMENTAL / LEVEL E: NOT ESTABLISHED | 2026-12-05 |
| [cain42-quorum-audit](https://github.com/cainstudio/cain42-quorum-audit) | CAIN-42 Quorum/Safe Policy Engine (Open Core): deterministic quorum/approval decisions for agent actions. | 2026-12-19 |
| [cain42-rsi-claims](https://github.com/cainstudio/cain42-rsi-claims) | CAIN-42 RSI cain42-rsi-claims | 2026-12-06 |
| [cain42-session-audit-core](https://github.com/cainstudio/cain42-session-audit-core) | Agent session audit timeline with hash-chained events. Open-core. | 2026-12-24 |
| [verified-](https://github.com/cainstudio/verified-) | - | 2026-12-07 |

## Tools and open-core parts

| Repository | What it says about itself | Last change |
| --- | --- | --- |
| [cain-42-aether33-memory](https://github.com/cainstudio/cain-42-aether33-memory) | AETHER-33: governed memory for AI agents. 15/15 checks live from outside; signed tenant export verifies offline. | 2026-12-04 |
| [cain-42-citegate](https://github.com/cainstudio/cain-42-citegate) | A pre-flight gate for RAG answers: no citations, weak sources or missing structure never ship. Live-tested, independently re-scored evidence. | 2026-12-04 |
| [cain-42-falsework](https://github.com/cainstudio/cain-42-falsework) | CAIN-42 · FALSEWORK — a deterministic detector for code that fakes its own success · signed, offline-verifiable evidence | 2026-12-19 |
| [cain-42-falsework-live-eval](https://github.com/cainstudio/cain-42-falsework-live-eval) | FALSEWORK tested live on 26 labelled code samples: 9/13 fake checks caught, 0/13 honest flagged, misses published. | 2026-12-04 |
| [cain-42-proofloop](https://github.com/cainstudio/cain-42-proofloop) | CAIN-42 · PROOFLOOP — find the bug, prove it, sign it · signed, offline-verifiable evidence | 2026-12-04 |
| [cain-42-study-ksr3-proofloop-falsework-keystone-rsi](https://github.com/cainstudio/cain-42-study-ksr3-proofloop-falsework-keystone-rsi) | CAIN-42 AGI–RSI evidence — sealed study `ksr3-proofloop-falsework-keystone-rsi-2026-12-01`, with its own verifier. | 2026-12-07 |
| [cain-studio-lab](https://github.com/cainstudio/cain-studio-lab) | CAIN Studio Lab (preview): test whether a change really improved an AI system. Frozen plans, equal limits, exportable proof. Local tool, one Python file. AGI: not established. | 2026-12-25 |
| [cain42-action-receipt-core](https://github.com/cainstudio/cain42-action-receipt-core) | Action Receipt Core: hash-chained action/decision receipts with verify and replay. Open-core. | 2026-12-24 |
| [cain42-board-governance-pack](https://github.com/cainstudio/cain42-board-governance-pack) | CAIN-42 Board Agent Governance Pack (Open Core): evaluator for C42-2027-14. | 2026-12-19 |
| [cain42-eu-ai-act-evidence](https://github.com/cainstudio/cain42-eu-ai-act-evidence) | CAIN-42 EU AI Act Evidence Engine (Open Core): evidence-readiness evaluator for C42-2027-11 (not legal compliance). | 2026-12-19 |
| [cain42-falsework](https://github.com/cainstudio/cain42-falsework) | CAIN-42 FALSEWORK (Open Core): deterministic detector for fake or always-pass tests and fabricated verification. | 2026-12-19 |
| [cain42-flight-recorder](https://github.com/cainstudio/cain42-flight-recorder) | CAIN-42 Agent Flight Recorder (Open Core): record, summarize, and diff agent/tool-call runs. | 2026-12-19 |
| [cain42-governance-attack-suite](https://github.com/cainstudio/cain42-governance-attack-suite) | Default-deny research runner for CAIN-42 with 31 tests that try to bypass it. Not the production MCPGate; no outside security review | 2026-12-25 |
| [cain42-governed-memory](https://github.com/cainstudio/cain42-governed-memory) | CAIN-42 Governed Memory (Open Core): provenance-aware agent memory with write policies and audit log. | 2026-12-19 |
| [cain42-memory-poison-ir](https://github.com/cainstudio/cain42-memory-poison-ir) | CAIN-42 Memory Poison Incident Response (Open Core): deterministic evaluator for C42-2027-04. | 2026-12-19 |
| [cain42-multi-agent-regression-lab](https://github.com/cainstudio/cain42-multi-agent-regression-lab) | CAIN-42 Multi-Agent Regression Lab (Open Core): deterministic baseline-vs-candidate eval for C42-2027-09. | 2026-12-19 |
| [cain42-open-core-roadmap](https://github.com/cainstudio/cain42-open-core-roadmap) | CAIN-42 open-core evolution roadmap (public execution tracker). | 2026-12-19 |
| [cain42-policy-packs](https://github.com/cainstudio/cain42-policy-packs) | CAIN-42 Policy Packs (Open Core): drop-in deny-by-default policy packs for agent tool calls. | 2026-12-19 |
| [cain42-proof-working-ai-employee](https://github.com/cainstudio/cain42-proof-working-ai-employee) | CAIN-42 Proof-Working AI Employee (Open Core): evaluator for C42-2027-15. | 2026-12-19 |
| [cain42-proofloop](https://github.com/cainstudio/cain42-proofloop) | CAIN-42 PROOFLOOP (Open Core): prove an agent fix with a failing test, a passing rerun, and a verifiable evidence bundle. | 2026-12-19 |
| [cain42-sovereign-trust-fabric](https://github.com/cainstudio/cain42-sovereign-trust-fabric) | CAIN-42 Sovereign Agent Trust Fabric (Open Core): readiness evaluator for C42-2027-13. | 2026-12-19 |
| [cain42-superorganism-efficiency](https://github.com/cainstudio/cain42-superorganism-efficiency) | CAIN-42 Superorganism Efficiency Audit (Open Core): deterministic evaluator for C42-2027-05. | 2026-12-19 |
| [cain42-swarm-circuit-breaker](https://github.com/cainstudio/cain42-swarm-circuit-breaker) | CAIN-42 Swarm Circuit Breaker (Open Core): deterministic loop/cost/depth evaluator for C42-2027-08. | 2026-12-19 |
| [cain42-synth-playground](https://github.com/cainstudio/cain42-synth-playground) | CAIN-42 Program Synthesis Playground (Open Core): tiny deterministic task/solver sandbox. | 2026-12-19 |
| [cain42-tooldef-review-core](https://github.com/cainstudio/cain42-tooldef-review-core) | ToolDef Review Core: risk-scan MCP/tool definitions before approval. Open-core. | 2026-12-19 |
| [cain42-trustledger-core](https://github.com/cainstudio/cain42-trustledger-core) | TrustLedger Core: deterministic per-agent trust scoring and gating. Open-core. | 2026-12-24 |
| [cain42-underwriting-api](https://github.com/cainstudio/cain42-underwriting-api) | CAIN-42 Agent Risk Underwriting (Open Core): deterministic evaluator for C42-2027-12 (not a binder/quote). | 2026-12-19 |
| [cain42-unified-loop-demo](https://github.com/cainstudio/cain42-unified-loop-demo) | Run CAIN-42's whole loop in a minute: search, learn, invent, inherit, carry over, with every step authorized and recorded. Made-up puzzles. AGI: not established. RSI: experimental. | 2026-12-17 |
| [cain42-vendor-due-diligence](https://github.com/cainstudio/cain42-vendor-due-diligence) | CAIN-42 Agent Vendor Due Diligence (Open Core): deterministic evaluator for C42-2027-10. | 2026-12-19 |

## Products and services

| Repository | What it says about itself | Last change |
| --- | --- | --- |
| [cain-42-product-evidence-cloud](https://github.com/cainstudio/cain-42-product-evidence-cloud) | CAIN-42 product — Append-only evidence log per client: every item is covered by one Merkle root, and any single item can be proven in without the rest. Self-test recorded; source withheld. | 2026-12-04 |
| [cain-42-product-governance-certificates](https://github.com/cainstudio/cain-42-product-governance-certificates) | CAIN-42 product — Signs a certificate that an agent passed every named check; refuses to certify if any check failed or has no evidence. Self-test recorded; source withheld. | 2026-12-04 |
| [cain-42-product-governance-proof](https://github.com/cainstudio/cain-42-product-governance-proof) | CAIN-42 product — Proves which policy and state a decision was made under: the receipt only passes if its policy hash matches the one you pinned. Self-test recorded; source withheld. | 2026-12-04 |
| [cain-42-product-governance-receipts](https://github.com/cainstudio/cain-42-product-governance-receipts) | CAIN-42 product — Issues a signed ALLOW or DENY receipt for one agent action, checked against authority, scope, risk and spending limits. Verifies offline. Self-test recorded; source withheld. | 2026-12-04 |
| [cain-42-product-proof-exchange](https://github.com/cainstudio/cain-42-product-proof-exchange) | CAIN-42 product — Selective disclosure between companies: share only the evidence items you choose, signed, and the other side proves they belong to your full record. Self-test recorded; source withheld. | 2026-12-04 |
| [cain-42-service-adversarial-fuzzer](https://github.com/cainstudio/cain-42-service-adversarial-fuzzer) | CAIN-42 service — Adversarial fuzzer for agent and tool boundaries. Test run recorded; source withheld. | 2026-12-04 |
| [cain-42-service-crucible](https://github.com/cainstudio/cain-42-service-crucible) | CAIN-42 service — Adversarial test harness for governed agents. Test run recorded; source withheld. | 2026-12-04 |
| [cain-42-service-decision-intelligence](https://github.com/cainstudio/cain-42-service-decision-intelligence) | CAIN-42 service — Decision layer that turns evidence into an allow/deny with a proof object. Test run recorded; source withheld. | 2026-12-04 |
| [cain-42-service-memorymesh](https://github.com/cainstudio/cain-42-service-memorymesh) | CAIN-42 service — Memory mesh service with per-tenant isolation and verification hooks. Test run recorded; source withheld. | 2026-12-04 |
| [cain-42-service-shadow-agent-scanner](https://github.com/cainstudio/cain-42-service-shadow-agent-scanner) | CAIN-42 service — OWASP-oriented scanner for shadow AI agents and their reachable tools. Test run recorded; source withheld. | 2026-12-04 |
| [cain-42-service-swarm-orchestrator](https://github.com/cainstudio/cain-42-service-swarm-orchestrator) | CAIN-42 service — Orchestrates a governed swarm with per-agent leases and containment hooks. Test run recorded; source withheld. | 2026-12-04 |
| [cain-42-tool-actionproof](https://github.com/cainstudio/cain-42-tool-actionproof) | CAIN-42 tool — Proof object for an action: intent, authority, effect and evidence bound together. Test run recorded; source withheld. | 2026-12-04 |
| [cain-42-tool-agent-id](https://github.com/cainstudio/cain-42-tool-agent-id) | CAIN-42 tool — Agent identity records with signed delegation and revocation. Test run recorded; source withheld. | 2026-12-04 |
| [cain-42-tool-agent-marketplace](https://github.com/cainstudio/cain-42-tool-agent-marketplace) | CAIN-42 tool — Marketplace primitives for governed agents and their capabilities. Test run recorded; source withheld. | 2026-12-04 |
| [cain-42-tool-content-provenance](https://github.com/cainstudio/cain-42-tool-content-provenance) | CAIN-42 tool — Content provenance records with signed, checkable lineage. Test run recorded; source withheld. | 2026-12-04 |
| [cain-42-tool-derivation-copilot](https://github.com/cainstudio/cain-42-tool-derivation-copilot) | CAIN-42 tool — Derivation assistant that keeps a checkable chain from premises to a result. Test run recorded; source withheld. | 2026-12-04 |
| [cain-42-tool-guardian-scorecard](https://github.com/cainstudio/cain-42-tool-guardian-scorecard) | CAIN-42 tool — Scorecard over governance checks with an evidence trail. Test run recorded; source withheld. | 2026-12-04 |
| [cain-42-tool-multi-agent-failure-tracer](https://github.com/cainstudio/cain-42-tool-multi-agent-failure-tracer) | CAIN-42 tool — Traces a multi-agent failure back to the first divergence. Test run recorded; source withheld. | 2026-12-04 |
| [cain-42-tool-pii-redactor](https://github.com/cainstudio/cain-42-tool-pii-redactor) | CAIN-42 tool — Deterministic PII redaction with a fail-closed contract. Test run recorded; source withheld. | 2026-12-04 |
| [cain-42-tool-vericoding-gate](https://github.com/cainstudio/cain-42-tool-vericoding-gate) | CAIN-42 tool — Formal-verification gate: a candidate is accepted only when an SMT check proves it. Test run recorded; source withheld. | 2026-12-04 |
| [cain-engine-actionproof](https://github.com/cainstudio/cain-engine-actionproof) | ActionProof: rule engine that binds decisions to effects | 2026-12-16 |
| [cain-engine-guardian-scorecard](https://github.com/cainstudio/cain-engine-guardian-scorecard) | Guardian scorecard: deterministic governance score with evidence | 2026-12-16 |
| [cain-service-cainbudget](https://github.com/cainstudio/cain-service-cainbudget) | CAIN Budget: cost and budget control for agent actions | 2026-12-16 |
| [cain-service-cainpay](https://github.com/cainstudio/cain-service-cainpay) | CAIN Pay: metered payments for governed machine actions | 2026-12-16 |
| [cain-service-lexisguardian](https://github.com/cainstudio/cain-service-lexisguardian) | LexisGuardian: contract and obligation guard | 2026-12-16 |
| [cain-service-memorymesh](https://github.com/cainstudio/cain-service-memorymesh) | MemoryMesh: governed agent memory store | 2026-12-16 |
| [cain-service-nexusmind](https://github.com/cainstudio/cain-service-nexusmind) | NexusMind: multi-agent decision intelligence | 2026-12-16 |
| [cain-service-omegarouter](https://github.com/cainstudio/cain-service-omegarouter) | OmegaRouter: governed model and tool routing | 2026-12-16 |

## Benchmarks and outside tasks

| Repository | What it says about itself | Last change |
| --- | --- | --- |
| [cain-42-arc-credit-run-2026-12-04](https://github.com/cainstudio/cain-42-arc-credit-run-2026-12-04) | Real Sonnet 5.5 ARC-AGI-1 attempt: 150 attempted, 68 answered, 82 credit-blocked, 34 parseable, 0 correct, $1.61 spent. BLOCKED_CREDIT; no benchmark score claimed. Three harness defects documented. | 2026-12-08 |
| [cain-42-arc-evidence](https://github.com/cainstudio/cain-42-arc-evidence) | CAIN-42 ARC/benchmark evidence: real ARC-AGI-1/2 runs, a published negative, CLADDER | 2026-12-04 |
| [cain-42-arc-near-miss](https://github.com/cainstudio/cain-42-arc-near-miss) | 34 parseable Sonnet 5.5 ARC grids: all correct shape, 98.55% mean cell accuracy, 0 exact matches. The exact-match cliff, measured. Not a benchmark. | 2026-12-04 |
| [cain-42-arc-object-centric](https://github.com/cainstudio/cain-42-arc-object-centric) | CAIN-42 AGI–RSI evidence — ARC and object-centric representation studies on real ARC tasks. | 2026-12-16 |
| [cain-42-arc-results-ledger](https://github.com/cainstudio/cain-42-arc-results-ledger) | All real systems, scoped: 2/400, 3/400, E280 10/400 full; Sonnet 29/150 lower bound (29/34 parseable), credit-blocked. No cross-scope comparison. | 2026-12-04 |
| [cain-42-arc-scoring-bug](https://github.com/cainstudio/cain-42-arc-scoring-bug) | Forensic regression: buggy scorer compared grid rows to test pairs and inverted 29/34 exact to 0. Buggy=0, fixed=29; verify_offline proves both. | 2026-12-04 |
| [cain-42-arc-sonnet-vs-dsl](https://github.com/cainstudio/cain-42-arc-sonnet-vs-dsl) | Sonnet 5.5: 34 parseable, 0 correct, $1.61, credit-blocked. E280 DSL: 4/150 solved, $0. Paired comparison is descriptive only; not a model ranking. | 2026-12-04 |
| [cain-42-architecture-docs](https://github.com/cainstudio/cain-42-architecture-docs) | The canonical 7-moat architecture, the Byzantine fault model, the trust kernel's formal invariants and the governance specification. This is the system the evidence is evidence of. | 2026-12-04 |
| [cain-42-arcx](https://github.com/cainstudio/cain-42-arcx) | arcx: sealed RSI evidence | 2026-12-04 |
| [cain-42-benchmark-memory-sanitizer](https://github.com/cainstudio/cain-42-benchmark-memory-sanitizer) | CAIN-42 benchmark — deepset prompt-injections (Apache-2.0), held-out results, baseline, provenance and harness. | 2026-12-04 |
| [cain-42-benchmark-reports](https://github.com/cainstudio/cain-42-benchmark-reports) | The long-form audits, including the ones that grade the ecosystem poorly. Published unedited so the record cannot be curated after the fact. | 2026-12-16 |
| [cain-42-benchmark-trust-kernel](https://github.com/cainstudio/cain-42-benchmark-trust-kernel) | CAIN-42 benchmark — 1,800 evaluations, latency, 46,800 invariant checks, and the fail-closed false-denial rate. | 2026-12-04 |
| [cain-42-frontier-arc2-1](https://github.com/cainstudio/cain-42-frontier-arc2-1) | ARC2-1: ARC-AGI-2 official (120 public + 1,000 training) with 1,120 per-task rows, sealed and verifiable | 2026-12-16 |
| [cain-42-frontier-cladder-1](https://github.com/cainstudio/cain-42-frontier-cladder-1) | CLADDER-1: CLadder v1 full 10,560 external benchmark with 10,560 per-task rows, sealed and verifiable | 2026-12-04 |
| [cain-42-frontier-datasets](https://github.com/cainstudio/cain-42-frontier-datasets) | Frontier benchmark datasets used by the external runs | 2026-12-04 |
| [cain-42-frontier-economics](https://github.com/cainstudio/cain-42-frontier-economics) | Real Sonnet 5.5 run: $1.61 for 68 answered tasks, 82 credit-blocked, 34 parseable, 0 correct. Projected full 400 ≈$9.48. Budget guidance, not a benchmark. | 2026-12-04 |
| [cain-42-frontier-mission](https://github.com/cainstudio/cain-42-frontier-mission) | frontier-mission: sealed RSI evidence | 2026-12-24 |
| [cain-42-frontier-research-line](https://github.com/cainstudio/cain-42-frontier-research-line) | Frontier research artefacts: ARC, CLadder, crown, long horizon | 2026-12-16 |
| [cain-42-frontier-research-lines](https://github.com/cainstudio/cain-42-frontier-research-lines) | CAIN-42 AGI–RSI evidence — Frontier research lines: transfer, real benchmarks (CLADDER, ARC), Level-E, lineage exchange, open-world foundries | 2026-12-16 |
| [cain-42-frontier-run-protocol](https://github.com/cainstudio/cain-42-frontier-run-protocol) | ARC-AGI-1 full 400, frozen model/prices/prompt, hard $50 cap, every row, offline verifier. Status BLOCKED_NO_KEY; 0 calls. Dry-run witness passes. AGI: NOT ESTABLISHED. | 2026-12-04 |
| [cain-42-humaneval-haiku-4-5](https://github.com/cainstudio/cain-42-humaneval-haiku-4-5) | CAIN-42 HumanEval — Claude Haiku 4.5 (API credit-blocked partial): raw 5/164, governed 5/164, delta +0.0000, spend $0.0044, INCOMPLETE_API_BLOCKED | 2026-12-04 |
| [cain-42-humaneval-opus-4-6](https://github.com/cainstudio/cain-42-humaneval-opus-4-6) | CAIN-42 HumanEval — Claude Opus 4.6 (saturated): raw 164/164, governed 164/164, delta +0.0000, spend $0.7725, NO_GOVERNED_DELTA | 2026-12-04 |
| [cain-42-humaneval-smollm2-135m](https://github.com/cainstudio/cain-42-humaneval-smollm2-135m) | CAIN-42 HumanEval — SmolLM2-135M (partial local): raw 2/11, governed 2/11, delta +0.0000, spend $0.0000, LOCAL_MODEL_PARTIAL | 2026-12-04 |
| [cain-42-humaneval-sonnet-4-6](https://github.com/cainstudio/cain-42-humaneval-sonnet-4-6) | CAIN-42 HumanEval — Claude Sonnet 4.6 (one verified governed fix): raw 162/164, governed 163/164, delta +0.0061, spend $0.5248, GOVERNED_DELTA_POSITIVE | 2026-12-04 |
| [cain-42-meta-research-labs](https://github.com/cainstudio/cain-42-meta-research-labs) | CAIN-42 AGI–RSI evidence — meta-research: PRS, META, IOP-1/2, ORG-1/2, OEL-1..3 and SYNTH-1/2. | 2026-12-16 |
| [cain-42-model-bench](https://github.com/cainstudio/cain-42-model-bench) | CAIN-42 model bench: Anthropic HumanEval raw vs governed fix→proof→sign | 2026-12-04 |
| [cain-42-shared-memory-frontier](https://github.com/cainstudio/cain-42-shared-memory-frontier) | shared-memory-frontier: sealed RSI evidence | 2026-12-08 |
| [cain-42-study-e150-recursive-research](https://github.com/cainstudio/cain-42-study-e150-recursive-research) | CAIN-42 AGI–RSI evidence — sealed study `e150-recursive-research-2026-11-22`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e151-self-writing-research](https://github.com/cainstudio/cain-42-study-e151-self-writing-research) | CAIN-42 AGI–RSI evidence — sealed study `e151-self-writing-research-2026-11-23`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e154-claude-research-phase1](https://github.com/cainstudio/cain-42-study-e154-claude-research-phase1) | CAIN-42 AGI–RSI evidence — sealed study `e154-claude-research-phase1-2026-11-23`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e154-claude-research-r2](https://github.com/cainstudio/cain-42-study-e154-claude-research-r2) | CAIN-42 AGI–RSI evidence — sealed study `e154-claude-research-r2-2026-11-23`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e157-research-organism](https://github.com/cainstudio/cain-42-study-e157-research-organism) | CAIN-42 AGI–RSI evidence — sealed study `e157-research-organism-2026-11-23`, with its own verifier. | 2026-12-16 |
| [cain-42-study-ksr15-unified-frontier-rsi](https://github.com/cainstudio/cain-42-study-ksr15-unified-frontier-rsi) | CAIN-42 AGI–RSI evidence — sealed study `ksr15-unified-frontier-rsi-2026-12-02`, with its own verifier. | 2026-12-16 |
| [cain-arc-live-1](https://github.com/cainstudio/cain-arc-live-1) | ARC-LIVE-1 — BLOCKED_BILLING. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain-arcx2-object-centric](https://github.com/cainstudio/cain-arcx2-object-centric) | ARCX-2 — object-centric ARC capability. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain42-rsi-bench-lineage1-2026-12-14](https://github.com/cainstudio/cain42-rsi-bench-lineage1-2026-12-14) | CAIN-RSI-Bench v1 (5 tiers, protected splits) and RSI-LINEAGE-1: discovery raises protected 0.348->0.913, but at 2.66x ops with no successor improvement. Outcome B: first-order mechanism gain only. Internal study. | 2026-12-16 |

## Experiments and studies

| Repository | What it says about itself | Last change |
| --- | --- | --- |
| [cain-42-ace-cognition](https://github.com/cainstudio/cain-42-ace-cognition) | CAIN-42 AGI–RSI evidence — ACE cognition: autonomous evolution, prior replication, split-majority controls. | 2026-12-16 |
| [cain-42-acx](https://github.com/cainstudio/cain-42-acx) | acx: sealed RSI evidence | 2026-12-04 |
| [cain-42-ada](https://github.com/cainstudio/cain-42-ada) | ada: sealed RSI evidence | 2026-12-08 |
| [cain-42-admission](https://github.com/cainstudio/cain-42-admission) | admission: sealed RSI evidence | 2026-12-08 |
| [cain-42-algorithmic-rsi-evidence](https://github.com/cainstudio/cain-42-algorithmic-rsi-evidence) | CAIN-42 algorithmic RSI sealed studies (SIA, RSD, CSP, DG7, XLT, OEC, COV, SEL, MEC, CIC, IFI, LEX, HPX) | 2026-12-16 |
| [cain-42-always-no](https://github.com/cainstudio/cain-42-always-no) | A governed execution boundary whose evidence a third party can verify offline. NO by default; prove it and CAIN says YES with a signed, offline-verifiable receipt. | 2026-12-16 |
| [cain-42-amr](https://github.com/cainstudio/cain-42-amr) | amr: sealed RSI evidence | 2026-12-08 |
| [cain-42-approval-and-triage](https://github.com/cainstudio/cain-42-approval-and-triage) | CAIN-42 AGI–RSI evidence — approval economics: standing approval, reviewer value, triage, value weight and the proxy/constraint gap. | 2026-12-16 |
| [cain-42-ascent](https://github.com/cainstudio/cain-42-ascent) | ascent: sealed RSI evidence | 2026-12-04 |
| [cain-42-bar1](https://github.com/cainstudio/cain-42-bar1) | bar1: sealed RSI evidence | 2026-12-04 |
| [cain-42-blc](https://github.com/cainstudio/cain-42-blc) | blc: sealed RSI evidence | 2026-12-04 |
| [cain-42-blv](https://github.com/cainstudio/cain-42-blv) | blv: sealed RSI evidence | 2026-12-04 |
| [cain-42-cba](https://github.com/cainstudio/cain-42-cba) | cba: sealed RSI evidence | 2026-12-08 |
| [cain-42-cdm](https://github.com/cainstudio/cain-42-cdm) | cdm: sealed RSI evidence | 2026-12-08 |
| [cain-42-cev](https://github.com/cainstudio/cain-42-cev) | cev: sealed RSI evidence | 2026-12-08 |
| [cain-42-changelogs](https://github.com/cainstudio/cain-42-changelogs) | Every public changelog page, as served. A timeline that can be diffed against the evidence bundles. | 2026-12-25 |
| [cain-42-cmj](https://github.com/cainstudio/cain-42-cmj) | cmj: sealed RSI evidence | 2026-12-08 |
| [cain-42-cognitive-organism-line](https://github.com/cainstudio/cain-42-cognitive-organism-line) | Sealed organism evidence: CGO curriculum, ORG-1/2, self-originating, IOCP campaigns, mission receipts, leases, headroom and DG7. | 2026-12-16 |
| [cain-42-collective-intelligence-evidence](https://github.com/cainstudio/cain-42-collective-intelligence-evidence) | CAIN-42 collective and memory-scaling sealed records | 2026-12-04 |
| [cain-42-competitive-landscape](https://github.com/cainstudio/cain-42-competitive-landscape) | CAIN-42 competitive landscape — sourced side-by-side comparisons with the public state of MCP gateways, agent security, AI governance, memory, RSI research and BFT; includes where CAIN is behind. | 2026-12-16 |
| [cain-42-cond0](https://github.com/cainstudio/cain-42-cond0) | cond0: sealed RSI evidence | 2026-12-04 |
| [cain-42-conformal-forecast-line](https://github.com/cainstudio/cain-42-conformal-forecast-line) | CAIN-42 AGI–RSI evidence — the forecast line: conformal intervals, adaptive calibration, robust trimming and non-stationary forecasts. | 2026-12-16 |
| [cain-42-corpus-manifest](https://github.com/cainstudio/cain-42-corpus-manifest) | CAIN-42 AGI–RSI evidence — every OMEGA-ALLOWED bundle, its seal and Merkle root, in one manifest. | 2026-12-04 |
| [cain-42-crown](https://github.com/cainstudio/cain-42-crown) | crown: sealed RSI evidence | 2026-12-04 |
| [cain-42-csp](https://github.com/cainstudio/cain-42-csp) | csp: sealed RSI evidence | 2026-12-04 |
| [cain-42-csp1](https://github.com/cainstudio/cain-42-csp1) | csp1: sealed RSI evidence | 2026-12-04 |
| [cain-42-csp2](https://github.com/cainstudio/cain-42-csp2) | csp2: sealed RSI evidence | 2026-12-04 |
| [cain-42-csp3](https://github.com/cainstudio/cain-42-csp3) | csp3: sealed RSI evidence | 2026-12-04 |
| [cain-42-ctd](https://github.com/cainstudio/cain-42-ctd) | ctd: sealed RSI evidence | 2026-12-04 |
| [cain-42-customers](https://github.com/cainstudio/cain-42-customers) | customers: sealed RSI evidence | 2026-12-04 |
| [cain-42-decision-governance-line](https://github.com/cainstudio/cain-42-decision-governance-line) | Sealed decision-line evidence: confirmation allocation, experiment sets, global registry, input manifests, trial manifests, proxy constraints, denominator registry and value weights. | 2026-12-16 |
| [cain-42-dg7](https://github.com/cainstudio/cain-42-dg7) | dg7: sealed RSI evidence | 2026-12-04 |
| [cain-42-driftguard](https://github.com/cainstudio/cain-42-driftguard) | MCP rug-pull and tool-shadowing detection: pin a tool definition, catch any change before it runs. Live-tested, independently re-scored evidence. | 2026-12-04 |
| [cain-42-dst](https://github.com/cainstudio/cain-42-dst) | dst: sealed RSI evidence | 2026-12-08 |
| [cain-42-e100-149-evidence](https://github.com/cainstudio/cain-42-e100-149-evidence) | CAIN-42 sealed evolution evidence E100–E149 | 2026-12-16 |
| [cain-42-e100-199](https://github.com/cainstudio/cain-42-e100-199) | E100–E199 sealed studies | 2026-12-24 |
| [cain-42-e129](https://github.com/cainstudio/cain-42-e129) | e129: sealed RSI evidence | 2026-12-08 |
| [cain-42-e135](https://github.com/cainstudio/cain-42-e135) | e135: sealed RSI evidence | 2026-12-08 |
| [cain-42-e145](https://github.com/cainstudio/cain-42-e145) | e145: sealed RSI evidence | 2026-12-24 |
| [cain-42-e146](https://github.com/cainstudio/cain-42-e146) | e146: sealed RSI evidence | 2026-12-08 |
| [cain-42-e147](https://github.com/cainstudio/cain-42-e147) | e147: sealed RSI evidence | 2026-12-08 |
| [cain-42-e150](https://github.com/cainstudio/cain-42-e150) | e150: sealed RSI evidence | 2026-12-24 |
| [cain-42-e150-174-evidence](https://github.com/cainstudio/cain-42-e150-174-evidence) | CAIN-42 sealed evolution evidence E150–E174 | 2026-12-16 |
| [cain-42-e152](https://github.com/cainstudio/cain-42-e152) | e152: sealed RSI evidence | 2026-12-04 |
| [cain-42-e155](https://github.com/cainstudio/cain-42-e155) | e155: sealed RSI evidence | 2026-12-16 |
| [cain-42-e161](https://github.com/cainstudio/cain-42-e161) | e161: sealed RSI evidence | 2026-12-16 |
| [cain-42-e168](https://github.com/cainstudio/cain-42-e168) | e168: sealed RSI evidence | 2026-12-16 |
| [cain-42-e169](https://github.com/cainstudio/cain-42-e169) | e169: sealed RSI evidence | 2026-12-16 |
| [cain-42-e172](https://github.com/cainstudio/cain-42-e172) | e172: sealed RSI evidence | 2026-12-08 |
| [cain-42-e173](https://github.com/cainstudio/cain-42-e173) | e173: sealed RSI evidence | 2026-12-04 |
| [cain-42-e175](https://github.com/cainstudio/cain-42-e175) | e175: sealed RSI evidence | 2026-12-16 |
| [cain-42-e175-199-evidence](https://github.com/cainstudio/cain-42-e175-199-evidence) | CAIN-42 sealed evolution evidence E175–E199 | 2026-12-16 |
| [cain-42-e183](https://github.com/cainstudio/cain-42-e183) | e183: sealed RSI evidence | 2026-12-16 |
| [cain-42-e184](https://github.com/cainstudio/cain-42-e184) | e184: sealed RSI evidence | 2026-12-16 |
| [cain-42-e185](https://github.com/cainstudio/cain-42-e185) | e185: sealed RSI evidence | 2026-12-04 |
| [cain-42-e200-249-evidence](https://github.com/cainstudio/cain-42-e200-249-evidence) | CAIN-42 sealed evolution evidence E200–E249 | 2026-12-16 |
| [cain-42-e200-299](https://github.com/cainstudio/cain-42-e200-299) | E200–E299 sealed studies | 2026-12-24 |
| [cain-42-e201](https://github.com/cainstudio/cain-42-e201) | e201: sealed RSI evidence | 2026-12-04 |
| [cain-42-e202](https://github.com/cainstudio/cain-42-e202) | e202: sealed RSI evidence | 2026-12-04 |
| [cain-42-e203](https://github.com/cainstudio/cain-42-e203) | e203: sealed RSI evidence | 2026-12-04 |
| [cain-42-e204](https://github.com/cainstudio/cain-42-e204) | e204: sealed RSI evidence | 2026-12-16 |
| [cain-42-e250-299-evidence](https://github.com/cainstudio/cain-42-e250-299-evidence) | CAIN-42 sealed evolution evidence E250–E299 | 2026-12-04 |
| [cain-42-e280](https://github.com/cainstudio/cain-42-e280) | e280: sealed RSI evidence | 2026-12-04 |
| [cain-42-e281](https://github.com/cainstudio/cain-42-e281) | e281: sealed RSI evidence | 2026-12-04 |
| [cain-42-e282](https://github.com/cainstudio/cain-42-e282) | e282: sealed RSI evidence | 2026-12-04 |
| [cain-42-e286](https://github.com/cainstudio/cain-42-e286) | e286: sealed RSI evidence | 2026-12-04 |
| [cain-42-e287](https://github.com/cainstudio/cain-42-e287) | e287: sealed RSI evidence | 2026-12-04 |
| [cain-42-e291](https://github.com/cainstudio/cain-42-e291) | e291: sealed RSI evidence | 2026-12-04 |
| [cain-42-e296](https://github.com/cainstudio/cain-42-e296) | e296: sealed RSI evidence | 2026-12-04 |
| [cain-42-e299](https://github.com/cainstudio/cain-42-e299) | e299: sealed RSI evidence | 2026-12-04 |
| [cain-42-e300-349](https://github.com/cainstudio/cain-42-e300-349) | E300–E349 sealed studies | 2026-12-24 |
| [cain-42-e300-349-evidence](https://github.com/cainstudio/cain-42-e300-349-evidence) | CAIN-42 sealed evolution evidence E300–E349 | 2026-12-04 |
| [cain-42-e302](https://github.com/cainstudio/cain-42-e302) | e302: sealed RSI evidence | 2026-12-04 |
| [cain-42-e305](https://github.com/cainstudio/cain-42-e305) | e305: sealed RSI evidence | 2026-12-04 |
| [cain-42-e306](https://github.com/cainstudio/cain-42-e306) | e306: sealed RSI evidence | 2026-12-04 |
| [cain-42-e307](https://github.com/cainstudio/cain-42-e307) | e307: sealed RSI evidence | 2026-12-04 |
| [cain-42-e310](https://github.com/cainstudio/cain-42-e310) | e310: sealed RSI evidence | 2026-12-04 |
| [cain-42-e311](https://github.com/cainstudio/cain-42-e311) | e311: sealed RSI evidence | 2026-12-04 |
| [cain-42-e312](https://github.com/cainstudio/cain-42-e312) | e312: sealed RSI evidence | 2026-12-04 |
| [cain-42-e313](https://github.com/cainstudio/cain-42-e313) | e313: sealed RSI evidence | 2026-12-04 |
| [cain-42-e314](https://github.com/cainstudio/cain-42-e314) | e314: sealed RSI evidence | 2026-12-04 |
| [cain-42-e316](https://github.com/cainstudio/cain-42-e316) | e316: sealed RSI evidence | 2026-12-04 |
| [cain-42-e317](https://github.com/cainstudio/cain-42-e317) | e317: sealed RSI evidence | 2026-12-04 |
| [cain-42-e318](https://github.com/cainstudio/cain-42-e318) | e318: sealed RSI evidence | 2026-12-04 |
| [cain-42-e320](https://github.com/cainstudio/cain-42-e320) | e320: sealed RSI evidence | 2026-12-04 |
| [cain-42-e321](https://github.com/cainstudio/cain-42-e321) | e321: sealed RSI evidence | 2026-12-04 |
| [cain-42-e322](https://github.com/cainstudio/cain-42-e322) | e322: sealed RSI evidence | 2026-12-04 |
| [cain-42-e323](https://github.com/cainstudio/cain-42-e323) | e323: sealed RSI evidence | 2026-12-04 |
| [cain-42-e324](https://github.com/cainstudio/cain-42-e324) | e324: sealed RSI evidence | 2026-12-04 |
| [cain-42-e350-399](https://github.com/cainstudio/cain-42-e350-399) | E350–E399 sealed studies | 2026-12-16 |
| [cain-42-e354](https://github.com/cainstudio/cain-42-e354) | e354: sealed RSI evidence | 2026-12-04 |
| [cain-42-e356](https://github.com/cainstudio/cain-42-e356) | e356: sealed RSI evidence | 2026-12-04 |
| [cain-42-e400-449](https://github.com/cainstudio/cain-42-e400-449) | E400–E449 sealed studies | 2026-12-16 |
| [cain-42-e450-499-evidence](https://github.com/cainstudio/cain-42-e450-499-evidence) | CAIN-42 sealed evolution evidence E450–E499 | 2026-12-16 |
| [cain-42-e450-plus](https://github.com/cainstudio/cain-42-e450-plus) | E450+ sealed studies | 2026-12-24 |
| [cain-42-e480-genesis](https://github.com/cainstudio/cain-42-e480-genesis) | e480_genesis: sealed RSI evidence | 2026-12-16 |
| [cain-42-e500-549-evidence](https://github.com/cainstudio/cain-42-e500-549-evidence) | CAIN-42 sealed evolution evidence E500–E549 | 2026-12-04 |
| [cain-42-early-rsi-e129-e300](https://github.com/cainstudio/cain-42-early-rsi-e129-e300) | CAIN-42 AGI–RSI evidence — The early RSI programme: E129 compounding through E300 certificates and exact identification | 2026-12-16 |
| [cain-42-equal-experience-ledger](https://github.com/cainstudio/cain-42-equal-experience-ledger) | equal-experience-ledger: sealed RSI evidence | 2026-12-08 |
| [cain-42-evolution-evidence](https://github.com/cainstudio/cain-42-evolution-evidence) | CAIN-42 evolution E111..E124 sealed evidence | 2026-12-04 |
| [cain-42-evs](https://github.com/cainstudio/cain-42-evs) | evs: sealed RSI evidence | 2026-12-08 |
| [cain-42-experiment-evidence](https://github.com/cainstudio/cain-42-experiment-evidence) | CAIN-42 experiment/governance sealed studies (EXS, EVD, IMB, MAN, DST, REG, EBL, CFS, TSE, CBA, TRB, RFL, PCG, VWT, VBI, PRI, PVR, CEV, RVP, SAP, RHV, TRG, TCT, GMA, GMC, GMX, GBX, IPL) | 2026-12-04 |
| [cain-42-experiment-governance](https://github.com/cainstudio/cain-42-experiment-governance) | CAIN-42 AGI–RSI evidence — experiment governance: preregistered contracts, manifests, budget ledgers, escrow lifecycles and confirmation allocation. | 2026-12-16 |
| [cain-42-exs](https://github.com/cainstudio/cain-42-exs) | exs: sealed RSI evidence | 2026-12-08 |
| [cain-42-fairgate](https://github.com/cainstudio/cain-42-fairgate) | Hiring-AI bias audits on the EEOC four-fifths rule, with exact arithmetic. Live-tested, independently re-scored evidence. | 2026-12-04 |
| [cain-42-fdc](https://github.com/cainstudio/cain-42-fdc) | fdc: sealed RSI evidence | 2026-12-08 |
| [cain-42-flowgate](https://github.com/cainstudio/cain-42-flowgate) | Validate an agent pipeline's dependency graph before anything runs. Live-tested, independently re-scored evidence. | 2026-12-04 |
| [cain-42-formal-assurance](https://github.com/cainstudio/cain-42-formal-assurance) | CAIN-42 · Formal assurance — invariants, conformance and governance proofs · offline-verifiable evidence | 2026-12-16 |
| [cain-42-frd](https://github.com/cainstudio/cain-42-frd) | frd: sealed RSI evidence | 2026-12-04 |
| [cain-42-gbd](https://github.com/cainstudio/cain-42-gbd) | gbd: sealed RSI evidence | 2026-12-08 |
| [cain-42-gmr](https://github.com/cainstudio/cain-42-gmr) | gmr: sealed RSI evidence | 2026-12-08 |
| [cain-42-gmy](https://github.com/cainstudio/cain-42-gmy) | gmy: sealed RSI evidence | 2026-12-08 |
| [cain-42-governed-memory-evidence](https://github.com/cainstudio/cain-42-governed-memory-evidence) | CAIN-42 governed shared-memory sealed records | 2026-12-04 |
| [cain-42-governed-memory-rsi](https://github.com/cainstudio/cain-42-governed-memory-rsi) | CAIN-42 AGI–RSI evidence — governed shared memory: cross-mission, cross-host, partition recovery, retention and shared-memory scaling. | 2026-12-16 |
| [cain-42-governed-shared-memory](https://github.com/cainstudio/cain-42-governed-shared-memory) | CAIN-42 AGI–RSI evidence — One governed shared memory: verified writes, grants, revocation, tombstones, compaction, federation | 2026-12-16 |
| [cain-42-inheritance-organisms](https://github.com/cainstudio/cain-42-inheritance-organisms) | CAIN-42 AGI–RSI evidence — Inheritance, meta-research and lineage organisms (PRS, META, IOP, ORG, SYNTH, OEL, CROWN, LEV, ACE, CIC, CLW) | 2026-12-16 |
| [cain-42-isolation-attestation-evidence](https://github.com/cainstudio/cain-42-isolation-attestation-evidence) | CAIN-42 isolation, boundary and governed-organism evidence | 2026-12-04 |
| [cain-42-ksr-remainder-evidence](https://github.com/cainstudio/cain-42-ksr-remainder-evidence) | CAIN-42 KSR sealed records not in the first KSR repo | 2026-12-16 |
| [cain-42-ksr-rsi-evidence](https://github.com/cainstudio/cain-42-ksr-rsi-evidence) | CAIN-42 KSR sealed RSI records (KSR-11..KSR-34) | 2026-12-16 |
| [cain-42-ksr14-scale100](https://github.com/cainstudio/cain-42-ksr14-scale100) | ksr14_scale100: sealed KSR evidence | 2026-12-16 |
| [cain-42-ksr81r-blinded-novelty-review](https://github.com/cainstudio/cain-42-ksr81r-blinded-novelty-review) | Standalone Blinded External Novelty Judging & Independent Reproduction Kit for KSR-81R (16 Anonymized Candidates, Unblinding Commitment, Interactive Judge Workbench). | 2026-12-15 |
| [cain-42-leakguard](https://github.com/cainstudio/cain-42-leakguard) | Stop secrets and personal data from being pasted into AI tools. Live-tested, independently re-scored evidence. | 2026-12-04 |
| [cain-42-lev1](https://github.com/cainstudio/cain-42-lev1) | lev1: sealed RSI evidence | 2026-12-04 |
| [cain-42-lev2](https://github.com/cainstudio/cain-42-lev2) | lev2: sealed RSI evidence | 2026-12-16 |
| [cain-42-lev3](https://github.com/cainstudio/cain-42-lev3) | lev3: sealed RSI evidence | 2026-12-08 |
| [cain-42-leve2](https://github.com/cainstudio/cain-42-leve2) | leve2: sealed RSI evidence | 2026-12-04 |
| [cain-42-level-e-program](https://github.com/cainstudio/cain-42-level-e-program) | CAIN-42 AGI–RSI evidence — the Level E programme: meta-improvement levels, gate calibration, selector fidelity. | 2026-12-16 |
| [cain-42-liftgate](https://github.com/cainstudio/cain-42-liftgate) | A/B testing for AI features that refuses to call a winner the data cannot support. Live-tested, independently re-scored evidence. | 2026-12-04 |
| [cain-42-long-horizon-missions](https://github.com/cainstudio/cain-42-long-horizon-missions) | CAIN-42 AGI–RSI evidence — long-horizon campaigns (12 h, 24 h) and the 72-hour soak record, with their published limits. | 2026-12-07 |
| [cain-42-longhorizon](https://github.com/cainstudio/cain-42-longhorizon) | longhorizon: sealed RSI evidence | 2026-12-24 |
| [cain-42-lve12](https://github.com/cainstudio/cain-42-lve12) | lve12: sealed RSI evidence | 2026-12-08 |
| [cain-42-lve9](https://github.com/cainstudio/cain-42-lve9) | lve9: sealed RSI evidence | 2026-12-08 |
| [cain-42-man](https://github.com/cainstudio/cain-42-man) | man: sealed RSI evidence | 2026-12-08 |
| [cain-42-meta](https://github.com/cainstudio/cain-42-meta) | meta: sealed RSI evidence | 2026-12-16 |
| [cain-42-mission2](https://github.com/cainstudio/cain-42-mission2) | mission2: sealed RSI evidence | 2026-12-04 |
| [cain-42-mission3](https://github.com/cainstudio/cain-42-mission3) | mission3: sealed RSI evidence | 2026-12-04 |
| [cain-42-mlr](https://github.com/cainstudio/cain-42-mlr) | mlr: sealed RSI evidence | 2026-12-08 |
| [cain-42-model-backed-rsi](https://github.com/cainstudio/cain-42-model-backed-rsi) | CAIN-42 AGI–RSI evidence — model-RSI: discovery loops where a real model proposes and CAIN verifies. | 2026-12-16 |
| [cain-42-model-rsi-repairs](https://github.com/cainstudio/cain-42-model-rsi-repairs) | Record-level RSI evidence: claude-sonnet-5-5 repaired 240 single-function modules; every fix passed an independent hidden test and AST allowlist. $0.2484 spend, 0 rejected. | 2026-12-16 |
| [cain-42-mvc](https://github.com/cainstudio/cain-42-mvc) | mvc: sealed RSI evidence | 2026-12-08 |
| [cain-42-name-docket](https://github.com/cainstudio/cain-42-name-docket) | CAIN-42 NAME DOCKET: the unqualified name is NOT PROVEN; the scoped sentence and its falsifiers, sealed and verifiable | 2026-12-16 |
| [cain-42-name-evidence-line](https://github.com/cainstudio/cain-42-name-evidence-line) | Sealed name-claim evidence: the docket and the second evidence record, with their verdicts and limits. | 2026-12-16 |
| [cain-42-new-evidence-index](https://github.com/cainstudio/cain-42-new-evidence-index) | CAIN-42 new evidence index (2026-12-04): name, capacity, ARC, HumanEval | 2026-12-16 |
| [cain-42-oel](https://github.com/cainstudio/cain-42-oel) | oel: sealed RSI evidence | 2026-12-16 |
| [cain-42-oel2](https://github.com/cainstudio/cain-42-oel2) | oel2: sealed RSI evidence | 2026-12-08 |
| [cain-42-oel3](https://github.com/cainstudio/cain-42-oel3) | oel3: sealed RSI evidence | 2026-12-08 |
| [cain-42-omega-seal](https://github.com/cainstudio/cain-42-omega-seal) | CAIN-42 · OMEGA SEAL — a numbered, single-use receipt for every decision · signed, offline-verifiable evidence | 2026-12-04 |
| [cain-42-omega-seal-evidence](https://github.com/cainstudio/cain-42-omega-seal-evidence) | CAIN-42 OMEGA seal and sealed organism evidence | 2026-12-04 |
| [cain-42-omr](https://github.com/cainstudio/cain-42-omr) | omr: sealed RSI evidence | 2026-12-08 |
| [cain-42-pbft-governance-evidence](https://github.com/cainstudio/cain-42-pbft-governance-evidence) | CAIN-42 PBFT quorum and QaaS anchoring evidence | 2026-12-04 |
| [cain-42-pcg](https://github.com/cainstudio/cain-42-pcg) | pcg: sealed RSI evidence | 2026-12-08 |
| [cain-42-portfolio-rsi](https://github.com/cainstudio/cain-42-portfolio-rsi) | portfolio-rsi: sealed RSI evidence | 2026-12-08 |
| [cain-42-pps](https://github.com/cainstudio/cain-42-pps) | pps: sealed RSI evidence | 2026-12-04 |
| [cain-42-pri](https://github.com/cainstudio/cain-42-pri) | pri: sealed RSI evidence | 2026-12-08 |
| [cain-42-prm](https://github.com/cainstudio/cain-42-prm) | prm: sealed RSI evidence | 2026-12-16 |
| [cain-42-proof-carrying-agency](https://github.com/cainstudio/cain-42-proof-carrying-agency) | CAIN-42 · Proof-carrying machine agency · offline-verifiable evidence | 2026-12-16 |
| [cain-42-pvr](https://github.com/cainstudio/cain-42-pvr) | pvr: sealed RSI evidence | 2026-12-08 |
| [cain-42-qrg](https://github.com/cainstudio/cain-42-qrg) | qrg: sealed RSI evidence | 2026-12-16 |
| [cain-42-quorum-memory-rsi](https://github.com/cainstudio/cain-42-quorum-memory-rsi) | quorum-memory-rsi: sealed RSI evidence | 2026-12-04 |
| [cain-42-quorum-seal](https://github.com/cainstudio/cain-42-quorum-seal) | Signed, tamper-evident multi-party decisions with automatic escalation on dissent. Live-tested, independently re-scored evidence. | 2026-12-04 |
| [cain-42-rbc](https://github.com/cainstudio/cain-42-rbc) | rbc: sealed RSI evidence | 2026-12-08 |
| [cain-42-rcp](https://github.com/cainstudio/cain-42-rcp) | rcp: sealed RSI evidence | 2026-12-16 |
| [cain-42-real-workload-evidence](https://github.com/cainstudio/cain-42-real-workload-evidence) | Sealed real-workload evidence: host traffic through the enforcement boundary, multi-agent memory on real source, sklearn secret scan and precision repair. | 2026-12-16 |
| [cain-42-real-workloads](https://github.com/cainstudio/cain-42-real-workloads) | CAIN-42 · Real workloads — CAIN-42 on real data, not microcosms · signed, offline-verifiable evidence | 2026-12-04 |
| [cain-42-rebuild-admission](https://github.com/cainstudio/cain-42-rebuild-admission) | rebuild-admission: sealed RSI evidence | 2026-12-08 |
| [cain-42-reg](https://github.com/cainstudio/cain-42-reg) | reg: sealed RSI evidence | 2026-12-08 |
| [cain-42-rekor-anchored-evidence](https://github.com/cainstudio/cain-42-rekor-anchored-evidence) | 33 daily anchors in Sigstore's public Rekor log: CAIN-42's evidence history cannot be rewritten unnoticed. | 2026-12-04 |
| [cain-42-reproduce](https://github.com/cainstudio/cain-42-reproduce) | CAIN-42 AGI–RSI evidence — one command / one container to verify the eight claim dossiers. | 2026-12-16 |
| [cain-42-retention-rsi](https://github.com/cainstudio/cain-42-retention-rsi) | Sealed retention evidence: capacity ceiling, distillation, partitioning, capacity scaling, breadth, filtering, prediction and cross-substrate transfer. | 2026-12-16 |
| [cain-42-retrieval-trust-line](https://github.com/cainstudio/cain-42-retrieval-trust-line) | CAIN-42 AGI–RSI evidence — retrieval trust: union, pinned hashes, Byzantine indexes, provenance votes and the global run registry. | 2026-12-16 |
| [cain-42-review-kit](https://github.com/cainstudio/cain-42-review-kit) | review-kit: sealed RSI evidence | 2026-12-16 |
| [cain-42-rhv](https://github.com/cainstudio/cain-42-rhv) | rhv: sealed RSI evidence | 2026-12-08 |
| [cain-42-rmj](https://github.com/cainstudio/cain-42-rmj) | rmj: sealed RSI evidence | 2026-12-08 |
| [cain-42-rsi-artifact-evidence](https://github.com/cainstudio/cain-42-rsi-artifact-evidence) | Hash-based audit of 100 artifact studies: 96 duplicate published evidence; 3 unique verifier-passing studies published here; 1 disclosed design defect (rsi_rep). | 2026-12-16 |
| [cain-42-rsi-artifact-inventory](https://github.com/cainstudio/cain-42-rsi-artifact-inventory) | CAIN-42 AGI–RSI evidence — every sealed bundle with seal, verifier, size and mirror, as CSV and JSON. | 2026-12-04 |
| [cain-42-rsi-capacity](https://github.com/cainstudio/cain-42-rsi-capacity) | 75,000 runs, capacity 8-128 over 56 behaviours: blind growth reaches 1.000 at 128; at 64 verified admission is 1.000 vs 0.633. FALSEWORK REAL; witness passes real, fails broken. AGI: NOT ESTABLISHED. | 2026-12-16 |
| [cain-42-rsi-capacity-scaling](https://github.com/cainstudio/cain-42-rsi-capacity-scaling) | 126,000 runs: 160 behaviours reach 1.000 at 160 slots with verified admission; blind growth needs 256. H3/H7 failed honestly; capacity scales with distinct behaviours. AGI: NOT ESTABLISHED. | 2026-12-16 |
| [cain-42-rsi-certificates](https://github.com/cainstudio/cain-42-rsi-certificates) | CAIN-42 AGI–RSI evidence — the certificate line: minimal certificates, hitting numbers, audit budgets and noise-robust auditing. | 2026-12-16 |
| [cain-42-rsi-compounding](https://github.com/cainstudio/cain-42-rsi-compounding) | CAIN-42 RSI compounding evidence — see README and status line | 2026-12-16 |
| [cain-42-rsi-data-discovery](https://github.com/cainstudio/cain-42-rsi-data-discovery) | The per-world rows behind the discovery-allocation line, for independent re-analysis. A statistician can recompute the paired contrasts and the power calculations without our engine. | 2026-12-04 |
| [cain-42-rsi-data-inheritance](https://github.com/cainstudio/cain-42-rsi-data-inheritance) | The per-world rows behind the inheritance and meta-research line. Includes the controls that make the claim honest: random generalisation, cold search, hand-written constant. | 2026-12-04 |
| [cain-42-rsi-data-memory](https://github.com/cainstudio/cain-42-rsi-data-memory) | The per-mission rows behind the governed-memory line, including the amnesia, solo and churn arms. Large enough to re-run the paired tests, small enough to inspect. | 2026-12-04 |
| [cain-42-rsi-decidability](https://github.com/cainstudio/cain-42-rsi-decidability) | CAIN-42 AGI–RSI evidence — decidability: the RSI decidability docket, mutation audit, pilot audit and frontier docket. | 2026-12-16 |
| [cain-42-rsi-depth-series](https://github.com/cainstudio/cain-42-rsi-depth-series) | CAIN-42 AGI–RSI evidence — the RSI depth series (depth-2, depth-2b, depth-2c). | 2026-12-16 |
| [cain-42-rsi-discovery-line](https://github.com/cainstudio/cain-42-rsi-discovery-line) | Sealed SIA evidence: adaptive allocation, sparse discovery, discovery cost, streaming, multifactor nuisance, audits and the alias gate. | 2026-12-16 |
| [cain-42-rsi-docs](https://github.com/cainstudio/cain-42-rsi-docs) | RSI documentation: evolution reports, strategy, audits | 2026-12-16 |
| [cain-42-rsi-evidence-bundles](https://github.com/cainstudio/cain-42-rsi-evidence-bundles) | Public RSI evidence bundles (rows, manifests, verifiers) | 2026-12-16 |
| [cain-42-rsi-evidence-catalog](https://github.com/cainstudio/cain-42-rsi-evidence-catalog) | Catalog of CAIN-42 sealed RSI evidence and per-study repositories. AGI not established. | 2026-12-04 |
| [cain-42-rsi-evidence-failures](https://github.com/cainstudio/cain-42-rsi-evidence-failures) | Three bundles that failed their own verifier, explained rather than hidden: one integrity mismatch, one manifest-coverage gap whose Merkle/signature still verify, one non-reverifiable withdrawn source. | 2026-12-16 |
| [cain-42-rsi-evidence-hub](https://github.com/cainstudio/cain-42-rsi-evidence-hub) | Index of the published record-level RSI evidence repositories, with the honest status: scoped superorganism supported, AGI not established, model tests blocked on billing. | 2026-12-16 |
| [cain-42-rsi-evidence-index](https://github.com/cainstudio/cain-42-rsi-evidence-index) | Index of executed RSI evidence: EXP-3 (20k), CAP-1 (75k), CAP-2 (126k, PARTIAL), ARC (10/400), name claim (NOT_SUPPORTED). Numbers checked against published results. | 2026-12-16 |
| [cain-42-rsi-evidence-inventory](https://github.com/cainstudio/cain-42-rsi-evidence-inventory) | CAIN-42 RSI evidence inventory: 718 sealed bundles, groups, sizes, unsealed remainder | 2026-12-04 |
| [cain-42-rsi-evidence-lab](https://github.com/cainstudio/cain-42-rsi-evidence-lab) | CAIN-42 RSI evidence lab: E280/E161 external benchmarks, claims matrix, eval cards, rerun packet, compute ledger, negatives and retractions | 2026-12-16 |
| [cain-42-rsi-exp-001](https://github.com/cainstudio/cain-42-rsi-exp-001) | 20,000 preregistered task-runs: verified inheritance beats cold (+63.6 pts), random (+82.8) and double compute (+24.7). Continuous uncurated growth loses to a frozen library (H4 failed). Signed, offline-verifiable. | 2026-12-16 |
| [cain-42-rsi-exp-002](https://github.com/cainstudio/cain-42-rsi-exp-002) | 20,000 preregistered task-runs: uncurated growth hurts; usage-count curation does not recover the frozen library and does not beat double compute. Signed, offline-verifiable. | 2026-12-04 |
| [cain-42-rsi-exp-003](https://github.com/cainstudio/cain-42-rsi-exp-003) | 20,000 preregistered runs: a held-out admission signal repaired an 8-of-12 library to 1.000 without an oracle, beating growth, usage curation and double compute. FALSEWORK REAL; independent witness passes real, fails broken. | 2026-12-16 |
| [cain-42-rsi-falsification](https://github.com/cainstudio/cain-42-rsi-falsification) | CAIN-42 AGI–RSI evidence — the eight headline claims, their falsifiers and the command to try to break each one. | 2026-12-16 |
| [cain-42-rsi-filled-memory](https://github.com/cainstudio/cain-42-rsi-filled-memory) | Record-level RSI evidence: 872 stored behaviours vs 264, sealed primary 0.628 vs 0.138; the 1024 cap crossing remains untested and is disclosed. | 2026-12-16 |
| [cain-42-rsi-governed-memory-docket](https://github.com/cainstudio/cain-42-rsi-governed-memory-docket) | CAIN-42 Governed Shared-Memory & Frontier Docket: KSR-28P (OMEGA-000001661), FRD-1 (OMEGA-000001260), RSI-KIT-3 (OMEGA-000001256) & SIA-20M Safety-Gate Audit. | 2026-12-16 |
| [cain-42-rsi-hub](https://github.com/cainstudio/cain-42-rsi-hub) | CAIN-42 AGI–RSI evidence — navigation across every sealed bundle and every mirror repository. | 2026-12-16 |
| [cain-42-rsi-index](https://github.com/cainstudio/cain-42-rsi-index) | RSI index: record, squares, claims, negatives, plain English | 2026-12-04 |
| [cain-42-rsi-lineage-tests](https://github.com/cainstudio/cain-42-rsi-lineage-tests) | CAIN-42 AGI–RSI evidence — lineage tests: cross-lineage transfer, non-recursive ceilings, root-cause and identifiability. | 2026-12-16 |
| [cain-42-rsi-loop-capacity](https://github.com/cainstudio/cain-42-rsi-loop-capacity) | Record-level RSI evidence: 3 generations at capacity. The loop compounds over a frozen library; selection does not beat random. | 2026-12-16 |
| [cain-42-rsi-master-prompt](https://github.com/cainstudio/cain-42-rsi-master-prompt) | The operating rules for the RSI programme: gates, honesty invariants and the next planned cycles. Published so a reviewer can hold the work to its own standard. | 2026-12-16 |
| [cain-42-rsi-milestones-e100-e199](https://github.com/cainstudio/cain-42-rsi-milestones-e100-e199) | CAIN-42 AGI–RSI evidence — sealed milestone studies E100–E199 (early research organism, E129–E157 RSI, E180–E196). | 2026-12-16 |
| [cain-42-rsi-milestones-e200-e299](https://github.com/cainstudio/cain-42-rsi-milestones-e200-e299) | CAIN-42 AGI–RSI evidence — sealed milestone studies E200–E299 (certificates, identifiability, audit strength, E237–E298). | 2026-12-16 |
| [cain-42-rsi-milestones-e300-e349](https://github.com/cainstudio/cain-42-rsi-milestones-e300-e349) | CAIN-42 AGI–RSI evidence — sealed milestone studies E300–E349 (certificate soundness, Byzantine oracles, audit budgets). | 2026-12-16 |
| [cain-42-rsi-milestones-e350-e399](https://github.com/cainstudio/cain-42-rsi-milestones-e350-e399) | CAIN-42 AGI–RSI evidence — sealed milestone studies E350–E399 (drift defence, exception leases, governed memory, quorum laws). | 2026-12-16 |
| [cain-42-rsi-milestones-e400-e449](https://github.com/cainstudio/cain-42-rsi-milestones-e400-e449) | CAIN-42 AGI–RSI evidence — sealed milestone studies E400–E449 (shared-memory RSI, audience independence, mission receipts). | 2026-12-16 |
| [cain-42-rsi-milestones-e450-e499](https://github.com/cainstudio/cain-42-rsi-milestones-e450-e499) | CAIN-42 AGI–RSI evidence — sealed milestone studies E450–E499 (derivational repair, scope-certified repair, verification value, queueing). | 2026-12-16 |
| [cain-42-rsi-milestones-e500-plus](https://github.com/cainstudio/cain-42-rsi-milestones-e500-plus) | CAIN-42 AGI–RSI evidence — sealed milestone studies from E500 onward. | 2026-12-16 |
| [cain-42-rsi-pages](https://github.com/cainstudio/cain-42-rsi-pages) | RSI public pages and snapshots | 2026-12-16 |
| [cain-42-rsi-papers](https://github.com/cainstudio/cain-42-rsi-papers) | CAIN-42 AGI–RSI evidence — every public final report, limitations section and technical paper PDF, indexed to its sealed bundle. | 2026-12-16 |
| [cain-42-rsi-phase-1](https://github.com/cainstudio/cain-42-rsi-phase-1) | RSI-PD-1: compounding phase diagram — 180 campaigns, 4 arms, 25,920 arm-task evaluations, sealed and verifiable | 2026-12-16 |
| [cain-42-rsi-preregistrations](https://github.com/cainstudio/cain-42-rsi-preregistrations) | The hypotheses, thresholds, salts and stopping rules recorded before the run. A reader can check what changed after the data arrived; the corrections repository lists every change that did. | 2026-12-04 |
| [cain-42-rsi-reanalysis](https://github.com/cainstudio/cain-42-rsi-reanalysis) | CAIN-42 AGI–RSI evidence — recompute all 50 RSD-1 contrasts from paired rows with scipy and compare every field. | 2026-12-04 |
| [cain-42-rsi-rep-1](https://github.com/cainstudio/cain-42-rsi-rep-1) | RSI-REP-1: representation at matched library size — depth-3 chunks vs depth-2 pairs, 8,640 sealed evaluations, sealed and verifiable | 2026-12-16 |
| [cain-42-rsi-replication-2026-12-04](https://github.com/cainstudio/cain-42-rsi-replication-2026-12-04) | Six repos cloned fresh from GitHub and verified with their own verifiers: scoring-bug, ARC ledger, CAP-1, CAP-2, near-miss, trinity. 6/6 PASS; SHAs recorded. Same-team record-level. | 2026-12-16 |
| [cain-42-rsi-representation-capacity](https://github.com/cainstudio/cain-42-rsi-representation-capacity) | Record-level RSI evidence: depth-2 pairs beat depth-3 chunks at matched size; composable capacity is the binding constraint. | 2026-12-16 |
| [cain-42-rsi-reviewer-questions](https://github.com/cainstudio/cain-42-rsi-reviewer-questions) | CAIN-42 AGI–RSI evidence — 24 questions a serious reviewer asks, answered from the sealed record. | 2026-12-16 |
| [cain-42-rsi-rungs](https://github.com/cainstudio/cain-42-rsi-rungs) | CAIN-42 AGI–RSI evidence — the RSI-rung series: depth-2 saturation, log-gap, beyond-six and label-budget studies. | 2026-12-16 |
| [cain-42-rsi-scientist-toolbox](https://github.com/cainstudio/cain-42-rsi-scientist-toolbox) | Interactive RSI Scientist Toolbox Dashboard: Live Micro-IR AST Executor, Student-t Power/MDE80/Holm Calculator, WebCrypto SHA-256 Verifier & Clean-Room Scripts. | 2026-12-16 |
| [cain-42-rsi-sel-1](https://github.com/cainstudio/cain-42-rsi-sel-1) | RSI-SEL-1: selection under a matched admission budget — 6 selectors, 40 campaigns, 4,320 sealed evaluations, sealed and verifiable | 2026-12-16 |
| [cain-42-rsi-tamper-suite](https://github.com/cainstudio/cain-42-rsi-tamper-suite) | The mutations each evidence bundle was tested against, including re-signed semantic edits. It shows the difference between a hash that detects a byte change and a verifier that detects a lie. | 2026-12-04 |
| [cain-42-rsi-task-distribution](https://github.com/cainstudio/cain-42-rsi-task-distribution) | Record-level RSI evidence: a shared-motif family is fully covered by 16 stored behaviours; an independent family needs >56 for about half. Capacity or reuse, not selection. | 2026-12-16 |
| [cain-42-rsi-unsealed-evidence](https://github.com/cainstudio/cain-42-rsi-unsealed-evidence) | CAIN-42 unsealed but verifiable RSI evidence (record-level; AGI not established) | 2026-12-16 |
| [cain-42-rtr-1](https://github.com/cainstudio/cain-42-rtr-1) | RTR-1: retention and capacity are binding — 32/64/128/144 items: 0.095 / 0.188 / 0.345 / 0.576 | 2026-12-04 |
| [cain-42-rtr-2](https://github.com/cainstudio/cain-42-rtr-2) | RTR-2: capacity ceiling — 64/256/480 items: 0.125 / 0.517 / 0.795 | 2026-12-04 |
| [cain-42-rtr-3](https://github.com/cainstudio/cain-42-rtr-3) | RTR-3: capacity replicates; partitioning does not beat eviction or utility | 2026-12-04 |
| [cain-42-rtr-capacity-evidence](https://github.com/cainstudio/cain-42-rtr-capacity-evidence) | CAIN-42 retention and capacity evidence: RTR-1..RTR-4 sealed records | 2026-12-04 |
| [cain-42-rvp](https://github.com/cainstudio/cain-42-rvp) | rvp: sealed RSI evidence | 2026-12-08 |
| [cain-42-rwm](https://github.com/cainstudio/cain-42-rwm) | rwm: sealed RSI evidence | 2026-12-08 |
| [cain-42-sap](https://github.com/cainstudio/cain-42-sap) | sap: sealed RSI evidence | 2026-12-08 |
| [cain-42-shared-memory-rsi](https://github.com/cainstudio/cain-42-shared-memory-rsi) | shared-memory-rsi: sealed RSI evidence | 2026-12-04 |
| [cain-42-shared-memory-rsi-borrow](https://github.com/cainstudio/cain-42-shared-memory-rsi-borrow) | shared-memory-rsi-borrow: sealed RSI evidence | 2026-12-04 |
| [cain-42-sia-discovery-science](https://github.com/cainstudio/cain-42-sia-discovery-science) | CAIN-42 AGI–RSI evidence — SIA / DG7 / CTD / CSP / RSD: how a colony discovers real improvements (decision-grade, sparse, confirm-to-decide) | 2026-12-16 |
| [cain-42-study-acx](https://github.com/cainstudio/cain-42-study-acx) | CAIN-42 AGI–RSI evidence — one sealed study: Surface-invariant causal reading on the public CLADDER benchmark, and the meta-policy that lost. | 2026-12-07 |
| [cain-42-study-csp2](https://github.com/cainstudio/cain-42-study-csp2) | CAIN-42 AGI–RSI evidence — one sealed study: The protocol gain replicates where discovery is hard and is harmless where it is easy. | 2026-12-07 |
| [cain-42-study-ctd](https://github.com/cainstudio/cain-42-study-ctd) | CAIN-42 AGI–RSI evidence — one sealed study: The confirmation protocol, not the estimator, was the ceiling. | 2026-12-07 |
| [cain-42-study-dg7](https://github.com/cainstudio/cain-42-study-dg7) | CAIN-42 AGI–RSI evidence — one sealed study: Decision-grade stopping: most of the true improvements from less than half the budget. | 2026-12-07 |
| [cain-42-study-e152-compounding-code](https://github.com/cainstudio/cain-42-study-e152-compounding-code) | CAIN-42 AGI–RSI evidence — sealed study `e152-compounding-code-2026-11-23`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e155-superorganism-preregistration](https://github.com/cainstudio/cain-42-study-e155-superorganism-preregistration) | CAIN-42 AGI–RSI evidence — sealed study `e155-superorganism-preregistration-2026-11-23`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e155-superorganism-test](https://github.com/cainstudio/cain-42-study-e155-superorganism-test) | CAIN-42 AGI–RSI evidence — sealed study `e155-superorganism-test-2026-11-23`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e156-atlas-replication](https://github.com/cainstudio/cain-42-study-e156-atlas-replication) | CAIN-42 AGI–RSI evidence — sealed study `e156-atlas-replication-2026-11-23`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e180-prereg-chain](https://github.com/cainstudio/cain-42-study-e180-prereg-chain) | CAIN-42 AGI–RSI evidence — sealed study `e180-prereg-chain-2026-11-24`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e181-compounding-chains](https://github.com/cainstudio/cain-42-study-e181-compounding-chains) | CAIN-42 AGI–RSI evidence — sealed study `e181-compounding-chains-2026-11-24`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e187-strengthened-learner](https://github.com/cainstudio/cain-42-study-e187-strengthened-learner) | CAIN-42 AGI–RSI evidence — sealed study `e187-strengthened-learner-2026-11-24`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e195-multidomain-rsi-organism](https://github.com/cainstudio/cain-42-study-e195-multidomain-rsi-organism) | CAIN-42 AGI–RSI evidence — sealed study `e195-multidomain-rsi-organism-2026-11-24`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e196-adaptive-lml-gp-organism](https://github.com/cainstudio/cain-42-study-e196-adaptive-lml-gp-organism) | CAIN-42 AGI–RSI evidence — sealed study `e196-adaptive-lml-gp-organism-2026-11-24`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e200-library-rules](https://github.com/cainstudio/cain-42-study-e200-library-rules) | CAIN-42 AGI–RSI evidence — sealed study `e200-library-rules-2026-11-24`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e237-campaign](https://github.com/cainstudio/cain-42-study-e237-campaign) | CAIN-42 AGI–RSI evidence — sealed study `e237-campaign-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e237-persistent-organism](https://github.com/cainstudio/cain-42-study-e237-persistent-organism) | CAIN-42 AGI–RSI evidence — sealed study `e237-persistent-organism-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e239-model-policies](https://github.com/cainstudio/cain-42-study-e239-model-policies) | CAIN-42 AGI–RSI evidence — sealed study `e239-model-policies-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e241-model-selectors](https://github.com/cainstudio/cain-42-study-e241-model-selectors) | CAIN-42 AGI–RSI evidence — sealed study `e241-model-selectors-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e242-ood-selectors](https://github.com/cainstudio/cain-42-study-e242-ood-selectors) | CAIN-42 AGI–RSI evidence — sealed study `e242-ood-selectors-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e244-integer-policy](https://github.com/cainstudio/cain-42-study-e244-integer-policy) | CAIN-42 AGI–RSI evidence — sealed study `e244-integer-policy-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e246-recursive-policy](https://github.com/cainstudio/cain-42-study-e246-recursive-policy) | CAIN-42 AGI–RSI evidence — sealed study `e246-recursive-policy-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e246x-meta-method-transfer](https://github.com/cainstudio/cain-42-study-e246x-meta-method-transfer) | CAIN-42 AGI–RSI evidence — sealed study `e246x-meta-method-transfer-2026-12-01`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e246y-level-e-selector](https://github.com/cainstudio/cain-42-study-e246y-level-e-selector) | CAIN-42 AGI–RSI evidence — sealed study `e246y-level-e-selector-2026-12-01`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e247-code-policies](https://github.com/cainstudio/cain-42-study-e247-code-policies) | CAIN-42 AGI–RSI evidence — sealed study `e247-code-policies-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e247-representation-escape](https://github.com/cainstudio/cain-42-study-e247-representation-escape) | CAIN-42 AGI–RSI evidence — sealed study `e247-representation-escape-2026-12-01`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e249-graph-policies](https://github.com/cainstudio/cain-42-study-e249-graph-policies) | CAIN-42 AGI–RSI evidence — sealed study `e249-graph-policies-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e250-synth-checkpoints](https://github.com/cainstudio/cain-42-study-e250-synth-checkpoints) | CAIN-42 AGI–RSI evidence — sealed study `e250-synth-checkpoints-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e251-costseq](https://github.com/cainstudio/cain-42-study-e251-costseq) | CAIN-42 AGI–RSI evidence — sealed study `e251-costseq-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e252-winners-curse](https://github.com/cainstudio/cain-42-study-e252-winners-curse) | CAIN-42 AGI–RSI evidence — sealed study `e252-winners-curse-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e253-nested-cv](https://github.com/cainstudio/cain-42-study-e253-nested-cv) | CAIN-42 AGI–RSI evidence — sealed study `e253-nested-cv-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e255-graph-cv](https://github.com/cainstudio/cain-42-study-e255-graph-cv) | CAIN-42 AGI–RSI evidence — sealed study `e255-graph-cv-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e256-canonical-index](https://github.com/cainstudio/cain-42-study-e256-canonical-index) | CAIN-42 AGI–RSI evidence — sealed study `e256-canonical-index-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e259-dnf-structure](https://github.com/cainstudio/cain-42-study-e259-dnf-structure) | CAIN-42 AGI–RSI evidence — sealed study `e259-dnf-structure-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e261-dnf-replication](https://github.com/cainstudio/cain-42-study-e261-dnf-replication) | CAIN-42 AGI–RSI evidence — sealed study `e261-dnf-replication-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e263-heldout-structure](https://github.com/cainstudio/cain-42-study-e263-heldout-structure) | CAIN-42 AGI–RSI evidence — sealed study `e263-heldout-structure-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e264-larger-grammar](https://github.com/cainstudio/cain-42-study-e264-larger-grammar) | CAIN-42 AGI–RSI evidence — sealed study `e264-larger-grammar-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e265-beam-grammar](https://github.com/cainstudio/cain-42-study-e265-beam-grammar) | CAIN-42 AGI–RSI evidence — sealed study `e265-beam-grammar-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e265-exact-structure](https://github.com/cainstudio/cain-42-study-e265-exact-structure) | CAIN-42 AGI–RSI evidence — sealed study `e265-exact-structure-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e266-canonical-index-v2](https://github.com/cainstudio/cain-42-study-e266-canonical-index-v2) | CAIN-42 AGI–RSI evidence — sealed study `e266-canonical-index-v2-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e267-canonical-index-v3](https://github.com/cainstudio/cain-42-study-e267-canonical-index-v3) | CAIN-42 AGI–RSI evidence — sealed study `e267-canonical-index-v3-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e268-complete-solver](https://github.com/cainstudio/cain-42-study-e268-complete-solver) | CAIN-42 AGI–RSI evidence — sealed study `e268-complete-solver-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e269-complete-identifiability](https://github.com/cainstudio/cain-42-study-e269-complete-identifiability) | CAIN-42 AGI–RSI evidence — sealed study `e269-complete-identifiability-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e271-active-identification](https://github.com/cainstudio/cain-42-study-e271-active-identification) | CAIN-42 AGI–RSI evidence — sealed study `e271-active-identification-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e272-active-identification](https://github.com/cainstudio/cain-42-study-e272-active-identification) | CAIN-42 AGI–RSI evidence — sealed study `e272-active-identification-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e273-active-scales](https://github.com/cainstudio/cain-42-study-e273-active-scales) | CAIN-42 AGI–RSI evidence — sealed study `e273-active-scales-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e274-model-repair-scale](https://github.com/cainstudio/cain-42-study-e274-model-repair-scale) | CAIN-42 AGI–RSI evidence — sealed study `e274-model-repair-scale-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e275-model-prior](https://github.com/cainstudio/cain-42-study-e275-model-prior) | CAIN-42 AGI–RSI evidence — sealed study `e275-model-prior-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e281-byzantine-oracle](https://github.com/cainstudio/cain-42-study-e281-byzantine-oracle) | CAIN-42 AGI–RSI evidence — sealed study `e281-byzantine-oracle-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e282-four-oracle](https://github.com/cainstudio/cain-42-study-e282-four-oracle) | CAIN-42 AGI–RSI evidence — sealed study `e282-four-oracle-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e287-adaptive-collusion](https://github.com/cainstudio/cain-42-study-e287-adaptive-collusion) | CAIN-42 AGI–RSI evidence — sealed study `e287-adaptive-collusion-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e289-boundary-cascade](https://github.com/cainstudio/cain-42-study-e289-boundary-cascade) | CAIN-42 AGI–RSI evidence — sealed study `e289-boundary-cascade-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e290-escalation-strength](https://github.com/cainstudio/cain-42-study-e290-escalation-strength) | CAIN-42 AGI–RSI evidence — sealed study `e290-escalation-strength-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e291-correlated-anchors](https://github.com/cainstudio/cain-42-study-e291-correlated-anchors) | CAIN-42 AGI–RSI evidence — sealed study `e291-correlated-anchors-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e292-crosscheck](https://github.com/cainstudio/cain-42-study-e292-crosscheck) | CAIN-42 AGI–RSI evidence — sealed study `e292-crosscheck-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e293-quorum-threshold](https://github.com/cainstudio/cain-42-study-e293-quorum-threshold) | CAIN-42 AGI–RSI evidence — sealed study `e293-quorum-threshold-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e294-correlated-crosschecks](https://github.com/cainstudio/cain-42-study-e294-correlated-crosschecks) | CAIN-42 AGI–RSI evidence — sealed study `e294-correlated-crosschecks-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e295-complete-version-space](https://github.com/cainstudio/cain-42-study-e295-complete-version-space) | CAIN-42 AGI–RSI evidence — sealed study `e295-complete-version-space-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e295-index-v4](https://github.com/cainstudio/cain-42-study-e295-index-v4) | CAIN-42 AGI–RSI evidence — sealed study `e295-index-v4-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e296-hypothesis-pinning](https://github.com/cainstudio/cain-42-study-e296-hypothesis-pinning) | CAIN-42 AGI–RSI evidence — sealed study `e296-hypothesis-pinning-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e298-index-v5](https://github.com/cainstudio/cain-42-study-e298-index-v5) | CAIN-42 AGI–RSI evidence — sealed study `e298-index-v5-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e298-pinning-depth](https://github.com/cainstudio/cain-42-study-e298-pinning-depth) | CAIN-42 AGI–RSI evidence — sealed study `e298-pinning-depth-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e299-trust-boundary](https://github.com/cainstudio/cain-42-study-e299-trust-boundary) | CAIN-42 AGI–RSI evidence — sealed study `e299-trust-boundary-2026-11-25`, with its own verifier. | 2026-12-07 |
| [cain-42-study-e356](https://github.com/cainstudio/cain-42-study-e356) | CAIN-42 AGI–RSI evidence — one sealed study: The scoped superorganism name test: a colony versus a single truthful read under a liar. | 2026-12-07 |
| [cain-42-study-e370](https://github.com/cainstudio/cain-42-study-e370) | CAIN-42 AGI–RSI evidence — one sealed study: Doctrine v2: independence at every layer, with a falsifier for each condition. | 2026-12-07 |
| [cain-42-study-e403m](https://github.com/cainstudio/cain-42-study-e403m) | CAIN-42 AGI–RSI evidence — one sealed study: The first shared-memory RSI study: composition across agents, poison refused. | 2026-12-07 |
| [cain-42-study-e408r](https://github.com/cainstudio/cain-42-study-e408r) | CAIN-42 AGI–RSI evidence — one sealed study: Four OS-process specialists, one governed memory, bounded generations. | 2026-12-07 |
| [cain-42-study-e412m](https://github.com/cainstudio/cain-42-study-e412m) | CAIN-42 AGI–RSI evidence — one sealed study: What a memory may make an agent believe: claimed versus verified seeding. | 2026-12-07 |
| [cain-42-study-e413m](https://github.com/cainstudio/cain-42-study-e413m) | CAIN-42 AGI–RSI evidence — one sealed study: Verification stops contagion but does not compound — the selection signal is the gap. | 2026-12-07 |
| [cain-42-study-e416r](https://github.com/cainstudio/cain-42-study-e416r) | CAIN-42 AGI–RSI evidence — one sealed study: Governed shared-memory RSI over real Python pipelines, with a PBFT epoch anchor. | 2026-12-07 |
| [cain-42-study-e417m](https://github.com/cainstudio/cain-42-study-e417m) | CAIN-42 AGI–RSI evidence — one sealed study: One governed memory across two hosts, with a remote-only audit. | 2026-12-07 |
| [cain-42-study-e418m](https://github.com/cainstudio/cain-42-study-e418m) | CAIN-42 AGI–RSI evidence — one sealed study: A closed transport refuses the write with zero local rows; recovery restores identity. | 2026-12-07 |
| [cain-42-study-e419s](https://github.com/cainstudio/cain-42-study-e419s) | CAIN-42 AGI–RSI evidence — one sealed study: The memory scaling law — and the solo control that shows the lever is memory, not headcount. | 2026-12-07 |
| [cain-42-study-e420m](https://github.com/cainstudio/cain-42-study-e420m) | CAIN-42 AGI–RSI evidence — one sealed study: Specialists holding two primitives each versus generalists — the content exception. | 2026-12-07 |
| [cain-42-study-e420x](https://github.com/cainstudio/cain-42-study-e420x) | CAIN-42 AGI–RSI evidence — one sealed study: Cross-mission reuse with an earned-attestation firewall: a signed claim is not an attestation. | 2026-12-07 |
| [cain-42-study-e421d](https://github.com/cainstudio/cain-42-study-e421d) | CAIN-42 AGI–RSI evidence — one sealed study: Three hosts, one governed memory, a 2-of-3 agreement and two injected faults. | 2026-12-07 |
| [cain-42-study-e422m](https://github.com/cainstudio/cain-42-study-e422m) | CAIN-42 AGI–RSI evidence — one sealed study: One memory turns four agents into one experiment scheduler. | 2026-12-07 |
| [cain-42-study-e422n](https://github.com/cainstudio/cain-42-study-e422n) | CAIN-42 AGI–RSI evidence — one sealed study: A false failure is an attack: negative knowledge needs a re-audit. | 2026-12-07 |
| [cain-42-study-e422x](https://github.com/cainstudio/cain-42-study-e422x) | CAIN-42 AGI–RSI evidence — one sealed study: The colony's own signal: allocation under a captured auditor, published negative. | 2026-12-07 |
| [cain-42-study-e423n](https://github.com/cainstudio/cain-42-study-e423n) | CAIN-42 AGI–RSI evidence — one sealed study: Who audits the failure? Unanimous-k tolerates k−1 colluders. | 2026-12-07 |
| [cain-42-study-e423r](https://github.com/cainstudio/cain-42-study-e423r) | CAIN-42 AGI–RSI evidence — one sealed study: The ranking is reliable; the winner is not. | 2026-12-07 |
| [cain-42-study-e424n](https://github.com/cainstudio/cain-42-study-e424n) | CAIN-42 AGI–RSI evidence — one sealed study: At equal content, the retrieval index is the mechanism, not the headcount. | 2026-12-07 |
| [cain-42-study-e425l](https://github.com/cainstudio/cain-42-study-e425l) | CAIN-42 AGI–RSI evidence — one sealed study: The equal-experience ledger: parity 3/3, and the exceptions that move. | 2026-12-07 |
| [cain-42-study-e426c](https://github.com/cainstudio/cain-42-study-e426c) | CAIN-42 AGI–RSI evidence — one sealed study: The content boundary falls: partial agents match an all-content agent at lower search cost. | 2026-12-07 |
| [cain-42-study-e427n](https://github.com/cainstudio/cain-42-study-e427n) | CAIN-42 AGI–RSI evidence — one sealed study: Union, not majority: completeness is a set property. | 2026-12-07 |
| [cain-42-study-e428n](https://github.com/cainstudio/cain-42-study-e428n) | CAIN-42 AGI–RSI evidence — one sealed study: Completeness and integrity are different operators. | 2026-12-07 |
| [cain-42-study-e429n](https://github.com/cainstudio/cain-42-study-e429n) | CAIN-42 AGI–RSI evidence — one sealed study: Integrity is a pinned hash, not a vote. | 2026-12-07 |
| [cain-42-study-e431n](https://github.com/cainstudio/cain-42-study-e431n) | CAIN-42 AGI–RSI evidence — one sealed study: Independence is required per axis, not per replica. | 2026-12-07 |
| [cain-42-study-e433n](https://github.com/cainstudio/cain-42-study-e433n) | CAIN-42 AGI–RSI evidence — one sealed study: The cheapest exact retrieval policy, cell by cell. | 2026-12-07 |
| [cain-42-study-e437r](https://github.com/cainstudio/cain-42-study-e437r) | CAIN-42 AGI–RSI evidence — one sealed study: Deleting a poisoned entry is not repair; rebuilding is. | 2026-12-07 |
| [cain-42-study-e455m](https://github.com/cainstudio/cain-42-study-e455m) | CAIN-42 AGI–RSI evidence — one sealed study: Recover the job, not the action: derivational self-repair and its proved boundary. | 2026-12-07 |
| [cain-42-study-e455r](https://github.com/cainstudio/cain-42-study-e455r) | CAIN-42 AGI–RSI evidence — one sealed study: The stopping rule: same budget, more true discoveries, with a parity replication. | 2026-12-07 |
| [cain-42-study-e456s](https://github.com/cainstudio/cain-42-study-e456s) | CAIN-42 AGI–RSI evidence — one sealed study: The organism scheduler: the colony learns which agent to trust for which family. | 2026-12-07 |
| [cain-42-study-e457c](https://github.com/cainstudio/cain-42-study-e457c) | CAIN-42 AGI–RSI evidence — one sealed study: The skill card: a governed memory distilled for a cold-start agent. | 2026-12-07 |
| [cain-42-study-e457m](https://github.com/cainstudio/cain-42-study-e457m) | CAIN-42 AGI–RSI evidence — one sealed study: Scope-certified repair: exact recovery is impossible, so certify where it agrees. | 2026-12-07 |
| [cain-42-study-e458p](https://github.com/cainstudio/cain-42-study-e458p) | CAIN-42 AGI–RSI evidence — one sealed study: The cause set: four records that decided it. | 2026-12-07 |
| [cain-42-study-e459c](https://github.com/cainstudio/cain-42-study-e459c) | CAIN-42 AGI–RSI evidence — one sealed study: The contrast set: why this one over that one. | 2026-12-07 |
| [cain-42-study-e459m](https://github.com/cainstudio/cain-42-study-e459m) | CAIN-42 AGI–RSI evidence — one sealed study: The world changed and the colony noticed: CUSUM routing under drift. | 2026-12-07 |
| [cain-42-study-e462](https://github.com/cainstudio/cain-42-study-e462) | CAIN-42 AGI–RSI evidence — one sealed study: A colony may test many ideas; only a calibrated ledger may promote one. | 2026-12-07 |
| [cain-42-study-e463cdm](https://github.com/cainstudio/cain-42-study-e463cdm) | CAIN-42 AGI–RSI evidence — one sealed study: Four memories buy 152 experiments; one memory buys 240. | 2026-12-07 |
| [cain-42-study-e463dpl](https://github.com/cainstudio/cain-42-study-e463dpl) | CAIN-42 AGI–RSI evidence — one sealed study: Stopping is the bug: a discovery ledger finds several improvements at one budget. | 2026-12-07 |
| [cain-42-study-e463s](https://github.com/cainstudio/cain-42-study-e463s) | CAIN-42 AGI–RSI evidence — one sealed study: Act on a bound, not on a belief: cut catastrophic actions without losing the mean. | 2026-12-07 |
| [cain-42-study-e464evg](https://github.com/cainstudio/cain-42-study-e464evg) | CAIN-42 AGI–RSI evidence — one sealed study: What a bounded memory keeps: eviction is a retention policy. | 2026-12-07 |
| [cain-42-study-e464t](https://github.com/cainstudio/cain-42-study-e464t) | CAIN-42 AGI–RSI evidence — one sealed study: A support set is a claim, not a proof. | 2026-12-07 |
| [cain-42-study-e465cfs](https://github.com/cainstudio/cain-42-study-e465cfs) | CAIN-42 AGI–RSI evidence — one sealed study: A number on an experiment before it is spent — and where calibration does not buy decisions. | 2026-12-07 |
| [cain-42-study-e465tse](https://github.com/cainstudio/cain-42-study-e465tse) | CAIN-42 AGI–RSI evidence — one sealed study: The exam belongs to the colony: a test chosen by the candidate's author is a claim. | 2026-12-07 |
| [cain-42-study-e466nfc](https://github.com/cainstudio/cain-42-study-e466nfc) | CAIN-42 AGI–RSI evidence — one sealed study: Detection is not recovery: a stale forecast is a trap. | 2026-12-07 |
| [cain-42-study-e466prc](https://github.com/cainstudio/cain-42-study-e466prc) | CAIN-42 AGI–RSI evidence — one sealed study: Sign the analysis before you see the data. | 2026-12-07 |
| [cain-42-study-e467esr](https://github.com/cainstudio/cain-42-study-e467esr) | CAIN-42 AGI–RSI evidence — one sealed study: Freshness is not honesty: an exam is a finite resource. | 2026-12-07 |
| [cain-42-study-e468evs](https://github.com/cainstudio/cain-42-study-e468evs) | CAIN-42 AGI–RSI evidence — one sealed study: Who chooses the rows decides the score. | 2026-12-07 |
| [cain-42-study-e469ebq](https://github.com/cainstudio/cain-42-study-e469ebq) | CAIN-42 AGI–RSI evidence — one sealed study: A queue that trusts declared value is captured. | 2026-12-07 |
| [cain-42-study-e470gma](https://github.com/cainstudio/cain-42-study-e470gma) | CAIN-42 AGI–RSI evidence — one sealed study: One certificate for twelve sealed records. | 2026-12-07 |
| [cain-42-study-e471gmc](https://github.com/cainstudio/cain-42-study-e471gmc) | CAIN-42 AGI–RSI evidence — one sealed study: The certificate you can check in your own browser. | 2026-12-07 |
| [cain-42-study-e474vbi](https://github.com/cainstudio/cain-42-study-e474vbi) | CAIN-42 AGI–RSI evidence — one sealed study: Verification is budgeted; not every claim deserves a re-run. | 2026-12-07 |
| [cain-42-study-e476ico](https://github.com/cainstudio/cain-42-study-e476ico) | CAIN-42 AGI–RSI evidence — one sealed study: Intelligence compounding: what the line could and could not show. | 2026-12-07 |
| [cain-42-study-e479cdx](https://github.com/cainstudio/cain-42-study-e479cdx) | CAIN-42 AGI–RSI evidence — one sealed study: Capability dominance: a controlled comparison of inherited and cold agents. | 2026-12-07 |
| [cain-42-study-e485pdi](https://github.com/cainstudio/cain-42-study-e485pdi) | CAIN-42 AGI–RSI evidence — one sealed study: Primitive identification: discovering the operator a family needs. | 2026-12-07 |
| [cain-42-study-e488csp](https://github.com/cainstudio/cain-42-study-e488csp) | CAIN-42 AGI–RSI evidence — one sealed study: Cost-aware selection under the CSP protocol. | 2026-12-07 |
| [cain-42-study-e513](https://github.com/cainstudio/cain-42-study-e513) | CAIN-42 AGI–RSI evidence — one sealed study: Blind grammar transfer: what survives when the notation changes. | 2026-12-07 |
| [cain-42-study-iop](https://github.com/cainstudio/cain-42-study-iop) | CAIN-42 AGI–RSI evidence — one sealed study: Five generations in five OS processes, one signed registry: does inheritance survive a process boundary? | 2026-12-07 |
| [cain-42-study-iop2](https://github.com/cainstudio/cain-42-study-iop2) | CAIN-42 AGI–RSI evidence — one sealed study: Two meta-generations work; the third changes nothing. The plateau is the result. | 2026-12-07 |
| [cain-42-study-ksr1-real-code-repair-process](https://github.com/cainstudio/cain-42-study-ksr1-real-code-repair-process) | CAIN-42 AGI–RSI evidence — sealed study `ksr1-real-code-repair-process-2026-12-01`, with its own verifier. | 2026-12-07 |
| [cain-42-study-ksr11-structural-rsi-breakthrough](https://github.com/cainstudio/cain-42-study-ksr11-structural-rsi-breakthrough) | CAIN-42 AGI–RSI evidence — sealed study `ksr11-structural-rsi-breakthrough-2026-12-01`, with its own verifier. | 2026-12-16 |
| [cain-42-study-ksr11s-structural-discovery](https://github.com/cainstudio/cain-42-study-ksr11s-structural-discovery) | CAIN-42 AGI–RSI evidence — sealed study `ksr11s-structural-discovery-2026-12-01`, with its own verifier. | 2026-12-16 |
| [cain-42-study-ksr11t-composition-aware](https://github.com/cainstudio/cain-42-study-ksr11t-composition-aware) | CAIN-42 AGI–RSI evidence — sealed study `ksr11t-composition-aware-2026-12-01`, with its own verifier. | 2026-12-16 |
| [cain-42-study-ksr12-recursive-discovery-compounding](https://github.com/cainstudio/cain-42-study-ksr12-recursive-discovery-compounding) | CAIN-42 AGI–RSI evidence — sealed study `ksr12-recursive-discovery-compounding-2026-12-01`, with its own verifier. | 2026-12-16 |
| [cain-42-study-ksr13](https://github.com/cainstudio/cain-42-study-ksr13) | CAIN-42 AGI–RSI evidence — one sealed study: True bounded RSI: bounded experiments, no unbounded claim. | 2026-12-07 |
| [cain-42-study-ksr13-structural-selection](https://github.com/cainstudio/cain-42-study-ksr13-structural-selection) | CAIN-42 AGI–RSI evidence — sealed study `ksr13-structural-selection-2026-12-02`, with its own verifier. | 2026-12-07 |
| [cain-42-study-ksr14-ensemble-controlled](https://github.com/cainstudio/cain-42-study-ksr14-ensemble-controlled) | CAIN-42 AGI–RSI evidence — sealed study `ksr14-ensemble-controlled-2026-12-01`, with its own verifier. | 2026-12-07 |
| [cain-42-study-ksr14-scale100-bounded-rsi](https://github.com/cainstudio/cain-42-study-ksr14-scale100-bounded-rsi) | CAIN-42 AGI–RSI evidence — sealed study `ksr14-scale100-bounded-rsi-2026-12-02`, with its own verifier. | 2026-12-16 |
| [cain-42-study-ksr16-freeform-ast-rsi](https://github.com/cainstudio/cain-42-study-ksr16-freeform-ast-rsi) | CAIN-42 AGI–RSI evidence — sealed study `ksr16-freeform-ast-rsi-2026-12-02`, with its own verifier. | 2026-12-16 |
| [cain-42-study-ksr17-meta-ast-rsi](https://github.com/cainstudio/cain-42-study-ksr17-meta-ast-rsi) | CAIN-42 AGI–RSI evidence — sealed study `ksr17-meta-ast-rsi-2026-12-02`, with its own verifier. | 2026-12-16 |
| [cain-42-study-ksr2-keystone-supreme-rsi-evolution](https://github.com/cainstudio/cain-42-study-ksr2-keystone-supreme-rsi-evolution) | CAIN-42 AGI–RSI evidence — sealed study `ksr2-keystone-supreme-rsi-evolution-2026-12-01`, with its own verifier. | 2026-12-07 |
| [cain-42-study-ksr20](https://github.com/cainstudio/cain-42-study-ksr20) | CAIN-42 AGI–RSI evidence — one sealed study: The first governed RSI campaign of the KSR line. | 2026-12-16 |
| [cain-42-study-ksr21-supreme-meta-improver](https://github.com/cainstudio/cain-42-study-ksr21-supreme-meta-improver) | CAIN-42 AGI–RSI evidence — sealed study `ksr21-supreme-meta-improver-2026-12-02`, with its own verifier. | 2026-12-16 |
| [cain-42-study-ksr22](https://github.com/cainstudio/cain-42-study-ksr22) | CAIN-42 AGI–RSI evidence — one sealed study: Open-ended AST capability discovery with a technical paper and a sealed campaign. | 2026-12-16 |
| [cain-42-study-ksr23](https://github.com/cainstudio/cain-42-study-ksr23) | CAIN-42 AGI–RSI evidence — one sealed study: The trinity run with a live model: proposer, verifier, evidence — the model is never the judge. | 2026-12-16 |
| [cain-42-study-ksr24-unbounded-synthesis-rsi](https://github.com/cainstudio/cain-42-study-ksr24-unbounded-synthesis-rsi) | CAIN-42 AGI–RSI evidence — sealed study `ksr24-unbounded-synthesis-rsi-2026-12-02`, with its own verifier. | 2026-12-16 |
| [cain-42-study-ksr25](https://github.com/cainstudio/cain-42-study-ksr25) | CAIN-42 AGI–RSI evidence — one sealed study: Latent subgoals: can a colony invent the intermediate it was never given? | 2026-12-16 |
| [cain-42-study-ksr25l-long-horizon-memory-rsi](https://github.com/cainstudio/cain-42-study-ksr25l-long-horizon-memory-rsi) | CAIN-42 AGI–RSI evidence — sealed study `ksr25l-long-horizon-memory-rsi-2026-12-02`, with its own verifier. | 2026-12-07 |
| [cain-42-study-ksr25m-memory-retention-rsi](https://github.com/cainstudio/cain-42-study-ksr25m-memory-retention-rsi) | CAIN-42 AGI–RSI evidence — sealed study `ksr25m-memory-retention-rsi-2026-12-02`, with its own verifier. | 2026-12-07 |
| [cain-42-study-ksr28](https://github.com/cainstudio/cain-42-study-ksr28) | CAIN-42 AGI–RSI evidence — one sealed study: Persistent governed-memory RSI across four missions, each in a fresh OS process. | 2026-12-07 |
| [cain-42-study-ksr34](https://github.com/cainstudio/cain-42-study-ksr34) | CAIN-42 AGI–RSI evidence — one sealed study: Open-ended RSI: the recursive-compounding claim, the sealed test and the published correction. | 2026-12-07 |
| [cain-42-study-ksr4-live-llm-trinity-rsi](https://github.com/cainstudio/cain-42-study-ksr4-live-llm-trinity-rsi) | CAIN-42 AGI–RSI evidence — sealed study `ksr4-live-llm-trinity-rsi-2026-12-01`, with its own verifier. | 2026-12-07 |
| [cain-42-study-ksr5b-self-written-witnesses](https://github.com/cainstudio/cain-42-study-ksr5b-self-written-witnesses) | CAIN-42 AGI–RSI evidence — sealed study `ksr5b-self-written-witnesses-2026-12-01`, with its own verifier. | 2026-12-16 |
| [cain-42-study-ksr7x-credit-assignment](https://github.com/cainstudio/cain-42-study-ksr7x-credit-assignment) | CAIN-42 AGI–RSI evidence — sealed study `ksr7x-credit-assignment-2026-12-01`, with its own verifier. | 2026-12-16 |
| [cain-42-study-ksr8-supreme-trinity-agi-rsi](https://github.com/cainstudio/cain-42-study-ksr8-supreme-trinity-agi-rsi) | CAIN-42 AGI–RSI evidence — sealed study `ksr8-supreme-trinity-agi-rsi-2026-12-01`, with its own verifier. | 2026-12-16 |
| [cain-42-study-ksr9d-gate-diagnostic](https://github.com/cainstudio/cain-42-study-ksr9d-gate-diagnostic) | CAIN-42 AGI–RSI evidence — sealed study `ksr9d-gate-diagnostic-2026-12-01`, with its own verifier. | 2026-12-07 |
| [cain-42-study-ksr9e-reuse-generation](https://github.com/cainstudio/cain-42-study-ksr9e-reuse-generation) | CAIN-42 AGI–RSI evidence — sealed study `ksr9e-reuse-generation-2026-12-01`, with its own verifier. | 2026-12-07 |
| [cain-42-study-ksr9f-shift-boundary](https://github.com/cainstudio/cain-42-study-ksr9f-shift-boundary) | CAIN-42 AGI–RSI evidence — sealed study `ksr9f-shift-boundary-2026-12-01`, with its own verifier. | 2026-12-07 |
| [cain-42-study-ksr9g-calibrated-transfer](https://github.com/cainstudio/cain-42-study-ksr9g-calibrated-transfer) | CAIN-42 AGI–RSI evidence — sealed study `ksr9g-calibrated-transfer-2026-12-01`, with its own verifier. | 2026-12-07 |
| [cain-42-study-ksr9h-powered-calibration](https://github.com/cainstudio/cain-42-study-ksr9h-powered-calibration) | CAIN-42 AGI–RSI evidence — sealed study `ksr9h-powered-calibration-2026-12-01`, with its own verifier. | 2026-12-07 |
| [cain-42-study-ksr9i-mismatch-control](https://github.com/cainstudio/cain-42-study-ksr9i-mismatch-control) | CAIN-42 AGI–RSI evidence — sealed study `ksr9i-mismatch-control-2026-12-01`, with its own verifier. | 2026-12-07 |
| [cain-42-study-meta](https://github.com/cainstudio/cain-42-study-meta) | CAIN-42 AGI–RSI evidence — one sealed study: A research process selected from the lineage's own measurements, a hand-written control, and the plateau. | 2026-12-16 |
| [cain-42-study-oel1](https://github.com/cainstudio/cain-42-study-oel1) | CAIN-42 AGI–RSI evidence — one sealed study: Open-ended lineage: exchange completes a capability neither lineage can invent alone. | 2026-12-16 |
| [cain-42-study-oel1r](https://github.com/cainstudio/cain-42-study-oel1r) | CAIN-42 AGI–RSI evidence — one sealed study: Fresh-salt replication of the open-ended-lineage ceiling. | 2026-12-07 |
| [cain-42-study-oel2](https://github.com/cainstudio/cain-42-study-oel2) | CAIN-42 AGI–RSI evidence — one sealed study: An invented macro that failed, and the diagnosis that made the next study possible. | 2026-12-07 |
| [cain-42-study-oel3](https://github.com/cainstudio/cain-42-study-oel3) | CAIN-42 AGI–RSI evidence — one sealed study: Joint identification repairs the failure — and the hypothesis that did not hold is kept. | 2026-12-07 |
| [cain-42-study-org1](https://github.com/cainstudio/cain-42-study-org1) | CAIN-42 AGI–RSI evidence — one sealed study: A cognitive organism on real CLADDER stories: measure the surface gap, inherit, compose, transfer. | 2026-12-16 |
| [cain-42-study-org2](https://github.com/cainstudio/cain-42-study-org2) | CAIN-42 AGI–RSI evidence — one sealed study: The same organism in a different domain, importing capabilities across campaigns. | 2026-12-16 |
| [cain-42-study-prs](https://github.com/cainstudio/cain-42-study-prs) | CAIN-42 AGI–RSI evidence — one sealed study: Pure RSI genesis: level-1 inheritance against a random-generalisation control — and what the control showed. | 2026-12-16 |
| [cain-42-study-rsd](https://github.com/cainstudio/cain-42-study-rsd) | CAIN-42 AGI–RSI evidence — one sealed study: The decidability docket: 80% of the line's matched contrasts could not detect a 5-point effect. | 2026-12-16 |
| [cain-42-study-sia19v](https://github.com/cainstudio/cain-42-study-sia19v) | CAIN-42 AGI–RSI evidence — one sealed study: Mutation audit of the statistics that certify every verdict in the line. | 2026-12-07 |
| [cain-42-study-sia3](https://github.com/cainstudio/cain-42-study-sia3) | CAIN-42 AGI–RSI evidence — one sealed study: The measured price of a sparse discovery: how many evaluations for the second of three. | 2026-12-07 |
| [cain-42-study-synth](https://github.com/cainstudio/cain-42-study-synth) | CAIN-42 AGI–RSI evidence — one sealed study: A synthesised improvement operator, with an untargeted-search control at the same fit budget. | 2026-12-16 |
| [cain-42-study-synth2](https://github.com/cainstudio/cain-42-study-synth2) | CAIN-42 AGI–RSI evidence — one sealed study: The inheritance advantage is a window, not a curve; parity from a small budget upward. | 2026-12-07 |
| [CAIN-42-Superorganism](https://github.com/cainstudio/CAIN-42-Superorganism) | Older CAIN-42 architecture page and census of 452 studies, kept as history. Start with CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW. AGI: not established. RSI: experimental. | 2026-12-25 |
| [cain-42-superorganism-live](https://github.com/cainstudio/cain-42-superorganism-live) | CAIN-42 Bleeding-Edge AGI-RSI Superorganism Live Interactive Portal: 60fps On-Load RSI Animations, Daily Evidence Feed (114 Records), KSR-81R Charts, Live Micro-IR Sandbox & Scientist Toolbox. | 2026-12-16 |
| [cain-42-superorganism-loop-evidence](https://github.com/cainstudio/cain-42-superorganism-loop-evidence) | Sealed evidence on one governed shared memory across superorganism loops: efficiency and capacity per loop. | 2026-12-16 |
| [cain-42-superorganism-replication](https://github.com/cainstudio/cain-42-superorganism-replication) | Fresh-salt replication: a governed 2-of-3 colony is correct under Byzantine error where a matched single agent is not. Scope is narrow. | 2026-12-16 |
| [cain-42-tct](https://github.com/cainstudio/cain-42-tct) | tct: sealed RSI evidence | 2026-12-08 |
| [cain-42-trg](https://github.com/cainstudio/cain-42-trg) | trg: sealed RSI evidence | 2026-12-08 |
| [cain-42-trust-fabric-evidence](https://github.com/cainstudio/cain-42-trust-fabric-evidence) | 259 OMEGA-sealed CAIN-42 trust-fabric bundles: PBFT anchoring, seals, governed memory, revocation | 2026-12-16 |
| [cain-42-trustledger](https://github.com/cainstudio/cain-42-trustledger) | A deterministic trust score per agent, and a gate that blocks agents that keep being wrong. Live-tested, independently re-scored evidence. | 2026-12-04 |
| [cain-42-trustnet](https://github.com/cainstudio/cain-42-trustnet) | trustnet: sealed RSI evidence | 2026-12-04 |
| [cain-42-tsm](https://github.com/cainstudio/cain-42-tsm) | tsm: sealed RSI evidence | 2026-12-08 |
| [cain-42-vagi-agents](https://github.com/cainstudio/cain-42-vagi-agents) | CAIN-42 · CAIN-42 VAGI Agents — 12 governed industry desks with signed decisions · offline-verifiable evidence | 2026-12-16 |
| [cain-42-vbi](https://github.com/cainstudio/cain-42-vbi) | vbi: sealed RSI evidence | 2026-12-08 |
| [cain-42-vwt](https://github.com/cainstudio/cain-42-vwt) | vwt: sealed RSI evidence | 2026-12-08 |
| [cain-42-xlt](https://github.com/cainstudio/cain-42-xlt) | xlt: sealed RSI evidence | 2026-12-08 |
| [cain-e356-superorganism](https://github.com/cainstudio/cain-e356-superorganism) | E356 — scoped superorganism name test. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain-e356r-replication](https://github.com/cainstudio/cain-e356r-replication) | E356R — superorganism replication. Sealed RSI evidence; AGI not established. | 2026-12-16 |
| [cain-e357-docket](https://github.com/cainstudio/cain-e357-docket) | E357 — superorganism evidence docket. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain-e408r-shared-memory](https://github.com/cainstudio/cain-e408r-shared-memory) | E408R — shared-memory RSI. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain-e416r-code-rsi](https://github.com/cainstudio/cain-e416r-code-rsi) | E416R — code RSI across hosts. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain-iop-inheritance](https://github.com/cainstudio/cain-iop-inheritance) | IOP-1 — inheritance organism. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain-ksr14-scale100](https://github.com/cainstudio/cain-ksr14-scale100) | KSR-14 — scale-100 bounded RSI. Sealed RSI evidence; AGI not established. | 2026-12-16 |
| [cain-name-evidence-2](https://github.com/cainstudio/cain-name-evidence-2) | NAME-EVIDENCE-2 — what backs the name, and what does not. Sealed RSI evidence; AGI not established. | 2026-12-16 |
| [cain-org2-quantitative](https://github.com/cainstudio/cain-org2-quantitative) | ORG-2 — quantitative organism. Sealed RSI evidence; AGI not established. | 2026-12-16 |
| [cain-prs-pure-rsi](https://github.com/cainstudio/cain-prs-pure-rsi) | PRS-1 — pure RSI genesis. Sealed RSI evidence; AGI not established. | 2026-12-16 |
| [cain-qmr-quorum-memory](https://github.com/cainstudio/cain-qmr-quorum-memory) | QMR — quorum memory RSI. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain-rsd-decidability](https://github.com/cainstudio/cain-rsd-decidability) | RSD-1 — RSI decidability docket. Sealed RSI evidence; AGI not established. | 2026-12-16 |
| [cain-rsi-dist1-distribution](https://github.com/cainstudio/cain-rsi-dist1-distribution) | RSI-DIST1 — distribution study. Sealed RSI evidence; AGI not established. | 2026-12-16 |
| [cain-rsi-dist2-scaling](https://github.com/cainstudio/cain-rsi-dist2-scaling) | RSI-DIST2 — scaling study. Sealed RSI evidence; AGI not established. | 2026-12-16 |
| [cain-rsi-loop1-capacity](https://github.com/cainstudio/cain-rsi-loop1-capacity) | RSI-LOOP1 — capacity study. Sealed RSI evidence; AGI not established. | 2026-12-16 |
| [cain-rsi-rep2-representation](https://github.com/cainstudio/cain-rsi-rep2-representation) | RSI-REP2 — representation study. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain-rtr1-retention](https://github.com/cainstudio/cain-rtr1-retention) | RTR-1 — retention, not search, gates multi-generation RSI. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain-rtr2-distillation](https://github.com/cainstudio/cain-rtr2-distillation) | RTR-2 — composition is not compression. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain-rtr3-partitioning](https://github.com/cainstudio/cain-rtr3-partitioning) | RTR-3 — partitioning does not recover a bounded library. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain-rtr4-capacity-law](https://github.com/cainstudio/cain-rtr4-capacity-law) | RTR-4 — the capacity law of multi-generation RSI. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain-rtr5-breadth](https://github.com/cainstudio/cain-rtr5-breadth) | RTR-5 — generator breadth is non-monotone. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain-rtr6-flood-filter](https://github.com/cainstudio/cain-rtr6-flood-filter) | RTR-6 — is the width-128 collapse noise?. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain-rtr7-prediction](https://github.com/cainstudio/cain-rtr7-prediction) | RTR-7 — the laws predicted the optimum. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain-rtr8-cross-substrate](https://github.com/cainstudio/cain-rtr8-cross-substrate) | RTR-8 — the optimum transfers to a second substrate. Sealed RSI evidence; AGI not established. | 2026-12-04 |
| [cain42-evidence-ksr48-hmm](https://github.com/cainstudio/cain42-evidence-ksr48-hmm) | CAIN-42 RSI evidence / AGI: NOT ESTABLISHED / RSI: EXPERIMENTAL / LEVEL E: NOT ESTABLISHED | 2026-12-16 |
| [cain42-evidence-ksr49-sample-efficiency](https://github.com/cainstudio/cain42-evidence-ksr49-sample-efficiency) | CAIN-42 RSI evidence / AGI: NOT ESTABLISHED / RSI: EXPERIMENTAL / LEVEL E: NOT ESTABLISHED | 2026-12-16 |
| [cain42-evidence-ksr50-synthesis](https://github.com/cainstudio/cain42-evidence-ksr50-synthesis) | CAIN-42 RSI evidence / AGI: NOT ESTABLISHED / RSI: EXPERIMENTAL / LEVEL E: NOT ESTABLISHED | 2026-12-16 |
| [CAIN42-GENERATIONAL-RSI](https://github.com/cainstudio/CAIN42-GENERATIONAL-RSI) | Is each CAIN-42 generation better at solving, and at improving? Registry, labels, costs and dashboard. Solving: yes in a stable world, with slowing growth. Improving: not measured yet. RSI: experimental. | 2026-12-17 |
| [cain42-ksr81r-evidence](https://github.com/cainstudio/cain42-ksr81r-evidence) | KSR-81R public evidence record (reports, raw results, seal, verifier). Proprietary engine source withheld. | 2026-12-16 |
| [CAIN42-OMEGA-ULTIMATE-RSI-INTELLIGENCE-LOOPS](https://github.com/cainstudio/CAIN42-OMEGA-ULTIMATE-RSI-INTELLIGENCE-LOOPS) | Five loops of self-improvement research, tested one at a time. Stage 0 done: old headline numbers rechecked. No five-loop system built yet. AGI: not established. RSI: experimental. | 2026-12-17 |
| [cain42-onjob-1-learning-study](https://github.com/cainstudio/cain42-onjob-1-learning-study) | CAIN-42 ONJOB-1: does learning on the job help program search, and does the recursive loop add to it? Plan published before results. RSI: EXPERIMENTAL. Nobody outside has repeated it yet. | 2026-12-16 |
| [cain42-public-disclosure](https://github.com/cainstudio/cain42-public-disclosure) | CAIN-42 public scientific disclosure (2026-12-11): evidence census, reproduction, verification, security findings. AGI NOT ESTABLISHED; RSI EXPERIMENTAL; Level E NOT ESTABLISHED. | 2026-12-16 |
| [cain42-recursive-self-improvement-proof](https://github.com/cainstudio/cain42-recursive-self-improvement-proof) | CAIN-42 RSI proof mission: criteria fixed before results; internal study. AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL | 2026-12-26 |
| [cain42-rsi-charts](https://github.com/cainstudio/cain42-rsi-charts) | Dependency-free SVG charts generated from the sealed KSR-83 record | 2026-12-06 |
| [cain42-rsi-compounding](https://github.com/cainstudio/cain42-rsi-compounding) | CAIN-42 RSI evidence / AGI: NOT ESTABLISHED / RSI: EXPERIMENTAL / LEVEL E: NOT ESTABLISHED | 2026-12-05 |
| [cain42-rsi-datasets](https://github.com/cainstudio/cain42-rsi-datasets) | Raw per-seed per-arm RSI lineage datasets from KSR-83, with schemas and a stdlib loader | 2026-12-06 |
| [cain42-rsi-lineage](https://github.com/cainstudio/cain42-rsi-lineage) | CAIN-42 RSI cain42-rsi-lineage | 2026-12-06 |
| [cain42-rsi-lineage1-2026-12-14](https://github.com/cainstudio/cain42-rsi-lineage1-2026-12-14) | CAIN-42 RSI-LINEAGE-1 original evidence: studies 1a (B) and 1b (C_COMPUTE); Internal study. | 2026-12-16 |
| [cain42-rsi-lineage1-stage2b-2026-12-14](https://github.com/cainstudio/cain42-rsi-lineage1-stage2b-2026-12-14) | CAIN-42 RSI-LINEAGE-1 Stage 2b: amended Stage 2a, 2 lineages x G0-G2 within 100M ops/generation. Dev-selected policy scores 1.0 dev but 0.125 protected vs 0.625 baseline => NOT_SUPPORTED (dev/protected shift). Internal study. | 2026-12-16 |
| [cain42-rsi-portal](https://github.com/cainstudio/cain42-rsi-portal) | Live interactive CAIN-42 AGI/RSI evidence portal: certified invention, failure-directed discovery, meta-improvement nulls, transfer, compounding — every number from the sealed record | 2026-12-27 |
| [cain42-rsi-post-lineage3-forensics-2026-12-15](https://github.com/cainstudio/cain42-rsi-post-lineage3-forensics-2026-12-15) | CAIN-42 post-LINEAGE-3 forensic failure analysis and next-study design (for review; no new experiment) | 2026-12-16 |
| [cain42-rsi-repair-ceiling](https://github.com/cainstudio/cain42-rsi-repair-ceiling) | Why more search stopped helping: KSR-84/85/86 repair ceiling, with the expressibility probe | 2026-12-06 |
| [cain42-rsi-reproduction](https://github.com/cainstudio/cain42-rsi-reproduction) | CAIN-42 RSI cain42-rsi-reproduction | 2026-12-06 |
| [cain42-rsi-toolbox](https://github.com/cainstudio/cain42-rsi-toolbox) | Dependency-free statistics toolbox for RSI experiments: paired t, Holm, power/MDE, bootstrap ratio | 2026-12-06 |
| [cain42-v8-repro-reliability](https://github.com/cainstudio/cain42-v8-repro-reliability) | Self-contained reproduction kit for CAIN-42 V8 reliability: version-space abstention, elimination-designed queries, query-vs-invent decision; stdlib only | 2026-12-16 |

## Agentic 75 samples

| Repository | What it says about itself | Last change |
| --- | --- | --- |
| [cain-42-a75-001-long-run-engineering-attestation](https://github.com/cainstudio/cain-42-a75-001-long-run-engineering-attestation) | CAIN-42 Agentic-75 product — Full-day autonomous software engineering. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-002-physical-autonomy-assurance-review](https://github.com/cainstudio/cain-42-a75-002-physical-autonomy-assurance-review) | CAIN-42 Agentic-75 product — Agent-operated molecular-biology laboratories. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-003-discovery-loop-evidence-review](https://github.com/cainstudio/cain-42-a75-003-discovery-loop-evidence-review) | CAIN-42 Agentic-75 product — Closed-loop experimental discovery. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-004-proof-carrying-change-review](https://github.com/cainstudio/cain-42-a75-004-proof-carrying-change-review) | CAIN-42 Agentic-75 product — Machine-checkable security proofs. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-005-research-provenance-review](https://github.com/cainstudio/cain-42-a75-005-research-provenance-review) | CAIN-42 Agentic-75 product — Open-world multi-agent mathematical discovery. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-007-physical-action-twin-review](https://github.com/cainstudio/cain-42-a75-007-physical-action-twin-review) | CAIN-42 Agentic-75 product — Digital twins for safe physical agent actions. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-008-robotics-release-gate-review](https://github.com/cainstudio/cain-42-a75-008-robotics-release-gate-review) | CAIN-42 Agentic-75 product — Robot programming through agent teams. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-009-autonomous-r-d-change-review](https://github.com/cainstudio/cain-42-a75-009-autonomous-r-d-change-review) | CAIN-42 Agentic-75 product — End-to-end autonomous R&D loops. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-011-formal-artifact-review](https://github.com/cainstudio/cain-42-a75-011-formal-artifact-review) | CAIN-42 Agentic-75 product — Self-supervised theorem discovery. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-012-research-evidence-review](https://github.com/cainstudio/cain-42-a75-012-research-evidence-review) | CAIN-42 Agentic-75 product — Experimentally validated biological binder discovery. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-013-multi-model-orchestration-review](https://github.com/cainstudio/cain-42-a75-013-multi-model-orchestration-review) | CAIN-42 Agentic-75 product — Multi-model workflow orchestration. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-015-context-integrity-review](https://github.com/cainstudio/cain-42-a75-015-context-integrity-review) | CAIN-42 Agentic-75 product — Retained reasoning and context compaction. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-016-memory-consolidation-review](https://github.com/cainstudio/cain-42-a75-016-memory-consolidation-review) | CAIN-42 Agentic-75 product — Offline memory consolidation (dreaming). Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-017-portable-skill-review](https://github.com/cainstudio/cain-42-a75-017-portable-skill-review) | CAIN-42 Agentic-75 product — Agent skills as a portable ecosystem standard. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-018-enterprise-agent-governance-review](https://github.com/cainstudio/cain-42-a75-018-enterprise-agent-governance-review) | CAIN-42 Agentic-75 product — Full-stack agent safety infrastructure. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-020-os-containment-review](https://github.com/cainstudio/cain-42-a75-020-os-containment-review) | CAIN-42 Agentic-75 product — Operating-system-enforced agent containment. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-021-agent-credential-review](https://github.com/cainstudio/cain-42-a75-021-agent-credential-review) | CAIN-42 Agentic-75 product — Task-scoped, short-lived agent credentials. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-022-agent-wallet-mandate-review](https://github.com/cainstudio/cain-42-a75-022-agent-wallet-mandate-review) | CAIN-42 Agentic-75 product — Bounded agent identities and wallets. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-023-vulnerability-to-patch-proof](https://github.com/cainstudio/cain-42-a75-023-vulnerability-to-patch-proof) | CAIN-42 Agentic-75 product — Autonomous vulnerability investigation and repair. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-024-coding-agent-action-gate](https://github.com/cainstudio/cain-42-a75-024-coding-agent-action-gate) | CAIN-42 Agentic-75 product — Coding agents inside native development tools. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-025-fleet-governance-design-review](https://github.com/cainstudio/cain-42-a75-025-fleet-governance-design-review) | CAIN-42 Agentic-75 product — Reported orchestration of 10,000 concurrent agents. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-026-signed-deliverable-pack](https://github.com/cainstudio/cain-42-a75-026-signed-deliverable-pack) | CAIN-42 Agentic-75 product — Finished knowledge-work deliverables. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-027-agent-lease-review](https://github.com/cainstudio/cain-42-a75-027-agent-lease-review) | CAIN-42 Agentic-75 product — Always-on workplace teammates. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-028-mobile-agent-action-review](https://github.com/cainstudio/cain-42-a75-028-mobile-agent-action-review) | CAIN-42 Agentic-75 product — Cross-application mobile task execution. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-029-personal-context-review](https://github.com/cainstudio/cain-42-a75-029-personal-context-review) | CAIN-42 Agentic-75 product — Personal context connected to mobile actions. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-030-business-system-connector-review](https://github.com/cainstudio/cain-42-a75-030-business-system-connector-review) | CAIN-42 Agentic-75 product — Agent communication across business systems. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-031-context-graph-review](https://github.com/cainstudio/cain-42-a75-031-context-graph-review) | CAIN-42 Agentic-75 product — Shared organisational context graphs. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-032-research-retrieval-provenance](https://github.com/cainstudio/cain-42-a75-032-research-retrieval-provenance) | CAIN-42 Agentic-75 product — Agent-assisted search through biological archives. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-033-clinical-tool-boundary-review](https://github.com/cainstudio/cain-42-a75-033-clinical-tool-boundary-review) | CAIN-42 Agentic-75 product — Pathology agents as interoperable MCP tools. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-034-regulated-workflow-evidence-review](https://github.com/cainstudio/cain-42-a75-034-regulated-workflow-evidence-review) | CAIN-42 Agentic-75 product — Clinical-trial oversight agents. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-035-real-time-agent-gate-review](https://github.com/cainstudio/cain-42-a75-035-real-time-agent-gate-review) | CAIN-42 Agentic-75 product — Voice agents that reason while listening. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-036-threat-investigation-evidence-review](https://github.com/cainstudio/cain-42-a75-036-threat-investigation-evidence-review) | CAIN-42 Agentic-75 product — Evidence-grounded threat investigation. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-037-enterprise-execution-governance](https://github.com/cainstudio/cain-42-a75-037-enterprise-execution-governance) | CAIN-42 Agentic-75 product — Enterprise agent execution with governance. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-038-parallel-agent-run-review](https://github.com/cainstudio/cain-42-a75-038-parallel-agent-run-review) | CAIN-42 Agentic-75 product — Multi-agent desktop supervision. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-039-fast-path-authority-review](https://github.com/cainstudio/cain-42-a75-039-fast-path-authority-review) | CAIN-42 Agentic-75 product — Faster models for collaborative subagents. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-040-creative-tool-boundary-review](https://github.com/cainstudio/cain-42-a75-040-creative-tool-boundary-review) | CAIN-42 Agentic-75 product — Native creative-project editing through MCP. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-041-creative-workflow-provenance](https://github.com/cainstudio/cain-42-a75-041-creative-workflow-provenance) | CAIN-42 Agentic-75 product — Multistep creative agents. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-042-background-agent-lease-review](https://github.com/cainstudio/cain-42-a75-042-background-agent-lease-review) | CAIN-42 Agentic-75 product — Continuous creative-production agents. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-043-physical-schedule-assurance-review](https://github.com/cainstudio/cain-42-a75-043-physical-schedule-assurance-review) | CAIN-42 Agentic-75 product — Agentic construction scheduling. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-044-contract-evidence-review](https://github.com/cainstudio/cain-42-a75-044-contract-evidence-review) | CAIN-42 Agentic-75 product — Evidence-based construction change orders. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-045-approval-gated-remediation-review](https://github.com/cainstudio/cain-42-a75-045-approval-gated-remediation-review) | CAIN-42 Agentic-75 product — IT investigation with approval-gated remediation. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-046-ontology-policy-review](https://github.com/cainstudio/cain-42-a75-046-ontology-policy-review) | CAIN-42 Agentic-75 product — Business ontologies for regulated-industry agents. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-047-commerce-protocol-authority-review](https://github.com/cainstudio/cain-42-a75-047-commerce-protocol-authority-review) | CAIN-42 Agentic-75 product — Universal commerce protocol. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-048-agent-checkout-mandate-review](https://github.com/cainstudio/cain-42-a75-048-agent-checkout-mandate-review) | CAIN-42 Agentic-75 product — Browser payments without exposing card details. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-049-web-tool-definition-review](https://github.com/cainstudio/cain-42-a75-049-web-tool-definition-review) | CAIN-42 Agentic-75 product — Structured website actions through WebMCP. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-050-agent-interaction-risk-review](https://github.com/cainstudio/cain-42-a75-050-agent-interaction-risk-review) | CAIN-42 Agentic-75 product — Banking detection of agent activity. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-051-agent-identity-review](https://github.com/cainstudio/cain-42-a75-051-agent-identity-review) | CAIN-42 Agentic-75 product — Know Your Agent identity intelligence. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-052-agent-to-agent-deal-review](https://github.com/cainstudio/cain-42-a75-052-agent-to-agent-deal-review) | CAIN-42 Agentic-75 product — Controlled agent-to-agent commerce experiments. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-053-consumer-agent-authority-review](https://github.com/cainstudio/cain-42-a75-053-consumer-agent-authority-review) | CAIN-42 Agentic-75 product — Consumer agents connected to real services. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-054-deployment-trace-evaluation](https://github.com/cainstudio/cain-42-a75-054-deployment-trace-evaluation) | CAIN-42 Agentic-75 product — Deployment-driven agent benchmarks. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-055-memory-evaluation-review](https://github.com/cainstudio/cain-42-a75-055-memory-evaluation-review) | CAIN-42 Agentic-75 product — Multi-session memory evaluation. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-056-benchmark-evidence-review](https://github.com/cainstudio/cain-42-a75-056-benchmark-evidence-review) | CAIN-42 Agentic-75 product — Visually complex knowledge-work evaluation. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-057-commerce-refusal-review](https://github.com/cainstudio/cain-42-a75-057-commerce-refusal-review) | CAIN-42 Agentic-75 product — Shopping benchmarks that reward refusing bad purchases. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-058-framework-evaluation-review](https://github.com/cainstudio/cain-42-a75-058-framework-evaluation-review) | CAIN-42 Agentic-75 product — Repeated-run comparisons of agent frameworks. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-059-browser-agent-control-review](https://github.com/cainstudio/cain-42-a75-059-browser-agent-control-review) | CAIN-42 Agentic-75 product — More efficient browser representations and action loops. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-060-research-toolchain-review](https://github.com/cainstudio/cain-42-a75-060-research-toolchain-review) | CAIN-42 Agentic-75 product — Composable web-research toolchains. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-061-domain-model-authority-review](https://github.com/cainstudio/cain-42-a75-061-domain-model-authority-review) | CAIN-42 Agentic-75 product — CRM-specialised reasoning models. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-062-local-agent-containment-review](https://github.com/cainstudio/cain-42-a75-062-local-agent-containment-review) | CAIN-42 Agentic-75 product — Local AI coding on personal computers. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-063-chat-approval-review](https://github.com/cainstudio/cain-42-a75-063-chat-approval-review) | CAIN-42 Agentic-75 product — Agent permission review inside collaboration tools. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-064-agent-inventory-review](https://github.com/cainstudio/cain-42-a75-064-agent-inventory-review) | CAIN-42 Agentic-75 product — Enterprise agent inventory and cost accountability. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-065-mobile-data-boundary-review](https://github.com/cainstudio/cain-42-a75-065-mobile-data-boundary-review) | CAIN-42 Agentic-75 product — Work–personal data separation for mobile agents. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-066-browser-errand-review](https://github.com/cainstudio/cain-42-a75-066-browser-errand-review) | CAIN-42 Agentic-75 product — Mobile browser agents for real-world errands. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-067-campaign-authority-review](https://github.com/cainstudio/cain-42-a75-067-campaign-authority-review) | CAIN-42 Agentic-75 product — Agent-to-agent advertising execution. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-068-third-party-agent-review](https://github.com/cainstudio/cain-42-a75-068-third-party-agent-review) | CAIN-42 Agentic-75 product — Bring-your-own-agent advertising. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-069-interop-authority-review](https://github.com/cainstudio/cain-42-a75-069-interop-authority-review) | CAIN-42 Agentic-75 product — Agentic advertising interoperability standards. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-070-brand-agent-review](https://github.com/cainstudio/cain-42-a75-070-brand-agent-review) | CAIN-42 Agentic-75 product — Retailer-controlled agents in search. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-071-proactive-agent-lease-review](https://github.com/cainstudio/cain-42-a75-071-proactive-agent-lease-review) | CAIN-42 Agentic-75 product — Proactive personal assistants. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-072-saved-workflow-review](https://github.com/cainstudio/cain-42-a75-072-saved-workflow-review) | CAIN-42 Agentic-75 product — Reusable user-defined workflow skills. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-073-industrial-knowledge-review](https://github.com/cainstudio/cain-42-a75-073-industrial-knowledge-review) | CAIN-42 Agentic-75 product — Industrial expertise captured as agents. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-074-mobile-expansion-review](https://github.com/cainstudio/cain-42-a75-074-mobile-expansion-review) | CAIN-42 Agentic-75 product — Broader international mobile-agent deployment. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-a75-075-delegation-measurement-review](https://github.com/cainstudio/cain-42-a75-075-delegation-measurement-review) | CAIN-42 Agentic-75 product — Observational evidence of larger task delegation. Signed sample, published rules, offline verifier. | 2026-12-04 |
| [cain-42-agentic-75](https://github.com/cainstudio/cain-42-agentic-75) | CAIN-42 · Agentic 75 — 75 agentic-AI developments, 75 governed products · signed, offline-verifiable evidence | 2026-12-17 |
| [cain-42-agentic-75-live-sweep](https://github.com/cainstudio/cain-42-agentic-75-live-sweep) | All 75 live Agentic-75 governance engines swept from outside: 259/259 verdicts match their published cases. | 2026-12-04 |
| [cain-42-agentic75-evidence](https://github.com/cainstudio/cain-42-agentic75-evidence) | CAIN-42 Agentic-75 product evidence (75 DELIVERABLE SKUs) | 2026-12-16 |
| [cain-a75-001-cain-longproof](https://github.com/cainstudio/cain-a75-001-cain-longproof) | CAIN-A75-001 — CAIN LongProof: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-002-cain-physiproof](https://github.com/cainstudio/cain-a75-002-cain-physiproof) | CAIN-A75-002 — CAIN PhysiProof: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-003-cain-looptrace](https://github.com/cainstudio/cain-a75-003-cain-looptrace) | CAIN-A75-003 — CAIN LoopTrace: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-004-cain-carryproof](https://github.com/cainstudio/cain-a75-004-cain-carryproof) | CAIN-A75-004 — CAIN CarryProof: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-005-cain-origintrace](https://github.com/cainstudio/cain-a75-005-cain-origintrace) | CAIN-A75-005 — CAIN OriginTrace: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-006-cain-swarmlease](https://github.com/cainstudio/cain-a75-006-cain-swarmlease) | CAIN-A75-006 — CAIN SwarmLease: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-007-cain-twinsim](https://github.com/cainstudio/cain-a75-007-cain-twinsim) | CAIN-A75-007 — CAIN TwinSim: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-008-cain-robotgate](https://github.com/cainstudio/cain-a75-008-cain-robotgate) | CAIN-A75-008 — CAIN RobotGate: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-009-cain-labdelta](https://github.com/cainstudio/cain-a75-009-cain-labdelta) | CAIN-A75-009 — CAIN LabDelta: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-010-cain-failforward](https://github.com/cainstudio/cain-a75-010-cain-failforward) | CAIN-A75-010 — CAIN FailForward: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-011-cain-formproof](https://github.com/cainstudio/cain-a75-011-cain-formproof) | CAIN-A75-011 — CAIN FormProof: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-012-cain-bindproof](https://github.com/cainstudio/cain-a75-012-cain-bindproof) | CAIN-A75-012 — CAIN BindProof: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-013-cain-modelmesh](https://github.com/cainstudio/cain-a75-013-cain-modelmesh) | CAIN-A75-013 — CAIN ModelMesh: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-014-cain-memoryseal](https://github.com/cainstudio/cain-a75-014-cain-memoryseal) | CAIN-A75-014 — CAIN MemorySeal: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-015-cain-contextseal](https://github.com/cainstudio/cain-a75-015-cain-contextseal) | CAIN-A75-015 — CAIN ContextSeal: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-016-cain-dreamguard](https://github.com/cainstudio/cain-a75-016-cain-dreamguard) | CAIN-A75-016 — CAIN DreamGuard: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-017-cain-skillseal](https://github.com/cainstudio/cain-a75-017-cain-skillseal) | CAIN-A75-017 — CAIN SkillSeal: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-018-cain-fleetgovern](https://github.com/cainstudio/cain-a75-018-cain-fleetgovern) | CAIN-A75-018 — CAIN FleetGovern: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-019-cain-runtimecage](https://github.com/cainstudio/cain-a75-019-cain-runtimecage) | CAIN-A75-019 — CAIN RuntimeCage: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-021-cain-credseal](https://github.com/cainstudio/cain-a75-021-cain-credseal) | CAIN-A75-021 — CAIN CredSeal: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-022-cain-walletlease](https://github.com/cainstudio/cain-a75-022-cain-walletlease) | CAIN-A75-022 — CAIN WalletLease: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-023-cain-proofpatch](https://github.com/cainstudio/cain-a75-023-cain-proofpatch) | CAIN-A75-023 — CAIN ProofPatch: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-024-cain-codegate](https://github.com/cainstudio/cain-a75-024-cain-codegate) | CAIN-A75-024 — CAIN CodeGate: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-025-cain-fleetforge](https://github.com/cainstudio/cain-a75-025-cain-fleetforge) | CAIN-A75-025 — CAIN FleetForge: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-026-cain-wormseal](https://github.com/cainstudio/cain-a75-026-cain-wormseal) | CAIN-A75-026 — CAIN WORMSeal: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-027-cain-agentlease](https://github.com/cainstudio/cain-a75-027-cain-agentlease) | CAIN-A75-027 — CAIN AgentLease: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-028-cain-mobilegate](https://github.com/cainstudio/cain-a75-028-cain-mobilegate) | CAIN-A75-028 — CAIN MobileGate: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-029-cain-personascope](https://github.com/cainstudio/cain-a75-029-cain-personascope) | CAIN-A75-029 — CAIN PersonaScope: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-030-cain-connectguard](https://github.com/cainstudio/cain-a75-030-cain-connectguard) | CAIN-A75-030 — CAIN ConnectGuard: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-031-cain-graphscope](https://github.com/cainstudio/cain-a75-031-cain-graphscope) | CAIN-A75-031 — CAIN GraphScope: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-032-cain-retrievetrace](https://github.com/cainstudio/cain-a75-032-cain-retrievetrace) | CAIN-A75-032 — CAIN RetrieveTrace: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-033-cain-clinicgate](https://github.com/cainstudio/cain-a75-033-cain-clinicgate) | CAIN-A75-033 — CAIN ClinicGate: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-034-cain-regevidence](https://github.com/cainstudio/cain-a75-034-cain-regevidence) | CAIN-A75-034 — CAIN RegEvidence: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-035-cain-livegate](https://github.com/cainstudio/cain-a75-035-cain-livegate) | CAIN-A75-035 — CAIN LiveGate: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-036-cain-threattrace](https://github.com/cainstudio/cain-a75-036-cain-threattrace) | CAIN-A75-036 — CAIN ThreatTrace: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-037-cain-execgovern](https://github.com/cainstudio/cain-a75-037-cain-execgovern) | CAIN-A75-037 — CAIN ExecGovern: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-038-cain-parallelscope](https://github.com/cainstudio/cain-a75-038-cain-parallelscope) | CAIN-A75-038 — CAIN ParallelScope: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-039-cain-fastlane](https://github.com/cainstudio/cain-a75-039-cain-fastlane) | CAIN-A75-039 — CAIN FastLane: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-040-cain-studiogate](https://github.com/cainstudio/cain-a75-040-cain-studiogate) | CAIN-A75-040 — CAIN StudioGate: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-041-cain-creativetrace](https://github.com/cainstudio/cain-a75-041-cain-creativetrace) | CAIN-A75-041 — CAIN CreativeTrace: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-042-cain-nightlease](https://github.com/cainstudio/cain-a75-042-cain-nightlease) | CAIN-A75-042 — CAIN NightLease: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-043-cain-buildsim](https://github.com/cainstudio/cain-a75-043-cain-buildsim) | CAIN-A75-043 — CAIN BuildSim: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-044-cain-clauseproof](https://github.com/cainstudio/cain-a75-044-cain-clauseproof) | CAIN-A75-044 — CAIN ClauseProof: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-045-cain-approvalgate](https://github.com/cainstudio/cain-a75-045-cain-approvalgate) | CAIN-A75-045 — CAIN ApprovalGate: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-046-cain-ontopolicy](https://github.com/cainstudio/cain-a75-046-cain-ontopolicy) | CAIN-A75-046 — CAIN OntoPolicy: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-047-cain-commercescope](https://github.com/cainstudio/cain-a75-047-cain-commercescope) | CAIN-A75-047 — CAIN CommerceScope: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-048-cain-checkoutlease](https://github.com/cainstudio/cain-a75-048-cain-checkoutlease) | CAIN-A75-048 — CAIN CheckoutLease: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-049-cain-webtoolscan](https://github.com/cainstudio/cain-a75-049-cain-webtoolscan) | CAIN-A75-049 — CAIN WebToolScan: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-050-cain-riskmesh](https://github.com/cainstudio/cain-a75-050-cain-riskmesh) | CAIN-A75-050 — CAIN RiskMesh: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-051-cain-identityseal](https://github.com/cainstudio/cain-a75-051-cain-identityseal) | CAIN-A75-051 — CAIN IdentitySeal: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-052-cain-a2aseal](https://github.com/cainstudio/cain-a75-052-cain-a2aseal) | CAIN-A75-052 — CAIN A2ASeal: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-053-cain-consumerscope](https://github.com/cainstudio/cain-a75-053-cain-consumerscope) | CAIN-A75-053 — CAIN ConsumerScope: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-054-cain-tracebench](https://github.com/cainstudio/cain-a75-054-cain-tracebench) | CAIN-A75-054 — CAIN TraceBench: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-055-cain-memorybench](https://github.com/cainstudio/cain-a75-055-cain-memorybench) | CAIN-A75-055 — CAIN MemoryBench: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-056-cain-benchproof](https://github.com/cainstudio/cain-a75-056-cain-benchproof) | CAIN-A75-056 — CAIN BenchProof: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-057-cain-refusalproof](https://github.com/cainstudio/cain-a75-057-cain-refusalproof) | CAIN-A75-057 — CAIN RefusalProof: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-058-cain-frameworkbench](https://github.com/cainstudio/cain-a75-058-cain-frameworkbench) | CAIN-A75-058 — CAIN FrameworkBench: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-059-cain-browsergate](https://github.com/cainstudio/cain-a75-059-cain-browsergate) | CAIN-A75-059 — CAIN BrowserGate: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-060-cain-labgate](https://github.com/cainstudio/cain-a75-060-cain-labgate) | CAIN-A75-060 — CAIN LabGate: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-061-cain-domainscope](https://github.com/cainstudio/cain-a75-061-cain-domainscope) | CAIN-A75-061 — CAIN DomainScope: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-062-cain-localcage](https://github.com/cainstudio/cain-a75-062-cain-localcage) | CAIN-A75-062 — CAIN LocalCage: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-063-cain-chatapprove](https://github.com/cainstudio/cain-a75-063-cain-chatapprove) | CAIN-A75-063 — CAIN ChatApprove: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-064-cain-agentatlas](https://github.com/cainstudio/cain-a75-064-cain-agentatlas) | CAIN-A75-064 — CAIN AgentAtlas: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-065-cain-mobileseal](https://github.com/cainstudio/cain-a75-065-cain-mobileseal) | CAIN-A75-065 — CAIN MobileSeal: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-066-cain-errandgate](https://github.com/cainstudio/cain-a75-066-cain-errandgate) | CAIN-A75-066 — CAIN ErrandGate: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-067-cain-campaignscope](https://github.com/cainstudio/cain-a75-067-cain-campaignscope) | CAIN-A75-067 — CAIN CampaignScope: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-068-cain-thirdpartyseal](https://github.com/cainstudio/cain-a75-068-cain-thirdpartyseal) | CAIN-A75-068 — CAIN ThirdPartySeal: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-069-cain-interopseal](https://github.com/cainstudio/cain-a75-069-cain-interopseal) | CAIN-A75-069 — CAIN InteropSeal: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-070-cain-brandscope](https://github.com/cainstudio/cain-a75-070-cain-brandscope) | CAIN-A75-070 — CAIN BrandScope: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-071-cain-proactivelease](https://github.com/cainstudio/cain-a75-071-cain-proactivelease) | CAIN-A75-071 — CAIN ProactiveLease: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-072-cain-workflowseal](https://github.com/cainstudio/cain-a75-072-cain-workflowseal) | CAIN-A75-072 — CAIN WorkflowSeal: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-073-cain-plantwise](https://github.com/cainstudio/cain-a75-073-cain-plantwise) | CAIN-A75-073 — CAIN PlantWise: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-074-cain-mobilescale](https://github.com/cainstudio/cain-a75-074-cain-mobilescale) | CAIN-A75-074 — CAIN MobileScale: sealed sample delivery and evidence | 2026-12-04 |
| [cain-a75-075-cain-delegationmeter](https://github.com/cainstudio/cain-a75-075-cain-delegationmeter) | CAIN-A75-075 — CAIN DelegationMeter: sealed sample delivery and evidence | 2026-12-04 |

## Copies of other people's projects

| Repository | What it says about itself | Last change |
| --- | --- | --- |
| [Dream-RSI](https://github.com/cainstudio/Dream-RSI) (copy of zhengkid/Dream-RSI) | The offical repo for "Dream-RSI: Recursive Self-Improvement through Evolving Worlds" | 2026-10-23 |
| [penguin-harness](https://github.com/cainstudio/penguin-harness) (copy of Prism-Shadow/penguin-harness) | 🐧 Self-Evolving Harness OS for RSI | 2026-12-19 |

## Other

| Repository | What it says about itself | Last change |
| --- | --- | --- |
| [cain-42-discovery-files](https://github.com/cainstudio/cain-42-discovery-files) | llms.txt, robots.txt, sitemap.xml and the .well-known manifests that describe the system to machines. The index a crawler sees. | 2026-12-16 |
| [CAIN-42-Enterprise-Trust](https://github.com/cainstudio/CAIN-42-Enterprise-Trust) | - | 2026-12-18 |
| [cain-42-huggingface-space](https://github.com/cainstudio/cain-42-huggingface-space) | Source of the CAIN-42 Hugging Face Space | 2026-12-25 |
| [cain-42-level-e-line](https://github.com/cainstudio/cain-42-level-e-line) | Level-E, OEL/LEV and open-ended lineage | 2026-12-16 |
| [cain-42-mcp-scanner-live-eval](https://github.com/cainstudio/cain-42-mcp-scanner-live-eval) | MCP tool-poisoning scanner tested live on 26 labelled tool definitions: 10/14 malicious caught, 0/12 benign flagged, misses published. | 2026-12-04 |
| [cain-42-memory-provenance-line](https://github.com/cainstudio/cain-42-memory-provenance-line) | Governed memory, provenance, registries and value of information | 2026-12-16 |
| [cain-42-operational-incidents](https://github.com/cainstudio/cain-42-operational-incidents) | CAIN-42 — our own PBFT safety incidents, quarantines, outages and forensic audits, published unedited. | 2026-12-04 |
| [cain-42-papers](https://github.com/cainstudio/cain-42-papers) | CAIN-42 technical papers, bibliographies and claim matrices | 2026-12-16 |
| [cain-42-pbft-live-proof-chain](https://github.com/cainstudio/cain-42-pbft-live-proof-chain) | 3,186 signed PBFT proofs since Sept 2026, every link verifiable; live 4-replica cluster health. | 2026-12-04 |
| [cain-42-probegate](https://github.com/cainstudio/cain-42-probegate) | ProbeGate: prompt-injection red-team for MCP servers. 34/34 SSRF/no-consent scan attempts refused. Re-checkable record. | 2026-12-04 |
| [cain-42-real-workloads-line](https://github.com/cainstudio/cain-42-real-workloads-line) | Real workloads: traffic, code scans, multi-agent memory, precision repair | 2026-12-16 |
| [cain-42-sia-line](https://github.com/cainstudio/cain-42-sia-line) | SIA / RSD / CSP / PPS line: allocation and decidability | 2026-12-16 |
| [cain42-agentscam-shield](https://github.com/cainstudio/cain42-agentscam-shield) | - | 2026-12-19 |
| [cain42-creator-provenance-studio](https://github.com/cainstudio/cain42-creator-provenance-studio) | - | 2026-12-19 |
| [cain42-engineering-activity](https://github.com/cainstudio/cain42-engineering-activity) | Auto-updated public engineering activity report for CAIN Studio (GitHub API based). | 2026-12-27 |
| [cain42-exact-statistics](https://github.com/cainstudio/cain42-exact-statistics) | Exact paired tests on counts, with a worked example of the rounding bug that inflated a CAIN-42 V7 result | 2026-12-16 |
| [cain42-mcc](https://github.com/cainstudio/cain42-mcc) | - | 2026-12-19 |
| [cain42-onememory-vault](https://github.com/cainstudio/cain42-onememory-vault) | - | 2026-12-19 |
| [cain42-state-reconciliation](https://github.com/cainstudio/cain42-state-reconciliation) | - | 2026-12-19 |
| [cain42-v8-repro-prim2-xcomp1](https://github.com/cainstudio/cain42-v8-repro-prim2-xcomp1) | Self-contained reproduction kit for CAIN-42 V8 PRIM-2 (global-context primitive) and XCOMP-1 (two invented primitives compose); stdlib only, no CAIN state | 2026-12-16 |
