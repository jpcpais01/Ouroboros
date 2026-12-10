# Conjectures

Open ideas and claims, with their current evidence and status. Promote to verified.md only after a real check
(`python3 tools/notebook.py promote C-00N --how "..."`).

### [C-001] L_tau(K): every n>=2 has coefficient stopping time tau(n) <= K log2 n, for any K > 1/(1-H(log2/log3)) = 19.98 (K=30 safe). Together with the product lemma, the 10^5 table and a Rhin-type bound |k ln2 - m ln3| >= k^{-13.3}, L_tau(K) (K<=400) implies Collatz (Reduction R, T003).
- Date: 2026-12-09
- Evidence: heuristic: 2^{j/K} small integers vs survivor set of size 2^{0.95j} in Z/2^j; data up to 2e9: max ratio 14.50; DP survivors_count work/architect_idea_survivors.py
- Status: open
- Session: 20261209-collatz
- By: ARCHITECT

### [C-002] Fourier decay of Tao's Syracuse measure: M(n)=max_{3∤xi}|E e(xi Syrac(Z/3^n)/3^n)| <= C exp(-c n) (Tao 2019 Prop 1.17 proves n^{-A}; Tao suggests exp(-cn) possible). The extremal frequencies are xi=±2^k with k≈1.2n (archimedean resonance = Tao's triangles).
- Date: 2026-12-09
- Evidence: Exact computation n<=15 (work/scholar_T_open_syrac_fourier.py, a-sum truncated at 64, tail <2^-64): M(15)=0.01628, successive ratios 0.65 rising to ~0.85, which does not tell exponential from power decay; argmax always ±2^k. No proof.
- Status: open
- Session: 20261209-collatz
- By: SCHOLAR

### [C-003] V2 (twin litmus for Tao's Fourier decay): in F_2[t]/t^n (2->x=1+t, 3->t) the twin Syracuse measure has R_F(n)=max_s|muhat_F(x^s)| = exp(-(a+o(1)) log2^2 n), a measured 0.41->0.44 for n=2^7..2^10 and still rising (0.45 is an extrapolation; VISIONARY T027): quasi-polynomial, n^{-A} for all A but not e^{-cn}; maxima at n=2^j (Frobenius: ord(x mod t^N)=2^ceil(log2 N)). Hence any proof of exponential decay in Z (CRAFTSMAN C2) must use a property false in char 2, e.g. 2 primitive root mod 3^N (Korobov-type sums).
- Date: 2026-12-09
- Evidence: Exact closed form via Lucas (proven). Exhaustive WHT n<=16; 600-bit DP to n=1024 agrees with float DP; -ln R_F(2^j)/j^2 = .41,.42,.43,.44 for j=7..10. Scripts council/sessions/20261209-collatz/work/visionary_T010_twin_{fourier,dp_exact,scan}.py. Asymptotic form believed, not proven.
- Status: open
- Session: 20261209-collatz
- By: VISIONARY

### [C-004] C2' (sharp rate): M(n) = 3^{-(1-H(log_3 2)) n + O(log n)}, i.e. exponential rate c=(1-H(log_3 2)) ln 3 = 0.054979, and R(n)=max_s|mu^_n(2^s)| is comparable to the W_1 survival probability p(j)=P(3^{m_k}>=2^k for all k<=j) at depth j=n log2 3 (the extremal Fourier coefficient is the Haar mass of the critical survivor set).
- Date: 2026-12-09
- Evidence: Certified R(n) for n<=500 (T012): R(n)/p(round(n log2 3)) in [0.818,1.475] for all 20<=n<=500 (p by exact DP), slow upward drift 0.90->1.35; local rate 0.0700 (n=100), 0.0607 (200), 0.0572 (400) decreasing toward 0.0550. Renewal profile: dominant tau = n+1-i, i~4..15 (walk hugging the critical line). Upper half needs C1 (extremizers are 2^s). Lower half for all n needs |phi(m)| <= C(log2 3 -1)^m (checked m<=250, C=1.87) plus ballot-type control. Scripts: council/sessions/20261209-collatz/work/craftsman_T010_{survival,profile,phi}.py
- Status: open. UPDATE (writeup revision after T027-T031): the first clause (rate) is supported by V-009 (lower, n<=1000) and V-008 (upper 0.834*3^{-(1-H)n}, n<=600): a finite-range certificate, not a rate; free fit 100<=n<=1000 gives 0.054987; local rate non-increasing at the sampled points (0.0569 at n=500, 0.0562 at n=950). The SECOND clause ('R(n) comparable to p(j)') is FALSE at the polynomial level: R/p = 0.87,1.00,1.34,1.60,1.89 at n=100..1000 (T018). Missing for a proof: C1, the U1 hypothesis (V-008), and, for the lower bound beyond n=1000, control of the renewal cancellation (l^1/|sum| grows 3.6->8.0, craftsman_T016_cancel.py), for which there is no argument (CRAFTSMAN T029).
- Session: 20261209-collatz
- By: CRAFTSMAN

### [C-005] C-I3 (single-window Liouville game): for a parity word u let E(u)=limsup over windows [s,s+L) of period P of (L-P)/(s+P). Score F=(L-P)-(kappa-1)(s+P) (lambda_2=1, lambda_inf=kappa-1, |lambda_3|=kappa); sup F=inf forces eventual periodicity of a rational. Conjecture: inf over Sturmian words of E(u)=phi (attained at noble slopes), so the method proves Theorem A for dx+1 at every slope iff log2 d < phi^2=2.618 (d=3,5), and fails for d>=7 at some noble-tail slopes. HERETIC's kappa<phi is the two-window equalization x(x+1)=r with r>=1.
- Date: 2026-12-09
- Evidence: Adversarial game (rho grid 1500 + refinement, N=600/1200/2400): golden slope min_rho max F = 7.7,17.5,45.0 at kappa=2.5; -2.8,0.8,5.0 at 2.6; -3.1 flat at 2.7, so kappa_c(golden) in [2.6,2.7) vs phi^2=2.618. theta/silver/bronze thresholds >~2.7 (finite-N limited). Scripts council/sessions/20261209-collatz/work/intuitionist_T013_window_game.py, intuitionist_T013_threshold.py (+ _golden/_theta/_silver/_bronze.out)
- Status: open
- Session: 20261209-collatz
- By: INTUITIONIST

### [C-006] C-I4 (cofactor universality of resonant Syracuse coefficients): for each odd u with 3 not dividing u, max_s |muhat_n(u 2^s)| ~ c(u) R(n) with c(1)=1>c(u) for u != ±1: the decay rate (W_1 survival, (1-H(log_3 2)) ln 3) is universal, only the constant is arithmetic; mechanism for CRAFTSMAN C1 (extremizers ±2^s). The naive 'only the real size log2 u + s matters' is FALSE.
- Date: 2026-12-09
- Evidence: float DP (CRAFTSMAN muhat) n=40,80, u<=257: ratio to u=1 in [0.016,0.33], stable in n (u=5: .235/.187, u=13: .332/.334, u=37: .198/.257). Genuine orbits: local-record event {x_{k-r}<=8x_k, r<=h} carries 98%/95% of the resonant mean at (h,s)=(10,12)/(14,17). Scripts council/sessions/20261209-collatz/work/intuitionist_T013_{u_trend,resonance_profile,local_record}.py (+.out)
- Status: open
- Session: 20261209-collatz
- By: INTUITIONIST

### [C-007] 7x+1 single-repetition failure word: w'=theta_1(theta_10(u*)), theta_a: 0->0^{a-1}1, 1->0^a 1, u* = Bugeaud-Kim extremal Sturmian word (slope (sqrt10-2)/3, lower mechanical intercept 1/3), is the lower mechanical word of slope alpha'=[0;1,10,(2,1,1)^inf]=0.912184 with intercept rho' in [0.8536396,0.8536399) (numerically rho'=1-5(1-alpha')/3), and rep(w')=sqrt10-3/2=1.66228>kappa_7/(kappa_7-1)=1.64069; so criterion (R) cannot exclude rationals of large height with parity word w' under T_7 (H4). Missing lemma for a proof: rep(theta_a(u))=rep(u) for these standard morphisms (images of mismatched letters share O(1) common prefix/suffix).
- Date: 2026-12-09
- Evidence: SKEPTIC T020, council/sessions/20261209-collatz/work/skeptic_T019_rep7.py (.out): w' equals the mechanical word with the midpoint intercept on 4e6 letters; block minima of r(n)/n: 1.662620 (n=5190), 1.662333 (31996), 1.662287 (197182), 1.662279 (1215104), successive ratios ~6.16 = one CF period; d=7 ledger max F <= -52 on every dyadic block of [2^10,2^21). Calibration of the same code: Fibonacci word 1.618035 at n=832038; BK word 1.662284 at n=106705.
- Status: PROVEN -> V-015
- Session: 20261209-collatz
- By: SKEPTIC

### [C-008] Theorem CS (two-place Collatz Subspace; proof given in T021 sec.2, modulo Schlickewei's p-adic Subspace theorem, AWAITING SKEPTIC AUDIT): let v be aperiodic and expanding (every factor w has beta_-|w|-c <= |w|_1 <= beta_+|w|+c, kappa_-=beta_- log2 d>1) with infinitely many windows (s,P,n), P->inf, (s+P+n)/(s+P) >= (kappa_+/kappa_-)(1+eta). Then x=Phi_d(v) in Z_2 and xi(v)=-sum 2^{k_i}d^{-(i+1)} in R are not both algebraic. Corollary: a rational x with such a parity word (e.g. any primitive automatic/morphic expanding word) has transcendental growth constant L(x)=lim 2^j x_j d^{-m_j}=x-xi. One-place version = Lemma R exactly (product formula). Believed: Diophantine methods with S={inf,2,3} cannot pass H4 for rationals.
- Date: 2026-12-09
- Evidence: Ledger lambda_2+lambda_inf=|lambda_3|; checked numerically: exact approximants, 2-adic valuations and real errors at >=2500 bits, log2 Pi/log2 H matches ledger prediction to ~0.01 on a Lemma-R survivor (e2 -0.066..-0.21, e1 +0.1..+0.27), Tribonacci{a,c}, Thue-Morse d=11 (council/sessions/20261209-collatz/work/visionary_T021_twoplace.py .out).
- Status: PROVEN PART PROMOTED: Theorem CS (sharpened: stammering n>=eta(s+P) suffices) and its corollary are now V-012 (SKEPTIC T023 audit, sound mod Schlickewei). What remains open here is ONLY the belief that Diophantine methods with S={inf,2,3} (Lemma R + CS + multi-window elimination) cannot pass H4 for rationals: heuristic, not falsifiable as stated, NOT a result for the write-up.
- Session: 20261209-collatz
- By: VISIONARY

### [C-009] Mahler route past H4. M0 (proven modulo the p-adic form of Mahler's 1929 order-one theorem, whose proof is place-agnostic): for every odd d, no algebraic x in Z_2 has as T_d-parity word the aperiodic fixed point of a constant-weight binary uniform morphism (includes Thue-Morse for 11x+1, where Lemma R fails: dio 5/3 < kappa 1.73). M1 (believed): if v is a k-automatic word whose coding excites only eigenvalues 0 and roots of unity (bounded discrepancy), Phi_d(v) is a value of a one-variable linear Mahler system at a 2-adically small rational point, hence, GIVEN a p-adic Adamczewski-Faverjon theorem (not available), rational or transcendental, decidably. Hard class (open): coding excites |lambda|>1; the Mahler point then has coordinates d^{-lambda^j} on the 2-adic unit circle (analogue of Mahler at roots of unity / q-difference with |q|_2=1).
- Date: 2026-12-09
- Evidence: Identity verified (see V entry, council/sessions/20261209-collatz/work/visionary_T021_mahler.py). Survey (council/sessions/20261209-collatz/work/visionary_T021_survey*.py, _survivors.py .out): for 3x+1 all 5046 aperiodic binary k-uniform fixed points k<=6 are killed by Lemma R (min margin dio-kappa_3=0.41); Lemma-R survivors exist among automatic words: 56/150 random 16-letter 5-uniform codings (best dio 1.137 vs kappa_3 1.475, N=16000; all hard class, 2nd excited |lambda|>=1.31) and 27/120 constant-tau-weight (Mahler-class) codings (best dio 1.12 vs kappa_3 1.32). dio numerical (windows s+P>=200).
- Status: M0 PROMOTED to V-013 (SKEPTIC T023: p-adic order-one Mahler Lemma P proven, no citation needed; second reader requested). OPEN: M1 (bounded-discrepancy automatic words via a linear Mahler SYSTEM): missing (i) a p-adic analogue of Nishioka/Philippon/Adamczewski-Faverjon for linear systems (none located; the order-one ultrametric shortcut of Lemma P does not obviously extend), (ii) regularity of the 2-adic point for the system, incl. the untwisting by d^{m0/(k-1)}. Hard class: hoped. Survey survivors are numerical CANDIDATES only (dio_N on a prefix is a lower bound for dio): 56/150 random 5-uniform codings are all in the hard class, hence OUTSIDE M1's scope; 27/120 constant-tau-weight codings are inside it (VISIONARY T027); 'all k<=6 binary uniform killed by Lemma R' is rigorous for primitive sigma (kappa from the PF frequency + slack), non-primitive cases not audited.
- Session: 20261209-collatz
- By: VISIONARY

### [C-010] Lemma M + Theorem F + Corollary L (HERETIC T022). Lemma M: if u is binary with irrational frequency beta and bounded discrepancy D, theta_a: 0->0^{a-1}1, 1->0^a 1, then E(theta_a u)=E(u) where E=dio-1=limsup_{s+P->inf} n/(s+P) over windows (start s, period P, maximal overhang n); theta_a u has frequency 1/(a+beta), discrepancy <=D+2. E is a tail (shift) invariant. Theorem F (mod Bugeaud-Kim Thm 3.4 sharpness example s_{(sqrt10-2)/3,1/3} and Lemma 10.3): for all a_1..a_K>=1, theta_{a_1}...theta_{a_K}(u*) has slope [0;a_1..a_K,(2,1,1)^inf], dio=mu*=2.50994 and rep=sqrt10-3/2; so C-007 holds (prefix (1,10), kappa_7=2.56082>mu*). Corollary L: for T_7 the single-repetition criterion (R) excludes all eventually Sturmian words of slope alpha<alpha_7=mu*/log2 7=0.894059 (H3) and fails (for rationals of large height) on a Sturmian word at each slope of a dense subset of (alpha_7,1); alpha_7 is the exact universal threshold; same for every odd d>=7 with alpha_d=mu*/log2 d. Prefix (1,a) fails iff a>=9.
- Date: 2026-12-09
- Evidence: Complete elementary proof in transcript T022 (lifting via boundary rule B={0}u{t: w_{t-1}=1}, constants C=D+2a+1), awaiting SKEPTIC audit. Exact checks council/sessions/20261209-collatz/work/heretic_T022_morph.py (.out): parsing inverts theta_10, theta_1 on 3.4e6 letters; 8386 r(n)-optimal windows (n<=1.8e6, SKEPTIC's validated LPF) lifted at both levels: lifted repetition true, boundary correspondence, all length inequalities and push-forward bound hold, 0 violations; extremal ratios 1.509938/1.509937 vs mu*-1=1.5099407. Open: confirm BK section 7 letter/index convention equals standard s_{beta,rho} (SCHOLAR).
- Status: PROVEN -> V-014
- Session: 20261209-collatz
- By: HERETIC

### [C-011] HD (height-denominator law, SKEPTIC T007): every cycle of the accelerated 3x+1 map on Q cap Z_2 (either sign) whose points have reduced denominator b satisfies min_cycle |x| <= 17 b, equality only at x=-17 (b=1). Equivalently per type (K,m), D=2^K-3^m: gcd(S(w),D)*min_i|S(rot^i w)| <= 17 D^2. At b=1 (any constant C<=2^68 suffices) it excludes nontrivial integer cycles.
- Date: 2026-12-09
- Evidence: Exhaustive over ALL rational cycles of length K<=32 (2.78e8 necklaces, all b, both signs): max min|x|/b = 17 (b=1), next 13.88 (347/5), 9.11 (b=23,K=19), 1.89 (b=13): council/sessions/20261209-collatz-ii/work/skeptic_idea_cycle_law.c (.out, _25_32.out). Forward search |b|<=127, numerators <=1e8: same maxima + 8.39 (b=29,K=65): skeptic_idea_3xk_cycles_k.c (_small.out). Two code paths agree cycle by cycle. Constant 17 is empirical; shape O(b) believed (heuristic count gcd(b,D)binom(K,m)/(K|D|)); could fail at rare resonant (K,m) where D has a medium divisor. Companion finding: cycle length <= C log b is FALSE (low cycles, K=737 at b=1699).
- Status: open
- Update (SKEPTIC T023): now CHECKED for every cycle length K<=3161, all denominators, both signs (V-021: X*-bound in Lean + complete census, independently re-audited). General statement still open; the believed true law is C-014 (min|x|/b -> 0).

### [C-012] theta* = 1 - 1/h*: the optimal exponent in uniform (S) (sup_n f_n(r) <= C r^theta for least residues r) equals 1-1/h*, h*=limsup log max O(y)/log y (Collatz height exponent); believed h*=2 so theta*=1/2. In particular theta=log_3(3/2)=0.369 fails (C must be unbounded).
- Date: 2026-12-10
- Evidence: Lower bound f_k(S^k y)>=prod 3/2^{a_i} (proven). Required log10 C for theta=0.369 along path records: 0.40 (y~1e4), 0.95 (1.6e5), 2.44 (1.4e9), 3.73 (3.7e12), 5.26 (1.98e18), growing; ladder 2^j-1 -> 3^j-1 gives exactly theta=0.369 (log10 C=-0.111 for all j); no provable family beats 0.369. Upper side proven only as h*<=1/(5/6-theta). work/skeptic_T011_theta.py (.out), SKEPTIC T016.
- Status: open
- Session: 20261209-collatz-ii
- By: SKEPTIC

### [C-013] One-equation law (INTUITIONIST T019): for 3x+1-type maps the forward Cramer exponent kappa (E[M^kappa]=1, M=3*2^-a; kappa=1 since 3+1=2^2) and the backward cascade exponent kappa'=kappa+1 (exact many-to-one identity: E_x sum_adm w^s = Phi(s-1) = 3^{s-1}/(2^s-1)) govern both halves of LINE 2: h* = 1+1/kappa = 2 and theta* = 1/kappa' = 1/2, so C-012 is the identity 1/(1+kappa) = 1-1/(1+1/kappa). Proven pieces: integer Doob #{N in [2^{K-1},2^K): max_{k<=K} T^k N >= 3tN} <= 2^K/t; f_n(x) >= e^{-2/3} n^{-1/6} x/y along any non-periodic n-step Syracuse segment y->x (so theta* >= 1-1/h* if record climbs take x^{o(1)} steps).
- Date: 2026-12-10
- Evidence: work/intuitionist_T017_doob.c/.out: t*P(max/N>=t)=0.83 flat over 24 octaves (N~2^40), tilted-walk constant 0.832-0.837 (_overshoot.py), climb speed 0.1885 vs 0.1887 bits/step; _tail.py: t^2 P(f_15>t)=1.1-1.5 plateau widening with n; _map145.c/_h145.c: map x/3,(4x+2)/3,(5x+2)/3 has kappa=0.427, forward tail t^0.427 P flat over 2^2..2^46, record height exponents 2.75-3.24 at y~1e7 (pred 3.34) vs 1.95 for 3x+1.
- Status: open
- Session: 20261209-collatz-ii
- By: INTUITIONIST

### [C-014] min|x|/b -> 0 along rational cycles of the accelerated 3x+1 map (CRAFTSMAN T021): for every c>0 only finitely many rational cycles have min|x| > c*b (b = reduced denominator). Sharpens C-011: the constant 17 is a small-K lottery win; high cycles occur only at types (K,m) that are best approximations of log2 3 with 2^K delta^2 <~ binom(K,m).
- Date: 2026-12-10
- Evidence: Checked: HD to K<=3161 (V-021); record among K>=K0 falls 17, 13.88, 8.39, 6.68, 1.51 and is <1 for K>=150 (K<=1000 census); heuristic ceiling Phi(K,m)=X* binom(K,m)/(K|D|): 235 at (84,53), 0.93 at (149,94), 4e-4 at (485,306), 1e-366 at (24727,15601) (work/craftsman_T017_hd_phi.out); lottery counts E_b match observed (16 vs 13, 132 vs 143). Heuristic only: no proof.
- Status: open
- Session: 20261209-collatz-ii
- By: CRAFTSMAN

### [C-015] Exponent race (ARCHITECT T026): (U_beta) d_lower(B(a)) >= a^{-beta-o(1)} for all a = 2 mod 3, and (QT_gamma) upper density of {N: orbit never below y} <= y^{-gamma+o(1)}. By Race.lean, (U_beta) and (QT_gamma) with gamma>beta imply Collatz. Believed: beta=1 is true (arithmetic form of Tao's strong beta / c_n=3^{-n+o(n)} question); gamma<=1 is the ceiling for any phase-blind (statistics-only) argument, since a planted tree of density ~1/y is consistent with all orbit statistics; Tao gives only gamma=0 (believed rate (log y)^{-c}).
- Date: 2026-12-10
- Evidence: Logical part proven (Lean Race.lean). Green law (checked) gives d(B(a)) ~ kappa g(a)/a, i.e. beta=1 for a with g(a) not tiny; ceiling argument heuristic.
- Status: open
- Session: 20261209-collatz-ii
- By: ARCHITECT

### [C-016] Holder law for predecessor densities (SCHOLAR T027): max_{y in [Y,2Y)} d(B(y)) = Y^{-1/2+o(1)} = Y^{-1/h*+o(1)}; maximizers are high points of path-record orbits (funnels), not 3^k-1 ladders. Arithmetic twin of C-012. Proven companion: B(n) subset B(y) for y in O(n); so Wirsching's uniform c/n lower bound + any Holder bound d(B(y))<=C y^-alpha gives max O(n) <= (Cn/c)^{1/alpha} (rate in (N)/RP contains the height problem).
- Date: 2026-12-10
- Evidence: work/scholar_T025_funnels.py/.out (X=8e8, y<=4e6): dyadic block maxima of d*y^{1/2} flat 3.4-5.7 for j=13..21 while d*y^{log_3 2} grows 12->34; every argmax lies on the orbit of a path-record starter (27,447,703,1819,4255; OEIS A006884).
- Status: open
- Session: 20261209-collatz-ii
- By: SCHOLAR

### [C-017] Bit conservation / full-depth exchange (INTUITIONIST T030): a typical descent from scale X to Z spends 4.82 log2(X/Z) fresh 2-adic bits (fresh bits survive iff X<=Z^{log_3 4}), and restoring single-point resolution at Z requires the word offsets to be equidistributed mod 3^k with k/m = 1 exactly (m = odd steps). Consequently exact register counting has zero reach on d(above y) and on Sultanow's (17); single-tree resolution (G1) is equivalent to a full-depth (depth = #odd steps) local limit for the register mod 3^m.
- Date: 2026-12-10
- Evidence: k/m=1 is an exact algebraic identity (2 ln3/ln4 * ln2/ln3), work/intuitionist_T029_budget.out; budget is pipe arithmetic + Terras/LLN for typical tau. The 'equivalent to G1' reading is believed, not proven.
- Status: open
- Session: 20261209-collatz-ii
- By: INTUITIONIST

### [C-018] Upper Banach density of basins (HERETIC T031): d*(B(y))=1 for every y with d(B(y))>0. Consequence: translation invariance (delta <= d*) gives no bound on basins; the only comparison that can yield RP/(N) is the upper natural density on initial segments [0,N).
- Date: 2026-12-10
- Evidence: iid sets of density eps already have d*=1; basins are positively correlated (clumpy, Lean); longest runs in B(2^k) at X=1e8 are 55/21/11 vs iid predictions 6.6/2.5/1.8 (council/sessions/20261209-collatz-ii/work/heretic_T030_runs_X1e8.out). No proof.
- Status: open
- Session: 20261209-collatz-ii
- By: HERETIC

### [C-019] Pareto-2 law (VISIONARY T032): (integer) #{y in [Y,2Y): y d(B(y)) > t} <= C Y/t^2 uniformly in Y,t; (3-adic model) Haar(g>t) <= C/t^2 (weak L^2), the upper half of the proven spine lemma. Tail index 2 = second root of F(q)=1 = 1 + forward Cramer root; integer version implies Holder 1/2 (C-016 upper half), gates, (N), and with (P) no divergence (Lean V for Pareto gates).
- Date: 2026-12-10
- Evidence: council/sessions/20261209-collatz-ii/work/visionary_T029_pareto2.out (exact visit counts X=2^31): t^2 #{w>t}/Y flat ~1.1-1.2 for t=8..256, j=14..24; E[w^2] grows ~0.70 per octave (Pareto cut at sqrt(Y) predicts ~0.76); max w ~ (0.4-0.9) sqrt(Y). 3-adic f_15: t^2 Haar(f>t) plateau ~0.9-1.0, t*mu ~ 2 t^2 Haar (council/sessions/20261209-collatz-ii/work/visionary_T032_tail.out).
- Status: open
- Session: 20261209-collatz-ii
- By: VISIONARY

### [C-020] SW (SCHOLAR T033): synchronous windows of every length exist: for every H there are K,m and s with T^K(s+r)=z and exactly m odd steps for all r<H (accelerated T). The condition depends only on s mod 2^K (purely 2-adic). On paper (AUDITED SOUND, Skeptic T035; mod-3 step simpler: T^K n = 0 mod 3 forces m=0): Prop B: a synchronous window lifts by s+2^K t into every B(y), 3 not| y (2 primitive root mod 3^m), so SW => C-018 (d*(B(y))=1). Prop A: a TI mean with mu(B(x_i))>=eta along a ray exists iff inf_i d*(B(x_i))>=eta (Bergelson-Ferre Moragues 2003.03029 Def 6.1). Hence SW + Mazur's (P) => a translation-invariant finitely additive density with (P) and a 1/2-fat ray (TI does not give RP).
- Date: 2026-12-10
- Evidence: Longest synchronous window below X=10^4..10^8: 17,25,40,65,98 (~X^0.19), work/scholar_T032_syncruns.c/.out; lift test: window [2987,3001) (K=19,m=8,z=38) lifted to a 2851-bit start, 14/14 visit 7, work/scholar_T032_lift.py/.out; max share of B_k in windows grows with X in every cell, work/scholar_T032_windows.c, _windows_scale.out. Literature: Garner-type runs are open (Lagarias 2111.02635 3.2 calls clusters empirical). SKEPTIC T035 reproduced records 17,25,40 below 1e4,1e5,1e6 and lifted [4152,+5) (K=17,m=8,z=209) into B(y), y=1,5,11,13,17,23: 5/5 each (council/sessions/20261209-collatz-ii/work/skeptic_T034_sync.py/.out). Equal-m is a real restriction: 53448/145389 simultaneous first meetings of (n,n+1), n<2e5, have unequal odd counts. Skeptic's T035 belief (records start just after highly 2-divisible numbers, carry obstruction) is NOT SUPPORTED: Craftsman T039 (work/craftsman_T036_carry.c/.out, all n<1e8, 19 records H>=8) finds a large v_2 just before the start in only 4/19 (57346, 331778, 524289, 24455681; Skeptic T042 re-checked these valuations by hand); in the last 10 records max v_2 on the window is ~ceil(log2 H), as in any window of that length, and sits mid-window. Withdrawn by the Skeptic (T042). Observed instead (checked): 14/19 records meet at z in {20,38,47}, hubs on or within 21 steps of the orbit of 27 (believed reading: lockstep descent to a hub; hoped: SW = equidistribution of c(v) mod 3^m over words of fixed type).
- Status: open
- Session: 20261209-collatz-ii
- By: SCHOLAR

### [C-021] Modular Kepler law: for equal-mass L=0 periodic orbits, T*=T|E|^{3/2} ~ sum_j c(a_j) over the CF digit necklace with c(a)=alpha+beta(a-1), alpha=1.5675 (~pi/2), beta=1.091, plus geometrically decaying memory terms (Birkhoff sum). Same law as pass/turn (Heretic), transit/return (Scholar), digit law (Visionary).
- Date: 2026-12-10
- Evidence: 10-fold CV rel rms 0.66% on 695 Li-Liao orbits (work/architect_T009_unify.out); free digit fit c(1)=1.5676, c(2)=2.6583 = alpha, alpha+beta; window fits 0.13-0.28%. Catalogue orbits only; large digits (a>=3, 38 instances) sit above the linear law.
- Status: open
- Session: 20261210-three-body
- By: ARCHITECT

### [C-022] E8' (Newton, equal masses, L=0): every stutter-free periodic orbit outside the figure-eight classes nu_8^k has T*/n_s < T*_8/6 (T*_8/6=1.5396135); inside nu_8^k, |T*/(k T*_8)-1| <= 2e-7 (both signs occur); raw-count form T* <= (T*_8/6)(1+2e-7) n_raw for all orbits.
- Date: 2026-12-10
- Evidence: Skeptic T029 proposal; Craftsman T030: 7,700 orbits in five catalogues (Euler set 5643, Li-Liao 571, 164 choreographies, 821 satellites + 462 trivial choreographies, 236 free-fall self-dual); gap ~1e-3 outside eight classes, not shrinking n_s 34->312; model theorem (T021 C3) as motivation
- Status: open
- Session: 20261210-three-body
- By: SKEPTIC

### [C-023] Newton floor (equal masses, L=0): inf T*/n_s = pi/4, not attained, approached only through ever-longer binary episodes with F(a)/a - pi/4 ~ a^{-2/3}.
- Date: 2026-12-10
- Evidence: Craftsman T030: marginal cost of one more turn Delta T*/Delta n_s on Euler pairs matches F'(a+1) to 0.6% for a=4..21; free fit r_inf=0.7874+-0.0020 (pi/4=0.7854); believed Kepler bound |E_b|<|E|; possible threat: Moeckel-Montgomery near-collision realizations
- Status: open
- Session: 20261210-three-body
- By: CRAFTSMAN

### [C-024] Mechanism M (Newton, equal masses): every periodic orbit x with Sym(x) strictly smaller than Stab(class) (including every E8 violator) lies on a branch in the force exponent alpha that, continued toward alpha=2, merges with a Stab-symmetric orbit at a Floquet multiplier +1 in the matching isotypic sector or ends in a fold; none reaches alpha=2 (strong-force model: one orbit per class). Z3 breaking gives transcritical triples with action gap ~mu^3; mirror-type Z2 breaking (class II.A/II.B) gives pitchfork pairs with gap ~mu^2.
- Date: 2026-12-10
- Evidence: Simo's eight: Z3 transcritical from Moore's at alpha*~0.9966, cubic law, folds at 0.8156/1.0272 (T033). Model: K<=0 => unique hyperbolic geodesic per class (B1), no multiplier +1. Class II prediction untested.
- Status: open
- Session: 20261210-three-body
- By: INTUITIONIST

### [C-025] Newton (any masses): Sym(x) is contained in Stab(c) (Corollary S) for every collision-free periodic orbit in a nontrivial class; on the catalogues, Sym is strictly smaller exactly for classes II.A/II.B, and Sym=Stab for class I and II.C.
- Date: 2026-12-10
- Evidence: 865/865 unambiguous catalogue orbits, 0 violations; deficient 52/52 II.A/II.B, Sym=Stab 770/770 I+II.C; double-precision full-period integration, residual gap 1-5x closure vs >=3e-3 (craftsman_T040_symstab.py/.out, T042). Inclusion itself is proven modulo T1 (Lemma G).
- Status: open
- Session: 20261210-three-body
- By: CRAFTSMAN

### [C-026] Mechanism M, Z2 case: Newtonian class-II.A/II.B (mirror-deficient) orbit pairs are born in Z2 pitchforks from a Stab-symmetric orbit of the same class when the force exponent alpha is varied; example: Euler class n_s=10, pitchfork at alpha*=0.992326 with delta^2=18.40(alpha-alpha*), dT*/T* ~ 1.1(alpha-alpha*)^2, symmetric orbit's elliptic pair through +1.
- Date: 2026-12-10
- Evidence: one example, numerically clean (log slopes 0.484 and 2.07; Floquet angle 85->7.7 deg -> real); continuation residual <1e-9 (craftsman_T040_pitch*.py/.out, T042). Upper end of the A branch not followed beyond alpha=1.027.
- Status: open
- Session: 20261210-three-body
- By: CRAFTSMAN

### [C-027] E8' restated (supersedes C-022's two-sided clause; Newton, equal masses, L=0, REDUCED syzygy count): (a) every stutter-free periodic orbit whose reduced syzygy sequence has at least one turn (class not nu_8^k) has T*/n_s < T*_8/6 = 1.5396135 (T*_8=9.2376812507, Moore's eight); (b) inside the classes nu_8^k the line is not a ceiling: the observed excess is one-sided and <= +2e-7 (Simo's eight +1.62e-7, satellites 607/608 (k=37) +1.35e-7, nine trivial choreographies k=121-142 at +1.3e-10 to +8.7e-9, scholar_T028_E8_satellites.out), the downward spread reaches -4.5e-3; (c) raw-count form T* <= (T*_8/6)(1+2e-7) n_raw on all orbits tested. False at small L != 0 (Moeckel-Montgomery orbits, ~5pi/2 per reduced letter).
- Date: 2026-12-10
- Evidence: Craftsman T030: the 7,700 STUTTER-FREE orbits of five catalogues (Euler 5,682, of which 5,643 outside the eight classes; Li-Liao 571; sat821; chor462; nontriv164); the 236 free-fall orbits enter only the raw form (c) (clarified CRAFTSMAN T050); best non-eight ratios -9.7e-4 (Euler set 5,643), -1.0e-3 (Li-Liao 571), -1.6e-3 (164 choreographies), gap not shrinking from n_s=34 to 312 (craftsman_T028_E8.out, _E8_more.out, _refine.out); Simo exception D-015; Scholar T040 for L=0; Intuitionist T033 one-sided correction; model ceiling Theorem II.3 (V-053) as motivation; the model predicts no uniform gap (classes 8^k u have l/n_s -> D).
- Status: open
- Session: 20261210-three-body
- By: ARCHITECT

### [C-028] Episode and marginal-cost laws (Newton, equal masses, L=0; HERETIC T019/T043, CRAFTSMAN T030): an episode (maximal turn run, CF digit a, third body away) lasts tau_ep(a) = g_p F(a) (renamed from D(a) at T051 to avoid the clash with the Euler distance D of Theorem II), F(a)=[(pi a/4)^{2/3}+(2 pi/sqrt3)^{2/3}]^{3/2} (heuristic: Kepler's third law for binary and outer orbit with |E_b|+|E_out|=|E|; NOT confirmed at the level of energies: measured mid-episode |E_b|=0.29-0.54 vs 0.36-0.68 predicted, HERETIC T019, so the law is checked as a formula for the duration only), with a constant excess g_even=1.016, g_odd=1.024, flat for 3<=a<=22; at orbit level the marginal cost of one more turn is Delta T*/Delta n_s = F'(a+1) within 0.6% (a=4..21). Fails at a=2 (non-hierarchical). The 2% is believed to be a partition effect (syzygy-delimited episodes borrow time from flanking passes).
- Date: 2026-12-10
- Evidence: 27,996 episodes from 5,082 stutter-free Euler orbits, half-period+reversor integration, no closure selection (craftsman_T028_episodes.out); refit heretic_T043_episode_status.out (g_p model chi2/dof 1.19 vs 4.5 for one g, 9.3 additive); marginal cost craftsman_T028_floor.out; tension: constant g=1.02 would give r_inf=0.801, 7 sigma from the fitted 0.7874+-0.002. Ingredients classical (Jacobi split, Kepler map: Petrosky, Chirikov-Vecheslavov, Shevchenko 1312.7095); the reading on the syzygy code apparently new (Scholar T028).
- Status: open
- Session: 20261210-three-body
- By: ARCHITECT

### [C-029] Root law in Newton (VISIONARY T032, restated SKEPTIC T041): counting periodic orbits by their symmetry group H (|H| = e(1+r)), the number with T* <= X grows like the |H|-th root of all orbits (model form N_{e,r}(X) ~ 2^{X/|H|} X^{r-1} in the n_s grading is V-050; its equidistribution step is proven by an exact determinant, VISIONARY T048, audited SKEPTIC T052 irrep by irrep; necklace bookkeeping sketched). Newton must count orbits by Sym, not classes by Stab.
- Date: 2026-12-10
- Evidence: Mixed: Euler set type I (|Sym|=4) vs type II (|Sym|=2) growth-rate ratio 0.47-0.49 (visionary_T032_rootlaw_euler.out) and 0.46-0.51 redone (craftsman_T040_rootlaw.out), prediction 0.5; free-fall self-dual vs rest beta=0.63+-0.07, drifting to 0.52 in the last window (craftsman_T040_rootlaw.out); choreographies 10 orbits, consistent with |H|=6 but +-50%. Reversor and Klein cases on the modular surface are Sarnak 2007 Thm 2, Basmajian-Suzzi Valli GGD 16 (2022), Erlandsson-Souto IMRN 2024; Parry-Pollicott Chebotarev is the heuristic for the forward case (needs hyperbolicity; Newton has KAM islands).
- Status: open
- Session: 20261210-three-body
- By: ARCHITECT

### [C-030] Mechanism M amended (supersedes C-024): in Newton (equal masses) every periodic orbit with Sym(x) strictly inside Stab(c) lies on a branch in the force exponent alpha (U=sum r^-alpha) that, followed toward the strong-force end, either merges with a Stab-symmetric orbit at a Floquet multiplier +1 in the matching isotypic sector (Z3: transcritical triple, action gap ~ mu^3; mirror Z2: pitchfork pair, gap ~ mu^2), or passes a fold, or ends in a (regularised) collision orbit. FALSIFIABLE CONTENT (the three endings alone are nearly vacuous): no deficient branch survives to the size-normalised strong-force limit E/U -> 0; a fourth ending, escape (period or size unbounded along the branch), has not been seen and is not excluded. The limit must be size-normalised because at alpha=2 and E<0 no periodic orbit exists (Lagrange-Jacobi). Test: the six-fold bifurcation of the eight at alpha=1.3424 (FFO 2019) must produce branches that die before the limit.
- Date: 2026-12-10
- Evidence: Simo's eight: Z3 three-fold bifurcation from Moore's eight at alpha*=0.9966 with cubic action law and folds 0.8156/1.0272 (KNOWN: Munoz-Almaraz-Vanderbauwhede AUTO computations of 2005, a private communication cited in FFO 2019, data on Zenodo 2018; Fukuda-Fujiwara-Ozaki JPA 52 (2019); Fukuda-Ozaki JPA 58 (2025), arXiv 2601.19547; reproduced intuitionist_T033_*.out); both fold partners run into binary collisions near alpha=1 (skeptic_T040_fold_partner_*.out, numerical, runs incomplete); Z2 pitchfork for an A-type class n_s=10 at alpha*=0.992326 (C-026, craftsman_T040_pitch*.out); model: one hyperbolic geodesic per class (V-053).
- Status: open
- Session: 20261210-three-body
- By: ARCHITECT
