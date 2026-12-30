# Controlled re-run: our program, your seeds
Useful, and listed, but **not Class E**: the program is ours, so a mistake in it would be repeated.

**Feedback study.** Needs Python 3, numpy, scipy and gcc. From the folder [feedback-study-2026-12-28](../feedback-study-2026-12-28):

    sha256sum -c SHA256SUMS
    BASE=YOUR_NUMBER python3 cycles.py NEW_FOLDER
    python3 analyse.py NEW_FOLDER

`BASE` is the first seed. Ours was 90000000. Choose a whole number between 200000000 and 600000000, so that no set of instances overlaps with ours.

**Inherited step size.** A negative result: inheriting the step size made the search worse. `bash RUN.sh` in this folder checks the published numbers. How to run it with new seeds is in the [study](../inherited-step-size-2026-12-30). It is confirmed if "second order against nothing" is again negative with a 95% interval that does not contain 0, and "second order against first order" is not clearly positive.

Publish the seeds, all rows, logs, checksums and a signature, and state your ties to us.
