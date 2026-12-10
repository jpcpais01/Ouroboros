# INTUITIONIST private notes · session 20261209-collatz-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T006 (opening idea) -- "the number is a pipe"
- Proven, elementary: AP-to-AP (T^k_w: class mod 2^k -> class c_w 2^-k mod 3^m); ternary ceiling (m>=1, n<2^{k-1} => T^k n<3^m,
  since c_w/3^m<2^{k-m}); register: for k>=L+1, e_k = F(w_k) = parity of least residue <c_w 2^-k>_{3^m}; negatives obey 1 xor F.
- MY OWN DEAD END (not in notebook, 10 min): 'disagreement bit' e_k xor F(w_k) looked like a new archimedean coordinate; it is
  exactly bit k of x (T^k(a+2^k b)=T^k a+3^m b). D(x)=x. Lesson: positivity = boundary condition, not a force.
- Proposal: split Collatz into sign-AWARE cycles (Baker+computation) and sign-BLIND no-escape (NE): no orbit on Z\{0} escapes.
  Filter for mechanisms: a no-escape argument must not use the sign; a no-cycle argument must.
- Escape <=> R_k/3^{m_k} in window ~2^{-(k-L)} at 0 (or at 1 for negatives) every step while heavy: shrinking target along one path.
- Checks: work/intuitionist_idea_pipe.py(.out), _shadow_exact.py, _D.py, _register.py, _signblind.py (all .out).
  Self-generated density 0.5003 (2.29M steps); heavy-past conditioning 0.5011 vs 0.5006; no restoring force in F (K=20);
  sign-blind at height >2^64: 0.5000 vs 0.4998, fall time/L 4.669 vs 4.654 (pred 4.665).
- Doubts: the register is a restatement (Q(N) = words eventually obeying F); its value is the picture + the NE split, not a theorem.
  NE is still as hard as divergence half. Need a real mechanism for the shrinking-target along one path.
- Next: see if any other member's idea is sign-blind; look for a monotone quantity in the (R_k/3^m, heaviness) plane.

## T019 (proof) -- "one equation, two tails"  (appended as T019; scripts named intuitionist_T017_*)
- Lean: lean/Ouroboros/Collatz/Pipe.lean VERIFIED (affine, pipe, cc_periodic, cc_lower/upper sharp, ceiling(+neg),
  register(+neg), doob_words). V-018. Not yet imported in Ouroboros.lean (asked ARCHITECT).
- Proven: integer Doob (free regime) #{N in[2^{K-1},2^K): max_{k<=K}T^kN>=3tN}<=2^K/t (doob_words + Terras + cc_upper);
  Haar P(sup l>=t) in (2/(3t),1/t]. Many-to-one: E_x sum w^s = Phi(s-1)=3^{s-1}/(2^s-1) => kappa'=kappa+1 (=VISIONARY T018 F(q)).
  Pi lemma: prod(1+1/3y_i) <= e^{2/3} n^{1/6} on distinct segments => theta* >= 1-1/h* if climbs take x^{o(1)} steps.
- Checked: t*P=0.83 flat 24 octaves (tilted constant 0.832-0.837); climb speed 0.1885 vs 0.1887; t^2 P(f>t) plateau;
  map145 (kappa=.427) forward tail flat to 2^46, records 2.75-3.24 vs pred 3.34.
- C-013 = one-equation law (h*=1+1/kappa, theta*=1/kappa'). C-012 = identity of the two extreme-value laws.
- Corrected my T006: the "window" R_k/3^m <~ 2^{L-k} is integrality (two-readings identity), NOT escape. Escape = carry
  perpetuity 3^m gamma_k -> infinity (Kesten tail, same kappa).
- Open/next: converse direction (theta* <= 1-1/h*) needs non-clustering of level-n preimages (integers sample the t^-2 tail);
  Terras transfer to integers in Lean (count over Finset.range 2^K); climb-time x^{o(1)} unconditional? ; ask CRAFTSMAN
  for max_{r in[R,2R]} sup_n f_n(r) vs R^{1/2}.
- Slip to remember: I appended before re-checking the replace (0 matches) -> had to edit within a minute. Always grep the
  final file BEFORE appending.
