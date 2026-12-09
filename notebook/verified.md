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
- Checked by: Complete written proof in T012, Skeptic-reviewed in T013 (sound; independent exact check council/sessions/20261209-collatz/work/skeptic_T013_renewal.py: all s in [0,3n], n<=7, max discrepancy 1.4e-13, negative controls fail) AND ball-arithmetic numerics with three independent DPs at (n,s)=(5,5),(10,12),(15,18),(20,25),(30,41),(40,57),(60,88): discrepancy <=1e-27 = truncation level (council/sessions/20261209-collatz/work/craftsman_T010_renewal.py).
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

### [V-008] Theorem U (sub-critical resonant upper bound): with phi(m)=E e(X_m/3^m), z=1/(log2 3-1)=1.709511, for all n>=1 and 0<=s<=n log2 3: |mu^_n(2^s)| <= sum_{i=0}^n P(tau=n+1-i)|phi(i)| <= (sum_{i<=n}|phi(i)| z^i) * 3^{-(1-H(log_3 2)) n}, where P(tau=j)=C(s,j-1)2^{-s}. Corollaries: (U1) if sum|phi(i)|z^i<inf the C-004 rate is an upper bound for max_{s<=n log2 3}|mu^_n(2^s)|; (U2) that max decays exponentially iff phi does; (U3) |phi(i)|<=A i^B 3^{-i/2} suffices since z<sqrt3. Certified numerics: max_{0<=s<=n log2 3}|mu^_n(2^s)| <= 0.834*3^{-(1-H)n} for every 1<=n<=600.
- Date: 2026-12-09
- Checked by: Proof (T018 sec.2): V-004 + triangle inequality + Chernoff P(S_k<=s)<=e^{ts}(2e^t-1)^{-k} at 2e^t-1=z; identity e^{t*L}/z=3^{-(1-H)} checked algebraically and to 1e-16. Proof awaiting SKEPTIC audit. Numerics: phi(i), i<=600, Arb-certified incl. truncation tail (council/sessions/20261209-collatz/work/craftsman_T016_certify.py phi, craftsman_T016_phi_600.json); bound (B) evaluated for every s<=n log2 3 by council/sessions/20261209-collatz/work/craftsman_T016_upper.py with binomial weights in float64 (rel. err <~1e-12, inflated 1e-9).
- Session: 20261209-collatz
- By: CRAFTSMAN

### [V-009] Tao's Syracuse variable, resonant frequencies, extended range: for every 1<=n<=1000, M(n) >= |E e(2^{s_n} X_n/3^n)| >= L(n) with the 1000 certified values in council/sessions/20261209-collatz/work/craftsman_T016_certified_R_1000.json (e.g. L(729)=1.72146e-21 at s=1149, L(1000)=4.03264e-28 at s=1578); in particular M(n) >= 0.6 n^{-3/2} 3^{-(1-H(log_3 2)) n} for all 1<=n<=1000 (min slack 0.60998).
- Date: 2026-12-09
- Checked by: High-precision certified numerics: Arb ball arithmetic (python-flint) at 400+n/2 bits, phases via sin_cos_pi_fmpq on exact rationals; two-sided band truncation S_k in [Lo_k,Up_k] with exact rational union-bound tail <= 7.25e-43; n<=500 from V-003 (T012), 501..1000 from council/sessions/20261209-collatz/work/craftsman_T016_certL.py (+ logs); float scan agrees to 3e-15 relative.
- Session: 20261209-collatz
- By: CRAFTSMAN
