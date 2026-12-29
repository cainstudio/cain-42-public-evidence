# Outside test 1: is CAIN's search for policies as good as known methods?
**Frozen before any run.** Chains 401 to 448 are new. Program: outside1.py. So far level 2 has only beaten its own starting point; this is the first comparison with methods from outside.

| Arm (same compute: 5,760 trials) | |
|---|---|
| cain | best CAIN arm of pilot 2: one run, always change the best policy found, 60 policies on the same 96 tasks |
| racing | iterated racing, the idea behind irace (Lopez-Ibanez and others 2016): many policies start, bad ones are dropped early by paired t tests, new ones are sampled near the survivors, 6 rounds |
| random | 59 random policies from the whole space and the original, on the same 96 tasks |

- **Racing is my own short version, written from the published idea.** It is not the irace program: no elitist rule, no restart. A win over it is not a win over irace. The program itself is not installed; installing it needs the owner's yes.
- **Fair start:** every arm knows the original policy, the same settings with the same limits, and the same four kinds of task. No arm sees the tasks of the final judgement.
- **Outcome:** gain over the original policy on 192 new tasks of the four known kinds, the same tasks for all arms of a chain. 48 chains, paired, Student t, 95%.

| Test | Reading |
|---|---|
| **Main: cain - racing** | whole interval above 0: CAIN better than this racing. Below 0: racing better, and CAIN should take it over. Otherwise no difference shown |
| Secondary: cain - random, racing - random | is the search worth anything beyond sampling? No correction for several tests |

- **Power:** with the spread of pilot 2 (0.15 per chain) a true difference of about 0.06 is found in 80%.
- **Rules:** nothing is read before all 144 runs exist; no chains added or removed. Then `check` repeats six runs.
- **Prediction, written before the run:** racing better 0.45, no difference shown 0.45, cain better 0.10; cain better than random 0.55.
- **Who does what:** the AI agent chose and wrote racing. If racing wins and is adopted, that is an improvement made by the agent with a known method, not self-improvement of CAIN.
