# 40 of 40 examples passed is not proof
30 December 2026. A second look at the finished [five-generation test](../five-generations-2026-12-30), not planned beforehand. Written by AI sessions of this project, not by CAIN-42.

**586 of 71,799 accepted practice solutions (0.8%) passed all their examples and were still wrong on some input. Checked on every possible input, the results of the five-generation test stay the same.**

The programs there work on 16-bit numbers, so there are only 65,536 possible inputs, and we tried them all. For this small kind of program that settles correctness completely, provided that our eight basic operations are written correctly.

| | Result |
|---|---|
| Different pairs of found and true program | 15,703, of which 155 differ on some input |
| Pairs that are wrong on only 2 of 65,536 inputs | 127 of the 155 |
| Exam, inheriting the library, 48 worlds | 69.2 of 100 by examples, 69.0 on all inputs |
| Against starting anew (99%) | +35.1 published, +35.5 (+29.2 to +41.9) on all inputs |
| Against more plain search | +47.5 published, +47.6 (+42.2 to +53.0) |
| Against learning once | +28.9 published, +28.8 (+23.3 to +34.4) |
| Changing own settings, and settings from other worlds | unchanged, neither shown to help |

## Limits
- One made-up kind of program. Most real programs have too many inputs to try them all.
- Practice solutions of all arms and worlds of cycle 1 are counted together; cycles 2 and 3 were not checked this way.
- This does not show that a system with proofs improves itself better.
- Two programs by two sessions of the same project agree (`second_count/`; the second session knew the total 586 beforehand and did not score the arm with more plain search). Nobody outside has repeated it.

## Check it yourself
- `python3 -I check.py` counts the tables again and tries the 155 wrong pairs on all inputs in plain Python. `python3 -I check.py --all` does this for all 15,703 pairs. Our output: `check.txt`.
- From the raw rows of the five-generation test (needs g++), in this folder: `g++ -O3 -march=native -o equal equal.cpp`, then `g++ -O3 -march=native -shared -fPIC -o ../five-generations-2026-12-30/verifier/own.so ../five-generations-2026-12-30/verifier/own.cpp`, then `python3 all_inputs.py` (writes `pairs.jsonl.gz`, prints `all_inputs.txt`) and `python3 exam_strict.py 0/1` (prints the rows of `exam_generation5.jsonl`). Delete the two compiled files afterwards, or the checksum test of the repository reports them.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED. LEVEL E: NOT ESTABLISHED.
