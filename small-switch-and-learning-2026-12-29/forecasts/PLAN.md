# Forecasting real measurements: plan, frozen before the exam days were scored

**Question:** can a program that keeps several simple models of a real system, weighs them by their own past errors and states how sure it is, forecast better than its strongest single part?

- **Reality:** this server's own records (sysstat), one value every 10 minutes: busy processor share, load, memory used, disk blocks written (the last three as log(1+x); memory in percent, not logged). Nothing is simulated. Nothing is acted on.
- **Choosing:** 21 to 23 December 2026. **Exam:** 24 to 28 December, walking forward; each forecast uses only values up to its own moment, and an error counts only once its outcome has arrived.
- **Parts:** last value; mean of the last 6 hours; same time yesterday; halfway between last value and that mean; linear model on lags 1, 2, 3, 6 and 144, fitted again every 6 hours.
- **Fused:** the parts, weighted by exp(-sharpness x recent error). Sharpness and memory length are chosen on the choosing days only.
- **How sure:** 80% ranges. Fixed: width from the choosing days. Self-correcting: width from the last day's errors, widened after misses and narrowed after hits.
- **Measure:** absolute error divided by the last value's mean error on the choosing days, averaged over the four series. Main horizon 1 hour; 10 minutes and 6 hours are only described.
- **Three tests,** 98.3% intervals from resampling blocks of 6 hours (all series together):
  W1 fused - last value; W2 fused - the part that turns out best on the exam days (harder than one chosen beforehand); W3 self-correcting - fixed ranges (interval score: width plus penalty for misses). "Better" only if the whole interval is below 0.
- **Forecast of the AI agent:** W1 better 0.6, W2 better 0.2, W3 better 0.8.
- **Limits known before:** one machine, five days, few independent blocks. The jobs on it are partly ours. All methods are textbook methods; a win is not new to science.
- **Live part:** afterwards one forecast an hour is written to a chained file before its outcome exists, and scored later. Described only.
- **Changed after the choosing days, before the exam:** at 1 hour the best part on the choosing days was the last value, which would have made W2 the same test as W1; so W2 now uses the best part seen afterwards.
