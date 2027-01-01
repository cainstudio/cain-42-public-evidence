# CAIN-42 RSI Research Program: D016–D021

CAIN-42 is an AGI research and development platform by FIRME AI Corporation. This experimental RSI program studies governed search improvement, composition, resource allocation, and generalization. These are local, synthetic studies of typed integer and Boolean expression discovery, not demonstrations of AGI or general autonomous improvement.

| Study | Objective and approach | Outcome and disposition |
| --- | --- | --- |
| [D016](D016.md) | Typed composition and an adaptive outer loop | Development 0/24 to 3/24; all five separate synthetic audit arms 0/48. Downstream gate failed; locally verified. |
| [D017](D017.md) | Bounded typed enumeration vs adaptive and cached search | Fresh synthetic audit breadth-first 11/72, adaptive 4/72, cached depth strata 7/72. Advancement failed; local replay. |
| [D018](D018.md) | Protected reservation for depth and work accounting | Reservation reached depth four 96/96 per arm. Primary 27/96 vs 21/96 for D016 and 28/96 for cached enumeration. Advancement failed; local replay. |
| [D019](D019.md) | Hybrid frontier policy, aggregate prior, and policy selection | 585 development trials; primary hybrid 2/16 vs both D017 controls at 4/16. Both proposals rejected; clean-clone verification. |
| [D020](D020.md) | Factor conditional synthesis into typed partition obligations | 23/64 vs 1/64 and 18.98% fewer scalar operations; adjusted p=.0546875 and an arithmetic regression. Gate failed; indexed follow-up rejected; clean-clone verification. |
| [D021](D021.md) | Replicate partition synthesis and diagnose arithmetic composition separately | Original 24/96 vs 0/96; adjusted p=.25. Separate fallback 36/48 vs 24/48, only X2 improved and X4 stayed at zero. Both gates failed; clean-clone verification. |

**Status for this series:** AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. Second-order RSI, matched-budget superiority, and fresh-family generalization: NOT ESTABLISHED. Independent scientific replication and external certification: NOT PERFORMED for D016–D021. Final independent evaluation: BLOCKED pending independent custody. These statements do not describe separate CAIN-42 audits or KSR engine reproductions.

## Evidence and reproduction

Clone the public archive, pin the release commit listed in the release receipt or GitHub history, then run:

```sh
git clone https://github.com/cainstudio/cain-42-public-evidence.git
cd cain-42-public-evidence/research/d016-d021
sha256sum --strict -c SHA256SUMS
python3 verify_public.py
```

The dependency-free checker reconstructs the two separate D021 results, paired fallback test, family breadth, and work totals from the [public numerical projection](outcomes.json). The [provenance register](PROVENANCE.json) records the exact original commit, manifest hash, SHA-256 of each sealed artifact and what was or was not exported. The reports are public-safe renderings, not rewritten originals. No runnable private engines, full candidate trees, task examples, diagnostic traces, counterexamples or holdout content are in the release. A digest supports byte identification, not independent attestation. Raw campaign replay still requires access to the frozen source packages; public checksum and numerical validation are narrower.

See the [public RSI index](https://github.com/cainstudio/cain42-rsi), [benchmark specifications](https://github.com/cainstudio/cain42-synth-playground), and [2027 research roadmap](RSI_RESEARCH_ROADMAP_2027.md).
