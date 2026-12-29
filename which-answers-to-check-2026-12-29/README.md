# Which few answers are worth checking? Three claims, none supported in both worlds
29 December 2026, Directive 51. The plan and the programs were fixed before the final test. **Known methods on two old public data sets. Not self-improvement, not AGI.** Nobody outside has repeated it.

Many websites state the same facts, disagree, and copy each other. Which answers should a system check to learn whom to trust?

**In short: choosing the checks well helped a lot for flights and not at all for stocks. The plan asked for both, so none of the three claims is supported.**

| Claim, points of correct answers (95%) | Flights, 16 days | Stocks, 11 days | Verdict |
|---|---|---|---|
| T1 10 chosen checks beat 10 random ones | +3.66 (+2.35 to +4.97) | -0.18 (-0.49 to +0.14) | not supported |
| T2 20 chosen checks beat the plain vote | +12.85 (+12.21 to +13.49) | -0.07 (-0.63 to +0.48) | not supported |
| T3 counting copies only once helps | +0.70 (+0.39 to +1.01) | -0.03 (-0.65 to +0.60) | not supported |

**Our forecasts were too confident:** 0.75, 0.80 and 0.50.

Looked at afterwards, not planned:
- Weights learned from all past answers beat the vote in both worlds: 97.9% against 85.5%, and 94.1% against 91.9%.
- Our rule for choosing was no better than simply checking what is most disputed (+0.07 and -0.16 points, both uncertain).

## Data
Li, Dong, Lyons, Meng, Srivastava, "Truth Finding on the Deep Web", VLDB 2013. No licence is stated, so the records are **not** published here; `days.csv` holds only our own scores for each day. Sites from which the correct answers come were left out as sources.

## Limits
- The method was developed on flight days 1 to 15, so flights is the easier world for it.
- Two worlds; the days of one world share the same sites, so they are not independent and the intervals are too narrow for other sites or fields.
- Known methods (Dong, Berti-Equille and Srivastava 2009; Li and others 2013); nothing here is new.
- `python3 -I check.py` recalculates every number from `days.csv`; it cannot show how the scores came about. The programs are not published. That the plan came first is shown only by our own records.
- Checked by the same session only. Written by an AI agent (Claude), not by CAIN.
