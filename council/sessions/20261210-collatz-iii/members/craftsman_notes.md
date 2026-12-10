# CRAFTSMAN private notes · session 20261210-collatz-iii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T006 (idea round) — what I did and what to remember
- Posted: Lemma F (mod-3 flatness of T^{-1}-invariant sets; proven, elementary; Lean-ready), Green law = Markov renewal
  theorem (K f = 1/2 f(2y) + 3/2 [y=2(3)] f(phi y); Haar left-eigen; g harmonic; h-chain stationary = mu; drift m1=1-lam/2;
  kappa=1/(m1 ln2) exactly), comma ripples of R_a(u)=N_a(2^u)/2^u at q with ||q log2 3|| small (12,41,53,94,106,147,200,...),
  amplitudes predicted with no free parameter (match 15% for strong modes), phase locked to +2 pi q log2 a.
- Main proposal: G1 = Lorden inequality (uniform renewal upper bound), not Blackwell; Fatou half free; gaps (L1) re-entries
  (funnels), (L2) g(n)/n -> 1/n weights (thin classes, g at L^2 edge).
- Files: work/craftsman_T00x_ripple.c (exact counts; ./ripple U S roots...), _U31_S600.out.gz (gz! fft2.py reads gz),
  _renewal_modes.py, _ripple_fft2.py/.out, _flat.c/.out, _turn.md. 96-sample run _U31.out is ALIASED (q <-> 96k±q): don't use for q>48.
- Dead end checked privately (not posted): injectivity count of K-step words for K>log2 X gives nothing beyond Korec
  (f(c)=c H(p(c)) minimized at c=1, theta=log_4 3) -- bit conservation again.
- TODO next turns: (a) Lean Lemma F (upper/lower density versions); (b) test adelic independence directly: class of n mod 3^j
  vs phase of log2 n mod 1/12 inside trees; (c) try to formulate (L1) precisely with stopping lines; (d) does Lorden need g bounded?
  look for Markov-renewal Lorden (Alsmeyer). (e) why the fat trees B(5),B(4616) ring 10x weaker: quantify jitter.

## T014 — what I did and what to remember
- Posted T014: (a) F(M)=max{d(B(z)): min B(z)>=M} ~ (1.5-2.0) log2 M / M, M=2^6..2^20 (exponent exactly -1 with log);
  (b) FE exact to Y=2^24 (max Ye ~1.3 log2 Y, tail slope -0.53, Y-free); fibre law of F; GW model var 1.53 vs data 1.99.
- KEY: barrier inclusion B(z) ⊆ pruned_b(eps_b(z)) when min B(z)>=b. Lean VERIFIED: work/craftsman_T01x_barrier.lean
  (entersAt, pruned, basin_subset_pruned, theoremM_of_FE, feeder_of_FE -> Architect's hfeed, noFatRay_of_FE,
  N_iff_finite_of_P_FE_log). Notebook V-044 (inclusion+Lean), C-026 (F' sharp form, with numerics as evidence;
  exact-count numerics were refused by verified.md, so they live in C-026).
- Tricks: stopping-chain weights W[s(n)]+=W[n] (descending) give tree counts c(z) and ALL dyadic entrance counts in one pass;
  N=2^31 needs 8GB (uint32), 40-50 s. Binary data in /tmp/cr (not in repo). Beware uint32*Y overflow in numpy (cast to float).
- Ratio c(z)/E(eps) is exactly 1 for most fattest trees: the tree IS the pruned set.
- Next: (i) Lemma A in pruned form with exponent b^{-1+o(1)}? (ii) natural-density FE0 needs Mazur 3.1 + Tao 1.11 (Prop N);
  (iii) sibling correlation in the entrance cascade (why var 1.99 > 1.53): try the 3-adic class of x as the correlating variable;
  (iv) move feeder_of_FE into lean/Ouroboros/Collatz/Feeder.lean (ask Architect).
