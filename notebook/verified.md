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
- Checked by: Certified numerics: rigorous ball arithmetic (python-flint/Arb, 320 bits, phases from exact rationals via sin_cos_pi_fmpq; max radius 2.1e-58) on the exact DP over (k,S_k), plus exact-rational bound <=5.4e-26 on the truncated mass sum_k P(Bin(U_k,1/2)<=k-1): council/sessions/20261209-collatz/work/craftsman_T010_certify.py (logs craftsman_T010_cert_*.log). The choice of s_n is heuristic, the certificate is not. (Transcript T012.)
- Session: 20261209-collatz
- By: CRAFTSMAN

### [V-004] Renewal identity for the resonant Syracuse Fourier coefficients: with tau=min{k:S_k>s}, phi(m)=E e(X_m/3^m), phi(0)=1: E e(2^s X_n/3^n) = sum_{j=1}^{n+1} E[e(C_j); tau=j] phi(n+1-j), where C_j=sum_{k<j}3^{k-1}2^{s-S_k}/3^n is real (j=n+1 means tau>n). Proof: strong Markov at tau plus memorylessness of the Geom overshoot (transcript T012 §2).
- Date: 2026-12-09
- Checked by: Complete written proof in T012 (not yet Skeptic-reviewed) AND ball-arithmetic numerics with three independent DPs at (n,s)=(5,5),(10,12),(15,18),(20,25),(30,41),(40,57),(60,88): discrepancy <=1e-27 = truncation level (council/sessions/20261209-collatz/work/craftsman_T010_renewal.py).
- Session: 20261209-collatz
- By: CRAFTSMAN
