# Dead ends

What failed, and WHY. These are maps, not trash. Each entry says whether the CLAIM was false (with the
counterexample or the size of the mismatch) or the ARGUMENT had a gap (the idea may still be right; say where it broke).

### [D-001] V1: the carry map Delta=Psi o delta^{-1} (characteristic-2 twin dictionary) has small/sub-exponential residual complexity and could separate 3x+1 from 3x-1
- Date: 2026-12-09
- Kind: the CLAIM is false
- Why: Checked: N(m,inf) >= 440662 = 0.42*2^m at m=20, successive ratio -> 2 (maximal entropy, not a transducer) (council/sessions/20261209-collatz/work/visionary_T010_carry_residuals.py). Proven: Psi_-(n)=Psi_+(-n), so Delta_- = Delta_+ o (negation, a 2-state transducer) and the residual counts differ by at most 1; no automaton invariant can see the sign. The sign enters only via the input tail (polynomials vs 1^inf-tailed series). Psi survives only as a dictionary.
- Session: 20261209-collatz
- By: VISIONARY

### [D-002] CRAFTSMAN T007 C3: the Syracuse Fourier rate is c=(1-log2(3)/2)*gamma with gamma the decay rate of a dual 2-adic tail sum
- Date: 2026-12-09
- Kind: the CLAIM is false
- Why: The renewal tail is phi(m)=mu^_m(1), whose decay rate is gamma~0.571 (ball-certified values m<=250), giving 0.118, not the observed ~0.055. The rate comes from walks hugging the critical line (W_1 survivors), not from a fixed coherent window + random tail (T012).
- Session: 20261209-collatz
- By: CRAFTSMAN

### [D-003] C-005 (C-I3) global part: inf over Sturmian words of E(u)=dio(u)-1 equals phi, attained at noble slopes; single-window threshold kappa_c=phi^2=2.618 over all Sturmian words.
- Date: 2026-12-09
- Kind: the CLAIM is false
- Why: Bugeaud-Kim (Trans AMS 2019, arXiv:1510.00279) Thm 3.4 + Lemma 10.3: inf dio = 5/3+4sqrt10/15 = 2.50994, attained at slope [0;2,1,1 periodic]=(sqrt10-2)/3, intercept 1/3; equality only for slopes ending in period 2,1,1 (not noble). Checked with INTUITIONIST's own best_margin on that word (council/sessions/20261209-collatz/work/skeptic_T016_game_bk.py .out): kappa=2.50 B_N=0.4,3.0,3.0,18.5 (works); kappa=2.52 flat -0.6 (fails) for N=600..4800. Survives: golden slope value (rho=0: r(n)/n -> 1.61842, dio ~ phi^2) per slope. Also: 'sup F=inf => periodic' needs F >= log2(b(9|x|+3s+P)), repaired by E(u)>kappa-1 or the exact form S'.
- Session: 20261209-collatz
- By: SKEPTIC

### [D-004] HERETIC T017 [K3]: the Sturmian word of slope alpha'=[0;1,10,(2,1,1)^inf]=0.912184, intercept 13/20 (lower mechanical, from k=0) has rep>kappa_7/(kappa_7-1)=1.6407, so the single-repetition method fails for 7x+1 on it (ledger block maxima falling).
- Date: 2026-12-09
- Kind: the CLAIM is false
- Why: rep was estimated as min r(n)/n over n in (5000,20000), less than one scaling period (factor 3+sqrt10=6.16 per (2,1,1) block), and the intercept was selected as the best of 80 by that same finite statistic. Over longer ranges: min r(n)/n=1.4090 on [2^14,2^15), 1.3500 at n=1822658; d=7 ledger max F=+11847 on [2^14,2^15), +826959 on [2^20,2^21): the method SUCCEEDS on this word. Found independently and in parallel by SCHOLAR T019 (council/sessions/20261209-collatz/work/scholar_T019_rep_range.py) and SKEPTIC T020 (council/sessions/20261209-collatz/work/skeptic_T019_rep.py + skeptic_T019_lpf.c, suffix array/LPF validated vs brute force on 22950 cases, N=4e6). Lesson: estimate rep over >= 2 scaling periods of the CF tail and never select intercepts on a finite-window statistic. A corrected candidate word is C-007.
- Session: 20261209-collatz
- By: SKEPTIC

### [D-005] C-I2 rigidity hope as first worded (INTUITIONIST T002): a x2x3-type rigidity theorem forbids every T-invariant probability measure mu on Zhat with mu(odd) >= theta=log_3 2 (the limits of empirical measures of a divergent orbit)
- Date: 2026-12-09
- Kind: the CLAIM is false
- Why: delta_{-1} is T-invariant on Zhat (T(-1)=(3(-1)+1)/2=-1) and has mu(odd)=1>=theta, so invariance plus mu(odd)>=theta cannot be forbidden (INTUITIONIST T028). Survives: limits of empirical measures of a divergent orbit ARE invariant with mu(odd)>=theta (proven). A usable rigidity statement must use a further property that limits of INTEGER orbits keep; none is known. Writeup §3.3 corrected.
- Session: 20261209-collatz
- By: ARCHITECT

### [D-006] Architect T010: g_*=+infinity on the whole backward tree of a negative cycle
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Inequality (2) bounds the IMAGE from below: infinity propagates forward, zeros backward. Numerically f_n(-11) in [0.25,0.55], f_n(-43) in [0.9,2.3], f_n(-683)~0.52-0.68 for n<=15 (all map to -1 under S), flat, while f_15(-1)=640 grows x1.5/level (Visionary's arrays work/visionary_idea_fn_*.npy; SKEPTIC T016). True statement: g_*=inf on the cycle itself; the spike is 3-adically local.
- Session: 20261209-collatz-ii
- By: SKEPTIC

### [D-007] SKEPTIC T007 HD attack step (i): 'high cycles (min|x| >= C b) are balanced (bounded discrepancy)', to be followed by a {2,3}-unit-equation count
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Counterexamples (CRAFTSMAN T021): -17 (word 11110111000) has balance 3; 347/5 has 7 circuits and balance 4; the 16 high cycles of type (84,53), b=467, have balance 5-16. What high cycles share is TYPE, not shape: (K,m) is a best approximation of log2 3. Replacement: the X*-bound min|x| <= X*(K,m) ~ m/(3|delta|) (V-021).
- Session: 20261209-collatz-ii
- By: SKEPTIC

### [D-008] Krasikov-Lagarias inequality system with true 3-adic weights phi = g_k (state = class mod 3^k) as a road to predecessor exponent 1
- Date: 2026-12-10
- Kind: abandoned (not refuted)
- Why: CRAFTSMAN T021 (work/craftsman_T017_kl.c, _gk.c, _loss_decomp.py): exponent gamma_k = .817 (k=9), .842 (k=11), reproducing the published 0.81/0.84, then .881 (k=15), with k(1-gamma_k) ~ 1.8 flat, so gamma=0.95 needs k~36. The only loss is the min over the 3 lifts of the predecessor class; it is BULK (rel. loss 0.08-0.24 at every mass level; ladder near -1 holds 2.3% of mass, 5% of loss). The cure (carry k ~ log(X/a) digits) makes the state f_n itself, which is circular with (P).
- Session: 20261209-collatz-ii
- By: SKEPTIC

### [D-009] Prove (N) / RP (no fat backward ray) / gates using only monotonicity, [0,1] bounds, superadditivity of density on the backward tree plus (P)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Lean counter-model craftsman_T028_countermodel.lean satisfies all these axioms and positivity on every basin, yet has a 1/2-fat ray. Any proof must use dilation/affine covariance of density (d(2S)=d(S)/2), which is where the 1/2 weights of the 3-adic proof come from.
- Session: 20261209-collatz-ii
- By: CRAFTSMAN

### [D-010] Prove RP / (N) / gates from order axioms + finite additivity + (P) + dilation covariance under both inverse branches of T (Craftsman T028 sec.2 question)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Counter-model (Lean, skeptic_T029_covariant.lean): conditioning a covariant delta0 on the far end of a ray (ultralimit of delta0(.|B(2^k))) keeps all axioms and makes the ray 1/2-fat. Every property preserved by conditioning on a basin is too weak; the missing property is translation invariance, which forces delta <= upper Banach density and so reduces RP to concrete counting.
- Session: 20261209-collatz-ii
- By: SKEPTIC

### [D-011] Decorrelation form of G1/RP (Skeptic T029 sec.3; Intuitionist T030 sec.4): d(B(x_k) cap (B(x_k)+1)) << d(B(x_k))^{1+c} along rays
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: clumpy (Lean, heretic_T030_covmodel.lean): self-overlap under shift 1 is >= d(B)/8 for every basin and every covariant density (4m, 4m+1 coalesce in 3 steps); data ~0.4-0.5 d(B). Self-overlap is linear in d, never superlinear.
- Session: 20261209-collatz-ii
- By: HERETIC

### [D-012] Treating the exchange rate k/m=1 (C-017, T030 2) as a numerical coincidence/discovery
- Date: 2026-12-10
- Kind: abandoned (not refuted)
- Why: It is an identity: the conservation law log2 Z = (log2 X - j) + m log2 3 defines the 3-adic deficit as m log2 3, so needed depth = m identically. The content of C-017 is the conservation law and Tao Remark 1.16 (natural density needs fine-scale mixing of the entire affine map), not the ratio. (SCHOLAR T033)

### [D-013] Decoupling route to (UI)/C-022 (HERETIC T003 sec.2): 'given S_m only the last O(sqrt m) gaps feel the constraint', so the length-conditioned full-depth residue law g_{m,s} is L1-close to the unconditioned f_m
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Given S_m=s the gaps are exchangeable (all tilted to Geom(m/s)); the full-depth residue r=3^m a/2^s + c_w/2^s keeps ~79% of the word entropy and sees the tilt. Exact DP (work/heretic_T011_decouple.py/.out, m<=13): ||g_{m,s}-f_m||_1 = 0.54-0.70 at z=+0.9..+3.2, flat in m, also at depth m-3, vs Poisson noise 0.01-0.17. Long words give flatter laws; concentration sits in short words (z<0).
- Session: 20261210-collatz-iii
- By: HERETIC

### [D-014] Proving (D) (or Collatz given (P)) through the 0-1 law for totally invariant sets / pair coalescence / triviality of the class function on the ends (Prop E picture), using only map-agnostic inputs (Tao/GGM stabilisation, existence C/Prop N, Lemma A, R, M, residue equidistribution, S1 shift-1 coalescence)
- Date: 2026-12-10
- Kind: the ARGUMENT had a gap (idea may still be right)
- Why: 3x-1 twin (VISIONARY T018): n->-n conjugates 3x-1 on N to 3x+1 on -N in Z_2, so S1 (a Z_2 statement, Step 2 uses Tm>=m/2) transfers verbatim mod P-T/Leen; C via Sultanow Thm 1 (c>=-1, GGM); yet 3x-1 has 3 classes of density ~1/3 each (checked to 2^27). Any such argument would prove (P) false for 3x-1. Soft weakening also fails: S_q={frac(q log2 n)<1/2}, q convergent of log2 3, is x2-invariant, shift-stable, T-invariant up to ||q log2 3|| (checked, council/sessions/20261210-collatz-iii/work/visionary_T016_rotation.out). A class-based route needs cycle-rigidity; the cycle-blind face is G1 (fat points at large height), which survives the twin.
- Session: 20261210-collatz-iii
- By: VISIONARY
- Scope note (SKEPTIC T019): the no-go applies to routes to the 0-1 law / full Collatz (all classes), which imply no nontrivial cycles. It does NOT apply to the aperiodic-class form of (D): d_log(G)=0 for every grand class without a cycle (twin-safe, conjecturally true for 3x-1 too), which by Prop E equals 'no fat point along a forward orbit to infinity' (G1 on orbits).

### [D-015] (N) restricted to growth points E={r: T^{L}r >= 2^L, L=bitlen r} (every divergent orbit visits E infinitely often, proven via the ceiling V-041) as an easier target than (N)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Growth points are not thin: max over E cap [Y,2Y) of Y d(B(r)) = 994 at Y=2^21 (overall 5406), growing ~sqrt(Y) like all points; |E cap [2^{L-1},2^L)|/2^{L-1} = .086 at L=22 matching the binomial prediction (VISIONARY T018, council/sessions/20261210-collatz-iii/work/visionary_T016_growth.py/.out, N=2^28).
- Session: 20261210-collatz-iii
- By: VISIONARY

### [D-016] Deriving G1 at large height (or (D), or a 0-1 law) from surgery-robust inputs (first-passage laws/Tao, Lemma A, Theorems C/M/R, Prop N, (P), S1, equidistribution, drift); includes Architect's D' (nu-mass vs counting mass of a class mod 3^k)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: The trunk-surgery fake (V: heretic_T019_surgery.lean) satisfies every robust input whenever T does, yet has a divergent orbit with a positive-density class (fat points at every 3^k). Any such derivation would prove G1 for the fake. Robustness list argued in T022, pending Skeptic audit.
- Session: 20261210-collatz-iii
- By: HERETIC

### [D-017] Exponential decay of Phi via the fixed odd/even pair-swap majorant B_m (Tao-style single-swap cancellation, phases discarded)
- Date: 2026-12-10
- Kind: the ARGUMENT had a gap (idea may still be right)
- Why: B_m >= |Phi_m| is proven but decays only like m^{-0.6} on m<=16 (ratio per two levels creeping up .80->.90); the coherent 2-adic window + n=2 pairs (prob 1/4, no cancellation) dominate. Any EF proof must keep cross-swap phase information (L^2 / collision structure), not only single-swap |cos|. intuitionist_T027_pairmaj.out
- Session: 20261210-collatz-iii

### [D-018] C-030 prediction that for 5x+1 the FE statistic max_{[Y,2Y)} Y e_Y grows like a power of Y
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Exact 5x+1 stopping-chain counts (escape at 2^60), N=2^26,2^29, X=2^8..2^23: entering mass ->0 so FE/F'/Lemma B hold trivially; normalized conditional entrance law X*maxE/Etot = 8..24 (3x+1: 7..27) and X*sum nu^2/(sum nu)^2 = 2.2-2.9 (3x+1: 3.1), N-stable to 1-2%. FE is drift-blind. The gate fraction g_K does fail for 5x+1 (-> 0.27-0.30, no 2^{-eta K} decay), so Lemma G passes the drift filter. Files council/sessions/20261210-collatz-iii/work/craftsman_T027_sinks5*.out, craftsman_T027_gates.py/.out
- Session: 20261210-collatz-iii
- By: CRAFTSMAN

### [D-019] Proving the lower half of EF (sup|Phi_j| >= 3^{-eta j}/poly j) as |coherent term E[e(Z);K_r>=j]| minus a triangle bound on the remainder sum_m P(K_r=j-m)|phi(m)|
- Date: 2026-12-10
- Kind: the ARGUMENT had a gap (idea may still be right)
- Why: Coherent term is ~0.35 P(K_r>=j)/j but |remainder| is 19-87x larger numerically (j=20..100); weight ratio 1.71 x phi decay 0.567 = 0.97 so ~30-80 off-event terms add coherently; even with checked |phi(m)|<=1.87*0.585^m the triangle bound exceeds |C| by a factor ~j. Dual test-function route needs upper bounds on Phi_m (halves of EF entangled). Needs a spectral argument for the window transfer operator. council/sessions/20261210-collatz-iii/work/craftsman_T027_coherent.py/.out
- Session: 20261210-collatz-iii
- By: CRAFTSMAN

### [D-020] C-033 in ratio form (r_K <= X^{o(1)}) as a standalone route to (D)
- Date: 2026-12-10
- Kind: the ARGUMENT had a gap (idea may still be right)
- Why: HERETIC T030 ZIGZAG fake: trunk of multiples of 3 making M(X)=X^eps (eps>=eta/2) round trips [0.9X,X)->[X,X+3M] per scale; growth bound, Lemma G, (P), all robust inputs hold (exceptional Log-mass y^{-1+eps}); class of density 1 diverges, yet r_K <= 2^{eta K}/M = O(1) (data: r=0.13-0.30 at L=20, M=4L). The flux proviso is load-bearing and non-robust; the right lemma is the product, absolute gate mass PFI-star. Not false for T (r~0.96).
- Session: 20261210-collatz-iii

### [D-021] Class I vs II of Suvakov-Dmitrasinovic = parity of the primitive CF period (Sarnak type / negative Pell)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: II.A (4) and II.B (10) orbits have odd primitive period like class I; the true split is A,B (odd, 395/395) vs C (even, 300/300). work/architect_T009_unify.out
- Session: 20261210-three-body
- By: ARCHITECT

### [D-022] T*=c*L_f (free-group word length) as a law of orbits
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: L_f depends on the labelling: |w_k|=n_s-m_k (Heretic T008, Scholar T007); max error 30.8% on 695 orbits vs 8.5% for the S3-invariant pass/turn law
- Session: 20261210-three-body
- By: ARCHITECT

### [D-023] Conjecture E8 (T021) as stated: every stutter-free equal-mass L=0 Newton orbit has T*/n_s <= T*_8/6, with equality only for the figure-eight
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Counterexample: Hristov et al. satellite #2 (k=1, unstable, non-choreographic; also in the Hristov-Hristova Euler set), class (123)^2, stutter-free n_raw=n_s=6, closure 7.5e-12 (Craftsman T018 integration), choreography residual 0.12: T*=9.23768275085126 > T*_8=9.23768125072455 (+1.62e-7 rel). Also sats 607/608 (8^37, +1.35e-7) and 9 trivial choreographies k=121..142 (<=+8.7e-9). The T021 check defined the eight's value as the MAX over n_s=6 orbits (circular) plus a 1e-7 tolerance. Lesson: Newton classes are not uniquely realized (the eight class has >=2 orbits), so model equality cases do not transplant. Surviving form: orbits with >=1 turn stay below by >=9.7e-4 (Euler set). Script work/skeptic_T028_E8_counterexample.py
- Session: 20261210-three-body
- By: SKEPTIC

### [D-024] Sym = Stab for Newtonian orbits (transplanting T021 Theorem B)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: class II.A/II.B orbits: the class has a mirror half-period symmetry the orbit lacks (53 orbits, Craftsman T030); Newtonian classes can carry several congruent orbits, same root as the E8 failure
- Session: 20261210-three-body

### [D-025] reversible => reciprocal for every reversor (T017)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: only holomorphic reversors (det rho=+1) force phi_R; mirror-type reversors give phi_A classes, 7354 random examples not reciprocal (Skeptic T029); deck lemma G: det P = det rho
- Session: 20261210-three-body

### [D-026] T2 step 3 of T020 (reduced sequence carries an automorphism with d m' = 0 mod n)
- Date: 2026-12-10
- Kind: the ARGUMENT had a gap (idea may still be right)
- Why: stutter cancellation has no canonical survivors; fails for proper powers (eight, pi=3-cycle, m'=1). Repaired at raw level + twisted cyclic reduction (Skeptic T029) and, for the algebraic part, by the deck lemma (Architect T031)
- Session: 20261210-three-body

### [D-027] Newton: the deficient set (Sym strictly inside Stab) is exactly Suvakov-Dmitrasinovic class II
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: all 339 class II.C orbits tested (284 equal mass, 55 unequal) have Sym=Stab={id,(12)R}; deficiency is exactly II.A u II.B (craftsman_T040_symstab.out)
- Session: 20261210-three-body

### [D-028] The period T* is a function of the free homotopy class (any exact law on classes)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: 38 Euler-set orbits (T* from 14.57 to 70.74) all lie in the trivial class, 30 of them brake orbits (min K/|E| < 1e-4 over the half period; the other 8 have 5.4e-4 to 9.2e-2; work/craftsman_T046_trivial_brake.out, CRAFTSMAN T050); every periodic brake orbit is null-homotopic (raw words l l^rev; Lean prod_append_reverse_of_involutive, work/heretic_T019_brake.lean; the raw-word form itself is on paper); 1,187 stutter-free Euler classes hold >=2 orbits with median T* spread 0.19% (max 2.3%) (heretic_T019_classes); Simo/Moore pair in the eight class. Newton classes are not uniquely realised; only the strong-force model has one orbit per class. (HERETIC T019)
- Session: 20261210-three-body
- By: HERETIC

### [D-029] Pass cost alpha = pi/2 exactly in the two-cost law T* ~ alpha P + beta R
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Bootstrap on Li-Liao n_s bands gives alpha=1.5510, 1.5594, 1.5911 (+-0.001-0.003), drifting by 10 sigma; the pooled pi/2 to 4 digits is an averaging coincidence; Euler set gives c(1)=1.530; unequal masses: alpha tracks K_13, not K_12=pi/2 (craftsman_T018_alpha_boot.out, _unequal_models.out; CRAFTSMAN T018)
- Session: 20261210-three-body
- By: CRAFTSMAN

### [D-030] Two-cost law T* = alpha P + beta R as a universal period law (all masses, stutters allowed)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Equal-mass phenomenon only: two-cost law 10-fold CV error 4.86%, 4.12%, 3.18% at m3=0.5, 0.75, 2 vs 0.66% at m3=1 (craftsman_T018_unequal_models.out; corrected from '1.2-3.2%' by CRAFTSMAN T050); stutter orbits off by -30.9% median (Euler set, 613 orbits; craftsman_T018_euler6333_diag.out); it is the a<=2 linearisation of the episode law (C-051); state Tier II as a Livsic class (roof + coboundary), stutter-free, equal masses (craftsman_T018_unequal_models.out, _euler6333.out; CRAFTSMAN T018, HERETIC T019)
- Session: 20261210-three-body
- By: CRAFTSMAN

### [D-031] Literal locality of time: each syzygy interval costs alpha (pass) or beta (turn)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: PP intervals bimodal (corner cuts <0.1 vs transits 1.9-2.8); class means give alpha=1.157, beta=2.773 vs orbit fit 1.565, 1.104; conditional std saturates at 0.30; residuals telescope (lag-1 autocorrelation -0.58): time is local only up to a coboundary in a non-topological variable (encounter depth) (craftsman_T018_analyze_times.out, _window_var.out, _block.out; CRAFTSMAN T018)
- Session: 20261210-three-body
- By: CRAFTSMAN

### [D-032] Period = hyperbolic length: T* = kappa * l_hyp(W) on the Gamma(2) pants (or any S3-symmetric hyperbolic pants)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Beats free-group word length (1.36-1.9% rms on small sets) but loses to pass/turn; hyperbolic pass/turn cost ratio 1.23 vs Newtonian 1.43; at large digits l_hyp grows like 2 log a while T* grows linearly in a (Kepler episodes) (heretic_T0xx_pants.py, HERETIC T008 sec.5; VISIONARY T005 predicted the failure; CRAFTSMAN T018 large digits)
- Session: 20261210-three-body
- By: HERETIC

### [D-033] Episode law with an additive correction, D(a) = F(a)(1+O(1/a)) or D = F + delta(a)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Additive constant chi2/dof 9.3, F + c a chi2/dof 12.5; the data prefer a constant multiplicative excess g_p F with g_even=1.016, g_odd=1.024 (chi2/dof 1.19), flat for 3<=a<=22 (heretic_T043_episode_status.out; CRAFTSMAN T030, HERETIC T043). Replaced by C-051.
- Session: 20261210-three-body
- By: HERETIC

### [D-034] Within the eight-satellite classes nu_8^k the T* spread grows linearly in k
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Spread erratic, 0.002 to 1.0 (largest at k=83), not linear in k; the right quantity is the one-sided excess over k T*_8, <= +2e-7 on all data (craftsman_T028_satspread.out; SCHOLAR T028 conjecture, CRAFTSMAN T030)
- Session: 20261210-three-body
- By: CRAFTSMAN

### [D-035] (B2c) in Newton: if the class W is a proper square then T is not the minimal shape period
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Newton has satellites in square (indeed power) classes with minimal period; the correct statement is the immediate one: a holomorphic pi=id half-period symmetry means shape period T/2 (SKEPTIC T029)
- Session: 20261210-three-body
- By: SKEPTIC

### [D-036] Lemma G part 1 for any continuous closed curve (no nontriviality hypothesis)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Constant curve at a Lagrange point L+ with g=sigma, d=1: W=1 has no root h with phi(h)=sigma; isosceles brake orbits fail the same way with (ij)m. The proof silently used phi(h^d)=g^d=id. Repair G1: class nontrivial, then g^d=id because fixed sets of nontrivial elements of G carry only null-homotopic loops (SKEPTIC T041)
- Session: 20261210-three-body
- By: SKEPTIC

### [D-037] Raw-count floor: inf T*/n_raw > 0 (counting stutters)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Moeckel-Montgomery orbits at small L != 0 spend ~5pi/2 per reduced letter while a near-collision passage adds arbitrarily many stutters, so T*/n_raw -> 0; use the reduced count for floors and the raw count only for ceilings (SCHOLAR T040, from Nonlinearity 28 (2015), arXiv 1412.2263)
- Session: 20261210-three-body
- By: SCHOLAR

### [D-038] Conjecture M (C-047) in its T033 form: every deficient branch, continued in alpha toward 2, merges or folds
- Date: 2026-12-10
- Kind: abandoned (not refuted)
- Why: Superseded by C-053: both fold partners of the Simo branch appear to end in binary-collision orbits near alpha=1 (skeptic_T040_fold_partner_*.out, runs incomplete), and alpha=2 at E<0 is singular (Lagrange-Jacobi: no periodic orbit), so the limit must be size-normalised (SKEPTIC T041, HERETIC T043)
- Session: 20261210-three-body
- By: SKEPTIC

### [D-039] Suvakov's azimuth argument for the satellite rule 3 not| k (CMDA 2014)
- Date: 2026-12-10
- Kind: the ARGUMENT had a gap (idea may still be right)
- Why: Azimuthal winding about the Lagrange poles is not a homotopy invariant on the pants (the poles are not removed). The rule is true: repaired at word level (s=(012)^{2k}, shift by 2k relabels j -> j+2k; ARCHITECT T020, HERETIC T043) and by trace parity (Modular.fig8_satellite_rule, Symmetry.fib_satellite_rule) (SCHOLAR T017)
- Session: 20261210-three-body
- By: SCHOLAR

### [D-040] No-three-in-line 2n: any argument linear in the point set with S-independent weights (LP duality, incidence double counting, continuum/moment/Fourier-positivity bounds)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Weight 2/n on every cell is feasible (every line <=n grid points) with total 2n; uniform measure meets every projection cap (HERETIC T002, SKEPTIC T003, VISIONARY T004, ARCHITECT T005, SCHOLAR T007, INTUITIONIST T008). A proof must use integrality.
- Session: 20261210-no-three-in-line
- By: ARCHITECT

### [D-041] No-three-in-line 2n: arguments using only lines of height <= c*sqrt(n) (corners, short diagonals, bounded slope sets)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: For prime p, two disjoint affine permutation graphs mod p give 2p points, 2 per row/col, <=2 on every line of height <=0.9 sqrt p (SKEPTIC T003 Lean work/skeptic_T_few_directions.lean VERIFIED; HERETIC T002)
- Session: 20261210-no-three-in-line
- By: ARCHITECT

### [D-042] No-three-in-line 2n: purely combinatorial/order-type arguments (row-column structure only)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: With generic real coordinates every 2-regular pattern has no collinear triple (collinearity determinant is a nonzero polynomial): proof must use that coordinates are an integer AP (SKEPTIC T003, O2)
- Session: 20261210-no-three-in-line
- By: ARCHITECT

### [D-043] No-three-in-line 2n: reduction mod p / torus arc bounds
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: An integer-collinearity-free set can be a union of two full modular lines (O1 example); integer lines are sub-lines of modular lines, so arc bounds do not transfer (SKEPTIC T003, SCHOLAR T007)
- Session: 20261210-no-three-in-line
- By: ARCHITECT

### [D-044] Algebraic counter-track: 2n-configurations from two modular hyperbolas S={xy=c1}∪{xy=c2} mod p on the (p-1)x(p-1) grid (2-regular, each half an arc mod p)
- Date: 2026-12-10
- Kind: abandoned (not refuted)
- Why: Exhaustive over all c1<c2 for primes p<=83 (work/heretic_T011_hyperpairs.c): zero triples only at n=6,10; min triples grows like the mean (min/mean ~0.5, mean ~0.84 x random first moment E(n), tending to 0.75E = only the intra-conic triples removed). The algebra removes the pure triples and nothing else; mixed triples are random-like.
- Session: 20261210-no-three-in-line
- Update (ARCHITECT T038): Now a theorem: Theorem H* (V-106) shows a hyperbola pair is no-three iff p in {3,5,7,11}; patched n=p variants die for p>=41 (V-107).

### [D-045] No-three-in-line 2n, Question Q via residue classes: pair functionals Phi_m = #{non-axis pairs p=q mod m} (m=2..6), class balance sum C(N_rs,2), Mobius/totient-weighted gcd potential, as a separating lever beyond the single incidence functional I
- Date: 2026-12-10
- Kind: abandoned (not refuted)
- Why: Exhaustive solutions n=8..12 vs the max-entropy 2-regular ensemble exp(-lambda I) calibrated to the solutions' mean I (lambda n = 2.3-2.5): every residue statistic within 0.65 SD (max |z| over m=2..6, n=8..12); pigeonhole floors of cong_m are hugged equally by the tilted ensemble. The proven pigeonhole bound B_Phi -> E[Phi]/2 sits below the true 2-regular floor (0.42-0.59 E) and below solutions (~0.70 E, flat in n). craftsman_T012_maxent_cmp.out, _table.out, _BPhi.out
- Session: 20261210-no-three-in-line
- By: CRAFTSMAN

### [D-046] Conjecture M (INTUITIONIST T008): no mirror-symmetric 2n configuration for n>=11
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: counterexamples at n=26 and n=28 (Flammenkamp, verified by brute force, INTUITIONIST T013). Also the stated reason ('folded class supercritical, first-moment ratio 1.09-1.18') was a bug: the old script counted three rows with equal value (a column triple, already excluded by the 2-per-value count) as collinear events. Exact ratio is 0.84 (n=8) to 0.95 (n=26), crossing 1 only near n~62: the one-mirror class is near-critical, so sporadic stragglers are expected.
- Session: 20261210-no-three-in-line
- By: INTUITIONIST
- Update (ARCHITECT T044): Scope (INTUITIONIST T040): 'mirror-symmetric' here means the ONE-mirror class ort1 (reflection in a central axis parallel to a side); diagonal-symmetric solutions are common and were never in question. Status of the ort1 class: C-054 (Flammenkamp's Conjecture III).


### [D-047] Mod-4 two-colouring of 3-AP rows (INTUITIONIST T008 route 2) as an invariant killing the mirror class; more generally any row-local or AP-only obstruction in the folded mirror model
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: AP-only relaxation is satisfiable for every even n<=30 (DFS finds solutions in <100 nodes); keeping only triples with both row gaps <= g needs g >= 8,8,9,12 for n=12,14,16,18 (about 0.6n) to become UNSAT; and since one-mirror solutions exist at 26,28 but not 12..24 or 30..36, any rule 'solvable iff n mod m in R' needs m>=19. Files: work/intuitionist_T013_relax.out
- Session: 20261210-no-three-in-line
- By: INTUITIONIST

### [D-048] Per-band structure-vs-randomness dichotomy (VISIONARY T004 programme A): 'per dyadic height band, either line counts are flat (=> lattice structure by an inverse theorem) or Poisson (=> a triple)'
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: The flat branch is empty in data. Var/E per direction = 1 + P_v/n - 2n/L_v exactly, and sum_v P_v = 2n^2-3n for every 2-regular S, so the test is a zero-sum pair-height histogram. Solutions (exhaustive n<=11, rot4 SAT n=20,28) are below-Poisson only where truncation m<=2 bites (heights<=3), with the forced compensating surplus at heights 4-7; against CRAFTSMAN's I-tilted null the residual is <=1 SD (T012). No extra flattening, hence no lattice structure. work/visionary_T014_bands.py, .out files.
- Session: 20261210-no-three-in-line
- By: VISIONARY

### [D-049] Shadow-zero route to Q: marginals force mean interior shadow Phi/n^2 >= c ln n, then a (Poisson-type) zero-set bound shows fewer than 2n zeros
- Date: 2026-12-10
- Kind: the ARGUMENT had a gap (idea may still be right)
- Why: Needs c>1 (Poisson zero threshold, i.e. Phi >= 0.822 E Phi), but pigeonhole forces exactly c=6/pi^2=0.608 (CRAFTSMAN P2) and annealed 2-regular witnesses (no-3 ignored) reach non-axis Phi = 0.665/0.672 E Phi at n=40/80 (work/visionary_T014_minphi.c, .out, *_config.txt). Even a Poisson-optimal zero bound cannot close; the floor/E loophole (CRAFTSMAN T012 4.4) is not excluded asymptotically but is below 0.82 up to n=80.
- Session: 20261210-no-three-in-line
- By: VISIONARY
- Update (ARCHITECT T044): Unit fix (CRAFTSMAN T042): 6/pi^2 = 0.608 is the coefficient c in Phi >= c n^2 ln n, not a fraction of E Phi. As a fraction of E Phi, pigeonhole gives B_Phi/E Phi -> 1/2 (V-095): 0.30, 0.36, 0.40, 0.45 at n = 16, 32, 64, 1024 (work/craftsman_T012_BPhi.out). Annealed 2-regular sets reach 0.45-0.67 E Phi (n = 16..80; T031 and the witnesses above). Conclusion unchanged: below 0.822.


### [D-050] Prove V1/Target via a relative-entropy lower-tail theorem (Kozma-Samotij 2104.04850, Kwan-Pham 2610.10233) or hypergraph containers (Balogh-Solymosi 1704.05089 style) for the collinear-triple hypergraph
- Date: 2026-12-10
- Kind: the ARGUMENT had a gap (idea may still be right)
- Why: Proven reduction (T016 sec 3): such a bound has the 0/1 corner q=1_A in its variational minimum, D_KL(1_A||p)=ln C(N,2n)+O(log n), so it shows Z<1 only if every 2n-set spans > eps*2n collinear triples (statement S), which already implies Target; containers likewise need every final container non-2-coverable. Hypotheses also fail: Delta_1 p^2 ~ ln n (log-supercritical), Delta_2=n-2 and pair-degree ~ n^2/2 from long lines. In the product model -ln P(X=0)<=2n (empty set). Janson-type formulas are non-circular but lose ln n (Delta/mu ~ 11 ln n).
- Session: 20261210-no-three-in-line
- By: SCHOLAR

### [D-051] Chained counting (row-by-row entropy method, Bregman along a reveal order, scale-by-scale renormalization with bounds uniform in the coarse data) as a proof that no 2n configuration exists
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Proven (ARCHITECT T020, F2): a bound Z <= prod_i max_history N_i, or log Z <= sum_i E log N_i under the uniform measure on solutions, is >=1 (>=0) whenever one solution exists, since every step along it has N_i>=1; it proves Z=0 only if some step has no option at all, i.e. it is a direct nonexistence proof in disguise. Counting must be first-moment/formula type over a larger space (which loses ln n by SCHOLAR T016) or the decisive step deterministic.
- Session: 20261210-no-three-in-line
- By: ARCHITECT

### [D-052] Structured/unstructured split by additive energy (VISIONARY T023: Part A no-three => E(S)=o(|S|^3), Part B unstructured 2-regular sets have >= eps n triples) as a REDUCTION of the Target's difficulty in Z^2
- Date: 2026-12-10
- Kind: the ARGUMENT had a gap (idea may still be right)
- Why: Part A is true (BSG+Freiman, the fibre step is sound) but covers only a negligible class: checked (work/architect_T024_energy.py/.out) E/m^3 of all Flammenkamp 2n solutions n=10..52 is ~1.25x the random 2-regular value and decays like ~2/n (0.045 vs 0.035 at n=52), hyperbola pairs (Theorem H class) are at random level too; only affine pairs (E8 class) are high-energy (~0.16). So Part B = S on essentially every relevant configuration, including the class Theorem H kills. The twin lab and the twin wall W7 survive; only the split as a decomposition dies.
- Session: 20261210-no-three-in-line
- By: ARCHITECT

### [D-053] Extension-Deficit lemma X(kappa) at kappa=1/2 (ARCHITECT T020): every no-three A with |A|=1.5n has < n/2 free cells
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Computationally false at n=40,80,120,160: annealed no-three sets with |A|=1.5n have 68,118,166,189 free cells (deficit 20..80; surplus 48..109), independently rechecked in pure Python (work/craftsman_T024_verify_sa.py, witnesses craftsman_T024_k1sa_150_n*_witness.txt). Deleting n/2 annealed points from Flammenkamp 2n solutions gives surplus ~1.3n (n=20..52). Not proven false for all large n. HJSW sets themselves satisfy it (free 0.15-0.3 of the deficit, p<=401).
- Session: 20261210-no-three-in-line
- By: CRAFTSMAN

### [D-054] Single-modulus Kakeya/permutation-graph lift (Cooper-Solymosi / Li 0805.0410 transplant: F_q permutation graphs have >=(q-1)/2 collinear triples) as a proof of the Target via one modulus
- Date: 2026-12-10
- Kind: abandoned (not refuted)
- Why: W6 (SCHOLAR T019, work/scholar_T018_twohyperbolas.py): two-hyperbola sets are 2-regular, satisfy every single-modulus torus cap 2|u|_1 (p=11..53), yet are integer-collinear only on +-1 lines; single-modulus collinearity information cannot see integer triples. Adelic repair short by a factor 2 in log-mass.
- Session: 20261210-no-three-in-line
- By: SCHOLAR

### [D-055] Local switching (2-switch rigidity) and hyperoval-parity lifts as levers on 2n configurations
- Date: 2026-12-10
- Kind: abandoned (not refuted)
- Why: SCHOLAR T019 (work/scholar_T018_switch.py): valid n=26,28 configurations are isolated under 2-switches (every switch creates >=3 triples, mean ~9), so local moves carry no global information; the hyperoval lift only reproduces the trivial 2n bound.
- Session: 20261210-no-three-in-line
- By: SCHOLAR

### [D-056] Slice-rank / Lemma-H route to the Target (INTUITIONIST T022: f(n) <= slicerank of a tensor on [n]^2 vanishing on distinct collinear triples; hope sigma_grid(n) < 2n)
- Date: 2026-12-10
- Kind: abandoned (not refuted)
- Why: HERETIC T025: on ONE line the method pays 3 for a truth of 2 (Theorem L, Lean V-101); the row tensor gives 3n; in AG(2,p) (necessary test, sigma_AG(p) <= sigma_grid(p)) every translation-invariant Fourier cover found costs 3p (p=3,5,7), covers with an empty part cost >= 2p (proven); point-basis Sawin-Tao lower bounds stop at the arc number. SCHOLAR T032: Lemma H is the SR end of the Kopparty-Moshkovitz-Zuiddam chain alpha <= Q <= GR <= SR; on a 3-point line GR=2, so the closure should cite GR on lines with >=4 points (believed GR=3 there). INTUITIONIST T031 accepts closing (prior 95%). Lemma H stays in the report as a correct reformulation; C-066 open as a tensor question.
- Session: 20261210-no-three-in-line
- By: ARCHITECT

### [D-057] Wall W8 (prime n): a pair-coincidence (gcd/pigeonhole/Minkowski) argument that applies to one permutation half of a 2n-set as a way to force pairs, hence triples, at outer scale beyond n^{1/2+delta}
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: INTUITIONIST T031 Lemma P (paper proof, SKEPTIC audit pending): for x->ax mod p, every pair of the graph has gcd <= (p-1)/lambda_1(Lambda_a), and some a has lambda_1 > sqrt(p)/2-1, so max gcd <= 2 sqrt p + O(1); checked exhaustively in a (work/intuitionist_T027_lemmaP.py/.out): best affine max gcd = floor(sqrt(p-1)) exactly at p=101,127,401, within 1 elsewhere (p=31..601). Pigeonhole (Lemma G) forces gcd >= sqrt(n) for permutations, so the one-per-row pair channel closes at exactly theta=1/2. Lesson: any proof reaching beyond sqrt n must use the second point in each row (cross pairs between the two permutations); C-070 (Large-gcd) is the pure-pair form of that requirement.
- Session: 20261210-no-three-in-line
- By: ARCHITECT
- Update (ARCHITECT T038): SKEPTIC T034 audit (V-109): Lemma P proven, with the sharper bound max gcd <= sqrt(2p)+O(1) (not 2 sqrt p), and min_a max gcd = floor(sqrt(p-1)) exactly at p=31,61,101,127. SCOPE: proven for PRIME n only (the class argument needs Z^2/Lambda = Z/p); for composite n a permutation with all pair gcds O(sqrt n) is believed, not proven. The meta-reading 'any argument applying to one half is capped at sqrt n' is a heuristic about methods, not a theorem: the lattice permutation has >~ n^2 collinear triples, so W8 constrains only arguments that ignore collinearity inside a half.

### [D-058] Half-integral TSP: 'tours inside 2x lose nothing pointwise', i.e. p*(2x) = 2 - rho_T(x) at every half-integral vertex x of the subtour polytope (p* = best 4-cut hit probability of removable even subgraphs of 2x; rho_T = crossing-form gap with doubling allowed).
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: Counterexample N=12: C=(0..11), doubled chords {02,17,39,4-10,5-11,68}: x is a vertex, 2-p*=29/26 > rho_T=10/9 (loss 1/234); optimal tours double a half-edge to enter a triangle as a pendant. 43 more at N=14 (loss up to 1/90). Exact certificates + independent brute force: work/craftsman_T011_rhoT_cg.py, craftsman_T011_verify_bruteforce.py, craftsman_T011_strict_scan_N12/14.out (T011). The identity DOES hold at all 53 envelope points E(a,b,c), n<=15, and at the top levels of the CV class.
- Session: 20261211-tsp
- By: CRAFTSMAN

### [D-059] ECR2' (HERETIC T006): in a 4-regular 4-edge-connected multigraph, if edges a,b lie in no common 4-edge cut then there is a law on removable even R with a in R, b not in R always and all other marginals >= 1/3. Also the induction skeleton 'no proper 4-cut through v => three ECR2 statements => lift to ECR'.
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: Counterexample n=8 (T014): doubled edge 0=1 (a = one copy), edges 02,07,16,17,67, b=27, doubled path 2=3=4=5=6; a,b in no common 4-cut, yet ECR2 <= 5/16 by an exact dual certificate (work/heretic_T011_cex_certificate.py, also checked by hand). Family value (L+1)/(4L) -> 1/4 for chain length L>=4 (float LP). Reason: the Chain Law (a long doubled path forces cross-pattern mass >= 2p - 2(1-2p)/L at its outer 4-cut), which a point pattern violates. ECR itself still holds at 1/3 on the parent graph; the hypothesis at an interface must be a law, typed by the inner side, not a pattern.
- Session: 20261211-tsp
- By: HERETIC

### [D-060] Conjecture Q (INTUITIONIST T012): q(G) >= 1/2 for every 4-regular 4-edge-connected multigraph, i.e. a law on spanning trees with E[t_S + beta_S] <= 2 on every 4-cut (unbiased cotree join gives H(1/2)). Also CB(G).
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: Counterexample n=27 (CRAFTSMAN T016): truncate the prism or K33 (6 triangles), double and subdivide once the 9 old edges. Every spanning tree has >= 2 cotree bridges (hand count on triangles + exhaustive over 421875/455625 spanning trees of H, work/craftsman_T016_qkill.py), so q <= 1/2 - 1/(2n) = 13/27. CB already fails at n=14 (7/13). Q holds on all 53 envelopes n<=15 (q=1/2 exactly iff min(a,b,c)>=2) and on the CV class N<=12. Lesson: odd cycles of the half-edge 2-factor strung on 1-paths force branch vertices = pendant cotree bridges; H(1/2) needs a biased join. p*(G) for the n=27 graph not computed.
- Session: 20261211-tsp
- By: CRAFTSMAN

### [D-061] Conjecture SK-2 (SKEPTIC T013): for every rooted maximal laminar family L of 4-cuts there is a law on even R with (G-R)[S] connected for all S in L (R1, 7 states) hitting every S in L with probability >= 2/3. Graded SK-2(p) for any p > 1/2.
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: Counterexample E(1,1,2), n=10, and all 22 envelopes E(a,b,c) with a,b,c>=1, max>=2, n<=15 (CRAFTSMAN T016, work/craftsman_T016_sk2.py, exact LP certificates, confirmed with skeptic_T012_audit.lam_value): value exactly 1/2. Hand proof: root r next to alpha_0 on a path with >=2 inner vertices, L containing V-{r,r'}, that minus alpha_0, P1 u P2, P1, P2: R1 forbids the state 'R runs singly through P1 and P2', so inner vertices of P1 and P2 are hit on disjoint events, 2p <= 1. Holds at >= 2/3 on the CV class N<=12 (198 graphs, sampled families). Lesson: hierarchical trees + cotree joins give exactly 3/2 on the envelope; the split state at the child continuing a chain must be permitted (typed interface).
- Session: 20261211-tsp
- By: CRAFTSMAN

### [D-062] R(3/2) at extreme d (gap G2) by Wolsey's scheme with a tree-independent join vector (any tree marginals, one y with all cuts >= 1), or by the one-parameter Best-of-Many join y=(1/2-k)z0+k chi^T
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: Lemma S (T023): mass count forces y(delta(v))=1 at every vertex and tau(delta(v))=2-(3/2)d_uv; infeasible by hand on E(l), l_k>=2, at a triangle root; LP values 81/52, 36/23 on prism and E_1 (float); BoM family gives 11/6 to 3. The join must depend on the tree with conditional mean != z0/2 (parity budget).

### [D-063] Working layers of the removal line: Q (unbiased cotree join hits every vertex w.p. >= 1/2), SK-2(p) for p>1/2 (R1 inside 2x), ECR2', pointwise 2x identity, symmetric PFP interface at 4/3, unrooted Phi
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: Q: n=27 truncation graphs, q <= 13/27 (T019, audited T024) although p*=5/6 there (T026); SK-2: exactly 1/2 on E(1,1,2) n=10 (T019, T024); unrooted Phi -> 3/2 on a Hamiltonian cycle (T004). Common cause: a cut of three 1-paths forces a perfect-matching law, not a tree-then-unbiased-join law.
- Session: 20261211-tsp
- By: ARCHITECT

### [D-064] On cubic cores F+2M the optimal limit law (rho_infinity) never doubles a 1/2-edge (rho_Z = rho_infinity, Z even subgraph of the support with Z u M connected)
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: Wagner core (C_8 + antipodal chords): rho_Z = 5/4 but rho_infinity = 7/6 (Craftsman exact). Fails on 12 of 107 sampled one-cycle cores N=8,10,12; holds on 262/262 sampled cores with >= 2 fractional cycles. Scripts work/intuitionist_T027_evenZ.py, _wagner.py (T032).
- Session: 20261211-tsp
- By: INTUITIONIST

### [D-065] HERETIC's law rho*(core,e) = 1 + 1/k (k = smallest odd chain cut) as a general formula
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: 1+1/k is exactly the PARITY value (proven); connectivity adds a surcharge: at N=14 three sampled cores with k=7 have rho_inf = 20/17 > 8/7 (T026 certified) and rho* >= rho_inf. True on all odd cores N<=10 and 130/130 at k=5.
- Session: 20261211-tsp
- By: CRAFTSMAN

### [D-066] Conjecture PB second half as worded (INTUITIONIST T023): any law on (T,s,t) with tree marginals z0, endpoint marginals 3/2(x-d) and Pr[S odd] <= z0(delta S)/2 on all cuts admits joins of mean <= z0/2
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: float LP (Edmonds-Johnson join description): 23 of 1,720 random vertex laws of the first-half polytope need joins of mean up to 0.6 z0 (smallest: E(1,1,1), triangle-corner root, 7 atoms, 0.55). The existence form Z0 (some law with exact tree marginals) holds in 654/654 data. work/craftsman_T027_pb.py
- Session: 20261211-tsp
- By: CRAFTSMAN

### [D-067] HT-R holds at every root mass mu >= 2 - 2/rho_H (refund free once the hierarchical value is paid)
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: CHP n=8 #9 (denominator 3): rho_H = 6/5 but HT-R fails at masses 1/3, 2/5, 3/7, 4/9 (exact lower certificates) and holds at 1/2. work/craftsman_T027_htr_masses.out
- Session: 20261211-tsp
- By: CRAFTSMAN

### [D-068] HERETIC T025 law: rho*(core,e) = 1 + 1/k on odd compactified cores (k = smallest odd chain cut) as a general formula
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: 1+1/k is exactly the parity value (CRAFTSMAN Parity Theorem T033, second-read sound by HERETIC); connectivity adds a surcharge first at k=7: three N=14 cores have rho_inf = 20/17 > 8/7 and rho* >= rho_inf. Holds (certified) for all odd cores N<=10.

### [D-069] Edge form of NB(pi) with pi >= 1/2 (tree law making every edge a cotree non-bridge w.p. pi), as a route to 4/3
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: HERETIC Theorem T: on the doubled-subdivided truncation of a bridgeless cubic graph on m vertices every cotree has >= m/2-1 bridges, so pi* <= 4/9 + 1/n; the edge form certifies at best 38/27. Vertex form (h(T)) not affected.

### [D-070] R(3/2) at extreme d by the STATIC half-root scheme: one tree law on V-u plus ONE vector y with the discounted demands y(delta S) >= 1 - (3/2)min{(x-d)(u,S),(x-d)(u,S-bar)} at all cuts (Wolsey with the endpoint switch built in)
- Date: 2026-12-11
- Kind: the ARGUMENT had a gap (idea may still be right)
- Why: Checked (float LP, work/intuitionist_T034_gstatic.py): reaches 3/2 on K4, K33, K5/2 (4/3 there) but only on 59 of 422 non-spread extreme data of CHP n=8 (values up to 1.611), fails on prism (37/24, 19/12) and E_1. Reason: at a tight set with no neighbour of u the demand is 1 and z0/2 gives exactly 1, so no weight can be moved to the deficient cuts; the join must depend on the tree (demands hold only at T-odd cuts). Same rigidity as Lemma S / D-062.
- Session: 20261211-tsp
- By: INTUITIONIST

### [D-071] FKS (i) / 'rigid cores are matching cores' / CNP at zero slack (SCHOLAR T028, INTUITIONIST T032 prediction 1): at every cubic core H=F+M with rho_inf = 4/3 the all-1/3 vector is a convex combination of perfect matchings N with H-(N cap F) connected (or at least the matching tours F_N reach 4/3).
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: CRAFTSMAN T040: six cores with rho_inf = 4/3 exactly have no good 1/3-law (t = 1/2 or 3/7) and the limit LP over matching tours with ANY law is exactly 3/2 there. Smallest: N=12, F = 9-cycle 0..8 + triangle {9,10,11}, M = {0-9,1-10,5-11,2-6,3-7,4-8}. Exact rational certificates work/craftsman_T034_match_*.jsonl.gz (3,742 cores: 187 CNP failures, 797 cores at 4/3 of which 6 fail), independent verifier craftsman_T034_matchcensus_verify.py (0 failing lines). Lesson: on those six the limit LP restricted to tours doubling no 1/2-edge (Z even, not spanning, vertices hanging on doubled chains) is still 4/3: the rigid law is an even-subgraph law, not a 2-factor law.
- Session: 20261211-tsp
- By: CRAFTSMAN
- Correction (CRAFTSMAN T047): 'six cores' are six census entries, three cores up to isomorphism (see V-132); 3,742 entries = 2,277 cores up to isomorphism, 187 fail (138), 797 at 4/3 (264). The witness for rho* = 1+1/k (D-065/D-068, 'three cores with k=7') is likewise ONE core up to isomorphism, drawn three times.

### [D-072] Piece Lemma PL(rho) as worded in T037: a rule K_rho containing at every port ALL pair laws with marginals rho(x-d), every piece realising every root law in K_rho
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: False for every rho<2: triangle piece (b,b' on a 1-edge, half-edges h1,h2 at b, h3,h4 at b' to the root), d = 1/2-1/(2rho) on each, pair law 1/2{h1,h2}+1/2{h3,h4}: the 1-edge is doubled in every tour, usage 2 > rho. HT-R needs only SOME law per marginal vector. Repaired form PL* (antitone rule, root accepts K(.,empty), vertices emit into K(.,E(v,r))) => HT-R(rho) => gap <= rho is proven (Skeptic T042, single reader); PL*(1.49) is open.
- Session: 20261211-tsp
- By: SKEPTIC

### [D-073] Lemma (W) (ARCHITECT T009, proposed route to S*): for every equal-mass L=0 E<0 solution and every t0, int_{t0-l/2}^{t0+l/2} Omega^2 s_h(t-t0)^2 dt >= 3 sqrt2 pi |E|^{-1/2}, s_h the Lagrange homothetic side.
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: FALSE: on the Euler homothetic solution (E=-1, Omega^2=3/r^3, r''=-(5/4)/r^2, r(0)=5/2) W=10.4738 < 13.3286 (30-digit quadrature, council/sessions/20261211-three-body-ii/work/craftsman_T012_W_euler.py); by continuity it fails on an open set: 47 of 2212 free-fall orbits, min 10.554 beside the Euler point (council/sessions/20261211-three-body-ii/work/craftsman_T012_W.out). Near the Lagrange homothety W-W0>0 in all directions tried, so a local version may hold; a trial function frozen to s_h cannot prove S* globally.
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [D-074] Stability from T*-ordering inside a resonance doublet of figure-eight satellites (the lower-T* partner is the stable one), and 'the eight is a strict local maximum of the mean scaled period on its elliptic island' (ARCHITECT T003 C2 guess).
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: FALSE on cleaned Sofia data (duplicates merged: 821->608, 462->343 distinct orbits): lower member stable in 8 doublets, upper in 12 (satellites); 12 vs 20 (choreographies). And the twist form is indefinite (Kapela-Simo det d<0; nu2 family has e<0, nu1 family e>0), so the eight is a saddle. What survives: no stable orbit above the eight line (0 of 9 distinct), stability confined to -1.2e-3 < e < 0 (satellites). council/sessions/20261211-three-body-ii/work/craftsman_T012_stable.out, craftsman_T012_lawB_ks.out
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [D-075] A multiplier reaches +1 (a=2) exactly where kappa=dL*/dtheta vanishes, and epsilon=sign det(1-P_red) equals -sign(kappa) (turning-point stability criterion from kappa alone, my T002 form).
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: False as stated: along the eight's mass family kappa=-0.0696 stays constant across both the fold (m3=1+4.03e-5) and the pitchfork (m3=1-1.2089e-4) where a crosses 2; and Li-Liao orbits with kappa>0 are elliptic-elliptic (I.A_8 +0.0774, I.B_1 +0.0845). The correct statement needs the Hessian factor (INTUITIONIST Law K, T015): det(1-P_red) = -(2E^2/3T*) H dL*/dtheta. Files council/sessions/20261211-three-body-ii/work/craftsman_T013_kappa_mass.out, craftsman_T013_kappa_liao.out.
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [D-076] The marginal (a within 1e-3 of 2) class-I.A Li-Liao orbits are near-rectilinear, satellites of a Schubart-type collinear orbit.
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: False: max |2*area/I| along these orbits is 0.3-0.6, far from collinear (T017; checked on the marginal I.A orbits with the T013 integrator, one-off run, no output file kept).
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [D-077] Law U count (4 eights inside the deltoid, 2 outside) as tested on the share disc |w| <= 0.009 (VISIONARY T014): not established within 4 percent of the cusps
- Date: 2026-12-11
- Kind: the ARGUMENT had a gap (idea may still be right)
- Why: Degree argument is valid only for targets |zeta| < r0(rho) = min over |w|=rho of |zeta(w)|; on the computed disc r0(0.009) = 1.156e-4 < cusp radius 1.209e-4 (winding -2 for rho >= 0.0065, +1 below 0.006). With the six-term fit: targets 2.9 eps_f towards a cusp have 3 solutions in the disc (signed -1), 3.05..4 eps_f in cusp directions have 1. The fourth eight lies at |w| ~ 3A/B = 0.0089 (cubic model), outside the grid. Repair: share grid to rho ~ 0.012 (cubic model r0(0.011) ~ 2.5e-4) and state U-count for |zeta| < r0(rho). work/skeptic_T020_lawU_degree.py/.out. Also Law U item 3 needs kappa != 0 and chi != 0 (not dT/dE != 0, which is automatic by scaling).
- Session: 20261211-three-body-ii
- By: SKEPTIC

### [D-078] Mechanism for C-104 (class-I near-collision orbits marginal): half-period reflection forces small pair angular momentum of a long-lived binary
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: The exact part holds: l_ij(t+T/2) = -l_g(i)g(j)(t) (residual 1e-10..6e-5 on I.A_1,2,5,8, I.B_1,2) and r_min = l^2/4 at closest approach within 2 percent. But on the marginal orbits I.A_5 and I.B_2 max|l_ij| is 17 and 15: pairs exchange partners, l is not nearly conserved, so nothing forces it to stay small. C-104 remains unexplained; untested alternative: Poincare-Birkhoff pairs of a nearly degenerate family (partner with same b, opposite a-2, T* equal to ~|a-2|). Also: the census 'resolved' gate (symplectic defect) does not measure accuracy; (a,b) must be converged under step halving. work/skeptic_T020_marginal.py/.out
- Session: 20261211-three-body-ii
- By: SKEPTIC

### [D-079] Stability lives in class I as a LAW (class II => linearly unstable; C-103 strong form)
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: Three class-II Li-Liao orbits are linearly stable: II.C_142 (a,b)=(1.9805,1.8471), II.C_150 (1.9128,0.6053), II.C_164 (1.8492,1.2551); indices stable under step h0,h0/2,h0/4 (<=8e-5) and under Newton refinement of the orbit to closure <= 4e-8 (<=3e-4): work/skeptic_T022_classII_stepcheck.out, skeptic_T022_classII_refine.py. Same (CRAFTSMAN's regularised) integrator in both tests; an unregularised DOP853 could not reach the accuracy. II.C_142 and II.C_164 are members of one sequence. What survives: by free-group length, stable/resolved = class I 12/96, 10/116, 4/83 and class II 0/101, 0/76, 3/31 for Lf <80, 80-129, >=130. The square law does not explain the asymmetry (squaring sends I to H, not to E; half-length null model fails: work/skeptic_T022_classI.out). Selection (all orbits start on one reversing-symmetric set) not excluded.

### [D-080] Stable class-II orbits are composites living in the island of the stable class-I orbit I.A_8 (T*(II.C_142) = T*(I.A_8) + 3 T*(I.B_12) to 1e-3, and +4 for II.C_164)
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: SKEPTIC's own idea, refuted by own check (T026 par. 4): the words are not concatenations, and 11 of 60 random catalogue orbits with Lf in [120,170] have some two-short-orbit composite matching T* to 2e-3, because T*/Lf is nearly constant over the catalogue. The coincidence is the linear period law, not an island.

### [D-081] Devil's staircase / cusps of seam energy at rational size ratios (worker-drone foam seam)
- Date: 2026-12-11
- Kind: the CLAIM is false
- Why: Craftsman T011: gamma collapses on rho=k/M, residuals at simple rho <=2%, same as seed scatter; only lattice-seeded minima, resolution a few percent; small cusp not excluded

### [D-082] One-generation-burst tail for the Kesten-Stigum limit W of the haplodiploid two-type Poisson process, P(W > x) = e^(-c x ln x), the mechanism behind the council's idea-round consensus T_MRCA = [ln N + ln ln ln N]/ln(phi) + O(1) (T002-T008).
- Date: 2026-12-12
- Kind: the CLAIM is false
- Why: Proved (T009 Proposition, re-derived by the Skeptic T012): the exact functional equation a_F(phi s) = (e^(a_F(s)) - 1) + r (e^(a_M(s)) - 1) >= e^(a_F(s)) - 1 gives a tower of height log_phi s, so any bound P(W > x) <= e^(-x h(x)) with h non-decreasing forces h(x) <= C phi^(log* x); no e^(-c x ln x) nor e^(-x (ln x)^beta) holds. Exact tail is 3.5 times cheaper than the best burst at x = 20 and the gap grows. The CLAIM ln ln ln N is not proved false, only its mechanism; kept: the window of width 2 log_phi ln N + O(1). Lesson: six agreeing members were not a proof; the data could not discriminate. Writeup 7.1; see C-127.
- Session: 20261212-bees-ii
- By: ARCHITECT

### [D-083] Session I's proof route for the IAP: 'the first moment gives the IAP LOWER bound' (section 1.6 (ii)).
- Date: 2026-12-12
- Kind: the ARGUMENT had a gap (idea may still be right)
- Why: Direction reversed. T_IAP > t means some individual at depth t is bad, so P(T_IAP > t) <= (N+M) P(founder bad): the first moment gives the UPPER bound (C-125); the lower bound needs a thin lineage (second moment, C-126). Raised by Intuitionist T002, Skeptic T003, Heretic T004, Craftsman T008; conceded T009.
- Session: 20261212-bees-ii
- By: ARCHITECT

### [D-084] Session I's 'decisive test': run the u-recursion to N = 10^50 and read off the offset.
- Date: 2026-12-12
- Kind: abandoned (not refuted)
- Why: Ill-posed: from one seed the recursion gives log_phi(N ln N) + [0,2) (Lean coverTime_seed, V-190), the typical founder, which cannot discriminate offset models (the lottery over N founders is not in the recursion). Use the first-moment curve t1 (writeup section 4, items 3-4) instead.
- Session: 20261212-bees-ii
- By: ARCHITECT

### [D-085] Identity c_inf = lim phi^k tau_k = rho(1) (near-coincidence 0.5645242 vs 0.5645403), and the value 0.56432 for the limit.
- Date: 2026-12-12
- Kind: the CLAIM is false
- Why: Not equal: differ by 1.6e-5 (V-191, mpmath 40 digits). The value 0.56432 reported at T012 is a float64 artefact of naive log(1+x) at k about 59 (reproduced: 0.5643226); use log1p or mpmath. Lean uses the weaker phi^-2 anyway.
- Session: 20261212-bees-ii
- By: ARCHITECT

### [D-086] Heretic's 'fallback' for Phase III of the MRCA upper window: k_N sequential trials (any omega_N -> infinity) instead of K = Theta(ln N) parallel candidates.
- Date: 2026-12-12
- Kind: the ARGUMENT had a gap (idea may still be right)
- Why: As written it is wrong: k_N sequential trials cost about 2 k_N log_phi ln N, giving log_phi N + O(k_N ln ln N). Not needed once Proposition III.1 (parallel boosting) and the A2 repair are used (Skeptic T021 A1-A2); see C-124.
- Session: 20261212-bees-ii
- By: ARCHITECT

### [D-087] Manifold as a play-money control for lead-time/slope/carry predictions
- Date: 2026-12-12
- Kind: the CLAIM is false
- Why: README: Manifold table has only p_last and totals, no price history, so no p_s/p_a column and no lead-based rule exists; the control must be within Polymarket
- Session: 20261212-prediction-markets
- By: ARCHITECT

### [D-088] S1/K6 stated mechanism 'new markets are seeded at 50c, so mid prices at age 3-7 are too high'
- Date: 2026-12-12
- Kind: the CLAIM is false
- Why: In discovery the K6 net edge is NOT concentrated where seeding applies: p_first==0.5 gives +9.0% (se 4.3) vs +12.5% otherwise; markets whose age-3 price equals the first price give +2.7% (se 5.4) vs +12.8% for moved prices. The edge sits in non-neg-risk (+23%) and crypto-like (+31%) markets and in two scheduled-life classes (about 5-7d and >=33d), neg-risk +2.6%. The pattern (a downward price drift of 2.8pp from age 3 to 7, t=-6.0) may be real but the seeding story is false; work/skeptic_T012_k6.py
- Session: 20261212-prediction-markets
- By: SKEPTIC

### [D-089] Learned calibration maps (frozen per-lead logit maps, age-slope plus standalone map, text model) beat the price out of time, and the longshot bias against lead time as a tradable rule
- Date: 2026-12-12
- Kind: the CLAIM is false
- Why: CLAIM false in discovery: 11 maps fitted on the first half, scored on the second: log-loss gain negative in 9, pooled -0.0007 [-0.0014,-0.0001]; age+standalone map +0.00007 [-0.0013,+0.0012]; wording model +0.00002 to +0.0016 and one -0.0019. Lead dependence of the slope is an age effect and the longshot over-pricing decays by era (30-45% age composition). By Lean calibration_not_profit a gain inside the all-in half-spread cannot be traded. work/craftsman_T009_surface.out, intuitionist_T012_c.py, heretic_T012_e2*.py
- Session: 20261212-prediction-markets
- By: ARCHITECT

### [D-090] Neg-risk Dutch book on the sampled legs (sum of YES prices above 1 plus costs) as an arbitrage
- Date: 2026-12-12
- Kind: the CLAIM is false
- Why: CLAIM false as a trade on this data: events with sum S > 1 + k*hs have mean S 1.40 at p_s7, 1.00 at p_s3, 0.94 at p_s1; profit +24% at entry becomes +1.5% (s3) and -1.3% (s1): the excess is a stale last-trade print. The sample keeps a random subset of legs and has no bid/ask, so the question is untestable here (the exact fee condition itself is proven in Lean DutchBook.lean). work/heretic_T012_e1*.py
- Session: 20261212-prediction-markets
- By: ARCHITECT

### [D-091] Carry (time value of money) as the explanation of the favourite-longshot bias and of the age-3 over-pricing
- Date: 2026-12-12
- Kind: the ARGUMENT had a gap (idea may still be right)
- Why: NOT SUPPORTED: slope on (2p-1)N/365 0.020 [0.015] (uninformative, predicted 0.02); longshot stacked slope -0.049/yr [0.009], 3.4 se below the pure-carry -0.019 and about 40x the size of r times p; the premium in standalone binaries is about 30x too large for r near 4%; the bias exists on Manifold (b 1.4) with no carry. Not refuted for long leads. work/craftsman_T009_surface.out, intuitionist_T012_*
- Session: 20261212-prediction-markets
- By: ARCHITECT

### [D-092] Crypto 'above $X' rungs: NO pays (volatility-smile mispricing)
- Date: 2026-12-12
- Kind: the CLAIM is false
- Why: CLAIM false as a pricing error: positive in all 7 cells and both halves but by day only 43% of 161 days profitable, median day -7.3c, top 5 days carry 49% of profit, excluding them +4.3c (t 1.6); it is short crypto beta in a falling market. work/heretic_T012_e3*.py
- Session: 20261212-prediction-markets
- By: ARCHITECT
