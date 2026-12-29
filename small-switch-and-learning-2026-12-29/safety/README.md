# Two safety models, checked by Lean

`Safety.lean` (Lean 4.37.1, no other library). `bash mutate.sh` checks it in seconds and shows that six damaged versions are refused.

**Packing, for ANY choosing rule, any items and any bin size:** no bin is ever overfilled (`never_overfilled`); nothing is lost or invented (`nothing_lost`); no rule can need fewer bins than the total size allows (`least_bins`), the lower bound used in our reports.

**Permission gate, a small model:** without a permit from the owner a request is never carried out, whatever is asked and how often (`no_permit_no_execution`); a permit is used at most once, even if granted again (`once`). If permits are not used up, the same one runs twice (`loose_repeats`, a counterexample).

**What this does not show.** These are theorems about the models in this file. The real MCPGate, its keys, files, processes and simultaneous requests are **not** verified. The C packing program is not verified either; it was only compared with other code. The AI agent wrote models and proofs; Lean's kernel checked them.
