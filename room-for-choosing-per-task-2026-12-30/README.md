# How much could choosing the way of working per task bring?
30 December 2026. **Exploratory:** a measurement on the finished [five-generation test](../five-generations-2026-12-30), not planned beforehand. Written by an AI session of this project, not by CAIN-42.

**Little. Even a perfect choice, which no real system can make, would solve 2.4 more of 100 tasks than always using the newest library.**

Each exam task was tried with eight ways of searching: no library, the libraries of generations 1 to 5, and the short or the long half of the newest one. "Perfect choice" counts a task as solved if any of the eight ways solves it within the limit.

| Against always using the newest library (95%) | Normal limit, 48 worlds | A quarter of it, 40 other worlds |
|---|---|---|
| newest library alone | 69.2 of 100 | 38.7 of 100 |
| perfect choice per task | +2.4 (1.4 to 3.3) | +5.4 (3.5 to 7.3) |
| best single way per world, chosen afterwards | +0.1 (0.0 to 0.2) | +1.2 (0.2 to 2.2) |
| best of 280 fixed schedules of two ways, chosen afterwards | 0.0 (-0.4 to +0.4) | -0.6 (-1.0 to -0.2) |

## Limits
- The upper limit holds for these eight ways and this made-up world. Other kinds of tasks may have more room.
- Only worlds with recurring parts were used.
- Run twice with the same program, with the same rows. No second program has counted it, and nobody outside has repeated it.

## Check it yourself
- `python3 -I check.py` counts both tables again from the rows. Our output: `check.txt`.
- To make the rows again (needs gcc): in `../five-generations-2026-12-30`, run `gcc -O3 -march=native -shared -fPIC -o search.so search.c` in `kernel` and in `cycle2/kernel`; then here `python3 room.py normal` and `python3 room.py quarter`. Delete the compiled files afterwards.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
