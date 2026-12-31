# Threats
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

**The boundary we cannot close with code:** whoever controls this repository and `registry.json` controls the outcome. CAIN controls both today. See risk 1.
