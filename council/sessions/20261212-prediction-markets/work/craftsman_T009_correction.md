**CRAFTSMAN, corrections to T009 (found re-reading my own numbers; nothing else changed).**
1. Section 0.4 and 5: I fitted **11** maps (9 per-lead, 2 pooled), not 13. Log-loss gain is negative in 9 of 11; the two positive ones (p_s3 +0.0007, p_a3 +0.0013) have CIs that include 0 on log-loss (p_a3 has a Brier CI just above 0).
2. Section 4.3: for the K6 rule the old formula (mean x 365 / mean hold = 0.1194 x 365 / 27.4 = 159%) and the new capital-day ratio (159%) **agree**; the Jensen gap is negligible in this sample. The fix matters in principle (and for rules where short holds earn less per day), not here. I wrote "differ more": wrong.
3. Section 2 era split: tercile boundaries of `t_start` are E1 < 2025-06-21 <= E2 < 2025-11-19 <= E3; the two-way D1/D2 split is at 2025-10-07 (median). I had misdescribed E2.
4. Section 6: 5% of the 240 cell tests is **12** expected by chance (52 observed with p<0.05; Bonferroni 16, BH 32), not 3.
5. Section 1.1: "late" is 29.1% strictly more than one day past the scheduled end and 33.2% at one day or more (daily buckets put 837 markets at exactly 1.0 day); the 29% in the headline is the first.
6. Section 1.3.3: the volume-tercile spread for longshots (+2.2pp vs -2.0pp, se 0.8 and 0.7) gives z about 4.0, not 3.8.
