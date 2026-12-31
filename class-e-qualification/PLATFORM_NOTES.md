# The same program on another processor
**The conclusions of the feedback study stay the same. Single searches can differ.** Found on 31 December 2026.

**What was seen.** The project's owner ran `recheck.py` of the [feedback study](../feedback-study-2026-12-28) on a phone (aarch64, Termux, Python 3.14.11). All 5 planned results and 12 repeated scores were the same, but 3 of 40 repeated search cycles were different. Our own record says 0 of 40; it was made on one kind of computer only.

**Likely cause.** The last digit of functions such as `exp` depends on the processor and the library. That can change which bin or program wins by a hair, and from there the search takes another path. On our server (x86-64, numpy 2.6.0) we switched off the fast instructions of numpy: again 3 of 40 were different, with them 0. The packer in C is not the cause; it only compares and counts. We did not trace the differences on the phone itself.

**Does it change the result?** We ran the whole study again, same program, same seeds, without the fast instructions: 240 of 240 runs, nothing left out. Of 2,400 cycles, 274 took another path and 93 ended with another result.

| Points of waste | Published | Without fast instructions | Answer |
|---|---|---|---|
| F1 | +1.102 [+0.976, +1.223] | +1.089 [+0.969, +1.206] | shown in both |
| F2 | +0.741 [+0.582, +0.893] | +0.733 [+0.577, +0.884] | shown in both |
| F3 | +0.313 [+0.100, +0.529] | +0.336 [+0.124, +0.553] | shown in both |
| F4 | -0.090 [-0.206, +0.026] | -0.107 [-0.222, +0.009] | not shown in both |
| F5 | +0.588 [+0.464, +0.712] | +0.586 [+0.468, +0.707] | shown in both |

Rows: [platform_check](platform_check). To repeat, on x86-64: `NPY_DISABLE_CPU_FEATURES="X86_V3 X86_V4" python3 cycles.py NEW_FOLDER`; the names of the features depend on numpy and the processor.

**This is a check by ourselves with the same program and the same seeds. It is not a replication and not Class E.**

## What it means for you
- **Replicators:** name your processor and library versions in `environment.json`. Your own results need not match ours number by number.
- **Reviewers:** if a rerun differs, repeat it on the kind of machine named there before you call it a failure.
- **`recheck.py` says "different 3":** expected on some machines, and no sign of a bad download. The five planned results must say "same".
