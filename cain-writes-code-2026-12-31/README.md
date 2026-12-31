# CAIN-42 writes its own Python functions, and its own code helps it write more

**CAIN-42 sees eight examples of what a function should do and writes the function. With functions it wrote earlier it solved 21.6 of 34 new tasks, without them 15.2. It was better in 8 of 8 repeats:** +6.38 tasks (95% interval +5.04 to +7.71). 31 December 2026, internal.

No language model is involved. CAIN puts programs together from small parts, shortest first, and reuses one only if it was also right on new inputs.

| Mean of 8 repeats | New tasks (22) | Harder, well-known tasks (12) | Programs tried |
|---|---|---|---|
| Without its own functions | 11.62 | 3.62 | 586,000 |
| Without them, five times the budget | 13.00 | 3.62 | 2,636,000 |
| With random helper functions | 7.12 | 1.88 | 782,000 |
| **With functions it wrote itself** | **16.62** | **5.00** | 404,000, plus 210,000 for practice |

Against five times the budget: +5.00 tasks (+4.11 to +5.89), better in 8 of 8.

## Something it wrote
The largest sum of neighbouring numbers in a list, found in all 8 repeats. This is Kadane's algorithm, a known method that is taught in algorithms courses:
```python
max(list(accumulate(xs, lambda b, v: max(v, (b + v)))))
```
The deepest point under water between two walls, built from a function CAIN had written itself (`below_peak`), also in all 8 repeats:
```python
max(below_peak(below_peak(xs)))
```
All its practice functions are in `written-0.py` to `written-7.py`, all its answers in [results.jsonl](results.jsonl).

## What did not work
- **Generations 2 and 3 added nothing:** +0.00 tasks each. All 206 practice functions were written in generation 1. This is reuse of its own code, not improvement that grows from generation to generation.
- **Seven of the 12 harder tasks were never solved,** among them trapped rain water, the longest rising run and the number of inversions.
- **On two tasks its own functions got in the way.** `sum_distinct_above` and `worst_loss` were solved in 6 of 8 repeats without them and in none with them.

## Read this with it
- We had tried the program on these tasks before the exam. The eight repeats and the comparisons were fixed before the first repeat, but no plan was published beforehand, so we count this as exploratory.
- An AI model, Claude, built the program that writes the functions, and chose the tasks. **It chose the 28 practice tasks as useful steps towards the harder ones,** so the size of the gain holds for this choice only.
- These are short functions on lists of whole numbers, one narrow part of computer science. Nobody compared CAIN with people or students here, so this says nothing about how it compares with them.
- The practice and exam tasks and all inputs are ours. Nobody outside has repeated the test.
- That a library of own programs helps was already shown for a made-up world in [five-generations-2026-12-30](../five-generations-2026-12-30). New here: real Python functions.

## Continuous work
After the exam we started a program that gives CAIN new tasks round after round, harder ones when it solves most of them. When this page was made it had finished 5 rounds, with 41 of 60 functions correct by its own check. [Its diary up to then](work-diary.jsonl). Most of these tasks are made up at random; they are practice, not projects. **We stopped it later the same day:** a second version, which kept a function as a building block only if a trial showed that it helps, ran 87 rounds (419 of 1,037 correct) and ended with no such building block.

## Check it
`python3 -I check.py` (about half a minute, Python only) tests every kept function and every solution again on 300 new inputs and on all 3,875 lists of three to five numbers from -2 to 2, and counts the results. That is thorough testing, not a proof for all lists. Solutions that use random helpers are counted but not tested again. The program that writes the functions is not public.
