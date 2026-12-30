# Directive 134: connecting different systems, answered from the evidence so far
Report of 30 December 2026. **No new experiment, and no connection to an outside system was made for it.** It puts finished tests beside the questions of the directive. Written by one AI session, criticised by a second one: an internal check.

**A network of different intelligent systems that gets better at working together over generations is not shown. We found no finished test in which an independently developed system solved a task together with ours.** What we have is one-way use: [Lean, an outside proof checker, accepted 93 of 93 proofs](hypotheses-proofs-tracing-2026-12-29) that our program wrote (exploratory, old mathematics), and [language models judged made-up studies](self-critic-test-2026-12-29), no better than a fixed program. Outside AI audits judged our work. Nobody shared a task or learned from the other. We searched our public registry and repositories by words; a test described in other words would escape. Our own parts mostly run separately.

**What exists: a test of handing rules on without changing their meaning, two small tests of tools that check connections, and tests of programs of one author that share what they learned.**

## 1. Handing a rule on without changing it
From [one exploratory test](rule-through-translations-2026-12-30): a made-up rule in a fixed form goes through five translators, and one of them makes one mistake. The author of the protections chose the kinds of mistake, so 100% reads better than it is.

| Protection | Mistakes noticed, mean of ten kinds | False alarms |
|---|---|---|
| each translator reads its own text back | 70%, none of the habits a translator always repeats | 0% |
| another translator reads it back | 100% | 0% |
| **a 16-character fingerprint of the sorted form, made by the sender** | **100%** | **1%** |

- **The known, simple protection was enough,** so a method of our own has no room here.
- **It sees the form, not the meaning:** the same rule in other words set off a false alarm in 300 of 300 cases.
- **It must be made from what the sender means, before the rule is written down.** Made from the written text, it missed 44 to 62% of the shared wrong habits.
- When 10 to 90% of the parties shared a wrong habit, a second reader missed 47 to 57% of the misunderstandings. **Two systems that agree can be wrong in the same way.**
- The 100% follows largely from how the test was built. Free text was not tested.

## 2. Checking what one connects to
Both tests are our own, small, and concern the connection standard MCP. The tools themselves are not public.

| Tool | Result | Limit |
|---|---|---|
| [A scanner that reads the description of a tool before it is used](https://github.com/cainstudio/cain-42-mcp-scanner-live-eval) | 10 of 14 malicious descriptions caught, 0 of 12 harmless ones flagged as dangerous | **4 of 14 missed.** 26 cases written by us. It is no proof that a tool is safe |
| [The guard of a test tool for MCP servers](https://github.com/cainstudio/cain-42-probegate) | 34 of 34 unsafe requests refused | only the guard was tested, not whether the tool judges servers rightly; a name that changes its address later was not tried |

## 3. Does sharing between programs help?
The programs came from one author, spoke one form and trusted one computer. So these rows say little about different systems. More on [the page about cooperation](DIRECTIVE_126.md) and [the page about learning together without giving data away](DIRECTIVE_127.md).

| Test | Result | |
|---|---|---|
| [Search methods that hand solutions on](coordination-and-memory-2026-12-29), planned, minus is better | -0.208 (-0.344 to -0.073) | supported |
| The same: a coordinator that adapts, against the best single method | -0.039 (-0.131 to +0.052) | not shown |
| [Teams of searchers at equal computing](offline-experiments-2026-12-27), pilot | no honest team won | not shown |
| [One of three members lies](one-liar-in-a-team-2026-12-30), exploratory | believing everything was worse than working alone in one of two kinds of world | |

## Gates
| Gate | State | Why |
|---|---|---|
| G1 finds and describes the abilities of connected systems | PARTIAL | a list of [our own public repositories](FIRME_AI_REPOSITORY_MAP.md), what each says about itself: a list for people, not checked, and no program reads it. The scanner in part 2 reads descriptions of tools |
| G2 hands knowledge on faithfully | PARTIAL | made-up rules in a fixed form only |
| G3 more together than alone | NOT RUN as asked | no different systems were joined. Nearest: among search methods and teams of one author, no advantage over the best single one was shown, see 3 |
| G4 safe work across separate owners | NOT RUN | see [Directive 127](DIRECTIVE_127.md) |
| G5 improves its way of connecting | NOT RUN | |
| G6 better than fixed rivals | NOT RUN as asked | nearest: a known method was enough; none of our own was tested |
| G7 withstands attacks on connections | PARTIAL | part 2, cases written by ourselves; 4 of 14 missed. **Against us:** [an outside AI audit](audit-scan-13) found four ways around the permission check |
| G8 works with systems never seen | NOT RUN | |
| G9 checked by outsiders | NOT RUN | |
| G10 growth over generations | NOT RUN | |

**The states:** PARTIAL: some evidence, not all that the gate asks for. NOT RUN: not tested.

**Permission:** the full chain of the directive, from proposal to stored evidence, has [no joint experiment](FIRME_AI_REPOSITORY_MAP.md). A connection is never a permission, and a signature shows who sent something, not that it is true. These are rules, not results.

**Left out on purpose:** details of faults in our own programs that are not repaired yet.

## What we recommend
**No new protocol of our own.** Known standards exist, and in the one test we have a known method was enough. What is missing is one honest test with a system that somebody else built. That needs the yes of its owner and of ours first.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
