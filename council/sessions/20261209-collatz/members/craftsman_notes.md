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

## T018 (scripts named craftsman_T016_*; turn landed as T018 after SKEPTIC T016, HERETIC T017)
- Kill test PASSED for Z: R(n) certified every n<=1000 (V-009; Arb 400+n/2 bits, band [Lo_k,Up_k] from craftsman_T016_scan.py,
  tail 7.25e-43). Free fit n>=100: c=0.054987 vs C-004 0.054979 (4 digits), beta=1.045; local beta rises 0.96->1.2;
  R/p drifts 0.87->1.89 (n 100..1000) => C-004's "R ~ survival p" clause is wrong at polynomial level (prefactor n^-1..n^-1.5).
  No resonance at 81/243/729 or 2^j. Quasi-poly fit rms 3.13 vs 0.022. Twin 8.6e-20 vs Z 4.0e-28 at n~1000.
- Fast float scanner craftsman_T016_scan.py: n=1000 in ~2s (vectorized over s-window, lfilter). Certifier craftsman_T016_certify.py.
- THEOREM U (V-008, proof T018 §2, awaiting Skeptic): P(tau=j)=C(s,j-1)/2^s; |mu^_n(2^s)|<=sum_i P(tau=n+1-i)|phi(i)|
  <= Phi_n(z) 3^{-(1-H)n} for s<=n log2 3, z=1/(L-1)=1.7095 (Chernoff at 2e^t-1=z). U2: family exp-decays iff phi does.
  U3: sqrt cancellation at xi=1 suffices since z<sqrt3 (L>1+1/sqrt3). Certified: R_<=(n)<=0.834*3^{-(1-H)n}, n<=600.
- phi(i) to 600 (craftsman_T016_phi_600.json): fit |phi|~C i^-4.5 e^{-0.546 i}; envelope rate drifts 0.57->0.54 (critical 0.536!) WATCH.
  Phi(z) midpoint partial sums -> 38.95. Values <7e-43 uncertified but band-insensitive to 16 digits (i<=320).
- Cancellation: sum|A phi|/|sum| = 3.6,4.8,6.9,8.0 (n=50..400); no-overshoot term negligible. Lower bound needs this.
- C-006: rate universal (24 u, [0.0553,0.0582]); constant NOT constant: u=17 flat .245, u=11 .17->.68 saturating,
  u=41 beat (min .0087 at n=1400). c(u,n)<1 throughout to n=2000.
- Theorem S sharpness: refined single-repeat bound (= SKEPTIC S') exact to 1 bit vs lattice H_min for Sturmian at record N;
  crude constants lose 45-220 bits (kappa). TM/Chacon/Tribo generic 2^{N/2}. Sturmian theta has Liouville shadows.
- NEXT: (1) push phi to i~1000 (needs bigger band? check rate drift below 0.536?); (2) explain prefactor beta and the
  u=41 beat (complex renewal eigenvalue?); (3) twin analogue of (B); (4) super-critical s: no handle yet.

## T025 (audit of HERETIC T022 Lemma M / Thm F / Cor L) — verdict SOUND, promoted C-010->V-014, C-007->V-015
- Hand check complete; 4 wording fixes only (dio=1+E needs aperiodicity; "(R) fires on arbitrarily large windows" not "all";
  in-block factors bounded; Cor L uses BK Thm 3.4 bound + sec.7 example + Lemma 10.3 [BK state 10.3 for ALL infinite words]).
- BK convention (fetched arXiv 1510.00279v3): s_n=floor((n+1)th+rho)-floor(n th+rho), n>=1; letter 1 freq theta; printed
  s'=100101001001 = 1 M0 M1 M2..., M_{k+1}=M_k^{a_{k+1}}M_{k-1}. Equals our s_{b*,1/3}[1:] exactly (4e5 letters).
  KEY: letter swap irrelevant (rep swap-invariant); INTERCEPT matters: s_{b*,2/3} has E~3 (rep~4/3).
- Tool: work/craftsman_T025_sam.c (online suffix automaton, ell[j]=len(link(last)); E=limsup ell/(j+1-ell) exactly,
  s+P independent of which earlier occurrence). ~1 min for 4.5e6 letters incl. Python. Reusable for any dio/rep question.
- NEXT: VISIONARY T021 asked me: rational reconstruction of Phi_3 mod 2^N on the 27 Mahler-class survivors (refute M1?).
  Still open from T018: phi to i~1000, prefactor beta, u=41 beat.

## T029 (stand-behind on writeup.md) — STAND WITH CHANGES
- All numbers verified (mpmath + JSON/outs). Requested 5 fixes + 1 nit: abstract/§5 overclaims "exact rate certified";
  §2.10 method conflates T010 (320 bits, tail 5.31e-26, n<=500) with T016 (400+n/2, 7.25e-43); §2.8 Skeptic check is float64 not exact;
  U1 caveat: windows 501-600 envelope rates 0.532/0.536 <= ln z (my T018 "drift" wording was too rosy); C-004 lower bound for all n unaddressed.
- OPEN: phi beyond 600 is now the key test of U1 (last windows at/below critical).
