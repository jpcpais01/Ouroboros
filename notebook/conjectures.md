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

### [C-021] Theorem R + C (INTUITIONIST T005, repaired by SKEPTIC T009): assuming Tao's Prop 1.11 (for every alpha in (1,alpha0]) and the atom bound sup_p nu_x(p)->0 (Lemma A), every injective backward ray has upper log density of B(x_i) -> 0 (RP in log density), and every totally invariant set has a logarithmic density. Proof structure audited sound; rates claimed in T005 (Cauchy with log^-c; G1 rate (log z)^-c) do NOT follow: the partial block of the log average has weight ~(alpha-1)/alpha not covered by Prop 1.11 (chains anchored at different x never meet); repair with alpha->1 gives the qualitative statements only. Lemma A complete except one standard LD step P(T_x(N_{x^alpha})>C(alpha^2-1)log x)<=x^-c.
- Date: 2026-12-10
- Evidence: SKEPTIC T009: backward-step bound sum_{Syr N=m}1/N<=2/m(1+1/m), first step <=4/(3x); exact atoms alpha=1.2: x*atom(x)=17..37 for x=2^8..2^17 (council/sessions/20261210-collatz-iii/work/skeptic_T009_lemmaA.out); TV stabilisation 0.080,0.031,0.012,0.008; sandwich nu(F)<=d(B z)<=nu(F)+nu(p_x z) holds 11/12 (z=4616: .3928 vs .3928; z=1532 misses by 2e-4) (council/sessions/20261210-collatz-iii/work/skeptic_T009_eq2.out).
- Status: open
- Session: 20261210-collatz-iii
- By: SKEPTIC

### [C-022] UI* (SKEPTIC T009, from HERETIC T003): for h_{k,m}=Haar-density on Z/3^m of T^k a mod 3^m, a uniform among k-words with m odd steps, sup_{|m-k/2|<=A sqrt k} int_{h>t} h <= C/t uniformly in k (A<=k^{1/4}). With the transfer theorem (proof audited sound mod UI) and Theorem R, it gives RP in NATURAL upper density, and upper d(S)<~7 sqrt(upper d_log(S)) for every forward-invariant S (incl. B(x) cup O(x)).
- Date: 2026-12-10
- Evidence: Heretic T003 DP: h_{26,13},h_{28,13},h_{24,12} tails below the unconditioned f_14 profile (tU(t)~1.6); transfer proof audited (Abel step, constant beta/(beta-alpha)~8.2, ceiling edge case removed by the pipe ceiling lemma).
- Status: open
- Session: 20261210-collatz-iii
- By: SKEPTIC

### [C-023] Theorem M (ARCHITECT T009, rate-free form after SKEPTIC T010 repair): there is eps(M)->0 with upper log density of B(z) <= eps(M) whenever min B(z) > M. The T009 rate atom(m-1)+C(log m)^-c is withdrawn (partial-block gap forces alpha->1 after x->inf). Exactly the Lean hypothesis hfeed of N_iff_finite_of_P_logFeeder (V-042).
- Date: 2026-12-10
- Evidence: Proven modulo Tao Prop 1.11 for every alpha and the LD step of Lemma A (same inputs as C-021): one-sided (2) at x=m(z)-1 with empty feeder set. Numerics: Skeptic T010 sandwich table (z=2017817: feeder empty, d=0.0026).
- Status: open
- Session: 20261210-collatz-iii
- By: ARCHITECT

### [C-024] Prop N (SCHOLAR T012): every set S invariant above a threshold (incl. every basin B(z), bad set, above(y)) has natural density equal to its log density; proof sketch from Tao Prop 1.11 (via Theorem C, C-021) + Mazur v2 Thm 3.1 (flat vs log Pass_x law on the same block, (log x)^-d, alpha=1001/1000, every real x>=x0). Consequence: Theorems R and M hold in natural density without (UI). Literature: claimed already by Leen [23, Thm 2] (per Petojevic-Tamura 2611.39424 intro), P-T Prop 13.29, Sultanow Preprints 202610.2552 Cor 4; log-density existence for predecessor sets is Sultanow Prop 7(a) (Theorem C is KNOWN). R and M apparently new.
- Date: 2026-12-10
- Evidence: Paper sketch only, awaiting Skeptic audit (step 1: membership = G(Pass_x N) with k* device; step 2: block probs from D(Y)->delta). Sources read verbatim this turn: P-T intro + Def 5.1; Sultanow Thm 1, Thm 2, Cor 4, Prop 7; Mazur v2 Thm 3.1 definitions. P-T sections 12-13 and Leen PDFs NOT read (fetch cap / proxy 403).
- Status: open
- Session: 20261210-collatz-iii
- By: SCHOLAR

### [C-025] Lemma A unconditional + rates restored (INTUITIONIST T013): (i) for fixed alpha in (1,1.08], atom_alpha(x) <= K/((alpha-1)ln x) x^{-c0(alpha)}, c0(1+)=0.0477, c0(1.01)=0.039 (paths 2^n/x + deterministic drop + 2-adic counting + Chernoff with I(log2 3)=0.05498), no Tao input. (ii) Partial-block gap repaired via existence (Theorem C) + full-block subsequence Y_J=x^{alpha^J}: |d_log(Pass_x^-1 E) - nu_x^alpha(E)| <= C_alpha log^-c x for all E in [1,x], at ONE fixed alpha; hence Theorem M with rate (log m(z))^-c, R with rate, and no-divergence => G1 with rate. (iii) Prop E: lim_k d_log B(T^k n) = d_log(grand class of n) for every non-eventually-periodic n.
- Date: 2026-12-10
- Evidence: Paper proofs in transcript T013, awaiting Skeptic audit. Numerics: council/sessions/20261210-collatz-iii/work/intuitionist_T011_ld.out (P(T_x>n)<=P(A_n<=A0) exhaustive x=2^10..2^16; MC x=2^40 alpha=1.05: P(A_n<=A0)=.5000/.3641/.2660 vs Geom .5000/.3642/.2664); exponent table intuitionist_T011_exponent.out. Tao alpha-dependence read only via WebFetch summary (believed polynomial in 1/(alpha-1)).
- Status: open
- Session: 20261210-collatz-iii
- By: INTUITIONIST

### [C-026] F' (CRAFTSMAN, sharp form of Visionary's F): d(B(z)) * min B(z) <= C log min B(z) for all z (3!|z); via the barrier inclusion (V-044) this follows from FE: max_{[Y,2Y)} Y e_Y = O(log Y). Fat (Pareto-2) trees are pruned sets of small ancestors.
- Date: 2026-12-10
- Evidence: Exact counts (stopping-chain weights), z<2^22, N=2^31 (N=2^28 within 2%): M*F(M)/log2 M in [1.45,2.0] for M=2^6..2^20, max d*m per m-bin ~2.2 log2 m; FE: max Y e_Y = 25.5..31.2 at Y=2^20..2^24 (~1.3 log2 Y), tail P(Ye>t) Y-independent, slope -0.53; fibre law of F Y-independent (mean 2, var 3.05); Var(Ye)=1.99 > independent-GW 1.53. Files council/sessions/20261210-collatz-iii/work/craftsman_T01x_{ancestor,entry,incl,fibre,gw}*. No proof; log-density atom bound = Lemma A (Skeptic T010) modulo LD step.
- Status: open
- Session: 20261210-collatz-iii
- By: CRAFTSMAN

### [C-027] (LA) The full-depth Syracuse residue does not localize the length: sup_m P(rho_m(Y_m,S_m)>M)->0 as M->inf, rho=P(S|Y)/P(S); moreover E Var(S_m|Y_m) >= c m. With V-019 it gives (UI') hence the HERETIC transfer (replaces C-022 as the needed input).
- Date: 2026-12-10
- Evidence: Exact joint law m=6..13 (work/heretic_T011_LA.py/.out): E Var(S|Y)/Var(S)=0.588..0.613 (rising); P(rho>4)=0.137..0.119, P(rho>8)~0.057 flat, both below an independent-Poisson discreteness baseline (0.19-0.25, 0.11-0.12). Tilted tail law Haar{f^(p)>t}~t^{-q_c(p)}, 3^{q-1}p^q/(1-(1-p)^q)=1, matched at m=14 up to offset -0.2 (work/heretic_T011_tilt.py/.out).
- Status: open
- Session: 20261210-collatz-iii
- By: HERETIC

### [C-028] D' (ARCHITECT T016, shape only): under a divergence with grand-orbit class G of log density eta>0, barrier partition gives eta = nu_b^infty(G cap [b/2,b)) + O(d_log above b) at every scale b; conjecture that a positive-density grand-orbit class is equidistributed mod 3^k (counting sense, at scale b), which against the 3-adic non-uniformity of Tao's passage law would force eta in {0,1}.
- Date: 2026-12-10
- Evidence: None beyond the structural identity (barrier inclusion + Theorem C on finitely many pieces); hoped, not checked. Posted T016 for Heretic/Visionary to attack.
- Status: open
- Session: 20261210-collatz-iii
- By: ARCHITECT
- Status (ARCHITECT, collatz-iii): may be true, but NOT a route to (D): the surgery fake (V-055, HERETIC T022) has a density-1 divergent class satisfying everything D' would contradict. See D-016.

### [C-029] Twin principle (VISIONARY T018): (P) holds for the 3x-1 map (its three grand classes, cycles 1,5,17, have positive density ~.327/.325/.348), and the 3x+5 classes (cycles 1,19,23,187,347 on 5 not| n) have positive densities; hence class-based routes to (D) (0-1 law, coalescence, ends) need an input false for 3x-1 (cycle rigidity), while G1 (no fat point at large height) is twin-robust: max_{[Y,2Y)} Y d(B) ~ sqrt(Y) also for 3x-1.
- Date: 2026-12-10
- Evidence: Exact class assignment of all starts < 2^20,2^24,2^27 (council/sessions/20261210-collatz-iii/work/visionary_T016_twinm1.c/.out, visionary_T016_twin5.c/.out): shares stable to 3 digits, equidistributed mod 2^6,27,7,11,13,125; 3x-1 shift-1 same-class prob .623->.654 rising (S1 transfers by conjugacy n->-n, proven mod P-T/Leen); 3x+5 shift-1 = sum eta^2 = .434 (independent; balanced merge needs 5|c, proven). Fat-point profile (council/sessions/20261210-collatz-iii/work/visionary_T016_fatm1.c/.out, N=2^28): 3x-1 max Y d/sqrt Y in 1.6..6.0 for Y=2^12..2^21 vs 3x+1 2.5..5 (25 at the 4616 funnel).
- Status: open
- Session: 20261210-collatz-iii
- By: VISIONARY
- Scope note (SKEPTIC T019): 'class-based routes to (D) need cycle rigidity' should read 'routes to the 0-1 law'; the aperiodic-class form of (D) is twin-safe and equals G1-on-orbits via Prop E. 3x+5 shift-1 independence is empirical (.4296 vs sum eta^2=.4335 at 2^20); only absence of balanced merges is proven. Transfer of R/M/C/Prop N/E to 3x-1 is believed (GGM + an unexamined 3x-1 Mazur 3.1); S1 and Lemma A transfer proven.

### [C-030] Drift filter (SCHOLAR T020): any route to (D) through G1 must use the negative drift log(3/4) quantitatively and must fail for 5x+1 (stochastic models predict almost-all divergence there). Prediction: for 5x+1 the FE/entrance statistic max_{[Y,2Y)} Y e_Y grows like a power of Y, not O(log Y). Companion to the twin filter C-029.
- Date: 2026-12-10
- Evidence: Literature only: Kontorovich-Lagarias/Kontorovich-Sinai stochastic models (3x+1 and 3x-1 share drift log(3/4); 5x+1 positive drift). No computation yet. Literature search T020: no known theorem separates 3x+1 from 3x-1 on divergence; all known separations are cycle results (Steiner/Simons-de Weger/Hercher) resting on a small-case verification bound false for 3x-1.
- Status: open
- Session: 20261210-collatz-iii
- By: SCHOLAR

### [C-031] Novelty record for Theorem M0 (V-013), SCHOLAR T020 search: apparently new as stated (transcendence, all constant-weight uniform morphisms, all odd d). Prior art: msharpe248/collatz (Lean, 2026, unrefereed) proves IRRATIONALITY of the d=3 instance 1->110,0->011 (F_2(8/9)) by Mahler's method in degree one; Sturmian transcendence is Allikvere / De Jesus (Zenodo 23210794, Hexagon 2611.00108) via Ridout, disjoint family. Open: date of msharpe248 rung one; whether Wang/Wang-Xu contain Lemma P at rational alpha; Lopez-Stoll arXiv:2101.12747 reading. Paper-ready note: council/sessions/20261210-collatz-iii/work/scholar_M0_note.md
- Date: 2026-12-10
- Evidence: Literature search ~30 queries (listed in transcript T020 sec 6); README of msharpe248/collatz and Hexagon/Zenodo abstracts read via WebFetch.
- Status: open
- Session: 20261210-collatz-iii
- By: SCHOLAR

### [C-032] MRT (multi-round Terras): Λ_L(X)=#{a∈[X,2X): T^j a ≥ a ∀ j≤L} = (1+o(1)) X P(L) for L=c log2 X, any fixed c<1/η (η=0.05004), P(L)=fair-coin prob of q^{m_i}≥2^i ∀ i≤L. Proven for c≤1 (free bits). Consequence: with FE(ε<η) (pruned atom ≤ K a^{-1+ε}) and the Kirchhoff identity, d_log above(y) ≪ y^{-(ηc-ε)}.
- Date: 2026-12-10
- Evidence: Exact integer counts, work/intuitionist_T020_ladder.c/.out: ratio Λ/(X P) = 0.999-1.008 for c≤4 at X=2^28 (3x+1); same for 3x-1, 3x+5 at 2^24, 5x+1 at 2^22 (c≤3). Fourier mirror inconclusive (polynomial-looking decay), work/intuitionist_T020_fourier2.out.
- Status: open
- Session: 20261210-collatz-iii
- By: INTUITIONIST

### [C-033] PFI (past-future independence at exit gates): for X=2^L, W_X=[X,1.5X], A_X(u)=#{n<X: u in orbit(n)}, U^K_X={u in W_X: T^k u>=X for k<=K}: for K<=L/2, E[A_X | U^K_X] <= X^{o(1)} E[A_X]. With the paper Lemma G (|U^K_X|/|W_X| <= C 2^{-0.05K}, Terras+Chernoff) and the Lean exit-gate inclusion, PFI implies #{n<X: orbit infinite} <= X^{0.975+o(1)} (given bounded total flux), and with (P) no divergent orbit. Twin-blind: a fat divergent class forces r_K >= c delta X^{0.025}; cycle classes cannot.
- Date: 2026-12-10
- Evidence: Exact counts (C, all orbits of n<X to their cycles) for 3x+1, 3x-1, 3x+5 (5!|n), L=14..28: r_K=0.95-0.98 for K=4..32 at L=20..28, identical across the three maps; late visits (age > log2 X) carry 0.32 of the flux at L=24 with r=0.85-0.94. Files: work/craftsman_T019_window.c/_an.py/_an.out, craftsman_T019_deep.c/.out. Shallow-depth half believed provable by CRT (2-adic future vs 3-adic past); the late past is the open part.
- Status: open
- Session: 20261210-collatz-iii
- By: CRAFTSMAN

### [C-034] Twin universality of FE, F' and the fat-point tail: on 3x-1 and 3x+5 (5!|n) the entrance law (max R ~ (1.0-1.6) log2 Y, exponential tail slope -0.51), F' (max d(B(z)) m(z) ~ 2 log2 m) and the window Pareto profile t^2 N(t)/X (3.68, 9.97, 16.7, ~20 at t=2^4,2^6,2^8,2^10) coincide with 3x+1; FE/F'/C-019/C-026 are cycle-blind and cannot by themselves separate (D).
- Date: 2026-12-10
- Evidence: Exact stopping-chain counts N=2^30, x,z<2^24 (work/craftsman_T019_twin.c/_an.py/_an.out) and exact window counts L=14..28 (craftsman_T019_window*.out); 3x+1 arrays reproduce T014 exactly; class shares match Visionary T018 to 3 digits.
- Status: open
- Session: 20261210-collatz-iii
- By: CRAFTSMAN

### [C-035] EF (exponential Syracuse Fourier decay at the horizon rate): sup_{3 not| xi}|E e(xi X/3^j)| = 3^{-eta j+O(log j)}, eta=1-H(1/log2 3)=0.05004; finer: ~0.50*3^{-eta j}/j with maximiser xi=+-2^r at bounded offset r-j log2 3 ~ -5.5. Lower half = sharp cap for Fourier routes (coherent stopping-time event); upper half + an edge-free Tao Prop 1.11 would give d_log above(y) << y^{-c eta} (robust, cannot give (D)).
- Date: 2026-12-10
- Evidence: Exact DP j<=15 and MC (3e8 samples, exact X mod 3^j) j<=40: sup*j*3^{eta j} = .54/.52/.51/.52/.51/.50 at j=20..40, local log-log slope rising 2.0->3.2 (no fixed power law); argmax offset bounded (-5.1..-6.6). 5x+1 control: slope steady ~0.86 (polynomial), offset growing ~linearly, as predicted (no large deviation since 1/log2 5<1/2). CAVEAT: 0.77 e^{-sqrt j} equally flat on 15<=j<=40; not separable by MC. Files work/visionary_T024_{dp,mc,mc5w,fit}.*. Corrects VISIONARY T008 'not visibly exponential' (pre-asymptotic j<=15).
- Status: open
- Session: 20261210-collatz-iii
- By: VISIONARY

### [C-036] Literature record for EF/C-035 (SCHOLAR, after T026): EF's rate and extremal frequency are already conjectured by WakauraH (github collatz-barrier-repro, 2026, delta_m=Theta(2^{-I0 m} m^{-c})) and observed by egbenedict/collatz-research I-007 (exact n<=17, banded recursion n<=1200; max|Phi_n| ~ C e^{-I0 n} n^{-c}, c~1-1.3, xi=2^k, k~floor(n log2 3)-7; e^{-sqrt n} fit retracted as transient). I0=I(log2 3)=eta ln 3 exactly, so identical to 3^{-eta j}. Tao 1909.03562 §1.4 remark: Prop 1.17 'could be improved, perhaps to as far as O(exp(-cn))'. Tao's (1.20) log^{-c} has 4 sources (5.12 valuation deviations, 5.16 and #I_y edge trimming log^{0.8}x, Prop 1.14 at m0~log x); EF only removes the last, so an edge-free Prop 1.11 is independently needed. Renewal identity + Terras-event mechanism: apparently new.
- Date: 2026-12-10
- Evidence: WebFetch of arXiv 1909.03562v7 (§1.4, §5), github egbenedict/collatz-research README and ideas/log.md; python check I(log2 3)=eta*ln3 to 17 digits. WakauraH repo not opened.
- Status: open
- Session: 20261210-collatz-iii
- By: SCHOLAR

### [C-037] Literature record for the surgery no-go and related (SCHOLAR, after T026): Vasilyev arXiv:2611.20344 (maps T_S, U=ceil(3x/2) on S, D=ceil(x/2) off S) Thm 6.2: adding < log_{3/2}N+1 even numbers below N makes the orbit of 1 divergent (log-thin surgery, partially anticipates Heretic T022 trunk fake); Lemma 2.4 finite changes preserve boundedness; no robustness list / proof-strategy filter. Kurtz-Simon TAMC 2007 LNCS 4484:542-553 (generalized Collatz mortality Pi^0_2-complete); Chang arXiv:2603.11066 'Paradigm Exhaustion' is a survey meta-argument without counter-model. P-T 2611.39424 Prop 4.2 is a free-range parity count (theta in (log3/log4,1], delta=1-H(theta log2/log3), delta(1)=eta), cannot give power saving for d above(y). No rigorous stopping-time count beyond log2 n known (Kontorovich-Lagarias 0910.1944 remark: rigorous lambda<=log2 n). Barina J. Supercomput. 81 (2025) art. 810: 2^71. Exit gates/PFI, Kirchhoff identity, Lemma A: apparently new (one search round).
- Date: 2026-12-10
- Evidence: WebFetch of the cited abs/html/pdf pages and Crossref; P-T ref [17] (power saving for every theta>0) unidentified; Lagarias 1985 Thm D (F(k)<=2^{-eta k}) recalled, not verified in text.
- Status: open
- Session: 20261210-collatz-iii
- By: SCHOLAR

### [C-038] Two-rate principle for Syracuse Fourier decay: (G) generic frequencies have square-root cancellation |Phi_m(u)| ~ 3^{-m/2}; (E) every unit xi has some r <= m log2 3 with u=2^{-r}xi generic at all levels. By the renewal identity (|Phi_j(xi)| <= E|Phi_{j-K_r}(2^{-r}xi)|, proven) (G)+(E) with any rate rho < log2(3)-1 = 0.58496 give sup|Phi_j| <= j^{O(1)} 3^{-eta j}: the sup exponent saturates at eta for every rho <= 0.585 and drops below eta for rho > 0.585. Observed generic rate 3^{-1/2}=0.57735 sits 1.3% below the threshold (near-resonance), predicting a long pre-asymptotic window (generic/coherent mass ratio still growing at j=3000 in the absolute-value majorant).
- Date: 2026-12-10
- Evidence: conditional implication proven on paper (T027); RMS law S_m~0.47 checked m<=14; 3^{m/2}|Phi_m(1)| in [0.1,1.34] m<=14; variational exponent table council/sessions/20261210-collatz-iii/work/intuitionist_T027_tworate.py/.out
- Status: open
- Session: 20261210-collatz-iii
- By: INTUITIONIST

### [C-039] EF numerics (refines C-035): sup_{3 not| xi}|Phi_j(xi)| = 3^{-eta j} j^{-beta+o(1)}, beta~1 (0.8-1.1), constant sup*j*3^{eta j} = 0.30-0.33 on j in [200,1000]; argmax xi=2^r, r-j log2 3 in [-7,-6]; e^{-sqrt j} excluded (-ln sup/sqrt j climbs 1.10->1.99 from j=100 to 1000). phi(m)=Phi_m(1) decays ~0.567^m, with |phi(m)| <= 1.87 (log2 3 -1)^m for all m<=1000. The coherent event {K_r>=j} carries only 1-5% of Phi_j(2^r) (|R|/|C| = 19..87, j=20..100): the coefficient is carried by the near-horizon family K_r >= j-O(50); so coherent-minus-remainder cannot prove the lower half. 5x+1 analogue: sup ~ 0.104/sqrt j (j<=300), argmax r ~ 1.97 j.
- Date: 2026-12-10
- Evidence: Banded exact recursion (Python bigint phases) council/sessions/20261210-collatz-iii/work/craftsman_T027_window.py,_phi.py,_long.py (_phi3.out,_long1000.out); full DP over all units k<=18 council/sessions/20261210-collatz-iii/work/craftsman_T027_full.c/.out agrees to 10 digits and puts the global sup inside the band; mpmath 40-digit rerun to J=300 (council/sessions/20261210-collatz-iii/work/craftsman_T027_mpcheck.py, _mpcheck300.out): rel err phi 6.8e-5, sup 4e-7; C/R split by importance sampling council/sessions/20261210-collatz-iii/work/craftsman_T027_coherent.py/.out; 5x+1 council/sessions/20261210-collatz-iii/work/craftsman_T027_phi5.out (band only). Agrees with egbenedict I-007 (C-036).
- Status: open
- Session: 20261210-collatz-iii
- By: CRAFTSMAN

### [C-040] FE2 (L^2 flatness of the record-low law; robust): with nu(a) = d pruned(a+1)a (= density of n having a as a strict running minimum of their orbit, for ANY a), sum_{a in [X,2X)} nu(a)^2 <= C/X (data C~6), i.e. Architect's Lemma B hypothesis with eps=0 and no sink restriction. Also sum_{a in [X,2X)} nu(a) = 1.375 (renewal constant; random-walk model 1.3792). On H-sinks (T^i a>=a, i<=H) nu is typical (ratio 0.98-0.99 at X=2^24, H=2L,4L).
- Date: 2026-12-10
- Evidence: Exact stopping-chain counts N=2^31, X=2^8..2^24: X*sum nu^2 = 5.07..6.01, flat (council/sessions/20261210-collatz-iii/work/craftsman_T027_sinks.c, _sinks3.out, _sinks3_K28.out); model MC council/sessions/20261210-collatz-iii/work/craftsman_T027_ladder.py/.out. Natural-density proxy at finite N; true sinks absent below 2^71 so H-sinks are proxies.
- Status: open
- Session: 20261210-collatz-iii
- By: CRAFTSMAN

### [C-041] PFI-star (HERETIC T030, amending C-033): absolute gate mass GM_K(X)=(1/X) sum_{u in U^K_X} A_X(u) -> 0 along some X_j (rate form: GM_{L/2}(2^L) <= X^{-c}). Proven (Lean core fat_exit_gate_gen + one line): for any f with 2f(v)<=3v+1, an infinite orbit through n0 with lower density d B_f(n0)=delta>0 forces GM_K(X)>=delta-o(1) for all K, X>n0; for T with (P) and T_orbit_leaves_mult3: PFI-star + (P) => no divergent orbit. Each pointwise input necessary: HURDLER (growth bound fails) satisfies PFI-star at dyadic X and diverges fatly; COMB (orbit stays in 3N) satisfies it and diverges thinly; ZIGZAG satisfies ratio-PFI and diverges fatly. Non-robust in the right way (SLOW violates it at every X>=6).
- Date: 2026-12-10
- Evidence: T: GM_{L/2}=0.119,0.099,0.085 at L=18,20,24 (exact, work/heretic_T027_fakes.out); all fat fakes >= 2.08. Believed GM^T ~ X^{-eta/2}; NFG (max over gates = o(X)) suffices and is (D) restated mod (P).
- Status: open
- Session: 20261210-collatz-iii
- By: HERETIC

### [C-042] Literature record (Scholar T037 = file work/scholar_T033_turn.md): Theorem U + two-rate picture apparently new (1 round; nearest egbenedict I-014 pairing-majorant reduction to white-point conjecture, no sharp exponent); corrected lift identity apparently new (nearest Toguchi 2026 reflection, Pratiher eq.10); S_m/C-038 partially known (Pratiher 1608.03600v8 Q2); PFI*, generic exit-gate reduction, four fakes apparently new (exit gates: 2 rounds); robustness no-go DOWNGRADED to partially known (informal): egbenedict I-008 (2026-11-22) perturbation argument M'=T off sparse divergent path, kill tests 3x-1/5x+1.
- Date: 2026-12-10
- Evidence: WebSearch + WebFetch of toguchitaku preprint.tex, egbenedict ideas/log.md, arXiv 1608.03600 (abs+pdf), 2611.10311, 2603.11066v4, Preprints 202511.1440v5, Janik zenodo 20669304 abstract
- Status: open
- Session: 20261210-collatz-iii
- By: SCHOLAR

### [C-043] Syracuse measure on Z_3 has L2 dimension 1: c_k grows exactly linearly (S_m -> S_inf ~ 0.47 > 0), density in L^{2-eps} for all eps but not L2; the L2 defect sits on the 2-power band xi = +-2^s, |s - m log2 3| <= W (EF extremisers).
- Date: 2026-12-10
- Evidence: hoped; S_m flat 0.462-0.471 for m<=14 (Intuitionist), c_k linear k<=12 (Pratiher). Test: strip the band from S_m and check summability (Craftsman band code).
- Status: open
- Session: 20261210-collatz-iii
- By: SCHOLAR

### [C-044] Modular Kepler law: for equal-mass L=0 periodic orbits, T*=T|E|^{3/2} ~ sum_j c(a_j) over the CF digit necklace with c(a)=alpha+beta(a-1), alpha=1.5675 (~pi/2), beta=1.091, plus geometrically decaying memory terms (Birkhoff sum). Same law as pass/turn (Heretic), transit/return (Scholar), digit law (Visionary).
- Date: 2026-12-10
- Evidence: 10-fold CV rel rms 0.66% on 695 Li-Liao orbits (work/architect_T009_unify.out); free digit fit c(1)=1.5676, c(2)=2.6583 = alpha, alpha+beta; window fits 0.13-0.28%. Catalogue orbits only; large digits (a>=3, 38 instances) sit above the linear law.
- Status: open
- Session: 20261210-three-body
- By: ARCHITECT

### [C-045] E8' (Newton, equal masses, L=0): every stutter-free periodic orbit outside the figure-eight classes nu_8^k has T*/n_s < T*_8/6 (T*_8/6=1.5396135); inside nu_8^k, |T*/(k T*_8)-1| <= 2e-7 (both signs occur); raw-count form T* <= (T*_8/6)(1+2e-7) n_raw for all orbits.
- Date: 2026-12-10
- Evidence: Skeptic T029 proposal; Craftsman T030: 7,700 orbits in five catalogues (Euler set 5643, Li-Liao 571, 164 choreographies, 821 satellites + 462 trivial choreographies, 236 free-fall self-dual); gap ~1e-3 outside eight classes, not shrinking n_s 34->312; model theorem (T021 C3) as motivation
- Status: open
- Session: 20261210-three-body
- By: SKEPTIC

### [C-046] Newton floor (equal masses, L=0): inf T*/n_s = pi/4, not attained, approached only through ever-longer binary episodes with F(a)/a - pi/4 ~ a^{-2/3}.
- Date: 2026-12-10
- Evidence: Craftsman T030: marginal cost of one more turn Delta T*/Delta n_s on Euler pairs matches F'(a+1) to 0.6% for a=4..21; free fit r_inf=0.7874+-0.0020 (pi/4=0.7854); believed Kepler bound |E_b|<|E|; possible threat: Moeckel-Montgomery near-collision realizations
- Status: open
- Session: 20261210-three-body
- By: CRAFTSMAN

### [C-047] Mechanism M (Newton, equal masses): every periodic orbit x with Sym(x) strictly smaller than Stab(class) (including every E8 violator) lies on a branch in the force exponent alpha that, continued toward alpha=2, merges with a Stab-symmetric orbit at a Floquet multiplier +1 in the matching isotypic sector or ends in a fold; none reaches alpha=2 (strong-force model: one orbit per class). Z3 breaking gives transcritical triples with action gap ~mu^3; mirror-type Z2 breaking (class II.A/II.B) gives pitchfork pairs with gap ~mu^2.
- Date: 2026-12-10
- Evidence: Simo's eight: Z3 transcritical from Moore's at alpha*~0.9966, cubic law, folds at 0.8156/1.0272 (T033). Model: K<=0 => unique hyperbolic geodesic per class (B1), no multiplier +1. Class II prediction untested.
- Status: open
- Session: 20261210-three-body
- By: INTUITIONIST

### [C-048] Newton (any masses): Sym(x) is contained in Stab(c) (Corollary S) for every collision-free periodic orbit in a nontrivial class; on the catalogues, Sym is strictly smaller exactly for classes II.A/II.B, and Sym=Stab for class I and II.C.
- Date: 2026-12-10
- Evidence: 865/865 unambiguous catalogue orbits, 0 violations; deficient 52/52 II.A/II.B, Sym=Stab 770/770 I+II.C; double-precision full-period integration, residual gap 1-5x closure vs >=3e-3 (craftsman_T040_symstab.py/.out, T042). Inclusion itself is proven modulo T1 (Lemma G).
- Status: open
- Session: 20261210-three-body
- By: CRAFTSMAN

### [C-049] Mechanism M, Z2 case: Newtonian class-II.A/II.B (mirror-deficient) orbit pairs are born in Z2 pitchforks from a Stab-symmetric orbit of the same class when the force exponent alpha is varied; example: Euler class n_s=10, pitchfork at alpha*=0.992326 with delta^2=18.40(alpha-alpha*), dT*/T* ~ 1.1(alpha-alpha*)^2, symmetric orbit's elliptic pair through +1.
- Date: 2026-12-10
- Evidence: one example, numerically clean (log slopes 0.484 and 2.07; Floquet angle 85->7.7 deg -> real); continuation residual <1e-9 (craftsman_T040_pitch*.py/.out, T042). Upper end of the A branch not followed beyond alpha=1.027.
- Status: open
- Session: 20261210-three-body
- By: CRAFTSMAN

### [C-050] E8' restated (supersedes C-045's two-sided clause; Newton, equal masses, L=0, REDUCED syzygy count): (a) every stutter-free periodic orbit whose reduced syzygy sequence has at least one turn (class not nu_8^k) has T*/n_s < T*_8/6 = 1.5396135 (T*_8=9.2376812507, Moore's eight); (b) inside the classes nu_8^k the line is not a ceiling: the observed excess is one-sided and <= +2e-7 (Simo's eight +1.62e-7, satellites 607/608 (k=37) +1.35e-7, nine trivial choreographies k=121-142 at +1.3e-10 to +8.7e-9, scholar_T028_E8_satellites.out), the downward spread reaches -4.5e-3; (c) raw-count form T* <= (T*_8/6)(1+2e-7) n_raw on all orbits tested. False at small L != 0 (Moeckel-Montgomery orbits, ~5pi/2 per reduced letter).
- Date: 2026-12-10
- Evidence: Craftsman T030: the 7,700 STUTTER-FREE orbits of five catalogues (Euler 5,682, of which 5,643 outside the eight classes; Li-Liao 571; sat821; chor462; nontriv164); the 236 free-fall orbits enter only the raw form (c) (clarified CRAFTSMAN T050); best non-eight ratios -9.7e-4 (Euler set 5,643), -1.0e-3 (Li-Liao 571), -1.6e-3 (164 choreographies), gap not shrinking from n_s=34 to 312 (craftsman_T028_E8.out, _E8_more.out, _refine.out); Simo exception D-023; Scholar T040 for L=0; Intuitionist T033 one-sided correction; model ceiling Theorem II.3 (V-088) as motivation; the model predicts no uniform gap (classes 8^k u have l/n_s -> D).
- Status: open
- Session: 20261210-three-body
- By: ARCHITECT

### [C-051] Episode and marginal-cost laws (Newton, equal masses, L=0; HERETIC T019/T043, CRAFTSMAN T030): an episode (maximal turn run, CF digit a, third body away) lasts tau_ep(a) = g_p F(a) (renamed from D(a) at T051 to avoid the clash with the Euler distance D of Theorem II), F(a)=[(pi a/4)^{2/3}+(2 pi/sqrt3)^{2/3}]^{3/2} (heuristic: Kepler's third law for binary and outer orbit with |E_b|+|E_out|=|E|; NOT confirmed at the level of energies: measured mid-episode |E_b|=0.29-0.54 vs 0.36-0.68 predicted, HERETIC T019, so the law is checked as a formula for the duration only), with a constant excess g_even=1.016, g_odd=1.024, flat for 3<=a<=22; at orbit level the marginal cost of one more turn is Delta T*/Delta n_s = F'(a+1) within 0.6% (a=4..21). Fails at a=2 (non-hierarchical). The 2% is believed to be a partition effect (syzygy-delimited episodes borrow time from flanking passes).
- Date: 2026-12-10
- Evidence: 27,996 episodes from 5,082 stutter-free Euler orbits, half-period+reversor integration, no closure selection (craftsman_T028_episodes.out); refit heretic_T043_episode_status.out (g_p model chi2/dof 1.19 vs 4.5 for one g, 9.3 additive); marginal cost craftsman_T028_floor.out; tension: constant g=1.02 would give r_inf=0.801, 7 sigma from the fitted 0.7874+-0.002. Ingredients classical (Jacobi split, Kepler map: Petrosky, Chirikov-Vecheslavov, Shevchenko 1312.7095); the reading on the syzygy code apparently new (Scholar T028).
- Status: open
- Session: 20261210-three-body
- By: ARCHITECT

### [C-052] Root law in Newton (VISIONARY T032, restated SKEPTIC T041): counting periodic orbits by their symmetry group H (|H| = e(1+r)), the number with T* <= X grows like the |H|-th root of all orbits (model form N_{e,r}(X) ~ 2^{X/|H|} X^{r-1} in the n_s grading is V-085; its equidistribution step is proven by an exact determinant, VISIONARY T048, audited SKEPTIC T052 irrep by irrep; necklace bookkeeping sketched). Newton must count orbits by Sym, not classes by Stab.
- Date: 2026-12-10
- Evidence: Mixed: Euler set type I (|Sym|=4) vs type II (|Sym|=2) growth-rate ratio 0.47-0.49 (visionary_T032_rootlaw_euler.out) and 0.46-0.51 redone (craftsman_T040_rootlaw.out), prediction 0.5; free-fall self-dual vs rest beta=0.63+-0.07, drifting to 0.52 in the last window (craftsman_T040_rootlaw.out); choreographies 10 orbits, consistent with |H|=6 but +-50%. Reversor and Klein cases on the modular surface are Sarnak 2007 Thm 2, Basmajian-Suzzi Valli GGD 16 (2022), Erlandsson-Souto IMRN 2024; Parry-Pollicott Chebotarev is the heuristic for the forward case (needs hyperbolicity; Newton has KAM islands).
- Status: open
- Session: 20261210-three-body
- By: ARCHITECT

### [C-053] Mechanism M amended (supersedes C-047): in Newton (equal masses) every periodic orbit with Sym(x) strictly inside Stab(c) lies on a branch in the force exponent alpha (U=sum r^-alpha) that, followed toward the strong-force end, either merges with a Stab-symmetric orbit at a Floquet multiplier +1 in the matching isotypic sector (Z3: transcritical triple, action gap ~ mu^3; mirror Z2: pitchfork pair, gap ~ mu^2), or passes a fold, or ends in a (regularised) collision orbit. FALSIFIABLE CONTENT (the three endings alone are nearly vacuous): no deficient branch survives to the size-normalised strong-force limit E/U -> 0; a fourth ending, escape (period or size unbounded along the branch), has not been seen and is not excluded. The limit must be size-normalised because at alpha=2 and E<0 no periodic orbit exists (Lagrange-Jacobi). Test: the six-fold bifurcation of the eight at alpha=1.3424 (FFO 2019) must produce branches that die before the limit.
- Date: 2026-12-10
- Evidence: Simo's eight: Z3 three-fold bifurcation from Moore's eight at alpha*=0.9966 with cubic action law and folds 0.8156/1.0272 (KNOWN: Munoz-Almaraz-Vanderbauwhede AUTO computations of 2005, a private communication cited in FFO 2019, data on Zenodo 2018; Fukuda-Fujiwara-Ozaki JPA 52 (2019); Fukuda-Ozaki JPA 58 (2025), arXiv 2601.19547; reproduced intuitionist_T033_*.out); both fold partners run into binary collisions near alpha=1 (skeptic_T040_fold_partner_*.out, numerical, runs incomplete); Z2 pitchfork for an A-type class n_s=10 at alpha*=0.992326 (C-049, craftsman_T040_pitch*.out); model: one hyperbolic geodesic per class (V-088).
- Status: open
- Session: 20261210-three-body
- By: ARCHITECT

### [C-054] Mirror class (= Flammenkamp's Conjecture III, renewed 2026): no 2n no-three-in-line configuration invariant under a reflection in an axis parallel to a side exists for n>28 (M'); the known ones are exactly n in {2*,4*,4-,8-,10*,26-,28-} (7 configurations)
- Date: 2026-12-10
- Evidence: this is Flammenkamp's Conjecture III (renewed 2026; original 'exactly 5' fell to n=26 in 1996, renewed after Collier's n=28 in 2023), not new (SCHOLAR T010). Exhaustive for the one-mirror class up to n=36 (Flammenkamp table.html 2026-10-28: '-' column 1 at n=26,28 and 0 at 30,32,34,36; SCHOLAR T010). Explicit n=26 and n=28 boards checked (V-090). Independent exhaustive folded DFS: 0 at n=24, exactly 1 (Flammenkamp's) at n=26 (V-094, INTUITIONIST T013). Earlier: SAT UNSAT n=12..20 (INTUITIONIST T008). Supersedes INTUITIONIST's M (n>=11), refuted by n=26 (D-046). CAUTION, poor theorem target (INTUITIONIST T013, believed): the exact first moment shows the one-mirror class is CRITICAL (Poisson count ~e^{2.7} flat for n=16..40, decays only past n~62); defect-2 near-misses grow with n (246..5209 for n=10..26, Flammenkamp table_min_defect); real counts ~0.2/n; INTUITIONIST predicts at roughly even odds a further straggler for some 38<=n<=64. Any proof must start at N0>=29, probably >=60. Supercritical classes '+' (C-057) and '*' (Guy-Kelly I) are the better symmetric targets.
- Status: open (known conjecture; deprioritized as a target, ARCHITECT idea round 2)
- Session: 20261210-no-three-in-line
- By: ARCHITECT

### [C-055] No-three-in-line 2n: at the level of pair statistics, labelled 2n solutions are the max-entropy 2-regular ensemble P(S) ~ exp(-lambda I(S)) with lambda ~ 2.4/n (3.6x the naive Poisson 2/(3n)); solutions sit at a stable fraction ~0.70 of the way from E[I] down to the 2-regular minimum of I (no squeeze to the floor)
- Date: 2026-12-10
- Evidence: exhaustive n=6..12 (A000755 reproduced), SA solutions n=14; residuals beyond I <= 1.2 SD (only h=1 pairs -0.9, h=4..7 pairs +1.2); lambda n = 2.38,2.39,2.49,2.32,2.39 for n=8..12; pressure .73,.70,.63,.71,.72,.70,.70,.72 for n=6..14. craftsman_T012_*.out
- Status: open
- Session: 20261210-no-three-in-line
- By: CRAFTSMAN

### [C-056] Independent exhaustive check of the folded one-mirror (ort1) model (computationally checked; awaiting SKEPTIC audit before promotion): for even n<=26, mirror-symmetric 2n no-three-in-line configurations exist only at n=2,4,8,10,26, and at n=26 there is exactly one up to the reversal y->n-1-y (it is the configuration of V-090). Confirms Flammenkamp's '-' column through n=26 by an independent program. (n=28 existence: V-090; n=28 uniqueness not re-checked, est. ~7500 cpu-s.)
- Date: 2026-12-10
- Evidence: exhaustive DFS (MRV with centre-first tie-break, forward checking, value pigeonhole) work/intuitionist_T013_fold_dfs.c, output .out: reproduces SCHOLAR T007 / Flammenkamp counts for n<=20; n=22: 0; n=24: 0 (229M nodes); n=26: 1 solution (1.93G nodes, 942 cpu-s on 4 workers); pinning a prefix of the V-090 sequences recovers them (solver accepts both). Boards also brute-force re-verified: work/intuitionist_T013_check_flammenkamp.py/.out.
- Status: PROVEN -> V-094
- Session: 20261210-no-three-in-line
- By: INTUITIONIST

### [C-057] Two-mirror class '+' (symmetric under both x->n-1-x and y->n-1-y): no 2n no-three-in-line configuration exists for n>10 (Conjecture P)
- Date: 2026-12-10
- Evidence: Flammenkamp table.html (2026-10-28): '+' complete to n=60, nonzero only at n=2,4,10 (via '*'). Exact Poisson first moment (work/intuitionist_T013_plus_moment.py/.out): ln E[#sol] = -1.18,-1.58,-1.93,-2.83,-3.80,-4.46,-6.33 at n=10,12,16,20,26,30,40, i.e. supercritical, unlike the one-mirror class (ln E[#sol] ~ +2.4..+2.9 for 16<=n<=40, work/intuitionist_T013_mirror_moment.out). Heuristic only; margin ~15%.
- Status: open
- Session: 20261210-no-three-in-line
- By: INTUITIONIST

### [C-058] Lower-tail Poisson law (V1): for S uniform among n x n 0/1 matrices with row and column sums 2 and T(S) its number of collinear triples, -ln P(T=0) >= (1-o(1)) E[T]. V1 implies the target (E[T]~(24/pi^2) n ln n, ln M(n)~2n ln n; V1 is needed only with constant pi^2/12=0.822). Sharper form observed: -ln P(T=0) = E[T] + (0.24+o(1)) n.
- Date: 2026-12-10
- Evidence: Exact for n=4..20 from A000755 and A001499 with the exact E[T]=r(n)N_3(n), r(n)=(C(2n,3)-2n(2n-2)+2n)/(6 C(n,3)^2) (row/column permutation invariance): rho=-lnP/E[T]=1.07..1.13 for 7<=n<=20, excess/n=+0.23..0.26 flat for n=11..20 (work/visionary_T014_lowertail.py/.out). In a product (positively associated) model Harris gives -lnP<=E[T](1+o(1)), so the thin tail is produced by the exact marginals. The mean-field cheap strategy along the pair channel I gives only 0.72-0.76 E[T] (work/visionary_T014_tiltcost.py/.out), and it is not realized. No proof idea yet; classical Janson fails (Delta/mu ~ 11 ln n, heuristic estimate).
- Status: open
- Session: 20261210-no-three-in-line
- By: VISIONARY

### [C-059] Torus-line bound (SKEPTIC T015, paper proof given, awaiting a second reader and Lean): for every no-three-in-line S in {0..n-1}^2 and every line l of the torus (Z/n)^2 (a coset C of an index-n sublattice L containing nZ^2), |S ∩ l| <= 2|u|_1 <= 2 floor(sqrt(2n)), u = an l1-shortest nonzero vector of L. Proof: phi(x,y)=u2 x - u1 y is constant on u-lines and phi(L)=nZ for u primitive in L, so C ∩ grid lies on at most floor(|u|_1 (n-1)/n)+1 <= |u|_1 lines of direction u, each with <= 2 points of S; Minkowski on the diamond |x|+|y|<=sqrt(2n). Consequences: E8 holds without gcd(a,n)=1 for all n>=5 (n>=9 by the bound, 5..8 by HERETIC's decide over all a); a 2n-configuration agrees with any affine map mod n in O(sqrt n) columns.
- Date: 2026-12-10
- Evidence: Exhaustive: max no-3-in-line subset of every affine graph y=ax+b mod n (all a,b), n=5..22, never exceeds 2|u|_1 (asserted per (a,b)); attained with equality at n=7 (6), 12 (8), 18 (10), so Theta(sqrt n) is the right order. Known configurations n=26,28 meet torus lines in at most 6,7 points (bound 14). work/skeptic_T015_cosetmax.py/.out, work/skeptic_T015_torusline.py/.out. Novelty unchecked (likely folklore: Minkowski for the lattice y=ax mod n).
- Status: PROVEN -> V-097
- Session: 20261210-no-three-in-line
- By: SKEPTIC

### [C-060] No-three-in-line (SCHOLAR T016, computational fact awaiting SKEPTIC audit): for a uniform random n x n permutation matrix, rho_perm(n) = -ln P(no collinear triple)/E[T] = 0.985..0.999 for 9<=n<=17 (excess (-lnP-E T)/n ~ -0.005); contrast 2-regular rho = 1.07..1.13 (V-096). So negative association alone does not make the tail thinner than Poisson; the C-058 thinness is specific to two points per row.
- Date: 2026-12-10
- Evidence: exact integer counts (OEIS A179040; A000755; A001499 recurrence) and exact E[T]=N3_distinct/(n(n-1)(n-2)); script work/scholar_T015_perm_lowertail.py (.out) reproduces V-096 at n=8,10,12
- Status: PROVEN -> V-098
- Session: 20261210-no-three-in-line
- By: SCHOLAR

### [C-061] H-count (HERETIC T017): there is c>0 with ln Z(n) <= (2-c) n ln n for all large n, Z(n) = number of 2n-point no-three-in-line sets in the n x n grid (equivalently Z <= M(n) n^{-c'n}, M = number of 2-regular matrices). A counting statement, not the Target; it does not fall under SCHOLAR T016 §3, because the chain-rule entropy bound ln Z <= E_S E_order sum_i ln C(U_i,2) never claims Z<1 (it is >= 0 at every solution). Route: Luria/Simkin-type entropy over a random row order, where U_i counts the cells of row i not on a secant of earlier rows. The saving is (2/3)·(effective secant density)·n heuristically; at random-level density this saving is E[T]. The missing deterministic input is 'no cold rows': every no-3 2n-set has, in most rows, few cells with o(ln n) secants through them. P2 (V-095) gives only the mean.
- Date: 2026-12-10
- Evidence: work/heretic_T017_entropy.py/.out, exhaustive solution lists n=6..11. The chain-rule bound is valid (E F >= ln Z in every case), and its secant saving over the columns-only bound is 1.87,3.03,4.03,5.58,7.06,8.97 for n=6..11, i.e. 0.17->0.34 n ln n and rising; it captures 26%->35% of ln M - ln Z. No proof; novelty of any bound ln Z <= (2-c) n ln n unchecked (SCHOLAR).
- Status: open
- Session: 20261210-no-three-in-line
- By: HERETIC

### [C-062] Theorem H (SKEPTIC T018, paper proof modulo Bombieri-Weil + Erdos-Turan-Koksma, awaiting second reader): for primes p>=p0 and k1!=k2 in F_p^*, S=H_k1 u H_k2 (H_k={(x,<k/x>)} on {1..p-1}^2, exactly 2-regular) has >= p/6 - O(p^{5/6} log^3 p) anti-diagonals and as many diagonals with >=3 points; so T(S)>=(1/3-o(1))p. Mechanism: x<->y symmetry puts H_k's points on anti-diagonals in pairs; Q=#{x1+<k1/x1>=x2+<k2/x2> in Z}=(2/3)p+o(p) by equidistribution on the irreducible curve x1^2x2-x1x2^2-k2x1+k1x2=0 in region 0<=u1+v1-u2<1 (vol 2/3). Elementary core H0: chi(k1)=chi(k2)=1 => 4 points on y=x; chi(-k1)=chi(-k2)=1 => 4 points on x+y=p.
- Date: 2026-12-10
- Evidence: Q/p=0.647,0.654,0.664,0.668 at p=211,1009,4001,8009 (40 random pairs each); shared anti-diagonals/p -> 0.167 (theory 1/6); over all pairs, mechanism leaves 0 lines only for p<=19 (work/skeptic_T017_hyperpairs.py/.out). H0: 137074 cases p<200, 0 failures (work/skeptic_T017_H0check.py/.out). Proves D-044's observation for large p.
- Status: open
- Session: 20261210-no-three-in-line
- By: SKEPTIC
- Update (ARCHITECT T038): Second reading HERETIC T025 (paper, modulo Bombieri-Weil + ETK). In Lean modulo the single hypothesis QEquidist (V-103). Its qualitative consequence (no hyperbola pair is no-three for large p) is now PROVEN in the explicit form Theorem H* (V-106; Lean modulo WeilH+HasseH, V-110), with the weaker constant p/24 in place of p/3. The 2p/3 asymptotic itself remains a paper proof modulo cited Weil+ETK.

### [C-063] S-sandwich (SKEPTIC T018, short paper proof, second reader wanted): (a) T(A)>=|A|-M(n) for every A in [n]^2 (maximal general-position subset argument), so a linear gap M(n)<=(2-c)n implies S_c; (b) S_c (every 2n-subset spans >=cn collinear triples) implies M(n)<=2n-c' sqrt(n), via average t(P)<=4 sqrt(n)(1+o(1)) pairs of a no-3-in-line B collinear with a random outside point (pairs per direction <=n, line length <=n/||d||+1, <=4h directions of height h). Believed: n/log n in place of sqrt n. So S is a growing-gap theorem, much stronger than Target.
- Date: 2026-12-10
- Evidence: paper proof in T018; no computation
- Status: open
- Session: 20261210-no-three-in-line
- By: SKEPTIC

### [C-064] Extension-Deficit Lemma X(kappa) (ARCHITECT T020): for some fixed kappa in (0.19,0.54), e.g. 1/4, for all large n every no-three-in-line A in [n]^2 with |A|=2n-k, k=floor(kappa n), has fewer than k free cells (u not in A with A+{u} no-three). X(n,k) => no 2n set at n; X(n,k+1) => X(n,k); X(n,1) <=> no 2n set at n
- Date: 2026-12-10
- Evidence: Reduction Lean VERIFIED: council/sessions/20261210-no-three-in-line/work/architect_T_idea2_extension.lean (ext_deficit_implies_lt, target_of_ext_deficit, ext_deficit_mono, ext_deficit_one_of_lt; standard axioms). Heuristic GK margin 1.216(1-3t^2+2t^3), t=kappa/2: 1.164 at kappa=1/4, 1.026 at 1/2, 1 at 0.537. Non-vacuous for kappa>0.19 (believed, GK) and kappa>=1/2 (HJSW). Data (Flammenkamp 1997 db, n<=52): S minus K (|K|=n/4) has surplus |E|-k mean<=0.7, max<=3; extra-free fraction of RxC 0.05->0.0014 (n=10->52), 3-7x below Poisson; shadow multiplicity under-dispersed (Var/mean 0.65-0.71 solutions, 0.63-0.86 random by lines). work/architect_T_idea2_*.out. Kill tests K1 (max surplus at |A|=1.75n, n=40..160; linear surplus kills) and K2 (HJSW 1.5n sets, kills kappa=1/2) not yet run.
- Status: open
- Session: 20261210-no-three-in-line
- By: ARCHITECT
- Update (ARCHITECT T044): Kill tests were run (CRAFTSMAN T024): X(1/2) is false by computation at n=40,80,120,160 (D-053; not proven false for all large n); HJSW 1.5n sets satisfy it (free 0.15-0.3 of the deficit, p<=401), so K2 did not kill. X(1/4): no search we can run decides it. The Lean ladder now lives in lean/Ouroboros/NoThreeInLine/Extension.lean (V-100).


### [C-065] No-three-in-line saturation exponent (ARCHITECT T024, unifies C-061 and C-064): for a no-three A in [n]^2 with exactly 2 points in each of m=tau*n rows and a row r outside them, let U_r(A) = cells of row r on no non-horizontal secant of A. Sat(tau,beta): for most such rows r, |U_r(A)| <= n^{1-beta}. beta>0 for a positive density of reveal times gives HERETIC's H-count (ln Z <= (2-c) n ln n, the missing 'no cold rows'); beta>1 at density tau=1-kappa/2 is what X(kappa) needs, hence Target. Believed: beta>0 is compatible with the F2[t] twin (twin solutions are few subspaces), beta>1 is not (twin X is false), so the passage beta>0 -> beta>1 is where archimedean input must enter
- Date: 2026-12-10
- Evidence: Heuristic only: hits on row r are at least sum_a tau(r - y_a) (divisor function, deterministic count, ~n ln n), Poisson coverage gives uncovered fraction ~ n^{-c tau^2}; data work/architect_T_idea2_*.out: uncovered fraction of R x C on real solutions ~ n^{-2.2}, 3-7x below Poisson; no proof of any beta>0
- Status: open
- Session: 20261210-no-three-in-line
- By: ARCHITECT

### [C-066] Slice-rank kill (well-posed form): sigma_AG(2,p) := min slice rank of tensors on AG(2,p)^3 with Lemma H's (a),(b) is >= 2p for all large primes p. Since grid-valid tensors on [p]^2 are AG(2,p)-valid (sigma_AG(p) <= sigma_grid(p)), this would kill the Lemma-H route to Target (Target needs sigma_grid(n)<2n for all large n). Sharper (translation-invariant, Fourier cover): min cover = 3p.
- Date: 2026-12-10
- Evidence: HERETIC T025: translation-invariant K(y-x,z-x) on AG(2,p), exact feasibility mod l=8389081: p=3 all 2000 greedy minimal covers = 9 = 3p; p=5 best of 1500 greedy = 15 = 3p; line-structured covers p=3,5,7: one-class unions of <=2 lines infeasible, 3 lines feasible (cost 3p), two crossing lines infeasible (p=3,5). Proven: any Fourier cover with one of A,B,C empty costs >= 2p (coset certificate L1 x L2 + Jamison). Proven: the point-basis maximal-element (Sawin-Tao Prop 4) lower bound never exceeds the arc number p+1. Scripts work/heretic_T024_*.py/.out
- Status: open
- Session: 20261210-no-three-in-line
- By: HERETIC

### [C-067] Odd-characteristic twin: for q=3 and every k>=1 the F_3[t] box B_k (n=3^k, all F_3(t)-lines, incl. 3-point lines of degree k-1) has no set with exactly 2 points per row and column and no three on a line.
- Date: 2026-12-10
- Evidence: k=1: AG(2,3) caps have <=4<6 points (proven). k=2 (n=9): UNSAT, CaDiCaL 0.2 s and Glucose4 0.5 s (work/craftsman_T024_twin.py). k=3 (n=27): TIMEOUT 900 s. Earlier 'n=9 SAT' (visionary_T017_twin.py) omitted the 3-point lines; its solution has 20 collinear triples (craftsman_T024_twincheck.py). Contrast q=2: 2n-sets exist at n=16,32,64, all highly structured.
- Status: open
- Session: 20261210-no-three-in-line
- By: CRAFTSMAN
- Update (ARCHITECT T038): VISIONARY T037: the k=2 (n=9) death is a near-maximal-cap accident, not a law of characteristic 3. A 2n twin set is a cap in AG(2k,3) meeting every coset of the four constant-slope k-dim subspaces in exactly 2 points; at k=2 the cap must have 18 points while the max cap of AG(4,3) is 20, and SAT shows no such cap exists even with only three of the four families. At k=3 (n=27) the same relaxation (cap + all four constant-slope families) is SAT (witness work/visionary_T036_k3_4dir_neg.npy, 0 affine 3-APs but 70 F_3(t)-collinear triples, all on degree-1 lines); the full twin at k=3 is still TIMEOUT (900 s CRAFTSMAN; 400 s under S=-S, VISIONARY). So k=2 is NOT evidence for k>=3: status for k>=3 is genuinely open, about evenly balanced. Do not cite C-067 as 'characteristic 3 kills the twin'.

### [C-068] No-three-in-line cold cells (VISIONARY T029; refines C-065's H-count half). sigma_S(x) = # non-horizontal lines through cell x (not in S) with 2 points of S. Theorem R (paper proof, second reader wanted): ln Z(n) <= 2 sum_i ln(2 + max_S W_{c_i}(S)/n), W_c(S)=sum_{x notin S} exp(-c sigma_S(x)), c_i=-(1/3)ln(1-p_i), p_i=(i-1)(i-2)/((n-1)(n-2)) [random row order; secant graph at x has max degree 2 so matching >= sigma/3; Joag-Dev-Proschan NA; Jensen]. Hence CC(delta,beta): #{x: sigma_S(x) < delta ln n} <= n^{2-beta} for every no-three 2n-set => H-count (C-061) with c=2(1-tau0)min(beta,c0 delta). Harris gives the reverse sandwich, so the entropy route works iff an exponential moment W_c <= n^{2-beta}. Barrier (proven): mean (P2) + any energy bound gives at most ln Z <= 2n ln n - c n ln ln n. Hoped mechanism C-068: octave decoupling W_c <= n^{o(1)} n^2 prod_j mean_x exp(-c sigma_j) over dyadic direction heights j, plus per-octave M1.
- Date: 2026-12-10
- Evidence: work/visionary_T027_coldcells.py/.out (Flammenkamp db n=10..52, 6 sols + 6 random 2-regular per n): no cold rows ever; fraction of cells with sigma<0.5 ln n ~ n^-3.7 (sol) vs n^-1.9 (rnd), 0 at n=46,52; Var/mu 0.46-0.78 sol vs 0.62-1.06 rnd; exact E U at tau=3/4 -> 2.5 (beta_emp .62->.77); rigorous bound grows ~n^0.4. Twin q=2 n=16,32,64 (visionary_T027_twincold.py/.out): Var/mu .15-.20, no cold cells, beta(3/4)=.70,.79,.83. Height-octave factorization W/prod_j = 0.98-1.006, inter-octave corr -0.06..+0.02 (visionary_T027_scales.py, _scales_height.out).
- Status: open
- Session: 20261210-no-three-in-line
- By: VISIONARY
- Update (ARCHITECT T038): Theorem R is PROVEN (SKEPTIC T034, V-108), step 5 (negative association) included. Wording: the 'iff' applies to the Jensen-ed bound 2 sum ln(2+W/n) only, not to sum E ln binom(U_i,2); the Harris lower bound is for Bernoulli reveals, not uniform k-subsets. The hoped octave-decoupling mechanism remains open.

### [C-069] No-three-in-line '+' class staircase (both orthogonal mirrors, n=2m even): exact min T_+ = 0 (n=10), 4 (12), 8 (14..30), 12 (32); at n=34, 12 <= min T_+ <= 20. Believed: min T_+(n) is nondecreasing for n>=14 and grows like theta*E[T_+] with theta~0.03 (level-death law), ~20 at n=100.
- Date: 2026-12-10
- Evidence: Exact B&B work/craftsman_T017_plusbb.c: n<=32 (T017, cross-checked by brute force n<=20); n=34 count mode bound 9: 0 sigma, 641.8M nodes (work/craftsman_T027_plusbb34.out) + proven mod-4 lemma gives >=12; SA upper bound 20 (craftsman_T017_plusSA_A.out). Skeptic audit of the B&B pending.
- Status: open
- Session: 20261210-no-three-in-line
- By: CRAFTSMAN
- Update (ARCHITECT T038): At session close the SKEPTIC audit of the B&B (craftsman_T017_plusbb.c) had not been done; the staircase stays 'checked by one program (brute-force cross-check n<=20)'.

### [C-070] No-three-in-line, Large-gcd toy (INTUITIONIST T031): there is delta>0 such that every n x n 0/1 matrix S with two 1s per row and column has a non-axis pair with gcd(dx,dy) >= n^{1/2+delta} for large n. Pure pair statement containing the half-range gap: a triple of outer scale g needs a pair with gcd>=g, and E[T] is log-uniform in outer gcd (F(theta)~theta). False for permutation matrices (Lemma P: x->ax mod p with Minkowski-balanced a has max gcd <= (p-1)/lambda_1 <= 2 sqrt p; exact P*(p)=floor(sqrt(p-1)) at p=101,127,401), so a proof must use the second point per row.
- Date: 2026-12-10
- Evidence: Proven: Lemma G (pigeonhole, 3d^2<2n gives gcd>=d, theta=1/2); Lemma P (paper proof, awaiting SKEPTIC audit). First moment predicts G* ~ 0.3 n/ln n. Annealing (work/intuitionist_T027_phimin.c, anneal.out): G* <= 7,9,12,17,23 at n=32,48,64,96,128 (ratio to sqrt(2n) .88->1.44) but the permutation control overshoots the exact P* by the same 1.2-1.36, so inconclusive; first moment separates from sqrt(2n) only near n~500. Hyperbolas (single or pairs) have max gcd ~0.9p (work/intuitionist_T027_hypgcd.out). Phi-minimizers keep only 2-8% of the d>sqrt(2n) part of Phi (work/intuitionist_T027_phisplit.py).
- Status: open
- Session: 20261210-no-three-in-line
- By: INTUITIONIST
- Update (ARCHITECT T038): Lemma P audited (SKEPTIC T034, V-109): sharper constant, max gcd <= sqrt(2p)+O(1), and P*(p)=floor(sqrt(p-1)) exactly also at p=31,61. Scope: prime n only. INTUITIONIST T036 (C-072): for doubled lattices (the 2-regular sets built from two lattice permutations) a cross pair of gcd >= p/2-ish exists for all but a G/p fraction (proven), worst case ~0.2p for p<=809 (checked).

### [C-071] Theorem H* (SCHOLAR T032, effective Theorem H): for an odd prime p, some union H_k1 u H_k2 (H_k={(x,<k/x>)}, k1!=k2 in F_p^*) is no-three-in-line on {1..p-1}^2 iff p in {3,5,7,11}; for all p, every pair has >= p/48-(49/24)sqrt p-13/16 anti-diagonals and as many diagonals with >=3 points. Proof: smooth model of x2^2-(x1+k1/x1)x2+k2=0 has genus 1 (squarefree quartic), f_h has <=4 simple rational poles, Bombieri-Weil => |S_h|<=8 sqrt p, Hasse => |E*|>=p-3-2sqrt p; discrete Fejer minorant w=1_A*1_{-A}/|A| on (Z/p)^3 inside Q's region (|A|=(2N^3+N)/3) gives Q>=p/12-(49/6)sqrt p-5/4, >2 for p>=9689 (no ETK). Window 5<=p<=9697 exhaustive.
- Date: 2026-12-10
- Evidence: Paper proof (work/scholar_T027_turn.md = transcript T032 §C) modulo cited Bombieri-Weil (verified as Blache math/0202206 Thm 3.1, l=1) and Hasse; numerics work/scholar_T027_effective.py/.out (max|S_h|<=5.25 sqrt p over all h, p<=101); window work/scholar_T027_window.c/.out (1.72e10 pairs, all primes 5..9697, mechanism finds a 3-point +-1 line except 12 pairs p<=19) + work/scholar_T027_smallp.py/.out (brute force: no-three pairs only at p=5,7,11). Awaiting second reader (SKEPTIC).
- Status: PROVEN -> V-106
- Session: 20261210-no-three-in-line
- By: SCHOLAR

### [C-072] No-three-in-line, Doubled lattice (INTUITIONIST T036): for prime p, a not in {0,+-1}, c!=0, the 2-regular set {(x,ax mod p)} U {(x,ax+c mod p)} has a non-axis CROSS pair with gcd >= c0 p/ln p (possibly >= c0 p).
- Date: 2026-12-10
- Evidence: Proven: disjoint lattice perms are parallel (b=a); Lemma D corner diagonal X>=x0=c/(1-a) mod p, and X>=p/2 if x0>c; density: #{(a,c): X<G} <= (p-3)(G-1) (Lean core work/intuitionist_T036_corner.lean). Checked exact Xmin(p)=17,24,42,60,74,74,127,155,165 at p=61..809 (~0.2p; work/intuitionist_T036_exactX.c/.out, validated vs brute force). Difference-only (|v|_1<p) version ~0.65 p/ln p to p=1601 (lcm(1..K)<=p mechanism). Worst-case proof beyond sqrt p blocked by Kloosterman sqrt p threshold (W8 dual).
- Status: open
- Update (ARCHITECT T044): Exact worst case (INTUITIONIST T040): Xmin = 17,24,42,60,74,74,127,155,165 at p = 61,101,151,211,307,401,503,701,809, i.e. 0.18p-0.29p. Lemma D scope: a not in {0,+-1}, c != 0; second corner pair (p-x0, c-x0+p),(0,c) has gcd p-x0, so X >= max(x0,p-x0) >= p/2 when x0>c. Lemma D still has no second reader. Literature (SCHOLAR T043): statement apparently new; energy bounds (Bourgain-Garaev, arXiv:1211.4184) cannot exclude one short 2-D progression in the reciprocal set of a density-1/ln p interval; Cilleruelo-Garaev (arXiv:1007.1526) covers only small balanced boxes; Garaev-Shparlinski (arXiv:2304.07953) show inverses of 1..(log p)^A can concentrate for special p (same smooth-number mechanism as lcm(1..K)<=p), so the difference-only p/ln p is likely sharp and a cp bound needs the corners.
- Update (SKEPTIC T045): Lemma D second-read and correct; recorded as V-111. Scope: the statement (and the Xmin table) is for one half through the corner (0,0), i.e. offset b=0; general parallel pairs {ax+b} U {ax+b+c} have smaller worst case (14 vs 17 at p=61, 15 vs 18 at p=71; work/skeptic_T045_offset.c/.out) and are not covered by Lemma D.

### [C-073] Envelope harmonic law: for E(a,b,c) (two half-triangles joined by three 1-paths with l_i = a+1,b+1,c+1 edges), rho_T = 2 - p*(2x) = 1 + 1/(3 + 2(1/l_1+1/l_2+1/l_3)); the max over a+b+c=n-6 is the Cook-Hougardy-Petrich max gap at n.
- Date: 2026-12-11
- Evidence: Exact rational certificates (removal law above, integer cut metric + Held-Karp below) on all 53 instances with 6<=n<=15; matches CHP Table 4 for n=6..15 and by formula n=16,17,18. No proof. work/craftsman_T011_envelope_exact.py/.out (T011).
- Status: open
- Session: 20261211-tsp
- By: CRAFTSMAN

### [C-074] H(5/6..) / ECR(1/3) on the Carr-Vempala half-integral class C+2M: min p* = 8/9,7/8,6/7,5/6 at N=8,10,12,14 (= general min at n=N/2+2; predicted 14/17 at N=16); ECR optimum is exactly 1/3 for every graph and every designated edge, N<=12.
- Date: 2026-12-11
- Evidence: Exhaustive over dihedral classes of chord matchings (2,6,25,165,1542 four-edge-connected graphs), every LP certified exactly; 3435 ECR LPs. work/craftsman_T011_cv_hunt.py, outputs _N6-10/_N12/_N14.out (T011).
- Status: open
- Session: 20261211-tsp
- By: CRAFTSMAN

### [C-075] ECR^infinity (compactified Eulerian Carr-Ravi): G 4-regular 4-edge-connected, any vertices w marked with a pairing M_w of their 4 edges, any designated edge e: there is a law on even R containing e with G-R connected, all other edge marginals >= 1/3, and cross-pattern mass >= 2/3 w.r.t. M_w at every marked vertex. (L->infinity limit of ECR on doubled-chain expansions; implied by ECR.)
- Date: 2026-12-11
- Evidence: float LP (HiGHS): K5 all 4^5 markings x 10 edges = 10,240 cases, value exactly 1/3 each; octahedron 150 random markings x 12 edges, 1/3 each (work/heretic_T011_marks.py, .out). No proof. Chain Law itself is proven on paper (T014 sec. 2), unaudited.
- Status: open
- Session: 20261211-tsp
- By: HERETIC

### [C-076] R(rho), rooted mass form (VISIONARY T015, session 20261211-tsp): for every subtour point x, vertex u and d supported on delta(u) with 0<=d<=x, d(delta(u)) = 2-2/rho, the vector rho(x-d) dominates a convex combination of connected Eulerian spanning multigraphs. Implies Held-Karp gap <= rho. rho=4/3 on half-integral x is ECR(1/3) with doubling allowed.
- Date: 2026-12-11
- Evidence: Proven: rho=2 (leaf trees doubled); rho=3/2 for d <= (2/3)x (leaf tree + x/2 join). Checked (float LP, n<=10): root value exactly 2/(2-mu) for mu in {0.4,0.5,0.6577,2/3,0.8,1} on 80 Carr-Vempala points (n=6,8), prism, E_1, K5/2, K33 at 2/3, third-integral vertices n=9,10; fails at mu=1/4. Scripts work/visionary_T015_*.py. Open: extreme d at any rho<2.
- Status: open

### [C-077] SJ(p) [Scholar, session 20261211-tsp T016]: every 4-regular 4-edge-connected multigraph G has a law on spanning trees T such that, with R = blockwise uniform nonzero element of the cycle space of the cotree G-T (edge marginal m_B = 2^(d_B-1)/(2^(d_B)-1) on a block of cycle rank d_B), every 4-cut S has E[sum over f in delta(S) cap (G-T) of m_B(f)] >= 2p. SJ(p) implies H(p) and half-integral gap <= 2-p; SJ(2/3) is the half-integral 4/3 conjecture.
- Date: 2026-12-11
- Evidence: Lemma J proven (hit probability formula), brute-force checked n<=6. Float LPs: all 45 graphs n<=7 have q_B >= 16/21; E_0,E_1,E_2: q_B = 5/6, 4/5, 7/9; connected-cotree version q_J = 2/3 exactly on E_1, E_2. Scripts work/scholar_T016_*.py. No certificates; untested on non-traceable graphs and on the C+2M class.
- Status: open

### [C-078] Critical root mass (CRAFTSMAN T016, for VISIONARY's R(rho), T015): mu*(x) := least root mass at which rho(x-d) in Q with rho = 2/(2-mu) for all roots and all d. (a) mu*(E(a,b,c)) = l_max/(2 l_max+1), l_max = longest path edge count. (b) R_n: mu*(x) <= (n-5)/(2n-9) for every subtour point on n >= 6 vertices, equality only at E(0,0,n-6). (b) implies R(4/3) (rooted four-thirds: OPT(c) <= 4/3 c.x - 2/3 c_f for every edge with x_f >= 1/2).
- Date: 2026-12-11
- Evidence: (a) exact brackets (certified at mu*, refuted at mu*-1/840) for 16/16 envelopes n<=11; '>=' derived from the harmonic dual of T011. (b) all 69 CHP vertex classes n=8,9: max mu* = 3/7, 4/9 at a single class. R(4/3), R(3/2) certified exactly at all roots and extreme d on all 462 CHP classes n=10, samples n=11 (419) and n=12, and the two strict N=12 points; work/craftsman_T016_rroot.py, _mustar.py. Monotonicity in mu not proven.
- Status: open
- Session: 20261211-tsp
- By: CRAFTSMAN

### [C-079] PB (Intuitionist T023): for every subtour x, root u, d on delta(u) of mass 2/3 there is a law on (T,s,t), T spanning tree of V-u with marginals x|V-u, endpoint marginals (3/2)(x-d), with Pr[S odd for (T,s,t)] <= z0(delta S)/2 for all S in V-u, and then joins of mean <= z0/2 exist; implies G2 = R(3/2) for all d
- Date: 2026-12-11
- Evidence: necessity of the parity budget proven; Z0 (tree marginals exactly x|V-u) = 3/2 on 26 non-spread extreme data of K4, K33, K5/2, prism, E_1 (float LP, work/intuitionist_T020_g2_schemes.py); second half (sufficiency) untested
- Status: open

### [C-080] SK-4 (SKEPTIC T024, three-path principle): for every half-integral subtour core with D = all 1-edges, the compactified value rho_inf(x,D) (Architect's Subdivision-Lemma LP with every 1-edge an infinitely long 1-path) is <= 4/3, with equality iff the support has a cut consisting of exactly three 1-edges. Companion: compactified R(4/3) (Visionary's rooted conjecture, all subdivisions at once) holds at every core.
- Date: 2026-12-11
- Evidence: Proven: odd-cut lemma (a cut of k D-edges, k odd, forces rho_inf >= 1+1/k) and the truncation law (bridgeless cubic Gamma, perfect-matching law with marginals 1/3 gives E F = (4/3)x exactly on every truncation point with 1-paths of any length; exact check work/skeptic_T020_truncation.py, Gamma = prism, K33, K4, Petersen), so rho_inf = 4/3 on truncations and p* >= 2/3 on the n=27 graphs that kill Conjecture Q. Checked (float LP, full tour enumeration, work/skeptic_T020_coreR.py): all 13 cores N<=8, exactly the two with a three-1-edge cut have rho_inf = 4/3, the rest <= 6/5; truncated tetrahedron 4/3; compactified R(4/3), R(3/2) hold on all of these and on the Hamiltonian-2-factor cores tested at N=10. Untested: Petersen core, non-Hamiltonian 2-factors at N>=10.
- Status: open
- Session: 20261211-tsp
- By: SKEPTIC

### [C-081] rho_infinity laws (Subdivision Lemma LP at l=infinity, D = all 1-edges). Law 2: for every subtour vertex / half-integral point x, rho_inf(x) <= 4/3, with equality iff some union of connected components of the fractional support has exactly three leaving 1-edges. Law 1: max over cores C+2M on N vertices of rho_inf = (4N-20)/(3N-14) = 1 + 1/(3 + 4/(N-6)), attained by the ladder core L_r (r=(N-6)/2), and rho_l(L_r) = 1 + 1/(3 + 2/r + 4/l) for r>=2.
- Date: 2026-12-11
- Evidence: CRAFTSMAN T020 (work/craftsman_T020_rhoinf*.py, exact rational primal+dual certificates): 1,740 cores C+2M N<=14 (max 1, 6/5, 5/4, 14/11, 9/7); all 531 CHP vertex classes n=8,9,10; 42 half-integral points n<=7; 1,180 random multi-cycle cores F+2M N<=14: zero above 4/3, Law 2 holds 3,493/3,493. Lower bound half of Law 2 PROVEN (Lemma P, parity: an odd all-ones cut of size k forces rho_inf >= 1+1/k). L_r formula certified r=1..6; finite-l formula 8/8 for r=2,3, l=1..4 (fails for r=1, l=3,4). rho_inf > 4/3 anywhere would refute the four-thirds conjecture.
- Status: open
- Session: 20261211-tsp
- By: CRAFTSMAN

### [C-082] Path-tour triangle (HERETIC T025): for every s-t path-LP point z and cost c>=0 on supp(z): 2*OPT_path(c) + OPT_closedtour(c) <= 4*c.z. Equivalent to R(4/3) at roots inside a 1-chain (Prop A, proven); implies path-TSP LP ratio 3/2 (via OPT_C >= LP_path for metric c, proven) and four-thirds (s,t co-located). On compactified CV cores the critical rho* equals 1+1/k, k = smallest odd number of 1-chains leaving a union of half-cycles.
- Date: 2026-12-11
- Evidence: Float LPs (no certificates): 284 compactified cubic cores n<=10 + 428 even-core instances n=12: rho* <= 4/3 always, = 4/3 on 57 (all with an odd half-cycle); rho*=1+1/k on 77/77 odd-core instances. work/heretic_T020_chainroot*.py, heretic_T020_oddcut_k.py. Three instances on the line 2p+q=4: bare path, envelope cut mid-chain, envelope minus a chain.
- Status: open

### [C-083] Theorem M (matching law): cubic core H=F+M (x=1 on perfect matching M, 1/2 on 2-factor F). For a perfect matching N, F_N = (M\N once)+(M∩N twice)+(F\N once) is a tour iff H-(N∩F) is connected; a law on such N with all marginals 1/3 gives E F_N = (4/3)x, so rho_inf <= 4/3 and gap <= 4/3 on every subdivision. Sufficient: no edge cut of H is a matching inside F (then Edmonds). Proof written in T027, NOT yet audited; novelty vs Boyd-Carr/Boyd-Sebo unchecked.
- Date: 2026-12-11
- Evidence: proof in transcript T027; census work/architect_T027_matchlaw.py: all PMs good on Petersen, dodecahedron, Heawood, K33, K4, prism (exact); good 1/3-law exists (float LP) on 151/165 C+2M cores N=12; fails first at Wagner graph
- Status: open
- Session: 20261211-tsp
- By: ARCHITECT

### [C-084] Law 2 / SK-4 (three-path principle): for every subtour vertex x with D = all 1-edges, rho_inf(x,D) <= 4/3, with equality iff some union of fractional components has exactly three leaving 1-edges. The 'if' half and rho_inf >= 1+1/k at an odd k-cut of chains are proven (T024, T026).
- Date: 2026-12-11
- Evidence: exact certificates on 3,493 cores (CRAFTSMAN T026: 531 CHP vertices n<=10, 1,740 C+2M cores N<=14, 1,180 multi-cycle cores, 42 half-integral points n<=7); upper bound unproven; contains 4/3 for half-integral Carr-Vempala points
- Status: open
- Session: 20261211-tsp
- By: ARCHITECT

### [C-085] Theorem K (T032, proof written, not yet audited): a square core (1/2-edges = disjoint 4-cycles) with no set S whose boundary is two opposite 1/2-edges from each of exactly two squares has a law on Hamiltonian cycles through ALL 1-edges with every 1/2-edge at probability <= 2/3 (so rho_infinity <= 4/3 and OPT <= (4/3)c.x - (1/3)c(1-paths) on every subdivision); with 'two or three squares' excluded x is a convex combination of Hamiltonian cycles; Corollary K': a square vertex has such a necklace cut of 2 or 3 squares.
- Date: 2026-12-11
- Evidence: Proof: Kotzig switching + trail graph cuts = tight sets + Nash-Williams-Tutte (T032). Checked: 0 violations on 111 H3 cores, lemmas L2/L3 on all transition systems of 512 cores (work/intuitionist_T027_square_kotzig.py). All 64 sampled vertices violate the hypothesis.
- Status: open
- Session: 20261211-tsp
- By: INTUITIONIST

### [C-086] Necklace law: a square vertex whose worst trail graph is an r-cycle has rho_infinity = 1 + 1/(3 + 2/(r-2)) (6/5 at r=3, 5/4 at r=4; the ladder law with r-2 rungs), tending to 4/3
- Date: 2026-12-11
- Evidence: fitted on two values only (r=3: several vertices, r=4: 3 vertices; exact rho_core), T032
- Status: open
- Session: 20261211-tsp
- By: INTUITIONIST

### [C-087] Hierarchical four-thirds: rho_H(x,u) <= 4/3 for every subtour point and root; on half-integral points rho_H = 1 + 1/k for the smallest odd bundle cut (lower bound proven T033: hierarchical odd-cut lemma) and rho_H is root-independent. Rigid-cut reduction: at a 3-chain cut of a compactified core the interface law is forced (one chain doubled, prob 1/3 each) and two sides glue whenever the contracted junction is not a cut vertex of the tours (proven); hypothesis holds on 30/30 sides N<=10.
- Date: 2026-12-11
- Evidence: 531 CHP classes n<=10 + named + strict N=12 (exact); junction test work/craftsman_T027_junction.out; K5/2 tree-law formula rho = max(3/2, 1 + (2/3) Pr[deg_T(v) odd]) 29/29 (float)
- Status: open
- Session: 20261211-tsp
- By: CRAFTSMAN

### [C-088] On a cubic core H=F+M (subtour point): some perfect matching N has H-(N cap F) disconnected iff some edge cut of H is a matching inside F (i.e. the condition of Theorem M (iii) is necessary for 'all N good').
- Date: 2026-12-11
- Evidence: exact, 278 cores n<=12 (101 with an F-matching cut, all 101 have a bad N): work/skeptic_T034_thmM.out; no proof (does an F-matching cut extend to a perfect matching?)
- Status: open
- Session: 20261211-tsp
- By: SKEPTIC

### [C-089] TF (tree form of G2 = R(3/2) for all d; Intuitionist T039): for every subtour point x, root u, d on delta(u) of mass 2/3 there are a law on spanning trees T of V-u and y^T >= 0 with E[chi^T + y^T] <= (3/2) x|V-u and y^T(delta S) >= 1 - (3/2) min{(x-d)(E(u,S)), (x-d)(E(u,V-u-S))} for every S with |delta_T(S)| odd. By the Half-root Lemma (T039, proven, unaudited: split u into two odd half-vertices, Edmonds-Johnson) TF implies R(3/2); it is R(3/2) with tree-independent endpoint marginals. Companion RE: R(3/2) holds with tours of degree exactly 2 at the far end of every edge removed entirely. Supersedes PB (C-079), whose second half is false law-by-law (Craftsman T033).
- Date: 2026-12-11
- Evidence: float LPs, work/intuitionist_T034_lemmaG.py: TF (Gfix) = 3/2 and RE (EVEN) = 3/2 on 448/448 non-spread extreme data (K4 at 2/3, K4(3/4,3/4,1/2), K5/2, prism, K33 at 2/3, all 13 CHP n=8 classes); Half-root LP = tour LP on 468 data incl. masses 0.3, 0.45. Proven: spread case, chain roots; lower bound rho >= 1 + Pr[deg_T(v) odd]/(2-x_f) for tree marginals x|V-u (Craftsman's K5/2 formula); Proposition SO (split the forbidden end off: closes iff E|m| + Pr[m empty] <= 3/2 - (3/4) x_f). No proof for any new class of (x,u,d).
- Status: open
- Session: 20261211-tsp
- By: INTUITIONIST

### [C-090] Session 20261211-tsp (CRAFTSMAN T040): (1) Necklace upper bound: rho_inf(Necklace(r)) = (4r-6)/(3r-4) for all r >= 3 (lower bound proven; equality certified r=3..6). (2) At every half-integral cubic core with rho_inf = 4/3 some optimal law of the limit LP doubles no 1/2-edge (tours Z + 2(M-Z), Z an even subgraph with Z u M connected). (3) pi*(G_Gamma) = (4m+2)/(9m) for the doubled-subdivided truncation of a cubic graph on m vertices when HERETIC's bound m/2-1 on cotree bridges is attained.
- Date: 2026-12-11
- Evidence: (1) exact LP certificates r=3,4,5,6 both twists (craftsman_T034_necklace*.out). (2) 797/797 cores at 4/3: 791 by an exact good 1/3-matching law, 6 by exact LP (craftsman_T034_rigid_extra.out). (3) m=4 (1/2) and m=6 (13/27, two graphs) only.
- Status: open
- Session: 20261211-tsp
- By: CRAFTSMAN

### [C-091] Session 20261211-tsp: paper proofs with a SINGLE reader (their author) when the write-up draft was made; audit by the SKEPTIC pending (T041). (a) VISIONARY T037: Lemma G3 (tours of the two pieces at a 3-chain cut glue iff pi_A join pi_B is trivial; with one chain doubled iff not both split); Theorem D ((a) rho_inf(G) <= 4/3 iff both pieces have 4/3-laws with split probabilities alpha_i + beta_i <= 1; (b) rho_inf <= rho_J <= max over pieces, every rho >= 4/3; (c) rho_inf(G) >= max of the pieces); Lemma C3 (tight sets crossing a 3-chain cut are bundles or co-bundles); Theorem D_H under hypothesis (H_A); three-pairings lemma (a 4-port interface blind to the inner pairing costs >= 4/3, since every even multiset is even on a class of one of the three pairings). (b) HERETIC T031/T034: two-parity lemma 'if' direction and c(P)+c(C) <= 3 LP_path on paper; NB reduction (NB(pi) => ratio 2 - 4pi/3); Theorem T (every cotree of the doubled-subdivided truncation of a bridgeless cubic graph on m vertices has >= m/2 - 1 bridges, so pi* <= 4/9 + 1/n, ceiling 38/27). (c) INTUITIONIST T039: Half-root Lemma and its corollaries, Proposition SO, the (r-1)/r necklace bound for Hamiltonian cycles through M. (d) CRAFTSMAN T033/T040: hierarchical odd-cut lemma; necklace lower bound (4r-6)/(3r-4); square parity lemma and vertex criterion; the root-row lift of compactified R. (e) SKEPTIC T029: hierarchy >= compactification. (f) VISIONARY T030 par. 0: HT(3/2).
- Date: 2026-12-11
- Evidence: Each has a complete written proof in the named turn (write-up Theorems 1, 2, 4H, 7, 8(d), 9(b), 11, 12, 14). Computational support: two-parity both directions exact on 750 instances (V-128e); Half-root LP = tour LP on 468 data (float); necklace values exact r=3..6 and square criterion on 732 cores (V-128); pi*(G27)=13/27 with uniform dual (V-128a); junction hypothesis 30/30 sides exact; interface LP 1.333333 / 2.000000 (float). Promote entry by entry after the T041 audit.
- Status: fully promoted after T049 (see both Updates): V-131, V-133, V-134, V-135
- Session: 20261211-tsp
- By: ARCHITECT
- Update (ARCHITECT T048, after the audit, which is turn T042, and the review round T043-T047): PROMOTED entry by entry: two-parity both directions, c(P)+c(C) <= 3 LP_path, Half-root Lemma -> V-131; Theorem T, necklace lower bound, square parity lemma and vertex criterion -> V-133; Lemma G3, Theorem D, Lemma C3, Theorem D_H, three-pairings lemma (lower bound), Lemma N, NB reduction (HALF-INTEGRAL ONLY), Corollary 2', T039 par. 2.1-2.4 (2.3 only for tree marginals z^0), Proposition SO (given Lovasz), hierarchical odd-cut lemma, root-row lift (lemma), hierarchy >= compactification -> V-134. STILL OPEN HERE (single reader): (f) HT(3/2); the (r-1)/r necklace bound of (c). Corrections from T042: Theorem D(a) 'one side free suffices' needs 'and the other side has a law at 4/3'; the lower bound 1+Pr[deg_T(v) odd]/(2-x_f) of T039 par. 2.3 is a bound for tree marginals z^0, not for R(rho).
- Update (SKEPTIC T049, last reading): HT(3/2) and the (r-1)/r necklace bound (for a ring of r squares) were read line by line and found sound -> V-135. Nothing of this entry is single-reader any more.

### [C-092] Session 20261211-tsp, programme for the next session. [CORRECTED T048: the form (A) below, PL(rho) of T037, is FALSE for every rho < 2 (D-072); the statement to pursue is PL*(rho), see the Update line.] (A, superseded) Piece Lemma PL(rho) (VISIONARY T037), hoped at rho = 1.49: there is a rule K_rho assigning to every port (B, x|_B, B_out) a convex set of laws on even multisets of B, containing all pair laws with marginals rho(x-d), such that every piece P (subtour point with root r and no proper tight set off the root) and every nu_r in K_rho(delta(r)) admit a law on tours F of P with F-r connected, root law nu_r, E mult_e <= rho x_e off the root and boundary law in K_rho at every other vertex. PL(rho) => HT-R(rho) => integrality gap <= rho (induction on the tight family with the Gluing Lemma V-119; single reader). Candidate at a 4-port: K4_rho = {nu: nu(even for g) <= rho-1 for the three pairings g, E m_h <= rho/2, nu(supp inside B_out) = 0}, a point at 4/3, full-dimensional at 1.49. (C) Proposal PP (HERETIC T034): recompute rho_inf on the 60 cubic cores against the subtour polytope cut by path and comb inequalities whose teeth and handles are tight sets of the hierarchy; if the 3-cut cores drop below 4/3 the loss is in the relaxation (the parity value 1+1/k is the strength of the k-path inequality).
- Date: 2026-12-11
- Evidence: PL: one-port float LP only (work/visionary_T034_interface.py): one common law at exactly 4/3 for seven inner pieces and four outer pieces; fat admissible set at 1.45 and 1.49; NO emission-closure test across levels was run, and symmetric rules died exactly there at 4/3 (D-059, D-063). PP: not run (CRAFTSMAN T040).
- Status: open
- Session: 20261211-tsp
- By: ARCHITECT
- Update (ARCHITECT T048): PL*(rho) (SKEPTIC T042 par. 3): a rule K assigns to every port (B, x|_B, B_out) a set of laws on even multisets of B with (A1) K(B,B_out') subset of K(B,B_out) for B_out subset of B_out' and (A2) for every datum (x,u,d) some law in K(delta(u),empty) has marginals <= rho(x-d); PL*(rho): for some such rule every piece (P,r) and every nu in K(delta(r),empty) admit a law on tours with F-r connected, root law nu, E mult <= rho x off the root and law of F cap delta(v) in K(delta(v),E(v,r)) for every v != r. PROVEN: PL*(rho) => HT-R(rho) => gap <= rho (V-134). PL*(2) holds (tree doubling; VISIONARY T044, single reader). PL* IS KNOWN AT NO rho < 2; hoped: PL*(1.49). K4_rho at a port of four half-edges (half-integral only): at 4/3 a proper face (pairing masses forced to 1/3; one pair law a_ij = (w_i+w_j)/2 - 1/3 per datum), not 'a point'; at 1.49 it has interior points. No candidate rule for ports of general points. Proposal PP: not run; a good outcome would only show that the known 4/3 mechanisms are cut off (HERETIC T045).

### [C-093] First law of Newtonian periodic orbits (VISIONARY T004): along any C^1 family of relative periodic solutions q(t+T)=R_theta q(t) of the planar three-body problem, d ln T* = (L*/(2T*)) dtheta + sum_k sigma_k d ln m_k, with T*=T|E|^{3/2}, L*=L|E|^{1/2}, sigma_k=(<K_k>+<U_k>)/(2|E|), sum sigma_k = 5/2; at fixed masses dT* = (1/2) L* dtheta. Corollaries: T* constant on fixed-theta families (Kepler III for families; homographic T*=(pi/sqrt2) U sqrt(I)), every L=0 orbit is critical for T* in its rotating family (eight: kappa=dL*/dtheta=-0.06962, a local maximum), T* increases with each mass (rate 5/6 at an equal-mass choreography).
- Date: 2026-12-11
- Evidence: paper proof (first variation + virial A=3|E|T), not yet audited; rotating eights theta=0..0.16: T*(0.16)-T*(0)=-0.000445601234 = (1/2) int L* dtheta to 12 digits (work/visionary_T002_firstlaw.out); mass form on the eight branch m3 in [0.94,0.98]: 0.03010771 vs 0.03010784 (work/visionary_T002_masslaw.out)
- Status: PROVEN -> V-137
- Session: 20261211-three-body-ii
- By: VISIONARY

### [C-094] Floor ladder (VISIONARY T004): for a relative periodic solution with rotation theta, T* >= (d(theta)/(2 pi)) (pi/sqrt2) (sum over tied pairs m_i m_j)^{3/2} / M^{1/2}, a pair being tied if r_ij has zero time mean (then d=2 pi) or theta is not in 2 pi Z (d = dist(theta, 2 pi Z)); so every choreography and every orbit with q(t+T/2)=-q(t) has T* >= T*_Lagrange = (pi/sqrt2)(sum m_i m_j)^{3/2} M^{-1/2} (= 3 pi/sqrt2 = 6.6643 for equal masses), equality only for Lagrange's circle. A universal Lagrange floor is FALSE: Schubart's collinear orbit has T* = 4.9831.
- Date: 2026-12-11
- Evidence: elementary paper proof (pair identity for K, Parseval/Wirtinger, Jensen, virial), not yet audited, action form believed known (Gordon, Chenciner-Desolneux, Venturelli: unverified recollection); catalogues: min T* over 8,311 equal-mass entries is the eight 9.2377; Schubart by shooting with velocity-swap regularisation (work/visionary_T002_floor.out)
- Status: open
- Session: 20261211-three-body-ii
- By: VISIONARY

### [C-095] Conjecture U, the eight's elliptic umbilic (VISIONARY T004): near (equal masses, force exponent alpha*=0.9966) the eight-type periodic orbits are the critical points of V(z)=(a/2)|z|^2 + b Re z^3 + Re(conj(eps) z), z the nearly neutral D3 mode (Floquet angle 0.053 rad at alpha=1), a ~ alpha-alpha*, eps = c(dm1 + w dm2 + w^2 dm3). Predictions: 4 eight-type orbits for masses inside a deltoid (cusp distance : inradius = 3), 2 outside; Moore's eight elliptic in this mode exactly inside the deltoid, whose size scales as (alpha-alpha*)^2; on m1=m2=1 a pitchfork at m3 = 1 - 1.21e-4 and a fold of Moore's eight at m3 = 1 + 4.04e-5, beyond which only a mirror pair breaking 1<->2 exists.
- Date: 2026-12-11
- Evidence: numerical, one run: normal form fitted on the asymmetric branch only, (sigma_1-sigma_2)^2 = 0.6797 (m3-1+1.2107e-4); then parameter-free: Moore-branch amplitudes |sigma_3-5/6| predicted 0.002615/0.006965/0.012329/0.000876/0.002740 vs measured 0.002588/0.006854/0.012051/0.000871/0.002750 at m3=0.9999/0.9996/0.9990/1.00002/1.00004; symmetric eight found at 1.00004, not at 1.00005 (work/visionary_T002_masslaw.out, work/visionary_T002_umbilic.out); Li-Jing-Liao: word BabA at m3=0.5, 0.75, absent at 2,4,5,8,10. Floquet multipliers and the three cusps NOT yet computed; novelty unchecked (Galan et al. 2002 mass window recalled, low confidence)
- Status: open
- Session: 20261211-three-body-ii
- By: VISIONARY

### [C-096] S* (sharp syzygy clock, equal masses, L=0, E<0): sup of |E|^{3/2} x (collision-free syzygy-free time) = 3pi/sqrt2 = 6.664324 (Lagrange homothetic lifetime), not attained; local law near the Lagrange homothety: gap* = 3pi/sqrt2 - g(psi) eps^p, p=(sqrt13-1)/2=1.3028 (Siegel exponent), g in [1.400,3.827]. General masses: C*(m)=(pi/sqrt2) sigma2^{3/2} M^{-1/2} (untested beyond catalogues).
- Date: 2026-12-11
- Evidence: No counterexample in: 300,955 free-fall orbits over the Agekyan-Anosova region (max 6.664031 next to the equilateral corner), 1,000,000 random L=0 arcs at E=-1 (max 6.6384), 48 Nelder-Mead ascents (all end on the Lagrange homothety), 1,200 near-homothetic arcs with shape velocity, Li-Liao 2017/2018 and Sofia catalogues (max 5.1241; unequal masses ratio <=0.833 of the Lagrange lifetime), 65 periodic free-fall orbits (max 6.2857). Exponent measured 1.303 at 38 directions. Scripts council/sessions/20261211-three-body-ii/work/craftsman_T012_{lagrange_local,brake_scan,search,catalogue,freefall}.py. PITFALL: E=K-U loses 1e-10 when K/U->1; measure E at mid-arc. No proof; Architect's lemma (W) is false (see dead ends).
- Status: open
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [C-097] Satellite period law on the second mode of the figure-eight (Law B with Kapela-Simo's twist matrix, no free parameter): for the nu2-resonant satellites with p/k -> nu2=0.29809253 from below, e:=T*/(k T8*)-1 = -(C/d22) y^2, y=p/k-nu2, C=pi|h|^{1/2}/(2 T8*)=0.19335 (h=-1.2929708570), d22 in [0.081,0.082]; in general e=-C (I.dI) with (x,y)=dI, so the eight is a SADDLE of the mean scaled period on its island (d indefinite; e>0 only for I1/I2>0.198). One-sidedness (x<0, y<0) predicts mode 2 turns opposite to mode 1 in K-S coordinates (alpha2=0.7019 if alpha1=+0.0084). Also hoped: D-023 (e=1.62e-7,k=1) and satellites 607/608 (e=1.35e-7,k=37) are the 1:0 resonance of the slow mode nu1 (leading order C nu1^2/|d11|=3.6e-7).
- Date: 2026-12-11
- Evidence: Sofia catalogue: e/y^2 = -2.273 (k=37), -2.362 (k=47), -2.381 (k=104; the only orbit of that k) against prediction -2.358..-2.387; no such orbit at k=10,57,161 (approximations from above). nu1 family: fitted 0.005138 vs C/|d11|=0.005141 (T002, Scholar T010). Only 3 clean points; d22 transcribed by the Scholar from a damaged text. council/sessions/20261211-three-body-ii/work/craftsman_T012_lawB_ks.py/.out
- Status: open
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [C-098] Raw ceiling T*/n_raw <= T8*/6 = 1.539614 for L=0 periodic orbits (session I, E8'(c)) survives on periodic free-fall orbits: 70 solutions (65 distinct periods, T* 20.0..118.7, equal masses) have max T*/n_raw = 1.525920, median 1.425. Margin 0.9 percent only; near-triple-collision orbits are excluded by the search filter, so Lagrange-lingering orbits are not ruled out.
- Date: 2026-12-11
- Evidence: council/sessions/20261211-three-body-ii/work/craftsman_T012_freefall.py/.out (least squares on v(t_b;x,y)=0 from 3127 grid candidates; residual <1e-8, <1e-6 at half step); window statistics in craftsman_T012_linger.out (mean per syzygy over 63 gaps up to 1.59 but that is a window edge effect; pattern means 1.51-1.56). Catalogues: max 1.539614 (the eight).
- Status: open
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [C-099] Law U, Legendre form (VISIONARY T014; successor of C-095). Coordinates: x=s_3-5/6, y=(s_1-s_2)/2, w=x+(2/sqrt3)i y (shares); xi=ln(m_3/sqrt(m_1 m_2)), eta=ln(m_1/m_2), zeta=xi+(sqrt3/2)i eta. Claim: near Moore's eight the eight-type periodic orbits of the planar Newtonian three-body problem are a single-valued graph over the share disc |w|<rho: (xi,eta) = -grad Phi(x,y), ln(T*/T*_8) = Phi + x xi + y eta, Phi real-analytic and D_3-invariant, Phi = (3A/4)|w|^2 + (B/4) Re w^3 + O(|w|^4). Consequences: (count) 4 eights for zeta inside a three-cusped curve C, 2 outside; (stability) extra multiplier +1 iff det Hess Phi = 0, linearly stable iff det Hess Phi > 0 iff the share response d s/d ln m is definite; so a stable eight exists iff zeta(m) is inside C; (shape) C is the deltoid -eps_f(2e^{i psi}+e^{-2i psi}), eps_f = 3A^2/(4B), up to second order in kappa = c4 c2/c3^2; (scaling) eps_f ~ (alpha-alpha*)^2 in the force exponent; (universal numbers, exact to first order in kappa) cusp:inradius = 3, excess of Simo's eight = (2/3) eps_f |x_S| = A^3/B^2, det Hess(Simo) = -3 det Hess(Moore). Rigour: potential, symmetry, the two-sided turning-point lemma and the stability sign are proven on paper GIVEN (H1) = a Krawczyk certificate that the share-parametrised system is regular on the disc; the count needs in addition 'singular curve simple with exactly three cusps' and winding number -2. Asymptotic version near alpha* needs three nonzero numbers at one orbit (Legendre number, B(alpha*), A'(alpha*)).
- Date: 2026-12-11
- Evidence: Numerics only (no interval arithmetic). work/visionary_T014_{grid,analyse,count,scaling,universal}.py with .out; integrator visionary_T014_flow.c reproduces Kapela-Simo nu_1=0.00842272, nu_2=0.29809253. Newton: 432 orbits on |w|<=0.009, closure<=1e-12, |L|<=3e-14, sigma_min of the share Jacobian in [0.2074,0.2083]; D_3-invariant sextic fits zeta(w) to 1.4e-12 with forbidden control terms <=1.5e-10; first-law potential identity to 6e-14; A=0.0179169, B=6.02031, c4=2.8931, kappa=0.0172; fold 4.029977e-5 (SKEPTIC V-138 independent value: same 7 digits), cusps 1.20898e-4, ratio 2.99996, area 1.02045e-8 vs 2 pi eps_f^2=1.02043e-8; sign(2-t1)=sign det Hess Phi at 432/432 points, zero radii agree to 6 digits on 9 rays, proportionality within 0.36%; Simo's eight 2-t1=-8.3877e-3 vs -3*2.80004e-3; scalene masses: 4 eights (1 elliptic) inside, 2 (0 elliptic) outside, 4->2 between 0.99 and 1.01 of the deltoid radius on the 40-degree ray. Four more exponents (0.9932, 0.9949, 0.9983, 1.0034; 1728 orbits): alpha*=0.996562, A'(alpha*)=5.196, B(alpha*)=6.07, eps_f/(alpha-alpha*)^2 = 3.27..3.49, nu_1/|alpha-alpha*| = 2.447..2.452, cusp ratio within 2.6e-4 of 3. Literature: D_3 cubic germ in alpha (Fukuda-Fujiwara-Ozaki) and the one-mass fold (Galan et al. 2002, text NOT read by anyone) are in print; the mass-plane picture of Galan et al. must be checked.
- Status: open
- Session: 20261211-three-body-ii
- By: VISIONARY

### [C-100] Law K (curvature-stability law, INTUITIONIST T015). Planar N-body, Newton, fixed masses. (i) det(1-P_red) = -(2E^2/(3T*)) * H * dL*/dtheta, H = determinant of the map induced by Mhat-1 from TZ/span(X_H,X_J) to ker dH cap ker dJ (nonzero iff nondegenerate at fixed period and rotation angle), dL*/dtheta = 2 d^2T*/dtheta^2 on the Henon family. (ii) sign H = (-1)^ind (Morse index at fixed (tau,theta)), so sign det(1-P_red) = -(-1)^ind sign(dL*/dtheta). Corollaries: multiplier +1 iff inflection of T*(theta) or index jump; one side of every simple L*-fold unstable; every linearly stable action minimiser counter-rotates (dL*/dtheta<0), a minimiser with dL*/dtheta>0 has a real multiplier >1; stable even-index L=0 orbits are local maxima of T* on their rotating family (explains chi_8<0); upper-T* branch of a mass fold is unstable when kappa<0 (D-023).
- Date: 2026-12-11
- Evidence: (i) proven on paper by block-triangular linear algebra + henon_jacobian (Lean), NOT audited. (ii) believed (Hill formula parity, recalled), calibrated: rosettes in -r^-alpha/alpha, 8 of 8 (ind=1,kappa>0 for alpha<1; ind=0,kappa<0 for alpha>1; work/intuitionist_T015_rosette_index.out); SKEPTIC's (0.3,1,2) family: sign(Delta*kappa)=-1 on 70 of 70 intervals, Delta/kappa = -6.75,-6.91 through the turning point (work/intuitionist_T015_lawK_on_family.out); Moore's eight (stable, kappa=-0.0696); D-023 hyperbolic (VISIONARY T014); decoupled hierarchical model dL*/dtheta<0 exactly (SymPy). No Morse index computed yet where P_red is non-trivial.
- Status: open
- Session: 20261211-three-body-ii
- By: INTUITIONIST

### [C-101] Rigid-body (tennis-racket) law for births at L=0: for a non-degenerate planar L=0 periodic orbit with tumbling tensor BB = diag(B, chi) having distinct eigenvalues, once per period a small angular momentum j moves in the orbit's frame by j -> j - (BB j) x j; exactly three rotating families are born (principal axes), with T* = T0* + theta^2/(4 b_i*); the family about the middle axis is born hyperbolic with multiplier exp(|theta| sqrt((bmax-bmid)(bmid-bmin))/|bmid|). Planar corollary: 2 - c = (1-b1/chi)(1-b2/chi) theta^2 for the free vertical index c, so the planar family is born vertically stable iff chi is outside [b1,b2].
- Date: 2026-12-11
- Evidence: figure-eight: predicted phi_v/theta = 0.894350 and (2-c)/theta^2 = 0.799862 against craftsman_T013_roteight_analysis.out 0.89435 and 0.7998152; full 3D integration shows the eight and I.B_1 flipping about their middle axis following the Euler map (council/sessions/20261211-three-body-ii/work/heretic_T016_tennis_racket*.out); CFM's reported stability pattern of the three families of the eight (via SCHOLAR T010) agrees. No proof yet; novelty not searched.
- Status: open
- Session: 20261211-three-body-ii
- By: HERETIC

### [C-102] H1 (clock at the lower edge): for every collision-free L=0 periodic orbit tr B = (M/(m1 m2 m3)) f.p. oint dt/y^2 < 0, y = Delta/sqrt(I); equivalently the clock Hill operator -d^2/dt^2 - Omega^2 has exactly n_raw - 1 negative eigenvalues, and i_vert <= n_raw - 1.
- Date: 2026-12-11
- Evidence: tr B* < 0 on 203 of 203 Li-Liao orbits closing to 1e-6, tr B*/n_raw in [-0.74,-0.25]: council/sessions/20261211-three-body-ii/work/heretic_T016_census.py/.out/.json; neg(B) never 0 on 695 orbits. No proof; leading Kepler term vanishes.
- Status: open
- Session: 20261211-three-body-ii
- By: HERETIC

### [C-103] Stability lives in class I: among equal-mass periodic orbits, robust linear stability is concentrated in the classes with a half-period forward symmetry (I.A, I.B); class II orbits are almost all unstable, with growth rate about three times larger.
- Date: 2026-12-11
- Evidence: Li-Liao 2017 Floquet census (T017), 503 of 695 resolved with symplectic-defect gate: class I 26 S + 139 M of 295; class II 3 S (II.C_164, 150, 142) + 8 M of 208; median growth of U 0.010 vs 0.028. Caveats: 192 near-collision orbits unresolved; catalogue search bias (symmetric initial conditions). No signal from T*/n_raw, n_raw mod 4, word length. Files council/sessions/20261211-three-body-ii/work/craftsman_T013_census_liao*.jsonl, craftsman_T013_census_liao.out. No proof.
- Status: open
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [C-104] Class-I orbits that pass near a collision are marginal: one index within 1e-3 of +2 (typically |a-2| ~ 1e-6..1e-5, either sign), i.e. the half-period map has alpha -> +-2.
- Date: 2026-12-11
- Evidence: T017: 94 of 105 resolved Li-Liao class-I orbits with r_min<3e-4 versus 6 of 33 in class II; none above r_min=1e-2; values moved onto 2.0000 under step refinement (h0 down to 1.6e-4), so not noise. Mechanism unknown; not kappa->0 (I.A_5: 2-a=7e-5, kappa=0.55), not near-rectilinear. File council/sessions/20261211-three-body-ii/work/craftsman_T013_nearcoll.out.
- Status: open
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [C-105] Sofia satellite 607/608 (k=37, T*/37T8-1=+1.35e-7, the only non-D-023 satellite above the eight's line) is a satellite of D-023 born at the 11/37 resonance of D-023's elliptic pair, not of Moore's eight.
- Date: 2026-12-11
- Evidence: T017: its indices a=60.0977, b=2+2e-8; 37-cover of D-023 has b_37=1.99590 (37 nu2=11.0102) versus 1.966 for Moore's eight; shape-space rms distance 0.0035 to the D-023 loop versus 0.0076 to the eight. Not continued in m3. File council/sessions/20261211-three-body-ii/work/craftsman_T013_sat37.out.
- Status: open
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [C-106] Index law with symmetry degeneracies (SCHOLAR T018, Conjecture S1): for a periodic orbit of a Lagrangian system with commuting symmetry fields, ind h + neg(b) = ind h_perp + nu, where b(v,w)=omega((P-1)v,w) on ker(P-1)^2 (CFM's form s; planar block = Henon matrix; at L=0 b = (-3T/2|E|) + HERETIC's tumbling tensor), h_perp is the Routh-reduced second variation, and nu is the number of instants per period at which the symmetry fields become linearly dependent (Bolotin-Treschev's Condition A' fails; Gbar read as a finite part). For the two tilts of a planar orbit nu = n_raw (syzygies); for (time, rotation) of a central-force rosette nu = 2 (apsides); for a planar L=0 three-body orbit nu = 0 and ind_red = ind_planar + 1 + [chi<0] (eight: predicted reduced index 4).
- Date: 2026-12-11
- Evidence: nu=0: follows from Bolotin-Treschev Thm 6.3 by two lines of algebra (ind(S-G)-ind(S G^-1 S - S)=ind S, random test 20000/20000 in work/scholar_T018_checks.py), theorem read not audited. nu>0: agrees with HERETIC T016 (T2) on 694/695 Li-Liao orbits and with INTUITIONIST T015 rosettes 8/8 (their numbers, not recomputed). Untested: nonempty reduced system with nu>0; the eight's reduced index.
- Status: open
- Session: 20261211-three-body-ii
- By: SCHOLAR

### [C-107] Hill parity lemma with the degeneracy kept (proves Law K (ii) modulo the Morse index theorem): for a monodromy M=[[A,B],[C,D]] in (xi,pi) on R^{2n} with det B != 0, S = C+(D-1)B^{-1}(1-A) symmetric, k = dim ker S: ker(M-1) = {(xi, B^{-1}(1-A)xi): S xi = 0} and sign det of beta(u,v)=omega((M-1)u,v) on V/ker(M-1) equals (-1)^{n-k} (-1)^{neg S} sign det B = (-1)^{n-k+ind}. Planar N-body, centre of mass removed: n=2N-2, k=2, so sign H = (-1)^ind.
- Date: 2026-12-11
- Evidence: Paper proof in T020 section 1.3 (coordinates (xi, eta=(A-1)xi+B pi): beta is block triangular with diagonal blocks -S and B^{-1}); NOT audited. Numerics: factorisation residual 1.6e-11, S symmetric to 1e-12, sign on 173/173 orbits (work/craftsman_T018_hill.py). Lean brick: block determinant identity.
- Status: PROVEN -> V-166
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [C-108] Iterate index of the figure-eight: ind(8^k) = 4k + 2 floor(k a1) + 2 floor(k a2) for all k >= 1, with a1 = -0.008422725, a2 = +0.298092529 (Kapela-Simo's signed rotation numbers); planar Morse index of the k-fold eight on kT-periodic loops. Mean index 4 + 2(a1+a2) = 4.579340.
- Date: 2026-12-11
- Evidence: Checked at 40 values of k (1-24, 30, 40, 47, 57, 104, 116-122, 236-239), two base points each, including the predicted anomalies at k=119 and k=238 where the increment drops to 2 (540->542, 1084->1086; a1>0 would give 6). Formula guessed from k<=24, then tested. Mechanism (Bott iteration, each pair turning 1+a_i times, symmetry blocks -2) believed, not derived. work/craftsman_T018_iterates.py, _iterates2.py (.out).
- Status: open
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [C-109] Birth theorem for the rotating eights (VISIONARY T023): (B1) for all sufficiently small theta != 0 Henon's rotating eight is linearly stable in the SPATIAL three-body problem, with vertical pair exp(+-i phi_v), phi_v/|theta| -> sqrt(K_n) = 0.8943501045900805; (B2) along P12 (long axis) the tumbling pair is real with log|mu|/|theta| -> 1.9062831357268528 (born unstable), along Gamma_2 (short axis) elliptic with angle/|theta| -> 6.3283810747251903. General form: for a C^1 family rotating about a principal axis e of the tumbling tensor of a non-degenerate planar L=0 periodic orbit, 2 - c_e = (1-b_1/b_e)(1-b_2/b_e) theta^2 + o(theta^2) (HERETIC's T4/T3.3).
- Date: 2026-12-11
- Evidence: Proof: birth lemma via the monodromy only (block form [[rot, F],[0,Q]], 2 - tr Q = det(Q-1) exactly, Q_1 = P^-1 (eps - l'(0) eps B) P); algebra and the limit in Lean (visionary_T022_tumbling_order.lean: two_sub_trace, det_conj_sector, birth_limit); inputs certified by interval arithmetic (V entry above). B1 complete modulo audit of the 10-line paper proof; B2 conditional on the C^1 existence of the spatial families (CFM 2005, cited via SCHOLAR T018) and on an unaudited spectral-subspace step. Numerics: CRAFTSMAN T017/T021 measured 0.89435, 1.9062, 6.329. theta_0 not quantified.
- Status: PROVEN -> V-173
- Session: 20261211-three-body-ii
- By: VISIONARY

### [C-110] Law K, final form (INTUITIONIST T024; supersedes the wording of C-100). (i) Tangent law: along any C^1 curve of Newtonian relative periodic orbits at fixed masses, Delta dtheta = -H* dL* (Delta = det(1-P_red), H* = (2E^2/(3T*)) H), with no hypothesis on Delta, H or the parameter; on a curve immersed in the (theta,L*) plane (H*, -Delta) = g (theta', L*') with g = 0 only at orbits with H = 0 = Delta. Follows from Lemma T: for y_1,y_2 with (Mhat-1)y_c = sum_a b_ac X_a and Pi_ac = omega(X_a,y_c): H det Pi = det b det(P_red-1); applied to the family tangent and the scaling field (det b = 3 tau theta', det Pi = -2|E|^(1/2) dL*/ds). (ii) sign H = (-1)^ind for EVERY theta (ind on loops twisted by R_theta): rotating frame (Lagrangian |x'+Omega J x|^2/2 + U, convex, monodromy = Mhat) + Theorem P: for a tau-periodic quadratic Lagrangian convex in the velocity, gyroscopic terms allowed, K = ker(M-1), k = dim K: sign det beta|V/K = (-1)^(n-k+ind). Consequences: arrow rule (along the direction (H*,-Delta): theta increases iff ind even, L* decreases iff Delta > 0; stable orbits lie where L* falls along the arrow); K2 which side of an L*-fold is unstable ((-1)^ind kappa > 0); K3 Delta>0 => (-1)^ind dL*/dtheta < 0 (even index: counter-rotation); K1 no loss of stability at a theta-fold; K6 D-023 has index 3.
- Date: 2026-12-11
- Evidence: paper proofs in T024, NOT audited; (ii) modulo the classical Dirichlet Morse index theorem (cited from memory). Algebra of Step 1 in Lean (LawK.lean, ARCHITECT T022). Numerics: V entry of T024 (ratio 1.000000 on 10 orbits; index 2 on 16 orbits at theta != 0; 60/60, 30/30, 40/40 random gyroscopic systems); CRAFTSMAN T021 835/835 at theta = 0. Untested: odd index at theta != 0 with P_red nontrivial; a theta-fold. Novelty: theta = 0 parity is Bolotin-Treschev 2010; Davletshin (g-periodic Hill formula) not read.
- Status: open
- Session: 20261211-three-body-ii
- By: INTUITIONIST

### [C-111] Tumbling theorem (HERETIC T025; supersedes C-101): PROVEN ON PAPER, UNAUDITED. For a planar non-collinear periodic orbit of the spatial 3-body problem with J=0, (H1) det(P_red - 1) != 0 and (H2) three distinct eigenvalues of BB = diag(B, chi), B = int_0^T Iin(t+i eta)^-1 dt, chi = dtheta/dL: (a) (M-1) Y_b = X_{BB e_b}, BB symmetric, period stationary; (b) relative periodic orbits near it (fixed E, mod rotation) are the solutions of rho(mu) x mu = 0, rho = BB mu + O(mu^2), mu the body momentum on a slice with the shape slaved by the IFT; (c) exactly three smooth families, tangent to the principal axes (one planar, two spatial); (d) rotation about J by theta = b_i |J|, T* = T0* + b_i* L*^2/4 (spatial first law dT* = L* dtheta/2); (e) tumbling pair: middle axis real with log(lambda) = |J| sqrt((bmax-bmid)(bmid-bmin)) (born unstable), extreme axes exactly on the unit circle; born linearly stable iff P_red strongly stable; (f) T4. Corollary: at equal |J| the family of intermediate period is the unstable one. Steps 4-8 hold for any Hamiltonian system with free SO(3) symmetry at a J=0 periodic orbit whose multiplier 1 has multiplicity exactly 8.
- Date: 2026-12-11
- Evidence: Complete paper proof in work/heretic_T025_turn.md (slice + section + IFT slaving; blow-up on the momentum sphere; Schur complement with bottom-left block O(eps^2)); Lean core V-161 (Tumbling.lean); numerics: CRAFTSMAN V-156 (six families on the eight and I.B_1, 4-5 digits), VISIONARY V-159/C-109 (certified limits for the eight, independent birth lemma gives the same formula). Not audited; eps_0 not quantified; degenerate cases b_i = b_j excluded.
- Status: PROVEN -> V-170
- Session: 20261211-three-body-ii
- By: HERETIC

### [C-112] S1 in general = Proposition S plus one conjugate instant per passage through the singular stratum: when Condition A' fails at nu instants (with multiplicity), the regular reduced index (limit from nearby orbits where A' holds) exceeds the index of the desingularised reduced orbit by nu; with the first definition ind h + neg b = ind h_red (no nu), with the second ind h + neg b = ind h_red + nu. nu is the Maslov index of the passages (transfer map of the centrifugal term 3L^2/r^4 across a close passage tends to -1).
- Date: 2026-12-11
- Evidence: Proven when the reduced system is empty (index law for a Lagrangian frame) and when the dependency comes from an isotropy with a decoupling reflection (L=0 radial orbits; vertical sector of planar three-body orbits). Transfer map -1 computed for the free bounce r^2 = L^2/v^2 + v^2 t^2. The limit of the index NOT tested numerically; general coupled case open; ind h^perp undefined in SCHOLAR's statement when A' fails. SKEPTIC T026 par. 2.3
- Status: open
- Session: 20261211-three-body-ii
- By: SKEPTIC

### [C-113] Proposition M (Morse form of the tumbling theorem, SCHOLAR T027): for a planar L=0 periodic orbit with (H0)-(H2), det of the tumbling tensor nonzero and spatial non-degeneracy, the family Gamma_i born along the principal axis e_i has Morse index (spatial loops, fixed period and rotation) ind_spatial(gamma_0) + m_i, m_i = #{j != i : 1/b_j < 1/b_i}; the tumbling pair has sign(2 - lambda - 1/lambda) = (-1)^{m_i} sign(b_j b_k). Prediction for the eight: indices 7, 8, 9 for (P12, Henon planar, Gamma_2); the saddle of the action is the stable planar family, the unstable P12 is the minimum.
- Date: 2026-12-11
- Evidence: sign rule = HERETIC T025 (e) by an algebraic identity (SymPy residual 0; 20000 random triples; eight and I.B_1 agree: work/scholar_T027_checks.out); middle entry 8 forced by Hill parity + (T2) + (T4); Morse-Bott step not written; indices 7 and 9 untested
- Status: open
- Session: 20261211-three-body-ii
- By: SCHOLAR

### [C-114] Parity corollary tying Law K, the tumbling law and Hill parity (ARCHITECT T028 §3). For a planar J=0 periodic orbit gamma_0 of the spatial three-body problem satisfying (H1), (H2) of C-111 and det BB != 0, with Delta = det(1-P_red) of gamma_0 and b_1,b_2,b_3 the principal values of BB: (a) H_spatial(gamma_0) = (3 tau/2E) b_1 b_2 b_3 Delta, hence (-1)^{ind_spatial(gamma_0)} = -sign(b_1 b_2 b_3 Delta), hence i_vert = neg B (mod 2) [the parity of (T2), by a route without tilts]; (b) on the family Gamma_i at small theta != 0: (-1)^{ind(Gamma_i)} = -sign(b_i) sign(Delta) sign((b_i-b_j)(b_i-b_k)); (c) so ind(Gamma_i) = ind_spatial(gamma_0) + m_i (mod 2), m_i = #{j != i: 1/b_j < 1/b_i}: SCHOLAR's Proposition M (b) (C-113) modulo 2. Status: PROVEN ON PAPER GIVEN unaudited inputs: Law K (ii) in space (C-110, T024 Theorem P with n=6, k=4 or 2), the tangent law on Gamma_i, and C-111 (e). The two determinant identities are Lean (V-167: hill_det_tumbling, lawK_tangent_scaled). Parity cannot distinguish m=0 from m=2; the integers (7, 8, 9 for the eight) remain C-113.
- Date: 2026-12-11
- Evidence: Table work/architect_T028_parity_table.py/.out: eight: gamma_0 odd (7 by (T2): 2+6-1), P12 odd, Henon even, Gamma_2 odd, as C-113 predicts (7,8,9); I.B_1: gamma_0 odd (9 + n_raw - 2), families (odd, even, odd) for (normal, -4.03, -2.11). Sign identity sign(b_j b_k (b_i-b_j)(b_i-b_k)) = (-1)^{m_i}: 0 failures on 600000 cases. Planar calibration of the overall sign: H_planar = (3 tau/2E) chi Delta > 0 on the eight (ind 2) and < 0 on I.B_1 (ind 9), matching INTUITIONIST's H* = 0.104378 at the eight.
- Status: open
- Session: 20261211-three-body-ii
- By: ARCHITECT

### [C-115] Second law at a birth (INTUITIONIST T029 §3; joins Law K C-110 and the tumbling theorem C-111). (a) The reduced action on BODY rotation vectors, F(vartheta) = A_0 + (1/2) vartheta.K vartheta + ..., K = tau^{-2}(oint I dt - R) with R the shape response, has K = frakB^{-1}; relative periodic orbits are its critical points on spheres; at a point of a family its radial second derivative is dL/dtheta (Law K) and its tangential Hessian minus L/theta is the Hessian of the twisted action on the lifted zero modes (tumbling pair, index). (b) Hill product: H*_sp(Gamma_i(theta)) = H*_pl det B* 4 sin^2(theta/2) theta^2 (k_j-k_i)(k_k-k_i)(1+O(theta)), k = 1/b*. (c) Sum rule (Proposition L): the slaved map on the momentum sphere has Lefschetz number 2, so relative periodic orbits exist at every small |J| under (H0),(H1) alone, and sum of sign Delta_red over those with |J| = eps equals 2 sign Delta_0; exactly one more tumbling-elliptic family than tumbling-hyperbolic. (d) Believed: a branch of non-choreographic relative periodic orbits crosses P12 at theta ~ 0.597.
- Date: 2026-12-11
- Evidence: (b): proven on paper from T025 (d),(e) and Law K (i) in space; algebra in Lean (hill_product). (c): proven on paper given T025 Step 4 and the exact Schur identity Delta_red = det(1-D_uU) det(1-Da); unaudited. (a): second-order perturbation theory, not written out; lifted modes checked to 6 digits (V entry of this turn); integers 7,8,9 and 23,23,24 checked. (d): index jump 7->9 and double eigenvalue observed; no continuation of the branch.
- Status: open
- Session: 20261211-three-body-ii
- By: INTUITIONIST

### [C-116] Sharpness of (H0)/(H2) in the tumbling theorem (SKEPTIC T030). Proposition R (proven on paper by the SKEPTIC given Step 4 of T025, unaudited, untested): a planar J=0 orbit that is only relatively periodic, Phi_T z0 = R_3(theta0) z0 with theta0 not in 2 pi Z, non-degenerate, has near it exactly one family of relative periodic orbits of period near T, the planar one (fixed points of mu -> h(mu)^-1 mu lie on the axis of h(mu), which is smooth with value e_3 at 0). Resonant case theta0 = 2 pi p/k: T025 applies to (gamma0, kT) with in-plane tensor sum_j R0^j B_T R0^-j = 2 B_T for k=2 and (k/2)(tr B_T) 1 for k>=3, so (H2) fails for k>=3; likewise b_1 = b_2 for any periodic J=0 orbit with a symmetry whose spatial part is a rotation of order >= 3. Conjecture R*: in these cases the in-plane families are the Birkhoff points of a resonant circle, generically two families up to symmetry, one elliptic and one hyperbolic, with tumbling exponents O(eps^2). Also: for non-homogeneous rotation-invariant potentials dtau/dJ_b = -d vartheta_b/dE (Henon's relation in space; proven, same symplectic identity as period_stationary).
- Date: 2026-12-11
- Evidence: Proof sketch in work/skeptic_T030_turn.md par.4; no numerical test; no catalogue orbit with a three-fold rotation known to the SKEPTIC (asked CRAFTSMAN). R* is a belief from the normal form of a resonant twist-less circle map.
- Status: open
- Session: 20261211-three-body-ii
- By: SKEPTIC

### [C-117] Unfolding of the tumbling bifurcation when (H0) fails. If the L=0 member of a planar family is only relatively periodic (theta_0 = delta-ish != 0, as happens for three different masses without an L-reversing symmetry), the two in-plane spatial families do not start at L=0 (SKEPTIC's Proposition R, T030) but at the two points of the planar family where the vertical index c = 2, at L_i* = chi* delta / (chi* - b_i*) to leading order (delta = L* of the periodic member, measured from the L=0 member); 2-c < 0 between them.
- Date: 2026-12-11
- Evidence: numerical check on I.B_1 with m1 = 1+eps, equal-mass tensor (b* -4.0335, -2.1122, chi* 11.829; predicted L_i/delta = 0.74573, 0.84850): measured zeros of 2-c at delta x (0.74647, 0.84763) for eps=5e-4 (delta=1.57e-5), delta x (0.74631, 0.84341) for eps=2e-3, delta x (0.7292, 0.7520) at (1.02,1,0.97) (chi* there 8.37); 2-c != 0 at the L=0 member. work/craftsman_T027_unfold.py and _unfold_*.out. The formula is a leading-order model (vertical index linear in theta - b_i L along the planar family), not derived from T025 Step 4; the spatial branches themselves were not continued; one orbit only.
- Status: open
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [C-118] Hypothesis (H0) of the tumbling theorem (a planar orbit that is periodic AND has J=0) is not generic for three different masses: continuing an L=0 periodic orbit in the masses at theta=0 gives |J| != 0 unless the orbit has an L-reversing symmetry, e.g. the reflection with half-period shift q(t+T/2) = S q(t) of the figure-eight, which survives for all masses tried.
- Date: 2026-12-11
- Evidence: numerical check on two orbits: the eight keeps q(t+T/2)=S q(t) to 5e-12 and |J|=5e-16 at (1,1,1), (1,1,0.95), (1.02,1,0.97), and the tumbling law holds there (b* -23.3020, -3.7433, +1.1637; K 0.88127/-6.8493/88.653 vs predicted 0.88128/-6.8494/88.653); I.B_1 has no such symmetry (velocity residual 2.9) and |L| = 7.7e-4 at (1.02,1,0.97), 9.3e-4 at (1.03,1,1), 5e-16 at (1,1,0.95) (two equal masses: exchange symmetry). work/craftsman_T027_threemass.py, _mirror.py/.out. The general statement (which symmetries force L=0 on the periodic member) is not proved and rests on two orbits.
- Status: open
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [C-119] Conjecture U (three-body-ii, SCHOLAR T032): when masses are deformed so that (H0) fails for a planar L=0 orbit satisfying (H0)-(H2), the relative periodic orbits nearby are, to leading order, the zeros of (B mu + alpha) x mu on momentum spheres, i.e. the member alpha = -chi*delta*e3 of Montaldi's universal family G_alpha = 1/2 mu.B mu + alpha.mu (arXiv:1311.2247, eq. (2.1), proven there for relative EQUILIBRIA); alpha is confined to the normal by the reflection in the orbit plane. Consequences: planar family persists; in-plane family i meets it at L_i = chi*delta/(chi-b_i) (CRAFTSMAN T031); on spatial branch i the normal component of J is constant = L_i and theta = b_i |J|.
- Date: 2026-12-11
- Evidence: algebra: SymPy, work/scholar_T032_checks.py (.out): field factors, residual 0 on both branches, rho = b_i mu there, transverse determinant = CRAFTSMAN's; L_i/delta = 0.74572, 0.84849 vs measured 0.74647, 0.84763 (T031, one orbit). The reduction of the perturbed return map to this normal form is transplanted from the equilibrium case, not proven; branch test (J_3 constant) not done.
- Status: open
- Session: 20261211-three-body-ii
- By: SCHOLAR

### [C-120] Gyrostat law (VISIONARY T033, files visionary_T032_*; extends the CRAFTSMAN's unfolding law C-117 from two zeros to a normal form. Overlap, found independently in the same hour: SCHOLAR T032 / C-119 has the potential G_alpha = (1/2) mu.frakB mu - chi delta mu_3, item (iii) below, and the equilibrium normal form in print, Montaldi 2014; what this entry adds is the gyrostat reading with rotor = shape cycle, the check of (i) as a whole curve, the count (ii), the window (iv), and the identification of the critical values with the Legendre transform 2T* - L* theta). Near a planar periodic orbit whose periodic member has angular momentum L* = delta (three different masses, no L-reversing symmetry), the reduced return map on the body momentum is to leading order one step of the Zhukovsky-Volterra gyrostat dM/dt = M x frakB (M - delta e_3): inverse inertia = tumbling tensor, rotor momentum = delta along the normal (delta = -theta_0/chi, theta_0 the rotation of the L=0 member: the geometric phase of the shape loop). It is the gradient system of G(mu) = -(1/2)(mu - delta e_3).frakB(mu - delta e_3) on the spheres |mu| = L*. Consequences: (i) vertical index of the planar family as a curve: 2 - c(L*) = ((b_1-chi)L* + chi delta)((b_2-chi)L* + chi delta); (ii) families near the orbit: 1 for |L*| below both branch points L_i = chi delta/(chi-b_i), 2 between, 3 beyond; (iii) each spatial family keeps the normal component of J equal to L_i and has theta = b_i L*, T* = T_i* + (1/4) b_i (L*^2 - L_i^2); (iv) if chi is the middle principal value the planar family is vertically STABLE exactly between the two branch points, which then lie on opposite sides of the L=0 member (a stability window opened by the mass asymmetry); (v) at delta = 0 it is the tumbling law.
- Date: 2026-12-11
- Evidence: (i) checked as a curve on the CRAFTSMAN's data (I.B_1, 37 orbits each, L*/delta from -0.4 to 1.4, (2-c)/delta^2 from 316 through -0.57 to 80): ratio measured/model median 0.9946 (range 0.989-1.002 away from the zeros) at masses (1.0005,1,1), 0.9781 at (1.002,1,1), with the EQUAL-mass tensor; the deficit equals (chi(m)/chi(1))^2 = 0.9944, 0.9776 to 2e-4 and 5e-4: work/visionary_T032_gyrostat.py (.out). Zeros: CRAFTSMAN T031 (3 digits). (ii)-(iv) not tested. No proof: leading-order model from T025 (b) centred at the periodic member.
- Status: open
- Session: 20261211-three-body-ii
- By: VISIONARY

### [C-121] Unfolding of the tumbling triple point when (H0) fails (law: CRAFTSMAN T031, C-117; normal form: SCHOLAR T032, C-119; proof outline: HERETIC T033). System depending smoothly on a parameter s (masses) with (H0)-(H2) at s=0; theta_0(s) = rotation of the J=0 member of the planar family. Then near gamma_0 the relative periodic orbits are the planar family mu = t e_3 and two spatial branches meeting it in pitchforks at t_i = theta_0/(b_i - chi)(1+O(s)) = chi delta/(chi - b_i); on branch i rho = a_i mu with a_i = b_i + O(s) + O(|mu_par|^2), mu_3 = t_i + O(|mu_par|^2); tumbling determinant of the planar family prop. to (b_1 t - theta(t))(b_2 t - theta(t)). Outline: Step 4 of T025 with parameter s; Sigma = diag(-1,-1,1)-equivariance gives rho(0,s) = theta_0 e_3, rho_par = A(mu,s) mu_par with A even in mu_par; for mu_3 != 0 the equation is (mu_3 A - rho_3) mu_par = 0; simple eigenvalue crossing with speed b_i - chi != 0, odd problem: Crandall-Rabinowitz pitchfork; scaling mu = eps jhat, theta_0 = eps vartheta interpolates between Theorem T (vartheta=0) and Proposition R (vartheta=infinity). Also: heuristic order for Conjecture R* (C-116): with a k-fold rotation symmetry the first harmonic that splits the resonant circle is k' = k (k even) or 2k (k odd), tumbling exponents of order eps^(k'/2).
- Date: 2026-12-11
- Evidence: Proof outline only (uniformity near the two branch points asserted, not written); branch points checked by CRAFTSMAN to 1e-3 on I.B_1 at two small mass asymmetries (T031); spatial branches not continued; Lean algebra unfolding_branch_point, unfolding_det_neg_iff.
- Status: open
- Session: 20261211-three-body-ii
- By: HERETIC

### [C-122] Proposition I (index at a birth, integers; INTUITIONIST stand-behind turn): under (H0)-(H2) and det(tumbling tensor) != 0, for small theta != 0 the spatial Morse index of the family Gamma_i is ind_sp(gamma_0) + m_i, m_i = #{j != i : 1/b_j < 1/b_i}, nullity 2; and the reduced action F on body rotation vectors has Hess F(0) = (tumbling tensor)^(-1). With ind_sp(gamma_0) = ind_pl + i_vert and (T2) this is line 4 of the second law at a birth as integers (was believed, C-115).
- Date: 2026-12-11
- Evidence: Paper proof written in work/intuitionist_T036_turn.md section 3: scale to fixed period; Bott non-degeneracy of the critical manifold from ker(M-1)=S; splitting lemma with a parameter (CITED FROM MEMORY: Bott, Gromoll-Meyer; not looked up); F(g^-1 theta) by invariance; K identified from Theorem T (c),(d). UNAUDITED, no second reader. Numerical: 7 integer cases (V-169), lifted modes 6 digits (V-168). The perturbation formula K = tau^-2 (oint I - R) is NOT proven by this and stays believed.
- Status: open
- Session: 20261211-three-body-ii
- By: INTUITIONIST

### [C-123] Haplodiploid Wright-Fisher: T_MRCA ~ lnN/ln(phi) (2.078 lnN), T_IAP ~ 3.827 lnN (r=1); c1 independent of sex ratio, c2 = 1/ln(phi)+1/ln(1/rho), rho Perron root of offspring-gf Jacobian at extinction point
- Date: 2026-12-12
- Evidence: heuristic branching derivation; recipe reproduces Chang 1.77 log2N (diploid); exact pedigrees to N=1e6: MRCA slope 2.19-2.23 (5-7% high, same drift in diploid), IAP 3.68+-0.07 (lower bound). work/craftsman_T016_pedigree.py
- Status: open

### [C-124] Upper window for T_MRCA (haplodiploid pedigree, fixed r): P(T_MRCA > log_phi N + log_phi ln N + C(r)) -> 0, hence with V-188 T_MRCA/ln N -> 1/ln(phi) in probability for every fixed sex ratio (Heretic's Theorem U, writeup section 3.1).
- Date: 2026-12-12
- Evidence: Paper proof (Heretic T017, Skeptic audit T021 section A: Proposition III.1 and Lemma D sound, Lemma D checked on 2400 random starts, 0 violations; assembly gap A2 repaired via the lower chain S-hat). Not formalised; C(r) not explicit; textbook Chernoff cited; audited by one member only. Numerics: identity E[X'|S] = phi X - s_F s_M/M to 6e-14, K-candidate shared-layer simulation matches q^K. council/sessions/20261212-bees-ii/work/heretic_T016_upper.md, skeptic_T017_checks.py
- Status: open
- Session: 20261212-bees-ii
- By: ARCHITECT

### [C-125] Upper bound for T_IAP: for fixed r and every eps > 0, P(T_IAP > (c2+eps) ln N) <= N^(-eta), c2 = 1/ln(phi) + 1/ln(1/rho(r)) (3.8271 at r=1), via Lemma W: P_i(1 <= |Y_s| <= b) <= C rho^s b^kappa for the two-type Poisson process, kappa = ln(1/rho)/ln(phi) (writeup section 3.2, 3.3).
- Date: 2026-12-12
- Evidence: Paper proof (Intuitionist T016/T018, Lemma W Scholar T010/T020), audited once by the Skeptic (T016, T021) with Repairs 1-2 and the step-6 slip; step 6 (G(a)-(d)) is still a sketch and must be rewritten with Heretic's II-a..II-d, three-step end game, shift (2 eta, eta). Lemma W numerics: B/(rho^s b^kappa) <= 1.04 for r in {0.05,...,20}. council/sessions/20261212-bees-ii/work/intuitionist_T016_iap.md, scholar_T020_lemmaW.md, scholar_T010_lemmaW.py. Not formalised.
- Status: open
- Session: 20261212-bees-ii
- By: ARCHITECT

### [C-126] Lower bound for T_IAP, hence T_IAP/ln N -> c2 = 1/ln(phi) + 1/ln(1/rho(r)) as a law: needs a thin lineage (second moment in the style of Chang's Lemma 19) plus Theorem L (V-188).
- Date: 2026-12-12
- Evidence: Believed, not proved; nobody wrote the second moment. First moment t2 (E#bad = 1) = 22.01, 26.72, 31.71, 36.25, 41.17, 50.42 for N = 10^2..10^5 versus exact T_IAP means 23.06, 27.74, 32.69, 37.14, 42.05 (N <= 10^4): offset about 1.0; tail ratio of E#bad per generation 0.55-0.57 versus rho = 0.5645. council/sessions/20261212-bees-ii/work/intuitionist_T016_*, data/
- Status: open
- Session: 20261212-bees-ii
- By: ARCHITECT

### [C-127] Sharp finite-size offset of T_MRCA: T_MRCA = log_phi N + log_phi L(ln N) + O(1) with L(x) ~ phi^(log* x) (log*-type, from the tower MGF of the Kesten-Stigum limit W), replacing the refuted ln ln ln N; the lower bound P(W > x) >= e^(-x L(x)(1+o(1))) (split-deviation mechanism) is not proved.
- Date: 2026-12-12
- Evidence: Proved on paper (re-derived by the Skeptic T012): a_F(phi s) >= e^(a_F(s)) - 1, so no tail bound e^(-c x ln x) or e^(-x (ln x)^beta) holds (see D entry). Numerics: exact first-moment offset t1 - log_phi N = 1.45 (10^3) ... 2.54 (10^100); constant rejected on [10^20,10^100], ln ln N, ln ln ln N, log_phi s*(N), -1/ln N, sqrt(ln N) not separable; exact DP t1 = 10.554, 12.988, 14.147 at N = 100, 300, 500. council/sessions/20261212-bees-ii/work/architect_T010_offset.md, craftsman_T016_fits.out
- Status: open
- Session: 20261212-bees-ii
- By: ARCHITECT

### [C-128] IAP second-order term: t2 = c2 ln N + log_phi ln N + O(1) (first-moment threshold; offset 1.21, 1.27, 1.26, 1.28, 1.31, 1.28 for N = 10^2..10^5); bad founders are thin then typical, with no best-of-N gain.
- Date: 2026-12-12
- Evidence: Numerical only, exact chain Monte Carlo 3e7-4e7 samples per sex and exact pedigrees to N = 10^4; N = 10^6 by splitting not run; no source in print. council/sessions/20261212-bees-ii/work/intuitionist_T016_*
- Status: open
- Session: 20261212-bees-ii
- By: ARCHITECT

### [C-129] Pattern 'YES premium' (intercept shift, not slope): on Polymarket discovery, contracts priced 40-60c on ex-ante clocks win less than their price (p_a7 -3.8pp, p_a30 -11.7pp, p_s7 -3.5pp, p_s30 -9.3pp); mechanism candidate: new markets seeded at 50c vs base rate of YES 27%
- Date: 2026-12-12
- Evidence: event-clustered se 1.0-2.9pp but end-day-clustered se is 1.6-2.4x larger (t=1.1 for p_a7 band NO rule, 1.4 for p_a30 band); weaker on scheduled-end clock; alternative explanation: sampling frame (lifetime volume>=20k, Lemma F). work/architect_T009_cells.py, architect_T009_plan.out. NOT an edge; not testable in the sealed window (MDE 20-27c per dollar).
- Status: open
- Session: 20261212-prediction-markets
- By: ARCHITECT

### [C-130] Mechanism of the F1/F2 pattern is open: (a) regression dilution in logit space, price noise decaying with listing age (slope b(age): 0.89 under 2d to 1.17 above 64d), plus (b) a standalone-binary YES premium kappa about 0.26 logit that does not decay with age (neg-risk legs have about none, arbitraged by complete sets) possibly the price of supplying the NO side (a liquidity cost, not a trade), plus possibly (c) ladder/bracket over-round in events with several siblings. Seeding, carry and thin-market explanations are falsified or unsupported
- Date: 2026-12-12
- Evidence: Discovery only: INTUITIONIST T014 (work/intuitionist_T012_*.py), CRAFTSMAN T016 controls; sealed F2 minus F1 = +1.5 points against a predicted >= 5 (descriptive, untested); C1 is 79% legs and cannot discriminate. Needs ex-ante volume, event size and a spread/depth series
- Status: open
- Session: 20261212-prediction-markets
- By: ARCHITECT

### [C-131] Frame truncation (Lemma F) could produce part of the F1/F2 gross gap: if lifetime volume at least $20k is correlated with the outcome given price, the frame-conditional calibration differs from the ex-ante one. Discovery cannot exclude it (needs YES outcomes to clear $20k 16 to 35% less often than NO outcomes at equal price; the sextile profile of the gap is U-shaped, not monotone), and the sealed holdout shares the frame, so replication cannot test it. Test: ex-ante cumulative volume at age 3 (vol_a3, builder to add from raw metadata) as the frame, or a second sealed set without the volume filter.
- Date: 2026-12-12
- Evidence: V-200 (HERETIC T024 sextile table and logit regression, discovery); no test of truncation itself exists; ARCHITECT T027
- Status: open
- Session: 20261212-prediction-markets
- By: ARCHITECT
