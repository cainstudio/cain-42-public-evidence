# Plan of the confirmatory test: does a later improver beat an earlier one?

Frozen by the commit that contains this file, before any confirmatory lineage was run. Status before the run: AGI NOT ESTABLISHED, RSI EXPERIMENTAL.
Covers the measurable core of the owner's Directives 203 to 214, 218, 219 and 221 to 225. Not covered: writing of code, invention of new
architectures, discovery of synergies by the system itself, choice between kinds of strategy (215 to 217, 223, 226).

## Words
- Improver (strategy): 19 bounded settings that steer a search for a solver. A search costs 330 task runs. It inherits a store of checked experience.
- G0: the Stage 20.33 improver. G1 to G6: the strategy after 1 to 6 governed generations. A refused change is never promoted; the next attempt starts from the last adopted strategy.
- "State" of a generation: its strategy with only the experience it had at that time.
- Lineage: one independent repetition of everything (own problems, own experience, own two chains). The lineage is the unit of all statistics.

## Run
- `campaign.py run confirm1 --lineages 60 --jobs 5`, one run, all 60 lineages, no look at comparisons before all are finished, no extension.
- Problem names start with `confirm1/`; none was used before. 60 test problems per lineage: 36 from the three known families, 24 from two families no experience is collected on.
- Limits per lineage: 4,000,000 task runs for each chain, 4,000,000 for the tests. A crashed lineage is restarted from its record with the same seeds; it is never replaced.
- Exams inside the chains: 240 new problems, drawn from the hash of the finished candidate, error level .05/(n(n+1)) for the n-th attempt since the last adoption, no family worse by more than .01.

## Primary question (both lines must hold, no correction needed for "both")
- P: final (G6) minus G1 on known families: the 95 % interval of the mean lies above zero.
- P2: final minus the fixed improver that only recalls solvers of similar problems: the same.
If P holds but the median over lineages is not above zero, the result is reported as "repairs of a few poor first generations", not as general progress.

## Secondary questions (paired t, 95 %, Holm inside each family)
- Transitions T2 to T6: each strategy against its predecessor, same experience, same compute. "Demonstrated" only if the corrected p is below .05 and the mean is above zero. A lineage without an adoption counts as zero.
- Maker Q1 to Q3 (better at making improvers?): knowledge about changes after generation 6, after generation 1, none, and blind choice get the same parent, experience and compute; the improvers they make are compared. Third order needs Q1 AND Q2.
- Mechanisms: no, scrambled (three ways), early and failure-free knowledge; experience collected by the frozen improver; blind choice; G1 with 2x and 4x compute; unseen families (H, H2); parts removed (A1, A2).

## Described without a verdict of their own
- States: how much of each step comes from more experience and how much from a better strategy. More experience alone is NOT called a better improver.
- Synergy: 2 x 2 test of drawing near experience (A) and screening by prediction (B); interaction = both - A - B.
- Credit (`credit.py`): forecasts against results, width of the forecast ranges, internal approvals against the exam.
- Cost: task runs per chain, and how many searches are needed until a gain is worth it, against giving G1 twice the compute.

## Verdict words
- Five-generation compounding: only if all five transitions are demonstrated. Otherwise the number that was.
- Second order: P and P2. Generalization: H above zero. Knowledge contributes: K1 to K4 above zero.
- Not shown is written "not demonstrated", with the interval; it is not evidence of no effect.

## What was already seen (exploration)
Two pilots. Pilot 1 was stopped by hand (WHY.md beside its records); the planner was then changed: changes no longer stop at a limit, one model of all races.
Pilot 2 (10 lineages, 5 generations, commit 16d1faa), known families: G1 - G0 +.0415; final - G1 +.0035 [-.0020, +.0090], of which one lineage gave +.0253 and four gave zero;
final - recall +.0011 [+.0004, +.0018]; final - G1, unseen families -.0002; T2 to T5 none significant; Q1 +.0008 (p .044), Q2 +.0000; learned - blind choice +.0015.
60 lineages: about 90 % power for P at the pilot's mean and spread (54 needed), clearly less for the single transitions (63 to 108 needed). The pair A and B was picked by hand because it looked good.

## Limits known in advance
- One small task world: choosing items under limits; solvers are 16 weights. Nothing here says anything about general intelligence.
- Approvals come from the development approver, the program itself. Technical separation, not independent governance. Engine, tests and verifier were written by the same AI model (Claude) for the owner.
- The rerun and the verifier run on the same machine. Not an independent replication; Class E stays open.
- The engine was built from commit e09e37a. Later branches contain another second level that runs only with the owner's signature; it was not used, and its check was not removed.
