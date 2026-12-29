# Why did look ahead win? A causal test, frozen before the new streams were run

**Found before (closed loop 1):** a loop that tries four known rules ahead packs better than any one fixed rule. That it beat best fit was read after the exam, so it counts as not yet tested.

| Competing explanation | What we would see | Arm that decides |
|---|---|---|
| E1 it adapts during the stream | choosing again and again beats choosing once | **once**: look ahead after the first block, then never again |
| E2 it uses true information about this stream | wrong information destroys the gain | **sham**: same work, but the 500 items come from another stream |
| E3 mixing two good rules is enough | random mixing also beats best fit | **mix**: best fit or sum of squares by coin |
| E4 it only wins by eight times more work | a cheap version wins nothing | **cheap**: two rules, 60 items; about 1.5 times the work of a fixed rule |

**Exam:** streams 2000 to 2095, never used. Same packing program as before (`closed_loop/loop.py`, unchanged). Measure: bins above the least possible number, in percent.

**Five planned tests**, 99% intervals (together about 95%), "yes" only if the whole interval is below 0:
C0 look ahead - best fit (the earlier reading, now planned) · C1 look ahead - once · C2 look ahead - sham · C3 mix - best fit · C4 cheap - best fit.

**What would prove me wrong:** C1 not below 0 means that adapting is not shown to matter. C2 not below 0 means that the loop does not win by knowing the stream.
**Forecast of the AI agent:** C0 0.95, C1 0.6, C2 0.9, C3 0.1, C4 0.8.

**Planned reading, no test: can the log fool us?** In the log of look ahead, compare the waste of blocks where it chose best fit with blocks where it chose sum of squares. Then the same in the mix arm, where a coin decided. Only the coin gives the effect of the rule; the difference between both is the error of trusting the log.

**Limits known now:** simulation, one task, the same author for plan, program and analysis. All arms are written by the AI agent.
