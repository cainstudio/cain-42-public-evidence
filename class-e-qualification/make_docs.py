"""Writes docs/ from the requirements in the code and from the last test results, so that text and program cannot drift apart. python3 -B make_docs.py [--check]"""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H)); from classe.frozen import *; from classe import safe, pipeline
R = json.loads((H / "tests/attack_report.json").read_text()); T = json.loads((H / "tests/test_results.json").read_text()); S = json.loads((H / "demo_reports/summary.json").read_text())["scenarios"]
OPEN = "**Genuine outside submissions: 0. Class E: not reached. All submissions in the tests are invented.**\n"
def table(k): return "| Id | Requirement | How | Settled by | What it cannot see |\n|---|---|---|---|---|\n" + "".join(f"| {i} | {q[1]} | {q[2]} | {q[3] or 'program'} | {q[4] or '-'} |\n" for i, q in REQ.items() if q[0] in k)
def attacks(*k): return "| Attack | State | Caught by |\n|---|---|---|\n" + "".join(f"| {x['name']} | {x['state']} | {'**not caught**' if x['detected'] is False else 'treated as an ordinary name' if x['detected'] is None else ', '.join(x['expected'])} |\n" for x in R["cases"] if x["kind"] == "attack" and x["family"] in k)
def tests(*k): return "Tests (`tests/test_all.py`): " + ", ".join(f"`{n}`" for n in T["results"] if n.split(".")[0] in k) + ".\n"
D = {}
D["CLASS_E_QUALIFICATION_ARCHITECTURE"] = f"""# Architecture
{OPEN}
```
package -> safe.unpack -> checks.intake -> evidence, independence, reproducibility, statistics
                                                          |
trust store (registry.json) + signed review records -> decide.settle -> decide.decide -> reports
```
| Part | File |
|---|---|
| Frozen requirements, limits, states | `classe/frozen.py` |
| Untrusted input: archives, JSON, CSV | `classe/safe.py` |
| Five check engines | `classe/checks.py` |
| Review records, independence level, decision | `classe/decide.py` |
| One run, reports | `classe/pipeline.py` |
| Signatures without extra packages | `classe/ed25519.py` |
| Tools for replicators | `classe/seal.py` |
| Controlled execution, never called by the checks | `classe/execute.py` |
| Command line | `qualify.py` |

{len(REQ)} requirements, all mandatory. {sum(q[3] is None for q in REQ.values())} are settled by the program, {sum(q[3] is not None for q in REQ.values())} only by people with signed records.

**Four things that are kept apart.** Integrity: nothing was changed (E01 to E03, E06, E07). Authenticity: who holds the key (E04, E05). Provenance: what came from what, and when (E06 to E09, E11). Scientific validity: whether the finding holds (R and S, and only as far as they reach).

**Compatibility.** The kit in `class-e-replication-kit` is unchanged (`D201_BASELINE.txt`). This standard asks for five more files than the kit; a package made with the kit alone is INCOMPLETE and gets a list. {tests('Compatible')}"""
D["CLASS_E_SUBMISSION_ENGINE_SPECIFICATION"] = f"""# Submission intake
{OPEN}
## The package
A folder, zip or tar with exactly these files, and the folders {', '.join(f'`{f}/`' for f in FOLDERS)}:
| File | Content |
|---|---|
| `ATTESTATION.json`, `.sig` | template of the kit, filled in; Ed25519 signature over the file, 64 bytes or base64 |
| `PLAN.md` | template of the kit |
| `plan.json` | the same for programs: `study`, `replication_id`, `spec_sha256`, `protocol_sha256`, `params`, `lines` (list of `line`, `seed`), `tests`, `correction`, `program_sha256`, `published_utc`, `differences` |
| `environment.json` | `os`, `arch`, `language`, `hardware`, `machine_id_sha256` (digest of the machine id, not the id) |
| `run.jsonl` | one object per attempt: `line`, `seed`, `start_utc`, `end_utc`, `exit`, and `note` if it failed |
| `chain.jsonl` | evidence chain, see the integrity standard |
| `results.csv` | `{','.join(COLUMNS)}`, at least {DECIMALS} decimals |
| `analysis.json` | `tests`, `correction`, `results` (F1 to F5 with `mean`, `median`, `p_holm`), `result` |
| `SHA256SUMS` | every file except itself, the attestation and the signature |

Fixed texts: `tests` = `wilcoxon signed-rank, two-sided`, `correction` = `holm over F1 to F5`. `params` = `{json.dumps(PARAMS)}`

**Identifier:** `CE-` and the first 32 digits of the SHA-256 over all names and digests. Folder, zip and tar give the same one.

## States
{chr(10).join(f'- **{a}** can become: {", ".join(sorted(b)) or "nothing, a new package is a new submission"}' for a, b in MOVES.items())}

STRUCTURALLY_VALID says only that the files can be read. No state can be skipped (`Decision.test_states_cannot_be_skipped`).

## Requirements
{table(['intake'])}
## Attacks on it
{attacks('submission', 'package')}"""
D["CLASS_E_INDEPENDENCE_AUDIT_STANDARD"] = f"""# Independence
{OPEN}
| Level | Means |
|---|---|
| I0 | not established: evidence against it, or not even declared completely |
| I1 | declared, nothing corroborated |
| I2 | evidence was reviewed, something is still open |
| I3 | corroborated by a reviewer on all {len(TOPICS)} topics, within the documents that were looked at |

Only I3 allows Class E. Different names or employers never lead beyond I1.

**Topics:** {', '.join(t.replace('_', ' ') for t in TOPICS)}. For each, the evidence verifier signs what kind of evidence there is (`self_declaration`, `documentary_evidence`, `technical_evidence`, `independent_corroboration`), what was found (`clear`, `concern`, `unresolved`) and the digest of the document. Evidence that is not in the package or in `review/documents` counts as a declaration.

**Conflicts of interest** of replicator and reviewers are collected in `conflicts.json` of every report.

**The registry** (`registry.json`) holds names, keys and machines of the original team. It now has the public names and the key of the auditor of Scan 23. Machines and the team's own keys are **not registered yet**: until they are, I03 and I06 see little.

**Common source text.** I05 compares runs of {ANCESTRY_K} tokens, with names, numbers and texts ignored, in both directions; limit {ANCESTRY_LIMIT:.0%}. Checked against Python's own library: no file is accused. Before the final version two data tables were; runs with fewer than {ANCESTRY_KINDS} different tokens are ignored since.

{table(['independence'])}
{attacks('independence')}
{tests('Ancestry', 'Reviewers')}"""
D["CLASS_E_EVIDENCE_INTEGRITY_STANDARD"] = f"""# Evidence: integrity, authenticity, provenance
{OPEN}
**Chain.** One JSON object per line in `chain.jsonl`: `n` (1, 2, ...), `prev` (digest of the record before, 64 zeros at the start), `event`, `replication_id`, `utc`, `artifacts` (file name to SHA-256), `digest` (SHA-256 of the record without `digest`, keys sorted, no spaces). Mandatory events in this order: {', '.join(EVENTS)}. `replication_id` is chosen in the plan; the submission identifier is calculated from the finished package and cannot be inside it.

**What holds it together:** signature -> attestation -> SHA256SUMS -> every file, the chain included.

**A chain does not show that the evidence is true.** Its owner can write it in one go afterwards. Only an outside time stamp of the plan (E11) shows that something existed before the run.

**Keys.** A key inside the package proves nothing about its owner. E05 passes only if the reviewers registered it from another source and wrote down which.

{table(['evidence'])}
{attacks('evidence')}
{tests('Signatures', 'Damage')}"""
D["CLASS_E_REPRODUCIBILITY_VERIFICATION_STANDARD"] = f"""# Reproducibility
{OPEN}
Results: {', '.join(RESULTS)}. A check that stops with an error is INCOMPLETE (`Whole.test_an_error_in_a_check_blocks`).

**Limits, fixed before any submission:**
| Limit | Value | Why |
|---|---|---|
| reported against recalculated mean and median | {TOL_REPORTED} points | three decimals plus rounding |
| rerun of the same program | {TOL_RERUN} points | the same program, seed **and kind of machine** must give the same numbers, see below |
| decimals in the raw rows | {DECIMALS} | needed for R06 |

**R06, whole bins.** Waste comes from counting bins. The four arms of a cycle are scored on the same instances, so one whole number, the lower bound, must turn all four values into whole numbers of bins. It is searched within {WINDOW} around {', '.join(f'{v} ({k})' for k, v in LOW.items())}. All 1,200 groups of our two real data sets pass; of 300 random groups none did. It finds numbers that were changed by hand. It does not find numbers invented with this rule in mind.

**A rerun on another kind of machine can differ without anybody doing anything wrong.** We saw it with our own study: see [PLATFORM_NOTES.md](../PLATFORM_NOTES.md). The limit stays as it is. If `compare` finds differences, the verifier repeats the lines on the kind of machine named in `environment.json`; only a difference there counts as FAIL. If no such machine is available, R10 is NOT_VERIFIABLE, not FAIL.

**Whether the program really does what the specification says** is seen only by a reviewer who runs it again (R10): `qualify.py execute` starts it on explicit permission, with limits, never as root; `qualify.py compare` compares the rows.

{table(['reproducibility'])}
{attacks('protocol')}
{tests('Execute')}"""
D["CLASS_E_STATISTICAL_VALIDATION_STANDARD"] = f"""# Statistics
{OPEN}
F1 to F5 are calculated again from the raw rows, twice: here and with `check_submission.py` of the kit. Both were written by CAIN; the statistical reviewer (S11) is there for what both have wrong.

**Reported for each question:** number of lines, mean, median, spread, 95% bootstrap interval, lines better and worse, Wilcoxon p, Holm-corrected p, effect in standard deviations, the smallest effect this number of lines finds 4 times in 5, trimmed mean, both halves.

**Five words that do not mean the same.** *Significant:* unlikely by chance. *Important:* large enough to matter; no limit was fixed, so none is claimed. *Reproducible:* the same rows come out again (R10). *Robust:* trimmed mean and halves are shown, not judged. *General:* not tested; one small search, one kind of task.

An unclear result stays NOT REPLICATED. A result against us can qualify like any other (`Decision.test_a_result_against_us_can_qualify`).

{table(['statistics'])}
{attacks('statistics')}
{tests('Statistics', 'Compatible')}"""
D["CLASS_E_ADVERSARIAL_TESTING_STANDARD"] = f"""# Attack tests
{OPEN}
`tests/attacks.py` changes a complete invented package and sends it through the whole pipeline. Each attack names the requirements that must catch it. Many come from the owner of the key, who makes digests, chain and signature anew. `attack_report.json` holds what was expected and found. It is bound to the digest of the code: after any change to the code, X01 blocks until the tests have run again.

**Result:** {R['detected']} of {R['attacks']} caught, {len(R['controls_wrongly_refused'])} of {R['controls']} honest variations refused. **These are attacks we thought of ourselves. The share says nothing about attacks we did not think of.**

**Not caught by any program:** {'; '.join(R['not_detected'])}. They stop at UNDER_REVIEW, because people have to confirm the time stamp, the identity and a rerun.

**Honest variations:** {', '.join(x['name'] for x in R['cases'] if x['kind'] == 'control')}.

Attacks on the review itself: `Reviewers.test_attacks_on_the_review`. Random damage: `Damage.test_random_damage`, 200 packages."""
D["CLASS_E_QUALIFICATION_DECISION_STANDARD"] = f"""# Decision
{OPEN}
| Rule | Enforced by |
|---|---|
| No complete evidence, no qualification | every requirement must be PASS |
| No verified independence, no claim of an independent replication | I09 needs level I3 |
| No frozen protocol, no valid replication | R01 to R03 |
| No valid statistics, no positive conclusion | S01 to S11 |
| No independent verification, no Class E | Q01, Q02 and the signed records |

QUALIFIED needs PASS for all {len(REQ)} requirements. `Decision.test_qualified_can_be_reached_and_every_single_gap_blocks_it` shows that the state can be reached, and tries every requirement with FAIL, INCOMPLETE, NOT_VERIFIABLE and missing: {4 * len(REQ)} cases, all blocked. A package marked as synthetic never qualifies.

Faults of our own infrastructure (S04, X01) block, but do not reject a submission.

**Five separate answers in every decision:** infrastructure ready, submission accepted, replication verified, independent replication, scientific qualification. The result by the rule (REPLICATED, CONTRADICTED, NOT REPLICATED) stands beside them.

A designation reads "Class E for {STUDY} only".

{table(['review', 'infrastructure'])}
{tests('Decision')}"""
D["CLASS_E_EXTERNAL_REVIEWER_WORKFLOW"] = f"""# Workflow
{OPEN}
| Step | Who | What |
|---|---|---|
| 1-2 | replicator | read [SPEC.md](../../class-e-replication-kit/SPEC.md) and [the protocol](../../class-e-replication-kit/CLASS_E_PROTOCOL.md) |
| 3 | replicator | write an own program; publish plan and time stamp |
| 4 | replicator | run; add chain events when they happen: `qualify.py record FOLDER run_started 2027-01-31T12:00:00Z` |
| 5-6 | replicator | `qualify.py seal FOLDER`, enter the digest, sign with an own tool |
| 7 | replicator | publish in an own place, tell CAIN in an issue |
| 8 | administrator | `qualify.py check PACKAGE --out REPORT` |
| 9 | evidence verifier | look at identity, ties, time stamp; sign the eleven topics |
| 10 | evidence verifier | run some lines again on a throw-away machine; sign R10 |
| 11 | statistical reviewer | check analysis and limits; sign S11 |
| 12 | adjudicator | read everything; sign QUALIFY or REFUSE with a reason |

**Who may do what.** The original team writes the specification and answers in public; it decides nothing. CAIN may be the administrator. Verifier, statistical reviewer and adjudicator are three people outside CAIN, and none is the replicator (Q01).

**A review record** is `ROLE.json` with `ROLE.json.sig` (base64) in the review folder; documents go into `documents/`. Fields: `submission_id`, `role`, `name`, `public_key` (hex), `conflict_present`, `conflicts`, `date_utc`, `checks` (id to `result`, `statement`, `evidence` digests), for the verifier `independence.topics`, for the adjudicator `decision` and `reason`. Examples: `tests/fixtures.py`, `review()`.

Which checks each role settles: {'; '.join(f"{r.replace('_', ' ')}: {', '.join(i for i, q in REQ.items() if q[3] == r)}" for r in ROLES[1:])}.

**Nobody has been appointed yet.**"""
D["CLASS_E_OPERATIONAL_DEPLOYMENT_GUIDE"] = """# Use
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

**Needs from outside, for people only:** the time stamp service (E11), the place of publication (E12), a machine for the rerun (R10). `execute` needs Linux or macOS."""
D["CLASS_E_SECURITY_THREAT_MODEL"] = f"""# Threats
**Protected:** the decision, the reviewer's computer, the submitted evidence.
**Attackers:** a replicator who wants a result; a stranger with a harmful package; **the original team, which gains most from a false Class E.**

| Threat | Answer | Test |
|---|---|---|
| paths, links, devices, archive bombs, many files | refused in `safe.unpack`, never repaired | attacks "package" |
| damaged or malicious JSON, CSV | strict readers with limits; nothing is unpickled | `Damage` |
| submitted code is started | the checks never start, import or compile it | `Whole.test_submitted_code_is_never_started` |
| commands in file names | no shell anywhere | attack "command in a file name" |
| submitted text misleads readers of the report | shortened; table and link characters replaced | none, see risk 9 |
| forged signatures, weak keys | RFC 8032 vectors, range checks, small-order keys refused | `Signatures` |
| one person, several roles | Q01 | `Reviewers` |

**Not a sandbox.** `execute` limits time, memory and file size and gives an empty environment. A started program can still read what its user can read and use the network. Use a throw-away machine.

**The boundary we cannot close with code:** whoever controls this repository and `registry.json` controls the outcome. CAIN controls both today. See risk 1."""
risks = [("CAIN controls the code, the frozen limits and the trust store, and could register friendly reviewers", "high", "open", "an outside body keeps the trust store and publishes its decisions"),
 ("No verifier, statistical reviewer or adjudicator has been appointed", "high", "open", "find three people outside CAIN"),
 ("Results can be invented so that everything fits", "high", "only R10 finds it", "always rerun, with lines chosen by the reviewer"),
 ("A false identity or hidden tie", "high", "only people find it", "E05 through a second channel; talk to the person"),
 ("Lines dropped before the plan is published", "high", "only an outside time stamp helps", "E11 is mandatory"),
 ("Machines and keys of the original team are not registered", "medium", "open", "the team hands in the list before the first review"),
 ("A translation of our program into another language is not seen", "medium", "open", "the reviewer reads the program"),
 ("Both statistics programs come from CAIN", "medium", "S11", "the statistical reviewer uses a third program"),
 ("Text of the submission in the report could mislead a reader or an AI assistant", "low", "partly", "treat the column 'Seen' as a quotation"),
 ("S07 refuses about 1 honest study in 330", "low", "accepted", "a refused study can be explained in an issue"),
 ("The program was written and tested by one AI assistant in one day; nobody else has read it", "high", "open", "an outside security and statistics review before the first real decision"),
 ("A rerun on another processor can take another path, so an honest replication could look wrong", "medium", "found on 31 December 2026, instructions added", "repeat on the kind of machine named in environment.json; replicators can avoid exp or fix the library"),
 ("Names D201 and D202 are used twice in this project", "low", "disclosed", "older reports with these numbers are about the witness gate")]
D["CLASS_E_RESIDUAL_RISK_REGISTER"] = "# Remaining risks\n| No. | Risk | Weight | State | What would help |\n|---|---|---|---|---|\n" + "".join(f"| {i} | {' | '.join(r)} |\n" for i, r in enumerate(risks, 1))
D["CLASS_E_QUALIFICATION_TEST_REPORT"] = f"""# Test report
{OPEN}
| Measure | Value |
|---|---|
| Tests passed | {T['passed']} of {T['tests']}, {len(T['skipped'])} skipped |
| Attacks caught | {R['detected']} of {R['attacks']} |
| Attacks not caught (false negatives) | {len(R['not_detected'])}: {'; '.join(R['not_detected'])} |
| Honest packages refused (false positives) | {len(R['controls_wrongly_refused'])} of {R['controls']} |
| Digest of the tested code | `{R['code_sha256']}` |

**Found by these tests and repaired:** two data tables of the Python library were taken for copies of our code; the numbers in the signed attestation were not compared with the rows; the digest of the plan in the attestation was not checked; copied code could be hidden by wrapping other code around it; the first clean-room run showed that reports differed in the last digits of p between C libraries, and that reports on incomplete packages contained a temporary folder name; the second one showed that ties in very coarse numbers depended on the Python version.

## Every test
| Test | Result |
|---|---|
{chr(10).join(f'| {k} | {v} |' for k, v in T['results'].items())}

## Demonstration
| Scenario | State | Independence | Passed | FAIL | INCOMPLETE | NOT_VERIFIABLE |
|---|---|---|---|---|---|---|
{chr(10).join(f"| {s['scenario']} | {s['state']} | {s['independence']} | {s['passed']} of {s['of']} | {', '.join(s['failed']) or '-'} | {', '.join(s['incomplete']) or '-'} | {', '.join(s['not_verifiable']) or '-'} |" for s in S)}

The second row has invented reviewers. It stays at VERIFIED, because an invented submission can never qualify.

## All attacks
{attacks('evidence', 'submission', 'independence', 'statistics', 'protocol', 'package', 'not seen')}"""
clean = H / "tests/clean_room.txt"; clean = clean.read_text().strip() if clean.exists() else "not run"
D["CLASS_E_D202_RELEASE_READINESS_AUDIT"] = f"""# Readiness audit
| | Criterion | Met | Evidence |
|---|---|---|---|
| A | whole architecture implemented | yes | `classe/`, `qualify.py` |
| B | every component has tests | yes | {T['passed']} of {T['tests']} |
| C | tampering fixtures found | yes | attacks "evidence": all caught |
| D | declarations and corroboration kept apart | yes | `Reviewers`: levels I1, I2, I3 |
| E | statistics recalculated from raw rows | yes | S04, `Compatible` |
| F | decision fails closed | yes | {4 * len(REQ)} single gaps, all blocked |
| G | demonstration runs | yes | `demo.py` |
| H | works offline in a clean place | yes | below |
| I | kit unchanged | yes | `D201_BASELINE.txt` |
| J | boundaries and risks documented | yes | threat model, {len(risks)} risks |
| K | all documents present | yes | 15 |
| L | manifest written and checked | yes | `SHA256SUMS`, checked with sha256sum |
| M | no hidden critical defects | yes, as far as we know | {len(T['skipped'])} skipped tests; open risks are listed |

## Clean place
```
{clean}
```

## Verdicts
**A. Infrastructure: COMPLETE** as software, by the criteria above, checked by its author only.

**B. Readiness for Class E: CONDITIONALLY READY.** A package can be handed in and checked today. **It cannot be qualified yet.** What is missing:
1. Three reviewers outside CAIN.
2. A trust store that CAIN does not control alone.
3. An outside review of this program.
4. The machines and keys of the original team in the registry.

| Count | |
|---|---|
| genuine outside submissions | 0 |
| independently corroborated researchers | 0 |
| independently verified replications | 0 |
| failed submissions | 0 |
| pending reviews | 0 |
| open blockers | 4, above |
| Class E designations | **none** |"""
D["D202_MASTER_IMPLEMENTATION_REPORT"] = f"""# Directive 202: Class E qualification infrastructure
30 December 2026. {OPEN}
**What it does:** takes a replication package, checks {len(REQ)} requirements, combines them with the signed records of four people and decides. It fails closed.

**Baseline.** Commit `{(H / 'D201_BASELINE.txt').read_text().split()[1]}`. "D201" is taken here as the Class E kit published that day. **Older reports named D201 and D202 exist in this project and are about something else** (the witness of the approval gate); they were not touched. The kit was not changed.

**Built:** intake, evidence, independence, reproducibility, statistics, attack tests, decision, command line, demonstration. Python standard library only.

**Results:** {T['passed']} of {T['tests']} tests; {R['detected']} of {R['attacks']} attacks caught; {len(R['controls_wrongly_refused'])} of {R['controls']} honest packages refused.

**Most useful find:** real results must be whole numbers of bins (R06). Our 1,200 real groups are, 300 random ones were not.

**Not solved:** CAIN still holds the trust store, and nobody outside has read this program. All: [risks](CLASS_E_RESIDUAL_RISK_REGISTER.md). Verdicts: [audit](CLASS_E_D202_RELEASE_READINESS_AUDIT.md).

**Documents:** {', '.join(f'[{n}]({n}.md)' for n in sorted(D))}."""
if __name__ == "__main__":
    bad = []
    for n, t in D.items():
        p = H / "docs" / f"{n}.md"; t = t.rstrip() + "\n"
        if "--check" in sys.argv: bad += [n] if not p.exists() or p.read_text() != t else []
        else: p.write_text(t)
    print(f"{len(D)} documents", "differ: " + ", ".join(bad) if bad else "fit"); sys.exit(bool(bad))
