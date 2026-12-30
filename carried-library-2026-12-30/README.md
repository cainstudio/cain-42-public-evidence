# A stored library in another world: a big help if related, a big harm if not
30 December 2026. A planned test with 48 stored libraries from the [five-generation test](../five-generations-2026-12-30). Written and run by AI sessions of this project, not by CAIN-42.

**In related made-up worlds a library learned elsewhere raised the tasks solved from 30 to 60 of 100. In unrelated worlds the same libraries ruined the search: 1 instead of 31. A short trial of both starts avoided the harm.**

"Related" means the same small parts put together in new ways. Everything is one kind of task, so this is transfer between worlds, **not between fields**. Library learning, warm starts and choosing by a trial are known methods.

| Tasks solved of 100 | Unrelated world | Related world | Same parts (control) |
|---|---|---|---|
| no library, no learning | 20.7 | 19.9 | 20.2 |
| learns there, one round | 31.4 | 30.3 | 30.9 |
| learns there, three rounds | **49.8** | 48.6 | 47.7 |
| starts with the stored library, keeps all of it | 1.3 | 59.5 | 70.2 |
| starts with it, drops parts not used | 20.5 | 65.0 | 72.5 |
| tries both starts, takes the better one | 31.6 | **65.0** | **72.5** |

| Planned question, 99% intervals | Difference | Answer |
|---|---|---|
| Q1 related: stored library against learning anew | **+29.2** (+24.4 to +34.1) | helps |
| Q2 unrelated: the same | **-30.1** (-33.5 to -26.8) | harms, in all 48 worlds |
| Q3 unrelated: dropping unused parts against keeping all | **+19.2** (+17.8 to +20.6) | less harm, but still 10.9 worse than learning anew |
| Q4 unrelated: trying both against learning anew | +0.2 (-0.1 to +0.5) | harm avoided |
| Q5 related: trying both against learning three times as long | **+16.3** (+11.6 to +21.1) | better |

## Read this with it
- **The safe way is not free.** In an unrelated world, trying both used 3.8 million operations and solved 31.6; learning longer used 2.7 million and solved 49.8.
- **The donor's own learning, about 13 million operations, is not charged.** For a single new world it may not pay.
- **Some exam tasks were not new to the donor:** in related worlds 596 of 4,800 (12%) had come up in the practice of the world the library comes from, and with the same parts 1,484 of 4,760 (31%). Without them Q1 is +28.6 (+23.9 to +33.2). Counted afterwards, see `overlap.txt`. No exam task had come up in the first round of learning or the trial in the new world.
- **Library and learning together gave less than the sum of both** in related worlds, -5.5 (-9.6 to -1.5): both partly do the same work. Looked at afterwards.
- **Forecasts:** before a trial with 6 other donors we expected a harm of 3 points; it was 30. After the trial Q1 to Q4 were expected, so they confirm it. Q5 was open.
- **The first main run crashed before any score** ("no new task left"). The repair was written down first ([DEVIATION.md](DEVIATION.md)). 100 exam tasks in 4 worlds did not exist and were left out for all arms.

## Limits
- One made-up kind of program, three degrees of likeness, one round of learning. No five generations of carrying over, no CAIN-42 engine, no language model.
- That the plan came first is shown only by our own records.
- Two other sessions of this project counted the rows with their own programs: same results. Nobody outside has repeated it.

## Check it yourself
- `python3 -I check.py` counts the tables again from `main.jsonl`. Our output: `check.txt`. The plan is [PLAN.md](PLAN.md), the trial `trial.jsonl`.
- To make the rows again (needs gcc): in `../five-generations-2026-12-30/kernel` run `gcc -O3 -march=native -shared -fPIC -o search.so search.c`; then here `python3 run.py main NEW.jsonl 4` (about 5 minutes of processor time) and `python3 overlap.py`. We did this from the public files alone and got the same file. Delete the compiled file afterwards.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
