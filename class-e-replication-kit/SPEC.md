# Specification of the feedback study, for your own implementation
Everything needed to write the experiment again without reading our programs. If something is unclear, ask in a public issue, so that the question and the answer can be seen. Please do not copy `search.py`, `cycles.py`, `archive.py`, `scale.py`, `pack.c` or `analyse.py`.

## 1. The task: online bin packing
Items arrive one by one and must be put into a bin at once. All sizes and the bin size are whole numbers.

| World | Item sizes (then cut to a whole number) | Bin |
|---|---|---|
| home ("weibull") | 45 x Weibull(shape 3, scale 1), clipped to 1..100 | 100 |
| foreign 1 ("uniform") | uniform whole numbers 20..100, both ends included | 150 |
| foreign 2 ("two sizes") | with probability 1/2 Normal(30, sd 5), otherwise Normal(70, sd 8), clipped to 5..110 | 120 |

**Choosing a bin.** A program gives a number to every choice: each open bin with enough room, and a new bin, which has room = bin size. The highest number wins. Ties go to the bin with the least room, so a new bin comes last.

**Waste** of a program on a set of instances = (bins used, all instances together) / (lower bound) - 1. The lower bound is the sum over instances of ceil(total item size / bin size).

**Sets of instances,** always drawn fresh and never shared:

| Set | Instances x items | Used for |
|---|---|---|
| training | 4 x 1000 | scoring candidates |
| check | 20 x 1000 | deciding whether a finding is real |
| hidden | 20 x 2000 | the reported result only |

## 2. The programs
A program is a formula tree of at most 32 nodes.
- **Leaves:** `item` (size), `room` (room before the item goes in), `left` (= room - item), `cap` (bin size), or a constant.
- **Two inputs:** `+`, `-`, `*`, `/`, `max`, `min`, `<` (1 if true, otherwise 0). In `/`, a divisor smaller than 1e-9 in absolute value becomes 1e-9.
- **One input:** `abs`, `sq` (square), `sqrt` (of the absolute value), `exp` (input clipped to -30..30).
- An undefined value counts as -1e300; infinities count as +1e300 or -1e300.

**Random leaf:** one of the five kinds, equally likely. A constant is uniform in -2..2 or in -100..100, half each, rounded to 4 decimals.
**Random tree of depth d:** if d = 0, or with probability 0.2, a random leaf. Otherwise with probability 0.75 a two-input node, else a one-input node, the operation equally likely, with random trees of depth d-1 below.
**Best fit,** the starting program: `0 - left`.

## 3. One search (one cycle)
1. Score best fit on the training set. It is entry 1 of the archive.
2. Score the programs given from memory, if any. Each counts as one candidate; duplicates are skipped.
3. Until the budget is used: draw a parent and a mate, each equally likely from all archive cells (they may be the same). Make one change to the parent. If the result has more than 32 nodes, or was already scored in this search, drop it at no cost. Otherwise score it and add it.
4. The winner is the entry with the lowest training waste, the earliest one in a tie.

**Archive cells.** Each scored program belongs to one cell: (min(7, floor(nodes / 4)), min(9, floor(14 x sqrt(e)))). Here e is the share of items for which a new bin was opened although an open bin had room, on the training set. A cell keeps the entry with the lowest training waste; a tie keeps the older one.

**The six kinds of change.** The kind is drawn by weight, all weights 1 unless section 4 says otherwise. Then one node of the parent is drawn, all equally likely.
- **subtree:** replace the node by a random tree of depth 2.
- **point:** give an operation another random operation with the same number of inputs (it may be the same); replace a leaf by a random leaf.
- **constant:** if the program has constants, draw one of them, c, instead, and add Normal(0,1) x 0.5 x (|c| + 0.1). If it has none, replace the drawn node x by `x + k`, with k from Normal(0, sd 0.5). Round to 4 decimals.
- **grow:** replace the node x by a random two-input operation on x and a random tree of depth 1, in either order, half each.
- **shrink:** replace the node by one of its inputs. A leaf stays as it is, so the result is a duplicate and is dropped.
- **cross:** replace the node by a random node of the mate, with everything below it.

## 4. The experiment
A **line** is eight cycles in a row in the home world, each on new instances, then one cycle in each foreign world. In every line the four arms see the same instances. Use at least 60 lines.

| Arm | Budget per cycle | What it hands on |
|---|---|---|
| **no feedback** | 1000 | nothing |
| **programs** | 990 | After each home cycle the winner and best fit are measured on a check set. If the winner wastes less, it enters the memory with its gain (waste of best fit minus waste of the winner). The next cycle is given the five entries with the largest gains. |
| **results ignored** | 990 | After each home cycle the program of one randomly drawn archive cell enters the memory, without a check. The next cycle is given five entries drawn at random without repetition. |
| **strategy** | 1000 | Over all earlier cycles of the line, count for each kind of change the tries and the successes (training waste lower than that of the parent). Weight = (successes + 1) / (tries + 10), divided by the mean of the six values, clipped to 0.25..4. |

Budgets include best fit and the memory programs. The 10 missing candidates pay for the check. If the memory has fewer than five entries, all are given. The foreign cycles use the memory or weights as they are after the eighth home cycle and add nothing.

**Result of a cycle:** the waste of its winner on the hidden set, in percent.

## 5. The five questions
For each line, one number per question. "Later" means the mean over home cycles 2 to 8. Positive means less waste.
- **F1** = later(no feedback) - later(programs)
- **F2** = later(results ignored) - later(programs)
- **F3** = [no feedback - programs, mean of cycles 6 to 8] - [the same, mean of cycles 2 to 4]
- **F4** = later(no feedback) - later(strategy)
- **F5** = no feedback - programs, mean of the two foreign worlds

For each: mean, 95% bootstrap interval of the mean over lines (at least 10,000 draws), median, two-sided Wilcoxon signed-rank test, Holm correction over the five. Lines are the unit, never cycles.

## 6. Test your program before the real run
**By hand.** One instance of 15 items in the order 42, 63, 18, 55, 37, 29, 71, 8, 46, 60, 33, 25, 50, 12, 80; bin size 100; lower bound 7.

| Program | Bins used | New bins opened although an open bin had room |
|---|---|---|
| `0 - left` (best fit) | 7 | 0 |
| `room` | 15 | 13 |
| `abs(left - item)` | 8 | 6 |
| constant 1 (ties only) | 7 | 0 |

**By size.** Best fit on many random instances of 2,000 items. Your values should be close, not equal.

| World | Mean item size | Waste of best fit |
|---|---|---|
| home | 39.7 | 4.2% |
| foreign 1 | 60.0 | 4.6% |
| foreign 2 | 49.5 | 8.8% |

These examples test the packing and the instances only. They come from us; say in your plan that you used them.
