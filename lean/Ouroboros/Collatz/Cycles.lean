import Mathlib
import Ouroboros.Collatz.Basins

/-!
# Collatz cycles, the 3-adic path weights, and "uniform (S) ⇒ polynomial heights"

Session 20261209-collatz-ii, ARCHITECT (Lean breakout after the map T010 and the audit T016).

## Part A: the cycle equation for the accelerated map `T` (on ℤ)
* `Tz` : the accelerated map on ℤ (`n/2` or `(3n+1)/2`); `Tz_natCast` : it extends `Basins.T`.
* `Tz_affine` : `2^k · T^k(n) = 3^{p_k} · n + c_k`, `p_k = oddCount n k` (odd steps among the first
  `k`), `c_k = cTerm n k`; `cTerm_eq_sum` gives the standard terms
  `c_k = Σ_{j<k, T^j n odd} 3^{p_k - p_{j+1}} · 2^j`.
* `Tz_cycle_eq` : a cycle `T^L n = n` satisfies `n · (2^L - 3^p) = c_L` (the cycle equation).
* `Tz_cycle_sign` : for a nonzero cycle point (`L ≥ 1`): `n > 0 ⇒ 3^p < 2^L`, `n < 0 ⇒ 2^L < 3^p`.
* `T_cycle_pos` : the same for the ℕ-map `Basins.T`: positive cycles have `3^p < 2^L`.

## Part B: the same for Syracuse-form (fully accelerated) cycles, and the product form
For integer sequences with `2^{a_i} y_{i+1} = 3 y_i + 1` (any `a_i`; no parity hypothesis):
* `syr_affine`, `syr_cycle_eq` : `y_0 (2^A - 3^p) = Σ_{i<p} 3^{p-1-i} 2^{a_0+…+a_{i-1}}` when
  `y_p = y_0`, `A = a_0+…+a_{p-1}`.
* `syr_cycle_sign` : `p ≥ 1` ⇒ `y_0 ≠ 0`, `(0 < y_0 ↔ 3^p < 2^A)`, `(y_0 < 0 ↔ 2^A < 3^p)`.
* `path_weight` (the path identity, per path):
  `∏_{i<n} 3/2^{a_i} = (z_n/z_0) ∏_{i<n} (1 + 1/(3 z_i))⁻¹`.
* `syr_cycle_product` : `2^A / 3^p = ∏_{i<p} (1 + 1/(3 y_i))` on a cycle.

## Part C: the 3-adic Syracuse densities on ℤ and the path identity for `f_n`
* `f n x` : Visionary's recursion (1) (T008) taken as the definition on ℤ, valued in `ℝ≥0∞`:
  `f 0 = 1`, `f (n+1) x = Σ_{a ≥ 1, 3 ∣ 2^a x - 1} 3/2^a · f n ((2^a x - 1)/3)`.
  (Recursion (1) maps integers to integers, so it closes up on ℤ; this is `3^n P(X ≡ x mod 3^n)`
  restricted to ℤ, by Visionary (1), audited SOUND in T016. Only the recursion is used here.)
* `f_step` : Visionary's Lemma (2): `2^a x = 3y + 1`, `a ≥ 1` ⇒ `3/2^a · f n y ≤ f (n+1) x`.
* `f_eq_tsum_pathW` : `f n x = Σ_{(a_1,…,a_n)} pathW n a x`, a sum over exponent sequences, i.e.
  over backward PATHS, each weighted by `∏ 3/2^{a_i}` (and `0` if the path leaves ℤ).
  It counts paths, not generation-`n` nodes (they differ on cycles: at `x = -1` the single node
  `-1` carries the path `(1,1,…,1)` at every depth, see `f_neg_one`).
* `f_chain` : along any forward chain `f_{m+n}(y_{s+n}) ≥ (∏ 3/2^{a_{s+i}}) f_m(y_s)`.

## Part D: the CORRECTED cycle dichotomy (Skeptic T016; dead end D-006)
* `f_tendsto_top_of_neg_cycle` : on an integer cycle with `y_0 < 0` (so `2^A < 3^p`),
  `f_n(y_0) → ∞` (hence `g_* = liminf f_n = ∞`) AT THE CYCLE POINTS. The T010 claim "and on its
  whole backward tree" is FALSE (numerics in T016) and is NOT stated here.
* `f_neg_one` : `(3/2)^n ≤ f n (-1)`.

## Part E: uniform (S) ⇒ polynomial heights
* `syr`, `syrExp` : the Syracuse map on ℕ, `2^{syrExp n} · syr n = 3n+1`, `syr n` odd.
* `heights_of_uniformS` : if `f n x ≤ C x^θ` for all `n` and all integers `x ≥ 1` (θ ≤ 5/6), then
  every Syracuse orbit from an odd `y ≥ 1` satisfies `(S^n y)^{5-6θ} ≤ 4 C^6 y^6`.
* `bounded_of_uniformS` : for θ < 5/6, `S^n y ≤ (4 C^6 y^6)^{1/(5-6θ)}` for all `n`.
-/

namespace Ouroboros.Collatz

open Finset Filter Topology
open scoped ENNReal

/-! ## Part A -/

/-- The accelerated Collatz map on ℤ. -/
def Tz (n : ℤ) : ℤ := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

lemma Tz_natCast (n : ℕ) : Tz (n : ℤ) = (T n : ℤ) := by
  unfold Tz T
  split_ifs with h1 h2 h2 <;> omega

lemma Tz_iterate_natCast (n k : ℕ) : Tz^[k] (n : ℤ) = ((T^[k] n : ℕ) : ℤ) := by
  induction k with
  | zero => rfl
  | succ k ih => rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih, Tz_natCast]

lemma two_mul_Tz_even {m : ℤ} (h : m % 2 = 0) : 2 * Tz m = m := by
  unfold Tz; rw [if_pos h]; omega

lemma two_mul_Tz_odd {m : ℤ} (h : ¬ m % 2 = 0) : 2 * Tz m = 3 * m + 1 := by
  unfold Tz; rw [if_neg h]; omega

/-- Number of odd steps among the first `k` steps of the orbit of `n`. -/
def oddCount (n : ℤ) : ℕ → ℕ
  | 0 => 0
  | k + 1 => oddCount n k + if Tz^[k] n % 2 = 0 then 0 else 1

/-- The additive term `c_k` of the affine form of `T^k`. -/
def cTerm (n : ℤ) : ℕ → ℤ
  | 0 => 0
  | k + 1 => if Tz^[k] n % 2 = 0 then cTerm n k else 3 * cTerm n k + 2 ^ k

/-- Affine form of the iterates: `2^k T^k(n) = 3^{p_k} n + c_k`. -/
theorem Tz_affine (n : ℤ) (k : ℕ) :
    2 ^ k * Tz^[k] n = 3 ^ (oddCount n k) * n + cTerm n k := by
  induction k with
  | zero => simp [oddCount, cTerm]
  | succ k ih =>
    rw [Function.iterate_succ_apply']
    simp only [oddCount, cTerm]
    by_cases h : Tz^[k] n % 2 = 0
    · rw [if_pos h, if_pos h, pow_succ, mul_comm (2 ^ k) 2, mul_assoc, ← mul_assoc 2 (2 ^ k),
        mul_comm 2 (2 ^ k), mul_assoc, two_mul_Tz_even h]
      simpa using ih
    · rw [if_neg h, if_neg h, pow_succ, mul_assoc, two_mul_Tz_odd h, pow_succ]
      linear_combination 3 * ih

lemma oddCount_mono (n : ℤ) {j k : ℕ} (h : j ≤ k) : oddCount n j ≤ oddCount n k := by
  induction k with
  | zero => simp at h; subst h; rfl
  | succ k ih =>
    rcases Nat.lt_or_ge j (k + 1) with h' | h'
    · have := ih (by omega); simp only [oddCount]; omega
    · rw [show j = k + 1 by omega]

/-- The standard terms: `c_k = Σ_{j<k, T^j n odd} 3^{p_k - p_{j+1}} 2^j`. -/
theorem cTerm_eq_sum (n : ℤ) (k : ℕ) :
    cTerm n k = ∑ j ∈ range k,
      if Tz^[j] n % 2 = 0 then 0 else (3 : ℤ) ^ (oddCount n k - oddCount n (j + 1)) * 2 ^ j := by
  induction k with
  | zero => simp [cTerm]
  | succ k ih =>
    rw [sum_range_succ]
    by_cases h : Tz^[k] n % 2 = 0
    · simp only [cTerm, if_pos h, add_zero]
      rw [ih]
      refine sum_congr rfl fun j _ => ?_
      simp [oddCount, h]
    · simp only [cTerm, if_neg h]
      rw [ih, mul_sum]
      congr 1
      · refine sum_congr rfl fun j hj => ?_
        have hj' : j + 1 ≤ k := by simp at hj; omega
        have hm := oddCount_mono n hj'
        split_ifs with h2
        · simp
        · have hk1 : oddCount n (k + 1) = oddCount n k + 1 := by simp [oddCount, h]
          have : oddCount n (k + 1) - oddCount n (j + 1)
              = (oddCount n k - oddCount n (j + 1)) + 1 := by
            rw [hk1]; omega
          rw [this, pow_succ]; ring
      · simp [oddCount, h]

lemma cTerm_nonneg (n : ℤ) (k : ℕ) : 0 ≤ cTerm n k := by
  induction k with
  | zero => simp [cTerm]
  | succ k ih => simp only [cTerm]; split_ifs <;> positivity

lemma cTerm_pos (n : ℤ) (k : ℕ) (h : 1 ≤ oddCount n k) : 0 < cTerm n k := by
  induction k with
  | zero => simp [oddCount] at h
  | succ k ih =>
    simp only [cTerm]
    by_cases hk : Tz^[k] n % 2 = 0
    · rw [if_pos hk]; apply ih; simpa [oddCount, hk] using h
    · rw [if_neg hk]; have := cTerm_nonneg n k; positivity

lemma cTerm_eq_zero (n : ℤ) (k : ℕ) (h : oddCount n k = 0) : cTerm n k = 0 := by
  induction k with
  | zero => rfl
  | succ k ih =>
    simp only [oddCount] at h
    have hk : Tz^[k] n % 2 = 0 := by by_contra hk; rw [if_neg hk] at h; omega
    rw [if_pos hk] at h
    simp only [cTerm, if_pos hk]; exact ih (by omega)

/-- **The cycle equation** for the accelerated map: if `T^L n = n` then
`n (2^L - 3^p) = c_L` with `p = oddCount n L` and `c_L = cTerm n L` (see `cTerm_eq_sum`). -/
theorem Tz_cycle_eq (n : ℤ) (L : ℕ) (h : Tz^[L] n = n) :
    n * (2 ^ L - 3 ^ (oddCount n L)) = cTerm n L := by
  have := Tz_affine n L
  rw [h] at this
  linear_combination this

/-- **Sign of `2^L - 3^p` on cycles** (the corrected dichotomy, on the cycle itself):
positive cycles have `3^p < 2^L`, negative cycles have `2^L < 3^p`. -/
theorem Tz_cycle_sign (n : ℤ) (L : ℕ) (hL : 1 ≤ L) (h : Tz^[L] n = n) :
    (0 < n → (3 : ℤ) ^ (oddCount n L) < 2 ^ L) ∧ (n < 0 → (2 : ℤ) ^ L < 3 ^ (oddCount n L)) := by
  have heq := Tz_cycle_eq n L h
  have hc : n ≠ 0 → 0 < cTerm n L := by
    intro hn
    apply cTerm_pos
    by_contra h0
    push Not at h0
    have h0' : oddCount n L = 0 := by omega
    rw [cTerm_eq_zero n L h0', h0', pow_zero] at heq
    have : (2 : ℤ) ^ L ≠ 1 := by
      have : (2 : ℤ) ^ 1 ≤ 2 ^ L := pow_le_pow_right₀ (by norm_num) hL
      intro h1; rw [h1] at this; norm_num at this
    rcases mul_eq_zero.1 heq with h1 | h1
    · exact hn h1
    · exact this (by linarith)
  constructor
  · intro hn
    have := hc hn.ne'
    rw [← heq] at this
    have := pos_of_mul_pos_right this hn.le
    linarith
  · intro hn
    have := hc hn.ne
    rw [← heq] at this
    have : (2 : ℤ) ^ L - 3 ^ oddCount n L < 0 := by
      by_contra hc'; push Not at hc'; nlinarith
    linarith

/-- Positive cycles of the ℕ-map `T` (Basins): `3^p < 2^L`. -/
theorem T_cycle_pos (y L : ℕ) (hy : 1 ≤ y) (hL : 1 ≤ L) (h : T^[L] y = y) :
    (3 : ℤ) ^ (oddCount y L) < 2 ^ L := by
  refine (Tz_cycle_sign y L hL ?_).1 (by exact_mod_cast hy)
  rw [Tz_iterate_natCast, h]

/-! ## Part B -/

/-- Partial exponent sums `A_k = a_0 + … + a_{k-1}`. -/
def expSum (a : ℕ → ℕ) (k : ℕ) : ℕ := ∑ i ∈ range k, a i

/-- Affine form along a Syracuse-type chain `2^{a_i} y_{i+1} = 3 y_i + 1`. -/
theorem syr_affine (y : ℕ → ℤ) (a : ℕ → ℕ) (hstep : ∀ i, 2 ^ (a i) * y (i + 1) = 3 * y i + 1)
    (k : ℕ) :
    2 ^ (expSum a k) * y k = 3 ^ k * y 0 + ∑ i ∈ range k, 3 ^ (k - 1 - i) * 2 ^ (expSum a i) := by
  induction k with
  | zero => simp [expSum]
  | succ k ih =>
    have hA : expSum a (k + 1) = expSum a k + a k := by simp [expSum, sum_range_succ]
    rw [hA, pow_add, mul_assoc, hstep k, sum_range_succ, show k + 1 - 1 - k = 0 by omega, pow_zero,
      one_mul]
    have hs : ∑ i ∈ range k, (3 : ℤ) ^ (k + 1 - 1 - i) * 2 ^ (expSum a i)
        = 3 * ∑ i ∈ range k, (3 : ℤ) ^ (k - 1 - i) * 2 ^ (expSum a i) := by
      rw [mul_sum]
      refine sum_congr rfl fun i hi => ?_
      simp at hi
      rw [show k + 1 - 1 - i = (k - 1 - i) + 1 by omega, pow_succ]; ring
    rw [hs]
    linear_combination 3 * ih

/-- **The cycle equation, Syracuse form**:
`y_0 (2^A - 3^p) = Σ_{i<p} 3^{p-1-i} 2^{A_i}`. -/
theorem syr_cycle_eq (y : ℕ → ℤ) (a : ℕ → ℕ) (hstep : ∀ i, 2 ^ (a i) * y (i + 1) = 3 * y i + 1)
    (p : ℕ) (hcyc : y p = y 0) :
    y 0 * (2 ^ (expSum a p) - 3 ^ p) = ∑ i ∈ range p, 3 ^ (p - 1 - i) * 2 ^ (expSum a i) := by
  have := syr_affine y a hstep p
  rw [hcyc] at this
  linear_combination this

/-- **Sign dichotomy on cycles** (Syracuse form): for `p ≥ 1` odd steps, the cycle point is
nonzero and `sign(y_0) = sign(2^A - 3^p)`. -/
theorem syr_cycle_sign (y : ℕ → ℤ) (a : ℕ → ℕ) (hstep : ∀ i, 2 ^ (a i) * y (i + 1) = 3 * y i + 1)
    (p : ℕ) (hp : 1 ≤ p) (hcyc : y p = y 0) :
    y 0 ≠ 0 ∧ (0 < y 0 ↔ (3 : ℤ) ^ p < 2 ^ (expSum a p)) ∧
      (y 0 < 0 ↔ (2 : ℤ) ^ (expSum a p) < 3 ^ p) := by
  have heq := syr_cycle_eq y a hstep p hcyc
  have hR : 0 < ∑ i ∈ range p, (3 : ℤ) ^ (p - 1 - i) * 2 ^ (expSum a i) :=
    sum_pos (fun i _ => by positivity) ⟨0, by simp; omega⟩
  rw [← heq] at hR
  refine ⟨fun h => by rw [h] at hR; simp at hR, ⟨fun h => ?_, fun h => ?_⟩, ⟨fun h => ?_, fun h => ?_⟩⟩
  · have := pos_of_mul_pos_right hR h.le; linarith
  · by_contra h'; push Not at h'
    have : y 0 * (2 ^ expSum a p - 3 ^ p) ≤ 0 :=
      mul_nonpos_of_nonpos_of_nonneg h' (by linarith)
    linarith
  · by_contra h'; push Not at h'
    have : y 0 * (2 ^ expSum a p - 3 ^ p) ≤ 0 := mul_nonpos_of_nonpos_of_nonneg h.le (by linarith)
    linarith
  · by_contra h'; push Not at h'
    have : y 0 * (2 ^ expSum a p - 3 ^ p) ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos h' (by linarith)
    linarith

/-- **The path identity** (per path). For any chain `2^{a_i} z_{i+1} = 3 z_i + 1` of nonzero
reals (e.g. a forward Syracuse orbit, or a backward path read forward),
`∏_{i<n} 3/2^{a_i} = (z_n / z_0) · ∏_{i<n} (1 + 1/(3 z_i))⁻¹`. -/
theorem path_weight (z : ℕ → ℝ) (a : ℕ → ℕ) (hz : ∀ i, z i ≠ 0) (hz' : ∀ i, 3 * z i + 1 ≠ 0)
    (hstep : ∀ i, 2 ^ (a i) * z (i + 1) = 3 * z i + 1) (n : ℕ) :
    ∏ i ∈ range n, (3 / 2 ^ (a i) : ℝ) = (z n / z 0) * ∏ i ∈ range n, (1 + 1 / (3 * z i))⁻¹ := by
  induction n with
  | zero => simp [hz 0]
  | succ n ih =>
    rw [prod_range_succ, prod_range_succ, ih]
    have h2 : (2 : ℝ) ^ (a n) = (3 * z n + 1) / z (n + 1) := by
      rw [eq_div_iff (hz (n + 1))]; exact hstep n
    have h3 : (1 + 1 / (3 * z n)) = (3 * z n + 1) / (3 * z n) := by
      field_simp [hz n]
    rw [h2, h3]
    have := hz n; have := hz' n; have := hz 0; have := hz (n + 1)
    field_simp

/-- **Product form of the cycle equation**: `2^A / 3^p = ∏_{i<p} (1 + 1/(3 y_i))`.
It is `> 1` on positive cycles and `< 1` on negative ones (each factor is). -/
theorem syr_cycle_product (y : ℕ → ℤ) (a : ℕ → ℕ)
    (hstep : ∀ i, 2 ^ (a i) * y (i + 1) = 3 * y i + 1) (p : ℕ) (hp : 1 ≤ p)
    (hcyc : y p = y 0) :
    (2 : ℝ) ^ (expSum a p) / 3 ^ p = ∏ i ∈ range p, (1 + 1 / (3 * (y i : ℝ))) := by
  have hz' : ∀ i, (3 * (y i : ℝ) + 1) ≠ 0 := fun i => by
    have : 3 * y i + 1 ≠ 0 := by omega
    exact_mod_cast this
  have hz : ∀ i, (y i : ℝ) ≠ 0 := by
    intro i
    cases i with
    | zero =>
      have := (syr_cycle_sign y a hstep p hp hcyc).1; exact_mod_cast this
    | succ i =>
      intro h0
      have := hstep i
      rw [show y (i + 1) = 0 by exact_mod_cast h0, mul_zero] at this
      omega
  have hstepR : ∀ i, (2 : ℝ) ^ (a i) * (y (i + 1) : ℝ) = 3 * (y i : ℝ) + 1 := fun i => by
    exact_mod_cast hstep i
  have hw := path_weight (fun i => (y i : ℝ)) a hz hz' hstepR p
  simp only [hcyc, div_self (hz 0), one_mul] at hw
  rw [prod_inv_distrib] at hw
  have hA : ∏ i ∈ range p, (3 / 2 ^ (a i) : ℝ) = 3 ^ p / 2 ^ (expSum a p) := by
    rw [prod_div_distrib, prod_const, card_range, prod_pow_eq_pow_sum, expSum]
  rw [hA] at hw
  rw [show (2 : ℝ) ^ expSum a p / 3 ^ p = (3 ^ p / 2 ^ expSum a p)⁻¹ by rw [inv_div], hw,
    inv_inv]

/-! ## Part C -/

/-- Visionary's 3-adic Syracuse densities, restricted to ℤ, defined by recursion (1):
`f 0 x = 1`, `f (n+1) x = Σ_{b ≥ 0} [2^{b+1} x ≡ 1 (3)] · 3/2^{b+1} · f n ((2^{b+1} x - 1)/3)`.
(The exponent is `a = b + 1 ≥ 1`.) -/
noncomputable def f : ℕ → ℤ → ℝ≥0∞
  | 0, _ => 1
  | n + 1, x => ∑' b : ℕ, if (2 ^ (b + 1) * x) % 3 = 1 then
      (3 / 2 ^ (b + 1)) * f n ((2 ^ (b + 1) * x - 1) / 3) else 0

@[simp] lemma f_zero (x : ℤ) : f 0 x = 1 := rfl

/-- **Visionary's Lemma (2)**: if `2^a x = 3y + 1` with `a ≥ 1` (e.g. `x = S y`, the Syracuse
step), then `3/2^a · f_n(y) ≤ f_{n+1}(x)`. -/
theorem f_step {n : ℕ} {x y : ℤ} {a : ℕ} (ha : 1 ≤ a) (h : 2 ^ a * x = 3 * y + 1) :
    (3 / 2 ^ a) * f n y ≤ f (n + 1) x := by
  obtain ⟨b, rfl⟩ : ∃ b, a = b + 1 := ⟨a - 1, by omega⟩
  rw [f]
  refine le_trans (le_of_eq ?_) (ENNReal.le_tsum b)
  have h1 : (2 ^ (b + 1) * x) % 3 = 1 := by rw [h]; omega
  have h2 : (2 ^ (b + 1) * x - 1) / 3 = y := by rw [h]; omega
  rw [if_pos h1, h2]

/-- Weight of one backward path with exponent sequence `(b_0+1, …, b_{n-1}+1)` from `x`:
`∏ 3/2^{a_i}` if every preimage `(2^{a_i} y_i - 1)/3` is an integer, `0` otherwise. -/
noncomputable def pathW : (n : ℕ) → (Fin n → ℕ) → ℤ → ℝ≥0∞
  | 0, _, _ => 1
  | n + 1, b, x => if (2 ^ (b 0 + 1) * x) % 3 = 1 then
      (3 / 2 ^ (b 0 + 1)) * pathW n (fun i => b i.succ) ((2 ^ (b 0 + 1) * x - 1) / 3) else 0

/-- **Path identity for `f_n`**: `f_n(x)` is the sum, over all backward PATHS of length `n`
(exponent sequences), of the path weights. With `path_weight`, each nonzero term equals
`(x / y_n) ∏ (1 + 1/(3 y_i))⁻¹` along its path. (Paths, not nodes: see `f_neg_one`.) -/
theorem f_eq_tsum_pathW (n : ℕ) (x : ℤ) : f n x = ∑' b : Fin n → ℕ, pathW n b x := by
  induction n generalizing x with
  | zero => simp [pathW]
  | succ n ih =>
    rw [f, ← (Fin.consEquiv fun _ => ℕ).tsum_eq, tsum_prod']
    refine tsum_congr fun b0 => ?_
    simp only [Fin.consEquiv_apply, pathW, Fin.cons_zero, Fin.cons_succ]
    split_ifs
    · rw [ih, ENNReal.tsum_mul_left]
    · simp

/-- Chain lemma: along a forward chain `2^{a_i} y_{i+1} = 3 y_i + 1` (`a_i ≥ 1`),
`(∏_{i<n} 3/2^{a_{s+i}}) · f_m(y_s) ≤ f_{m+n}(y_{s+n})`. -/
theorem f_chain (y : ℕ → ℤ) (a : ℕ → ℕ) (ha : ∀ i, 1 ≤ a i)
    (hstep : ∀ i, 2 ^ (a i) * y (i + 1) = 3 * y i + 1) (m s n : ℕ) :
    (∏ i ∈ range n, (3 / 2 ^ (a (s + i)) : ℝ≥0∞)) * f m (y s) ≤ f (m + n) (y (s + n)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [prod_range_succ, mul_comm (∏ i ∈ range n, _) _, mul_assoc]
    calc (3 / 2 ^ a (s + n) : ℝ≥0∞) * ((∏ i ∈ range n, 3 / 2 ^ a (s + i)) * f m (y s))
        ≤ (3 / 2 ^ a (s + n)) * f (m + n) (y (s + n)) := by gcongr
      _ ≤ f (m + n + 1) (y (s + n + 1)) := f_step (ha _) (hstep _)
      _ = f (m + (n + 1)) (y (s + (n + 1))) := by rw [← add_assoc, ← add_assoc]

lemma three_div_two_pow_ne_zero (a : ℕ) : (3 / 2 ^ a : ℝ≥0∞) ≠ 0 :=
  ENNReal.div_ne_zero.2 ⟨by norm_num, by simp⟩

lemma three_div_two_pow_eq_ofReal (a : ℕ) :
    (3 / 2 ^ a : ℝ≥0∞) = ENNReal.ofReal (3 / 2 ^ a) := by
  rw [ENNReal.ofReal_div_of_pos (by positivity), ENNReal.ofReal_pow (by norm_num)]
  norm_num

/-! ## Part D -/

/-- `-1` is the fixed point of `y ↦ (3y+1)/2`; the constant path `(1,1,…)` gives
`(3/2)^n ≤ f_n(-1)`. -/
theorem f_neg_one (n : ℕ) : (3 / 2 : ℝ≥0∞) ^ n ≤ f n (-1) := by
  have := f_chain (fun _ => -1) (fun _ => 1) (fun _ => le_rfl) (fun _ => by norm_num) 0 0 n
  simpa using this

/-- **The corrected cycle dichotomy (negative side).** Let `y` be an integer cycle of period
`p ≥ 1` of the Syracuse type (`2^{a_i} y_{i+1} = 3 y_i + 1`, `a_i ≥ 1`, `y_{i+p} = y_i`) with
`y_0 < 0`. Then `f_n(y_0) → ∞`, so `g_*(y_0) = liminf f_n(y_0) = ∞`.
This is a statement AT THE CYCLE POINTS only (Skeptic T016: it does not spread to the
backward tree, D-006). -/
theorem f_tendsto_top_of_neg_cycle (y : ℕ → ℤ) (a : ℕ → ℕ) (ha : ∀ i, 1 ≤ a i)
    (hstep : ∀ i, 2 ^ (a i) * y (i + 1) = 3 * y i + 1) (p : ℕ) (hp : 1 ≤ p)
    (hy : ∀ i, y (i + p) = y i) (hneg : y 0 < 0) :
    Tendsto (fun n => f n (y 0)) atTop (𝓝 ⊤) := by
  -- the exponents are periodic too
  have hne : ∀ i, y (i + 1) ≠ 0 := fun i h0 => by
    have := hstep i; rw [h0, mul_zero] at this; omega
  have haP : ∀ i, a (i + p) = a i := by
    intro i
    have h1 := hstep (i + p)
    rw [show i + p + 1 = (i + 1) + p by omega, hy, hy, ← hstep i] at h1
    have h2 : (2 : ℤ) ^ a (i + p) = 2 ^ a i := mul_right_cancel₀ (hne i) h1
    have h3 : ((2 ^ a (i + p) : ℕ) : ℤ) = ((2 ^ a i : ℕ) : ℤ) := by push_cast; exact h2
    exact Nat.pow_right_injective le_rfl (by exact_mod_cast h3)
  have haP' : ∀ j i, a (i + j * p) = a i := by
    intro j; induction j with
    | zero => simp
    | succ j ih => intro i; rw [show i + (j + 1) * p = (i + j * p) + p by ring, haP, ih]
  have hyP' : ∀ j i, y (i + j * p) = y i := by
    intro j; induction j with
    | zero => simp
    | succ j ih => intro i; rw [show i + (j + 1) * p = (i + j * p) + p by ring, hy, ih]
  -- the cycle multiplier R = 3^p / 2^A > 1
  have hsign := (syr_cycle_sign y a hstep p hp (by simpa using hy 0)).2.2.1 hneg
  set ρ : ℝ := 3 ^ p / 2 ^ expSum a p with hρ
  have hρ1 : 1 < ρ := by
    rw [hρ, one_lt_div (by positivity)]; exact_mod_cast hsign
  have hR : (∏ i ∈ range p, (3 / 2 ^ a i : ℝ≥0∞)) = ENNReal.ofReal ρ := by
    simp_rw [three_div_two_pow_eq_ofReal]
    rw [← ENNReal.ofReal_prod_of_nonneg (fun i _ => by positivity), hρ, prod_div_distrib,
      prod_const, card_range, prod_pow_eq_pow_sum, expSum]
  -- windows of k full periods starting at p
  have hwin : ∀ k, (∏ i ∈ range (k * p), (3 / 2 ^ a (p + i) : ℝ≥0∞)) = ENNReal.ofReal ρ ^ k := by
    intro k; induction k with
    | zero => simp
    | succ k ih =>
      rw [show (k + 1) * p = k * p + p by ring, prod_range_add, ih, pow_succ, ← hR]
      congr 1
      refine prod_congr rfl fun i _ => ?_
      rw [show p + (k * p + i) = i + (k + 1) * p by ring, haP']
  -- the constants c_r = f_r(y_p) > 0 for r < p
  set c : ℝ≥0∞ := (range p).inf (fun r => f r (y p)) with hc
  have hc0 : c ≠ 0 := by
    rw [hc]
    intro h0
    rw [← bot_eq_zero, Finset.inf_eq_bot_iff] at h0
    obtain ⟨r, hr, hr0⟩ := h0
    rw [bot_eq_zero] at hr0
    simp at hr
    have hch := f_chain y a ha hstep 0 (p - r) r
    rw [show p - r + r = p by omega, zero_add, hr0, f_zero, mul_one, nonpos_iff_eq_zero,
      prod_eq_zero_iff] at hch
    obtain ⟨i, -, hi⟩ := hch
    exact three_div_two_pow_ne_zero _ hi
  -- main lower bound: f_n(y_0) ≥ R^{n/p} · c
  have hlow : ∀ n, ENNReal.ofReal ρ ^ (n / p) * c ≤ f n (y 0) := by
    intro n
    have hn : n = n % p + (n / p) * p := by
      have := Nat.mod_add_div n p; rw [mul_comm] at this; omega
    have hch := f_chain y a ha hstep (n % p) p ((n / p) * p)
    rw [hwin, ← hn, show p + n / p * p = 0 + (n / p + 1) * p by ring, hyP'] at hch
    refine le_trans ?_ hch
    gcongr
    rw [hc]
    exact Finset.inf_le (by simp; exact Nat.mod_lt n (by omega))
  refine tendsto_nhds_top_mono' ?_ hlow
  have h1 : Tendsto (fun n => ENNReal.ofReal ρ ^ (n / p)) atTop (𝓝 ⊤) := by
    have := ENNReal.tendsto_pow_atTop_nhds_top_iff.2
      (show 1 < ENNReal.ofReal ρ by rw [← ENNReal.ofReal_one]; exact (ENNReal.ofReal_lt_ofReal_iff (by linarith)).2 hρ1)
    exact this.comp (Nat.tendsto_div_const_atTop (by omega))
  have := ENNReal.Tendsto.mul_const (b := c) h1 (Or.inl ENNReal.top_ne_zero)
  rwa [ENNReal.top_mul hc0] at this

/-! ## Part E -/

/-- `v_2(3n+1)`. -/
def syrExp (n : ℕ) : ℕ := (3 * n + 1).factorization 2

/-- The Syracuse map on ℕ: `S n = (3n+1) / 2^{v_2(3n+1)}`. -/
def syr (n : ℕ) : ℕ := (3 * n + 1) / 2 ^ syrExp n

lemma syr_spec (n : ℕ) : 2 ^ syrExp n * syr n = 3 * n + 1 :=
  Nat.ordProj_mul_ordCompl_eq_self (3 * n + 1) 2

lemma syr_odd (n : ℕ) : syr n % 2 = 1 :=
  Nat.two_dvd_ne_zero.mp (Nat.not_dvd_ordCompl Nat.prime_two (by omega))

lemma syrExp_pos {n : ℕ} (h : n % 2 = 1) : 1 ≤ syrExp n :=
  Nat.Prime.factorization_pos_of_dvd Nat.prime_two (by omega) (by omega)

lemma syr_iterate_odd {y : ℕ} (hy : y % 2 = 1) (i : ℕ) : syr^[i] y % 2 = 1 := by
  cases i with
  | zero => exact hy
  | succ i => rw [Function.iterate_succ_apply']; exact syr_odd _

lemma prod_le_prod_of_subset_one_le_real {s t : Finset ℕ} (h : s ⊆ t) (g : ℕ → ℝ)
    (hg : ∀ i ∈ t, 1 ≤ g i) : ∏ i ∈ s, g i ≤ ∏ i ∈ t, g i := by
  rw [← prod_sdiff h]
  have h1 : 1 ≤ ∏ i ∈ t \ s, g i := by
    calc (1 : ℝ) = ∏ i ∈ t \ s, (1 : ℝ) := by simp
      _ ≤ _ := prod_le_prod₀ (fun _ _ => zero_le_one) (fun i hi => hg i (mem_sdiff.1 hi).1)
  have h2 : 0 ≤ ∏ i ∈ s, g i := prod_nonneg fun i hi => le_trans zero_le_one (hg i (h hi))
  nlinarith

/-- `∏_{j<K} (1 + 1/(3(2j+1)))^6 ≤ 6K + 1`: the product over ALL odd numbers below `2K`
(this replaces the harmonic bound `e^{1/3} x^{1/6}` of T008/T010 by `(4x)^{1/6}`). -/
lemma oddProd_pow_six (K : ℕ) :
    (∏ j ∈ range K, (1 + 1 / (3 * (2 * (j : ℝ) + 1)))) ^ 6 ≤ 6 * K + 1 := by
  have key : ∀ K : ℕ,
      (∏ j ∈ range (K + 1), (1 + 1 / (3 * (2 * (j : ℝ) + 1)))) ^ 6 ≤ 6 * ((K : ℝ) + 1) := by
    intro K
    induction K with
    | zero => norm_num
    | succ K ih =>
      rw [prod_range_succ, mul_pow]
      have hK : (0 : ℝ) ≤ K := Nat.cast_nonneg K
      have ht : (1 + 1 / (3 * (2 * ((K + 1 : ℕ) : ℝ) + 1))) = (6 * (K : ℝ) + 10) / (6 * K + 9) := by
        push_cast; field_simp; ring
      rw [ht, div_pow]
      have hpoly : 0 ≤ ((K : ℝ) + 2) * (6 * K + 9) ^ 6 - ((K : ℝ) + 1) * (6 * K + 10) ^ 6 := by
        ring_nf; positivity
      have hB : (0 : ℝ) < (6 * K + 9) ^ 6 := by positivity
      calc (∏ j ∈ range (K + 1), (1 + 1 / (3 * (2 * (j : ℝ) + 1)))) ^ 6
            * ((6 * (K : ℝ) + 10) ^ 6 / (6 * K + 9) ^ 6)
          ≤ 6 * ((K : ℝ) + 1) * ((6 * (K : ℝ) + 10) ^ 6 / (6 * K + 9) ^ 6) := by gcongr
        _ ≤ 6 * (((K + 1 : ℕ) : ℝ) + 1) := by
          rw [mul_div_assoc', div_le_iff₀ hB]; push_cast; nlinarith
  cases K with
  | zero => simp
  | succ K => have := key K; push_cast; linarith

/-- In a deterministic sequence, at a strict record time the earlier values are distinct. -/
lemma injOn_of_record (g : ℕ → ℕ) (z : ℕ → ℕ) (hz : ∀ i, z (i + 1) = g (z i)) (n : ℕ)
    (hrec : ∀ i < n, z i < z n) : Set.InjOn z (range n : Set ℕ) := by
  have key : ∀ i j, i < j → j < n → z i = z j → False := by
    intro i j hij hjn heq
    have per : ∀ m, z (i + m) = z (j + m) := by
      intro m; induction m with
      | zero => simpa using heq
      | succ m ih => rw [← add_assoc, ← add_assoc, hz, hz, ih]
    have h1 := per (n - j)
    rw [show j + (n - j) = n by omega] at h1
    have := hrec (i + (n - j)) (by omega)
    omega
  intro i hi j hj hij
  simp only [coe_range, Set.mem_Iio] at hi hj
  rcases lt_trichotomy i j with h | h | h
  · exact (key i j h hj hij).elim
  · exact h
  · exact (key j i h hi hij.symm).elim

/-- Every time is dominated by an earlier-or-equal strict record time. -/
lemma exists_record (z : ℕ → ℕ) (n : ℕ) :
    ∃ k ≤ n, (∀ i < k, z i < z k) ∧ z n ≤ z k := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    by_cases h : ∀ i < n, z i < z n
    · exact ⟨n, le_rfl, h, le_rfl⟩
    · push Not at h
      obtain ⟨i, hi, hle⟩ := h
      obtain ⟨k, hk, hrec, hik⟩ := ih i hi
      exact ⟨k, by omega, hrec, le_trans hle hik⟩

/-- The record bound: if `f_n(x) ≤ C x^θ` for all `n` and integers `x ≥ 1`, then at every strict
record time `k` of the Syracuse orbit of an odd `y ≥ 1`, `x = S^k y` satisfies
`x^{5-6θ} ≤ 4 C^6 y^6`. -/
theorem record_bound (C θ : ℝ)
    (hS : ∀ (n : ℕ) (x : ℕ), 1 ≤ x → f n x ≤ ENNReal.ofReal (C * (x : ℝ) ^ θ))
    (y : ℕ) (hy : y % 2 = 1) (k : ℕ) (hrec : ∀ i < k, syr^[i] y < syr^[k] y) :
    ((syr^[k] y : ℕ) : ℝ) ^ (5 - 6 * θ) ≤ 4 * C ^ 6 * (y : ℝ) ^ 6 := by
  set z : ℕ → ℕ := fun i => syr^[i] y with hzdef
  have hzodd : ∀ i, z i % 2 = 1 := syr_iterate_odd hy
  have hzsucc : ∀ i, z (i + 1) = syr (z i) := fun i => Function.iterate_succ_apply' syr i y
  have hstepZ : ∀ i, 2 ^ (syrExp (z i)) * ((z (i + 1) : ℕ) : ℤ) = 3 * (z i : ℤ) + 1 := by
    intro i; rw [hzsucc]; exact_mod_cast syr_spec (z i)
  have haZ : ∀ i, 1 ≤ syrExp (z i) := fun i => syrExp_pos (hzodd i)
  set x : ℕ := z k with hxdef
  have hx1 : 1 ≤ x := by have := hzodd k; omega
  have hxR : (0 : ℝ) < x := by exact_mod_cast hx1
  have hy1 : (0 : ℝ) < y := by
    have : 1 ≤ y := by omega
    exact_mod_cast this
  -- (1) the chain lower bound and (S)
  have hch := f_chain (fun i => (z i : ℤ)) (fun i => syrExp (z i)) haZ hstepZ 0 0 k
  simp only [zero_add, f_zero, mul_one] at hch
  have hup := hS k x hx1
  set w : ℝ := ∏ i ∈ range k, (3 / 2 ^ syrExp (z i) : ℝ) with hwdef
  have hwpos : 0 < w := prod_pos fun i _ => by positivity
  have hwE : (∏ i ∈ range k, (3 / 2 ^ syrExp (z i) : ℝ≥0∞)) = ENNReal.ofReal w := by
    simp_rw [three_div_two_pow_eq_ofReal]
    rw [← ENNReal.ofReal_prod_of_nonneg (fun i _ => by positivity)]
  rw [hwE] at hch
  have hw : w ≤ C * (x : ℝ) ^ θ := by
    rcases (ENNReal.ofReal_le_ofReal_iff').1 (le_trans hch hup) with h | h
    · exact h
    · linarith
  -- (2) the path identity
  have hzpos : ∀ i, (0 : ℝ) < z i := fun i => by
    have := hzodd i; have : 1 ≤ z i := by omega
    exact_mod_cast this
  have hpath := path_weight (fun i => (z i : ℝ)) (fun i => syrExp (z i))
    (fun i => (hzpos i).ne') (fun i => by have := hzpos i; positivity)
    (fun i => by exact_mod_cast hstepZ i) k
  rw [prod_inv_distrib] at hpath
  set P : ℝ := ∏ i ∈ range k, (1 + 1 / (3 * (z i : ℝ))) with hPdef
  have hP1 : 1 ≤ P := by
    calc (1 : ℝ) = ∏ i ∈ range k, (1 : ℝ) := by simp
      _ ≤ P := prod_le_prod₀ (fun _ _ => zero_le_one)
          (fun i _ => le_add_of_nonneg_right (by have := hzpos i; positivity))
  have hwP : w * (y * P) = x := by
    have hz0 : ((z 0 : ℕ) : ℝ) = y := rfl
    rw [← hwdef] at hpath
    rw [hpath, hz0]; field_simp; rfl
  -- (3) the product over distinct odd numbers below x is at most (4x)^{1/6}
  have hP6 : P ^ 6 ≤ 4 * x := by
    let g : ℕ → ℝ := fun m => 1 + 1 / (3 * (m : ℝ))
    have hinj := injOn_of_record syr z hzsucc k hrec
    have h1 : P = ∏ m ∈ (range k).image z, g m := by rw [prod_image hinj]
    have hsub : (range k).image z ⊆ (range (x / 2)).image (fun j => 2 * j + 1) := by
      intro m hm
      simp only [mem_image, mem_range] at hm ⊢
      obtain ⟨i, hi, rfl⟩ := hm
      have h1 := hrec i hi; have h2 := hzodd i
      refine ⟨z i / 2, ?_, ?_⟩
      · change z i < z k at h1; omega
      · omega
    have h2 : ∏ m ∈ (range (x / 2)).image (fun j => 2 * j + 1), g m
        = ∏ j ∈ range (x / 2), (1 + 1 / (3 * (2 * (j : ℝ) + 1))) := by
      rw [prod_image (fun a _ b _ h => by simpa using h)]
      refine prod_congr rfl fun j _ => ?_
      simp [g]
    have h3 : P ≤ ∏ j ∈ range (x / 2), (1 + 1 / (3 * (2 * (j : ℝ) + 1))) := by
      rw [h1, ← h2]
      exact prod_le_prod_of_subset_one_le_real hsub g
        (fun i _ => le_add_of_nonneg_right (by positivity))
    have h4 := oddProd_pow_six (x / 2)
    have h5 : 6 * ((x / 2 : ℕ) : ℝ) + 1 ≤ 4 * x := by
      have : 6 * (x / 2) + 1 ≤ 4 * x := by omega
      exact_mod_cast this
    calc P ^ 6 ≤ (∏ j ∈ range (x / 2), (1 + 1 / (3 * (2 * (j : ℝ) + 1)))) ^ 6 :=
          pow_le_pow_left₀ (by linarith) h3 6
      _ ≤ _ := h4.trans h5
  -- (4) algebra
  have hxθ : ((x : ℝ) ^ θ) ^ 6 = (x : ℝ) ^ (6 * θ) := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hxR.le]; congr 1; push_cast; ring
  have hw6 : w ^ 6 ≤ C ^ 6 * (x : ℝ) ^ (6 * θ) := by
    rw [← hxθ, ← mul_pow]; exact pow_le_pow_left₀ hwpos.le hw 6
  have hx6 : (x : ℝ) ^ 6 = w ^ 6 * (y : ℝ) ^ 6 * P ^ 6 := by rw [← hwP]; ring
  have hmain : (x : ℝ) ^ 5 * x ≤ (4 * C ^ 6 * (y : ℝ) ^ 6 * (x : ℝ) ^ (6 * θ)) * x := by
    calc (x : ℝ) ^ 5 * x = w ^ 6 * (y : ℝ) ^ 6 * P ^ 6 := by rw [← hx6]; ring
      _ ≤ (C ^ 6 * (x : ℝ) ^ (6 * θ)) * (y : ℝ) ^ 6 * (4 * x) := by gcongr
      _ = _ := by ring
  have hmain' := le_of_mul_le_mul_right hmain hxR
  have hpos6 : (0 : ℝ) < (x : ℝ) ^ (6 * θ) := Real.rpow_pos_of_pos hxR _
  rw [Real.rpow_sub hxR, show (5 : ℝ) = ((5 : ℕ) : ℝ) by norm_num, Real.rpow_natCast,
    div_le_iff₀ hpos6]
  exact hmain'

/-- **Uniform (S) ⇒ polynomial heights** (Architect T010, audited SOUND in T016).
If `f_n(x) ≤ C x^θ` for all `n` and all integers `x ≥ 1`, with `θ ≤ 5/6`, then every
Syracuse orbit from an odd `y ≥ 1` satisfies `(S^n y)^{5-6θ} ≤ 4 C^6 y^6` for all `n`. -/
theorem heights_of_uniformS (C θ : ℝ) (hθ : θ ≤ 5 / 6)
    (hS : ∀ (n : ℕ) (x : ℕ), 1 ≤ x → f n x ≤ ENNReal.ofReal (C * (x : ℝ) ^ θ))
    (y : ℕ) (hy : y % 2 = 1) (n : ℕ) :
    ((syr^[n] y : ℕ) : ℝ) ^ (5 - 6 * θ) ≤ 4 * C ^ 6 * (y : ℝ) ^ 6 := by
  obtain ⟨k, -, hrec, hle⟩ := exists_record (fun i => syr^[i] y) n
  refine le_trans ?_ (record_bound C θ hS y hy k hrec)
  exact Real.rpow_le_rpow (Nat.cast_nonneg _) (by exact_mod_cast hle) (by linarith)

/-- **Corollary**: for `θ < 5/6`, uniform (S) bounds every Syracuse orbit of an odd `y ≥ 1`
polynomially: `S^n y ≤ (4 C^6 y^6)^{1/(5-6θ)}` for all `n` (no divergent orbit). -/
theorem bounded_of_uniformS (C θ : ℝ) (hθ : θ < 5 / 6)
    (hS : ∀ (n : ℕ) (x : ℕ), 1 ≤ x → f n x ≤ ENNReal.ofReal (C * (x : ℝ) ^ θ))
    (y : ℕ) (hy : y % 2 = 1) (n : ℕ) :
    ((syr^[n] y : ℕ) : ℝ) ≤ (4 * C ^ 6 * (y : ℝ) ^ 6) ^ (5 - 6 * θ)⁻¹ := by
  have he : 0 < 5 - 6 * θ := by linarith
  have h := heights_of_uniformS C θ hθ.le hS y hy n
  have h0 : (0 : ℝ) ≤ ((syr^[n] y : ℕ) : ℝ) := Nat.cast_nonneg _
  calc ((syr^[n] y : ℕ) : ℝ) = (((syr^[n] y : ℕ) : ℝ) ^ (5 - 6 * θ)) ^ (5 - 6 * θ)⁻¹ :=
        (Real.rpow_rpow_inv h0 he.ne').symm
    _ ≤ _ := Real.rpow_le_rpow (Real.rpow_nonneg h0 _) h (inv_nonneg.2 he.le)

end Ouroboros.Collatz
