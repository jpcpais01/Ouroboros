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
