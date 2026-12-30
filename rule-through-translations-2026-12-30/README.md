# Does a rule survive five translations between programs?
30 December 2026. Exploratory internal test.

**A known, simple protection is enough here: the sender adds a 16-character fingerprint of the rule in a sorted form. We build nothing of our own for this.**
**Made-up rules in a fixed form. No free text, no AI model, no understanding of language. The programs were built by an AI coding agent. This is not self-improvement.**

A rule with limits, units, "and"/"or", a degree of sureness, sources and an end date is translated five times: sentence, table, or a program line that says the opposite. Units and order may change freely. One translator makes one of ten mistakes. Three of these are habits: the same translator misreads its own text too.

| Protection | Mistakes noticed, mean of ten kinds | False alarms | Extra length |
|---|---|---|---|
| number of conditions sent along | 10% | 0% | 2 characters |
| six worked examples | 42% | 17% | about 280 |
| each translator reads its own text back | 70%, **and none of the habits** | 0% | none, double work |
| another translator reads it back | 100% | 0% | none, double work |
| the message is sent twice by others | 100% | 0% | a second message |
| **fingerprint of the sorted form, made by the sender** | **100%** | **1%** | **16 characters** |

300 chains for each kind of mistake; two more runs with 150 each agree.

## Where the fingerprint fails
- **It sees the form, not the meaning.** The same rule written with other words ("a and (b or c)" multiplied out) means the same in 300 of 300 cases and sets off an alarm in all 300.
- **Only the sender may make it, once.** Made again by the faulty translator it notices 0 of 292 changed rules. Against deliberate changes a signature is needed.
- A sender who is wrong is not noticed.
- For the rule itself, three deciding cases for every condition (just below, at and just above the limit) did as well in a separate test: all of five kinds of mistake, no false alarm in 300, about 580 characters. They cannot see changed sources, dates or sureness.

## When several programs share the same wrong habit
With the habit in 10 to 90% of the parties, a second reader misses 47 to 57% of the misunderstandings, and reading back by a helper 43 to 52%. The fingerprint of what the sender **means** missed none; a fingerprint of the **written text** missed 44 to 62%. So it must be made before the rule is written down.

## What we got wrong first
We had called it a "fingerprint of the meaning", had written that it would miss shared habits, and had listed two protections that could not have raised an alarm in our program at all. Two other sessions found this; the two rows are gone.

## Limits
- 100% follows largely from the construction: a fixed form, one mistake per chain, mistakes chosen by the author of the protections.
- Free text has no sorted form; there this result says nothing.
- All sessions run on AI models of the same family, so this is an internal check.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 check.py` makes all five outputs again and compares them (Python 3 only, no other packages, about a minute).
