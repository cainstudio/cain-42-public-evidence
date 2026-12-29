# Choosing how to compute, and noticing a wrong choice: result
**One of five planned tests was a win for the program: stopping a choice that takes far longer than predicted made it 23% cheaper on kinds of problems it had never seen. But a simple fixed rule was just as good, and the program was much too sure of itself.** 3,680 exact knapsack problems, plan frozen before the exam.

| Planned test, eight fresh kinds, 306 groups (98.75%) | Result | Verdict | Predicted |
|---|---|---|---|
| T1 switching / sticking to the choice, cost | **0.77** (0.66 to 0.88) | **BETTER** | 0.85 |
| T2 learned with switching / "branch and bound for 10 ms, then all in turn" | 1.04 (0.94 to 1.16) | not shown | 0.35 |
| T3 experience with 10 kinds / with 4 kinds, same number of problems | 0.93 (0.82 to 1.05) | not shown | 0.45 |
| T4 stated confidence minus real share of good choices | **+0.151** (+0.105 to +0.201) | **TOO SURE** | 0.70 |
| T5 inputs that look important really drive the choice | rank agreement +0.45, p 0.11 | not shown | 0.50 |

| Typical cost, microseconds | Known kinds | Fresh kinds |
|---|---|---|
| perfect choice (not reachable) | 142 | 104 |
| learned, switches | 181 | 253 |
| learned, sticks to it | 181 | 331 |
| fixed rule: branch, then all | 185 | **243** |
| best single method | 179 | 380 |
| all five in turn | 710 | 520 |
| random method | 6,242 | 2,457 |

- **Answers are never at risk:** all methods are exact; only the time differs.
- **Confidence does not travel (Directive 54):** on known kinds the program is a little too careful (says 86%, is right in 92%). On fresh kinds it says 90% in most cases and is right in 72% of them. Its low confidence warns well at home (0.815) and hardly at all on fresh kinds (0.546; 0.5 is chance).
- **So the useful signal came from watching the work, not from asking the program how sure it is.**
- **More varied experience (Directive 56):** not shown with switching. Not planned: without switching it helped on fresh kinds (0.89, 0.80 to 0.99) and lowered good choices on known kinds from 92% to 80%, an exchange, not a gain for free.
- **Cause and appearance (Directive 55):** replacing one input changes 1 to 10% of the choices; the sham change at most 0.9%. So the inputs do act. "Number of different items" looked nearly unimportant (0.11) and was second in real effect.

**Checks:** programs unchanged since the freeze; five methods against trying every choice on 3,000 small problems: no error; second count by separate code gives the same four results (`second.txt`); 670 problems solved again by a sixth method, no different answer (`again.txt`).
**Limits:** one problem type. Nearest neighbours are a known technique; an AI agent wrote everything. The point of giving up (30 times the prediction) was the largest value allowed on the list; a longer list might give another. Cost is counted steps, not a stopwatch, and leaves out the time to look at a problem. 321 problems that no method solved in 50 ms are left out for all. No self-improvement was tested.
