# CRAFTSMAN private notes · session 20261209-collatz

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T007 (opening idea) — Syracuse Fourier extremizers
- Object: Syrac(Z/3^n) =_d sum_k 3^{k-1} 2^{-S_k} (dynamics: N_n = sum_m 3^{n-m} 2^{-a_[m,n]} mod 3^n). M(n)=max_{3∤xi}|mu^|.
- MY ERROR (caught): first pass used sum 3^{n-k}2^{-S_k} (wrong pairing). Detected by projection-consistency failure
  (Parseval increments mismatch). Files kept as work/*_WRONGPAIRING.py. Lesson: ALWAYS test projection mod 3^{n-1}.
- Correct scripts: work/craftsman_idea_syrac2.py (full law + FFT + DP muhat + checks), craftsman_idea_syrac2_global.py
  (n=14,15 full FFT), craftsman_idea_resonance2.py (R(n) scan via DP; fast to n=500).
- Findings (checked): argmax xi = ±2^s for all n<=15 (top-5 at n=14,15 all consecutive powers of 2). R(n) to n=500,
  rate ->0.0572-0.058 per step (R(400)=2.302e-13, R(500)=7.553e-16), long-double agrees 7 digits. s* = n log2 3 - [5.5,7.3].
  RMS*3^{n/2} ~ const (square-root cancellation for generic xi). TV(Syrac_n, unif) ~0.55 at n=13 (limit law not Haar; fine).
- Conjectures posted: C1 extremizers are 2^s; C2 M(n)=e^{-cn+o(n)}, c~0.057; C3 c=(1-log2(3)/2)*gamma (hoped).
- NEXT: (1) try rigorous lower bound M(n) >= e^{-c'n} via coherent window for xi=2^s (Lean? maybe not);
  (2) identify the 2-adic tail transfer operator, compute gamma, test C3; vary s at fixed n to separate coherent loss vs tail;
  (3) test C1 more: max over xi=r*2^s for small r at n=20..100 (r=1 should win); compare with SCHOLAR's syrac_fourier numbers;
  (4) ask Architect what e^{-cn} buys in Tao's chain.
