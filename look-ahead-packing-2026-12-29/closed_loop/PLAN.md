# Closed loop 1: small pilot, frozen before the exam streams were run

**Question:** does a loop that observes the stream, predicts what each known rule would cost, chooses, acts and compares pack better than one good fixed rule?

- **World:** simulated bins of 100, 20 blocks of 250 items. Half of the streams change their source every five blocks; the loop is not told. No robot, camera or sensor exists: physical embodiment is NOT_AVAILABLE.
- **Actions:** four known rules, chosen once per block. Nothing outside the simulation is touched, so no permission step is tested here.
- **Arms:** each rule fixed; random choice; look back (which rule would have been best in the last block); look ahead (tries every rule on 500 items drawn from the last block, from the bins of now).
- **Exam:** streams 1000 to 1095. Streams 0 to 7 were used for writing the program.
- **Measure:** bins above the least possible number, in percent. Three comparisons with 98.3% intervals: L1 look ahead - sum of squares (main), L2 look ahead - random, L3 look ahead - look back. "Better" only if the whole interval is below 0; "useful" only if the gain is 0.5 or more.
- **Forecast of the AI agent:** L1 better 0.35, L2 better 0.95, L3 better 0.6.
- **Known before:** choosing among known rules by simulation is an old idea. The look-ahead arm uses about eight times more packing work than a fixed rule.
