# Rule for the new sets (W29 part A; also for the plan of a57096), 29 December 2026. DRAFT until both plans are frozen
**Nothing of the new sets has been downloaded or opened. Seen so far: the published list (64 records: title, licence, size, short description).** The AI agent that writes this also knows published results on several of these sets from its training (for example M3 and M4). That cannot be undone; it is why nobody chooses by hand.

## Taken: every record of the collection that fits ALL of these
1. Licence CC BY 4.0. 2. One value per hour, day, week, month, quarter or year. 3. The description names at least 10 series. 4. File at most 30 MB. 5. If a set exists with and without missing values: the one without.
6. The source was not used in the room check, at any frequency (out: tourism, hospital, FRED-MD, CIF, NN5, San Francisco traffic, electricity of 370 clients).

| Source (unit) | Records |
|---|---|
| Bitcoin | 5122101 |
| COVID-19 deaths | 4656009 |
| COVID-19 mobility | 4663809 |
| Car parts | 4656021 |
| Dominick | 4654802 |
| KDD Cup air quality | 4656756 |
| Kaggle Wikipedia | 4656664 (weekly) |
| M1 | 4656159, 4656154, 4656193 |
| M3 | 4656298, 4656262, 4656222 (M3 Other names no frequency: out) |
| M4 | 4656548, 4656589, 4656480, 4656410, 4656522, 4656379 |
| Melbourne pedestrians | 4656626 |
| Rideshare | 5122232 |
| Solar | 4656151 (weekly) |
| Australian weather | 5129091 (4654822 is over 30 MB) |
| Vehicle trips | 5122537 |

**15 sources, 24 records.** (An earlier version said 22: miscounted.) Out by rule 3: Australian demand, Elecdemand, Oikolab, Saugeen, sunspots, births, the two 4-second sets. Out by size or frequency: London meters, wind farms, solar 10 minutes, Wikipedia daily. Out by licence: the extended Wikipedia sets (CC BY 3.0).

## Inside a set, fixed before opening
| | Hour | Day | Week | Month | Quarter | Year |
|---|---|---|---|---|---|---|
| season | 24 | 7 | 52 | 12 | 4 | 1 |
| steps ahead | 24 | 14 | 8 | 12 | 8 | 4 |

- Three starting points, one horizon apart, the last ends with the series. A series needs, before the first one, at least max(2 seasons, 24) values (weekly 60, yearly 12); shorter ones are left out and counted. Constant history (scale 0): left out and counted.
- **A missing value inside a series, also in the sets "without missing values": the series is left out and counted**, looked at only within the last 1,000 values.
- More than 200 series left after these rules: the 200 with the smallest sha256 of "w29|record|name" (name: all attributes except the start time; equal names get #2, #3). At most the last 1,000 values are used.
- A record with fewer than 10 series left is out and named. Car parts and solar will probably fall out here for being short.
- Records of one source are averaged first, then sources. **The unit is the source.**

- If the file states another frequency than this list, the program stops and the record is reported, not repaired.
- One loader for both plans: newsets.py, tested with made-up files (test_newsets.py). Its download works once, and only after GO.json names both frozen plans and the loader itself.

## What this can answer
Probably 12 to 14 sources remain. By the checker's calculation a true gain of 2% would be found in about 13% of such exams. **So W29 part A gives no verdict, only a description.** The two COVID sets share one event, and rideshare and vehicle trips one kind of business: fewer independent units than the number says.

## Order
Both plans frozen by hash, then f6865c and a57096 are told, then one download with hashes of all files, then one run each. No plan is changed after that.
