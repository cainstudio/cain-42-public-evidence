# Fingerprints of forecasts, published before the outcomes
Since 29 December 2026 a program makes forecasts every day for 17 public daily series: Wikipedia views, river flow, euro rates, earthquakes, British electricity. Targets are 1, 3, 7 and 14 days ahead. **Only the fingerprints (SHA-256) are here, not the forecasts.**

[SEALS.csv](SEALS.csv) has one line for each line of our private forecast record: number, kind (forecasts or outcomes), time by our own clock, fingerprint. Each fingerprint includes the one before it, so no earlier line can be changed, removed or added later without all following ones changing.

## What this shows and what not
- Once a record is opened, anyone can compute its fingerprint and compare it with this list. Then it is clear that the forecast was not changed after it was published here.
- Times in the file and in the commits come from our computer. The time that counts is when GitHub received the push.
- **A fingerprint says nothing about whether a forecast is good.** No advantage over simple methods has been shown: in a first look at old data our mixture was about as good as simple mixtures.
- Days without a seal are possible (computer off, source not reachable). They are visible as gaps in the list.
- No verdict before at least eight weeks. Usual forecasting methods, no AI model in the forecasts; the programs were written by an AI coding agent. Not self-improvement.

Independent replications: 0. RSI: EXPERIMENTAL. AGI: NOT ESTABLISHED.
