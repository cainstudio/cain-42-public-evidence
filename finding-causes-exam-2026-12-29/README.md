# Can a program find causes by choosing its own experiments? (29 December 2026)
**In small made-up worlds: yes, with textbook methods. A learned way of choosing experiments did not beat the textbook, and knowing the causes made predictions worse in three of five situations.** Generational compounding is not established.

The program sees five yes/no variables. It may set one of them to a value and watch the others, 15 times ten samples. The true causes are known, so every claim can be scored. The plan was fixed before the exam; the exam ran once.

| Test | Result (99.5% interval; error, below 0 = better) | Verdict |
|---|---|---|
| C1 information rule against chance | -0.0133 (-0.0193 to -0.0072) | SUPPORTED |
| C2 against a fixed order | -0.0115 (-0.0172 to -0.0058) | SUPPORTED |
| **C3 learned rule against the textbook information rule (second order)** | +0.0048 (-0.0012 to +0.0108) | **not shown** |
| C4 hidden cause: chance experiments, claims confirmed directly | 0 false of 315, at most 1.7% | SUPPORTED |
| C5 what-if: right noise rule against the wrong one | -0.0132 (-0.0141 to -0.0124) | SUPPORTED, nearly a check |
| **C6 one other mechanism changed: causes against all correlations** | +0.0124 (+0.0084 to +0.0164) | **CONTRADICTED** |
| C7 one variable held, eight steps ahead | -0.0128 (-0.0148 to -0.0109) | SUPPORTED, nearly a check |
| C8 inherited arrows against inheriting only their rate | -0.0460 (-0.0537 to -0.0384) | SUPPORTED |
| C9 false inheritance with doubt costs less than 0.02 | +0.0050 (-0.0018 to +0.0118) | SUPPORTED |
| C10 more data still helps, generation 2 to 5; **this is more data, not better learning** | -0.0132 (-0.0206 to -0.0058) | SUPPORTED |

"Error" is the mean squared error of what the program believes or predicts. In C4 a claim counts as confirmed when a direct experiment also shows it.

## What goes with these numbers
- **C3:** on its 64 learning worlds the chosen rule looked better (0.0822 against 0.0851). On the exam worlds that was gone. This is what choosing the best of 40 by luck looks like.
- **C6:** causes beat correlations only when all other mechanisms changed, without the target (-0.0174) or with it (-0.0111). When nothing (+0.0230), one other mechanism (+0.0124) or the target itself changed (+0.0360), correlations predicted better.
- **C4 has a price:** true causes found fall from 45% to 16% when each claim must be confirmed directly. The test used chance experiments; with the other rules 3 to 4 of about 400 to 480 confirmed claims were false.
- **What-if:** when the noise really is new, the same model is the worse one (+0.0035). No experiment can tell which assumption holds.
- **False inheritance without doubt** made generation 5 worse by 0.0631. Doubt nearly removes the harm.
- Forecasts of the AI session: all ten on the right side; C3 (0.05) and C6 (0.02) were expected to fail. C1, C6, C8 and C10 were forecast after seeing trials.

## Check it yourself (plain Python 3, about a minute)
`python3 -I check.py` compares the plan and the counting programs with their frozen hashes, unpacks the raw rows, runs both counting programs and compares their output with [exam-report.txt](exam-report.txt) and [second-count.txt](second-count.txt). The two programs use different code and different kinds of intervals. The second one draws worlds at random in the order in which the disk lists the files, so its interval ends can differ a little (by up to 0.0003 here); means and verdicts must be equal.

[PLAN.md](PLAN.md) is the frozen plan, byte for byte; `FROZEN.sha256` lists its hash with those of all frozen programs. That the plan came first rests on our own record, not on an outside time stamp.

**The engine is not public.** From this folder the results can be counted again, but the exam cannot be run again. The plan names files that are not here for this reason.

## Limits
- Simulation only; worlds and learner have one author, an AI session. Real data were not tried.
- Published methods: averaging over all causal graphs, choosing experiments by expected information, what-if by keeping the noise. **No claim of novelty.**
- A "generation" is a portion of data. Handing on observations is the same as one learner with more data, not self-improvement.
- The computing time of each rule was planned as a side reading and was not measured.
- The exam did not run inside the permission system (MCPGate). No language model works inside the program.
- Another AI session of the same project attacked the plan before the freeze and counted the results again: an internal check. **Independent replications: 0.**

**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.**
