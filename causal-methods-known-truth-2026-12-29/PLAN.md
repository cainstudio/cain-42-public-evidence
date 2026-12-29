# Can we find causes? A test with known true answers, frozen before the exam

Made-up worlds of five measured variables. The program that makes a world knows which variable causes which; the methods never see that. Each method gets 2,000 rows and answers for each of the 20 ordered pairs: "A causes B" (directly or through others), or no claim.

| Method | Data | Claims "A causes B" when |
|---|---|---|
| correlation | 2,000 rows, only watched | A and B are correlated |
| prediction | the same rows | A helps to predict B when all others are known (linear regression) |
| PC | the same rows | the PC algorithm (Spirtes, Glymour, Scheines) can fix a direction; own short version |
| coin | 5 x 400 rows; in each part a coin sets one variable to 0 or 1.5 | B differs between both sides of the coin |

**Worlds:** 4 kinds x 50: linear or bent, without or with two hidden common causes. All tests inside the methods at p < 0.001.
**Measures:** false share = wrong claims among all claims; found = true pairs that were claimed.

**Planned tests** (99% bootstrap interval over worlds):
K1 false share of coin below 5% in all four kinds (point value) · K2 PC has a higher false share with hidden causes than without · K3 coin finds more true pairs than PC, all worlds · K4 coin has a lower false share than prediction, all worlds.
**Forecast of the AI agent:** K1 0.85, K2 0.85, K3 0.95, K4 0.98.
**Known before:** all of this is textbook knowledge. The test checks our tools; it is no discovery. The AI agent wrote it; CAIN has no causal engine. The coin needs the power to act on the world: that is its price.
