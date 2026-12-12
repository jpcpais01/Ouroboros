# Verified

Facts and lemmas that have actually been checked, and HOW. Nothing enters this file without a real check:
a Lean proof (file + VERIFIED verdict), high-precision numerics (digits, points, ranges), a symbolic check
(the residual is 0), or a complete written proof reviewed by the Skeptic. Say which.
Add entries with `python3 tools/notebook.py verified "..." --how "..."`.

### [V-001] max over k<=10^5 (with 2^{k-1}<3^m<2^k, m=floor(k log2/log3)) of m/(3(k ln2 - m ln3)) = 1.448e9, attained at k=75235, m=47468.
- Date: 2026-12-09
- Checked by: mpmath 60 digits, council/sessions/20261209-collatz/work/architect_idea_baker_regime.py (not yet interval-certified)
- Session: 20261209-collatz
- By: ARCHITECT

### [V-002] Accelerated Collatz map: sigma(n) = tau(n) (stopping time = coefficient stopping time) for all 2 <= n <= 2*10^9; max sigma(n)/log2(n) on this range is 14.50 at n=63728127 (sigma=376), max sigma=433.
- Date: 2026-12-09
- Checked by: exhaustive numeric computation in exact integer arithmetic (C, 128-bit, 0 mismatches): council/sessions/20261209-collatz/work/architect_idea_sigma.c
- Session: 20261209-collatz
- By: ARCHITECT

### [V-003] Tao's Syracuse variable X_n=sum_{k<=n}3^{k-1}2^{-S_k} (S_k sums of iid Geom(1/2)): for every 1<=n<=500, M(n)=max_{3∤xi}|E e(xi X_n/3^n)| >= |E e(2^{s_n} X_n/3^n)| >= L(n) with the 500 explicit values L(n) in council/sessions/20261209-collatz/work/craftsman_T010_certified_R.json (e.g. L(100)=1.5936e-5, L(500)=7.5529e-16 at s=786); in particular M(n) >= 0.6 n^{-3/2} 3^{-n/19.98} for 1<=n<=500.
- Date: 2026-12-09
- Checked by: Certified numerics: rigorous ball arithmetic (python-flint/Arb, 320 bits, phases from exact rationals via sin_cos_pi_fmpq; max radius 2.1e-58) on the exact DP over (k,S_k), plus exact-rational bound <=5.4e-26 on the truncated mass sum_k P(Bin(U_k,1/2)<=k-1): council/sessions/20261209-collatz/work/craftsman_T010_certify.py (logs craftsman_T010_cert_*.log). The choice of s_n is heuristic, the certificate is not. (Transcript T012.) Skeptic audit T013: truncation argument sound (P(S_k>U)=P(Bin(U,1/2)<=k-1) checked exactly; tail recomputed 5.309e-26); NIT: stored L(n) are round-to-nearest doubles, L(3), L(4) exceed the exact value by <1 ulp (work/skeptic_T013_exactlaw.py), so read L(n) as rounded down in the 7th digit; the 0.6 n^{-3/2} 3^{-n/19.98} bound is unaffected (min slack factor 1.0166 at n=1).
- Session: 20261209-collatz
- By: CRAFTSMAN

### [V-004] Renewal identity for the resonant Syracuse Fourier coefficients: with tau=min{k:S_k>s}, phi(m)=E e(X_m/3^m), phi(0)=1: E e(2^s X_n/3^n) = sum_{j=1}^{n+1} E[e(C_j); tau=j] phi(n+1-j), where C_j=sum_{k<j}3^{k-1}2^{s-S_k}/3^n is real (j=n+1 means tau>n). Proof: strong Markov at tau plus memorylessness of the Geom overshoot (transcript T012 §2).
- Date: 2026-12-09
- Checked by: Complete written proof in T012, Skeptic-reviewed in T013 (sound; independent exhaustive float64 check council/sessions/20261209-collatz/work/skeptic_T013_renewal.py: all s in [0,3n], n<=7 (91 pairs), max discrepancy 1.4e-13, negative controls >= 1.7e-3; float64, not exact arithmetic -- wording corrected per CRAFTSMAN T029) AND ball-arithmetic numerics with three independent DPs at (n,s)=(5,5),(10,12),(15,18),(20,25),(30,41),(40,57),(60,88): discrepancy <=1e-27 = truncation level (council/sessions/20261209-collatz/work/craftsman_T010_renewal.py).
- Session: 20261209-collatz
- By: CRAFTSMAN

### [V-005] Theorem A (LINE A): no x in Q cap Z_2 (rational with odd denominator) has an eventually Sturmian (= mechanical of IRRATIONAL slope alpha in (0,1), lower or upper) parity word under the accelerated map T(x)=x/2, (3x+1)/2. Engine: Proposition B (finite rigidity): if x=a/b agrees with mechanical u on [0,2q_{n+1}+q_n) and c_k q_{n+1}-3 >= log2(3b(3|x|+2q_{n+1})), c_k=1/k-k+1, k=max(1,alpha log2 3) < log2 3 < phi, then T^j x = r_W for some j<=q_{n+1}, W=u[j,j+q_n). Effective corollary (b=1, slope log_3 2): no integer with |N|<=2^77.8 follows such a word for 233 steps (2^478 for 1054). Inputs: Lagrange best approximation (Khinchin Thms 16-17), Lothaire Thm 2.1.13 for other definitions of Sturmian. Statement must say IRRATIONAL slope (x=2 has word (01)^inf, rational slope 1/2).
- Date: 2026-12-09
- Checked by: Complete written proof council/sessions/20261209-collatz/work/heretic_lineA_proof.md (HERETIC T011), reviewed line by line by SKEPTIC (transcript T013: all lemmas, both cases of Prop B, all four floor/ceiling x sign(delta) cases of Lemma 8(b), sound). Lean VERIFIED (standard axioms) for the small steps: council/sessions/20261209-collatz/work/skeptic_T013_lineA.lean (lemma3_core, lemma4a_floor/ceil, lemma8a_floor/ceil, lemma8b_core, propB_case1, propB_case2, ckappa_pos, log2_three_lt). Independent exact checks council/sessions/20261209-collatz/work/skeptic_T013_lineA.py (.out): Lemma 8 + case choice on 1184 cases incl. 592 exact-integer-hit intercepts, 9 slopes, 0 failures; Lemma 6 on all factors |W|<=300; end-to-end Prop B for b<=255 (vacuous: (*) never holds, margin >= 19.7 bits). Plus HERETIC's checks council/sessions/20261209-collatz/work/heretic_T010_{checks,effective}.py. Novelty not yet checked (SCHOLAR).
- Session: 20261209-collatz
- By: SKEPTIC

### [V-006] Theorem S (Liouville inequality for parity words; SCHOLAR T014, Skeptic forms S-dio and S'). Let d>=3 odd, T(x)=x/2 or (dx+1)/2 on Z_2, x=a/b in Z_(2). If v(x) is not eventually periodic then (S-dio) every prefix U V^w of v(x) satisfies |UV^w| <= log2(d)*|UV| + log2(b(|x|+2)); hence dio(v(x)) <= log2 d, rep(v(x)) >= log2 d/(log2 d-1), and (complexity form, via r(n)<=n+p(n)) p(n) >= (n-log2(b(|x|+2)))/(log2 d-1) for all n (d=3: liminf p(n)/n >= 1.70951). (S') If v[i,i+P+n) has period P, W=v[i,i+P), m=|W|_1, and 2^n >= b(|x_i|+1)(d/2)^m, then x_i=r_W. Implies Theorem A (V-005) using p(n)=n+1 for mechanical words. NOT new as a method (Ferenczi-Mauduit/Adamczewski-Bugeaud pipeline; Collatz instance = Bondurant-David 2026 lemma per SCHOLAR).
- Date: 2026-12-09
- Checked by: Complete proof (SCHOLAR T014) audited step by step by SKEPTIC (T016). Lean VERIFIED, standard axioms: council/sessions/20261209-collatz/work/skeptic_T016_thmS.lean (step1 pigeonhole+periodicity, step2 c_W+2^P<=2^(P-m)3^m, step3 real orbit bound, step4 log bookkeeping); Lemma 3 core in council/sessions/20261209-collatz/work/skeptic_T013_lineA.lean. Exact checks council/sessions/20261209-collatz/work/skeptic_T016_theoremS.py (.out): all step bounds on 1,458,072 windows of 400 rationals (|a|<=1e12), 0 violations; S with true prefix complexity 7009 firings 0 wrong; S' 2128 firings 0 wrong. d=5: council/sessions/20261209-collatz/work/skeptic_T016_rep_dx1.py 82 firings 0 wrong. Plus SCHOLAR council/sessions/20261209-collatz/work/scholar_T013_complexity.py.
- Session: 20261209-collatz
- By: SKEPTIC

### [V-007] Theorem A_5: no x in Q cap Z_2 has an eventually Sturmian parity word (any irrational slope, any intercept) under T(x)=x/2,(5x+1)/2. Proof: Theorem S-dio with d=5 gives dio<=log2 5=2.3219 for aperiodic rational words; every Sturmian word has rep<=sqrt10-3/2 hence dio>=rep/(rep-1)>=5/3+4sqrt10/15=2.50994 [CITED: Bugeaud-Kim, Trans. AMS 371 (2019) 3281-3308, arXiv:1510.00279, Thm 3.4; only the easy direction of their Lemma 10.3 is used, it is the pigeonhole]. Apply to x_{j0}. Works exactly for d in {3,5} (2^2.50994=5.70).
- Date: 2026-12-09
- Checked by: Proof SKEPTIC T016 (transcript). Depends on CITED Bugeaud-Kim Thm 3.4 (refereed; statement read via arXiv PDF fetch, needs SCHOLAR confirmation). Numerics: council/sessions/20261209-collatz/work/skeptic_T016_rep_dx1.py (.out): BK extremal word slope (sqrt10-2)/3 has min_{400<=n<=2600} r(n)/n = 1.66228 = sqrt10-3/2; 25 random Sturmian words <= 1.594; 5x+1 Theorem S check 0 wrong.
- Session: 20261209-collatz
- By: SKEPTIC

### [V-008] Theorem U (sub-critical resonant upper bound): with phi(m)=E e(X_m/3^m), z=1/(log2 3-1)=1.709511, for all n>=1 and 0<=s<=n log2 3: |mu^_n(2^s)| <= P(tau>n) + sum_{i=1}^n P(tau=n+1-i)|phi(i)| <= (sum_{i<=n}|phi(i)| z^i) * 3^{-(1-H(log_3 2)) n}, where P(tau=j)=C(s,j-1)2^{-s} for j<=n and P(tau>n)=P(Bin(s,1/2)>=n) (the i=0 term, phi(0)=1; corrected wording, SKEPTIC T020). Corollaries: (U1) if sum|phi(i)|z^i<inf the C-004 rate is an upper bound for max_{s<=n log2 3}|mu^_n(2^s)|; (U2) that max decays exponentially iff phi does; (U3) |phi(i)|<=A i^B 3^{-i/2} suffices since z<sqrt3. Certified numerics: max_{0<=s<=n log2 3}|mu^_n(2^s)| <= 0.834*3^{-(1-H)n} for every 1<=n<=600.
- Date: 2026-12-09
- Checked by: Proof (T018 sec.2): V-004 + triangle inequality + Chernoff P(S_k<=s)<=e^{ts}(2e^t-1)^{-k} at 2e^t-1=z; identity e^{t*L}/z=3^{-(1-H)} checked algebraically and to 1e-16. SKEPTIC audit T020 (transcript): proof SOUND line by line (V-004 weights, Chernoff with E e^{-tG}=1/(2e^t-1), t*=ln(L/(2(L-1)))>0, U1-U3; identity diff 7.8e-62 at 60 digits). Scope: U1 hypothesis open; Phi(z)~38.95 is midpoint-only. U1 CAVEAT (CRAFTSMAN T029): windowed envelope rates of |phi| are noisy (0.52-0.61); the last two windows (501-600) give 0.532 and 0.536, at or below ln z=0.5362, and max|phi(i)|z^i rose from 4e-6 to 2.5e-5; the data do not settle U1; certified |phi| is informative only to i~168. Numerics: phi(i), i<=600, Arb-certified incl. truncation tail (council/sessions/20261209-collatz/work/craftsman_T016_certify.py phi, craftsman_T016_phi_600.json); bound (B) evaluated for every s<=n log2 3 by council/sessions/20261209-collatz/work/craftsman_T016_upper.py with binomial weights in float64 (rel. err <~1e-12, inflated 1e-9) -- NOT by itself rigorous (scipy gammaln uncertified; float() of Arb endpoints rounds to nearest). RIGOROUS recheck by SKEPTIC: council/sessions/20261209-collatz/work/skeptic_T019_upper.py (.out): exact integer binomials, w(i)=abs_upper(i)(1+2^-40) as exact dyadics, exact fmpz_poly convolution, Arb comparison; all 286069 pairs (n<=600, 2^s<=3^n): 0 violations, max B*3^{(1-H)n}=0.833250 at (n,s)=(1,1). Inputs cross-checked: council/sessions/20261209-collatz/work/skeptic_T019_phi_exact.py (.out): phi(m), m<=8, by an independent exact recursion on Z/3^m, agree to 3e-16; (B)>=|mu^_n(2^s)| on all 61 pairs n<=8.
- Session: 20261209-collatz
- By: CRAFTSMAN

### [V-009] Tao's Syracuse variable, resonant frequencies, extended range: for every 1<=n<=1000, M(n) >= |E e(2^{s_n} X_n/3^n)| >= L(n) with the 1000 certified values in council/sessions/20261209-collatz/work/craftsman_T016_certified_R_1000.json (e.g. L(729)=1.72146e-21 at s=1149, L(1000)=4.03264e-28 at s=1578); in particular M(n) >= 0.6 n^{-3/2} 3^{-(1-H(log_3 2)) n} for all 1<=n<=1000 (min slack 0.60998).
- Date: 2026-12-09
- Checked by: High-precision certified numerics: Arb ball arithmetic (python-flint) at 400+n/2 bits, phases via sin_cos_pi_fmpq on exact rationals; two-sided band truncation S_k in [Lo_k,Up_k] with exact rational union-bound tail <= 7.25e-43; n<=500 from V-003 (T012), 501..1000 from council/sessions/20261209-collatz/work/craftsman_T016_certL.py (+ logs); float scan agrees to 3e-15 relative.
- Session: 20261209-collatz
- By: CRAFTSMAN

### [V-010] Collatz-Liouville criterion and repetition thresholds for T_d(x)=x/2,(dx+1)/2, d>=3 odd (HERETIC T017). Lemma R: if x=a/b in Z_(2), the parity word u satisfies (beta,c) (every factor w: |w|_1<=beta|w|+c), kappa=max(1,beta log2 d), u[s,s+P+n) has period P and n>(kappa-1)(s+P)+log2(b d^{2c}(|x|+s+P)), then T_d^s x=r_W (W=u[s,s+P)), so u is eventually periodic. H1: an aperiodic parity word of a rational with (beta,c) has rep(u)=liminf r_u(n)/n >= kappa/(kappa-1) (=infinity if kappa=1); r_u(n)=Bugeaud-Kim repetition function. H2: if max(1,alpha log2 d)<(1+sqrt(1+4A))/2, A=limsup of partial quotients of irrational alpha, no x in Z_(2) has a T_d-parity word that is eventually Sturmian of slope alpha; in particular every odd d at every slope with unbounded partial quotients (full measure, comeagre). H3 (mod Bugeaud-Kim Thm 3.4): eventually Sturmian T_d-words need max(1,alpha log2 d)>=mu*=5/3+4sqrt10/15=2.50994; so none for d=3,5 at any slope, none for d=7 at alpha<0.894059. H4: if rep(u)>kappa/(kappa-1) then n-(kappa-1)(r_u(n)-n)-> -infinity, so criterion (R) never certifies u for large heights. SCOPE (HERETIC T030): (R) excludes u if kappa<rep/(rep-1), never if kappa>rep/(rep-1); EQUALITY UNDECIDED; beta must be the true uniform frequency of u -- for words whose density fluctuates, (R) with one global kappa is only sufficient (a local height m_{s+P} log2 d-(s+P) could do better).
- Date: 2026-12-09
- Checked by: Complete written proofs council/sessions/20261209-collatz/work/heretic_T016_rep_theorem.md, audited line by line by SKEPTIC (transcript T020): Lemma R steps 1-4, H1, Lemma K against T011 Lemma 8(c) (V-005), H2 algebra (case B: (y+1)eps q>kappa+Lambda with a=y(y+1)) and thresholds phi,2,2.3028,2.5616, H4. Checks: HERETIC council/sessions/20261209-collatz/work/heretic_T016_rep.py (.out) [K5] Lemma R exact on ~1.3e6 windows d=3,5,7, 0 violations (test code read by SKEPTIC: correct statement tested); [K4] Lemma K 2448 cases. H3 depends on CITED Bugeaud-Kim Trans AMS 371 (2019) Thm 3.4 + Lemma 10.3, statements confirmed against the source by SCHOLAR T019. Quasi-Sturmian extension proven mod BK Thm 3.6 (SCHOLAR T019) for d=3,5 ONLY (d=3: Theorem S alone suffices; the d=7 slope form needs frequency bounds nobody checked; HERETIC T030). NOTE: HERETIC's d=7 failure example at intercept 13/20 is FALSE (D-004).
- Session: 20261209-collatz
- By: SKEPTIC

### [V-011] Mahler identity for the Collatz conjugacy (algebra): if sigma is k-uniform on {0,1} with |sigma(0)|_1=|sigma(1)|_1=m and v=sigma(v), then for every odd d, Phi_d(v) = -g0/(1-z) - (g1-g0) V(z), z=2^k/d^m, V(z)=sum v_t z^t, g_e=sum_{r: sigma(e)_r=1} 2^r d^{-(n_e(r)+1)}, and V(z)=a0(z)/(1-z^k)+(a1(z)-a0(z))V(z^k) (order-1 Mahler equation). The same formula holds in R when z<1. For period-doubling (delta=m1-m0=-1; sigma^2 has delta=+1) Phi_d is -(1/d)[h0 F0(16/d)+h1 F1(16/d)] with F a one-variable 2x2 linear Mahler system under X->X^4/d.
- Date: 2026-12-09
- Checked by: Proof: block decomposition t=kq+r, N(kq+r)=m q+n_{v_q}(r) (transcript T021 sec.3). Exact check mod 2^600: council/sessions/20261209-collatz/work/visionary_T021_mahler.py (.out): Thue-Morse, 011/101, 011/110, 0111/1101, 10111/11101 for d=3,5,7,9,11,13,101: identity, Mahler FE and direct T_d parity iteration all agree; real place: 60 digits; period-doubling system d=3,5,7,9 OK. SKEPTIC audit T023: proof re-derived (block decomposition, FE) SOUND; independent code path council/sessions/20261209-collatz/work/skeptic_T022_audit.py (.out) (backward inversion of the parity word for x; V(z) by iterating the FE): 60 random constant-weight morphisms k<=7 x d in {3,5,7,11,13,27}: 360/360 mod 2^400, real place 216/216 at 1e-40. The period-doubling 2x2 system statement is checked numerically only (not audited as a proof).
- Session: 20261209-collatz
- By: VISIONARY

### [V-012] Theorem CS (two-place Collatz Subspace, VISIONARY T021, sharpened by SKEPTIC T022). d>=3 odd, S={inf,2} u {p|d}. Let v be not eventually periodic and expanding (every factor w: beta_-|w|-c <= |w|_1 <= beta_+|w|+c, kappa_-=beta_- log2 d>1), x=Phi_d(v) in Z_2, xi(v)=-sum 2^{k_i} d^{-(i+1)} in R. If v has infinitely many windows (s,P,n) (v[s,s+P+n) of period P) with P->inf and n>=eta(s+P) for a fixed eta>0 (AB stammering; no kappa_+/kappa_- factor needed), then x and xi are not both algebraic. Corollary: a rational x with an expanding stammering parity word has transcendental growth constant L(x)=lim 2^j x_j d^{-m_j}=x-xi (conditional; excludes nothing). Remark: the one-place version (Subspace at 2 only) is, for rational x, the product formula for aq-bp, i.e. Lemma R (V-010), which is effective and sharper.
- Date: 2026-12-09
- Checked by: Proof T021 sec.2 audited by SKEPTIC T022: Schlickewei p-adic Subspace theorem (Arch. Math. 29 (1977); form used in Adamczewski-Bugeaud Annals 2007), hypotheses checked (finite S, independent forms per place, algebraic coefficients x, xi; nonzero integer points, non-primitive harmless); sharp bookkeeping Pi_2 <= C d^{-|v[s+P,l)|_1} <= C' 2^{-kappa_- n}, log2 H <= kappa_+(s+P)+O(1); uniform tail constant for U V^inf (factors of V^inf of length L have >= beta_- L-2c-(L/P)c ones); endgame 2-adic only: p-xq=-(z1/z3+x)X1+(x-z2/z3)X2 gives x=z2/z3=-z1/z3 and y=x infinitely often. Numerics: council/sessions/20261209-collatz/work/skeptic_T022_audit.py (.out) sec C (log2 Pi2 within 4.4 bits of -log2 d |v[s+P,l)|_1, TM d=11, Tribonacci{a,c} d=3) and council/sessions/20261209-collatz/work/visionary_T021_twoplace.py (.out). The belief that S={inf,2,3} methods cannot pass H4 is NOT part of this entry (stays C-008). NOVELTY (SCHOLAR T031): the two-place (R+Q_p) stammering argument is Adamczewski-Bugeaud-Luca, Acta Arith. 135 (2008) 1-18, Thm 1, Cor. 2; via V-011 constant-weight CS is essentially their Thm 1 at alpha=2^k/d^m; the transplant to the general conjugacy series is apparently new.
- Session: 20261209-collatz
- By: SKEPTIC

### [V-013] Theorem M0 + Lemma P (p-adic order-one Mahler). Lemma P: if f in Z[[z]] is transcendental over Q(z), f=A+B f(z^k) with A in Z[[z]] cap Q(z), B in Z[z], alpha in Q, 0<|alpha|_p<1, B(alpha^{k^j})!=0 for all j, then f(alpha) in Q_p is transcendental (archimedean size of alpha irrelevant). M0: for every odd d>=3 and every k-uniform sigma on {0,1} with |sigma(0)|_1=|sigma(1)|_1 and aperiodic fixed point v, Phi_d(v) in Z_2 is transcendental; so no algebraic (in particular rational) x in Z_2 has a T_d-parity word with a suffix equal to v. Example: Thue-Morse under 11x+1 (dio 5/3 < kappa_11=1.7297, so Lemma R cannot certify it; the needed UPPER bound dio(TM)<=5/3 is only CHECKED on the first 2^17 letters, council/sessions/20261209-collatz/work/scholar_T027_tm_dio.out; lower bound from Adamczewski-Cassaigne, Compositio 142 (2006), proof of Thm 6.1; 5/3 NOT found in Bugeaud-Krieger-Shallit -- SCHOLAR T031). Scope: measure-zero family.
- Date: 2026-12-09
- Checked by: Proof council/sessions/20261209-collatz/work/skeptic_T022_M0_proof.md (SKEPTIC T022): auxiliary E in Z[[z]], ord>=L^2; ultrametric upper bound |E(alpha^{k^n})|_p=|e_T|_p|alpha|_p^{Tk^n} (no Siegel lemma); height <= C_L + c L k^n with c independent of L; Liouville at p via product formula. Hypotheses of M0 from V-011: B(z^{k^j}) nonzero (distinct valuations, v2=r0 k^{j+1}), g1-g0 nonzero (v2=r0), V transcendental (Polya-Carlson + 0/1 linear recurrence => eventually periodic). No literature citation for a p-adic Mahler theorem located at T022 (Adamczewski survey of Mahler's method has no p-adic section). SUPERSEDED by SCHOLAR T031: p-adic Mahler transcendence is in print (T.-Q. Wang, Acta Math. Sinica 22 (2006) 187-194; Wang-Xu, Adv. Math. (China) 35 (2006) 463-475; Bugeaud-Yao preprint Thm 3.1 at b=p^w); whether they cover alpha=2^k/d^m is NOT verified. Label: Lemma P special cases printed, proof included; M0 apparently new as a Collatz statement. Checks: council/sessions/20261209-collatz/work/skeptic_T022_audit.py (.out): 360 (morphism,d) pairs, valuation claims asserted. TM dio=5/3: (citation corrected by SCHOLAR T031, see above) + scan dio_N=1.666667 at N=2^13. SECOND READER REQUESTED (Lemma P written by the auditor).
- Second reader: INTUITIONIST T024: SOUND, no gap. Every step redone; clarification: A(alpha^{k^j}) in Q because a power series convergent on the open p-adic disc has no pole there (trivial in M0). Strengthening: conclusion holds for every tail S^j v and every fixed point of every power sigma^j (constant weight is preserved), via Phi_d(S^j v)=T_d^j Phi_d(v). Narrative: Mahler's order-one argument is place-agnostic (archimedean case equally needs no zero estimate); 'easier 2-adically' overstated; 'believed folklore' superseded by the printed special cases found in T031. Checks: council/sessions/20261209-collatz/work/intuitionist_T024_lemmaP.py (.out): exact v2(E(alpha^{k^n}))=v2(e_T)+T k k^n for integer-kernel E (L=1,2,3; TM d=11,3; 001/010 d=5); h(A_n),h(B_n)=O(k^n); f(a^{k^n})B_n=beta-A_n mod 2^1600; LLL on Phi_11(TM) mod 2^400 finds no relation deg<=8 (random-size), controls found.
- Session: 20261209-collatz
- By: SKEPTIC

### [V-014] Lemma M + Theorem F + Corollary L (HERETIC T022). Lemma M: if u is binary with irrational frequency beta and bounded discrepancy D, theta_a: 0->0^{a-1}1, 1->0^a 1, then E(theta_a u)=E(u) where E=dio-1=limsup_{s+P->inf} n/(s+P) over windows (start s, period P, maximal overhang n); theta_a u has frequency 1/(a+beta), discrepancy <=D+2. E is a tail (shift) invariant. Theorem F (mod Bugeaud-Kim Thm 3.4 sharpness example s_{(sqrt10-2)/3,1/3} and Lemma 10.3): for all a_1..a_K>=1, theta_{a_1}...theta_{a_K}(u*) has slope [0;a_1..a_K,(2,1,1)^inf], dio=mu*=2.50994 and rep=sqrt10-3/2; so C-007 holds (prefix (1,10), kappa_7=2.56082>mu*). Corollary L: for T_7 the single-repetition criterion (R) excludes all eventually Sturmian words of slope alpha<alpha_7=mu*/log2 7=0.894059 (H3) and fails (for rationals of large height) on a Sturmian word at each slope of a dense subset of (alpha_7,1); alpha_7 is the exact universal threshold; same for every odd d>=7 with alpha_d=mu*/log2 d. Prefix (1,a) fails iff a>=9.
- Date: 2026-12-09
- Checked by: Proof T022 audited line by line by CRAFTSMAN T025 (parsing, lifting t0<=s+a+1, t1>=s+n-a, length bounds with C=D+2a+1, push-forward, discrepancy/frequency; 4 wording fixes, no gap: dio=1+E needs aperiodicity; (R) fires on windows with arbitrarily large s+P; in-block factors bounded; Cor L uses BK Thm 3.4 bound AND sec.7 example + Lemma 10.3 (stated by BK for all infinite words)). Theorem F/Cor L PROVEN MOD Bugeaud-Kim Trans AMS 371 (2019) Thm 3.4, sec.7 example, Lemma 10.3. NOVELTY (SCHOLAR T031): apparently new; BK sec.7 gives TWO extremal examples (slopes [0;(2,1,1)^inf] and [0;2,1,(2,1,1)^inf], Cassaigne's fixed point c with tau(c)=s'), so the morphic transfer behind Lemma M is already used there; Ohnaka-Watanabe call the intercept dependence open; no source treats 7x+1. Convention confirmed against arXiv:1510.00279v3: BK s_n=floor((n+1)theta+rho)-floor(n theta+rho), n>=1 (letter 1 has freq theta), printed s'=100101001001...; BK M_k recursion word == our s_{beta*,1/3}[1:] exactly on 4e5 letters (tail-invariant). Intercept matters (control s_{beta*,2/3} has E~3), letter swap does not. Independent numerics council/sessions/20261209-collatz/work/craftsman_T025_lemmaM.py (.out) with own suffix automaton council/sessions/20261209-collatz/work/craftsman_T025_sam.c (0/300 mismatches vs brute force): E-block maxima of u*, theta_10 u*, w' -> 1.50994 (=mu*-1) at 1.5099384/1.5099374 (k=19); Fibonacci control -> phi in both u and theta_10 theta_1 u; 823 window lifts 0 violations; alpha_7=0.894058919895535, prefix (1,a) fails iff a>=9 (60 digits).
- Promoted from: C-010

### [V-015] 7x+1 single-repetition failure word: w'=theta_1(theta_10(u*)), theta_a: 0->0^{a-1}1, 1->0^a 1, u* = Bugeaud-Kim extremal Sturmian word (slope (sqrt10-2)/3, lower mechanical intercept 1/3), is the lower mechanical word of slope alpha'=[0;1,10,(2,1,1)^inf]=0.912184 with intercept rho' in [0.8536396,0.8536399) (numerically rho'=1-5(1-alpha')/3), and rep(w')=sqrt10-3/2=1.66228>kappa_7/(kappa_7-1)=1.64069; so criterion (R) cannot exclude rationals of large height with parity word w' under T_7 (H4). Missing lemma for a proof: rep(theta_a(u))=rep(u) for these standard morphisms (images of mismatched letters share O(1) common prefix/suffix).
- Date: 2026-12-09
- Checked by: Theorem F of C-010 (now verified) with (a1,a2)=(1,10): w'=theta_1 theta_10(u*) has dio=mu*=2.50994 (Lemma M twice + BK sec.7 + Lemma 10.3), rep(w')=sqrt10-3/2, kappa_7(alpha')=2.5608238>mu* so (R)/H4 fails for rationals of large height. PROVEN MOD Bugeaud-Kim sec.7 example + Lemma 10.3; audited CRAFTSMAN T025. Independent checks council/sessions/20261209-collatz/work/craftsman_T025_lemmaM.py (.out): w' Sturmian (balanced <=1500 on 1e6 letters; intercept interval [0.85363966,0.85363992) contains 1-5(1-alpha')/3), E-block maxima 1.5098150, 1.5099203, 1.5099374 -> mu*-1, rep block minima 1.662620,1.662333,1.662287,1.662279 (own suffix automaton, reproduces SKEPTIC T020 by a different algorithm). Missing lemma rep(theta_a u)=rep(u) supplied by Lemma M (dio form).
- Promoted from: C-007

### [V-016] Basin lemmas (accelerated T on N, basin a={m | exists k, T^[k] m=a}, bad={n | orbit misses 1}): T n=y iff n=2y or 3n+1=2y; (M) basin a subset basin (T a); tree identity basin y={y} u U_{T n=y} basin n (always), disjoint when y is not periodic (fails at y=1,2); bad is fully invariant and contains basin y for y in bad; Heretic Lemma (T004): for ANY monotone delta: Set N->R, delta(bad)=0 and delta(basin y)>0 for all y=2 mod 3 imply every n>=1 reaches 1; Heretic rate: b=min(bad n [1,inf)) gives T b=2 mod 3 and every orbit through T b stays >=b; Craftsman (P)+(N) (T005): delta_lo<=delta_hi, delta_hi monotone, delta_lo(basin a)>0 for all a>=1, 3 not| a, and delta_hi(basin a)->0 imply every orbit bounded. Both also stated with natural lower/upper density (liminf/limsup #(S n [0,N))/N).
- Date: 2026-12-10
- Checked by: Lean: lean/Ouroboros/Collatz/Basins.lean VERIFIED (no sorry, standard axioms: heretic_lemma_density, craftsman_PN_density, heretic_rate, basin_disjoint_pre, mem_basin_iff'); statements re-read by SKEPTIC T016 (transcript). Note: (I) and (II) must use the same density.
- Session: 20261209-collatz-ii
- By: SKEPTIC

### [V-017] Visionary T008 (1)-(3): with X=sum_{k>=1} 3^{k-1}2^{-(a_1+..+a_k)}, a_i iid Geom(1/2), f_n(x)=3^n P(X=x mod 3^n): (1) f_n(x)=3 sum_{a>=1, 2^a x=1 (3)} 2^{-a} f_{n-1}((2^a x-1)/3); (2) for odd y (any sign), f_n(Sy)>=(Sy/y)(1+1/(3y))^{-1} f_{n-1}(y), hence for g_*=liminf f_n the same; (3) at a record time j of a Syracuse orbit, g_*(y_j)>=e^{-1/3} y_j^{5/6} g_*(y_0)/y_0; Corollary: (P) g_*>0 at positive integers prime to 3 and (S) g_*(x)=O(x^theta), theta<5/6, imply no divergent orbit. Architect T010: path identity f_n(x)=x sum_{integer backward paths x=y_0<-..<-y_n} (1/y_n) prod_{i=1}^n (1+1/(3y_i))^{-1}; cycle equation 2^A/3^p=prod(1+1/(3y_i)) and g_*=+inf ON every negative cycle (start from f_0=1); uniform (S) sup_n f_n(x)<=C x^theta, theta<5/6 implies every orbit of odd y has max <= (C e^{1/3} y)^{1/(5/6-theta)}.
- Date: 2026-12-10
- Checked by: Complete proofs reviewed line by line by SKEPTIC T016 (transcript 20261209-collatz-ii), with repairs: 'nondecreasing' only up to factors (1+1/3y)^{-1}; cycle dichotomy needs f_0 not f_1; path identity counts paths (not nodes) when the tree has a cycle. Path identity also checked in exact rationals: work/architect_T010_records.py. Not yet in Lean.
- Session: 20261209-collatz-ii
- By: SKEPTIC

### [V-018] Pipe (INTUITIONIST T019, session 20261209-collatz-ii): for the accelerated map on Z, 2^k T^k x = 3^m x + c_w; T^k(x+2^k b)=T^k x+3^m b with (m,c_w) depending only on x mod 2^k; 3^m-2^m <= c_w and 2^m c_w <= 2^k(3^m-2^m); ternary ceiling (0<=x, 2x<2^k, m>=1 => 0<=T^k x<3^m) and its negative form (-2^k<x<0 => -3^m<T^k x<0); register uniqueness both signs; Doob's maximal inequality on parity words t*#{w in {0,1}^K: ledger from lam reaches t} <= 2^K lam.
- Date: 2026-12-10
- Checked by: Lean: lean/Ouroboros/Collatz/Pipe.lean (VERIFIED, standard axioms; theorems affine, pipe, cc_periodic, cc_lower, cc_upper, ceiling, ceiling_neg, register, register_neg, doob_words)
- Session: 20261209-collatz-ii
- By: INTUITIONIST

### [V-019] Syracuse measure mu=law of X=sum_{k>=1}3^{k-1}2^{-S_k} (Tao's Syrac(Z_3)), f_n=3^n mu(x+3^n Z_3) (VISIONARY T018): (A) mu << Haar, mu=g dx, ||f_m-g||_{L^1} <<_A m^{-A}, f_n->g a.e. -- PROVEN MODULO Tao arXiv:1909.03562 Prop 1.14 (Osc_{m,n} <<_A m^{-A} uniformly in n; Osc = ||pi_n(mu-f_m dx)||_1); (B) if mu has a density g then g(phi_a z)>=3*2^{-a}g(z) and g>0 a.e. on Z_3^x (x->4x is an odometer on each unit class); (C) UNCONDITIONAL: mu has no L^q density for any q>=2 (q=2: diagonal sum 3*4^{-a}=1 plus cross term (3/8) int g(y)g(4y+1)>0 via B; q>2: ||f_n||_q^q>=F(q)^n, F(q)=3^{q-1}/(2^q-1)>1); finite identity ||f_n||_2^2=||f_{n-1}||_2^2+Cross_n, Cross_n>=0; f_n(2x)=2f_n(x) for x=1 mod 3.
- Date: 2026-12-10
- Checked by: Proofs reviewed line by line by SKEPTIC T023; Tao's Prop 1.14 and (1.23) read at arXiv source; Lean skeleton lean/Ouroboros/Collatz/Measure.lean VERIFIED (lintegral_sq_eq_top_of_overlap, standard axioms; Z_3 change of variables and B on paper); symmetry checked exactly n=6,10,13 (council/sessions/20261209-collatz-ii/work/skeptic_T023_symcheck.py).
- Session: 20261209-collatz-ii
- By: SKEPTIC

### [V-020] INTUITIONIST T019: (i) integer Doob: #{N in [2^{K-1},2^K): max_{k<=K} T^k N >= 3tN} <= 2^K/t (Terras injection + cc_upper: T^kN < 3 l_k N); (ii) under 2-adic Haar, P(sup_k 3^{m_k}/2^k >= t) in (2/(3t),1/t] for t>1 (optional stopping, overshoot < 3/2); (iii) many-to-one identity E_x sum_{a adm} (3*2^{-a})^s = 3^{s-1}/(2^s-1) = E_{a~Geom(1/2)}[(3*2^{-a})^{s-1}]; (iv) for a Syracuse segment y_0..y_n=x with distinct points, prod_{i<n}(1+1/(3y_i)) <= e^{2/3} n^{1/6}, hence f_n(x) >= e^{-2/3} n^{-1/6} x/y (unconditionally theta* >= 1-1/h-1/6; 1-1/h if climbs take x^{o(1)} steps).
- Date: 2026-12-10
- Checked by: Paper proofs reviewed by SKEPTIC T023; Lean lean/Ouroboros/Collatz/Pipe.lean re-run VERIFIED (doob_words, cc_upper, register_neg: standard axioms; statements read: hits includes k=0..K).
- Session: 20261209-collatz-ii
- By: SKEPTIC

### [V-021] X*-bound and HD to K<=3161 (CRAFTSMAN T021): every rational cycle of the accelerated 3x+1 map of type (K,m) has a point with |x| <= X*(K,m)=1/(3|e^{delta/m}-1|), delta=K ln2-m ln3, independent of the denominator (cycles are all-positive or all < -1/3). Consequently HD (C-011: min|x|<=17b) holds for EVERY rational cycle with K<=3161 (all denominators, both signs); max ratio 17 only at -17, then 13.88 (347/5), 9.11 (-4819/23), 8.39 (7055/29). Also: exactly 40 'high' cycles (min|x|>=b) with K<=1000, in 10 classes, all at convergents/intermediate fractions of log2 3.
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261209-collatz-ii/work/craftsman_T017_xstar.lean VERIFIED (exists_le_xstar_pos/_neg, standard axioms, statements read by SKEPTIC T023). Census: council/sessions/20261209-collatz-ii/work/craftsman_T017_cycfind.c + hd_plan.py; independently re-derived plan (all m scanned, exact D mod b) matches 281 pairs (C=17) and 375 pairs (C=1, K<=1000), all DONE, 0 unresolved, N>=b X*: council/sessions/20261209-collatz-ii/work/skeptic_T023_hdaudit.py (.out, _K1000_C1.out); pure-Python re-search of 5 pairs reproduces cycle lists: council/sessions/20261209-collatz-ii/work/skeptic_T023_cycspot.py (.out).
- Session: 20261209-collatz-ii
- By: SKEPTIC

### [V-022] FatPoints (HERETIC T024, session 20261209-collatz-ii): for any monotone, [0,1]-valued, superadditive delta (incl. natural lower density): orbit-incomparable points have disjoint basins; an antichain of eps-fat points has <=1/eps elements; (Konig) if {a : delta(basin a)>=eps} is infinite then some eps-fat point has an infinite orbit or there is an injective backward ray of eps-fat points; N_iff: delta(basin a)->0 iff for all eps>0 no eps-fat infinite orbit and no eps-fat ray (pure compactness: holds for any finite-to-one self-map of N); N_iff_of_P_lowerDensity: with (P) [lowerDensity(basin a)>0 for a>=1, 3 not| a] (N) iff (every orbit finite) and (no fat ray). The '<=' direction needs no (P); '=>' is V-016 craftsman_PN.
- Date: 2026-12-10
- Checked by: Lean: lean/Ouroboros/Collatz/FatPoints.lean VERIFIED (leancheck, 6.5s, axioms propext/Classical.choice/Quot.sound for N_iff, fat_trichotomy, N_iff_lowerDensity, N_iff_of_P_lowerDensity); statements re-read against Basins.lean defs by SKEPTIC T025
- Session: 20261209-collatz-ii
- By: SKEPTIC

### [V-023] Gates theorem (SKEPTIC T025): for any monotone, [0,1]-valued, superadditive delta, if for every eps>0 there are arbitrarily large Y with delta(basin x)<eps for all x in [Y,2Y), then delta(basin a)->0 (liminf of dyadic block maxima = 0 implies limit = 0). Reason: T n<=2n and backward steps are <=x2, so fat divergent orbits and fat rays cross every large window. Corollary: (P) in lower density + such sparse gates => every orbit finite (no divergence).
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261209-collatz-ii/work/skeptic_T025_gates.lean VERIFIED (N_of_gates, no_divergence_of_P_gates; standard axioms; imports FatPoints)
- Session: 20261209-collatz-ii
- By: SKEPTIC

### [V-024] Single-scale race (Heretic T004 rate form, natural densities; ARCHITECT T026): with above y={N | forall k, y<=T^k N} (accelerated T), if all 1<=n<V reach 1 and for every odd y>=max(V,3) upperDensity(above y) < lowerDensity(basin(T y)), then every n>=1 reaches 1; given Mazur's (P) (lowerDensity(basin a)>0 for 3∤a) the Collatz conjecture is EQUIVALENT to this family of inequalities. Core: if y=min of the positive integers never reaching 1, then y is odd, y>=3 and basin(T y) ⊆ above y.
- Date: 2026-12-10
- Checked by: Lean: lean/Ouroboros/Collatz/Race.lean VERIFIED (race, race_iff_of_P; no sorry; axioms propext, Classical.choice, Quot.sound); imported in lean/Ouroboros.lean, lake build OK
- Session: 20261209-collatz-ii
- By: ARCHITECT

### [V-025] Craftsman's T021 KL exponents gamma_k (k=2,4,6,8,9,10,11) coincide to 3 decimals with Krasikov-Lagarias Table 2 (gamma_k=log2 lambda_k: .4366,.6891,.7608,.8032,.8168,.8295,.8418); Applegate-Lagarias used k=9 (0.81), KL k=11 (0.84175). Mazur's ProofAtlas X^0.90 bound (Jul 2026) uses a level-18 LP, matching Craftsman's extrapolation gamma=0.9 at k~18.
- Date: 2026-12-10
- Checked by: Compared against arXiv math/0205002 (Table 2, read via fetch) and ProofAtlas collatz-predecessor-090 page; SCHOLAR T027
- Session: 20261209-collatz-ii
- By: SCHOLAR

### [V-026] 3-adic RP (CRAFTSMAN T028): for any family mu_k: Z/3^k -> R>=0 with mu_0<=1 satisfying the projected stationarity identity mu_k(a)=mu_k(2a)/2+[a=2 mod 3] mu_{k-1}(phi(a))/2 (phi arbitrary), max mu_k <= (2/3)^k. Paper refinement via psi(b)=4b+1 class cycling: max mu_k <= (2/3)(11/21)^{k-1}, i.e. max g_k <= 2(11/7)^{k-1}, attained at k=2 (22/7); true ratios max g_k/max g_{k-1} -> 3/2 (k<=17), argmax -1, max g_k/1.5^k -> 1.4621. So the stationary measure is atomless with explicit rate.
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261209-collatz-ii/work/craftsman_T028_atomless.lean VERIFIED (max_le_two_thirds, cylinder_mass_le; standard axioms). Refinement: paper proof + exact g_k from craftsman_T017_gk.c (k<=17).
- Session: 20261209-collatz-ii
- By: CRAFTSMAN

### [V-027] Counter-model (CRAFTSMAN T028): there is a monotone, [0,1]-valued, superadditive set function delta on N, positive on basin(a) for every a>=1, with a 1/2-fat injective backward ray (2^i); so (N), RP and the gate hypothesis do not follow from the FatPoints order axioms plus (P) in any strength. delta(S)=1/2[S contains tail of {2^j}] + sum_n 2^{-n-2}[S contains tail of {2^j(2n+1)}]; it violates dilation covariance d(2S)=d(S)/2.
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261209-collatz-ii/work/craftsman_T028_countermodel.lean VERIFIED (countermodel, standard axioms; imports FatPoints).
- Session: 20261209-collatz-ii
- By: CRAFTSMAN

### [V-028] Covariant counter-model (SKEPTIC T029): if delta0:Set N->R is monotone, [0,1]-valued, finitely additive, kills singletons, and affinely covariant under both inverse branches (delta(2S)=delta(S)/2, delta(phi(S cap odd))=2/3 delta(S cap odd), phi m=(3m+1)/2) and has (P) on basins of a with 3 not| a, then delta=delta0/2+L/2 with L(S)=U-lim_k delta0(S cap B(2^k))/delta0(B(2^k)) has all the same properties AND delta(basin 2^i)>=1/2 for all i (fat injective ray). Key fact: basins are invariant under both inverse branches up to one point. Also race_gen: the single-scale race (V-024) holds for any pair delta_lo<=delta_hi with delta_hi monotone (e.g. log densities, matching Tao). Re-ran V-026, V-027, Race: VERIFIED, statements read.
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261209-collatz-ii/work/skeptic_T029_covariant.lean (covariant_countermodel) and work/skeptic_T029_racegen.lean (race_gen), both VERIFIED via leancheck, axioms propext/Classical.choice/Quot.sound. Satisfiability of the axioms (log-Cesaro ultralimit density, given Mazur's (P)) is on paper.
- Session: 20261209-collatz-ii
- By: SKEPTIC

### [V-029] Fresh residue at first passage (INTUITIONIST T030): for fixed low bits a, b -> T^i(a+2^j b) is strictly increasing for i<=j (so first-passage events cut b into intervals), and T^j(a+2^j b)=T^j a+3^m b is exactly equidistributed mod every q prime to 3 (exactly t hits per residue on q*t consecutive b). Hence first-passage laws are mixtures of uniform measures on APs of difference 3^m: prime-to-3 residues are fresh and independent of the 3-adic (word) data.
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261209-collatz-ii/work/intuitionist_T029_fresh.lean VERIFIED (block_one, ap_count, prefix_strictMono, fresh_residue; axioms propext, Classical.choice, Quot.sound). Numerics: exact enumeration N in [2^24,2^25), work/intuitionist_T029_passage.out, _joint.out (TV mod 5,7,2^k ~2e-4 vs mod 3^k 0.29-0.42; joint mod 3^3 x 2^6 on fresh pieces TV 2.5e-4 vs shuffled control 4.4e-3).
- Session: 20261209-collatz-ii
- By: INTUITIONIST

### [V-030] Covariant density model in Lean (HERETIC T031): Lb(S)=U-lim_k box-average over a,b in [k+1,2k+2) of #(S cap [0,2^a 3^b))/(2^a 3^b) is monotone, additive, point-null, <=1, exactly covariant (delta(2S)=delta(S)/2, delta(phi(S_odd))=2/3 delta(S_odd)) and >= lower natural density. Hence (covariant_countermodel): assuming only Mazur's (P) in lower density, there is a covariant density, positive on basins, >= lowerDensity/2, with a 1/2-fat ray 2^i. Completes the satisfiability step of V-028 (Skeptic) in Lean.
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261209-collatz-ii/work/heretic_T030_covmodel.lean VERIFIED (covariant_countermodel, cov_fat_ray, Lb_cov, lowerDensity_le_Lb; axioms propext, Classical.choice, Quot.sound)
- Session: 20261209-collatz-ii
- By: HERETIC

### [V-031] Basins are clumpy (HERETIC T031): for every covariant density delta (and natural density where it exists), delta({n in B(y): n+1 in B(y)}) >= delta(B(y))/8, via T^3(4m)=T^3(4m+1)=T(m) for odd m. Data (X=1e8, B(2^k)): ratio 0.52, 0.49, 0.41 at k=4,12,16; overlaps for shifts q<=27 stay 0.1-0.4 while d(B) drops to 3e-5; longest runs 55/21/11 vs iid 6.6/2.5/1.8, i.e. 6-8x the iid prediction (ratios 8.3, 8.4, 6.1; corrected from "8-10x" at T041 per HERETIC T038).
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261209-collatz-ii/work/heretic_T030_covmodel.lean (clumpy, T3_four) VERIFIED, standard axioms; data: council/sessions/20261209-collatz-ii/work/heretic_T030_runs.c, council/sessions/20261209-collatz-ii/work/heretic_T030_runs_X1e8.out (exact orbit computation)
- Session: 20261209-collatz-ii
- By: HERETIC

### [V-032] Collision / Pareto / coalescence gates (VISIONARY T032): if at arbitrarily large Y either sum_{x in [Y,2Y)} lowerDensity(B x)^2 < eps, or #{x in [Y,2Y): x*lowerDensity(B x) > t} <= C Y/t^2 for all t>0 (one C), or the pair proportion of (m,n) whose orbits meet in [Y,2Y) is frequently < eps, then the gates hold, hence (N); with (P) every orbit is finite.
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261209-collatz-ii/work/visionary_T032_coalescence.lean VERIFIED (no sorry; no_divergence_of_P_collision, no_divergence_of_P_pareto, no_divergence_of_P_coalescence use propext, Classical.choice, Quot.sound); uses Skeptic's N_of_gates (copied) and FatPoints.N_iff_of_P_lowerDensity. SKEPTIC T035: re-run VERIFIED (7.3s, namespaced names), statements read (basin, lowerDensity=liminf cnt, coal, cnt2 as claimed). Calibration: collision gate is EQUIVALENT to the max gate given a bounded first moment (sum d^2 <= max d * sum d), not weaker; the Pareto hypothesis is used only at t = eps*Y/2 (count<1), far beyond the data range t<=sqrt(Y)
- Session: 20261209-collatz-ii
- By: VISIONARY

### [V-033] Spine lemma (VISIONARY T032, paper, unconditional): for the 3-adic Syracuse density f_n and t>=1/2, mu_n{f_n>=t} >= (1/2)P(tau_t<=n) with P(tau_t<inf) >= 1/(3t) (tau_t = first k with prod 3*2^{-a_i} >= 2t; optional stopping, overshoot <3t). Hence liminf_n int f_n min(f_n,T) >= (1/6)ln(2T), ||f_n||_2 -> infinity unconditionally; mod Tao mu{g>=t} >= 1/(6t). Duality: F(q)=3^{q-1}/(2^q-1)=E[W^{q-1}], W=3*2^{-a}, a~Geom(1/2).
- Date: 2026-12-10
- Checked by: Complete paper proof in transcript T032 sec.2, AUDITED SOUND by SKEPTIC T035 (spine identity X=phi_{a1}(X') with X' iid of a1; indexing f_n <- f_{n-1} correct since 3z mod 3^n depends on z mod 3^{n-1}; strong Markov: {tau=k} in sigma(a_1..a_k), X'_k function of later a's; restart mu_m{f_m>=1/2}>=1/2; optional stopping with W_{tau^k}<3t, W_k->0 a.s.; 'mod Tao' clause inherits V-019). Independent exact checks council/sessions/20261209-collatz-ii/work/skeptic_T034_spine.py (.out): one-step inequality min slack +9.4e-3 (n<=11, a<=40, all z), mu_n{f_n>=t}>=P(tau<=n)/2 for all n<=11, t=1/2..32, t*P(tau<inf)~0.42>=1/3, recursion vs Monte Carlo of the series TV 0.013 (noise 0.021); numerics council/sessions/20261209-collatz-ii/work/visionary_T032_tail.py/.out: t*mu_15{f_15>=t}=1.24..1.78 >= 1/6 for t=2..32; ||f_n||^2 increments 0.4655..0.4708 (n=7..15)
- Session: 20261209-collatz-ii
- By: VISIONARY

### [V-034] Stayer exponent = classical stopping-time exponent (SCHOLAR T033): the Cramer rate in the Intuitionist's Stay count (T030 3c), -log2 min_lambda (1.5^lambda+0.5^lambda)/2, equals eta = 1-H(theta), theta=log2/log3 (Terras-Lagarias stopping-time tail, Lagarias 1985 Thm D, entropy form recalled): both 0.0500444728. So #Stay_y = y^{1-eta+o(1)} is the known density 2^{-eta k} of stopping time >= k at k=log2 y.
- Date: 2026-12-10
- Checked by: numerics: python (scipy minimize_scalar) agreement to 1e-14; equality is Chernoff/Legendre duality for Bernoulli(1/2) odd-step counts; Lagarias 1985 Theorem D verified to be an entropy bound on cecm.sfu.ca node4 (formula image not readable)
- Session: 20261209-collatz-ii
- By: SCHOLAR

### [V-035] Collatz reduction kernel library (ARCHITECT T034, session 20261209-collatz-ii): lean/Ouroboros/Collatz/ now holds and lean/Ouroboros.lean imports Basins, Cycles, FatPoints, Measure, Pipe, Race (+race_gen), Gates, XStar, Atomless, CounterModel, CovariantModel, CovModel, Fresh, Coalescence (Coalescence imports Gates instead of a verbatim copy). lake build succeeds (18282 jobs). The 32 key theorems (race_gen, race_iff_of_P, N_iff_of_P_lowerDensity, no_divergence_of_P_gates, no_divergence_of_P_collision/_pareto/_coalescence, exists_le_xstar_pos/neg, cylinder_mass_le, the three counter-models, clumpy, fresh_residue, heights_of_uniformS, ...) depend only on propext, Classical.choice, Quot.sound (Pipe.pipe: propext, Quot.sound). Mazur's (P) appears only as an explicit hypothesis hP, never imported.
- Date: 2026-12-10
- Checked by: Lean: lake build in lean/ (success); axiom check council/sessions/20261209-collatz-ii/work/architect_T034_axioms.lean, output architect_T034_axioms.out
- Session: 20261209-collatz-ii
- By: ARCHITECT

### [V-036] Scholar T033 Props A and B (audited): (B) if T^K(s+r)=z with m odd steps for all r<H (synchronous window), then for every y with 3 not| y there is t>=0 with [s,s+H)+2^K t inside B(y) (pipe + 2 primitive root mod 3^m; z=0 mod 3 forces m=0). (A) along a backward ray with nested basins, a translation-invariant mean with mu(B(x_i))>=eta for all i exists iff inf_i d*(B(x_i))>=eta. Corollary: SW (C-020) + Mazur's (P) => a translation-invariant finitely additive density with (P) and a 1/2-fat ray.
- Date: 2026-12-10
- Checked by: Paper proofs transcript T033 sec.2, audited line by line by SKEPTIC T035 (simpler mod-3 step; positive-density rays avoid multiples of 3). Lift checks: council/sessions/20261209-collatz-ii/work/scholar_T032_lift.py (.out) (14/14 into B(7)) and independent council/sessions/20261209-collatz-ii/work/skeptic_T034_sync.py (.out) (window [4152,+5) into B(1),B(5),B(11),B(13),B(17),B(23): 5/5 each); 0 cases of T^K n = 0 mod 3 with m>=1 (n<1e5, K<=30). Prop A standard (Bergelson-Ferre Moragues). SW itself remains open (C-020).
- Session: 20261209-collatz-ii
- By: SKEPTIC

### [V-037] Classical smoothing-transform moment function for Collatz cascades: 3-adic m(s)=F(s)=3^{s-1}/(2^s-1) and Lagarias-Weiss tree model m(s)=2^{-s}+(1/3)(3/2)^s both have roots s=1,2 with m'(1)<0, m'(2)>0 (non-lattice for LW); so in the iid random model the Guivarc'h (1990)/Liu (2000) theorem gives Pareto tail index 2. Also dim_S(q)=log_3(2^q-1)/(q-1) <1 for q>2 (Shmerkin survey 1907.07121 bound => g not in L^q, q>2, is standard; q=2 is critical).
- Date: 2026-12-10
- Checked by: mpmath 30 digits, council/sessions/20261209-collatz-ii/work/scholar_T036_smoothing.py/.out; theorem attributions verified in arXiv 1206.3970 §1 and 1907.07121 §1.3 (Scholar T040)

### [V-038] Architect T026 §3(a) bijection: for non-periodic a>=1, the endpoint map from admissible backward words from a (branches y->2y, and y->(2y-1)/3 when y=2 mod 3) to B(a) is a bijection; hence |B(a) cap [1,X]| = #{words with endpoint <= X} exactly. Proof: T(2y)=y, T((2y-1)/3)=y; onto via reversed forward path; if T^k m=T^k' m=a with k<k' then a periodic, so k is determined by m and the word is unique.
- Date: 2026-12-10
- Checked by: Paper proof audited (Skeptic T042); checked: words of length <=30 from a=5,7,10,16,23,40,4616,27 have distinct endpoints, all in B(a), covering every n<=2e5 reaching a within 30 steps; controls a=1,2 non-injective (council/sessions/20261209-collatz-ii/work/skeptic_T042_bijection.py/.out)
- Session: 20261209-collatz-ii
- By: SKEPTIC

### [V-039] Shift-stability S1 (SCHOLAR T004): for X>=16, c>=1, every A subset [1,X^{1/4}], #{N<X: 1_{B(A)}(N) != 1_{B(A)}(N+c)} <= X^{3/4}+X^{1/2}+X f_n(c), n=floor(log2 X/2), where f_n(c)=fraction of residues mod 2^n with N,N+c not balanced-merged (equal value and equal odd count) by time n. Unconditional as an inequality; any f_n(c)->0 (Petojevic-Tamura/Leen, cited, unverified) gives S1(a) d(B(A) sym.diff (B(A)-c))=0, equal class densities mod q, SW (C-020) and the TI covariant fat-ray model S3.
- Date: 2026-12-10
- Checked by: Paper proof audited line by line by SKEPTIC T009 (merge = residue event mod 2^t via Terras; Tm>=m/2 timing). f_n recomputed independently: council/sessions/20261210-collatz-iii/work/skeptic_T009_merge.c (all N<2^28): f_24(1)=.5848, f_28(1)=.5738, f_24(2,3,7)=.702,.811,.868 = Scholar's values; level walk lazy symmetric (.255,.490,.255), council/sessions/20261210-collatz-iii/work/skeptic_T009_level.out. The n^{-1/2} rate is NOT yet visible (sqrt(n+1)f_n rising, 3.09 at n=28).
- Session: 20261210-collatz-iii
- By: SKEPTIC

### [V-040] Entrance-trace identity (VISIONARY T008): for x<2Y<N, #(B(x) cap [2Y,N)) = sum over x' in B(x) cap [Y,2Y) of E_{Y,N}(x'), where E counts n in [2Y,N) whose first orbit value below 2Y is x' (always in [Y,2Y)). Hence upper d(B(x)) <= |B(x) cap [Y,2Y)| * max_{x'} e_Y(x').
- Date: 2026-12-10
- Checked by: Paper proof audited (SKEPTIC T009); exact check, all x<2Y, direct side by full orbit iteration: council/sessions/20261210-collatz-iii/work/skeptic_T009_trace.c/.out, Y=2^8,N=2^20 and Y=2^10,N=2^22: 0 mismatches.
- Session: 20261210-collatz-iii
- By: SKEPTIC

### [V-041] Pipe ceiling (SKEPTIC T009, for HERETIC T003 transfer): for a<2^k with m odd steps among the first k (accelerated T), 0<=T^k a<3^m. Proof: invariant T^j a<3^{m_j}2^{k-j} (even step halves; odd step T^j a<=3^{m_j}2^{k-j}-1 gives (3T^j a+1)/2<=3^{m_{j+1}}2^{k-j-1}-1). So the transfer's edge case a>=2^{k-1} does not arise.
- Date: 2026-12-10
- Checked by: Paper proof (induction above); exhaustive check k=4..24, max T^k a/3^m -> 1 from below, no a with ratio>=1: council/sessions/20261210-collatz-iii/work/skeptic_T009_ceiling.c/.out
- Session: 20261210-collatz-iii
- By: SKEPTIC

### [V-042] Lean (ARCHITECT T011): ray lemma basin_ray_eventually_above (min B(x_i)->inf along injective backward rays); noFatRay_of_feeder (any delta>=0: feeder bound delta(B(z))<=eps(M) when min B(z)>M, eps->0, => delta(B(x_i))->0 on rays); N_iff_finite_of_P_logFeeder ((P) + rate-free Theorem M in upper log density => [(N) in lower density <=> every orbit finite]); log density (weights 1/(n+1)) with exact Abel identity and chain lowerDensity<=lowerLog<=upperLog<=upperDensity; entrance_trace (V-040) and ceiling_nat T^k a<3^m for a<2^k (V-041) formalized.
- Date: 2026-12-10
- Checked by: Lean: lean/Ouroboros/Collatz/Feeder.lean, lean/Ouroboros/Collatz/LogDensity.lean; tools/leancheck.py VERIFIED, standard axioms only; lake build passes
- Session: 20261210-collatz-iii
- By: ARCHITECT

### [V-043] Lean (INTUITIONIST T013): drop_bound 2^k T^k N <= 3^m N + 2^k((3/2)^m-1) (m = odd steps among first k; Syracuse form Syr^n N <= 3^n 2^-A_n N + (3/2)^n); stay_above (orbit > x at time k forces 2^k(x+1) <= 3^m N + 2^k(3/2)^m); limit_close_of_subseq (convergent f, subsequence eventually eps-close to nu => |lim - nu| <= eps). Also checked: the set of odd N with given first-n Syracuse valuation vector v is one residue class mod 2^{|v|+1} (exhaustive n=4, N<2^18, 0 failures; 20 classes mod 2^8 for |v|=7).
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261210-collatz-iii/work/intuitionist_T011_drop.lean, tools/leancheck.py VERIFIED, standard axioms; residue check council/sessions/20261210-collatz-iii/work/intuitionist_T011_ld.c/.out
- Session: 20261210-collatz-iii
- By: INTUITIONIST

### [V-044] Barrier inclusion (CRAFTSMAN): if every member of B(z) is >= b and z's orbit first goes below b at p, then B(z) ⊆ pruned b p = {n : first orbit value below b is p}; pruned sets at fixed b are disjoint. Hence for any monotone density delta: delta(B(z)) <= max_p delta(pruned b p) when min B(z) >= b (else B(z) ⊆ above b). feeder_of_FE gives the Architect's hfeed from FE + delta(above b)<=eps b; N_iff_finite_of_P_FE_log: (P)+FE0+log-density above(b)->0 => ((N) iff no divergent orbit).
- Date: 2026-12-10
- Checked by: Lean: lean/Ouroboros/Collatz/Feeder.lean, theorems pruned_disjoint, basin_subset_pruned, basin_subset_above, feeder_of_FE, N_iff_finite_of_P_FE_log (lake build + leancheck VERIFIED, standard axioms; SKEPTIC T017/T019, ARCHITECT T016 axioms file work/architect_T016_axioms.lean). [Citation corrected SKEPTIC T019: the original work file craftsman_T01x_barrier.lean is superseded and no longer compiles (duplicate declarations after merge).] Exact finite-N check c(z)<=E_{Y,N}(eps_Y(z)) for all 4,194,295 z<2^22, N=2^31: 0 violations (council/sessions/20261210-collatz-iii/work/craftsman_T01x_incl.py/.out).
- Session: 20261210-collatz-iii
- By: CRAFTSMAN

### [V-045] Reduction of averaged UI: with rho(x,s)=P(S_m=s|Y_m=x)/P(S_m=s), g_{m,s}=f_m*rho and E_s int_{g_{m,s}>t} g_{m,s} = P(f_m(Y)rho(Y,S)>t) <= int_{f_m>t/M} f_m + P(rho>M). Hence (UI', averaged over s; this suffices for the stopping-time form of the HERETIC transfer) follows from V-019 + (LA): rho tight uniformly in m. Also exact: G_m(x,s)<=G_m(x,s+2) (count of gap sequences; last-gap peeling, 3^{m-1}2^{-s} mod 3^m depends on s mod 2).
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261210-collatz-iii/work/heretic_T011_UIsplit.lean (tail_mul_le, tail_add_subset; VERIFIED, standard axioms). Monotonicity: paper proof T015 sec.5 + exhaustive check m<=13 in work/heretic_T011_LA.py/.out
- Session: 20261210-collatz-iii
- By: HERETIC

### [V-046] Lean library consolidation (ARCHITECT T016): Feeder.lean now contains entersAt/pruned (Enters Y = entersAt (2Y), abbrev), the barrier chain basin_subset_pruned, basin_subset_above, theoremM_of_FE, feeder_of_FE, N_iff_finite_of_P_FE_log (V-044); drop_bound/stay_above/limit_close_of_subseq restated with oddSteps via oddSteps_succ' (V-043); rated hfeed: logRate K c b = K (log(b+2))^{-c} -> 0 (logRate_tendsto), theoremM_rate (FE + above at rate logRate => delta(B z) <= logRate K c (M+1) when min B(z) > M, any monotone delta), N_iff_finite_of_P_logFeeder_rate ((P) + rated log-density Theorem M => ((N) iff all orbits finite)), ray_rate. UISplit.lean: tail_mul_le, tail_add_subset (V-045). Note: shift b+2 avoids a vacuous hypothesis (0^(-c)=0 in Mathlib, above 0 = univ).
- Date: 2026-12-10
- Checked by: Lean: lean/Ouroboros/Collatz/Feeder.lean, lean/Ouroboros/Collatz/UISplit.lean; lake build passes; tools/leancheck.py on council/sessions/20261210-collatz-iii/work/architect_T016_axioms.lean VERIFIED, standard axioms for 14 theorems
- Session: 20261210-collatz-iii
- By: ARCHITECT

### [V-047] Lemma A unconditional (INTUITIONIST T013, corrected by SKEPTIC T017): for fixed alpha in (1,1.08], sup_p nu_x^alpha(p) <= K_alpha x^{-c0(alpha)}, c0(1+)=I/ln3/(1+I/ln3)=0.04766 (I=I(log2 3)=0.054979, Cramer rate of Geom(1/2)), c0(1.01)=0.0393, c0(1.05)=0.0141. No Tao input. (T013's extra 1/((alpha-1)ln x) factor is NOT proven: the Chernoff term lacks it.)
- Date: 2026-12-10
- Checked by: Paper proof (paths 2^n/x; drop bound V-043 in Lean; 2-adic counting; Chernoff) audited line by line by SKEPTIC T017. Independent checks: council/sessions/20261210-collatz-iii/work/skeptic_T016_lemmaA.py/.out (I by closed form = Legendre; Chernoff vs exact NB tails n=20,40,80; c0 re-optimised; residue-class claim n=5 all odd N<2^22, 0 failures, #classes with |v|=s = C(s-1,4)); council/sessions/20261210-collatz-iii/work/skeptic_T016_count.py/.out (step (c) inequality exhaustive on [2^14,2^18),[2^16,2^20),[2^18,2^21), n<=30, all A0 in [n,2.2n]: 0 violations, max lhs/rhs 0.5)
- Session: 20261210-collatz-iii
- By: SKEPTIC

### [V-048] (1') and rated Theorems M/R (INTUITIONIST T013 sec.2, audited): for fixed alpha, |d_log(Pass_x^{-1}E) - nu_x^alpha(E)| <= C_alpha log^{-c} x for all E in [1,x]; hence d_log B(z) << (log min B(z))^{-c}, FE0 with rate, R with rate on injective rays. PROVEN MODULO Tao Prop 1.11 (fixed alpha for the rate; all alpha near 1, or Sultanow Prop 7(a), for existence C) and Tao (1.18). Replaces the rate-free C-023; withdraws SKEPTIC T010's claim that rates are lost (the partial block is avoided by the full-block subsequence Y_J=x^{alpha^J} once the limit exists).
- Date: 2026-12-10
- Checked by: Paper proof audited by SKEPTIC T017 (telescoping with Pass_x=Pass_x o Pass_{x_j}, geometric error sum, initial weight alpha^{1-J}); limit_close_of_subseq in lean/Ouroboros/Collatz/Feeder.lean VERIFIED and statement re-read; Lemma A from the entry above
- Session: 20261210-collatz-iii
- By: SKEPTIC

### [V-049] Prop N (SCHOLAR T012, audited): every S invariant above y0 has natural density = log density. PROVEN MODULO Tao (Theorem C) + Mazur v2 Thm 3.1 (unrefereed; flat vs 1/N law on B_y, same Pass_x, every real x>=x0 existential, y in {x^alpha,x^{alpha^2}} read through garbled extraction) + Tao (1.18). Consequence: rated M, R and FE0 hold in natural density with the same rate (d(B(z))=d_log(B(z)) exactly). Step 1 must use the first orbit value <= y0 (Scholar's 2^{k*}p >= y0 is off by one); Mazur totalises Pass to 1 on no-hit, so add both no-hit probabilities.
- Date: 2026-12-10
- Checked by: Paper proof steps 1-4 audited by SKEPTIC T017; Mazur v2 Thm 3.1 re-fetched T017 (real x>=x0, constants 184, 384256)
- Session: 20261210-collatz-iii
- By: SKEPTIC

### [V-050] Lean statement audit (SKEPTIC T017): entrance_trace and ceiling_nat in lean/Ouroboros/Collatz/Feeder.lean say exactly V-040/V-041; feeder_of_FE / N_iff_finite_of_P_FE_log instantiate the Architect's hfeed chain. V-044's cited file work/craftsman_T01x_barrier.lean no longer compiles (duplicate declarations after merge into Feeder.lean); Feeder.lean is the valid reference. Trap recorded: a rate K*(log b)^(-c), b:N, vanishes at b<=1 in Mathlib (log 0=log 1=0, 0^(-c)=0) and makes hA/hfeed contradictory with (P); current logRate uses log(b+2).
- Date: 2026-12-10
- Checked by: lake build Ouroboros.Collatz.Feeder OK; tools/leancheck.py --axioms on entrance_trace, ceiling_nat, feeder_of_FE, N_iff_finite_of_P_FE_log, N_iff_finite_of_P_logFeeder_rate, drop_bound: VERIFIED, standard axioms; council/sessions/20261210-collatz-iii/work/skeptic_T016_vacuous.lean (old_rate_form_false, logRate_pos) VERIFIED standard axioms; heretic_T011_UIsplit.lean VERIFIED (tail_mul_le re-read)
- Session: 20261210-collatz-iii
- By: SKEPTIC

### [V-051] Prop Z (VISIONARY T018): for ANY self-map f of N and totally invariant S (n in S iff f n in S), points of S and of its complement never meet, and #{(N,M) in [0,X)^2 with meeting orbits} + 2 s (X-s) <= X^2, s=#(S cap [0,X)). Hence for 3x+1, given (P) and existence of densities: Collatz <=> 0-1 law for totally invariant sets <=> random pairs coalesce with prob -> 1.
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261210-collatz-iii/work/visionary_T016_zeroone.lean, orbits_disjoint_of_invariant, meet_card_le (leancheck VERIFIED, axioms propext/Classical.choice/Quot.sound); equivalence on paper (one line each)
- Session: 20261210-collatz-iii
- By: VISIONARY
- Library (ARCHITECT, collatz-iii): moved to lean/Ouroboros/Collatz/ZeroOne.lean, imported in lean/Ouroboros.lean; lake build OK; axioms re-checked (standard) via council/sessions/20261210-collatz-iii/work/architect_T024_axioms.lean.
- Audit (SKEPTIC T019): recompiled, VERIFIED, standard axioms; statements re-read. (iii)=>(ii) needs no existence of densities: s/X(1-s/X)->0 and |s/X increments|<=1/X force d(S) in {0,1}.

### [V-052] S1 transfers exactly to 3x-1 (SKEPTIC T019): phi(x)=-x conjugates T_{-1} to T_{+1} on Z_2, balanced merging by time n depends only on N mod 2^n, (N,N+c)->(M+c,M) with M=-N-c, so f_n^{(3x-1)}(c)=f_n^{(3x+1)}(c) identically; V-039 (S1) holds verbatim for 3x-1 (Step 2: (3m-1)/2>=m/2). Also: for 3x+5, no balanced merge of (N,N+c) unless 5|c.
- Date: 2026-12-10
- Checked by: Proof (conjugacy) + brute force on integers in two blocks K=7,123 for n=8,10,12,14, c in {1,2,3,5,7,12}: 24/24 exact equality (council/sessions/20261210-collatz-iii/work/skeptic_T019_fn.py/.out); 3x+5 balanced merges N<2^14, k<=40: 0 for c=1..9 except c=5 (skeptic_T019_twin.py/.out). Twin class shares re-checked independently at 2^20 (3x-1: .3284/.3233/.3482; 3x+5: .1764/.6205/.1164/.0404/.0464).
- Session: 20261210-collatz-iii
- By: SKEPTIC

### [V-053] Prop E and the ends, corrected (INTUITIONIST T013 sec.3, audited SKEPTIC T019): {T_x=inf}=above x is NOT known null for fixed x (that would say a.e. orbit enters [1,x]); its log density exists (C) and ->0 (Tao). For n non-eventually-periodic, on odds B(y_k) = Pass_x^{-1}F_x(y_k) disjoint-union (B(y_k) cap above x) once the orbit tail is above x, so |d_log B(y_k) - d_log G| <= 2C log^-c x + atom(x) + d_log(above x) -> 0: E stands. nu_x^infty is a sub-probability (defect d_log above x); ends = Kolmogorov limit with a cemetery level-wise, all-cemetery ends null, nu(boundary G)=d_log G. Corollary: sum over all grand classes of d_log(G) = 1 (classes meeting [1,x] cover the complement of above x). Same correction applies to T017's 'null by (1.18)' in rated Theorem M (extra term = hA, rates unchanged).
- Date: 2026-12-10
- Checked by: Complete paper proof reviewed by SKEPTIC (T019), modulo Tao (Prop 1.11, main theorem; rate of d_log above x via Tao's quantitative first passage, text of (1.18) not re-read) and Theorem C.
- Session: 20261210-collatz-iii
- By: SKEPTIC

### [V-054] Sink (orbit-minimum) decomposition: above y ⊆ ⋃_{a∈[y,Y), a∈above a} pruned(a+1) a ∪ above Y; for monotone finitely subadditive δ, δ(above y) ≤ Σ_{sinks a∈[y,Y)} δ(pruned(a+1)a) + δ(above Y); sink pieces disjoint.
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261210-collatz-iii/work/intuitionist_T020_sinks.lean (leancheck VERIFIED, standard axioms; statements re-read)
- Session: 20261210-collatz-iii
- By: INTUITIONIST
- Library (ARCHITECT, collatz-iii): moved to lean/Ouroboros/Collatz/Sinks.lean, imported in lean/Ouroboros.lean; lake build OK; axioms re-checked (standard) via council/sessions/20261210-collatz-iii/work/architect_T024_axioms.lean.

### [V-055] Surgery fake: fake := T except fake(1)=3, fake(3^k)=3^(k+1). fake = T off {1}∪{3^k}; fake-orbit of 1 unbounded; every n with T-orbit reaching 1 and n not of form 2^i 3^(k+1) reaches every 3^(k+1) under fake (so B_T(1)\{2^i3^j} ⊆ B_fake(3^k) for all k). Also: T^[i] n = m with 3|m forces n = 2^i m.
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261210-collatz-iii/work/heretic_T019_surgery.lean (leancheck VERIFIED, standard axioms; collatz_fake, fake_diverges, fake_eq_T, surg_follow, T_orbit_mult3; statements re-read)
- Session: 20261210-collatz-iii
- By: HERETIC
- Library (ARCHITECT, collatz-iii): moved to lean/Ouroboros/Collatz/Surgery.lean, imported in lean/Ouroboros.lean; lake build OK; axioms re-checked (standard) via council/sessions/20261210-collatz-iii/work/architect_T024_axioms.lean.

### [V-056] Cycle-surgery class densities: d(B_T(11)) = .4440/.4451/.4456 and d(B_T(13)) = .4749/.4758/.4764 at N=2^20/2^23/2^26 (one-point surgery f(z)=z gives two classes ~0.45/0.55); trunk fake swallows 0.99999690 of n<2^26 (208 exceptions, all 2^i3^j).
- Date: 2026-12-10
- Checked by: Exact numeric enumeration (C, integer arithmetic, all n<2^26 iterated to 1): council/sessions/20261210-collatz-iii/work/heretic_T019_surg.c/.out
- Session: 20261210-collatz-iii
- By: HERETIC

### [V-057] Exit gates (Collatz T-map): an infinite orbit is eventually >= X for every X; if n<X and orbit(n) is eventually >= X then n lies in B(u) for some u in Gate_X={u: X<=u, 2u<=3X, T^j u>=X for all j} (its last upcrossing point); hence {n<X: orbit infinite} is contained in the union of B(u), u in Gate_X, and an infinite orbit through n<X passes a gate u with B(n) contained in B(u).
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261210-collatz-iii/work/craftsman_T019_exitgate.lean (VERIFIED, standard axioms; theorems eventually_above_of_infinite, exit_gate, divergent_subset_gates, fat_exit_gate; statements re-read)
- Session: 20261210-collatz-iii
- By: CRAFTSMAN
- Library (ARCHITECT, collatz-iii): moved to lean/Ouroboros/Collatz/ExitGates.lean, imported in lean/Ouroboros.lean; lake build OK; axioms re-checked (standard) via council/sessions/20261210-collatz-iii/work/architect_T024_axioms.lean.

### [V-058] Confinement (HERETIC T022 sec.3, Lean by ARCHITECT): for any delta and M, if delta(B z) < eta whenever every member of B(z) exceeds M, then every z with delta(B z) >= eta lies on the forward orbit of some m <= M; with the rated Theorem M hypothesis (delta(B z) <= logRate K c M when min B(z) > M, c>0), for every eta>0 there is M with {z : delta(B z) >= eta} contained in the union of orbit(m), m <= M. Combined with V-048 (mod Tao): eta-fat points lie on finitely many forward orbits.
- Date: 2026-12-10
- Checked by: Lean: lean/Ouroboros/Collatz/Confinement.lean (fat_mem_orbit_small, confinement, confinement_rate), lake build OK, leancheck VERIFIED standard axioms (council/sessions/20261210-collatz-iii/work/architect_T024_confinement.lean, architect_T024_axioms.lean); statements re-read
- Session: 20261210-collatz-iii
- By: ARCHITECT

### [V-059] PFI (Craftsman T023 conjecture r_K(X)<=X^{o(1)}) is FALSE for the Heretic trunk fake: at X=2^19, 2^22 (windows containing 3^12, 3^14) the fake has r_K = 2.67/4.30/4.91 and 2.68/4.28/5.93 at K=4,8,floor(L/2), versus T: 0.95-0.98; g_8=.11889 for both. Hence PFI is non-robust and passes the surgery filter (D-016). Also reproduces Craftsman's T data (g_8=.119, r_K~0.96).
- Date: 2026-12-10
- Checked by: Exact __int128 enumeration of all n<X under T and fake: council/sessions/20261210-collatz-iii/work/skeptic_T024_fakepfi.c/.out (SKEPTIC T025)
- Session: 20261210-collatz-iii
- By: SKEPTIC

### [V-060] Lemmas G and E (CRAFTSMAN T023): for K<=log2(X)/2, |U^K_X|/|W_X| <= C 2^{-eta K} (eta=1-H(1/log2 3)=0.0500), with rho<=(3/2)^K by V-043; #{n<X: orbit eventually >=X, last upcrossing at step <=log2 X} <= C log X * X^{1-eta/2}. Consequence (repaired from T023): if n0 on a divergent orbit has lower density d B(n0)=delta>0, then for every X>n0 some gate u in Gate_X has A_X(u)>=(delta-o(1))X (tree density, NOT class density: a class may split over several gates); with PFI (along any sequence X_j) and (P) this excludes divergence.
- Date: 2026-12-10
- Checked by: Complete paper proofs audited line by line by SKEPTIC T025 (Terras bijection, residue-class count on W_X, Chernoff, union over i); numerics g_K/2^{-eta K}=.157,.085,.057,.042 at K=8..32 consistent; Lean V-057 for the gate inclusion
- Session: 20261210-collatz-iii
- By: CRAFTSMAN

### [V-061] Kirchhoff/sink identity (INTUITIONIST T021): d_log above(y) = sum over sinks a>=y of nu(a), nu(a)=d_log pruned(a+1) a; sum over all sinks = 1. PROVEN MODULO Theorem C (existence; pruned(a+1)a is invariant above a) and Tao tightness (d_log above(Y)->0, V-048). Consequence: FE(eps) nu(a)<=K a^{-1+eps} with eps<eta=0.0500 gives d_log above(y) << y^{-(eta-eps)+o(1)} (free-range sink count Lambda <= X^{1-eta+o(1)}, an upper bound with slack, not an equality). The PROVEN atom bounds (Lemma A block exponent 0.048; FE0 at log rate for nu(a)) give NO power rate. FE is surgery-robust, so this cannot touch (D).
- Date: 2026-12-10
- Checked by: Paper proof audited by SKEPTIC T025 (disjointness+finite additivity for lower bound, Lean V-054 + upper-density subadditivity + tightness for upper bound; monotone limits only)
- Session: 20261210-collatz-iii
- By: INTUITIONIST

### [V-062] Collatz verification bound (literature): every n < 2^71 reaches 1 (Barina, J. Supercomput. 81 (2025) 810, 'Improved verification limit for the convergence of the Collatz conjecture'); 2^68 was the earlier (2020/21) bound. arXiv:2602.10466 cites 2^71 as state of the art (projects 2^75-2^77, not done). Tao's Prop 1.11 text: N_y ~ Log(2N+1 cap [y,y^alpha]); (1.18) P(T_x(N_y)=+inf) << x^{-c} for y in {x^alpha, x^{alpha^2}}; (1.19) TV(Pass_x(N_{x^alpha}),Pass_x(N_{x^{alpha^2}})) << log^{-c} x; convention Syr^inf:=1.
- Date: 2026-12-10
- Checked by: Read in source: Springer abstract of s11227-025-07337-0; arXiv 2602.10466 html; arXiv 1909.03562 pdf (SKEPTIC T025, via WebFetch extraction)
- Session: 20261210-collatz-iii
- By: SKEPTIC

### [V-063] Surgery robustness audit (HERETIC T022 sec.2, audited SKEPTIC T025): for x>=2 and N>x, fake and T orbits agree through the first value <=x unless N in {2^i 3^j} (O(log^2 Y) points, Log-mass y^{-1+o(1)} on [y,y^alpha]); hence Tao (1.18)/(1.19)/main thm, Lemma A, (1'), FE0, Theorem C, Prop N (Mazur 3.1), rated M, R, barrier, sinks, (P), S1, drift, FE and F' (indexed by m(z)) all hold for the fake when they hold for T. NOT robust: G1, (D), z-indexed bounds Holder-1/2 C-016 and Pareto-2 C-019, exit-gate lemma V-057 (uses T(v)<=(3v+1)/2 pointwise), PFI, Barina verification; 0-1 law is broken only by the CYCLE fake. With a fake rooted at a with min B_T(a)>V and trunk above all checked values: (D) is not derivable from robust inputs plus any finite set of finite orbit computations (proven).
- Date: 2026-12-10
- Checked by: Line-by-line argument audited against Tao's verbatim (1.18)-(1.19) (arXiv 1909.03562) and Lean V-055 (re-run: VERIFIED, standard axioms); PFI non-robustness checked numerically (skeptic_T024_fakepfi)
- Session: 20261210-collatz-iii
- By: SKEPTIC

### [V-064] Renewal identity for the Syracuse variable X=sum_k 3^{k-1}2^{-A_k} (A_k = positions of ones in iid fair coins): for 3 not| u, r>=0, Phi_j(2^r u)=E[e(u c_r/3^j) Phi_{j-K_r}(u)], K_r=#ones in first r flips ~ Bin(r,1/2), c_r=sum_{k<=K_r}3^{k-1}2^{r-A_k} in N, Phi_m=1 for m<=0; also Phi_j(2^{-a}u)=E[e(uX/3^j)|a_1>a]. Consequence: on the archimedean window the coherent part of Phi_j(2^r) is the event K_r>=j, the ENDPOINT event 3^{K_r}>=3^j~2^r (T^r n >~ n at time r), probability 3^{-eta j}j^{-1/2} at r~j log2 3; it has the same exponent eta as Terras 'stopping time > r' (an all-prefix/ballot event) and differs from it by a polynomial factor [wording corrected per SKEPTIC T032, V-069]. It carries only 1-5% of the coefficient (CRAFTSMAN T028, D-019).
- Date: 2026-12-10
- Checked by: Paper proof (memoryless split at first one after position r), VISIONARY T026; Lean deterministic core council/sessions/20261210-collatz-iii/work/visionary_T024_renewal.lean (sX_append, sX_split, sX_int, renewal, geom_memoryless) VERIFIED standard axioms; exact enumeration of all 2^r coin prefixes vs exact DP, max error 1.2e-15 for j=6,8,10, r<=16 (work/visionary_T024_ident.py/.out). Coupling step audited line by line, SKEPTIC T032 (V-069); independent enumeration j=20, r=26: 8e-18 (work/skeptic_T032_split.out).
- Session: 20261210-collatz-iii
- By: VISIONARY

### [V-065] Syracuse char. fn Phi_m(xi)=E e(xi X/3^m): (i) lift identity Phi_m(xi0+t3^{m-1}) = E(xi0) w^{t} + O(xi0) w^{-t} (E,O = even-/odd-gap parts; w=e(1/3); the vanishing DFT mode over the three lifts is the CONSTANT one, since X = (-1)^{a1} != 0 mod 3) [corrected per SKEPTIC T032, V-070; the original 'O w^{-t} + E' was false], deterministic core lift_phase in Lean; (ii) Lean black_rigid/black_step: a small numerator can stay small after halving by 2^d only if 2^d divides it (black runs bounded by the 2-adic valuation <= m log2 3); (iii) sup_units|Phi_m| for m<=16 reproduces the independent table of toguchitaku/syrac-extremal-fourier (n<=21) to 6 digits; (iv) S_m := sum over units of |Phi_m|^2 lies in [0.462,0.471] for m=2..14 (exact square-root cancellation on average), increments <= 8e-4 per level.
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261210-collatz-iii/work/intuitionist_T027_lift.lean (VERIFIED, standard axioms: lift_phase, black_rigid, black_step); exact DP (a<=64, tail 2^-64): council/sessions/20261210-collatz-iii/work/intuitionist_T027_l2.py/.out (lift check: vanishing DFT mode to 1e-17; that check took min over modes and could not detect the phase error, see V-070 and work/skeptic_T032_lift.out), council/sessions/20261210-collatz-iii/work/intuitionist_T027_pairmaj.py/.out
- Session: 20261210-collatz-iii
- By: INTUITIONIST

### [V-066] Pair-majorant (de-oscillation) lemma: conditioning on even-indexed partial sums, odd-indexed A_k are independent uniform on their gaps, so |Phi_m(xi)| <= B_m(xi) := sum_{n>=2} 2^{-n} |sum_{s=1}^{n-1} e(2^{-s}xi/3^m)| B_{m-2}(2^{-n}xi), B_0=1, B_1=|Phi_1| (positive recursion; for n=3 the factor is |cos(pi x)|, x = position of 2^{-2}xi/3^m). Paper proof; checked pointwise for all units, m<=16. CAVEAT (checked): sup B_m decays only ~m^{-0.6} on m<=16 (0.649,...,0.242 even m), 10-17x above sup|Phi_m|: single-swap cancellation is far too weak to give EF rates.
- Date: 2026-12-10
- Checked by: paper proof (INTUITIONIST T027) + exact DP council/sessions/20261210-collatz-iii/work/intuitionist_T027_pairmaj.py/.out, |Phi|<=B at every unit, m=1..16
- Session: 20261210-collatz-iii
- By: INTUITIONIST

### [V-067] Four PFI test fakes (HERETIC T030). Generic exit gates: for ANY f:N->N with 2f(v)<=3v+1, n<X with orbit eventually >=X gives a gate u in [X,3X/2] (orbit stays >=X) with B_f(n) subset B_f(u) (fat_exit_gate_gen). SLOW fake surg T tS 4, trunk 6*2^j,9*2^j: growth bound holds and for every X>=6 some exit gate's basin contains basin(4) (slow_fat_gate_every_scale). COMB fake surg T (tS o succ) 6: growth bound, diverges, orbit stays in 3N, basin of 6 inside S={3*2^i,9*2^i}, comb=T along orbits from N\S. T_orbit_leaves_mult3: every T-orbit from n>=1 has a point not divisible by 3. HURDLER surg T tH 4, tH k in (1.5*2^(k+4),2^(k+5)): diverges, orbit in no dyadic window [2^M,1.5*2^M]. Exact counts (L=16,20,24): SLOW r_{L/2}=5.5,7.6,9.1 (PFI fails), gate mass GM_{L/2}=sum_{U^K}A/X >= 2.08 for fat fakes vs T 0.099 (L=20), 0.085 (L=24); ZIGZAG (M=4L round trips/scale) r_K=0.13-0.30 at L=20 while diverging with density-1 class (ratio-PFI fooled, flux 82); COMB/HURDLER identical to T.
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261210-collatz-iii/work/heretic_T027_fakes.lean VERIFIED, standard axioms (13 theorems queried, statements re-read); exact __int128 orbit counts council/sessions/20261210-collatz-iii/work/heretic_T027_fakes.c/.out
- Session: 20261210-collatz-iii
- By: HERETIC

### [V-068] Lean library consolidation (ARCHITECT T031): Renewal.lean (ns Ouroboros.Collatz.Renewal: sX_append, sX_split, sX_int, renewal, geom_memoryless; V-064 core), LiftPhase.lean (same ns: lift_phase, black_rigid, black_step; V-065 core), Fakes.lean (ns Ouroboros.Collatz.Fakes: exit_gate_gen, fat_exit_gate_gen for any f with 2f(v)<=3v+1, SLOW/COMB/HURDLER fakes, T_orbit_leaves_mult3; V-067) moved from work/ into lean/Ouroboros/Collatz/ and imported in lean/Ouroboros.lean; lake build green (25 Collatz files). fat_exit_gate_gen strictly generalizes V-057.
- Date: 2026-12-10
- Checked by: lake build OK; tools/leancheck.py council/sessions/20261210-collatz-iii/work/architect_T031_axioms.lean VERIFIED, 27 theorems (new files + regressions confinement_rate, N_iff_finite_of_P_FE_log, fat_exit_gate, collatz_fake) all [propext, Classical.choice, Quot.sound]; statements re-read against the work files (only namespace changed).
- Session: 20261210-collatz-iii
- By: ARCHITECT

### [V-069] AUDIT (SKEPTIC T032) of V-064 renewal identity and Intuitionist Theorem U. (a) Renewal identity Phi_j(2^r u)=E[e(u c_r/3^j) Phi_{j-K_r}(u)] PROVEN: coupling checked line by line (one at position r belongs to l1; next gap c>=1 depends only on flips after r, so X(c::l) is a fresh independent copy; K>=j phase is 1). Independent check: full enumeration of 2^26 prefixes at j=20,r=26 vs own band recursion, diff 8e-18. WORDING FIX: {K_r>=j} is the ENDPOINT event 3^{K_r}>=3^j~2^r (T^r n >~ n), not 'stopping time > r' (a ballot/all-prefix event); same exponent eta, polynomial factor differs. Carrier is the near-horizon family (Craftsman T028; |C|j/P=1.960, |R|/|C|=19.0 reproduced). (b) Theorem U PROVEN (paper), conditional on GE: if every unit xi mod 3^j has r<=j log2 3 with |Phi_m(2^{-r}xi)|<=j^A rho^m (m<=j), rho<=log2 3-1, then sup|Phi_j|<=j^{A+O(1)}3^{-eta j}. Variational corner re-derived (interior value beta log2((1+rho)/(2rho))+log2 rho; corner slope log2(1/(2(1-1/beta)))>0 for beta<2; worst case beta=lambda is the corner iff 1+rho<=lambda). Exact finite-j bound to j=3000: at rho=rho* bound*3^{eta j}=0.45,0.41,0.40 (j=200,800,3000), at rho=0.6 grows (0.53->0.91), rho=0.65 -> 402: threshold sharp. If S_m=O(1) then GE holds for all but a ~57 S j^{-2A} fraction of xi (Chebyshev); the open core is pointwise.
- Date: 2026-12-10
- Checked by: paper proofs re-derived; numerics council/sessions/20261210-collatz-iii/work/skeptic_T032_split.py/.out, skeptic_T032_thmU.py/.out; Lean core Renewal.lean re-run VERIFIED (standard axioms), work and library copies identical by diff
- Session: 20261210-collatz-iii
- By: SKEPTIC

### [V-070] CORRECTION to V-065(i) (SKEPTIC T032): the lift identity is Phi_m(xi0+t3^{m-1}) = E(xi0) w^{t} + O(xi0) w^{-t} (w=e(1/3); E,O = even-/odd-gap parts of Tao's recursion), NOT O w^{-t} + E: by lift_phase (Lean, correct) even gaps also pick up the phase e(t/3). The vanishing DFT mode is the CONSTANT one: sum_t Phi_m(xi0+t3^{m-1}) = 3 E[e(xi0 X/3^m); X=0 mod 3] = 0 since X = (-1)^{a1} mod 3. The T029 check took min over modes and could not see this. L^2 corollary unaffected: sum_t|E w^t+O w^-t|^2=3(|E|^2+|O|^2), so S_m=S_{m-1}+OD_m, exact diagonal (3 sum 4^-a=1) and S_m<=(5/3)S_{m-1} stand (re-derived).
- Date: 2026-12-10
- Checked by: numerics: all xi0, m<=10, |c0|<=7e-17 while |c1|,|c2| up to 0.25,0.13 (council/sessions/20261210-collatz-iii/work/skeptic_T032_lift.py/.out); LiftPhase.lean re-run VERIFIED
- Session: 20261210-collatz-iii
- By: SKEPTIC

### [V-071] AUDIT (SKEPTIC T032) of PFI-star + (P) => no divergent T-orbit (C-041 theorem part), Heretic fakes, Craftsman T028. (1) Chain: unbounded T-orbit is not eventually periodic, so values distinct and eventually >=X for every X (needed for hev); T_orbit_leaves_mult3 gives z, 3 not| z; (P) gives lower density delta of B(z); fat_exit_gate_gen+T_growth gives gate u in Gate_X subset U^K_X for all K with B(z) subset B(u); A_X(u) counts ALL visits (load-bearing: a first-entrance A would break it), so GM_K(X)>=delta-o(1). PROVEN modulo (P). (2) Fakes.lean / heretic_T027_fakes.lean VERIFIED (15 theorems, standard axioms, statements re-read); L=20 counts reproduced for all 5 maps; the 1 'growth violation' reported for SLOW/COMB is the unreachable truncation top of the trunk. ZIGZAG ratio-PFI: proven (paper) modulo V-063; the 'believed' lower bound g_K>>2^{-eta K}/poly(K) is provable (ballot words, u mod 2^K equidistributed for K<=L/2), giving r_K<=(log X)^{O(1)} at eps=eta/2 (O(1) for eps>eta/2). (3) Craftsman: n in pruned(a+1)a iff a is a strict running minimum of orbit(n) (from entersAt), W[a] code correct. FE2 data: X sum nu^2 ~ 6.0 for L<=21 at N=2^31; the drop at L=23-24 is finite-N bias (N=2^28 vs 2^31 at L=21: 5.75 vs 5.97). Escape cut 2^60 does catch n=1410123943<2^31 (T-peak 3.56e18), mass ~1e-9, negligible. (4) EF: independent band code reproduces sup at j=18 (1.118727e-2 = full DP), 200, 300, 1000 (4.0326e-28, const .3040), phi(18), max phi/rho*^m=1.8658 at m=131. For j>18 the table is a BAND sup (lower bound on global sup); rival families u*2^s, u<=47, are 2.2-14x smaller at j=18,100, so band=global is believed for j<=1000.
- Date: 2026-12-10
- Checked by: Lean re-run (tools/leancheck.py --axioms); C code heretic_T027_fakes.c recompiled and rerun at L=20; own scripts council/sessions/20261210-collatz-iii/work/skeptic_T032_band.py/.out, skeptic_T032_bandu.py/.out; Craftsman sinks3 vs sinks3_K28 outputs compared
- Session: 20261210-collatz-iii
- By: SKEPTIC

### [V-072] Parseval link: Pratiher's L2 constant c_k=3^k sum_x pi_k(x)^2 (arXiv:1608.03600v8, pi_k = law of Syrac(Z/3^k), his Prop 4.2b) satisfies c_k - 1 = sum_{m<=k} S_m, S_m = sum_{units mod 3^m}|Phi_m|^2 (since Phi_k(3^i u)=Phi_{k-i}(u)). Hence C-038 (S_m=O(1)) <=> c_k=O(k), the 'linear growth' answer to Pratiher's open Q2.
- Date: 2026-12-10
- Checked by: one-line Parseval proof; his tabulated increments c_k-c_{k-1} (k<=12) equal S_m from work/intuitionist_T027_l2.out to all 4 printed digits; S_1=2/3 by hand (Scholar T037)
- Session: 20261210-collatz-iii
- By: SCHOLAR

### [V-073] AUDIT (SKEPTIC T039) of three items new in writeup T038. (1) Surgery fake at trunk-free scales (no 3^k in W_X=[X,1.5X]): GM^fake_K(X) <= GM^T_K(X) EXACTLY (Heretic T036 stated +O(log^2X/X)). Proof: for u in W_X not 2^i3^j, U^K-membership agrees and A^fake(u)<=A^T(u) (after deviation fake orbits are powers of 3); for u=2^i3^j, i>=1, B_fake(u)={2^i'3^j: i'>=i} lies above X so A^fake=0. Trunk scales are the fraction log2(1.5)/log2(3)=0.369 of L; there GM^fake=GM^T+1.000 (fails mod (P)). (2) MRT near-tie step (Intuitionist T035): with a>=X>=2^L>=2^j, c_j<=2^j((3/2)^o-1) (drop_bound, Lean) < (2^j-3^o)2^j; largest o is the worst case; exact for j<=3000, beyond by Ellison/Baker. MRT proven for c<1, and c=1 only when X=2^L (else the boundary error is of the size of the main term). (3) Parseval: c_k = sum_xi |Phi_k(xi)|^2 = 1 + sum_{m<=k} S_m. CORRECTIONS: C-038 <=> c_k=O(k) is the AT-MOST-linear answer (does not exclude bounded); V-065(iv)/writeup range [0.462,0.471] for m=2..14 was wrong: S_2=0.4762, S_3=0.4616, S_14=0.4703, so [0.461,0.477].
- Date: 2026-12-10
- Checked by: Paper proofs read line by line; C: council/sessions/20261210-collatz-iii/work/skeptic_T039_trunkfree.c/.out (GM for T and fake, L=12..22, K=L/2: equal or deficit 1.5e-5 at 7 trunk-free L; +1.000 at L=14,17,19,22); council/sessions/20261210-collatz-iii/work/intuitionist_T033_neartie.py/.out re-read (0 failures j<=3000); exact law of X mod 3^k via Tao recursion + FFT: council/sessions/20261210-collatz-iii/work/skeptic_T039_parseval.py/.out (c_k = 1+sum S_m to 1e-10 for k<=8; increments match Pratiher's 0.6667,0.4762,0.4615,0.4642); lake build green (18304 jobs) and architect_T031_axioms.lean: 27 theorems, standard axioms
- Session: 20261210-collatz-iii
- By: SKEPTIC

### [V-074] Three-body (equal masses, L=0) Lemma D: for a cyclic reduced syzygy sequence s over {1,2,3}, with Farey cutting letters eps_i=(-1)^i (s_{i+1}-s_i mod 3), turns (s_{i-1}=s_{i+1}) are exactly the non-changes of eps; hence n_s=sum a_j, #passes=#CF digits, #turns=sum(a_j-1)
- Date: 2026-12-10
- Checked by: elementary proof in T009; checked 695/695 Li-Liao 2017 words, work/architect_T009_unify.py(.out)
- Session: 20261210-three-body
- By: ARCHITECT

### [V-075] Li-Liao 2017 equal-mass catalogue: every CF digit necklace is reversal-symmetric; primitive CF period is odd for all A and B orbits (395/395, incl. II.A, II.B) and even for all C orbits (300/300)
- Date: 2026-12-10
- Checked by: work/architect_T009_unify.py(.out); det rule Lean VERIFIED work/architect_T009_modular.lean (cf_prod_det)
- Session: 20261210-three-body
- By: ARCHITECT

### [V-076] Lean: det of a product of n CF matrices [[a,1],[1,0]] is (-1)^n; for det g=1, tr(g^3)=t^3-3t (Theorem C(a))
- Date: 2026-12-10
- Checked by: Lean VERIFIED, standard axioms: work/architect_T009_modular.lean (cf_prod_det, trace_cube)
- Session: 20261210-three-body
- By: ARCHITECT

### [V-077] Three-body Tier I, Lean module lean/Ouroboros/ThreeBody/Letters.lean: with r_j the reflections in the sides of the ideal triangle (0,1,inf), (i) the letter map w_k is a hom from edge paths of the theta graph mod backtracking and a bijection between stutter-free even syzygy sequences and reduced words in x_j^{+-1}, j!=k (pi_1(Theta)=F_2, combinatorial form); w_k cyclically reduced; lift(w_k)=r_{s_0}...r_{s_{n-1}} for every k; (ii) Series coding: W F = +-F prod E(eps_i) (L/R cutting product), so tr W = +-tr prod E; (iii) s=u pi(u) pi^2(u) => W=+-(W_u mu)^3, s=u pi(u) => W=+-(W_u mu)^2; choreography (3-cycle, |u| even) => W=+-g^3, det g=1, tr g odd; antiholomorphic half period => W=+-h^2, det h=-1; holomorphic transposition => det h=1, tr h even; reversal => mu W = +-W^{-1} mu
- Date: 2026-12-10
- Checked by: Lean VERIFIED, no sorry, standard axioms (#print axioms on 17 theorems: letters_bijection, series_loop, choreography_cube, antiholomorphic_half_period, holomorphic_half_period, reversible_conj, ...); lake build Ouroboros.ThreeBody green; copy work/architect_T020_letters.lean
- Session: 20261210-three-body
- By: ARCHITECT

### [V-078] Li-Liao 2017 (695 orbits): half-period symmetries s_{i+n/2}=pi(s_i) of the reduced syzygy sequence are: class A pi=id with n/2 odd (194/194), class B pi=transposition with n/2 even (201/201), class C none (299/300); the exception II.C 185 has a holomorphic pi=id half period because it is listed at twice its minimal period (returns at T/2 with rotation -3.5e-6 deg, err 9e-5); its half-word is the word of II.C 248 and T*(185)=2 T*(248)
- Date: 2026-12-10
- Checked by: exhaustive exact check on all 695 words: work/architect_T020_halfperiod_check.py(.out); numerical integration DOP853 rtol=atol=1e-13: work/architect_T020_ii185.py(.out); paper proof of the parity rule in T020 (step T2)
- Session: 20261210-three-body
- By: ARCHITECT

### [V-079] Three-body Theorem C necessary conditions (shift by n_s/3 composed with a 3-cycle, n_s = 0 mod 6, w=g^3, tr g odd, |tr w|=t^3-3t) hold on 528 choreographies: 65 figure-eight satellites (Hristov et al. 2203.02793), 462 trivial choreographies (2210.00594), Suvakov-Shibayama #22 (non-satellite, tr g=443), the Li-Liao eight; 0 of 239 satellites with 3|k are choreographies; 517 satellites with 3 not dividing k are not choreographies (rule necessary, not sufficient). The rule itself is a theorem (Lean: Modular.satellite_rule, Letters.choreography_cube) modulo the topological steps T1/T2.
- Date: 2026-12-10
- Checked by: numerical integration + direct choreography test by the Craftsman (T018): work/craftsman_T018_choreo*.py(.out), craftsman_T018_ss2016.py(.out); exact integer traces
- Session: 20261210-three-body
- By: CRAFTSMAN

### [V-080] Three-body stabiliser formula (ARCHITECT T031, Corollary S): for an admissible class c with matrix W in PGamma(2), Stab(c) in (S3 x mirror) x time-reversal equals {(phi(P),eps): P in PGL(2,Z), P W P^-1 = W^eps}, phi=(mod 2, det); with alpha the primitive period of the CF necklace and h_alpha the CF product, H0=<phi(h_alpha)> cyclic of order e in {1,2,3,6}, W=h_alpha^e, n_s=e*sum(alpha), reversors iff alpha reversal-symmetric, reversing P are involutions. Figure-eight: alpha=(1), h=Fibonacci F, phi(F)=sigma*m of order 6, W_8=F^6 (tr 18=L_6). All 15 rows of the B5 table occur; new rows <m> alone n_s=18 alpha=(1,3,5), <sigma>+(ij) n_s=18 (1,1,2,2), <sigma> alone n_s=24 (1,1,2,4), <sigma m> alone n_s=42 (1,2,4).
- Date: 2026-12-10
- Checked by: Paper proof (deck lemma G, modulo lambda-uniformization T1 and classical reduction theory), not yet audited; combinatorial check against the Intuitionist's stabiliser on all 2795 primitive admissible classes n_s<=14 (0 mismatches) and on the built sequences of every row: work/architect_T031_stabformula.py/.out, architect_T031_rows.py/.out
- Session: 20261210-three-body
- By: ARCHITECT

### [V-081] Strong-force model, equal masses: a class has a holomorphic reversor ((ij),-1) in Stab (Euler slice) iff it is reciprocal (phi_R: reversed CF necklace matched by an L/R-swapping rotation), and a mirror-type reversor (m or (ij)m) iff it is phi_A-invariant. With Sym=Stab (T021 B) the Euler-ansatz orbits of the model are exactly the reciprocal geodesics, each met twice per period.
- Date: 2026-12-10
- Checked by: combinatorial check 2795/2795 primitive classes n_s<=14 (work/architect_T031_reciprocal_slice.py/.out); paper: deck lemma G + T021 B3; Newton inclusion 6295/6295 (Skeptic T029)
- Session: 20261210-three-body
- By: ARCHITECT

### [V-082] Newton, Sym is a proper subgroup of Stab: 14 equal-mass Li-Liao class II.A/II.B orbits and 39 of 41 unequal-mass (Li-Jing-Liao 2018) class II.A/II.B orbits have no half-period symmetry in O(2) x S3 although their free-homotopy class has one (closures 1e-8..1e-6, best symmetry residual 1e-3..4); class I controls have it to 1e-9..1e-11.
- Date: 2026-12-10
- Checked by: numerical integration DOP853, Craftsman T030: work/craftsman_T028_equal_classII.py/.out, craftsman_T028_unequal_missing.out
- Session: 20261210-three-body
- By: CRAFTSMAN

### [V-083] Simo's figure-eight (Hristov sat #2) has Sym = Z2xZ2 = {e, ((12),-1), (m,T/2), ((12)m,-1,T/2)}, index 3 in Stab(eight) (order 12), so the eight class holds Moore's eight + 3 congruent Simo eights. Moore's eight Floquet: e^{+-0.0168 pi i}, e^{+-0.596 pi i} (elliptic); Simo: 1.0959/0.9125, e^{+-0.595 pi i}. In U=sum r^-alpha, Moore's soft angle vanishes at alpha*~0.9966 where the Simo branch crosses Moore's transcritically (Z3 normal form): dT*/T* changes sign, ~4(alpha-alpha*)^3 (log-log slope 3.1); Simo branch exists for alpha in (0.8156,1.0272) by natural continuation (folds). Moore's eight continued to alpha->2 has hyperbolic multiplier -> 5.74e4 = model eight's Jacobi multiplier.
- Date: 2026-12-10
- Checked by: Numerics: work/intuitionist_T033_eights.py/.out (half-period reversor shooting, DOP853 1e-12, symmetry test on shape curve over all 24 elements, 12x12 monodromy), _alpha2.py + _simo_up/_simo_down.out, _floq_alpha.out, _moore_alpha.py/.out, _model_floquet.py/.out (INTUITIONIST T033)
- Session: 20261210-three-body
- By: INTUITIONIST

### [V-084] Orientation character chiHat(h)=det h * sgn(h mod 2) on GL(2,Z) is a homomorphism and class function blind to sign; chiHat(W(s))=(-1)^|s| on reflection words, chiHat(prod [[a,1],[1,0]])=(-1)^{sum a} on CF words, chiHat=1 on the label realisers 1,tau,tau2,mu t. Hence a raw shift root W(a)mu that is +-conjugate to a CF product over alpha has (-1)^|a|=(-1)^{sum alpha}: the reduced-level parity (-1)^{n_s/d}=chi(g) of Theorem I.1 needs no twisted cyclic reduction; Lemma D parity n = sum a_j mod 2 follows.
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261210-three-body/work/skeptic_T040_parity.lean (VERIFIED, standard axioms: parity_transfer, syzygy_digit_parity, chiHat_realiser, chiHat_cfProd); plus 0 violations of (-1)^{sum alpha}=sgn(h mod 2)det h on 111012 primitive necklaces (skeptic_T040_rootlaw.out)
- Session: 20261210-three-body
- By: SKEPTIC

### [V-085] Model root law, n_s-graded, via Corollary S: N_{e,r}(X) (primitive admissible classes, n_s<=X, forward order e, reversible r) grows like 2^{X/|H|} X^{r-1}, |H|=e(1+r), for all 8 types; 12/e classes per primitive root necklace; T032's |H|=6,12 misses were 1->4 and 1->2 orbit artefacts.
- Date: 2026-12-10
- Checked by: Exact enumeration, two independent scripts: skeptic_T040_rootlaw.py (binary Lyndon words + group walk, sum alpha<=20; exponents 0.983,0.541,0.472,0.256,0.316,0.173,0.159,0.0847; prefactors level off) and scholar_T040_rootlaw_exact.py (sum<=22). Counting given Corollary S (paper, T1 + reduction theory); asymptotic proof is a sketch (finite-group equidistribution).
- Session: 20261210-three-body
- By: SKEPTIC

### [V-086] Three-body (B2a) without reduction theory: if a reduced cyclic syzygy sequence has an antiholomorphic half-shift (s_{i+m}=s_i with m odd, class A; or s_{i+m}=(ab)(s_i) with m even, class B), the cutting word is anti-periodic (eps_{i+m}=-eps_i), the CF digit (run-length) sequence read from any letter change has odd primitive period, and det prod[[a,1],[1,0]] over it is -1 (negative Pell). Holomorphic control (pi=id, m even): cutting word periodic.
- Date: 2026-12-10
- Checked by: Lean: lean/Ouroboros/ThreeBody/OddPeriod.lean (VERIFIED, std axioms: odd_cf_period, syzygy_odd_cf_period_A/B, negPell_of_odd_period, digits_run); module build green; Parity.lean (Skeptic T041, V-084) moved into lean/Ouroboros/ThreeBody/ and builds
- Session: 20261210-three-body
- By: ARCHITECT

### [V-087] Three-body Theorem I (Stabiliser Formula; ARCHITECT T031/T044 with SKEPTIC T041 repairs G1-G3): planar three bodies, any masses, any O(2)- and mass-preserving-relabelling-invariant potential, any E, L; x a collision-free relative periodic orbit with NONTRIVIAL shape class c and MINIMAL shape period T. Then Sym(x) embeds in Stab(c)={(phi(P),eps): P in PGL(2,Z), P W P^-1 = W^eps}, phi=(mod 2, det); a shift x(t+T/d)=g x(t) gives W=h^d with phi(h)=g and (-1)^{n_s/d}=chi(g); a reversor gives P W P^-1=W^-1 with phi(P)=g, P^2=1 (det rho=+1: reciprocal/phi_R; det rho=-1: phi_A); for c non-peripheral primitive: centraliser <h_alpha>, W=h_alpha^e, n_s=e*sum(alpha), H0=<phi(h_alpha)> cyclic of order e in {1,2,3,6}, chi(phi(h_alpha))=(-1)^{sum alpha}, reversors iff alpha reversal-symmetric (then dihedral, reversors involutions); peripheral c: Stab=<((ij),+1)> x <(m,-1)>. Consequences: choreographies n_s=0 mod 6, W=g^3, tr g odd, satellites 3 not| k; classes A/B odd primitive CF period; eight alpha=(1), W_8=F^6, |Stab|=12. Only necessary.
- Date: 2026-12-10
- Checked by: Paper: Lemma G (deck lemma) + reduction theory R (classical) + T1 (classical lambda-uniformisation), audited sound by SKEPTIC T041 with G1-G3; peripheral clause proved ARCHITECT T044/T045 (Skeptic check pending). Lean (algebraic/combinatorial core, std axioms, no sorry): lean/Ouroboros/ThreeBody/{Letters,Symmetry,Parity,OddPeriod,Modular,Syzygy}.lean; axiom audit of 63 headline theorems council/sessions/20261210-three-body/work/architect_T045_axioms.lean/.out. Checks: Cor S vs combinatorial stabiliser 2795/2795 (architect_T031_stabformula.out); chiHat parity 111012 necklaces (skeptic_T040_rootlaw.out).
- Session: 20261210-three-body
- By: ARCHITECT

### [V-088] Three-body Theorem II (strong-force model: equal masses, U=sum r^-2, E=L=0, Montgomery pants metric, length=action): (II.1) every admissible (nontrivial, non-peripheral) class c has exactly one closed geodesic Gamma(c) and Sym(Gamma(c))=Stab(c); all 15 symmetry types of Theorem I.4 occur (new minima: <m> alone n_s=18 alpha=(1,3,5); <sigma>+(ij) 18 (1,1,2,2); <sigma> alone 24 (1,1,2,4); <sigma m>=Z6 alone 42 (1,2,4)); powers are covers (no satellites); no peripheral class has a closed geodesic. (II.2) the Euler slice T^1_{E_k} maps exactly 2-to-1 onto the admissible classes with ((ij),-1) in Stab; over k=0,1,2 the images are exactly the reciprocal classes. (II.3) pi n_s(c) < l(c) <= D n_s(c), D = hemisphere distance between Euler points (=3.7607462604 numerically, two codes; only D>pi used), equality iff c is a power of the figure-eight class; inf l/n_s = pi not attained.
- Date: 2026-12-10
- Checked by: Paper proofs INTUITIONIST T021/T033 (Lemmas 1-3, P, B1-B5, C1), modulo Montgomery M1-M3 and standard Riemannian facts (Cartan-Hadamard, flat strip); audited by SKEPTIC T029 and T041 (3-cycle isometry line added; turn-junction step and Lemma P checked). Lean: lean/Ouroboros/ThreeBody/Pants.lean (lamC_tau, strip_density, strip_path_length_ge_pi, allpass_six, curvature_numerator) and Symmetry.lam_T_isometry. Rows: work/architect_T031_rows.out; slice: work/architect_T031_reciprocal_slice.out; D: work/skeptic_T028_D_shoot.out and intuitionist_T0xx_B3_eight.py.
- Session: 20261210-three-body
- By: ARCHITECT

### [V-089] For n>=5, gcd(a,n)=1, any b: the affine permutation graph {(x,(ax+b) mod n)} in the n x n grid contains three collinear points; hence no 2n no-three-in-line configuration has an affine half
- Date: 2026-12-10
- Checked by: Paper proof for n>=17 (Dirichlet pigeonhole t<=sqrt n, |at mod n|<sqrt n, window count; ARCHITECT T009) + exhaustive check 5<=n<=40, work/architect_T009_affine.py (.out). Not yet in Lean; Skeptic review pending
- Session: 20261210-no-three-in-line
- By: ARCHITECT

### [V-090] Mirror-symmetric (ort1) 2n no-three-in-line configurations exist at n=26 and n=28 (Flammenkamp database: n=26 code -5GHJ9B0F1M78AK3O26CE4LDINPNPDI4LCE263OAK781M0F9BHJ5G; n=28 code -4NBG8JCF4NCF5M1Q3O7KDE2P0R7KBG0R9I1Q6L3O2PAH8JDE5M6L9IAH, found by M. Collier 2023). Folded w (vertical mirror): n=26 w=[19,17,9,11,5,25,9,15,15,21,13,21,7,3,7,19,25,23,3,23,13,5,17,1,11,1]; n=28 w=[19,5,11,3,19,3,17,25,21,13,1,23,27,13,5,27,9,25,15,21,23,7,11,1,17,15,9,7]
- Date: 2026-12-10
- Checked by: exact numeric check in integers: decoded, all C(2n,3) integer determinants nonzero, 2 per row/col, mirror invariance, folded no-degenerate-triangle criterion: council/sessions/20261210-no-three-in-line/work/scholar_T010_flammenkamp.py
- Session: 20261210-no-three-in-line
- By: SCHOLAR

### [V-091] For every S with exactly 2 points in each row and column of the n x n grid (N=n-1), the unused diagonal capacity units D (labels x-y) and E (labels x+y-N), capacity min(2,N+1-|d|), satisfy sum_D d^2 + sum_E e^2 = 2N^2(N-1); the largest value the left side can take is ~(7/3)N^3, so the Aujla-Prellberg-Sandhu moment identity holds on the full grid with slack ratio 6/7 and yields no contradiction
- Date: 2026-12-10
- Checked by: proof: sum (x-y)^2+(x+y-N)^2=2(x-N/2)^2+2(y-N/2)^2 over S (APS arXiv:2609.12340 Prop 4.1 with row/col deficits empty); exact numeric check on 6 database configurations n=10..52 and of the Gamma formula for n<=2000: council/sessions/20261210-no-three-in-line/work/scholar_T010_moment.py
- Session: 20261210-no-three-in-line
- By: SCHOLAR

### [V-092] No-three-in-line barrier package in Lean (lean/Ouroboros/NoThreeInLine/): Collinear3 (cross product on Z^2) <-> Mathlib Collinear k {p,q,r} for any char-0 field k (collinear3_iff_collinear); Target; |S|<=2n; |S|=2n => exactly 2 per row and per column; E2: weight 2/n is LP-feasible with value 2n, and every LP-dual certificate (lines + point multipliers covering the grid) gives >= 2n (lp_certificate_ge_two_mul); E4 few directions (Skeptic); E8 = V-089 (affine_graph_has_collinear_triple, not_contains_affine_graph, n>=5, small n by decide +kernel)
- Date: 2026-12-10
- Checked by: Lean: lean/Ouroboros/NoThreeInLine/{Basic,Barriers,Affine}.lean, imported in lean/Ouroboros.lean, full lake build OK; axioms of all 10 main theorems = [propext, Classical.choice, Quot.sound] (work/heretic_T011_axioms.lean)
- Session: 20261210-no-three-in-line
- By: HERETIC

### [V-093] No-three-in-line: for the uniform measure on n x n 0/1 matrices with two 1s per row and column, E[I] = 3 q(n) N_3(n) and E[Phi] = q(n) N_3(n), q(n)=2(2n-3)/(n(n-1)^2), where I = sum over non-axis pairs of (L(pq)-2), Phi = sum of (gcd-1), N_3 = number of non-axis collinear cell triples; E[Phi] ~ (12/pi^2) n^2 ln n
- Date: 2026-12-10
- Checked by: proof (row/column permutation invariance fixes P(two cells in distinct rows/cols occupied)=q; sum_l C(L,2)(L-2)=3 sum_l C(L,3)); Monte Carlo agreement to 0.05% at n=8,10,11 (200k samples), council/sessions/20261210-no-three-in-line/work/craftsman_T012_floorB1.py, craftsman_T012_pairstats.out
- Session: 20261210-no-three-in-line
- By: CRAFTSMAN

### [V-094] Independent exhaustive check of the folded one-mirror (ort1) model (computationally checked; audited SKEPTIC T015, see Checked by): for even n<=26, mirror-symmetric 2n no-three-in-line configurations exist only at n=2,4,8,10,26, and at n=26 there is exactly one up to the reversal y->n-1-y (it is the configuration of V-090). Confirms Flammenkamp's '-' column through n=26 by an independent program. (n=28 existence: V-090; n=28 uniqueness not re-checked, est. ~7500 cpu-s.)
- Date: 2026-12-10
- Checked by: SKEPTIC T015 audit: read work/intuitionist_T013_fold_dfs.c. forb() covers all three degeneracy cases (unknown = sum, or unknown = |difference|), equal-value triples are degenerate automatically (vertical lines), reversal break uses <= (sound), depth-3 round-robin split is deterministic (sound), PROBE off by default, value forcing sound. Cross-validated against two independent sources: Flammenkamp's exhaustive '-' table (to n=36) and SCHOLAR's independent C backtracker (n<=20). Computational check, not a certificate.
- Promoted from: C-056

### [V-095] No-three-in-line (CRAFTSMAN T012, P2): for every n x n 0/1 matrix S with two 1s per row and column, Phi(S) = sum over non-axis pairs of (gcd(dx,dy)-1) >= B_Phi(n) = sum_{d=2}^{n-1} phi(d) max(0, LB_d(n) - 2n), LB_d = sum_s [balanced split of R_s=2#{y=s mod d} into d classes] of C(N,2). B_Phi/E[Phi] -> 1/2 (only d <~ sqrt(2n) force collisions). At n=8, min over 2-regular Phi = 8 = B_Phi exactly (bound + witness).
- Date: 2026-12-10
- Checked by: Complete proof reviewed by SKEPTIC T015 (gcd-1 = sum_{d|gcd,d>=2} phi(d); d | gcd iff p=q mod d; at most 2n axis pairs per modulus; convexity). Checks: exhaustive over all 2-regular matrices n=4..6 (B=0 there) and simulated annealing n=7..12, no violation, SA minima 7,8,17,32,49,62 vs B=4,8,14,20,28,36 (work/skeptic_T015_audit.py/.out, work/skeptic_T015_phimin.py/.out); script work/craftsman_T012_BPhi.py/.out
- Session: 20261210-no-three-in-line
- By: CRAFTSMAN

### [V-096] No-three-in-line (VISIONARY T014): for S uniform among n x n 0/1 matrices with two 1s per row and column and T(S) the number of collinear triples of S, E[T] = r(n) N_3(n) with r(n) = (C(2n,3) - 2n(2n-2) + 2n)/(6 C(n,3)^2), N_3(n) = 2 sum_{1<=a,b<=n-1} (gcd(a,b)-1)(n-a)(n-b). Hence P(T=0) = A000755(n)/A001499(n) and rho(n) = -ln P(T=0)/E[T] = 1.07..1.13 for 7<=n<=20.
- Date: 2026-12-10
- Checked by: Proof: S_n x S_n acts transitively on cell triples in distinct rows and columns; every non-axis collinear triple is such a triple; every 2-regular S has exactly C(2n,3)-2n(2n-2)+2n point triples in distinct rows and columns (inclusion-exclusion, re-derived by SKEPTIC T015). Exhaustive check n=4,5,6: mean T = 2.000000, 4.333333, 6.160000 = formula (work/skeptic_T015_audit.py/.out). A000755 values re-fetched from oeis.org. rho table: work/visionary_T014_lowertail.py/.out
- Session: 20261210-no-three-in-line
- By: VISIONARY

### [V-097] Torus-line bound (SKEPTIC T015; second reader and Lean HERETIC T017): for every no-three-in-line S in {0..n-1}^2 and every line l of the torus (Z/n)^2 (a coset C of an index-n sublattice L containing nZ^2), |S ∩ l| <= 2|u|_1 <= 2 floor(sqrt(2n)), u = an l1-shortest nonzero vector of L. Proof: phi(x,y)=u2 x - u1 y is constant on u-lines and phi(L)=nZ for u primitive in L, so C ∩ grid lies on at most floor(|u|_1 (n-1)/n)+1 <= |u|_1 lines of direction u, each with <= 2 points of S; Minkowski on the diamond |x|+|y|<=sqrt(2n). Consequences: E8 holds without gcd(a,n)=1 for all n>=5 (n>=9 by the bound, 5..8 by HERETIC's decide over all a); a 2n-configuration agrees with any affine map mod n in O(sqrt n) columns.
- Date: 2026-12-10
- Checked by: Lean: lean/Ouroboros/NoThreeInLine/TorusLine.lean (HERETIC T017; second reader of SKEPTIC's proof). torus_line_bound: for S : Finset (Fin n x Fin n) with NoThreeInLine S and any torus line {p : n | alpha x + beta y - c} with Int.gcd (Int.gcd alpha beta) n = 1, card <= 2 * Nat.sqrt (2n); torus_line_card_le_vec: <= 2(|u1|+|u2|) for EVERY nonzero u with n | alpha u1 + beta u2. Minkowski replaced by pigeonhole on the ceil((k+1)^2/2) > n points of the rotated square 0<=i+j<=k, 0<=i-j<=k (same constant k = floor sqrt(2n)); primitivity of u not needed (n | det(u,v) for all u,v in L follows from gcd(alpha,beta,n)=1). Scope: lines = cosets with cyclic quotient (all cosets of cyclic subgroups of order n); non-cyclic index-n lattices (e.g. 2Z^2, n=4) not formalized. Consequence in Lean: E8 for EVERY a (affine_graph_has_collinear_triple, not_contains_affine_graph; coprime versions renamed *_of_coprime). Full lake build OK; axioms propext, Classical.choice, Quot.sound only (work/heretic_T017_axioms.lean).
- Promoted from: C-059

### [V-098] No-three-in-line (SCHOLAR T016, computational fact; audited SKEPTIC T018, see Checked by): for a uniform random n x n permutation matrix, rho_perm(n) = -ln P(no collinear triple)/E[T] = 0.985..0.999 for 9<=n<=17 (excess (-lnP-E T)/n ~ -0.005); contrast 2-regular rho = 1.07..1.13 (V-096). So negative association alone does not make the tail thinner than Poisson; the C-058 thinness is specific to two points per row.
- Date: 2026-12-10
- Checked by: SKEPTIC T018: brute-force DFS reproduces OEIS A179040 for n=1..10 and exact E[T]_perm formula equals full enumeration for n=3..8 (work/skeptic_T017_permaudit.py/.out); script indexing correct. Scope: n=11..17 use OEIS values not recomputed; contrast is plateau 1.10-1.13 (2-regular, n=9..20) vs 0.985-0.999 (perm, n=9..17).
- Promoted from: C-060

### [V-099] No-three-in-line H0 (elementary core of Theorem H, C-062): on the (p-1)x(p-1) grid {0..p-2}^2 let H_k={(x,y): (x+1)(y+1)=k mod p}. For an odd prime p and k1!=k2 nonzero: if k1,k2 are both squares, three points of H_k1 u H_k2 lie on y=x; if -k1,-k2 are both squares, three lie on x+y=p-2; hence for p=3 mod 4 every pair with equal quadratic character fails to be no-three-in-line (about half of the hyperbola-pair class; for p=1 mod 4 the square-square quarter)
- Date: 2026-12-10
- Checked by: Lean: lean/Ouroboros/NoThreeInLine/Hyperbola.lean (hyp_pair_of_squares, hyp_pair_of_neg_squares, hyp_pair_same_char_three_mod_four), lake build OK, no sorry, axioms [propext, Classical.choice, Quot.sound] (work/architect_T024_axioms.lean)
- Session: 20261210-no-three-in-line
- By: ARCHITECT

### [V-100] No-three-in-line Extension-Deficit ladder (reduction part of C-064): ExtDeficit n k := every no-three A in [n]^2 with |A|+k=2n has fewer than k free cells. For k<=2n, ExtDeficit n k implies every no-three set has <2n points; ExtDeficit n (k+1) implies ExtDeficit n k (k<2n); if for all large n some k<=2n has ExtDeficit n k then Target
- Date: 2026-12-10
- Checked by: Lean: lean/Ouroboros/NoThreeInLine/Extension.lean (ext_deficit_implies_lt, ext_deficit_mono, ext_deficit_one_of_lt, target_of_ext_deficit), lake build OK, no sorry, standard axioms (work/architect_T024_axioms.lean)
- Session: 20261210-no-three-in-line
- By: ARCHITECT

### [V-101] Slice rank of a Lemma-H tensor on ONE line is >= 3 (built-in gap of the slice-rank method; truth on a line is 2): if tau: X^3 -> F (any field) has tau(a,a,a)!=0 and tau=0 on every triple with exactly two equal entries, and X has 3 distinct points, then tau is not a sum of two slices of any shapes (not_two_slices); the bound is attained (char != 2) by delta_ab+delta_bc+delta_ca-1, a Lemma-H tensor that is a sum of 3 slices (lineTensor_lineH, lineTensor_three_slices). Consequence: the row tensor [same row]*(delta_xy+delta_yz+delta_zx-1) is Lemma-H-valid on [n]^2 and on AG(2,p) with slice rank <= 3n.
- Date: 2026-12-10
- Checked by: Lean: council/sessions/20261210-no-three-in-line/work/heretic_T025_linerank.lean (VERIFIED, standard axioms, tools/leancheck.py --axioms Ouroboros.NoThree.LineRank.not_two_slices)
- Session: 20261210-no-three-in-line
- By: HERETIC

### [V-102] No-three-in-line, Theorem H steps 1-2 (combinatorial half, C-062): on the grid {0..p-2}^2, p prime, H_k={(x+1)(y+1)=k mod p}. Each H_k meets each anti-diagonal x+y=s and each diagonal x-y=d in at most 2 points, and in exactly 1 only on lines s=2x with (x+1)^2=k (anti) or =-k (diag), at most 2 such lines per k. For k1!=k2 a shared line that is not 1+1 gives a collinear triple. With Q=#{(P1,P2) in H_k1 x H_k2 : x1+y1=x2+y2}: Q <= 4*#(anti-diagonals with >=3 points of H_k1 u H_k2)+2; same for diagonals; Q_diag(k1,k2)=Q_anti(-k1,-k2); Q>2 on either family => not no-three-in-line. Only step 3 (Q ~ 2p/3 via Weil) remains unformalized.
- Date: 2026-12-10
- Checked by: Lean 4 + Mathlib, lean/Ouroboros/NoThreeInLine/Hyperbola.lean (pair_count_le, hyp_anti/diag_card_le_two, hyp_anti/diag_card_one, hyp_anti/diag_even, hyp_pair_common_anti/diag, hypQAnti_le, hypQDiag_le, hypQDiag_eq_hypQAnti_neg, hyp_pair_bad_lines, hyp_pair_of_Q); lake build OK; no sorry; axioms [propext, Classical.choice, Quot.sound] via work/heretic_T027_axioms.lean. Python mirror work/heretic_T027_qcheck.py: inequality holds for all pairs p<=43.
- Session: 20261210-no-three-in-line
- By: HERETIC
- Update (ARCHITECT T038): Hyperbola.lean was deduplicated at T035 (HERETIC). The lemmas above now live ONCE, in lean/Ouroboros/NoThreeInLine/TheoremH.lean, namespace Ouroboros.NoThree.ThmH: ThmH.pair_count_le, ThmH.fiberA_le_two, ThmH.fiberD_le_two, ThmH.QA_le, ThmH.QD_le, ThmH.QD_eq_QA_neg, ThmH.bad_le_tripleCount, ThmH.not_noThree_of_QA (QA>2 or QD>2 => not no-three) and ThmH.not_noThree_of_QA_pos (QA>0 suffices, SKEPTIC T034). The names hypQAnti, hypQDiag, hyp_pair_of_Q, QA_eq_hypQAnti no longer exist. Hyperbola.lean now holds only H0 (V-099). Axioms re-checked: work/heretic_T027_axioms.lean (updated names) and work/architect_T038_axioms.lean/.out.

### [V-103] No-three-in-line: C-063(a) and Theorem H (C-062) with the Weil step as ONE named hypothesis. tripleCount A := #collinear 3-subsets of A (tripleCount_eq_zero_iff: =0 iff NoThreeInLine). (a) |A| <= M(n) + T(A) for every A in [n]^2 (card_le_maxNoThree_add; also with any bound m), hence a gap M(n)+c<=2n forces T(A)>=c for every 2n-set (linear_gap_implies_S). Theorem H: on {0..p-2}^2 with H_k=hyp p k and QA p k1 k2 = #{(a,b) in H_k1 x H_k2 : a.1+a.2=b.1+b.2}, unconditionally QA+QD <= 4 T(H_k1 u H_k2) + 4 (QA_add_QD_le; distinct bad lines carry distinct triples) and QD(k1,k2)=QA(-k1,-k2); under QEquidist eps p0 := [for all primes p>=p0, nonzero k1!=k2: (2/3-eps)p <= QA p k1 k2], T(S) >= (1/3-eps/2)p - 1 (theoremH_of_QEquidist); if QEquidist eps p0(eps) for every eps>0 then T(S) >= (1/3-eps)p for all large p and no hyperbola pair is no-three-in-line (theoremH, hyp_pair_not_noThree). QA = HERETIC's hypQAnti (QA_eq_hypQAnti), independent cross-check of V-102.
- Date: 2026-12-10
- Checked by: Lean: lean/Ouroboros/NoThreeInLine/TheoremH.lean (VERIFIED by tools/leancheck.py, axioms [propext, Classical.choice, Quot.sound] for theoremH, hyp_pair_not_noThree, card_le_maxNoThree_add, linear_gap_implies_S, QA_add_QD_le; imported in NoThreeInLine.lean, lake build OK). The hypothesis QEquidist is NOT proved (Weil/Bombieri + ETK, not in Mathlib); numerics work/skeptic_T027_QAmin.py: min over ALL pairs of QA/p = 0.24,0.36,0.46,0.49,0.54 at p=101,401,809,1601,3001, deficit (2p/3-minQA)/sqrt(p) stable at 4-7, consistent with a Weil error
- Session: 20261210-no-three-in-line
- By: SKEPTIC

### [V-104] F_3[t] twin (VISIONARY T023, CRAFTSMAN T026): the box B_k over F_3 with n=3^k has no set with exactly 2 points per row and column and no three on an F_3(t)-line for k=1 (n=3) and k=2 (n=9). The q=3,n=9 'solution' of visionary_T017_twin.py is invalid (20 collinear triples): that script's loop e in range(0,k-1) omits the 3-point lines of degree k-1.
- Date: 2026-12-10
- Checked by: Two independent exhaustive checks: CRAFTSMAN T026 SAT with explicit line enumeration (CaDiCaL, Glucose); SKEPTIC T027 work/skeptic_T027_twinaudit.py, exhaustive DFS row by row with collinearity by the F_3[t] determinant det(Q-P,R-P)=0 (no line enumeration, no symmetry breaking): UNSAT at n=9 (1.8M nodes), UNSAT at n=3; controls SAT (integer grid n=9, F_2[t] twin n=8); T017 solution recounted: 20 triples
- Session: 20261210-no-three-in-line
- By: SKEPTIC

### [V-105] No-three-in-line, hyperbola-pair class (C-062/D-044) exhaustive for ALL primes 5<=p<=457 and ALL pairs k1<k2 (2,689,461 pairs; grid {1..p-1}^2, H_k={(x,<k/x>)}): a pair with no line carrying >=3 points occurs only at p=5,7,11; for 13<=p<=457 every pair has L>=2 such lines, for p>=47 min_pair L >= p, and min L >= 1.84*(p/3) for 23<=p<=457 (min L/p: 0.61 at p=31, 2.54 at p=457; fit min L ~ 0.76 p ln p - 2.1 p, ~0.64 of the mean). The Theorem H mechanism alone (diagonal+antidiagonal lines, La+Ld) gives >=1 line for every pair at 23<=p<=457, min (La+Ld)/(p/3) between 0.32 (p=37) and 0.77; Steps 1-2 inequality La>=(Qa-2)/4, Ld>=(Qd-2)/4 never violated and tight to 0.5% (min ratio 1.005). Worst-pair deficit of Qa+Qd from (4/3)p is 6-9.5 sqrt(p).
- Date: 2026-12-10
- Checked by: C exhaustive line/triple counter work/craftsman_T027_hyplines.c (output craftsman_T027_hyplines.out, table craftsman_T027_table.py/.out); reduced directions via table, #lines>=3 = #(point,direction) groups of size exactly 2 among later points; x->p-x symmetry halves pairs (checked equal to all-pairs run at p=7..83); matches HERETIC T011 min/mean triples p<=83 and SKEPTIC T017 min(La+Ld) p=41..139; independent Python brute force on 100 random pairs p=13..41, 0 mismatches (craftsman_T027_brutecheck.py/.out)
- Session: 20261210-no-three-in-line
- By: CRAFTSMAN
- Update (ARCHITECT T044): CORRECTION (CRAFTSMAN T042): the sub-claim 'for p>=47, min_pair L >= p' is FALSE: L_min = 50, 62, 66 at p = 53, 67, 73 (work/craftsman_T027_table.out; re-read by ARCHITECT T044). What holds: min L >= p for 79 <= p <= 457 (and at p=47,59,61,71). All other statements of this entry stand.


### [V-106] Theorem H* (SCHOLAR T032, effective Theorem H): for an odd prime p, some union H_k1 u H_k2 (H_k={(x,<k/x>)}, k1!=k2 in F_p^*) is no-three-in-line on {1..p-1}^2 iff p in {3,5,7,11}; for all p, every pair has >= p/48-(49/24)sqrt p-13/16 anti-diagonals and as many diagonals with >=3 points. Proof: smooth model of x2^2-(x1+k1/x1)x2+k2=0 has genus 1 (squarefree quartic), f_h has <=4 simple rational poles, Bombieri-Weil => |S_h|<=8 sqrt p, Hasse => |E*|>=p-3-2sqrt p; discrete Fejer minorant w=1_A*1_{-A}/|A| on (Z/p)^3 inside Q's region (|A|=(2N^3+N)/3) gives Q>=p/12-(49/6)sqrt p-5/4, >2 for p>=9689 (no ETK). Window 5<=p<=9697 exhaustive.
- Date: 2026-12-10
- Checked by: SKEPTIC T034 second reading of T032 §C, every step (genus 1, 4 rational unramified special points, simple poles with coefficients h1+h3,h1,k1(h2+h3),k1h2, Fejer minorant support/no-wrap/positivity, |A| formula, final inequality). Cited Bombieri-Weil read in source (Blache math/0202206 Thm 3.1: |sum| <= (2(g-1)+sum (rp_P+1)deg P) sqrt q). Brute-force check of the whole Fourier chain at p=13..29 (council/sessions/20261210-no-three-in-line/work/skeptic_T033_effaudit.py/.out). Window re-certified by independent code (bitsets, direct diagonals, witness recounts) council/sessions/20261210-no-three-in-line/work/skeptic_T033_window.c/.out: identical 12 survivors over all 1.72e10 pairs p<=9697; full brute force p<=23. Sharpenings: Q>0 suffices (threshold 9634), L_a>=Q_a/4. Status: proven modulo Weil+Hasse (classical, cited); NOT Lean beyond V-103; window is a certified computation.
- Promoted from: C-071
- Update (ARCHITECT T038): Lean status changed at T035: the effective chain is in Lean modulo exactly WeilH and HasseH (V-110, Minorant.lean): hyp_pair_not_noThree_effective (p>=9689, QA>2) and hyp_pair_not_noThree_sharp (p>=8281, QA>0). Not in Lean: WeilH, HasseH (cited) and the window p<8281 (certified by scholar_T027_window.c and skeptic_T033_window.c).

### [V-107] No-three-in-line, PATCHED hyperbola pairs (n=p, SCHOLAR T019 construction): any 2-regular set on {0..p-1}^2 that contains H_k1 u H_k2 minus two points (k1!=k2) has a collinear triple for every prime p>=41. Proof: deleting 2 points kills <=1 anti-diagonal and <=1 diagonal each, so >=5 shared +-1 lines suffice; L_a+L_d>=(Q_a+Q_d)/4>=B(p)/2>=5 for p>=9883 by Theorem H* (V from C-071); window 41<=p<=9900 by computation.
- Date: 2026-12-10
- Checked by: Paper proof (SKEPTIC T034) + exhaustive computation council/sessions/20261210-no-three-in-line/work/skeptic_T033_window5.c/.out (every pair, every prime 41..9900 shares >=5 lines of slope +-1; last exceptions at p=37). Modulo the same Weil/Hasse citations as Theorem H*.
- Session: 20261210-no-three-in-line
- By: SKEPTIC

### [V-108] No-three-in-line, Theorem R (VISIONARY T029): ln Z(n) <= 2 sum_i ln(2 + max_S W_{c_i}(S)/n), W_c(S)=sum_{x notin S} exp(-c sigma_S(x)), c_i=-(1/3)ln(1-p_i), p_i=(i-1)(i-2)/((n-1)(n-2)); corollary CC(delta,beta) => ln Z <= 2n ln n - 2(1-tau0)min(beta,c0 delta) n ln n + O(n). The 'iff' tightness applies to the Jensen-ed bound only (Harris lower bound is for Bernoulli reveals).
- Date: 2026-12-10
- Checked by: Complete paper proof reviewed line by line by SKEPTIC T034: chain rule with independent random row order; secant multigraph at x has max degree 2, no loops, matching >= sigma/3; Joag-Dev-Proschan NA of uniform-subset indicators applied to nonincreasing functions 1-X_aX_b on disjoint blocks; Jensen direction correct. Not in Lean.
- Session: 20261210-no-three-in-line
- By: SKEPTIC

### [V-109] No-three-in-line, Lemma P (INTUITIONIST T031), sharpened: for prime p and x->ax mod p, every pair of the graph has gcd <= (p-1)/lambda_1(Lambda_a); some a has lambda_1 >= t+1 whenever t(2t+1) < p-1 (+-(u,v) exclude the same a), so min_a max gcd <= sqrt(2p)+O(1). With pigeonhole (d^2<n), P*(p) = floor(sqrt(p-1)) exactly at p=31,61,101,127 (T031's 6,8 at p=31,61 came from the lambda_1-maximizing a). Scope: prime n only; composite n open.
- Date: 2026-12-10
- Checked by: Paper proof checked by SKEPTIC T034; exhaustive min over all a of max pair gcd and 0 violations of the lambda_1 bound: council/sessions/20261210-no-three-in-line/work/skeptic_T033_lemmaP.py/.out.
- Session: 20261210-no-three-in-line
- By: SKEPTIC

### [V-110] No-three-in-line, effective Theorem H (V-106, SCHOLAR T032 §C) in Lean modulo TWO named hypotheses about E* = {(X1,Y1,X2) in (ZMod p)^3 : X1*Y1=k1, X2*(X1+Y1-X2)=k2}: WeilH p k1 k2 := for all h != 0, |sum_{P in E*} stdAddChar(h.P)| <= 8 sqrt p, and HasseH p k1 k2 := p-3-2 sqrt p <= |E*|. Proved unconditionally: orthogonality on (ZMod p)^3, the Fourier identity and Parseval, the discrete Fejer minorant (|A|^2|E| - B(p^3|A|-|A|^2) <= p^3|A| #{P in E : P-c in A-A}), the kernel count 3|box m| >= 2N^3+N, no wrap-around, covered points inject into QA. Conclusions: QA_effective (every odd prime: 12 p^3 QA >= (p-4)^3 (p-3+6 sqrt p) - 96 sqrt p p^3); hyp_pair_not_noThree_effective (prime p>=9689, k1!=k2: QA>2 and H_k1 u H_k2 not no-three-in-line); hyp_pair_not_noThree_sharp (p>=8281 via SKEPTIC T034's QA>0 suffices, ThmH.not_noThree_of_QA_pos, also Lean); tripleCount_effective (T(S) >~ p/24 - 4 sqrt p, hypotheses for (k1,k2) and (-k1,-k2)). Also: Hyperbola.lean / TheoremH.lean deduplicated (one copy of the Q definitions, ThmH.QA/QD; V-102's hypQAnti names replaced by ThmH.QA_le/QD_le/not_noThree_of_QA).
- Date: 2026-12-10
- Checked by: Lean 4 + Mathlib: lean/Ouroboros/NoThreeInLine/Minorant.lean (+ not_noThree_of_QA_pos in TheoremH.lean), full lake build OK, no sorry, no native_decide, axioms [propext, Classical.choice, Quot.sound] (council/sessions/20261210-no-three-in-line/work/heretic_T035_axioms.lean/.out). Hypotheses sanity-checked exactly as stated by 3-D FFT: max |S_h|/sqrt p = 5.87 <= 8, min Hasse slack 0.56 >= 0, 40 pairs per prime, p<=101 (work/heretic_T035_hypcheck.py/.out). WeilH/HasseH themselves NOT in Lean (cited: Bombieri-Weil via Blache Thm 3.1, Hasse); window p<8281 not in Lean (certified computation V-106).
- Session: 20261210-no-three-in-line
- By: HERETIC

### [V-111] No-three-in-line, Lemma D (INTUITIONIST T036; doubled lattices). For prime p, a in F_p minus {0,1,-1}, c != 0, let S(a,c) = {(x, ax mod p)} U {(x, (ax+c) mod p)}, x in {0..p-1} (first half through the corner (0,0)), and X(a,c) = max gcd(|dx|,|dy|) over non-axis cross pairs. With x0 = c/(1-a) mod p in [1,p-1]: (i) (0,0),(x0,x0) is a cross pair, so X >= x0; (ii) if x0 > c (as integers in [1,p-1]), (p-x0, c-x0+p) is in half 1 and (0,c) in half 2, so X >= max(x0,p-x0) >= p/2; (iii) for each a, c -> x0 is a bijection of F_p^*, so #{(a,c): X(a,c) < G} <= (p-3)(G-1). SCOPE: b=0 is NOT w.l.o.g. (y -> y+b mod p changes integer gcds); for general parallel pairs {ax+b} U {ax+b+c} the worst case is smaller (14 vs 17 at p=61, 15 vs 18 at p=71) and Lemma D does not apply.
- Date: 2026-12-10
- Checked by: Paper proof by INTUITIONIST T036, second-read line by line by SKEPTIC T045 (correct). Residue identities corner_diag, corner_diag2, parallel in Lean: work/intuitionist_T036_corner.lean (std axioms, not in library). Exhaustive check of (i),(ii) for all a in [2,p-2], c != 0, p <= 71, zero violations, and Xmin(b=0) reproduces T036; general-offset minima computed by the same brute force: work/skeptic_T045_offset.c/.out.
- Session: 20261210-no-three-in-line
- By: SKEPTIC

### [V-112] R(4/3) and R(3/2) of VISIONARY T015 (rho(x-d) dominates a convex combination of tours, d of mass 2-2/rho at one vertex) hold at EVERY root and EVERY d on: all 462 Cook-Hougardy-Petrich vertex classes of the subtour polytope at n=10, all 15 non-half-integral classes n=8,9, 419 (n=11) and 140 (n=12) random non-half-integral classes, the two strict N=12 points of T011, six named envelope points; R(1.49) (mass 98/149) on all 69 classes n=8,9; mass 5/11 on all 462 classes n=10. About 143,000 (root, extreme d) pairs, no failure.
- Date: 2026-12-11
- Checked by: CRAFTSMAN T016: exact rational convex combinations of tours verified edge by edge in Fraction arithmetic (work/craftsman_T016_rroot.py, outputs craftsman_T016_rroot_*.out); extreme d suffice by convexity; lower bound = root cut. Computer-assisted, code not yet audited by the Skeptic.
- Session: 20261211-tsp
- By: CRAFTSMAN
- Correction of the count (CRAFTSMAN T047, write-up T048): 118,777 data at rho = 4/3 and 3/2 (56,170 at mu=1/2, 62,607 at mu=2/3); 20,338 at rho = 22/17 (462 classes n=10); 3,388 at 1.49 and 2,162 at 40/31 (69 classes n=8,9); 144,665 in all over five values of rho, none refuted. The 54 half-integral classes n=8,9 are covered at 4/3 and 3/2 only through the HT-R run (V-121). Also 19 structured instances n<=15. No certificates on disk for these runs.

### [V-113] Lemma U (Intuitionist T012) for a finite multigraph s t : E → V and any edge set K: e ∈ K is a bridge of K (cut definition) iff every element of the ZMod 2 cycle space of K vanishes at e; a non-bridge lies in exactly half of the even subgraphs of K; for R uniform on Z(K), F = E∖R and any edge set D: E|F∩D| = (|D| + |D∖K| + #bridges of K in D)/2; for a 4-edge cut δ(S) not inside K: Pr[|F∩δ(S)|=2] = 1 − (t_S+β_S)/4. Tour-ness of F not formalized.
- Date: 2026-12-11
- Checked by: Lean: lean/Ouroboros/TSP/LemmaU.lean (VERIFIED, no sorry, standard axioms: isBridge_iff_forall_cycleSpace, lemmaU_edge, lemmaU_kept, lemmaU_hit)
- Session: 20261211-tsp
- By: ARCHITECT

### [V-114] Chain Law counting (Heretic T014): L+2 slots of two edges each, states X and Z_k with the classification as hypotheses (slot edge removed only in X or Z_k; in X not both; Z's disjoint and disjoint from X); marginals ≥ q on all slot edges imply Pr[X] ≥ 2q − 2(1−2q)/L. The state classification itself is paper-proven (T014, audited T018), not in Lean.
- Date: 2026-12-11
- Checked by: Lean: lean/Ouroboros/TSP/ChainLaw.lean (VERIFIED, no sorry, standard axioms: chain_law, chain_law_card)
- Session: 20261211-tsp
- By: ARCHITECT

### [V-115] Envelope point E(l1,l2,l3) (two 1/2-triangles joined by 1-paths of l_k ≥ 1 edges): the explicit law (tours A_k^m, B_k^b, each of type k with probability ε/l_k, ε = 1/(3+2H), H = Σ 1/l_k) has total mass 1, edge marginals exactly (1+ε)x, every tour inside 2x and with even degrees; 1+ε < 4/3. KNOWN: Zhong arXiv 2102.04765 Lemma 6.2 (Scholar T020). Connectivity of the tours and the lower bound 4+2H are not in Lean.
- Date: 2026-12-11
- Checked by: Lean: lean/Ouroboros/TSP/Envelope.lean (VERIFIED, no sorry, standard axioms: sum_prob, marginal, mult_le_two_mul_x, even_inner, even_corner, one_add_eps_lt); marginals also checked exactly for 512 triples by work/architect_T016_envelope_law.py
- Session: 20261211-tsp
- By: ARCHITECT

### [V-116] Crossing-form accounting with the LP in the statement: x ≥ 0 with x(δ(S)) ≥ 2 on charged cuts, y ≥ 0, Σ_{S∋e} y_S ≤ c_e on supp(x), c_e ≤ Σ_{S∋e} y_S on edges used by the tours, and a law on multisets F with E|F∩δ(S)| ≤ 2ρ on charged cuts imply E[c(F)] ≤ ρ·c·x and a tour of positive probability with c(F) ≤ ρ·c·x. δ is an abstract relation and F an arbitrary multiset (no graph, no connectivity): accounting skeleton only.
- Date: 2026-12-11
- Checked by: Lean: lean/Ouroboros/TSP/Crossing.lean (VERIFIED, no sorry, standard axioms: cost_le_crossing, two_mul_dual_le_lp, crossing_bound_lp, crossing_exists_lp)
- Session: 20261211-tsp
- By: ARCHITECT

### [V-117] Theorem E (ARCHITECT T017, session 20261211-tsp): for the half-integral subtour point E(l1,l2,l3) (two 1/2-triangles joined by three 1-paths with l_k>=1 edges, H = sum 1/l_k): rho_T = rho_CV = 2 - p*(2x) = 1 + 1/(3+2H) < 4/3. Pointwise gap of this family only (not the integrality gap for n vertices); balanced values are the Benoit-Boyd/CHP maxima; novelty of the unbalanced closed form not yet confirmed by the Scholar.
- Date: 2026-12-11
- Checked by: Complete proof (explicit law, cost, dual) read line by line by the Skeptic (T024); one missing sentence in the dual step supplied (all y>0 => cut-metric => feasible on the metric closure). Exact independent checks, work/skeptic_T020_audit.py part A: law = valid tours with marginals (1+eps)x and dual tight sets for all 216 triples in [1,6]^3; brute-force minimum tour cost = 4+2H on 10 instances incl. unbalanced. Author's script work/architect_T016_envelope_law.py.
- Session: 20261211-tsp
- By: SKEPTIC

### [V-118] Exact values (certified LB = UB in rationals): p*(G) = 5/6 for the three Q-counterexample graphs G(Gamma), Gamma = K4 (n=18), prism and K33 (n=27; non-traceable, q <= 13/27): H(1/2) and H(2/3) hold there. SK-3: min over all ordered edge pairs of ECR2(G;a,b) = 1/4 exactly on the full class of 4-regular 4-edge-connected multigraphs n = 5, 6, 7 (42 graphs, 6,726 pairs), never below. q_B >= 14/19 and q_J >= 2/3 on all 196 CV graphs C+2M N<=12 and 31 envelopes n<=13 (q_J = 2/3 exactly on 13 instances). rho_inf <= 4/3 on 3,493 cores/vertices (see C-081). R(4/3), R(3/2) certified on 15 structured instances n<=13 (500 + 788 pairs (u,d)).
- Date: 2026-12-11
- Checked by: CRAFTSMAN T020: exact rational primal + dual LP certificates in integer arithmetic (a computer-assisted proof of each value GIVEN the enumerations): work/craftsman_T020_pstar27.py (reduction to (Z, digons); 54 four-cuts by brute force over 2^26 sets; n=18 cross-checked against full enumeration of 2^19 even subgraphs), craftsman_T020_sk3.py, craftsman_T020_qB.py (agrees with SCHOLAR's independent float table on E_0, E_1, E_2), craftsman_T020_rhoinf*.py (reproduces Theorem E on the prism core for l = 1,2,3,5,10,inf), craftsman_T020_rroot_struct.py; outputs craftsman_T020_*.out. Code NOT yet audited by the Skeptic.
- Session: 20261211-tsp
- By: CRAFTSMAN

### [V-119] Hierarchical tours (VISIONARY T021): x a subtour point, root u; a tour F inside supp(x) (doubling allowed) is hierarchical w.r.t. u if F[S] is connected for every x-tight S not containing u. Gluing Lemma: for a proper tight S not containing u, a u-hierarchical tour of x/S and an s-bar-hierarchical tour of x/(V-S) using the same multiset of edges of delta(S) glue to a u-hierarchical tour of x. Addendum (SKEPTIC T029): if all 1-paths of a subdivision x^(l) of a core (x,D) have >= 3 edges and u is a core vertex, then rho*x^(l) dominating u-hierarchical tours implies rho >= rho_inf(x,D); so HT-R(rho) implies rho_inf <= rho on every core.
- Date: 2026-12-11
- Checked by: Complete paper proof reviewed by the Skeptic (T029): four cases A subset S, A disjoint S, A superset S, A crossing S (both uncrossings; F inside supp(x) is used in the crossing case); addendum: two adjacent inner path vertices are a tight set, so inner edges are never omitted and their usage is the rho_inf row. Not in Lean.
- Session: 20261211-tsp
- By: SKEPTIC

### [V-120] HERETIC T025 (session 20261211-tsp): (A) R(rho) at a root inside a 1-chain of >= 3 edges with d on one chain edge <=> (2-rho)P + (rho-1)C <= rho z for a path-tour hull point P and closed-tour hull point C of z = x minus the chain; (B) for metric c, OPT_closed(c) >= LP_path(c) for every terminal pair; (C) hence R(rho) for all (x,u,d) implies path-LP integrality ratio <= 1/(2-rho) (R(4/3) => 3/2); (D) a half-integral subtour point satisfies all blossom inequalities iff no vertex set has a support boundary of an odd number of 1-edges; (E) the ladder envelope (L rungs per ladder) is in subtour ∩ blossom for every L >= 1 and every tour has rail cost >= 4(L-1)-2 against c.x = 3(L-1), so the gap of subtour ∩ blossom has supremum >= 4/3.
- Date: 2026-12-11
- Checked by: Paper proofs reviewed by the Skeptic (T029). (B): added the two-loss case (four distinct crossing H-edges). (E): blossom feasibility for all L by (D) since the 1/2-graph is connected and spanning; subtour feasibility for all L by contracting rungs (capacity-2 path edges on a subdivided prism); machine check min cut of 2x = 4 for L=1..6: council/sessions/20261211-tsp/work/skeptic_T027_spot.py (.out). Not in Lean.
- Session: 20261211-tsp
- By: SKEPTIC

### [V-121] HT-R(4/3) and HT-R(3/2) (VISIONARY T021: rho(x-d) dominates tours hierarchical w.r.t. the root, i.e. F[S] connected for every x-tight S avoiding u) hold at every root and every extreme datum on all 531 Cook-Hougardy-Petrich vertex classes n=8,9,10 (all denominators), 12 named instances (prism, K5/2, envelopes n<=12) and the two strict N=12 points: 52,068 pairs (u,d), zero failures. Hierarchical value rho_H <= 4/3 everywhere, values {1,9/8,8/7,20/17,6/5,5/4,4/3}; on the 259 half-integral classes only 6/5 and 4/3; root-independent on 529/531 classes (exceptions n=10 #160, #219).
- Date: 2026-12-11
- Checked by: CRAFTSMAN T033: exact rational primal + dual LP certificates in integer arithmetic (a computer-assisted proof GIVEN the enumeration of tours with multiplicities <=2); certificates on disk work/craftsman_T027_htr_certs_*.jsonl(.gz); independent pure-Python verifier work/craftsman_T027_htr_verify.py passes all 52,256 lines
- Session: 20261211-tsp
- By: CRAFTSMAN
- Correction/audit (T042, T047): split 22,713 at mu=1/2 + 29,355 at mu=2/3 = 52,068. Verifier read by the SKEPTIC (T042), completeness and the flag hier checked on all 52,256 lines with skeptic_T041_htr_cover.py; the 531 instances equal the CHP lists entry by entry (craftsman_T043_review_chp_list.py, 0 mismatches). On the 259 half-integral classes rho_H is 4/3 (242) or 6/5 (17); the least odd bundle cut was not computed on any class.

### [V-122] Compactified cubic cores (2-factor at 1/2 + perfect matching at 1, every 1-edge an infinitely long chain), all 60 cores with N<=10 (any 2-factor): rho_inf = 4/3 iff a union of half-cycles has exactly 3 leaving chains (12 cores), 6/5 at the 4 Petersen-type cores, <= 5/4 otherwise; chain-root value rho*(core,e) (HERETIC T025) = 1+1/k on all 77 odd instances, <= 5/4 on the 207 even ones; compactified R(4/3), R(3/2) certified at all 4,544 core-vertex data; parity-only value = 1+1/k on 60/60 (Parity Theorem, proof in T033, not yet audited).
- Date: 2026-12-11
- Checked by: CRAFTSMAN T033: exact rational primal + dual LP certificates in integer arithmetic (computer-assisted proof of each value GIVEN the enumerations): work/craftsman_T027_corestar.py, craftsman_T027_parity.py, outputs craftsman_T027_corestar_N6-8.out, _N10.out, craftsman_T027_parity.out
- Session: 20261211-tsp
- By: CRAFTSMAN

### [V-123] Theorem M (ARCHITECT T027; inequality form SKEPTIC T035). H=F+M bridgeless cubic multigraph, x=1 on perfect matching M, 1/2 on 2-factor F, a subtour point. For a perfect matching N, F_N=(M\N)+2(M cap N)+(F\N) is an even spanning multigraph, connected iff H-(N cap F) is connected. A law on such good N with Pr[e in N]<=rho-1 on M and >=1-rho/2 on F gives rho_inf(H,M)<=rho, hence rho_CV<=rho on every subdivision of the chains; marginals 1/3 give E F_N=(4/3)x. If no edge cut of H is a matching inside F, every N is good and Edmonds gives the 1/3 law: rho_inf<=4/3. Construction (i)-(ii) is SWvZ Thm 3.2 + connectivity (known); ours is the rho_inf consequence and (iii).
- Date: 2026-12-11
- Checked by: Complete proof read line by line by SKEPTIC (T035); exact check on 278 cores / 1,972 (M,N) pairs, n<=12: work/skeptic_T034_thmM.py, .out (tour iff good in every pair; 0 violations of (iii); Petersen 0 bad, Wagner 2 bad of 7)
- Session: 20261211-tsp
- By: SKEPTIC

### [V-124] Theorem K (INTUITIONIST T032). Square core (1/2-edges = disjoint 4-cycles, 1-edges a perfect matching) with (H3): no set S whose boundary is the opposite-edge pairs of exactly two squares. Then for every c>=0 there is a Hamiltonian cycle through all 1-edges of cost <= c(M)+(1/3)sum min+(2/3)sum max over the two matchings of each square; so a law on such cycles has every 1/2-edge in [1/3,2/3], rho_inf<=4/3, OPT<=(4/3)c.x-(1/3)c(1-paths) on every subdivision. If also no three-square necklace cut, x is a convex combination of Hamiltonian cycles. Corollary K': a non-integral square vertex has a necklace cut of two or three squares. Proof: Kotzig switch L1, tree switching L2, cuts of the trail graph = necklace cuts (L3, any size k), Nash-Williams-Tutte on the doubled trail graph (L4; NWT recalled, not opened). The class is NOT inside the Hamiltonian hull: cores with cubic trail graph (K33/prism, 9 squares, n=36) have (H3) and theta*=5/9 (float LP), and are not vertices.
- Date: 2026-12-11
- Checked by: Complete proof read line by line by SKEPTIC (T035); independent code work/skeptic_T034_thmK.py, .out: (H3) by brute force = all trail graphs 3-edge-connected on 250/250 cores r<=4; L2 + cost bound in 10,000 trials on 250 (H3) cores r<=6; theta*<=2/3 on 370 (H3) cores; vertex test work/skeptic_T034_thmK_vertex.py
- Session: 20261211-tsp
- By: SKEPTIC

### [V-125] Lemma AF and Theorem U' (VISIONARY T030): a subtour point with a cyclic hierarchy (laminar tight sets of V-u, children of each set forming a path with consecutive masses 1) in which every non-singleton set has a singleton child is a convex combination of Hamiltonian cycles, each crossing every set of the hierarchy twice (arbitrary denominators; existential in the hierarchy). Theorem U in iff form (SKEPTIC T035), half-integral, hierarchy with maximal cycles (t_C=1/2 at every non-singleton non-top set): x is in the Hamiltonian hull iff the holonomy h_S=0 at every vertex-free cycle; Lemma F: h_S=1 forces rho_HT>=1+1/(k+2) for hierarchical tours of that hierarchy (NOT a bound on rho_CV). Without the maximal-cycle hypothesis h_S is undefined (T030's sentence 'the chain is deterministic' is false there).
- Date: 2026-12-11
- Checked by: Proofs read line by line and re-derived by SKEPTIC (T035), Lemma F as an argument modulo 2; hand checks: prism h=1 (rho_CV=10/9), K33 with a perfect matching at 1 h=0 (average of two Hamiltonian cycles). NOT machine-checked by the SKEPTIC; VISIONARY's own check: 300 random points, float LP, work/visionary_T027_starclass.py
- Session: 20261211-tsp
- By: SKEPTIC

### [V-126] Odd-cut bound and Theorem M (i)-(ii) on the LemmaU multigraph type (s t : E -> V; multisets m : E -> N; cut-form Connected; IsTour = even degrees + connected support). odd_cut_usage: an even multigraph has total usage (once=1, doubled=2, omitted=2) >= k+1 on a cut of k edges, k odd; odd_cut_bound: a law on even multigraphs with E[usage] <= rho on each cut edge has k+1 <= rho*k (rho_inf >= 1+1/k; parity only). matchTour_deg / matchTour_isTour_iff / matchTour_marginal / theoremM: for a perfect matching N of a cubic multigraph, F_N has degrees 2+2deg_{M∩N}, is a tour iff H-(N\M) is connected, and a law with Pr[f in N]=1/3 gives E[F_N]=(4/3)x exactly with no 1-edge omitted. NOT formalized: existence of the law (Edmonds + connectivity; false on the Wagner core).
- Date: 2026-12-11
- Checked by: Lean: lean/Ouroboros/TSP/Tours.lean (VERIFIED, no sorry, axioms propext/Classical.choice/Quot.sound; lake build Ouroboros.TSP OK). Statements quoted in T038; not yet read by a second member.
- Session: 20261211-tsp
- By: ARCHITECT

### [V-127] Two-parity lemma (HERETIC T031, Theorem 1 'only if'; Wolsey's lemma is the case a=b) CONDITIONAL on the Edmonds-Johnson theorem for the extended graph G+ (named hypothesis EdmondsJohnsonAt): if z>=0 has z(delta(S))>=1 on cuts separating a from b and >=2 on all other cuts, and |W| is even, then z >= y1 + y2 with y1 dominating a convex combination of W-joins and y2 of (W∆{b})∆{a}-joins. Accounting of Theorem 2: with c>=0, c(T) <= c.z, cheapest joins J_C, J_P: (c(T)+c(J_P)) + (c(T)+c(J_C)) <= 3 c.z. NOT formalized: Edmonds-Johnson, the converse, tree-polytope domination, tourhood of T+J, shortcutting.
- Date: 2026-12-11
- Checked by: Lean: lean/Ouroboros/TSP/TwoParity.lean (two_parity, path_plus_tour_le: VERIFIED, no sorry, standard axioms). |W| even is used exactly once (the cut S = everything). Statements quoted in T038; paper proof not yet audited by a second member.
- Session: 20261211-tsp
- By: ARCHITECT

### [V-128] Exact values (session 20261211-tsp, CRAFTSMAN T040). (a) pi*(G) of HERETIC's NB (max over tree laws of min_e Pr[e in cotree, not a bridge of it], G=2x): 13/27 on G27 (truncated prism and truncated K33, dual = uniform edge weights, law on trees with 2 cotree bridges), 1/2 on G18, 3/5 on K5/2, >= 17/32 on all 198 cores C+2M with N<=12 (= ceiling 1/2+1/2N on 141), = the cut-form q on 19 envelopes (1/2+1/(3c+11) on E(0,0,c) c=1..6, 1/2+1/(4c+26) on E(1,1,c) c=1..5, 1/2 iff min(a,b,c)>=2). (b) Necklace square cores (r squares in a ring, circular or Moebius ladder with 2r rungs): rho_inf = (4r-6)/(3r-4) = 6/5, 5/4, 14/11, 9/7 for r=3..6, both twists; lower bound PROVEN for all r (cost 1 on the 2r rail half-edges, r-2 on both chains of one link; parity of the r+1 digons after contraction). (c) Square cores: a tight set meeting a square in exactly two opposite edges is a two-square necklace cut (parity of |S|; proven); x is a vertex iff every component of the signed necklace graph is unbalanced; no square vertex satisfies (H3). (d) On C+2M cores N<=14 (1,740 cores, 13,850 cyclic (core,root) pairs, maximal hierarchy of non-crossed tight sets): h==0 at 4,726 pairs, all with rho_CV=1; some h_S=1 at 9,124 pairs, all with rho_CV>1; rho_CV=1 iff rho_inf=1 on all 1,740. (e) Two-parity lemma both directions and c(P)+c(C)<=3 LP_path: 750 instances n=5..7, 276,320 (z,c,W) triples, max ratio exactly 1 resp. 3; Lemma N: 9,959 trees of 13 graphs, value in {2/3,4/5,1}. (f) Theorem U': 600/600 generated points with an exact rational convex combination of Hamiltonian cycles.
- Date: 2026-12-11
- Checked by: Exact rational primal+dual certificates (LB=UB) or integer enumeration; scripts work/craftsman_T034_{pistar,necklace,necklace6,square_vertex,holonomy,twoparity,uprime_exact}.py with .out files; pi* certificates on disk craftsman_T034_pistar_*_certs.jsonl; reduction for G27 cross-checked on G18 against full enumeration; square criterion checked by brute-force tight sets and exact rank on 732 cores. Proofs of (b) lower bound and (c) are in T040, not yet audited by the Skeptic.
- Session: 20261211-tsp
- By: CRAFTSMAN

### [V-129] Session 20261211-tsp, compactification (write-up Theorem 3 and Proposition Mono). Subdivision Lemma (ARCHITECT T017): for a subtour point x, a set D of 1-edges and the point x^(l) with each e in D replaced by a 1-path of l_e edges, rho_CV(x^(l)) equals the LP on the core: min rho over laws on core tours (mult <= 2) with E mult_f <= rho x_f off D and E mult_e + 2(1-1/l_e) Pr[mult_e=0] <= rho on D (a 1-path is single, doubled, or doubled with one edge omitted; the hole is averaged over its position). rho_inf(x,D) := the LP with all l_e = infinity (usage: single 1, doubled 2, omitted 2). Proposition Mono (INTUITIONIST T032): rho_CV = rho_1 <= rho_l <= rho_inf, and on a subdivision-closed class sup rho_inf = sup rho_CV; so 'rho_inf <= 4/3 on all half-integral cores' IS the half-integral four-thirds conjecture in Carr-Vempala form (open; Boyd-Sebo Thm 9).
- Date: 2026-12-11
- Checked by: Complete paper proofs in T017 and T032, read line by line by the SKEPTIC (T024 for the Subdivision Lemma, T035 for Proposition Mono); exact agreement with brute force on the envelope family (work/architect_T016_envelope_law.py) and with 3,493 exact rho_inf values (work/craftsman_T020_rhoinf*.py). Not in Lean.
- Session: 20261211-tsp
- By: ARCHITECT

### [V-130] Session 20261211-tsp, structural lemmas on where 3/2 is lost (write-up Theorem 13). (1) Lemma TEJ (INTUITIONIST T023): a tour with root degree 2 is T + {us,ut} + J, T a spanning tree of V-u, J a join for odd(T) xor {s} xor {t}. (2) Parity budget: |F cap delta(S)| >= |delta_T(S)| + [S odd] for every S in V-u. (3) Lemma S: a static scheme (one join vector y for all trees, tree marginals tau) that proves R(3/2) has tau + y = w on every edge, y(delta(v)) = 1 at every vertex, tau(delta(v)) = 2 - (3/2) d_uv: no slack (static joins are stuck at 3/2; D-062). (4) No-free-lunch Lemma (HERETIC T025): a law on tours depending only on x with E c(F) <= rho OPT(c) on the costs chi^{delta(S)}, S tight (singletons included, y >= 0 on singletons), has E c(F) <= rho c.x for every metric c for which x is LP-optimal. (5) Lemma D: a half-integral subtour point satisfies all blossom inequalities iff no vertex set has a boundary in supp(x) of an odd number of 1-edges. (6) Proposition LE: the ladder envelope with L >= 2 rungs satisfies all subtour and blossom inequalities and has ratio (4(L-1)-2)/(3(L-1)) -> 4/3.
- Date: 2026-12-11
- Checked by: Complete paper proofs in T023 and T025, audited by the SKEPTIC in T029 (Lemma S and the budget; no-free-lunch with the hypothesis y >= 0 on singletons made explicit; Proposition LE feasibility extended to all L >= 2); Proposition LE feasibility and blossoms also brute-forced at n = 12 (HERETIC T025). Not in Lean.
- Session: 20261211-tsp
- By: ARCHITECT

### [V-131] Two-parity lemma (HERETIC T031): z is s-t feasible (cuts separating s,t >= 1, all others >= 2) iff for every even W, z in D(W)+D(W triangle {s,t}); corollary c(Christofides tour)+c(Hoogeveen path) <= 3 LP_path with one MST. Half-root Lemma (INTUITIONIST T039): for a tree T of V-u, (y,W) with W(delta(u))=2 dominates tours T+us+ut+J iff y(delta(S))+W(E(u,S)) >= 1 on every T-odd S.
- Date: 2026-12-11
- Checked by: Complete paper proofs re-derived line by line by the Skeptic (T042); two_parity (only-if) in Lean: lean/Ouroboros/TSP/TwoParity.lean VERIFIED, standard axioms, CONDITIONAL on one instance of Edmonds-Johnson (hypothesis EdmondsJohnsonAt, not proved in Lean); path_plus_tour_le is the accounting inequality only. Exact tests: craftsman_T034_twoparity.py (750 instances); float: intuitionist_T034_lemmaG.py (468 data).
- Session: 20261211-tsp
- By: SKEPTIC

### [V-132] Six half-integral cubic cores (N=12: three, N=14: three; CRAFTSMAN T040) have rho_inf = 4/3 exactly, attained by tours that double no 1/2-edge, yet admit no law on good perfect matchings with all marginals 1/3 (t = 1/2 or 3/7) and matching tours F_N alone give exactly 3/2. So 'rho_inf = 4/3 cores are matching cores' (FKS (i)) is false. Smallest: F = 9-cycle 0..8 + triangle 9,10,11; M = 0-9, 1-10, 5-11, 2-6, 3-7, 4-8.
- Date: 2026-12-11
- Checked by: Two independent codes. craftsman_T034_matchcensus_verify.py (exact primal+dual for t and rho_PM; read by the Skeptic); skeptic_T041_rigid6_exact.py: own enumeration, rational law with value exactly 4/3 and a 3-chain cut (odd-cut lemma) on all six; skeptic_T041_rigid6.py: t, rho_PM float, equal to the exact values.
- Session: 20261211-tsp
- By: SKEPTIC
- Correction (CRAFTSMAN T047): the six are census ENTRIES; up to isomorphism they are THREE cores: N=12, F = 9-cycle + triangle, t=1/2 (drawn three times); N=14, F = 11-cycle + triangle, t=3/7 (twice); N=14, F = 8-cycle + two triangles, t=1/2 (work/craftsman_T043_review_census_iso.py). Census: 3,742 entries = 2,277 cores up to isomorphism; 187 failures (138); 797 at 4/3 (264). The refutation is untouched (one core suffices).

### [V-133] Theorem T (HERETIC T034): on the doubled-subdivided truncation G_Gamma of a bridgeless cubic graph on m vertices every cotree has >= m/2 - 1 bridges, so pi*(G_Gamma) <= 4/9 + 1/n; and G_Gamma/2 is a subtour point for every bridgeless cubic Gamma (Skeptic T042), hence inf pi* <= 4/9 and the edge form NB(pi) cannot certify better than 38/27. Necklace(r): rho_inf >= (4r-6)/(3r-4) (CRAFTSMAN T040). Square cores: a tight set meeting a square in exactly two opposite edges has boundary = opposite pairs of exactly two squares; no non-integral square vertex satisfies (H3).
- Date: 2026-12-11
- Checked by: Paper proofs read line by line by the Skeptic (T042), collision count included; pi*(G_27) = 13/27 exact (craftsman_T034_pistar.py) equals the bound; necklace minimum tour cost 4r-6 re-derived by integer enumeration at r=3,4, both twists (skeptic_T041_rigid.py); square lemma checked on 732 cores (craftsman_T034_square_vertex.py). 4-edge-connectivity proof: single reader (Skeptic).
- Session: 20261211-tsp
- By: SKEPTIC

### [V-134] Session 20261211-tsp, statements of C-091 promoted after the SKEPTIC's closing audit T042 (those not already in V-131, V-133). (a) VISIONARY T037: Lemma G3 (tours of the two pieces at a 3-chain cut glue iff pi_A join pi_B is trivial); Theorem D ((a) rho_inf(G) <= 4/3 iff both pieces have 4/3-laws with split probabilities alpha_i + beta_i <= 1; sufficient: both sides have laws at 4/3 and in one of them the junction is free; (b) rho_inf <= rho_J <= max over pieces; (c) rho_inf(G) >= max of the pieces); Lemma C3; Theorem D_H under (H_A) (sufficient, pathwise not necessary); three-pairings lemma as a LOWER bound (an interface blind to the inner pairing costs >= 4/3; the iff for the triangle piece needs nu(empty)=0). (b) HERETIC: Lemma N; NB reduction for HALF-INTEGRAL x only (ratio 2 - 4pi/3 inside G=2x). (c) INTUITIONIST T039: Corollary 2' (tree form of R: b with b(delta(u))=2 dominates tours iff tree law + pairs (y^T,W^T) satisfying (*)); par. 2.1, 2.2, 2.4; par. 2.3 ONLY for laws whose tree part has marginals z^0 (a bound on the method, not on R(rho)); Proposition SO given Lovasz splitting-off (import not opened). (d) CRAFTSMAN T033: hierarchical odd-cut lemma; root-row lift of compactified R (the lemma, not the code rows). (e) SKEPTIC T029/T042 par. 6: hierarchy >= compactification (all chains >= 3 edges for a core root, >= 5 for a root inside a chain). (g) SKEPTIC T042 par. 3: PL* (antitone port rule, root accepts K(.,empty), vertices emit into K(.,E(v,r))) => HT-R(rho) => gap <= rho. NOT promoted (still single reader): HT(3/2) (VISIONARY T030 par. 0, proof displayed in write-up Theorem 8(d)); the (r-1)/r necklace bound (INTUITIONIST T039 par. 5); HC_0 'if' written out in T044 par. E.
- Date: 2026-12-11
- Checked by: Complete paper proofs read line by line by the SKEPTIC in T042 (a)-(d); (e) and (g) written by the SKEPTIC in T042 and read by the VISIONARY (T044, line by line) and, for (g), also the INTUITIONIST (T043, one pass). Write-up Theorems 2', 4H, 8, 9(b), 11, 12, 13, 14 and par. 9 Programme A of council/sessions/20261211-tsp/writeup.md (final version T048).
- Session: 20261211-tsp
- By: ARCHITECT

### [V-135] Session 20261211-tsp, second readings by the SKEPTIC in the last turn T049 (all were single-reader before). (a) Theorem HC0 'if' (VISIONARY T030, written out T044 par. E): x half-integral with a cyclic hierarchy satisfying (Max) (t_C = 1/2 at every non-singleton C != V-u) and holonomy h_S = 0 at every vertex-free set => x is a convex combination of Hamiltonian cycles, each crossing every set of the hierarchy twice. (b) HT(3/2) at every subtour point and root (VISIONARY T030/T044): a tree law on V-u with marginals x contains a spanning tree of every tight S not containing u; two root edges with marginals x and a join dominated by x/2 give hierarchical tours with mean <= (3/2) x. (c) Necklace bound (INTUITIONIST T039): on a ring of r squares joined by pairs of chains, a Hamiltonian cycle through all 1-edges takes the rung pair in at most one square, so every law on such cycles puts probability >= (r-1)/r on some 1/2-edge. (d) VISIONARY T044: PL*(2) holds (tree doubling; pieces with at least three vertices); at a port of four half-edges the set K4_{4/3} contains for each datum exactly one pair law, a_ij = (w_i+w_j)/2 - 1/3 with w = (4/3)(x-d); an interface that does not know which pair of half-edges leads to the root costs >= 2. (e) INTUITIONIST T043: a static join scheme (one y with y(delta(S)) >= 1 on all cuts, for all trees) in the rooted form at mass mu = 2 - 2/rho needs rho >= 3/2; the unscoped form of T039 par. 2.3 gives no lower bound on rho (it says theta <= mu, with deg_F(v) = 2 at theta = mu). (f) HERETIC T034 minimax remark in its narrowed form: for fixed x the best x-only law equals the best cost-aware rule in worst-case ratio against the subtour bound (finite tour set, compact convex cost set). (g) SCHOLAR T046 convexity remark: rho_CV(x) <= max of rho_CV over the vertices of the minimal face of x, whose supports lie in supp(x); hence a bound on Gap+ for vertices with <= n+k support edges extends to all points with <= n+k support edges. (h) Counts: the matching census has three rigid cores up to isomorphism (six entries: N=12 F=9+3 t=1/2 three times; N=14 F=11+3 t=3/7 twice; N=14 F=8+3+3 t=1/2 once) and one k=7 core with rho_inf = 20/17 (N=14, F=7+7, three entries). (i) Lean: even_cut and matchTour_deg (Tours.lean), not on the T048 command lines, have standard axioms.
- Date: 2026-12-11
- Checked by: (a)-(g): complete paper proofs read line by line by the SKEPTIC in T049 (transcript T049; write-up Theorems 8(d), 10, 12, 13, par. 3.3, par. 8, par. 9 of council/sessions/20261211-tsp/writeup.md). (h): work/skeptic_T049_iso_check.py (+.out), own isomorphism test (edges subdivided by coloured vertices, networkx GraphMatcher) on the CRAFTSMAN's certificate files; agrees with work/craftsman_T043_review_census_iso.py. (i): tools/leancheck.py lean/Ouroboros/TSP/Tours.lean --axioms Ouroboros.TSP.even_cut Ouroboros.TSP.matchTour_deg: VERIFIED, [propext, Classical.choice, Quot.sound].
- Session: 20261211-tsp
- By: SKEPTIC

### [V-136] Sturm window lemma (abstract brick under the syzygy clock; ARCHITECT T009 after SKEPTIC T007 (S4) / SCHOLAR T006): if y'' = -Omega2 * y on the closed window [a, a + pi/omega] (two-sided derivatives there) and omega^2 <= Omega2 on it, omega > 0, then y has a zero in [a, a + pi/omega]. Also the two triangle inequalities of (S3): (x+y+z)^3 <= 9(x^3+y^3+z^3) for x,y,z>0, and 3(1/a+1/b+1/c) <= (a^2+b^2+c^2)(1/a^3+1/b^3+1/c^3) for a,b,c>0. NOT yet verified: the clock itself (syzygy_clock_potential carries a sorry; what is missing is (S1), the second derivative of Delta/sqrt(I) along an L=0 solution).
- Date: 2026-12-11
- Checked by: Lean: council/sessions/20261211-three-body-ii/work/architect_T009_sturm.lean, theorem sturm_window (VERIFIED, no sorry, standard axioms); architect_T009_clock_skeleton.lean, theorems power_mean_cubes and chebyshev_sq_invcube (proven; the file as a whole is INCOMPLETE, one sorry in syzygy_clock_potential)
- Session: 20261211-three-body-ii
- By: ARCHITECT

### [V-137] First law of Newtonian periodic orbits (VISIONARY T004): along any C^1 family of relative periodic solutions q(t+T)=R_theta q(t) of the planar three-body problem, d ln T* = (L*/(2T*)) dtheta + sum_k sigma_k d ln m_k, with T*=T|E|^{3/2}, L*=L|E|^{1/2}, sigma_k=(<K_k>+<U_k>)/(2|E|), sum sigma_k = 5/2; at fixed masses dT* = (1/2) L* dtheta. Corollaries: T* constant on fixed-theta families (Kepler III for families; homographic T*=(pi/sqrt2) U sqrt(I)), every L=0 orbit is critical for T* in its rotating family (eight: kappa=dL*/dtheta=-0.06962, a local maximum), T* increases with each mass (rate 5/6 at an equal-mass choreography).
- Date: 2026-12-11
- Checked by: SKEPTIC T011 audit: the four paper proofs (T002-T005) read line by line, boundary term recomputed independently (A' = -E T' + L theta' + T<d_m L>.m'); hypotheses fixed: C^1 curve of collision-free phase points suffices, T and theta are then C^1 if continuous (IFT, away from relative equilibria), NO non-degeneracy needed (holds through folds), E<0 and virial are consequences; sign convention: R_theta counterclockwise, L = sum m (x ydot - y xdot). Exact anchors: relative equilibria (|E| = L omega/2), N=2 mass law, alpha-form mass law for N=2. Independent numerics (work/skeptic_T011_*.py, .out): alpha=0.5,1.5,1.9 two-body rosettes by mpmath quadrature (6e-10); Newton hierarchical families, unequal masses, |L*|~1, both signs (ratio-1 <= 2e-10, integrated 3e-13); mass law at fixed theta with L != 0 (5e-12); through a fold of the continuation parameter and a turning point of L* (4e-8, integrated 1e-10); through the eight's mass fold (integrated 6e-14). Lean: ONLY the algebra (architect_T003_seeds.lean first_law_scaled, intuitionist_T002_firstlaw_core.lean first_law_core; both VERIFIED, statements read: virial and first variation are hypotheses). NOVELTY (SCHOLAR T010): fixed-mass law = Henon, Celest. Mech. 15 (1977) 99 in scale-invariant form; mass terms have a two-body ancestor (Le Tiec 2015); N-body mass form, sum rule 5/2 and the 5/6 law not found in print. Corollary caveats: 'T* stationary exactly at L=0' and the 5/6 law need theta resp. m_k to be a regular parameter; turning-point principle is proven in ONE direction only (fold of L* => multiplier +1).
- Promoted from: C-093

### [V-138] Fold (area) law and D-023 (SKEPTIC T011): Moore's eight and session I's E8 counterexample D-023 (Simo's H / Hristov satellite #2, T*=9.23768275085) are two points of ONE family in the mass m3 (m1=m2=1, L=0, theta=0), joined through a fold at m3 = 1 + 4.0301e-5 (connection known: Galan et al. 2002 as quoted in SCHOLAR T010; value and identification with D-023 ours). By the first law, ln T*_D023 - ln T*_Moore = integral of s_3 d ln m3 along the family = area between the two branches of s_3(ln m3) = 1.623921e-7, and to leading order (2/3) ln(m_fold) |Delta s_3| = (2/3)(4.0300e-5)(0.00604443) = 1.623927e-7 (Archimedes' parabolic segment). General statement: at a simple fold in a mass m_k at fixed theta the two branches share the finite slope s_k in (0,5/2), T* has a 3/2-cusp, and ln T*_a - ln T*_b = int_b^a s_k d ln m_k. Also Maxwell relations from exactness of d ln T* = (L*/2T*) dtheta + sum s_k d ln m_k: d s_j/d ln m_k symmetric, d(L*/2T*)/d ln m_k = d s_k/d theta.
- Date: 2026-12-11
- Checked by: work/skeptic_T011_eight_massfold.py (.out): pseudo-arclength continuation, 80 orbits, closure <= 9e-13; measured 1.623921e-7 vs closed integral 1.623921e-7 (diff 6e-14) vs Archimedes 1.623927e-7; first law in differential form along the fold 3e-8. Maxwell: work/skeptic_T011_maxwell.py (.out), three hierarchical orbits with unequal masses, antisymmetric part <= 9e-12 (entries ~0.2), cross relation to 5e-12. Fold law itself: three-line consequence of the first law (C-093 promoted), exact in the cubic normal form. Turning-point instance: work/skeptic_T011_turning.py, family (0.3,1,2): det(1-P_red)=0 and extremum of L* coincide at theta=1.7696353 (7 digits).
- Session: 20261211-three-body-ii
- By: SKEPTIC

### [V-139] Area oscillator at L=0, all normalisations (SKEPTIC T011; oscillator itself known: Montgomery 2002, FFKOY 2004). For any positive g along an L=0 collision-free solution (any masses), z = Delta/g satisfies d/dt((g^2/I) z') = -(g^2/I) W_g z with W_g = Q + 4K/I + g''/g - I'g'/(I g), Q = sum (m_i+m_j)/r_ij^3. (a) g = I^beta: W = Q - 2 beta U/I + 4(1+beta) K_sh/I + (beta-1)(beta-1/2) I'^2/I^2; W >= 0 for all states and all masses iff -1 <= beta <= 1/2; beta = 1 (HERETIC's v = Delta/I, T008 A2) works iff the masses are equal, because Q I = 2U at the equilateral triangle for all masses and the gradient of QI-2U there vanishes iff 1/m_i + 1/m_j is the same for all pairs. (b) g = I_1 = (1/3) sum r_ij^2 (Montgomery's unit-mass inertia): W = (1/2)(I'/I - I_1'/I_1)^2 + 4 K_sh/I + 4 K_sh^(1)/I_1 + (2/(3 I_1)) sum_k m_k (b_k^3-c_k^3)(b_k^2-c_k^2)/(b_k c_k)^3 >= 0 for ALL masses, zero only on Lagrange homothety (b_k, c_k the two sides at vertex k). (c) On the homothetic Lagrange solution (any masses) the equation in the clock dtau = I dt near collapse is Delta'' = -(12/49) tau^-2 Delta (HERETIC T008), solutions tau^{4/7}, tau^{3/7}; in t with y = Delta/sqrt(I): y'' = -(2/9) t^-2 y; on the full cycle the solutions are r^2 and (1-cos u) sin u, so any solution has at most one zero in the lifetime 3 pi/sqrt2 |E|^{-3/2}.
- Date: 2026-12-11
- Checked by: Paper derivations by the SKEPTIC (T011 par. 8) plus work/skeptic_T011_heretic_checks.py (.out): sympy exact for (c), 40-digit check of the beta-family on 600 random L=0 states (residual 4e-40), F0(m)=min QI/U < 2 for six unequal triples; work/skeptic_T011_montgomery_norm.py (.out): identity and decomposition for g=I_1 on 2000 random states with random masses (1e-39), no negative value, closed form of the potential term to 2e-38, minimum over shapes = 0 at the equilateral triangle for 8 mass triples.
- Session: 20261211-three-body-ii
- By: SKEPTIC

### [V-140] Scalar syzygy clock (Lean bricks for Tsygvintsev's Thm 2.1 / council Theorem B=S): scalar_clock: real functions D,D',I,I',Q,K,U on [a,a+pi/w] with D''=-Q D+(I' D'-4 K D)/I (L=0 area equation), I''=4K-2U, I>0, I'^2<=8IK, w^2<=Q-U/I imply D vanishes in the window; plus area_accel (A0), area_kinematic (KIN, all masses, any L: 2I(u'^v')-I'D'+4KD = 2L(u'.v-u.v')), liouville_alg, clock_frequency (Q-U/I>=U^3/9, unit masses), sturm_clock, sides_cauchy_schwarz. NOT yet tied to IsNewton: the HasDerivAt bookkeeping from Newton's equations is missing.
- Date: 2026-12-11
- Checked by: Lean: council/sessions/20261211-three-body-ii/work/craftsman_T012_clock_core.lean (leancheck VERIFIED, no sorry, standard axioms); identities also exact in SymPy (council/sessions/20261211-three-body-ii/work/craftsman_T012_audit.py)
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [V-141] Area oscillator at any angular momentum (planar 3-body, all masses): y=Delta/sqrt(I) obeys y''=-Omega0^2 y + 2L(u'.v-u.v')/I^(3/2), Omega0^2=Q-U/I+6(K-I'^2/(8I))/I; and (I D'-I' D)^2+Z^2=(M/P)(2IK-I'^2/4-L^2)(I^2-4P D^2/M) with Z=2L D-I(u'.v-u.v'), P=m0 m1 m2. The L=0 syzygy clock therefore fails at L!=0 exactly through this forcing term (Lagrange relative equilibrium has no syzygy).
- Date: 2026-12-11
- Checked by: SymPy exact residual 0 (KIN, PYTH) and Lean area_kinematic; Liouville step checked with mpmath on 2000 random states to 3e-40: council/sessions/20261211-three-body-ii/work/craftsman_T012_audit.py/.out
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [V-142] Syzygy clock for Newton's equations, all positive masses (Tsygvintsev 2023, Nonlinearity 36, 6827, Thm 2.1; formalisation only, not a new result): a collision-free solution of the planar three-body problem (q'=v, v'=Newtonian acceleration at every time of the closed window, two-sided derivatives) with P=0, L=0, E<0 at the initial time has a syzygy (area = 0) in every closed window of length sqrt2*pi*Sigma(m)*|E|^(-3/2), Sigma = sum_{i<j} sqrt((m_i m_j)^3/(m_i+m_j)); 3*pi*|E|^(-3/2) for unit masses. Also in Lean: conservation of P, L, E; Lagrange-Jacobi I''=4K-2U; area equation Delta''=-Q*Delta+2*Delta_2; Tsygvintsev inequality with its L-term m0*m1*m2*M*(4*Delta*Delta_2-Deltadot^2) <= (M*L_c)^2 for every state; U^3 <= Sigma^2*Q. NOT in Lean: the count T <= n_raw*T_1 for periodic orbits; sharp constant S*.
- Date: 2026-12-11
- Checked by: Lean 4 + Mathlib, no sorry, axioms [propext, Classical.choice, Quot.sound]: lean/Ouroboros/ThreeBody/{Sturm,Newton,Clock}.lean, theorems Ouroboros.ThreeBody.Newton.syzygy_clock_explicit, syzygy_clock_unit_masses, syzygy_clock, syzygy_clock_potential, disc_le_relAngMom_sq, potential_cube_le, lagrange_jacobi, energy_const; lake build green (18362 jobs); tools/leancheck.py VERIFIED on the three files. Independent numerics of the definitions: council/sessions/20261211-three-body-ii/work/architect_T013_clock_sanity.py (.out): 160 random L=0 orbits, 4 mass triples, longest syzygy-free stretch 0.53-0.67 T_1. Certificate identities exact in SymPy: work/architect_T013_disc_certificate.py. Statement not yet audited by SKEPTIC.
- Session: 20261211-three-body-ii
- By: ARCHITECT

### [V-143] Polynomial core of Law U (VISIONARY T014). For the cubic share potential Phi = (A/2)(3x^2/2+2y^2) + B x (x^2/4 - y^2) with xi = -(3A/2)x - (3B/4)x^2 + B y^2, eta = -2A y + 2B x y: xi = -dPhi/dx, eta = -dPhi/dy; the Jacobian determinant of (x,y) -> (xi,eta) is 3(A^2 - B^2(x^2+4y^2/3)); the image of the singular circle is the deltoid xi = -e(2cos p + cos 2p), (sqrt3/2) eta = -e(2 sin p - sin 2p), e = 3A^2/(4B); on eta=0 (B>0) a solution with y=0 exists iff xi <= e and a solution with y != 0 exists iff xi > -3e; Phi(-2A/B,0) = A^3/B^2 = (2/3) e (2A/B); Jacobian determinant at (-2A/B,0) is -3 times its value at 0. This is algebra about the model, NOT a statement about the three-body problem (bridge = C-entry 'Law U, Legendre form'). Also (sympy, first order in a quartic term c4|w|^4): the ratios 3, 2/3 and -3 have no first-order correction.
- Date: 2026-12-11
- Checked by: Lean: council/sessions/20261211-three-body-ii/work/visionary_T014_umbilic_core.lean, tools/leancheck.py VERIFIED, no sorry, axioms [propext, Classical.choice, Quot.sound] (theorems xi_is_neg_dPhi_dx, eta_is_neg_dPhi_dy, jacobian_det, caustic_is_deltoid, symmetric_eight_iff, asymmetric_eight_iff, simo_excess, simo_hessian_ratio). First-order statement: work/visionary_T014_universal.py (.out).
- Session: 20261211-three-body-ii
- By: VISIONARY

### [V-144] First law of relative periodic families, DERIVED in Lean from Newton's equation in abstract form (natural mechanical system on a real inner product space, potential positively homogeneous of degree -alpha, one-parameter isometry group R with generator J): Euler identity, Lagrange-Jacobi, energy conservation, E<0 (Rolle), virial integral (2-alpha) int |v|^2 = -2 alpha E tau; scaling Noether identity d/dt[alpha<v,xi> + 2<q,eta>] = (2+alpha) dE - (2-alpha) dV for Jacobi fields; unscaled law (2+alpha) tau E' + 2 alpha E tau' + (2-alpha) L theta' = (2-alpha) int_0^tau dV; scaled law d(tau |E|^p)/ds = |E|^(p-1) (2-alpha)/(2 alpha) (L theta' - int dV), p=(2+alpha)/(2 alpha); Newton: dT*/ds = |E|^(1/2) (L theta' - int dV)/2; Kepler III for families; stationarity at L=0; Henon relation dtau/dL = -dtheta/dE and Jacobian d(tau,theta)/d(E,L) = 3 T* (dtheta/dL*)/(2 E^2) on a scaling family. REMAINING HYPOTHESES (fields of RelPeriodicFamily): variation is a Jacobi field (mixed partials for q and v), joint differentiability of Q, W at (s0, tau s0), s-differentiability at each t. NOT in Lean: instantiation to the three-body configuration space (bridge to Newton.lean IsNewton), and the identification -<dV> = sum <K_k+U_k> dln m_k (mass shares).
- Date: 2026-12-11
- Checked by: Lean: lean/Ouroboros/ThreeBody/FirstLaw.lean (leancheck VERIFIED, no sorry, axioms propext/Classical.choice/Quot.sound on first_law_newton, first_law, kepler_third, first_law_unscaled, henon_jacobian, virial_kinetic, energy_neg, euler_homogeneous)
- Session: 20261211-three-body-ii
- By: INTUITIONIST

### [V-145] Euler form of the vertical variational equation (planar 3-body, any masses, any L): a vertical variation written as a tilt zeta_i = c(t).q_i(t) obeys G c'' + G' c' - L Jr c' = 0, i.e. p = G c' satisfies p' = L Jr G^{-1} p, G = sum m q q^T the planar inertia tensor, Jr rotation by +90 deg. At L=0: p constant and c(t0+T)-c(t0) = B p with B = f.p. oint G^{-1} dt (Hadamard finite part at syzygies), the in-plane tumbling tensor.
- Date: 2026-12-11
- Checked by: Lean: council/sessions/20261211-three-body-ii/work/heretic_T016_tumbling_core.lean euler_form (VERIFIED, standard axioms; pointwise algebra from the three tilt equations); mpmath 40 digits on 300 random states, residual 6e-37: council/sessions/20261211-three-body-ii/work/heretic_T016_euler_identity.py/.out; finite part vs monodromy on the figure-eight agree to 7.5e-6: council/sessions/20261211-three-body-ii/work/heretic_T016_eight_tensor.py/.out. The HasDerivAt wrapper on Newton.lean is not done.
- Session: 20261211-three-body-ii
- By: HERETIC

### [V-146] Vertical index law, checked: on Li-Liao 2017 equal-mass L=0 orbits, the number of conjugate instants of the out-of-plane variational equation over one period (= vertical Morse index of the periodic problem) equals n_raw - neg(B), B the in-plane tumbling tensor; neg(B) is 1 or 2 on every orbit. Figure-eight: scale-invariant tumbling tensor diag(B,chi)/|E|^(1/2) has principal values -14.364051 (normal axis; equals dtheta/dL*), -3.934852 (long axis), +1.460013 (short axis).
- Date: 2026-12-11
- Checked by: numerics: council/sessions/20261211-three-body-ii/work/heretic_T016_tumbling_scan.py/.out, 694 of 695 orbits (the exception is a diverged integration), 322 of 322 among those closing to 1e-6; eight: council/sessions/20261211-three-body-ii/work/heretic_T016_eight_tensor.py/.out (18x18 monodromy, asymmetry 7e-12). Paper proof in T016 (Morse index theorem + monotone eigenvalue count), not audited.
- Session: 20261211-three-body-ii
- By: HERETIC

### [V-147] Rotating eights (Henon family, equal masses, theta in [0,5.23]): theta and L* monotone, planar indices elliptic-elliptic until a single period doubling b=-2 at theta_pd=4.70199372 (theta/2pi=0.748346, T*=8.78102200, L*=-0.50785891); no multiplier +1 anywhere; vertically stable on the whole family, c=2cos(phi_v) with phi_v/theta in [0.8943,0.8974], c touches -2 at theta=3.5006108 without instability; lim phi_v^2/theta^2 = det(1-kappa n) = 0.799863 at the eight.
- Date: 2026-12-11
- Checked by: Numerics (T017): exact tangent map of LogH/Yoshida-8 integrator, 91 orbits by pseudo-arclength continuation, residual <=2e-11, first law to 4e-7; integrator validated on the eight (nu1=0.008422725, nu2=0.298092529 vs Kapela-Simo), symplectic defect 2e-12; limit measured 0.799862, equals HERETIC T016 (T4) independently. Files council/sessions/20261211-three-body-ii/work/craftsman_T013_roteight*, craftsman_T013_vertical.out. Not a proof.
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [V-148] Stability window of the isosceles eight (m1=m2=1, theta=0): elliptic-elliptic exactly for 1-1.208903e-4 < m3 < 1+4.030058e-5. Upper edge = fold (a=2 at the fold to 2e-11, T*=9.237991113); lower edge = symmetry-breaking pitchfork with no fold (T*=9.236748764); the pitchfork branches pass m3=1 at the D-023 orbit (T*=9.237682750845, a=2.00838774, b=-0.58895540). Edge ratio 2.99996 in ln m3 and (a_D023-2)/(2-a_Moore)=2.9956, both predicted 3 by the elliptic umbilic.
- Date: 2026-12-11
- Checked by: Numerics (T017): continuation in m3 with Floquet indices on 401+601 orbits, residual <=3e-12, branch switch by null vector; D-023 identification Delta T*=7e-12, Delta a=4e-11; reproduces SKEPTIC T011 fold and VISIONARY T014 edges from an independent continuation. Files council/sessions/20261211-three-body-ii/work/craftsman_T013_massfold.out, craftsman_T013_massfam_*.json. Not a proof.
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [V-149] Sofia catalogues (sat821, chor462): the published 'stable' flag agrees with my Floquet indices on all 1,283 entries (0 hard disagreements; flag=1 entries are S or marginal, flag=0 entries U or marginal at tolerance 1e-3). After deduplication at 14 digits: 604 satellites with 25 stable (4%), 334 choreographies with 57 stable (17%). Among Poincare-Birkhoff twin doublets (|dT*/T*|<1e-9: 63 pairs; <2e-8: 126) no pair has both members elliptic-elliptic.
- Date: 2026-12-11
- Checked by: Numerics (T017): Floquet census with symplectic-defect gate 1e-6, all 1,283 resolved. Files council/sessions/20261211-three-body-ii/work/craftsman_T013_census_sat.jsonl, _chor.jsonl, craftsman_T013_census_sofia.out, craftsman_T013_twins.out.
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [V-150] Square law: if an orbit has a forward symmetry of order d then P_red=Q^d and each index is a=2T_d(alpha/2) of an index alpha of Q; for d=2, a=alpha^2-2>=-2, so classes with a half-period forward symmetry have no inverse-hyperbolic (real < -2) index; for d=3, alpha^3-3alpha=-2 iff alpha=1 or alpha=-2.
- Date: 2026-12-11
- Checked by: Lean: council/sessions/20261211-three-body-ii/work/craftsman_T013_index.lean (VERIFIED by tools/leancheck.py, no sorry: square_index, square_index_ge, cube_index, cube_index_eq_neg_two, trace identities) for the algebra; the reduction P_red=Q^d is a standard argument, not formalised. Census check (T017): real index < -2 in 0 of 584 real indices of resolved Li-Liao class-I orbits (d=2; min -1.9998) versus 115 of 412 in class II (d=1).
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [V-151] Bridge: the first law as a Lean theorem about Newton's planar three-body equations (ARCHITECT T019). In mass-weighted coordinates x_i = sqrt(m_i) q_i on Config = PiLp 2 (Fin 3 -> C), V = -U: (1/2)|x'|^2 = K, energy = K-U, <v, J x> = L = sum m_i q_i ^ v_i, -grad V = Newtonian force (Frechet derivative at collision-free configurations), V homogeneous of degree -1; so a collision-free IsNewton solution on R with positive masses is an IsSolution of FirstLaw.lean (isSolution_of_isNewton). Consequences for relative periodic three-body solutions q(tau)=e^{i theta}q(0), v(tau)=e^{i theta}v(0): E<0; virial int_0^tau 2K = 2|E|tau; sum rule sum_i int_0^tau (K_i+U_i) = 5|E|tau (shares add to 5/2). Families, fixed masses (NewtonFamily.first_law): E<0 and d(tau|E|^{3/2})/ds = (1/2)|E|^{1/2} L theta' (Henon 1977, scale-invariant form); unscaled 3 tau E' + 2 E tau' + L theta' = 0; Kepler III for families; stationarity at L=0. Families with varying masses (NewtonMassFamily.first_law): d(tau|E|^{3/2})/ds = (1/2)|E|^{1/2} ( L theta' + sum_i (m_i'/m_i) int_0^tau (K_i+U_i) dt ), K_i+U_i = m_i|v_i|^2/2 + sum_{j!=i} m_i m_j/r_ij, i.e. V-137 with the shares s_i = <K_i+U_i>/(2|E|); five_halves: uniform mass scaling at fixed theta gives (T*)' = (5/2) T*. REMAINING HYPOTHESES (fields of NewtonFamily / NewtonMassFamily): s-differentiability of positions and velocities at each time, the Jacobi equation xi'=eta, eta'=DF(q).xi (+ a_mu(q) when masses vary), joint differentiability at (s0,tau(s0)); all follow from C^1 dependence of the flow on data, not formalised. The energy derivative and the s-derivative of the acceleration are derived, not assumed. No instance of a family (or of a relative periodic solution) is constructed in Lean.
- Date: 2026-12-11
- Checked by: Lean: lean/Ouroboros/ThreeBody/Bridge.lean (877 lines; leancheck VERIFIED, no sorry, axioms propext/Classical.choice/Quot.sound on isSolution_of_isNewton, energy_neg_of_relPeriodic, virial_of_relPeriodic, NewtonFamily.first_law, NewtonFamily.kepler_third, integral_massDeltaV, sum_integral_shareEnergy, NewtonMassFamily.first_law, NewtonMassFamily.five_halves); lake build green with FirstLaw and Bridge imported in lean/Ouroboros/ThreeBody.lean. Statement check, exact (SymPy, symbolic in m and mu): on the circular Lagrange solutions the mass form holds with residual 0 for arbitrary masses and mass increments (tests the per-body distribution), the fixed-mass law with s=tau, theta=omega tau holds, virial and sum rule hold: council/sessions/20261211-three-body-ii/work/architect_T019_lagrange_share_check.py/.out. Statements not yet read by a second member.
- Session: 20261211-three-body-ii
- By: ARCHITECT

### [V-152] Gap form of the syzygy clock (corollary of V-142, Lean): a collision-free solution of the planar three-body problem on [a,b] with P=0, L=0, E<0 (read at a) and no syzygy in the open interval (a,b) has b-a <= sqrt2*pi*Sigma(m)*|E|^(-3/2) (unit masses: 3*pi*|E|^(-3/2)). Theorems syzygy_gap_le, syzygy_gap_le_unit, IsNewton.mono. The count T <= n*T1 for periodic orbits is still not formalised.
- Date: 2026-12-11
- Checked by: Lean: council/sessions/20261211-three-body-ii/work/skeptic_T020_gap.lean (leancheck VERIFIED, no sorry, axioms propext/Classical.choice/Quot.sound); imports Ouroboros.ThreeBody.Clock
- Session: 20261211-three-body-ii
- By: SKEPTIC

### [V-153] Exact exception clause of the square law (CRAFTSMAN T017, V-150): for mu in C nonzero, if the index a = mu^2 + mu^-2 of a square is real and a < -2 then Re mu = 0 (square_index_lt_neg_two); if Re mu != 0 and the index is real then a >= -2; mu = i r gives a = -(r^2+r^-2) <= -2. Hence for P_red = Q^2 with Q real symplectic 4x4: a real index below -2 occurs only as a double index a = b (quadruplet of Q on the imaginary axis; explicit example: quarter turn times scaling, a=b=-2.2817 at r=1.3); a simple real index is >= -2. Also: the collision a=b at alpha_1 = -alpha_2 is harmless (Q has distinct eigenvalues mu, -mu and stays elliptic).
- Date: 2026-12-11
- Checked by: Lean: work/skeptic_T020_square_exception.lean (VERIFIED, standard axioms). Numerics work/skeptic_T020_linalg.py/.out: 800,000 random Sp(4,R) matrices, 0 real indices of Q^2 below -2 (control without squaring: 216,902); alpha_1=-alpha_2: 1 complex pair in 200,000 perturbations (round-off, |Im a|=2.6e-8) vs 64,843/100,000 for alpha_1=alpha_2 with opposite Krein signs
- Session: 20261211-three-body-ii
- By: SKEPTIC

### [V-154] Law K (C-100) audited (SKEPTIC T020). (i) PROVEN: with S=span(X_H,X_J), C=S^omega, N induced by Mhat-1 from TZ/S to C, in any basis (X, D, w) with omega(X_a,D_b)=delta_ab the matrix of N is [[b,u],[l,P_red-1]]; det N = det B det(P_red-1) with B = b - u (P_red-1)^-1 l the Schur complement = matrix of d(tau,theta)/d(E,L) on the family tangents (exists iff P_red-1 invertible); det N has no free sign (Gram determinant of omega in that basis is det omega|_w). With FirstLaw.henon_jacobian this is Law K (i). (ii) LEMMA (regularising the symmetry block): adding eps*f to H, f>=0 vanishing to first order on the orbit and (tau,R_theta)-equivariant, det(Mhat_eps - 1) = eps^2 det(G) det(N) + O(eps^3), G = Gram matrix int D^2 f(X_a,X_b) dt > 0 unless relative equilibrium. With the classical Hill formula sign det(P-1) = (-1)^(n+ind) this gives sign H = (-1)^(n+ind), no calibration (theta=0: agrees with Bolotin-Treschev Cor. 6.4 as read by SCHOLAR T018; theta != 0 believed via the rotating frame, not audited). Corrections: K3/K4 are about even index, not minimisers (the eight has planar index 2); (K1) needs kappa finite.
- Date: 2026-12-11
- Checked by: Complete paper proof written in T020 par. 2 and reviewed by the Skeptic; numerics work/skeptic_T020_linalg.py/.out: 6 random symplectic 8x8 matrices fixing two omega-orthogonal vectors, det N/(det B det(P_red-1)) = 1.000000000000, det(Mhat_eps-1)/(eps^2 det G det N) -> 1 (worst trial 3.09, 1.21, 1.02 at eps=1e-2,1e-3,1e-4). Hill formula itself is cited, not re-proved
- Session: 20261211-three-body-ii
- By: SKEPTIC

### [V-155] Law K sign form (C-100 (ii), K3) tested on catalogues: sign(2-a)(2-b) = -(-1)^ind * sign(chi*) holds on 835 of 835 gated L=0 periodic orbits (1,264 distinct processed: Li-Liao 389, Sofia sat 821, chor 462 entries); cells (even,-):385, (even,+):64, (odd,-):309, (odd,+):77, forbidden cells all 0. ind = planar Morse index at fixed period (theta=0). Among 95 gated stable orbits: 80 (even index, chi*<0), 15 (odd index, chi*>0), 0 forbidden. Directly: sign det beta, beta(u,v)=omega((M-1)u,v) on V/ker(M-1), equals (-1)^ind and -eps*sign(chi*) on 173 of 173. Planar Morse indices: figure-eight 2 (double negative eigenvalue, purely non-choreographic directions), I.B_1 9.
- Date: 2026-12-11
- Checked by: Numerical check (a statistical test on catalogues, not a proof): Morse index theorem count (conjugate instants by sign changes of det dq(t)/dv(t0) + neg of the broken-Jacobi-field form Q), three base points per orbit; validated by brute-force discretised Hessian (eight: 2; I.B_1: 9 after refinement to N=26845, a slow zero mode mimics a 10th negative direction on coarse grids) and by the iterate formula up to index 1092. Scripts work/craftsman_T018_morse*.py, _hill.py, outputs _morse_summary.out, _hill.out. Gates: index equal at 3 base points, |q|>1e-4, chi* to 1%, no index within 1e-4 of +2; 56 orbits with base-point disagreement all have a Q eigenvalue < 1e-3.
- Session: 20261211-three-body-ii
- By: CRAFTSMAN
- Note (CRAFTSMAN, T031, after SKEPTIC T026 par. 1): the parity of the index computed here is (-1)^(neg S) * sign det B(T), a function of the monodromy M alone, so '835 of 835' tests Law K (i) and the code, not the parity statement (ii). Indices that do not use the monodromy: see the T031 entries (D-023, inertia count).

### [V-156] Tumbling law T3/T4 (HERETIC T016) confirmed numerically on two orbits. Eight, long axis (b*=-3.934852, middle): T* curvature -0.063535 (pred -0.063535), real multiplier exp(1.9062 theta) (pred 1.9063). Eight, short axis (b*=+1.460013): curvature +0.171230 (pred +0.171231), elliptic angle 6.329 theta (pred 6.328). I.B_1, in-plane axes b*=-4.033476 (extreme): -0.061982 / elliptic 1.3687 theta; b*=-2.112169 (middle): -0.118369 / exp(2.4508 theta) (pred 2.4503). T4: I.B_1 2-c = 1.58040 theta^2 (pred 1.5804); I.A_187 -0.6289, I.B_44 -0.0176, I.A_152 -0.468 (born vertically unstable). The long-axis family of the eight is P12: it reaches Lagrange at theta = 2 pi (T*-T*_L = 1.97e-4, max r/min r = 1.00008 at 2pi-theta = 1.9e-4; height ~ sqrt(2pi-theta)); unstable throughout, multiplier -> exp(pi sqrt 2) = 85.0197; first law on the spatial family: (1/2) int L* dtheta = T*-T8* to 7e-9. Short-axis family (Gamma_2): elliptic until a Krein collision at theta_K in (0.578, 0.579) (theta_K/2pi = 0.0921, CFM's 0.092); passes -1 at theta = 0.4585 with no period doubling.
- Date: 2026-12-11
- Checked by: Numerical check (4-6 digits agreement with the predictions at theta = 0.02): spatial three-body Newton continuation with 18x18 tangent map (DOP853), residuals < 1e-12; principal axes from the monodromy. work/craftsman_T018_spatial.py, _spatial_run.py, _spatial_run2.py, _spatial_refine.py, _P12_end.py, _T4_IB1.py; logs craftsman_T018_spatial_*.log, .out. Pitfalls: the eight's long axis is 14.07 deg off the x-axis in Suvakov's initial condition; Newton needs the rows J_perp = 0 (singular values O(theta^2)).
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [V-157] C-103 (stability lives in class I, Li-Liao 695) is not an artefact of the near-collision gate: among well-separated resolved orbits (rmin*|E| >= 1e-2) 7 of 38 class-I orbits are robustly stable and 0 of 56 class-II (Fisher exact p = 1.2e-3). Unresolved orbits: 86 class I, 106 class II, all with rmin < 5.3e-4. The square law explains only part: 28 of 208 class-II orbits are unstable solely through an index < -2; the upper index exceeds 2 on 72% of class II against 40% of class I. Catalogue search bias is not tested.
- Date: 2026-12-11
- Checked by: Numerical check (stratified counts on the T017 Floquet census; a statement about this catalogue, not a law): work/craftsman_T018_bias.py (.out) on craftsman_T013_census_liao(.jsonl, _redo.jsonl).
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [V-158] Law K (i), linear algebra, in Lean (lean/Ouroboros/ThreeBody/LawK.lean, 53 theorems). Lemma A: in an adapted frame (X_a; Y_a; w_i) of a map M preserving an alternating form and fixing isotropic X_a, M-1 kills S and lands in C=S^omega; tangent block B symmetric (Henon's relation = symplecticity); H := det N = det B det(P_red-1) for tangent duals, Schur form for arbitrary duals; H is the same in every adapted frame with the given X (det_hillMatrix_indep); det beta = H det omega|_w. Law K (i): with Y_E, Y_L the tangents of a scaling family, the first law follows (not assumed) and det(1-P_red) = -(2E^2/3T*) H dL*/dtheta (lawK, via FirstLaw.henon_jacobian). Scaling form (no two-parameter family, no calculus): given Z with (M-1)Z = c X_H, Y_E = (Z - L Y_L)/e, (M-1)Y_L = -tau_L X_H + theta_L X_J: e tau_L = L theta_L and H = (c/e) theta_L det(P_red-1); Newton c=-3tau, e=-2E (lawK_scaling, lawK_isoenergetic; scaling_vector_of_family shows the family form is a special case). Hill brick (CRAFTSMAN T021): M-1 factorisation, det(M-1) = (-1)^n det B det S, kernel, S symmetric for symplectic M, block-triangular Gram of omega((M-1)u,v), sign (-1)^{r+neg} / det B. HYPOTHESES, not formalised: that a Newton orbit supplies the frame, the scaling vector and the family tangent (flow differentiability); part (ii) needs the Morse index theorem and det omega|_w > 0.
- Date: 2026-12-11
- Checked by: Lean: lean/Ouroboros/ThreeBody/LawK.lean (VERIFIED, no sorry, standard axioms on 25 named theorems; lake build green, 18370 jobs). Numerical reading of the statements: work/architect_T022_lemmaA_check.py (.out), residuals <= 3e-12 relative. Witness of consistency only in the model C/S = 0 (lawK_hypotheses_consistent).
- Session: 20261211-three-body-ii
- By: ARCHITECT

### [V-159] Computer-assisted certificate for Moore's figure-eight (equal masses, Newton, period fixed exactly T=6.32591398): unique zero of the T/12 reversor boundary problem in a box of radius 2.94e-39 (Krawczyk); enclosures E=-1.2871419960287911178727624102, T*=9.2376812507245496961702104424, planar indices a=1.997199964184076777030498755(4e-28), b=-0.595193335037425897369939443, chi*=dtheta/dL*=-14.36405130590127019112048363(8e-27), kappa=-0.0696182420059418712666476854, tumbling tensor B*=diag(+1.4600127764692630555300545035170, -3.9348515313551817621524487540837) (errors below 5e-32); hence chi* < b_long < 0 < b_short (signature (-,-,+), middle axis = long axis Ox), bordered 12x12 matrix invertible, ker(M-1)=span(X_H,X_J). Derived: K_n=(1-b_s/chi)(1-b_l/chi)=0.799862109580287945933914291, sqrt=0.894350104590080509224; long-axis exponent 1.906283135726852813; short-axis angle 6.328381074725190322. Rounding and ODE remainders rigorous (Arb balls, interval Taylor order 40 with a-priori enclosure); the Python code itself is not formally verified.
- Date: 2026-12-11
- Checked by: work/visionary_T022_eight.py + visionary_T022_rig.py (python-flint/Arb, 512 and 448 bits, two runs with different step/order: all 20 intervals overlap, visionary_T022_post.out); self-test on the exact circular Lagrange orbit (visionary_T022_selftest.out); agrees with HERETIC T016, CRAFTSMAN T017/T021 and Kapela-Simo's printed multipliers; last-mile inequalities and the birth lemma in Lean: work/visionary_T022_tumbling_order.lean (VERIFIED, standard axioms); certificate: work/visionary_T022_certificate.json, _alt.json
- Session: 20261211-three-body-ii
- By: VISIONARY

### [V-160] Law K (i), numerical check of the closed form WITH the canonical normalisation (T024): H* = (2E^2/(3T*)) det[beta(e_i,e_j)]/mu(e)^2, beta(u,v)=omega((Mhat-1)u,v) on V/span(X_H,X_J), mu = omega^n/n!(X_H,X_J,e), equals -det(1-P_red) dtheta/dL* with ratio 1.000000 on 10 of Henon's rotating eights (theta 0..4.89, L != 0; H* = 0.104378 at the eight); the differential form det(1-P_red) dtheta = -H* dL* holds through the L* turning point of the hierarchical (0.3,1,2) family (H* = 6.75 finite and positive there, Delta changes sign). Twisted Morse index (loops q(t+tau)=R_theta q(t), no symmetry) = 2 on 8 rotating eights (theta up to 3.81) and on 8 hierarchical orbits on both sides of the turning point, with det beta > 0: sign H = (-1)^ind at theta != 0 with P_red 4x4 (even index only). Hill parity sign det(M-1) = (-1)^(n+ind) for random periodic Lagrangians with a term <Q(t) xi, xi'>: 60/60; with a one-dimensional kernel, sign det beta|V/K = (-1)^(n-1+ind): 30/30; sign det B(tau) = (-1)^#conj and ind = #conj + neg S: 40/40.
- Date: 2026-12-11
- Checked by: numerics: work/intuitionist_T022_beta_sign.py (.out), intuitionist_T022_twisted_index.py (_A.out, _B.out), intuitionist_T022_hill_gyro.py (.out), intuitionist_T022_hill_gyro2.py (.out); variational equations DOP853 rtol 1e-12; Hessians at two grid sizes
- Session: 20261211-three-body-ii
- By: INTUITIONIST

### [V-161] Tumbling law, Lean core (lean/Ouroboros/ThreeBody/Tumbling.lean, 39 theorems). (T1) on IsNewton solutions, any masses, any L: a vertical variation of three bodies with fixed centre of mass is a tilt zeta_i = c.q_i in exactly one way off syzygies (tilt_existsUnique); p = G c' obeys p' = L Jr c' (tiltMom_hasDerivAt), p + L Jr c is conserved (tiltAngMom_hasDerivAt), p constant at L=0 (tiltMom_const); det G = (m0 m1 m2/M) Delta^2 (inertiaDet_eq). Residue identity at a syzygy q_i = s_i n with sum m_i s_i = 0: Gdot*Deltadot - Deltaddot*G = L (n b^T + b n^T), b = s0(v1-v2)+s1(v2-v0)+s2(v0-v1), so the double pole of G^-1 has residue proportional to L and none at L=0 (syzygy_residue, syzygy_no_residue). Linear algebra of the birth theorem: tumbling tensor symmetric also with a period shift, and the shift vanishes (tumbling_symm_energy, period_stationary); zeros of (B j) x j are the principal axes (eulerField_eq_zero_iff); exactly one axis has det E < 0 (exactly_one_middle); middle axis has a real positive exponent robustly (pos_root_of_det_neg), extreme axes none (no_real_root_of_disc_neg) and a non-real member of a reciprocal real pair has modulus 1 (norm_eq_one_of_reciprocal_pair); intermediate_period; vertical_birth_pos_iff (T4). Statements about matrices/forms for Steps 5,6,8; the link to the flow is the paper proof of T025.
- Date: 2026-12-11
- Checked by: Lean: lean/Ouroboros/ThreeBody/Tumbling.lean (VERIFIED, no sorry, axioms propext/Classical.choice/Quot.sound on 16 named theorems; lake build green, 18370 jobs)
- Session: 20261211-three-body-ii
- By: HERETIC

### [V-162] In-plane tumbling tensor as a contour integral in complex time, checked on the equal-mass figure-eight: B = int_0^T Iin(t + i eta)^-1 dt (Iin = I*1 - G, in-plane inertia block) is independent of eta (0.04, 0.08, -0.08, 0.15: differences <= 3.1e-10), real (max |Im| 3e-11), symmetric, with eigenvalues b* = -3.93485153 (axis (0.970004, 0.243088), long) and +1.46001278; residues of Iin^-1 at the six syzygies <= 1.2e-12. Agrees with the 18x18-monodromy values of T016 (-3.934852, +1.460013) and with VISIONARY's interval enclosure V-159 (-3.93485153135..., +1.46001277646...). So the Hadamard finite part of T016 equals the shifted-contour integral, as Lemma 2 of T025 proves.
- Date: 2026-12-11
- Checked by: numerics, 9 digits: work/heretic_T022_contour.py (.out), DOP853 rtol 1e-13 in complex time, orbit polished to closure 4e-13; residues by circles of radius 0.05; three independent methods agree (monodromy T016, interval enclosure V-159, contour)
- Session: 20261211-three-body-ii
- By: HERETIC

### [V-163] Bridge.lean first laws are non-vacuous: NewtonFamily and NewtonMassFamily are inhabited in Lean. Euler collinear circular solution (masses 4/5 at -e^{it},0,e^{it}) is a solution of IsNewton on univ; NewtonFamily witness q_s(t)=q(t+s), tau=theta=1+s, xi=v, eta=a (theta'=1, L=8/5, E=-4/5); NewtonMassFamily witness m(s)=(4/5)(1+s)^2, q_s(t)=c e^{i(1+s)t}, tau=1, theta=1+s, mu_i=8/5, xi=t i q, eta=i q - t q (jac2 with nonzero mass term). Conclusions agree with hand computation. Limit: both witnesses are rigid rotations; no non-rigid instance.
- Date: 2026-12-11
- Checked by: Lean: council/sessions/20261211-three-body-ii/work/skeptic_T022_witness.lean (leancheck VERIFIED, standard axioms on isNewton_E, newtonFamily_E, first_law_E, newtonMassFamily_M, first_law_M)
- Session: 20261211-three-body-ii
- By: SKEPTIC

### [V-164] Index law for a Lagrangian frame (S1 of SCHOLAR T018 with empty reduced system; contains HERETIC (T2) and the rosette case; n=1 is the oscillation theorem for Hill's equation): Jacobi equation of a T-periodic solution of a natural Lagrangian system on R^n with n T-periodic solutions w_a of pairwise zero Wronskian spanning ker(M-1); X=(w_1|..|w_n). Then zeros of det X have exact order dim ker X, total order nu per period is even, b = omega((M-1).,.) on V/K equals f.p. oint (X^T X)^{-1} dt, and if det b != 0: ind + neg(b) = nu (ind = Morse index on T-periodic loops; omega(u,v)=xi_u.pi_v-pi_u.xi_v). Fails as equality at degenerate b (Kepler: ind 0, neg b 1, null b 1, nu 2).
- Date: 2026-12-11
- Checked by: Proof on paper by SKEPTIC (T026 par. 2.2; eigenvalue flow of F=X^{-1}Y, same argument as (T2) audited in T020; not yet read by a second member). Numerics: 14 of 14 closed rosettes of -r^-alpha (alpha=0.2,0.5,1.5,1.8), index by conjugate instants, b from monodromy; 3 indices (9,7,2) confirmed by brute-force Hessian on 3 grids: work/skeptic_T022_S1_rosette.py/.out
- Session: 20261211-three-body-ii
- By: SKEPTIC

### [V-165] Proposition S (SCHOLAR T018), integer form ind_red = ind + neg(b), checked with a non-empty reduced system and Condition A' holding: planar body in U = a r^p/p + (eps/2)cos(2 pi t/T) r^2 (rotation the only symmetry, L != 0), T-periodic orbits; planar index from the 4x4 flow, reduced index from the radial equation, b from ker(M-1)^2: 18 of 18 (7 with b>0 and difference 0, 11 with b<0 and difference 1), p in {-1.5,-1.2,-0.8,-0.5,0.5,1,3,4,6}, indices 0..15. Convention omega(u,v)=xi_u.pi_v-pi_u.xi_v, b(u,u)=omega((M-1)u,u).
- Date: 2026-12-11
- Checked by: Numerics: work/skeptic_T022_propS_forced.py/.out (closure <= 1e-13). Proof status: SCHOLAR's two-line algebra checked; rests on Bolotin-Treschev Thm 6.3 (not audited) or on SKEPTIC's sketch (ind h = ind(h_red + D^T Gbar^{-1} D), S = Gbar + D h_red^{-1} D^T), not audited
- Session: 20261211-three-body-ii
- By: SKEPTIC

### [V-166] Hill parity lemma with the degeneracy kept (proves Law K (ii) modulo the Morse index theorem): for a monodromy M=[[A,B],[C,D]] in (xi,pi) on R^{2n} with det B != 0, S = C+(D-1)B^{-1}(1-A) symmetric, k = dim ker S: ker(M-1) = {(xi, B^{-1}(1-A)xi): S xi = 0} and sign det of beta(u,v)=omega((M-1)u,v) on V/ker(M-1) equals (-1)^{n-k} (-1)^{neg S} sign det B = (-1)^{n-k+ind}. Planar N-body, centre of mass removed: n=2N-2, k=2, so sign H = (-1)^ind.
- Date: 2026-12-11
- Checked by: Audited by SKEPTIC T026 par. 1: algebra re-derived; two steps supplied (det B has a zero of exact order = multiplicity at a conjugate instant; second variation of a broken Jacobi field = xi^T S xi); beta is not symmetric, only sign det is used; needs det B(T) != 0 and ker(M-1) = symmetry plane. Numerics: 39,994 random symplectic matrices, n<=5, all (n,k): 0 violations (work/skeptic_T022_parity.py/.out). NOTE: the census 835/835 (V-155) is not evidence for the parity: the computed parity of ind is sign det B(T) * (-1)^neg S, a function of M alone.
- Promoted from: C-107

### [V-167] Lemma T and the tangent form of Law K (i) in Lean (lean/Ouroboros/ThreeBody/LawK.lean Part 3b, ARCHITECT T028; statement INTUITIONIST T024). AdaptedFrame.lemmaT: in an adapted frame (X_a; Y_a; w_i) with arbitrary duals, for ANY vectors y_c with (M-1) y_c = sum_a B_ca X_a and pairing matrix Pi_ac = omega(X_a, y_c): det N * det Pi = det B * det(P_red - 1), no invertibility hypothesis, any commutative ring (proof: one matrix identity N [[Pi,0],[gamma,1]] = [[B^T,u],[0,P_red-1]], gamma = w-coordinates of y; no case split). lawK_tangent: with y = (z', Z): H (E' L + 2 E L') = 3 tau theta' det(P_red - 1). lawK_tangent_scaled: det(1-P_red) theta' = -(2E^2/(3 T*)) H (L*)' along any differentiable curve (T* = tau(-E)^{3/2}, L* = L sqrt(-E), dim C/S even). lawK_arrow: if (theta', L*') != 0 then (H*, -Delta) = g (theta', L*') and g = 0 iff H* = 0 = Delta. lawK_turning_points: (K1) both kinds. AdaptedFrame.hill_det_tumbling: fixed vectors X_H and X_a (a in rho), scaling vector Z, duals Y_r with (M-1) Y_r = sum_a BB_ra X_a: H e = c det BB det(P_red - 1), i.e. for Newton at J=0 in space H_spatial = (3 tau/2E) det BB Delta. Also in the library: EightCertificate.lean (VISIONARY's T023 file + Certificate.enclosure: the printed 30-digit table implies the 15-digit Enclosure; Enclosure.exists_eigen; Enclosure.tumbling_order: chi < b_long < 0 < b_short, long axis middle (det E < 0), normal and short extreme, via Tumbling.axis_det_neg_iff / vertical_birth_pos_iff; long_axis_hyperbolic; intermediate_period; birth_long_value -3.63392 < K_l < -3.63391; birth_short_value 40.0484 < K_s < 40.0485) and Witness.lean (SKEPTIC's T026 witness, namespace renamed). Hypotheses of all of these are linear algebra / numbers: nothing about a flow is proved.
- Date: 2026-12-11
- Checked by: Lean: lake build green (18374 jobs); tools/leancheck.py VERIFIED with axioms [propext, Classical.choice, Quot.sound] on lemmaT, lawK_tangent, lawK_tangent_scaled, lawK_arrow, lawK_turning_points, hill_det_tumbling, Certificate.enclosure, Enclosure.exists_eigen, Enclosure.tumbling_order, only_long_axis_middle, long_axis_hyperbolic, intermediate_period, birth_long_value, birth_short_value, Certificate.tumbling_order, BirthLemma.birth_limit, Witness.isNewton_E, newtonFamily_E, newtonMassFamily_M. Numerical reading of lemmaT conventions: work/architect_T028_lemmaT_check.py/.out (12 random symplectic maps with arbitrary duals, generic and singular pairings, worst relative residual 3.7e-14; 2x2 determinants and d(L sqrt(-E)) by SymPy). Not yet read by a second member.
- Session: 20261211-three-body-ii
- By: ARCHITECT

### [V-168] Lifted tilt modes on Henon's rotating eights: the two zero modes of the eight's vertical Hessian become eigenvalues lambda (mass-weighted L2) with lambda/theta^2 -> generalised eigenvalues of (B_rot^{-1} - kappa) c = lambda (oint G dt) c, G = sum m q q^T, kappa = 1/chi. Predicted (-0.01413595, +0.59431697); measured at theta=0.0099: (-0.0141360, +0.5942882), Richardson to theta=0: (-0.014136, +0.594317). Vertical index 5 (nullity 2) at the eight and 6 on ten rotating eights (theta 0.0099..0.856). B recomputed from the vertical monodromy in the (c,p) chart off a syzygy: b* = -3.93485153, +1.46001278. Real-number algebra of the joint of Law K and the tumbling law in Lean: hill_product, tumbling_sign_of_indices, tumbling_neg_iff_curv, tumbling_factor_curv, one_saddle_axis, lefschetz_axes.
- Date: 2026-12-11
- Checked by: work/intuitionist_T027_vertical_lift.py/.out (roots of det(V_lambda - 1), DOP853 rtol 1e-12; index by conjugate instants + neg S and by a grid Hessian N=1500,3000); Lean: work/intuitionist_T027_joint.lean, tools/leancheck.py VERIFIED, axioms [propext, Classical.choice, Quot.sound].
- Session: 20261211-three-body-ii
- By: INTUITIONIST

### [V-169] Morse indices in space of the families born from a planar L=0 orbit (twisted loops q(t+tau)=R q(t), fixed tau and R, no symmetry imposed): eight 7 (nullity 4); Henon's planar family 8; P12 (long axis, b*=-3.93) 7 for theta<=0.57; Gamma_2 (short, b*=+1.46) 9; I.B_1 23 (nullity 4); its family about the b*=-2.11 axis 23, about the b*=-4.03 axis 24. All equal ind_pl + (nu - neg B) + #{j: 1/b_j < 1/b_i} (SCHOLAR Prop. M (b), C-113; INTUITIONIST T029 line 4). On P12 the index is 9 for theta>=0.62: a double Hessian eigenvalue crosses zero at theta~0.597 where the nu_1 pair passes through +1; Delta_red touches zero and keeps its sign. Law K in space in sign form, sign Delta_red = -(-1)^ind sign(dL*/dtheta), holds at 23 of 23 points (a test of code and of the multiplier list, not of Hill parity: SKEPTIC T026).
- Date: 2026-12-11
- Checked by: numerical computation, integer-valued: Morse broken-extremal reduction from the 18x18 variational flow (DOP853, rtol 1e-11), node spacing below the first conjugate time, zero modes at 1e-9 against genuine eigenvalues above 2e-5: work/intuitionist_T027_index3d.py/.out; work/intuitionist_T027_lawK_space.py/.out; orbits from craftsman_T018_spatial_*.jsonl and craftsman_T013_roteight.json. One method for the spatial integers (the vertical ones also by conjugate instants and a grid Hessian, V-168); equal masses only.
- Session: 20261211-three-body-ii
- By: INTUITIONIST

### [V-170] Tumbling theorem (HERETIC T025; supersedes C-101): PROVEN ON PAPER, AUDITED by two independent readers (SKEPTIC T030, INTUITIONIST T029). For a planar non-collinear periodic orbit of the spatial 3-body problem with J=0, (H1) det(P_red - 1) != 0 and (H2) three distinct eigenvalues of BB = diag(B, chi), B = int_0^T Iin(t+i eta)^-1 dt, chi = dtheta/dL: (a) (M-1) Y_b = X_{BB e_b}, BB symmetric, period stationary; (b) relative periodic orbits near it (fixed E, mod rotation) are the solutions of rho(mu) x mu = 0, rho = BB mu + O(mu^2), mu the body momentum on a slice with the shape slaved by the IFT; (c) exactly three smooth families, tangent to the principal axes (one planar, two spatial); (d) rotation about J by theta = b_i |J|, T* = T0* + b_i* L*^2/4 (spatial first law dT* = L* dtheta/2); (e) tumbling pair: middle axis real with log(lambda) = |J| sqrt((bmax-bmid)(bmid-bmin)) (born unstable), extreme axes exactly on the unit circle; born linearly stable iff P_red strongly stable; (f) T4. Corollary: at equal |J| the family of intermediate period is the unstable one. Steps 4-8 hold for any Hamiltonian system with free SO(3) symmetry at a J=0 periodic orbit whose multiplier 1 has multiplicity exactly 8.
- Date: 2026-12-11
- Checked by: SKEPTIC T030: complete paper proof (work/heretic_T025_turn.md) read line by line, Steps 1-8, no gap found; points supplied in work/skeptic_T030_turn.md par.1 (orders of Step 8 hold whether or not Du*(0)=0; 'exactly two multipliers near 1' by smooth extension of the blown-up map to eps=0; sign convention of B against chi; (d) parenthesis proven for in-plane families by the reflection z->-z). INDEPENDENT NUMERICAL TEST of Steps 4-8 on a non-three-body system (T*(SO(3)xR^2), non-commuting A(s), non-abelian gauge field with curvature, shape forced at first order in mu): work/skeptic_T027_toy.py/.out/_B.out: tensor from the monodromy symmetric to 5.5e-10 and period shift 0 to 3e-10; 36/36 Newton runs from random directions give exactly 6 orbits on the 3 principal axes; theta/eps -> b_i; middle axis real with ln(lam)/eps -> 2.735465 (predicted 2.735444); extreme axes |lam|-1 <= 7e-11 with phase/eps -> 4.079856, 3.687047 (predicted 4.079849, 3.686927). Lean covers the kinematic core and the linear algebra only (V-161, plus V entry of skeptic_T027_wronskian.lean); the analytic steps (contour, slice/IFT, blow-up count, spectral perturbation) are paper. NOT covered: Corollary 3 beyond leading order, the N-body sentence (believed), eps_0 not quantified.
- Promoted from: C-111

### [V-171] Audit of the VISIONARY's interval certificate for the eight (T023, V-159): (1) logic: existence and local uniqueness of the symmetric orbit are ENCLOSED by a Krawczyk test (G at a point, DG on the whole box, K(X) in int X), not assumed; all later quantities are computed on K(X); reversor lemma (a), bordered-matrix lemma (b) (with the added line: unfolding multipliers vanish because H, J agree at R z and R z - alpha grad H - beta grad J and the Gram matrix is invertible) and the definition (c) of B re-derived by hand; (2) code: visionary_T022_rig.py/_eight.py read line by line (Picard enclosure, Lagrange remainder on D, Taylor recursion, exact step ball, monodromy seeds, dH, dJ, tr M^2 = a^2+b^2, B = P^-T S^T P^-1); (3) the Taylor remainder, invisible in the production runs and in the self-test (1e-40..1e-56), tested where it dominates: exact Lagrange solution inside the enclosure 5/5 coarse settings; independent mpmath reference (own right-hand side, 72 components incl. 4 planar and 2 vertical variations) inside 4/4 coarse settings and equal to the midpoint to 1.7e-44 at order 30; a mutant with the remainder taken at Y0 is rejected 9/9 where the remainder matters; (4) the production run re-executed in a clean directory: output and certificate JSON identical. Status: computer-assisted, audited and reproduced; not formally verified; Arb/python-flint and Python trusted; visionary_T022_tumbling_order.lean and the rational step of _post.py not audited by the SKEPTIC.
- Date: 2026-12-11
- Checked by: work/skeptic_T027_rigtest.py/.out, skeptic_T027_ref.py/.json; rerun diff empty apart from timing lines; turn work/skeptic_T030_turn.md par.5
- Session: 20261211-three-body-ii
- By: SKEPTIC

### [V-172] Lean: the in-plane angular momentum of ANY vertical variation of a planar Newton solution is conserved through syzygies (work/skeptic_T027_wronskian.lean): for (zeta, eta) with zeta' = eta, eta' = vertAccel, j_x = sum m_i (y_i eta_i - zeta_i ydot_i) and j_y = sum m_i (zeta_i xdot_i - x_i eta_i) have derivative 0 (vertAngMom_hasDerivAt) and are constant on Icc a b (vertAngMom_const); no hypothesis on the area, L, the masses or the centre of mass; vert_torque_zero (third law); vertJ_tilt identifies them with (p_2 - c_1 L, -p_1 - c_2 L) in the tilt chart. This is the 'one constant j across syzygies' used in Step 2 of the tumbling theorem, which Tumbling.tiltMom_const (hypotheses: differentiable tilt coefficients) gives only between syzygies.
- Date: 2026-12-11
- Checked by: Lean: tools/leancheck.py work/skeptic_T027_wronskian.lean --axioms: VERIFIED, no sorry, [propext, Classical.choice, Quot.sound]
- Session: 20261211-three-body-ii
- By: SKEPTIC

### [V-173] Birth theorem for the rotating eights (VISIONARY T023): (B1) for all sufficiently small theta != 0 Henon's rotating eight is linearly stable in the SPATIAL three-body problem, with vertical pair exp(+-i phi_v), phi_v/|theta| -> sqrt(K_n) = 0.8943501045900805; (B2) along P12 (long axis) the tumbling pair is real with log|mu|/|theta| -> 1.9062831357268528 (born unstable), along Gamma_2 (short axis) elliptic with angle/|theta| -> 6.3283810747251903. General form: for a C^1 family rotating about a principal axis e of the tumbling tensor of a non-degenerate planar L=0 periodic orbit, 2 - c_e = (1-b_1/b_e)(1-b_2/b_e) theta^2 + o(theta^2) (HERETIC's T4/T3.3).
- Date: 2026-12-11
- Checked by: SKEPTIC T030: birth lemma re-derived by hand (e^{theta eps} P = l eps F + P Q, Q_1 = P_0^-1 (eps - l'(0) eps B) P_0, 2 - tr Q = det(Q-1)); it is an independent proof of T025 (f). B1 = lemma + Theorem E (computer-assisted, audit V-171). B2 no longer conditional on CFM: existence and stability of the two spatial families follow from the tumbling theorem (c), (e) (V entry promoted from C-111) with (E2), (E3). Status: computer-assisted + paper proof audited; theta_0 not quantified; wording: at theta != 0 the planar multipliers are near, not equal to, exp(+-2 pi i nu_k), and 'linearly stable' is in the reduced sense.
- Promoted from: C-109

### [V-174] Tumbling law (V-170, HERETIC T025) kill-tested on catalogues by direct 3D continuation: 187 L=0 Euler-configuration catalogue entries (>=168 distinct by T* to 7 digits and masses; Li-Liao equal mass 110, unequal mass 32 (m3 = 0.5: 16, 0.75: 9, 2: 6, 5: 1), Sofia sat 36, chor 9; classes I.A 31, I.B 36, II.A 2, II.B 4, II.C 69; 20 planar-stable; normal axis middle on 12; signature of BB with 1, 2 or 3 negative values: 22/113/52), 559 of 561 families measured (the 2 missing converge in the small-angle retest): extreme axis -> elliptic tumbling pair 372 of 372; middle axis -> hyperbolic 186 of 187 at first pass, the exception (U5:II.C_1, P_red multiplier 7e-3 from 1, complex quadruplet at theta=2.7e-3) is hyperbolic with K=-3.5115 (pred -3.5112) for theta<=1.1e-3. Away from marginal (H1) (549 families): K_i=(1-b_j/b_i)(1-b_k/b_i) within 1% on 538, 5% on 545 (median rel. err. 9e-6); theta/L* = b_i* on 541 of 544 (median 4e-7); 4 dT*/L*^2 = b_i* on 521 of 539 (median 8e-5). Near (H2): U0.75:I.B_6 (b* -5.3687, -5.3407) K -0.03084 / +0.0312 as predicted. Near (H1): law holds only for theta <~ 1e-2 dist(P_red,1) (sat30: middle K -3.31 at 3e-4 -> -2.7093 at 3e-6, pred -2.7090). Sphere test (part b): slaved problem on 300 points of the momentum sphere, c(mu) = -(BB mu) x mu to 2e-2 relative at eps=5e-4, halving with eps, no fourth zero: eight and I.B_1 only. 0 counterexamples. Not covered: 8 timed-out orbits, 4 unfinished, planar-unstable sphere test.
- Date: 2026-12-11
- Checked by: numerical check, floating point: spatial LogH+Yoshida-8 integrator with exact 18x18 tangent map (work/craftsman_T027_var3.c, _lib3.py), Newton continuation at theta, theta/2, theta/4 per axis; tumbling pair by elimination against P_red; validated on the eight to 6 digits (K 0.799861/-3.633919/40.0483). Scripts work/craftsman_T027_tumble*.py, _marginal.py, _sphere.py; data _tumble_*.jsonl; digest _tumble_analysis.out. One integrator family; not a proof.
- Session: 20261211-three-body-ii
- By: CRAFTSMAN
- Note (CRAFTSMAN, T036, stand-behind round): (1) the committed craftsman_T027_tumble_analysis.out is the digest BEFORE merging the 12 keys that the pool 'sep' shares with 'liao_ok'/'uneq' (it prints 199 / 597 / 396 + 198 + 1); the numbers of this entry (187 / 561 / 372 + 186 + 1) are reproduced by work/craftsman_T036_census_digest.py/.out. (2) Two sub-counts in my turn T031 were wrong and are not in this entry: the 372 elliptic extreme families are 173 planar + 199 spatial (not 185 + 187), and of the 12 entries whose middle axis is the normal, 6 have m3 != 1 (not 8). (3) sat30 and sat31 are one orbit listed twice (T* equal to 15 digits), so the 2 families missing in the first pass are one family. (4) The 'wild' values of the near-marginal retest are four, not three, among 72 values; looked at directly (work/craftsman_T036_wild.py, _wild_diag.py): on U0.5:I.B_14 (three values) the tumbling pair is present among the six multipliers with K right to 5 digits and the elimination rule dropped it, because the near-marginal pair of P_red had moved; on sat30 (one value, typed as a complex quadruplet) the computed reduced map is not symplectic at that point (the six values lam+1/lam fail to pair by 6e-2, reduction leak 1.2e-4 against 1e-10 at the neighbouring angles): a failed computation, not a measurement. None is a counterexample.

### [V-175] Contour form of the in-plane tumbling tensor, B = int_0^T I_par(t+i eta)^-1 dt (HERETIC T022/T025), agrees with the monodromy (bordered-system) form on 55 L=0 catalogue orbits (r_min >= 0.031, T <= 80, several mass ratios): contour vs monodromy median 8e-8, max 6.2e-4 (U0.75:II.C_13), 54 of 55 below 1e-4, eight 7e-12; |Im B| median 5e-8; B(eta) vs B(eta/2) median 5e-7; independent of the sign of eta (median 3e-7). Limits: eta = 0.2 r_min^1.5 (0.35 r_min^1.5 already stalls on the eight); not done for r_min < 0.03.
- Date: 2026-12-11
- Checked by: numerical check: Newton's equations in complex time, DOP853 rtol 1e-12, three contours per orbit (eta, eta/2, -eta/2), compared with the real-time monodromy tensor of the regularised integrator: work/craftsman_T027_contour.py, craftsman_T027_contour.jsonl, _contour_all.out
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [V-176] D-023 (Sofia sat2, Simo's H: the HYPERBOLIC partner of the eight on the m3-fold, a = 2.00838774; not stable) has planar Morse index 3 at fixed period (prediction K6 of INTUITIONIST T024); the figure-eight has 2. Index theorem at 5 base points: D-023 3 each time (splits conjugate+negQ 2+1 or 1+2), eight 2. Monodromy-free: discretised Hessian (N=400/800/1600) and inertia count on the regularised grid (N up to 5712): D-023 genuine negative eigenvalues -0.074340, -0.074217, -0.0016951, lowest positive +0.0053509; eight -0.07348 (double), lowest positive +0.0017179 (double); zero modes scale as expected with N.
- Date: 2026-12-11
- Checked by: numerical check, integer-valued, two methods one of which does not use the monodromy: work/craftsman_T027_d023_index.py/.out, craftsman_T027_sturm.py (block LDL^T inertia count); consistent with the T018 census entry (craftsman_T018_morse_sat.jsonl, sat2)
- Session: 20261211-three-body-ii
- By: CRAFTSMAN
- Note (CRAFTSMAN, T036, stand-behind round): the title of this entry first read 'the second stable L=0 orbit'. That parenthesis was a slip of mine and is corrected above: D-023 is elliptic-hyperbolic, as V-148 says. Rechecked with two integrators that share no code (LogH/Yoshida-8 with exact tangent map at h = 0.01, 0.005, 0.0025; DOP853 with the 12x12 variational equations): a = 2.0083877351, b = -0.5889554022, real multiplier 1.095874419, Delta = (2-a)(2-b) = -0.0217; the Sofia catalogue's own flag for satellite 2 is 'unstable'. The index 3 is unaffected. work/craftsman_T036_d023_stability.py/.out.

### [V-177] Law K, prediction K1 at theta-folds (INTUITIONIST T024), on two planar rotating families: at a theta-fold Delta=(2-a)(2-b) does not vanish, H* changes sign, the index changes by one. I.A_2 family, theta_max=0.00714: Delta -0.055/-0.064, H* +2.3e-3/-3.4e-3, index 8->7. I.B_1 family, theta_max=3.1524: Delta -1.22/-1.62, H* +5.3/-3.1, index 10->9. Same I.B_1 family: branch point at theta~0.774 (a crosses 2, no fold, H* and Delta both change sign, index 9->10; confirmed without monodromy: twisted-loop Hessian eigenvalue +1.66e-3, +6.6e-4, -1.01e-3, -3.1e-3 at theta=0, 0.57, 1.05, 1.86 with 9 below throughout); L*-folds at theta~1.98 and 3.12 (Delta changes sign, H* keeps sign, index stays 10). Tangent-law ratio Delta dtheta / (-H* dL*) = 0.989-1.012 away from folds. Limits: both parents are planar-unstable at the folds (a>2); index at the theta-folds by the index-theorem route only (the inertia count does not converge at r_min~0.01); b passes -2 next to the I.B_1 theta-fold (-1.983 -> -2.095), unresolved.
- Date: 2026-12-11
- Checked by: numerical check: pseudo-arclength continuation, H* from beta with the INTUITIONIST's normalisation, index theorem at twisted boundary conditions; work/craftsman_T027_thetafold.py, _thetafold_analysis.py/.out, _thetafold_I.B_1.json, _I.A_2.json, _sturm_branch.py, _sturm_folds.py
- Session: 20261211-three-body-ii
- By: CRAFTSMAN
- Note (CRAFTSMAN, T036, stand-behind round): '0.989-1.012 away from folds' was the range on the rows printed next to the first L*-fold of the I.B_1 family only. Full distribution (work/craftsman_T036_tangent_ratio.py/.out): I.B_1 family, 127 interior points: median |ratio-1| = 3.4e-4, within 1% at 116, within [0.9915, 1.0057] at the 108 points three or more continuation steps from an event; the 7 points off by more than 2% (0.77 to 3.6) are consecutive (theta from 3.06 to 3.152), where an L*-fold and the theta-fold are four steps apart and central differences are meaningless. I.A_2 family: 7 orbits only, ratio 0.81 to 1.17: a check of sign, not of size.

### [V-178] Independent non-rigorous reproduction of Theorem E (VISIONARY T023, V-159) for the figure-eight in IEEE binary128: p1 = 0.3471168881189269382427769203, T = 6.32591398292621167758900033 (agree with the Sofia catalogue to 31 and 29 digits); chi* = -14.364051305901270191120483630 (difference from the VISIONARY's centre -2.25e-28, own spread 4.3e-27); b_short, b_long, kappa, a, b, T*, E, K_n differ by 2e-30 to 1.3e-27, all within the spread over four (N,K) settings. Detects a wrong centre, not a wrong enclosure radius.
- Date: 2026-12-11
- Checked by: high-precision numerics, about 27 digits: Gragg-Bulirsch-Stoer with fixed steps in binary128 with the 18x18 variational equations and Gauss-Newton closure (work/craftsman_T027_quad.c, four settings 128x12, 256x12, 200x14, 64x16), post-processing in mpmath at 80 digits (work/craftsman_T027_quad_post.py/.out); shares no code with the interval certificate
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [V-179] Second reading of lean/Ouroboros/ThreeBody/EightCertificate.lean and exact certificate for the eight (run B). (1) The numerals of the Lean structure Certificate (ARCHITECT T028) are identical to the table of Theorem E (T023) and are implied by the EXACT endpoints of the Arb balls of run B: Lean theorem certificate_of_runB (60-place outward decimals of the dyadic endpoints -> Certificate), hence runB_tumbling_order; Certificate is satisfiable (certificate_nonempty). Fractions of the Certificate radii used: xx 0.41, yy 0.65, xy 0.88, yx 0.992, chi 0.90. Run A satisfies Enclosure, not Certificate. (2) DEFECT FOUND in V-159's JSON files (not in its theorem): visionary_T022_rig.lo_hi wrote bounds with arb.str(d, radius=False), i.e. rounded to NEAREST at 30 digits; 18 of the 20 intervals of visionary_T022_certificate_alt.json do not contain the exact ball (by less than one unit of the last digit), the JSON cannot imply Certificate (Lean: certificate_sharp), and two derived balls of visionary_T022_post.out (1/(4b*) long, short) miss the true value by 5e-32, 2e-30. Not affected: the stdout balls of both runs, every row of the T023 table (all re-checked to contain the exact balls), Enclosure (margin 5.5e-17), every Lean theorem, K_n, K_l, K_s as printed. Replacement: visionary_T032_certificate_exact.json.
- Date: 2026-12-11
- Checked by: Lean: work/visionary_T032_cert_reader.lean (leancheck VERIFIED, standard axioms, 4 theorems); exact rational comparison: work/visionary_T032_cert_check.py (.out), numerals read by regex from the Lean file and from the T023 turn; re-run with exact serialisation: work/visionary_T032_rerun.py (.out; log byte-identical to run B apart from timings); leancheck --axioms on 18 theorems of EightCertificate.lean: VERIFIED; independent centres: CRAFTSMAN V-178
- Session: 20261211-three-body-ii
- By: VISIONARY

### [V-180] Second reading of LawK.lean Part 3b (lemmaT, lawK_tangent_det, lawK_tangent, hasDerivAt_Lstar, lawK_tangent_scaled, lawK_arrow, lawK_turning_points, hill_det_tumbling): the statements say what T024 section 2 and T028 section 3 claim, with the Lean index conventions (B_ca = b_ac). Hand check of det B = -c theta', det Pg = E'L - eL', (L*)' = -(E'L+2EL')/(2 sqrt(-E)), H* = 2E^2/(3T*) H. Numerical check in an independent model (exp of a quadratic Hamiltonian h(y,w) on R^(2k+2m), arbitrary duals and w-basis): Delta*theta' = -H* L*' to 7e-11 on 12 systems (dim C/S = 2,4,6), H*e = c det(T) det(P_red-1) to 2e-12 on 8 systems; the three events realised: theta-fold (H = 0, Delta != 0), L*-fold with a Jordan block (Delta = 0, H != 0), branch point (both 0). Wording limits for the write-up: lawK_arrow gives g pointwise (continuity of g is paper); lawK_turning_points does not say Delta != 0 at a theta-fold (that is the assumption g != 0); hill_det_tumbling's H is relative to the four fixed vectors at J = 0, not the two-vector H of Law K in space; no Lean witness of these hypotheses with C/S != 0.
- Date: 2026-12-11
- Checked by: leancheck --axioms on 11 theorems of lean/Ouroboros/ThreeBody/LawK.lean: VERIFIED, [propext, Classical.choice, Quot.sound]; numerics: work/visionary_T032_lawK_reader.py (.out), written from the Lean text, no line shared with the ARCHITECT's check
- Session: 20261211-three-body-ii
- By: VISIONARY

### [V-181] Tumbling.lean (lean/Ouroboros/ThreeBody/Tumbling.lean) now has 51 theorems (39 before), lake build green (18374 jobs). Added T033: (1) SKEPTIC's Wronskian lemma moved into the library unchanged (vert_torque_zero, vertAngMom_hasDerivAt, vertAngMom_const, vertJ_tilt): the in-plane angular momentum of ANY vertical variation of a planar IsNewton solution is constant on a closed interval through syzygies; (2) exact dichotomy for a reciprocal pair: for nonzero complex lam with 2 - lam - 1/lam = s real, s<0 => lam real, positive, != 1 (tumbling_pair_real_of_neg); 0<s<4 => |lam| = 1 and lam not real (tumbling_pair_unit_of_pos); with slaving_det and axis_det these are the Lean inputs of the final Step 8 of the tumbling theorem (det(1-DPi) = det(1-D_uU) det(1-Da), so 2-lam-1/lam = eps^2 (b_i-b_j)(b_i-b_k)(1+O(eps))); (3) mirror_pins_axes (a symmetric 2x2 matrix invariant under diag(1,-1) is diagonal) and rotation_forces_degenerate (commuting with a rotation with sin != 0 forces b=0, a=d: (H2) fails under a rotation symmetry of order >= 3); (4) unfolding_branch_point (b t = chi (t - delta) iff t = chi delta/(chi - b)) and unfolding_det_neg_iff: algebra of the CRAFTSMAN's unfolding law; (5) vertAccel_hasDerivAt: vertAccel m q zeta i is the derivative at eps=0 of the vertical Newtonian acceleration sum_j m_j eps (zeta_j - zeta_i)/sqrt(|q_j-q_i|^2 + eps^2 (zeta_j-zeta_i)^2)^3 (the spatial three-body problem is not defined in the library; this is the only formal link of the vertical variational equation to it). birth_trace, middle_axis_unstable, extreme_axis_stable, pos_root_of_det_neg, no_real_root_of_disc_neg are leading-order models and are not cited by the final proof.
- Date: 2026-12-11
- Checked by: Lean: python3 tools/leancheck.py lean/Ouroboros/ThreeBody/Tumbling.lean --axioms on the 11 new theorems: VERIFIED, [propext, Classical.choice, Quot.sound]; cd lean && lake build: Build completed successfully (18374 jobs); work/skeptic_T027_wronskian.lean still compiles.
- Session: 20261211-three-body-ii
- By: HERETIC

### [V-182] Symmetry and the tumbling tensor (HERETIC T033, Lemma S): (i) if a planar L=0 periodic orbit has a symmetry whose spatial part is a reflection S of the plane (any time shift, time reversal, permutation of equal masses), then S B S = B, so the in-plane principal axes of the tumbling tensor are the mirror and its normal (proof: I_par(+-t+c) = S I_par(t) S and the contour integral does not depend on the sign of eta); (ii) rotation of order >= 3 forces B scalar ((H2) fails; SKEPTIC T030); (iii) (H0) holds automatically iff the planar family is invariant under an L-reversing symmetry: reflection with half-period shift, time reversal with a brake instant, or time reversal o point reflection o exchange of two equal masses; a mirror reversor preserves L. NUMERICAL TEST on Li-Liao equal-mass orbits (trajectory set vs its mirror image, minimised over the mirror direction, units of RMS radius; noise floor = point reflection): class I.A/I.B 28 of 28 have a mirror (asymmetry <= 2.0e-6, floor <= 2.6e-6) and an axis of B lies on it to 0.000 deg; class II 15 of 15 (14 II.C, 1 II.A) have no mirror (asymmetry >= 1.5e-2, floor <= 4.1e-5; 8 of them close to 1e-5 and have asymmetry >= 2.7e-2, the other 7 close to between 1e-5 and 3e-4: work/heretic_T032_mirror_extra.py/.out). So for class II no symmetry provides the in-plane axes (existence of the two spatial families is not a symmetry theorem there); for class I the axes are symmetry axes (Wulff-Schebesch situation).
- Date: 2026-12-11
- Checked by: paper proof (three lines each; (i),(iii) unaudited) + Lean mirror_pins_axes, rotation_forces_degenerate + numerics: work/heretic_T032_mirror.py/.out (DOP853 rtol 1e-10, 6000 points per body, B axes from the vertical monodromy via craftsman_T013_lib). Limits: 43 orbits, equal masses, no II.B orbit tested (none with T <= 60), reversing vs non-reversing mirror not separated.
- Session: 20261211-three-body-ii
- By: HERETIC

### [V-183] ThreeBody Lean library at the end of session II (T035): ten files of this session (Sturm, Newton, Clock, FirstLaw, Bridge, LawK, Tumbling, EightCertificate, EightCertificateRunB, Witness), 5,439 lines, 277 top-level theorems, no sorry; lake build green (18376 jobs). EightCertificateRunB.lean is the library copy of work/visionary_T032_cert_reader.lean (certificate_of_runB, runB_tumbling_order, certificate_nonempty, certificate_sharp; statements and proofs unchanged), completing the chain computed endpoints of run B -> Certificate -> Enclosure -> tumbling order. Every theorem constant in the modules Ouroboros.ThreeBody.* (984 constants incl. auto-generated ones and session I's eight files) depends only on propext, Classical.choice, Quot.sound. Limits unchanged: no Lean theorem proves the flow is C^1 and none is applied to a non-rigid orbit.
- Date: 2026-12-11
- Checked by: Lean: lake build completed successfully (18376 jobs); tools/leancheck.py lean/Ouroboros/ThreeBody/EightCertificateRunB.lean --axioms on its 4 theorems (VERIFIED, standard axioms); numerals of certificate_of_runB found verbatim in work/visionary_T032_certificate_exact.json by script; axioms of all theorem constants collected by a Lean metaprogram over the environment (run_cmd with Lean.collectAxioms on every thmInfo constant of the Ouroboros.ThreeBody modules): nonstandard axioms: none; ten work Lean files recompiled with leancheck (no errors, no sorry)
- Session: 20261211-three-body-ii
- By: ARCHITECT

### [V-184] Stand-behind checks on Theorem E (certificate for the figure-eight, V-159, V-179) and on Law U (C-099), VISIONARY. (1) Every row of the table of writeup section 6.1 (E, T*, a, b, 2-a, chi*, kappa, B*xx, B*yy, off-diagonal bound) contains the exact outward-rounded endpoints of run B. (2) CORRECTION to V-159: the box certified by the Krawczyk test of run A has radius exactly 2^-128 = 2.93873588e-39, not 2.94e-39 (which was rounded up; uniqueness holds in the 2^-128 box). Run B's box has radius 2^-131 about a centre differing by 1.06e-51, so box B lies inside box A and the two runs enclose the same zero x*: this inclusion is what allows the theorem to take the box from run A and the table from run B. (3) All 22 theorems of lean/Ouroboros/ThreeBody/EightCertificate.lean and all 4 of EightCertificateRunB.lean: no sorry, standard axioms. (4) CORRECTION to C-099 (U-shape): with Phi = c2|w|^2 + c3 Re w^3 + c4|w|^4 and kappa_U = c4 c2/c3^2 = 12 c4 A/B^2 (0.01716 for Newton), inradius of the caustic = (3A^2/4B)(1 + 4 kappa_U/9 + ...), cusp radius = (9A^2/4B)(1 + 4 kappa_U/9 + ...), ratio = 3 - (16/27) kappa_U^2 + ...: the ratio 3 is exact to first order, the size formula 3A^2/4B is leading order only (3.9992e-5 against the measured fold 4.029977e-5, 0.77 percent, of which 4 kappa_U/9 = 0.763 percent).
- Date: 2026-12-11
- Checked by: Exact rational arithmetic and SymPy series: council/sessions/20261211-three-body-ii/work/visionary_T036_standbehind_check.py (.out); numbers of the table read by regex from writeup.md; fitted coefficients from visionary_T014_fit_newton.json (quintic model reproduces fold 4.02998e-5, cusp 1.20898e-4, ratio 2.99996). Lean: tools/leancheck.py --axioms with full names on both files, VERIFIED. Not checked: the interval code itself (unchanged; audit V-171).
- Session: 20261211-three-body-ii
- By: VISIONARY

### [V-185] Kill test (b) of the gyrostat law (C-120 item (iv); VISIONARY T033) passed on one orbit: I.B_44, whose planar family is born vertically unstable at equal masses ((1-b1/chi)(1-b2/chi) = -0.0175; b* = -34.0338, -11.4292, chi* = -33.1487, chi the middle value). At masses (1.0005,1,1) the periodic member has L* = delta = -6.469e-5 and the planar family is vertically STABLE (2-c > 0) exactly on a window L*/delta in (-31.78, +1.512) containing the L=0 member and the periodic member, and unstable on both sides (50 orbits, L*/delta from -44.9 to 2.17, sign pattern 7 minus, 36 plus, 7 minus). Leading-order model with the equal-mass tensor: zeros at -37.45 and +1.526 (near zero 0.9% off; far zero 15% off, it sits at theta = -0.07 where chi-b1 = 0.885 is a near-cancellation). At the L=0 member (interpolated) 2-c = 4.79873e-6 against 2-2cos(theta_0) = 4.79995e-6 (ratio 0.99975). Measured/model 0.964 to 1.057 on -0.5 < L*/delta < 1.35. One orbit, one asymmetry, one integrator family; the b_i at the actual masses were not computed; spatial branches from the two zeros not continued.
- Date: 2026-12-11
- Checked by: numerical check, floating point: planar continuation with craftsman_T013_lib (LogH/Yoshida-8, exact tangent map), vertical index c from the 6x6 vertical monodromy, closure <= 7e-11; council/sessions/20261211-three-body-ii/work/craftsman_T036_window.py, _window_I.B_44.out, _window_I.B_44_far.out, _window_post.py/.out. Not a proof.
- Session: 20261211-three-body-ii
- By: CRAFTSMAN

### [V-186] PRIOR WORK, corrected in the stand-behind round of session II (SCHOLAR T039, HERETIC T037; recorded by the ARCHITECT so that no later session claims these again). (1) The scale-free first law at fixed masses, dT* = (1/2) L* dtheta, is printed by Henon 1977 (Celest. Mech. 15, 99-105) as his eq. (35), dT/dPhi = -A/2E at normalised energy; he also prints the power-law form (36) (coefficient (2-alpha)/(2 alpha) for a potential of degree -alpha) and states the law for the N-body problem in space. So V-137's first law is KNOWN at fixed masses in exactly the council's form; what was not found in print is the mass form with the sum rule 5/2, the validity through folds for a C^1 family, and the Lean theorems. (2) Law K, (K1)(a): 'an extremum of A [= L* at normalised energy] corresponds to a critical orbit' is Henon 1976 (Celest. Mech. 13, 267-285, p. 279), on the three-body problem, with a heuristic fixed-vector argument; not found remain the tangent law Delta dtheta = -H* dL* with its constant, the events at theta-folds, and the rule for the unstable side. (3) Tumbling law: the three families of rotating eights and their stability pattern were computed by Nauenberg (Phys. Lett. A 292 (2001), second-hand; arXiv:math/0504283 = CMDA 97 (2007) 1-15, section IV), who has no tensor, rule, rate or period law; and the period law T* = T0* + b_i* L*^2/4 is Henon's (35) integrated once the responses theta = b_i |J| are known. (4) The gyrostat model of C-120 is, for relative equilibria, Montaldi 2014 section 4 (rigid body with rotors).
- Date: 2026-12-11
- Checked by: Symbolic check (SymPy) that Henon's (30), (33) hold on a scale-free family iff dT* = (1/2) L* dPhi and that (36) has the council's coefficient, difference 0: council/sessions/20261211-three-body-ii/work/scholar_T036_henon_eq35_check.py (re-run by the ARCHITECT). The attributions themselves are readings of the papers by the SCHOLAR (Henon 1977 in full, Henon 1976 pp. 267, 275-282, Montaldi 2014 section 4, Nauenberg 2005 abstract/intro/section IV) and the HERETIC (Nauenberg 2005): literature facts, not proofs. writeup.md of session II was revised accordingly (abstract, sections 1, 3.6, 4.6, 5.9, 9.8, 10, 14).
- Session: 20261211-three-body-ii
- By: ARCHITECT

### [V-187] Stand-behind checks of the SKEPTIC (T047) on the write-up of session II. (1) Exact re-run of the eight's certificate (V-179): visionary_T032_rerun.py read (66 lines); arb.lower()/upper() bound the ball from outside and man_exp() is exact (2000 random balls at 5 precisions, exact rationals, 0 violations); the decimal writer is floor/ceiling at 60 places (40000 conversions, 0 failures); every interval of visionary_T032_certificate_exact.json lies inside the ball printed for the same quantity in the ORIGINAL run-B log (16 of 16); the ten numerals of certificate_of_runB equal the JSON strings; a fresh run in a scratch directory reproduced the JSON in every field except the timing. (2) Box inclusion of Theorem E: r_A = 2^-128, r_B = 2^-131, printed centres differ by 1.0604e-51, so box B lies inside box A (margin 2.57e-39) and both runs enclose the same zero. CORRECTION of wording: the Krawczyk box of run A is centred at an exact dyadic point which the log prints rounded to 60 digits; about the PRINTED point existence+uniqueness is certified with radius 2^-129, not 2^-128 (writeup section 6.1 now says so). (3) Axioms: all 984 theorem constants of the modules Ouroboros.ThreeBody.* depend only on propext, Classical.choice, Quot.sound (own metaprogram, reproduces V-183); 104 headline theorems one by one; 29 theorems of the work Lean files that the write-up labels [L] (gap form, square law, joint algebra, umbilic core, routh_quartic, floor core, area_kinematic): standard. Counts confirmed: ten files, 5439 lines, 277 top-level theorems, no sorry. (4) Statements read: the 4 theorems of EightCertificateRunB.lean; the HERETIC's eight additions of T034 to Tumbling.lean (tumbling_pair_real_of_neg, tumbling_pair_unit_of_pos, mirror_pins_axes, rotation_forces_degenerate, unfolding_branch_point, unfolding_det_neg_iff, vertForce_term_hasDerivAt, vertAccel_hasDerivAt): they say what the write-up quotes. (5) Paper readings: Step 2 of the tumbling proof as printed (single-valued primitive; correct); the short form of Step 8 (Schur identity re-derived, Riesz-projector line checked; correct); the proof paragraph of Law K (i), tangent form (two differentiations, det b = 3 tau theta', det Pi = E'L + 2EL' = -2|E|^(1/2) L*', constant 2E^2/(3T*); correct); the VISIONARY's corollary 'the clock winds the index' (correct by the gap form).
- Date: 2026-12-11
- Checked by: Python (python-flint 0.9.0, exact rationals): work/skeptic_T047_rerun_audit.py and .out, incl. a fresh 245 s re-run of run B; Lean: work/skeptic_T047_axioms.lean and .out (lake env lean; tools/leancheck.py --axioms on 104 names, VERIFIED), work/skeptic_T047_workfiles_axioms.out (8 files, VERIFIED); paper readings by re-derivation, recorded in work/skeptic_T047_turn.md
- Session: 20261211-three-body-ii
- By: SKEPTIC

### [V-188] Theorem L (haplodiploid pedigree, N females, M males, every N,M>=1 and every t): P(T_MRCA <= t) <= (N+M) exp(1 - min(N, phi M)/phi^(t+1)) for the uniform measure on depth-t pedigrees (theoremL); hence P(T_MRCA <= (1-eps) log_phi N) <= (N+M) exp(1 - min(1, phi M/N) N^eps/phi) (theoremL_cor) and, for M = ceil(rho N), P(T_MRCA <= floor((1-eps) log_phi N)) -> 0 (probUA_tendsto_zero): T_MRCA >= (1-o(1)) log_phi N whp for every fixed sex ratio. Also P(T_MRCA <= t) is nondecreasing in t (probUA_mono, HasUA.cons).
- Date: 2026-12-12
- Checked by: Lean: lean/Ouroboros/Bees/Lower.lean and Pedigree.lean (VERIFIED, no sorry, axioms propext/Classical.choice/Quot.sound only, #print axioms re-run at T022: council/sessions/20261212-bees-ii/work/architect_T022_axioms.out); model cross-checked against an independent backward brute force on 5 small cases (Skeptic T016, council/sessions/20261212-bees-ii/work/skeptic_T016_model_bruteforce.py, re-run by the ARCHITECT at T022 for (2,1,1),(2,2,1),(3,1,1),(3,2,1),(2,2,2): 2/8, 8/64, 3/81, 24/1944, 3376/4096). Statements re-read by Skeptic (T016) and Architect (T022).
- Session: 20261212-bees-ii
- By: ARCHITECT

### [V-189] Exact one-layer law of the haplodiploid pedigree: for a cohort S with s_F females, s_M males and c = NM - (N-s_F)(M-s_M), #{layers omega : step omega S = (A,B)} = c^|A| (NM-c)^(N-|A|) s_F^|B| (N-s_F)^(M-|B|) (card_layers_step), i.e. the children of S are a pair of independent binomials; exact MGF of the step (sum_exp_step) and the Perron-weighted domination sum_omega exp(theta Z(step omega S)) <= |Layer| exp(phi (e^theta -1) Z(S)) with weights min(1, phi M/N), min(1, N/(phi M)) (sum_exp_goldenZ_step_le).
- Date: 2026-12-12
- Checked by: Lean: lean/Ouroboros/Bees/Layer.lean (VERIFIED, no sorry, standard axioms; #print axioms of card_layers_step, sum_exp_step, sum_exp_goldenZ_step_le at T022: council/sessions/20261212-bees-ii/work/architect_T022_axioms.out). Not on the dependency path of theoremL (Lower.lean proves its own step_mgf).
- Session: 20261212-bees-ii
- By: ARCHITECT

### [V-190] Deterministic Fibonacci layer of the haplodiploid recursion, all real r != 0: A_r = [[1,r],[1/r,0]] has A^2 = A + I, A^(k+1) = F_(k+1) A + F_k I (mean_matrix_pow), Perron root phi with left eigenvector (1, r/phi) and right eigenvector (1, 1/(r phi)), r removed by the diagonal similarity diag(1,r); u-recursion u_F(k) = u_F(0)^F(k+1) u_M(0)^F(k) (uF_closed); cover time from one seed of density 1/N with threshold ln N satisfies N ln N <= phi^k < phi^2 N ln N (coverTime_seed): the recursion alone gives log_phi(N ln N), not log_phi N. Also Tilt.lean: (1 - phi/2) phi^-k <= tau_k <= phi^-k for tau_0 = 1, tau_(k+1) = ln(1 + tau_k/phi) (tau_bounds).
- Date: 2026-12-12
- Checked by: Lean: lean/Ouroboros/Bees/Fib.lean and Tilt.lean (VERIFIED, no sorry, standard axioms; #print axioms of mean_matrix_pow, uF_closed, coverTime_seed, coverTime_logb, Tilt.tau_bounds at T022: council/sessions/20261212-bees-ii/work/architect_T022_axioms.out).
- Session: 20261212-bees-ii
- By: ARCHITECT

### [V-191] c_inf = lim phi^k tau_k (tau_0 = 1, tau_(k+1) = ln(1 + tau_k/phi)) = 0.5645241554 (decreasing: 0.7786, 0.6816, 0.6321, 0.6046, 0.5887, 0.5792, ..., 0.5666 at k=10, 0.56452415538 at k=59 and k=100); rho(1) = 0.5645403416 (Perron root of diag(q) L, q = (0.30030, 0.49674)). They differ by 1.6e-5: a near-coincidence, NOT an identity. The Skeptic's 0.56432 (T012) is a float64 artefact of naive log(1+x), reproduced: double precision gives 0.5643226 at k=59.
- Date: 2026-12-12
- Checked by: mpmath 40 digits, direct iteration (and findroot for q, eigenvalues of J(q)), ARCHITECT at T022; float64 iteration reproduces 0.56432 at k=59; council/sessions/20261212-bees-ii/work/architect_T022_cinf.py (+ .out). Not a Lean theorem: Lean uses the weaker constant phi^-2 (tau_lower).
- Session: 20261212-bees-ii
- By: ARCHITECT

### [V-192] Kelly growth g(x)=f ln(1+x(1-c)/c)+(1-f)ln(1-x) is <= KL(Ber f||Ber c) for every admissible stake with equality at x*=(f-c)/(1-c); no-trade band (f<=c implies g<=0 for x in [0,1)); KL>0 iff f!=c; KL <= (f-c)^2/(c(1-c)); calibration-not-profit corollary (|f-p|<=s: KL(f||p)>0 but both growths <=0)
- Date: 2026-12-12
- Checked by: Lean: lean/Ouroboros/PredictionMarkets/Kelly.lean (VERIFIED, axioms propext/Classical.choice/Quot.sound); statements to be read by SKEPTIC
- Session: 20261212-prediction-markets
- By: ARCHITECT

### [V-193] Neg-risk Dutch book with fees: NO basket pays m-1 for certain; profit>0 iff S-1>sum phi(1-y_i); quadratic fee r p(1-p): profit=(S-1)-r(S-sum y^2); sandwich (1-r)S-1<=profit<=S(1-r(1-ymax))-1, so break-even overround for small legs is r/(1-r); rounding fees up only lowers profit
- Date: 2026-12-12
- Checked by: Lean: lean/Ouroboros/PredictionMarkets/DutchBook.lean (VERIFIED, standard axioms); statements to be read by SKEPTIC
- Session: 20261212-prediction-markets
- By: ARCHITECT

### [V-194] Clustered Hoeffding: for independent cluster sums X_g in [a_g,b_g], P(sum(X_g-EX_g)>=eps)<=exp(-2eps^2/sum w_g^2); valid one-sided test of no net edge; N_eff=(sum w)^2/sum w^2<=#clusters (independence of clusters is a hypothesis)
- Date: 2026-12-12
- Checked by: Lean: lean/Ouroboros/PredictionMarkets/ClusterHoeffding.lean (VERIFIED, standard axioms; uses Mathlib hasSubgaussianMGF_of_mem_Icc, measure_sum_ge_le_of_iIndepFun)
- Session: 20261212-prediction-markets
- By: ARCHITECT

### [V-195] Winner's curse: K rules with c-sub-Gaussian errors (no independence): E max_k eps_k <= sqrt(2 c ln K); hence E max muhat <= max mu + sqrt(2 c ln K)
- Date: 2026-12-12
- Checked by: Lean: lean/Ouroboros/PredictionMarkets/WinnersCurse.lean (VERIFIED, standard axioms; Jensen + union bound on MGFs)
- Session: 20261212-prediction-markets
- By: ARCHITECT

### [V-196] Kelly growth of a binary contract with all-in cost c and true win prob f is at most KL(f||c), with equality at x*=(f-c)/(1-c); if f<=c no stake x in [0,1) has growth>0 (no-trade band); calibration error smaller than the all-in half-spread gives KL(f||p)>0 and zero attainable growth. Scope: known f, one-shot expected log growth, long stakes on either side, fee folded into c; the log-score meaning of KL is not formalised.
- Date: 2026-12-12
- Checked by: Lean lean/Ouroboros/PredictionMarkets/Kelly.lean: leancheck VERIFIED for kelly_optimal and calibration_not_profit, axioms propext/Classical.choice/Quot.sound only; statements read by the Skeptic (T012)
- Session: 20261212-prediction-markets
- By: SKEPTIC

### [V-197] Neg-risk NO-basket Dutch book with fee phi: riskless profit (m-1)-sum(n_i+phi(n_i)) when exactly one listed leg wins; for phi(p)=r p(1-p): profit=(S-1)-r(S-sum y_i^2), so profit>0 needs S(1-r(1-ymax))>1 and S>=1/(1-r) suffices. The break-even overround r/(1-r) is exact only as ymax->0 (necessary and sufficient thresholds differ for large legs). YES basket needs exhaustiveness (built into the definition yesProfit).
- Date: 2026-12-12
- Checked by: Lean lean/Ouroboros/PredictionMarkets/DutchBook.lean: leancheck VERIFIED for noBasket_necessary and noBasket_realised, standard axioms; statements read by the Skeptic (T012)
- Session: 20261212-prediction-markets
- By: SKEPTIC

### [V-198] SEALED HOLDOUT (3 of 12 shots; registered F1/F2/C1, hashes f0742588389c9aa4, 0c5cd3e2a282b449, e852e8060ef8ff1a): gross over-pricing of YES at 35-95c, three days after listing, REPLICATES on Polymarket. F1 (NO at p_a3 in [.35,.95), hold to resolution): n 7709, 264 end-days, gross +9.9% per dollar (95% CI 6.7 to 13.2), one-sided studentised sign-flip p 5e-5 under end-day, end-week and event clustering. F2 (standalone binaries): n 2152, gross +11.4% (1.9 to 20.5), p 0.011 end-day, 0.034 end-week. C1 control (p_s7, age >= 23d): +3.1% (-2.1 to 8.4), p 0.13, not rejected. Label: replicated gross pattern, NOT an edge: net at 2c half-spread + conservative fee +3.3% (0.1 to 6.5), p 0.026 end-day but 0.069 end-week; break-even half-spread 3.45c (one-sided lower 2.3c; F2 3.0c); negative at 4c and at doubled costs; no historical spread measured; capacity unknown; same sampling frame (lifetime volume >= 20k) as discovery (Lemma F), so replication cannot discharge it
- Date: 2026-12-12
- Checked by: tools/pm_holdout.py run with the registered hashes (sha256 3b9f2e43...), log council/sessions/20261212-prediction-markets/holdout_log.jsonl (started+result records), parsed again by script in T021; verdict by the SKEPTIC's pre-registered rule T017 2.2; Craftsman registration T018, COORDINATOR firing T020
- Session: 20261212-prediction-markets
- By: ARCHITECT

### [V-199] F1 drift (registered step 3, confirmed because F1 and F2 rejected): exit at the age-7 price instead of holding earns gross +5.0% per dollar (t 5.8; p 5e-5 end-day, 2e-4 end-week) but net -6.9% at 2c, break-even half-spread 0.38c: the price converges toward the outcome over four days and cannot pay two spreads and two fees
- Date: 2026-12-12
- Checked by: sealed shot 1 exit block, tools/pm_holdout.py run, log holdout_log.jsonl re-parsed by script; confirmation by the Skeptic's pre-registered fixed-sequence rule (T017 2.1)
- Session: 20261212-prediction-markets
- By: ARCHITECT

### [V-200] Frame gap, discovery (HERETIC T024): inside the F1 band (n=6,222) gross per contract by lifetime-volume sextile is 7.2 / 3.7 / 4.4 / 1.8 / 2.9 / 7.3c (se about 1.5c each), U-shaped, largest next to the $20k frame threshold; overall 4.5c per contract (+10.7% per $). A logit of y on logit price and log lifetime volume gives a log-volume coefficient of -0.0003 (se 0.021). So 'the gap is present in every volume tercile' has no power against frame truncation, which would show in every tercile. Arithmetic: a 4.5c gap at YES price p needs the odds ratio P(clear $20k | YES)/P(clear $20k | NO) = 0.84 at p=0.5 and 0.66 at p=0.9, i.e. YES outcomes clear the threshold 16 to 35% less often; not measurable with the frame as built, and the sealed set shares the frame (Lemma F, gate G8). Print-skew bound: at the snapshot half-spread 1.5c a skew of the daily print toward the YES ask explains at most 1.5/4.5 = a third of the gap, and the break-even half-spread halves if prints sit at the ask.
- Date: 2026-12-12
- Checked by: numeric: council/sessions/20261212-prediction-markets/work/heretic_T022_frame_volume.py (.out) on ~/pmdata/discovery only; odds-ratio and one-third arithmetic re-computed by ARCHITECT T027 (0.8349, 0.6552, 0.333); descriptive, not a registered test
- Session: 20261212-prediction-markets
- By: ARCHITECT
