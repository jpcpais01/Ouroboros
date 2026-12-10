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
