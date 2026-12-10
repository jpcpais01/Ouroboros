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

### [D-013] Class I vs II of Suvakov-Dmitrasinovic = parity of the primitive CF period (Sarnak type / negative Pell)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: II.A (4) and II.B (10) orbits have odd primitive period like class I; the true split is A,B (odd, 395/395) vs C (even, 300/300). work/architect_T009_unify.out
- Session: 20261210-three-body
- By: ARCHITECT

### [D-014] T*=c*L_f (free-group word length) as a law of orbits
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: L_f depends on the labelling: |w_k|=n_s-m_k (Heretic T008, Scholar T007); max error 30.8% on 695 orbits vs 8.5% for the S3-invariant pass/turn law
- Session: 20261210-three-body
- By: ARCHITECT

### [D-015] Conjecture E8 (T021) as stated: every stutter-free equal-mass L=0 Newton orbit has T*/n_s <= T*_8/6, with equality only for the figure-eight
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: Counterexample: Hristov et al. satellite #2 (k=1, unstable, non-choreographic; also in the Hristov-Hristova Euler set), class (123)^2, stutter-free n_raw=n_s=6, closure 7.5e-12 (Craftsman T018 integration), choreography residual 0.12: T*=9.23768275085126 > T*_8=9.23768125072455 (+1.62e-7 rel). Also sats 607/608 (8^37, +1.35e-7) and 9 trivial choreographies k=121..142 (<=+8.7e-9). The T021 check defined the eight's value as the MAX over n_s=6 orbits (circular) plus a 1e-7 tolerance. Lesson: Newton classes are not uniquely realized (the eight class has >=2 orbits), so model equality cases do not transplant. Surviving form: orbits with >=1 turn stay below by >=9.7e-4 (Euler set). Script work/skeptic_T028_E8_counterexample.py
- Session: 20261210-three-body
- By: SKEPTIC

### [D-016] Sym = Stab for Newtonian orbits (transplanting T021 Theorem B)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: class II.A/II.B orbits: the class has a mirror half-period symmetry the orbit lacks (53 orbits, Craftsman T030); Newtonian classes can carry several congruent orbits, same root as the E8 failure
- Session: 20261210-three-body

### [D-017] reversible => reciprocal for every reversor (T017)
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: only holomorphic reversors (det rho=+1) force phi_R; mirror-type reversors give phi_A classes, 7354 random examples not reciprocal (Skeptic T029); deck lemma G: det P = det rho
- Session: 20261210-three-body

### [D-018] T2 step 3 of T020 (reduced sequence carries an automorphism with d m' = 0 mod n)
- Date: 2026-12-10
- Kind: the ARGUMENT had a gap (idea may still be right)
- Why: stutter cancellation has no canonical survivors; fails for proper powers (eight, pi=3-cycle, m'=1). Repaired at raw level + twisted cyclic reduction (Skeptic T029) and, for the algebraic part, by the deck lemma (Architect T031)
- Session: 20261210-three-body

### [D-019] Newton: the deficient set (Sym strictly inside Stab) is exactly Suvakov-Dmitrasinovic class II
- Date: 2026-12-10
- Kind: the CLAIM is false
- Why: all 339 class II.C orbits tested (284 equal mass, 55 unequal) have Sym=Stab={id,(12)R}; deficiency is exactly II.A u II.B (craftsman_T040_symstab.out)
- Session: 20261210-three-body
