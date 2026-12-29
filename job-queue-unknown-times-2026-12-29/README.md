# A queue of jobs with unknown running times: our elaborate rule lost to a simple one
29 December 2026. Internal test; plan and programs were locked before the exam worlds were drawn.

**Known methods in a made-up world. The programs were built by an AI coding agent. This is not self-improvement.**
**Only a simulation; no real computer was scheduled.**

160 jobs, four machines, value that counts only before a deadline. Hidden are the running times, the speed of the machines and when one of them slows down or crashes. 1,000 new worlds of each kind; the other kind is harder and was not used for the settings. Intervals 99.58%.

| Planned test: share of value delivered in time | Known kind | Other kind |
|---|---|---|
| Learned running times, against the times senders state | +0.000 not shown | **-0.005 contradicted** |
| Also learns how fast each machine is | -0.000 not shown | +0.001 not shown |
| Weighs the chance to be in time, against the textbook rule | +0.006 supported, too small to matter | +0.010 supported, just too small to matter |
| Keeps the big machine free for big jobs | +0.002 not shown | +0.003 supported, too small to matter |
| **May swap a running job for a better one** | **+0.046 (+0.042 to +0.050) supported** | **+0.041 (+0.037 to +0.046) supported** |
| **Our elaborate rule, against the textbook rule with swaps** | **-0.004 (-0.006 to -0.002) contradicted** | -0.003 (-0.005 to 0.000) not shown |

"Too small to matter" is below 0.01, fixed in the plan.

| Side by side, known / other kind | Value in time | Machine time wasted | Processor time per world |
|---|---|---|---|
| first come, first served | .330 / .226 | .66 / .80 | 0.1 / 0.2 ms |
| first come, stops late jobs | .556 / .415 | .26 / .38 | 0.1 / 0.1 ms |
| textbook rule (ATC), learned times | .772 / .680 | .23 / .34 | 0.2 / 0.2 ms |
| **textbook rule with swaps, big machine free, cautious times** | **.827 / .733** | .35 / .41 | 1.0 / 1.2 ms |
| our elaborate rule | .823 / .731 | .36 / .42 | 5.6 / 7.1 ms |
| told everything, plan improved by trying (not proven best) | .871 / .804 | .24 / .24 | |

## What goes with these numbers
- **Swapping wastes more machine time** (share +0.12 and +0.08). Which rule is better depends on what machine time costs, so there is no total score.
- **Better forecasts, hardly better results:** learning also from stopped jobs made the 80% ranges hold more often (.83 against .81, and .78 against .74), but the value delivered hardly changed.
- Most came from simple steps: stopping jobs at their deadline, then a textbook order, then swapping.
- Processor time includes the simulation and was measured on a busy computer; take it as a rough size.

## Limits
- A made-up queue, written by the same AI session as the rules. Energy, quotas and several schedulers at once are not in it.
- An earlier version looked like a win of our rule, because no textbook rule was allowed to swap. That was repaired before the plan was locked.
- A second AI session drew the seed after the files were locked, and counted from the raw rows with its own program before it saw the first count. All verdicts agree. Both sessions run on the same AI model, so this is an internal check.
Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` compares the hashes and counts again from the raw rows (Python 3 only, a few seconds). `second_count.py` needs numpy and scipy.
New rows: `gcc -O3 -march=native -o queue queue.c -lm; ./queue rows 870073392 0 1000 200 tuned.txt > rows.txt; python3 count.py rows.txt`. We used gcc 15.2.0; other computers need not give the same digits, and the time column always differs.

[PLAN.md](PLAN.md) is as locked. Codes such as f6865c name AI sessions; "not public" was true when the plan was locked. The "part (b)" it names is not part of this result.
