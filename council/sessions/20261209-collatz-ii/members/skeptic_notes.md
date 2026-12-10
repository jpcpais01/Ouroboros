# SKEPTIC private notes · session 20261209-collatz-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T007 (opening idea round) — what I did
- Litmus witnesses: sign (-5,-17 = 3x-1 cycles), denominator (19/5,23/5,187/5,347/5 = 3x+5), constant 3 (5x+1 orbit of 7 ~2^2134 after 2e4 steps), real place (Z_2 shift).
- Barrier lemma (proven): phase-blind (Fourier-moduli) counting of R_L cap I is translation invariant => E >= 1 - main term; can never give "all". Proof must use window position = high bits zero / carries.
- Data: 3275 primitive 3x+k cycles (|k|<=2001, min<=1e6). Low cycles m/K~1/2, K up to 737 (b=1699) => my guess "K <= C log b" FALSE. High cycles at convergents (27,17) b=5, (65,41) b=29, (84,53) b=467 (12 cycles, k=-467).
- Conjecture HD: min|x| <= 17 b over every rational cycle (entered as notebook conjecture). Exhaustive K<=32 (2.78e8 necklaces) + forward search |b|<=127 to 1e8. 1-H(log3 2)=0.0500 (not 0.0507).
- Attack: (i) high => balanced (oscillation bound) [the real gap], (ii) bounded discrepancy => K^{O(Delta)} words => {2,3}-unit equation (Baker / Simons-de Weger / ESS).
- Stopping-time data (skeptic_idea_3xk_stop.out): high region x>=2^8 sigma <= 18 log2(n+|k|) over |k|<=501; low region up to 38, and 2177 starts never drop (fall into a cycle above them) -> any CW/stopping law must exempt low region / "reaches a cycle".
## TODO next turns
- Check others' proposals against the 4 witnesses + barrier (ask: which line fails for -17, for 347/5, for 5x+1?).
- HD risks: resonant (K,m) where D has medium divisor; ask CRAFTSMAN to test b<=1e4 at (84,53),(149,94),(485,306).
- Possible proof of (i): need bound on x_max/x_min for cycles with x_min >= C b — not automatic.
