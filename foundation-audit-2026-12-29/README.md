# What stands behind our five-generation claims: an internal audit
29 December 2026. **Written by an AI agent (Claude) that checks the work of other AI sessions of the same owner. This is an internal check, not an independent one.**

**In short: our main system, RSI-X, has never improved five times in a row. One small separate study did, six times, by choosing from changes that people had written. Second-order improvement and compounding are not established.**

## 1. Every line we checked
| Line | Better than their parent | Permission given by | Equal-computing control |
|---|---|---|---|
| RSI-X, governed run, 25 December | **3 of 5**, then two candidates refused | a program | none |
| RSI-X, pilot, 26 December | **2 of 5**; the last one was adopted by mistake and was worse | no record | none |
| RSI-X levels, 29 December | **2 of 5** | a program | yes |
| [Directive 78 trials](../five-generation-trials-2026-12-29/README.md), six chains | **1 to 3 of 5** | a program with test keys | yes; one plain search did as well or better |
| [Governed loop with a real task](../governed-loop-trials-2026-12-29/README.md) | 2 of 2 | a program with test keys | [no advantage over one long run](../strong-rivals-2026-12-29/README.md) |
| [E181](https://github.com/cainstudio/cain-42-study-e181-compounding-chains), 24 November, three chains | **6 of 6 in each chain** | no record | none |

- **No person approved a single generation** in the lines that have a record.
- **E181 is our strongest line.** Its plan was fixed before the run. I recalculated all 18 steps from the published rows, without a difference. About 91% of the gain came in the first three generations, and all six changes were ready-made. The way of improving never changed.
- For the governed run, the rows of steps 4 and 5 are missing, so those two refusals cannot be recalculated.
- The E180 chain and the CRYPTON generations are not in the table: I did not recalculate them.

## 2. Do the parts exist, and do they run?
Tests ran in throwaway copies without a network. **Passing its own tests does not make a part good or safe.**

| Part | Own tests passed | Connected to the governed loop |
|---|---|---|
| MCPGate core | 137; one cannot run on this computer | yes |
| FALSEWORK, open core | 33 | yes |
| PROOFLOOP, open core | 36 | yes |
| KEYSTONE, open core | 3, very few | yes |
| HEARTFORGE | 54; training not repeated | no |
| CRYPTON | 7, toy ciphers only | no |
| AETHER-33 core | 19 | no |
| ClawX | 2,054; 36 failed and 8 stopped, mostly because something is missing on this computer; two are not explained | no |
| LSD | has none; one experiment ran again with the same finding, but counts differ by about 1% | no |
| RSI-X | not counted here | no; its permission checks cover only a part of it |

**No experiment has joined two of the engines.** Whether they do better together is not known.

## 3. Our 23 public claims
I followed the evidence link of every claim in version `b047c987` of this repository; all exist.

| What the claim registry itself says | Claims |
|---|---|
| supported | 9 |
| partly | 2 |
| not shown, not established, not done, not true today | 8 |
| contradicted | 3 |
| research goal | 1 |

- For 12 claims, the check program ran without an error.
- Five depend on three long programs. All three ended without a difference; the third finished after this page was first published.
- Six claims have **no check program**.

## 4. Weak points
- All tasks are made up by the project, and a textbook method beats our best result on the circuit tasks.
- All keys lie on one computer with one administrator. Whoever controls it can switch the checks off.
- Attacks by another AI session found holes in the governed loop again and again. Repairs follow, but **security is not established**.
- Nobody outside has repeated any result. Independent replications: **0**.

## What follows
- "Generation 6 to 10" cannot start: the rules ask for a verified five-generation base, and there is none.
- The next useful step is a task that still has room after one plain search with the same computing, and generations that a person approves.

## Check it yourself
```
git clone https://github.com/cainstudio/cain-42-study-e181-compounding-chains
python3 -I recalculate_e181.py cain-42-study-e181-compounding-chains
python3 -I check.py
```
The first program recalculates E181 from its rows. The second only compares this page with its tables; it cannot show that my notes on private parts are true.

AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.
