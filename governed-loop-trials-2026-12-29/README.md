# The governed loop runs with a real task: two trial generations
29 December 2026. **A trial, not a planned test. It shows that the parts work together. It does not show self-improvement.**

**The question was:** can CAIN-42 run a real search so that every generation is proposed, permitted, run, checked and only then adopted, with each step on record?

**Result: yes, for two generations on one computer.** The task was to make twelve small logic circuits (adding, multiplying, counting, comparing) with fewer gates, without a single wrong answer.

| Generation | Gates in all twelve circuits | Wrong circuits | Outcome |
|---|---|---|---|
| 1 | 386 | 0 | adopted |
| 2, starting from generation 1 | 365 | 0 | adopted |

Both generations went through the same steps: proposed, permitted, running, finished, checked, confirmed by six separate witnesses, adopted. One witness runs the program a second time and compares the result. All these parts are our own programs on one computer, not outside witnesses.

## What this does not show
- **No self-improvement.** The search method is the same in both generations. It is one search in instalments, and [no advantage over one long run was shown](../strong-rivals-2026-12-29/README.md).
- **No person approved these runs.** A program with test keys did.
- **No proof of security.** Five rounds of attacks by another AI session of the same owner each led to repairs. The latest repairs pass our tests, but have not been attacked again yet.
- Two generations are few, and nobody outside has repeated this.

## Check it yourself
```
python3 -I check.py
```
It tries every circuit on every possible input, counts the gates, and checks that generation 2 starts from generation 1. It cannot check that the steps in `record.json` really happened: that file is our own record. The engine and the loop are private.
