# Whom to believe when sources copy each other: the usual methods are enough
29 December 2026. Exploratory internal test. The rule for the decision was fixed by hash before the count; an earlier look at 10 worlds had already pointed the same way.

**A strong usual method comes so close to the limit that we build nothing of our own for this question. Our own earlier method was worse.**
**Known methods, made-up facts and made-up sources. No text is read and no AI model takes part. The programs were built by an AI coding agent. This is not self-improvement.**

Ten sources report on facts that change with time. Some copy each other, some report late, and wrong answers can be popular. What is true now? A right answer brings 1 point, a wrong one -2, "unknown" 0. Every method was tuned on 50 separate worlds and counted on 120 new ones.

| Points per fact | Few statements | More statements |
|---|---|---|
| vote | +0.193 | +0.399 |
| newest statement (tuned to answer "unknown" always) | 0.000 | 0.000 |
| learned weights, without time and copying | -0.053 | +0.185 |
| time and copying, earlier textbook version | +0.391 | +0.569 |
| our earlier method, with delays | +0.473 | +0.685 |
| **strong usual method: quality, delays, copying and popular errors in one model** | **+0.522** | **+0.736** |
| limit: the same model, told the hidden settings of the sources | +0.541 | +0.751 |

| Difference, 95% interval | Few statements | More statements |
|---|---|---|
| **Limit minus strong usual method** | **+0.019 (+0.009 to +0.030)** | **+0.015 (+0.007 to +0.023)** |
| Our earlier method minus strong usual method | -0.050 (-0.066 to -0.033) | -0.051 (-0.067 to -0.036) |

**The rule:** if the limit is less than 0.05 above the strong usual method in both settings, also at the upper end of the interval, the textbook is enough. It is met.

## What goes with these numbers
- **An earlier look had suggested much more room, 0.110.** Most of that came from rivals that were too weak. A weak rival makes any new method look good.
- "Told each copied statement", which we first took for the upper limit, is none: it does not know about popular errors and scores below the limit (+0.493 and +0.697).

## Limits
- **The strong method has an unfair advantage:** it was given the true rate of change and the true share of copying, and it has the same form as the program that made the worlds. On real records it could do worse. Nothing here speaks about real sources.
- The limit is that of this model, not a proof that nothing better exists.
- The [memory test](../memory-of-sources-2026-12-29) used our earlier method; the memory was not tried together with the strong one.
- A second AI session, which had asked for the stronger rivals and seen the first result, wrote `check.py`, counted from the raw rows and repeated three worlds; all agreed. Both sessions run on the same AI model, so this is an internal check.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.

## Check it yourself
`python3 -I check.py` tunes and counts again from the raw rows (Python 3 only, a few seconds). The rows are rounded to five digits. That changes one method, "learned weights", which gives chances near zero: here it gets -0.075 and +0.173 instead of -0.053 and +0.185 in the table. Everything else stays the same.
New rows (needs numpy): `python3 strong.py run 120 81000 test.npz 0.12` and `python3 strong.py run 50 80000 tune.npz 0.12`, then `python3 strong.py count tune.npz test.npz`. For more statements: seeds 91000 and 90000 with 0.3.

[STRONG.md](STRONG.md) is the rule as fixed; codes such as f6865c name AI sessions. In the rows, methods are numbered in the order of `NAMES` in [strong.py](strong.py).
