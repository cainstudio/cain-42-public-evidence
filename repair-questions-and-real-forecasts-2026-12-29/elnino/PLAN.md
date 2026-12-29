# The same program on real records: El Nino (Directive 50), written before the exam

**Why:** predicting our own simulations says little about reality. This is the equation finder of `../dynamics`, with windows of 3 months, on two public records of NOAA: sea surface temperature in the Nino 3.4 region (T, anomaly) and warm water volume of the equatorial Pacific (W, anomaly), monthly, January 1980 to June 2026.
**Learned on** 1980 to 2004. **Tested on** every start from January 2005, 3, 6 and 9 months ahead. Nothing is learned again in the test years. The test years were not looked at.
**Seen before:** a look with 1980 to 1999 for learning and 2000 to 2004 for testing. There the found equations were worse than simple rules at 6 months. Nothing was changed after that look.
**Compared with:** straight-line equations; the 10 most similar past months; "fades away" (a fitted share of today's anomaly); "stays as it is"; average.

**Planned tests** (absolute error, 98.3% intervals, bootstrap over blocks of two years): R1 6 months, found equations - fades away, below 0. R2 6 months, found equations - similar past, below 0. R3 doubt warns of an error above 0.75 degrees, area above 0.5.
**Forecasts of the AI agent:** R1 0.2, R2 0.3, R3 0.4.
**Known:** that warm water volume runs ahead of El Nino is published (recharge oscillator, Jin 1997; Meinen and McPhaden 2000). A good result would be no discovery.
**Limits known before:** both anomalies use averages over years that include test years (all methods alike); 21 test years hold only a few El Ninos; real forecast centres use far more data and are not compared.
**Sources:** cpc.ncep.noaa.gov/data/indices/ersst5.nino.mth.91-20.ascii and pmel.noaa.gov/tao/wwv/data/wwv.dat, fetched 2026-12-29. A third address answered with an error page; it is not used.
