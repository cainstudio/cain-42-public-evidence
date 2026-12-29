# Repairing code, asking one good question, and forecasting real records (29 December 2026)
| Test | Result |
|---|---|
| A program repairs broken functions of Python's own library | One repair in five passes all tests and is still wrong. **One well-chosen question raises correct repairs from 80% to 95.5%.** A vote among the repairs does not help. [Details](repair/RESULT.md) |
| A program finds the equations of unfamiliar simulated systems | Works when the right kind of equation is within its reach: error 0.02 against 0.33 for the most similar past. It also notices its bad predictions: 3 bad ones in the half it trusts, 162 in the other half. [Details](dynamics/RESULT.md) |
| The same program on real records of El Nino | **Not won.** Six months ahead it was no better than a very simple rule, and its doubt gave no warning. [Details](elnino/RESULT.md) |

**Doing well in a simulation did not carry over to real data.** That is why both are shown side by side.

## Check it (plain Python 3.14, no other packages)
```
python3 -I repair/repair.py report       # table and planned tests from the raw rows
python3 -I repair/second.py count
python3 -I dynamics/dynamics.py report
python3 -I dynamics/second.py
python3 -I elnino/elnino.py report
python3 -I elnino/second.py              # forecasts made again from the printed equations, some minutes
```
`repair/repair.py exam 0 1` and `dynamics/dynamics.py exam 0 1` run the exams again in a copy without the `rows-` files. The repair exam uses the functions of the Python version it runs on; another version can give other bugs.

## Limits
- Planted single edits in small functions; real bugs are harder. No person took part: the answers come from the original function.
- One real system, with few El Ninos in the test years. Forecast centres use far more data and are not compared.
- The methods are published ones (named on each page). An outside AI agent wrote the plans and programs. No language model works inside them.
- Nothing improved itself. Independent replications: 0.

**AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.**
