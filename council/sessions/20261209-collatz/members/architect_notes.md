# ARCHITECT private notes · session 20261209-collatz

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T003 (opening idea) — what I put on the table
- Skeleton: Collatz <=> W={n>=2: sigma=inf} empty. W ⊆ W1 ∪ W2; W1 = {tau=inf} (2-adic Cantor set, |S_j|=2^{H(θ)j+O(log j)}, H=0.94996),
  W2 = {tau=k<inf, n <= m_k/(3Λ_k)} (Baker/cycle regime; cycle minima live here).
- Product lemma: T^k n = n 3^m/2^k ∏(1+1/(3x_i)) => sigma>=tau always; sigma=tau if n > m/(3Λ_tau).
- Checked: sigma=tau for 2<=n<=2e9 (work/architect_idea_sigma.c, 23 s); max_{k<=1e5} m/(3Λ)=1.448e9 at k=75235 (architect_idea_baker_regime.py).
- Reduction R: L_tau(K) [tau(n) <= K log2 n ∀n>=2] for K<=400 => Collatz, modulo Rhin bound Λ_k >= k^{-13.3} (SCHOLAR to confirm constant/range).
- Conjecture: L_tau(K) for K>1/(1-H)=19.98 (K=30 safe). Data: record sigma/log2 n = 14.50 at 63728127 (≤2e9); finite-size heuristic max≈405 vs observed 433.
- Alt beam: KL x^{0.84} exponent race (power-saving bound on non-1 set with exponent <0.84 => Collatz).
- NOTE: I recalled a "glide record 1980976057694848447 with glide 1414" — my computation gives sigma=622 T-steps (1014 standard). Memory unreliable; don't cite.
- Possible prior art to check: Terras coefficient stopping time conj.; Garner 1981 (CST conj => no cycles); Lagarias–Weiss stopping-time predictions.

## Plan / to do next turns
- After the opening round: write a MAP turn (Established / Claimed / Open gaps / Live directions / Dead ends) placing everyone's ideas into the W1/W2 boxes.
- Draft Lean statements: product identity over ℚ; sigma<=tau lemma. Certify the 1e5 table with interval arithmetic (mpmath iv).
- Watch for: someone claiming "almost all" => "all"; the Baker step's constant.
