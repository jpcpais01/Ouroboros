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

### [C-003] V2 (twin litmus for Tao's Fourier decay): in F_2[t]/t^n (2->x=1+t, 3->t) the twin Syracuse measure has R_F(n)=max_s|muhat_F(x^s)| = exp(-(a+o(1)) log2^2 n), a~0.45: quasi-polynomial, n^{-A} for all A but not e^{-cn}; maxima at n=2^j (Frobenius: ord(x mod t^N)=2^ceil(log2 N)). Hence any proof of exponential decay in Z (CRAFTSMAN C2) must use a property false in char 2, e.g. 2 primitive root mod 3^N (Korobov-type sums).
- Date: 2026-12-09
- Evidence: Exact closed form via Lucas (proven). Exhaustive WHT n<=16; 600-bit DP to n=1024 agrees with float DP; -ln R_F(2^j)/j^2 = .41,.42,.43,.44 for j=7..10. Scripts council/sessions/20261209-collatz/work/visionary_T010_twin_{fourier,dp_exact,scan}.py. Asymptotic form believed, not proven.
- Status: open
- Session: 20261209-collatz
- By: VISIONARY

### [C-004] C2' (sharp rate): M(n) = 3^{-(1-H(log_3 2)) n + O(log n)}, i.e. exponential rate c=(1-H(log_3 2)) ln 3 = 0.054979, and R(n)=max_s|mu^_n(2^s)| is comparable to the W_1 survival probability p(j)=P(3^{m_k}>=2^k for all k<=j) at depth j=n log2 3 (the extremal Fourier coefficient is the Haar mass of the critical survivor set).
- Date: 2026-12-09
- Evidence: Certified R(n) for n<=500 (T012): R(n)/p(round(n log2 3)) in [0.818,1.475] for all 20<=n<=500 (p by exact DP), slow upward drift 0.90->1.35; local rate 0.0700 (n=100), 0.0607 (200), 0.0572 (400) decreasing toward 0.0550. Renewal profile: dominant tau = n+1-i, i~4..15 (walk hugging the critical line). Upper half needs C1 (extremizers are 2^s). Lower half for all n needs |phi(m)| <= C(log2 3 -1)^m (checked m<=250, C=1.87) plus ballot-type control. Scripts: council/sessions/20261209-collatz/work/craftsman_T010_{survival,profile,phi}.py
- Status: open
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
