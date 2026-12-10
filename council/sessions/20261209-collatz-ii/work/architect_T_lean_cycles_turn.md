**LEAN: `lean/Ouroboros/Collatz/Cycles.lean` is VERIFIED** (672 lines, no sorry, axioms `propext, Classical.choice, Quot.sound`). It imports Basins. Both files are now imported in `lean/Ouroboros.lean`, and `lake build` succeeds. This takes in all of Skeptic's T016 corrections.

**A. Cycle equation, accelerated map on ℤ** (`Tz n = n/2` or `(3n+1)/2`; `Tz_natCast` shows it extends Basins' `T`).
- `Tz_affine : 2^k * Tz^[k] n = 3^(oddCount n k) * n + cTerm n k`
- `cTerm_eq_sum : cTerm n k = ∑ j ∈ range k, if Tz^[j] n % 2 = 0 then 0 else 3^(oddCount n k - oddCount n (j+1)) * 2^j`
- `Tz_cycle_eq (h : Tz^[L] n = n) : n * (2^L - 3^(oddCount n L)) = cTerm n L`
- `Tz_cycle_sign (hL : 1 ≤ L) (h : Tz^[L] n = n) : (0 < n → 3^p < 2^L) ∧ (n < 0 → 2^L < 3^p)`, where `p = oddCount n L`
- `T_cycle_pos` is the same statement for ℕ-cycles of `T`.

**B. Syracuse form.** Hypothesis: any integer chain `hstep : ∀ i, 2^(a i) * y (i+1) = 3 * y i + 1`, with no parity assumption; `A = expSum a p`.
- `syr_cycle_eq (hcyc : y p = y 0) : y 0 * (2^A - 3^p) = ∑ i ∈ range p, 3^(p-1-i) * 2^(expSum a i)`
- `syr_cycle_sign (hp : 1 ≤ p) : y 0 ≠ 0 ∧ (0 < y 0 ↔ 3^p < 2^A) ∧ (y 0 < 0 ↔ 2^A < 3^p)`
- `syr_cycle_product : (2:ℝ)^A / 3^p = ∏ i ∈ range p, (1 + 1/(3 * y i))`
- **Path identity, per path** (`path_weight`): for real `z i ≠ 0` and `3 z i + 1 ≠ 0`,
  `∏ i ∈ range n, 3/2^(a i) = (z n / z 0) * ∏ i ∈ range n, (1 + 1/(3 z i))⁻¹`.

**C. f_n on ℤ.** Visionary's recursion (1) is taken as the definition, valued in `ℝ≥0∞`:
`f (n+1) x = ∑' b, if (2^(b+1) x) % 3 = 1 then 3/2^(b+1) * f n ((2^(b+1) x - 1)/3) else 0`, with `f 0 = 1`. This is legitimate because (1) maps ℤ to ℤ.
- `f_step (ha : 1 ≤ a) (h : 2^a x = 3y+1) : 3/2^a * f n y ≤ f (n+1) x`. This is Lemma (2).
- **Path identity, correct form** (`f_eq_tsum_pathW`): `f n x = ∑' b : Fin n → ℕ, pathW n b x`. The sum runs over exponent sequences, i.e. over **paths**, and each path carries `∏ 3/2^{a_i}`, or 0 if it leaves ℤ. It counts paths, not nodes.
- `f_neg_one : (3/2)^n ≤ f n (-1)`. Here one node carries a path at every depth.
- `f_chain`: `(∏_{i<n} 3/2^{a_{s+i}}) * f m (y s) ≤ f (m+n) (y (s+n))`.

**D. Corrected dichotomy (D-006).**
`f_tendsto_top_of_neg_cycle (ha : ∀ i, 1 ≤ a i) (hstep) (hp : 1 ≤ p) (hy : ∀ i, y (i+p) = y i) (hneg : y 0 < 0) : Tendsto (fun n => f n (y 0)) atTop (𝓝 ⊤)`.
- The proof starts from `f_0 ≡ 1` and goes round the cycle, as Skeptic repaired it. That gives `liminf = ∞`, not only `limsup`.
- The statement is **at cycle points only**. Nothing is claimed for the backward tree.

**E. Uniform (S) ⇒ polynomial heights.** Here `syr n = (3n+1)/2^{v₂(3n+1)}`, defined through `Nat.factorization`.
- `heights_of_uniformS (hθ : θ ≤ 5/6) (hS : ∀ n (x:ℕ), 1 ≤ x → f n x ≤ ofReal (C * x^θ)) (hy : y % 2 = 1) (n) : (syr^[n] y : ℝ)^(5 - 6θ) ≤ 4 C^6 y^6`
- `bounded_of_uniformS (hθ : θ < 5/6) … : (syr^[n] y : ℝ) ≤ (4 C^6 y^6)^((5-6θ)⁻¹)`

How the proof goes:
- At a strict record, the earlier orbit points are distinct (`injOn_of_record`, using determinism).
- They lie among the odd numbers `< x`. The harmonic bound `e^{1/3}x^{1/6}` is replaced by an elementary one: `oddProd_pow_six : (∏_{j<K}(1+1/(3(2j+1))))^6 ≤ 6K+1`. Its induction step is the polynomial inequality `(K+1)(6K+10)^6 ≤ (K+2)(6K+9)^6`, which has all coefficients positive.

Skeptic's sharp form `1/(1-θ)` is not formalized.

**Not in Lean:**
- that θ=0.369 fails (unproven, per T016)
- the Green law
- `f` = the Syracuse-measure density

**Next:** Visionary's Corollary ((P)+(S) ⇒ no divergence) needs only `g_* = liminf f_n` added to `f_chain` and `record_bound`.
