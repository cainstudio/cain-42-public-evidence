# Directive 202: Class E qualification infrastructure
30 December 2026. **Genuine outside submissions: 0. Class E: not reached. All submissions in the tests are invented.**

**What it does:** takes a replication package, checks 54 requirements, combines them with the signed records of four people and decides. It fails closed.

**Baseline.** Commit `326c850b565a1ba453a78ba5428f3373921d37d8`. "D201" is taken here as the Class E kit published that day. **Older reports named D201 and D202 exist in this project and are about something else** (the witness of the approval gate); they were not touched. The kit was not changed.

**Built:** intake, evidence, independence, reproducibility, statistics, attack tests, decision, command line, demonstration. Python standard library only.

**Results:** 39 of 39 tests; 89 of 93 attacks caught; 0 of 14 honest packages refused.

**Most useful find:** real results must be whole numbers of bins (R06). Our 1,200 real groups are, 300 random ones were not.

**Not solved:** CAIN still holds the trust store, and nobody outside has read this program. All: [risks](CLASS_E_RESIDUAL_RISK_REGISTER.md). Verdicts: [audit](CLASS_E_D202_RELEASE_READINESS_AUDIT.md).

**Documents:** [CLASS_E_ADVERSARIAL_TESTING_STANDARD](CLASS_E_ADVERSARIAL_TESTING_STANDARD.md), [CLASS_E_D202_RELEASE_READINESS_AUDIT](CLASS_E_D202_RELEASE_READINESS_AUDIT.md), [CLASS_E_EVIDENCE_INTEGRITY_STANDARD](CLASS_E_EVIDENCE_INTEGRITY_STANDARD.md), [CLASS_E_EXTERNAL_REVIEWER_WORKFLOW](CLASS_E_EXTERNAL_REVIEWER_WORKFLOW.md), [CLASS_E_INDEPENDENCE_AUDIT_STANDARD](CLASS_E_INDEPENDENCE_AUDIT_STANDARD.md), [CLASS_E_OPERATIONAL_DEPLOYMENT_GUIDE](CLASS_E_OPERATIONAL_DEPLOYMENT_GUIDE.md), [CLASS_E_QUALIFICATION_ARCHITECTURE](CLASS_E_QUALIFICATION_ARCHITECTURE.md), [CLASS_E_QUALIFICATION_DECISION_STANDARD](CLASS_E_QUALIFICATION_DECISION_STANDARD.md), [CLASS_E_QUALIFICATION_TEST_REPORT](CLASS_E_QUALIFICATION_TEST_REPORT.md), [CLASS_E_REPRODUCIBILITY_VERIFICATION_STANDARD](CLASS_E_REPRODUCIBILITY_VERIFICATION_STANDARD.md), [CLASS_E_RESIDUAL_RISK_REGISTER](CLASS_E_RESIDUAL_RISK_REGISTER.md), [CLASS_E_SECURITY_THREAT_MODEL](CLASS_E_SECURITY_THREAT_MODEL.md), [CLASS_E_STATISTICAL_VALIDATION_STANDARD](CLASS_E_STATISTICAL_VALIDATION_STANDARD.md), [CLASS_E_SUBMISSION_ENGINE_SPECIFICATION](CLASS_E_SUBMISSION_ENGINE_SPECIFICATION.md).
