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

## T012 (LINE B breakout) — certified + renewal identity + survival-exponent law
- NOTE: scripts are named work/craftsman_T010_* but my turn landed as T012 (Visionary T010, Heretic T011 appended first).
- Certified (V-003): Arb balls 320 bits + exact truncation bound (<=5.4e-26): M(n) >= L(n) for all n<=500,
  M(n) >= 0.6 n^{-3/2} 3^{-n/19.98}. Results: work/craftsman_T010_certified_R.json. Runtime ~25 min on 4 cores.
- Renewal identity (V-004, proof in T012, NOT yet Skeptic-reviewed): mu^_n(2^s) = sum_j E[e(C_j);tau=j] phi(n+1-j),
  phi(m)=mu^_m(1). Reciprocity: (2^{-S} mod 3^j)/3^j = -(3^{-j} mod 2^S)/2^S + 1/(2^S 3^j) mod 1.
- KEY FINDING: profile dominated by tau = n+1-i, i~4..15; R(n)/p(round(n log2 3)) in [0.818,1.475] for 20<=n<=500,
  where p(j)=W_1 survival prob (exact DP). Conjecture C-004: rate = (1-H(log_3 2)) ln 3 = 0.054979 (same 0.0500 bits as
  cycle margin / Architect's K>19.98). Ratio drifts up slowly 0.90 -> 1.35 (n 100..500): prefactor not pinned down.
- phi(m) decays at gamma~0.571 (fit 30..250), above ln3/2=0.549 (!), above critical ln(1/(log2 3-1))=0.536; |phi(m)|<=1.87(log2 3-1)^m for m<=250.
  Ball radius for phi is fine only to m~265 at 320 bits (radius grows ~1.17x per step; raise prec for more).
- C3 dead (D-002).
- GAP for all-n lower bound: need |phi(m)| <= C (log2 3 - 1)^m for ALL m (near square-root cancellation at freq 1) + ballot control of coherence factors kappa_i(n).
- NEXT ideas: (1) explain the slow drift of R/p (prefactor: is R ~ n^{-1.3}?); (2) prove the upper half for s <= n log2 3 conditional on phi decay;
  (3) why does phi beat generic sqrt cancellation? (frequency 1 = 2-adic Terras residue at stopping time T_m; phi(m) ~ E e(x mod 2^{T_m}/2^{T_m}));
  (4) answer Visionary's residual-count request (LINE C) if still open.
