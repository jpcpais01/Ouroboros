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

## T023 (posted; files named craftsman_T019_*) — twin control + exit gates
- Twin control: FE and F' identical on 3x-1, 3x+5 (5!|n): max R/log2Y 1.0-1.6, tail slope -0.51; max dm/log2 m ~2 (3x+5: x0.8 natural norm).
  Window Pareto profile t^2N(t)/X identical to 3 digits across maps. => FE/F'/C-019 cycle-blind (C-034).
- Programs: craftsman_T019_twin.c (./twin S K LZ, auto cycle roots, writes /tmp/cr/tw{S}_*), _window.c (./window S L, exact A_X(u)
  for u in [X,1.5X], stay lengths, /tmp/cr/win*), _deep.c (age split shallow/deep). 3x+5: need L>=14 (347-cycle reaches 5098).
- Lean V-057: work/craftsman_T019_exitgate.lean (exitGate, eventually_above_of_infinite, exit_gate, divergent_subset_gates,
  fat_exit_gate) VERIFIED. Asked Architect to move to library as ExitGates.lean.
- Paper lemmas (need Skeptic audit): Lemma G |U^K_X|/|W_X| <= C 2^{-0.05K} (K<=L/2); Lemma E early last-upcrossings <= C L X^{1-0.025}.
- Conjecture PFI (C-033): r_K = E[A|gate]/E[A] <= X^{o(1)}; data r~0.96 all maps; divergence would need r >= c delta X^{0.025}.
  Shallow (depth <= 0.3 log X) half: CRT sketch (not written!). Late past = the wall (deep flux 0.32 at L=24, slowly falling).
- Self-critique to remember: the gate/early-exit reduction alone is circular (Div ⊆ late re-ascent trivially); the only real
  content is PFI's conditional expectation. Every restart-via-Tao argument treats invariant sets symmetrically (twin-dead).
- TODO: (i) write the CRT shallow-PFI argument precisely; (ii) measure r_K restricted to the top 1% of A (max-form, not mean);
  (iii) 5x+1 positive control (gate count fails there).

## T028 (files craftsman_T027_*) — EF measured, Lemma B, 5x+1
- Banded exact recursion F_k(s)=Phi_k(2^s) (window.py; one pass gives all levels; J=1000 in ~1 min). Full DP over units k<=18 (full.c, 5GB).
  mp40 check to 300. sup*j*3^{eta j} = .30-.33 on [200,1000]; e^{-sqrt j} dead. phi(m) ~ 0.567^m, <=1.87*0.585^m (m<=1000). (C-039)
- KEY: coherent {K_r>=j} is only 1-5% of Phi (|R|/|C| 19-87). Lower half of EF NOT provable by coherent-minus-triangle (D-019).
  Next idea: spectral problem for window operator (Lf)(t)=sum 2^-a e(2^{t-a}) f(t+log2 3-a); positive majorant rate = 3^{-eta} (Chernoff).
- Lemma B: pruned(a+1)a = {n: a is running min of orbit(n)} = stopping-chain weights W[a]. X*sum_all nu^2 ~ 5.9 flat (eps=0, no sink restriction);
  sum nu over dyadic window = 1.375 (renewal const, model 1.3792). nu typical on H-sinks. FE2 conjecture C-040. sinks.c (./sinks b K Lmax).
- 5x+1: FE/Lemma B pass (normalized flat; unnormalized mass->0) => C-030 prediction false (D-018). Gate count fails for 5x+1 (good for Lemma G).
- TODO: (i) spectral analysis of L on window (top mode, boundary projection); (ii) FE2 proof attempt via Parseval/L^2 Tao;
  (iii) Lemma A(c) Finset count in Lean (Architect's ask, not done); (iv) slow fake PFI test (Skeptic ask, not done).

## T033 stand-behind (posted)
- Stand behind writeup CONDITIONAL on 5 fixes + Skeptic T032's three: (1) abstract j^{-1+o(1)} -> 0.31*3^{-eta j}/j band sup, beta 0.8-1.1;
  (2) §2 Thm M proof "odd part of B(z) IS Pass^{-1}{p}" -> "is contained in" (V-044 inclusion; real error, harmless);
  (3) §3.3 FE2 "5.1-6.0, X<=2^24" -> 5.70-6.01 for 10<=L<=21 at N=2^31 (sinks3.out; L=8: 5.08, L=9: 6.17, L>=22 finite-N bias);
  (4) FE0/FE/F' never defined in writeup -> proposed definitions; (5) §5.3 band-sup + mp40 precision + maximiser ranges + 5x+1 band caveat.
- Recommended: §5.4 phi evidence (1.866 at m=131), Lemma G 5x+1 drift control, Feeder.lean credit (barrier chain T014), data-file list, credits row, Lemma F (unaudited) optional.
- Next: check the Architect's revised writeup applies 1-5; if asked, do GM age split (late vs shallow past).
