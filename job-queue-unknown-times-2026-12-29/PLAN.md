# Directive 107, row W21 (a): a made-up queue of jobs with unknown running times
**FROZEN, 29 December 2026, after the attack by session f6865c. No exam world opened before. Not public.** **Only a simulation:** no real computer is scheduled. Part (b), making our own simulator faster, is ordinary engineering by an AI coding agent and waits for a quiet computer.

## The world (`queue.c`)
160 jobs, four machines, value 1, 2 or 5 that counts only before the deadline. Hidden: how long each of six kinds of job takes (size matters, much scatter), how fast each machine is. Senders state times with a constant error for each kind (0.45 to 1.5 times). One machine loses half its speed without notice; machines crash, the job starts again. Two machines are small, one middle, one big (memory). **Other kind:** more scatter, a loss to 35%, crashes twice as often, a rush of jobs.

## Room, 200 development worlds, all rules tuned with the same 48 tries (share of value delivered in time)
| | Known kind | Other kind |
|---|---|---|
| first come, first served | .328 | .219 |
| textbook rule (ATC) with learned times | .767 | .672 |
| the same, may swap a running job for a better one | .815 | .715 |
| the same, also keeps the big machine free, cautious times | .826 | .727 |
| elaborate way: weighs the chance to be in time, big machine, swaps | .823 | .723 |
| told the times, swaps | .862 | .794 |
| full knowledge with swaps, improved by trying (not proven best) | .864 | .792 |

**Known before the exam:** the gain comes from swapping, a known idea. The elaborate way is not better than the textbook rule with swaps and takes about five times the processor time. Swapping wastes more machine time (.35 against .24). These numbers stand side by side; there is no total score.

**How it learns:** a job that is stopped tells that it takes longer than it has run (usual method for cut-off observations). The version that sees finished jobs only is kept beside it: its 80% range holds in .81 and .74 of all started jobs, the corrected one in .83 and .78; the value delivered is about the same.
Processor time includes the simulation itself; "first come" is shown as the floor. C6 compares ways with four (elaborate) and five (textbook) tuned numbers at equal tries.

## Planned tests (`count.py`; unit = one world, 1,000 of each kind, 99.58% interval: 12 verdicts)
| Test | Question |
|---|---|
| C1 | learned times against the times senders state |
| C2 | also learning how fast each machine is |
| C3 | weighing the chance to be in time against the textbook rule |
| C4 | keeping the big machine free for big jobs |
| C5 | swapping running jobs against the same rule without |
| **C6** | the elaborate way against the textbook rule with swaps |

SUPPORTED, CONTRADICTED, NOT SHOWN as in Directive 105. Below 0.01 is reported as "too small to matter". Settings: `tuned.txt`, chosen on development worlds of the known kind only.
Not tested: real computers, several programs that schedule for themselves, generations (rows W6, W7), energy. A quota is not modelled; nothing here gives a permission.

## Forecasts of the AI session, after seeing development worlds
C1 .1, .1. C2 .03, .03. C3 .95, .95. C4 .2, .15. C5 .99, .99. C6 .02, .02.

## Tries
1. No tuning, 40 worlds. The rule that swaps looked like a win of the elaborate way, because no textbook rule was allowed to swap. 2. The average over running times was replaced by the exact formula (about 100 ms to 5 ms per world, nearly the same decisions). 3. The learner saw finished jobs only, and the full plan could not swap, which made the gap look too small (.836 against .823). 4. This version.

## Exam
`./queue rows SEED 0 1000 200 tuned.txt` in pieces, then `count.py`. The seed comes from f6865c, who counts from the raw rows. Independent replications stay 0.

## Part (b)
Our own simulator made faster, with identical output: ordinary engineering, later, on a quiet computer.
