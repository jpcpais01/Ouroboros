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
