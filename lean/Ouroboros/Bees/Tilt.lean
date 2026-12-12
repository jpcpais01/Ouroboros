import Mathlib

/-!
# Bees II, A1: the analytic lemmas behind the exponential-tilt (Chernoff) bound

Pure real analysis, no probability and no pedigrees.

* `exp_mul_sub_one_le`: `e^{θ w} - 1 ≤ w (e^θ - 1)` for `w ∈ [0,1]`, `θ ≥ 0`
  (convexity of `exp`; this is the one-step MGF domination with the scalar Perron weight).
* `prod_one_add_le_exp_sum`: `∏ (1 + p_i (e^x - 1)) ≤ exp (∑ p_i (e^x - 1))` over a `Finset`
  (the Poisson domination of the binomial MGF).
* `tau`: the recursion `τ₀ = 1`, `τ_{k+1} = log (1 + τ_k / φ)`, with the two bounds
  `τ_k ≤ φ^{-k}` and `φ^k τ_k ≥ 1 - φ/2` (so `c₀ = 1 - φ/2 > 0.19`).
-/

open Real Finset
open scoped goldenRatio

namespace Ouroboros.Bees.Tilt

/-! ### (a) convexity -/

/-- `e^{θ w} - 1 ≤ w (e^θ - 1)` for `w ∈ [0,1]` (and in fact for every real `θ`). -/
theorem exp_mul_sub_one_le {θ w : ℝ} (hw0 : 0 ≤ w) (hw1 : w ≤ 1) :
    Real.exp (θ * w) - 1 ≤ w * (Real.exp θ - 1) := by
  have h := convexOn_exp.2 (Set.mem_univ θ) (Set.mem_univ 0) hw0 (sub_nonneg.2 hw1)
    (by ring : w + (1 - w) = 1)
  simp only [smul_eq_mul, mul_zero, add_zero, Real.exp_zero, mul_one] at h
  have e : θ * w = w * θ := mul_comm _ _
  rw [e]
  nlinarith [h]

/-! ### (b) product of Poisson-type factors -/

/-- `∏ (1 + y_i) ≤ exp (∑ y_i)` whenever each factor `1 + y_i ≥ 0`. -/
theorem prod_one_add_le_exp_sum {ι : Type*} (s : Finset ι) (y : ι → ℝ)
    (hy : ∀ i ∈ s, 0 ≤ 1 + y i) :
    ∏ i ∈ s, (1 + y i) ≤ Real.exp (∑ i ∈ s, y i) := by
  rw [Real.exp_sum]
  apply Finset.prod_le_prod₀
  · exact hy
  · intro i _
    have := Real.add_one_le_exp (y i)
    linarith

/-- The binomial / Poisson domination: for probabilities `p_i ∈ [0,1]`,
`∏ (1 + p_i (e^x - 1)) ≤ exp (∑ p_i (e^x - 1))`. -/
theorem prod_one_add_mul_le_exp {ι : Type*} (s : Finset ι) (p : ι → ℝ) (x : ℝ)
    (hp0 : ∀ i ∈ s, 0 ≤ p i) (hp1 : ∀ i ∈ s, p i ≤ 1) :
    ∏ i ∈ s, (1 + p i * (Real.exp x - 1)) ≤ Real.exp (∑ i ∈ s, p i * (Real.exp x - 1)) := by
  refine prod_one_add_le_exp_sum s (fun i => p i * (Real.exp x - 1)) fun i hi => ?_
  have := Real.exp_pos x
  have h0 := hp0 i hi
  have h1 := hp1 i hi
  nlinarith

/-- Counting form: if each of the `n` factors is `1 + p_i (e^x - 1)` with the same `p`,
`(1 + p (e^x - 1))^n ≤ exp (n p (e^x - 1))`. -/
theorem pow_one_add_mul_le_exp (n : ℕ) {p : ℝ} (x : ℝ) (hp0 : 0 ≤ p) (hp1 : p ≤ 1) :
    (1 + p * (Real.exp x - 1)) ^ n ≤ Real.exp (n * (p * (Real.exp x - 1))) := by
  have h := prod_one_add_mul_le_exp (Finset.range n) (fun _ => p) x
    (fun _ _ => hp0) (fun _ _ => hp1)
  simpa using h

/-! ### (c) the τ-recursion -/

/-- `log (1 + y) ≥ y - y²/2` for `y ≥ 0`. -/
theorem log_one_add_ge {y : ℝ} (hy : 0 ≤ y) : y - y ^ 2 / 2 ≤ Real.log (1 + y) := by
  let f : ℝ → ℝ := fun y => Real.log (1 + y) - y + y ^ 2 / 2
  have hd : ∀ z ∈ interior (Set.Ici (0 : ℝ)), HasDerivAt f (z ^ 2 / (1 + z)) z := by
    intro z hz
    rw [interior_Ici] at hz
    have hz0 : (0 : ℝ) < z := hz
    have h1 : (1 + z) ≠ 0 := by positivity
    have := (((hasDerivAt_id z).const_add 1).log h1).sub (hasDerivAt_id z) |>.add
      ((hasDerivAt_pow 2 z).div_const 2)
    have e : z ^ 2 / (1 + z) = 1 / (1 + id z) - 1 + ((2:ℕ) : ℝ) * z ^ (2 - 1) / 2 := by
      simp only [id]
      field_simp
      ring
    rw [e]
    exact this
  have hmono : MonotoneOn f (Set.Ici 0) := by
    refine monotoneOn_of_deriv_nonneg (convex_Ici 0) ?_ ?_ ?_
    · intro z hz
      have : (0:ℝ) ≤ z := hz
      have h1 : (1 + z) ≠ 0 := by positivity
      exact ((((continuousAt_const.add continuousAt_id).log h1).sub continuousAt_id).add
        ((continuousAt_id.pow 2).div_const 2)).continuousWithinAt
    · intro z hz
      exact (hd z hz).differentiableAt.differentiableWithinAt
    · intro z hz
      rw [(hd z hz).deriv]
      rw [interior_Ici] at hz
      have hz0 : (0 : ℝ) < z := hz
      positivity
  have := hmono (Set.mem_Ici.2 le_rfl) (Set.mem_Ici.2 hy) hy
  simp only [f, add_zero, Real.log_one, sub_zero, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true,
    zero_pow, zero_div, add_zero] at this
  linarith

/-- The recursion `τ₀ = 1`, `τ_{k+1} = log (1 + τ_k / g)` for a general scale `g`
(we only use `g = φ`). -/
noncomputable def tauG (g : ℝ) : ℕ → ℝ
  | 0 => 1
  | k + 1 => Real.log (1 + tauG g k / g)

/-- The recursion of the pedigree problem: `τ₀ = 1`, `τ_{k+1} = log (1 + τ_k / φ)`. -/
noncomputable def tau : ℕ → ℝ := tauG φ

theorem tau_zero : tau 0 = 1 := rfl
theorem tau_succ (k : ℕ) : tau (k + 1) = Real.log (1 + tau k / φ) := rfl

section general
variable {g : ℝ} (hg1 : 1 < g) (hg2 : g < 2) (hsq : g ^ 2 = g + 1)
include hg1

theorem tauG_pos (k : ℕ) : 0 < tauG g k := by
  have hg : 0 < g := by linarith
  induction k with
  | zero => simp [tauG]
  | succ k ih =>
    simp only [tauG]
    exact Real.log_pos (by have : 0 < tauG g k / g := by positivity
                           linarith)

theorem tauG_le (k : ℕ) : tauG g k ≤ (g ^ k)⁻¹ := by
  have hg : 0 < g := by linarith
  induction k with
  | zero => simp [tauG]
  | succ k ih =>
    have h1 : tauG g (k + 1) ≤ tauG g k / g := by
      simp only [tauG]
      have := Real.log_le_sub_one_of_pos
        (by have := tauG_pos hg1 (g := g) k; positivity : 0 < 1 + tauG g k / g)
      linarith
    calc tauG g (k + 1) ≤ tauG g k / g := h1
      _ ≤ (g ^ k)⁻¹ / g := by gcongr
      _ = (g ^ (k + 1))⁻¹ := by rw [pow_succ]; field_simp

include hsq in
theorem geomG_le (k : ℕ) : ∑ j ∈ Finset.range k, (g ^ (j + 1))⁻¹ ≤ g := by
  have hg : 0 < g := by linarith
  have key : ∀ k : ℕ, ∑ j ∈ Finset.range k, (g ^ (j + 1))⁻¹ = g - g * (g ^ k)⁻¹ := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [Finset.sum_range_succ, ih]
      have hk : 0 < g ^ k := pow_pos hg k
      rw [pow_succ]
      field_simp
      nlinarith [hsq]
  rw [key]
  have : 0 ≤ g * (g ^ k)⁻¹ := by positivity
  linarith

include hg2 hsq in
theorem tauG_ge_aux (k : ℕ) :
    1 - (∑ j ∈ Finset.range k, (g ^ (j + 1))⁻¹) / 2 ≤ g ^ k * tauG g k := by
  have hφ : 0 < g := by linarith
  induction k with
  | zero => simp [tauG]
  | succ k ih =>
    set S := ∑ j ∈ Finset.range k, (g ^ (j + 1))⁻¹ with hS
    have hS0 : 0 ≤ S := Finset.sum_nonneg fun j _ => by positivity
    have hS1 : S ≤ g := geomG_le hg1 hsq k
    have hτ0 := tauG_pos hg1 (g := g) k
    have hτ1 := tauG_le hg1 (g := g) k
    set y := tauG g k / g with hy
    have hy0 : 0 ≤ y := by positivity
    have hlog : y - y ^ 2 / 2 ≤ tauG g (k + 1) := log_one_add_ge hy0
    have hpk : 0 < g ^ k := pow_pos hφ k
    have hyle : y ≤ (g ^ (k + 1))⁻¹ := by
      rw [hy, pow_succ]
      calc tauG g k / g ≤ (g ^ k)⁻¹ / g := by gcongr
        _ = ((g ^ k) * g)⁻¹ := by field_simp
    set a := (g ^ (k + 1))⁻¹ with ha
    have ha0 : 0 < a := by positivity
    have hP : g ^ k * tauG g k * (1 - y / 2) ≤ g ^ (k + 1) * tauG g (k + 1) := by
      have : g ^ (k + 1) * (y - y ^ 2 / 2) ≤ g ^ (k + 1) * tauG g (k + 1) := by gcongr
      calc g ^ k * tauG g k * (1 - y / 2) = g ^ (k + 1) * (y - y ^ 2 / 2) := by
            rw [hy, pow_succ]; field_simp
        _ ≤ _ := this
    have hs0 : 0 ≤ 1 - S / 2 := by linarith
    have hs1 : 1 - S / 2 ≤ 1 := by linarith
    have hP2 : (1 - S / 2) * (1 - a / 2) ≤ g ^ k * tauG g k * (1 - y / 2) := by
      have h1 : 0 ≤ 1 - a / 2 := by
        have : a ≤ 1 := by
          rw [ha]; exact inv_le_one_of_one_le₀ (one_le_pow₀ hg1.le)
        linarith
      have h2 : 1 - a / 2 ≤ 1 - y / 2 := by linarith
      calc (1 - S / 2) * (1 - a / 2) ≤ (g ^ k * tauG g k) * (1 - a / 2) := by gcongr
        _ ≤ (g ^ k * tauG g k) * (1 - y / 2) := by gcongr
    have hsum : ∑ j ∈ Finset.range (k + 1), (g ^ (j + 1))⁻¹ = S + a := by
      rw [Finset.sum_range_succ]
    rw [hsum]
    nlinarith [hP, hP2, mul_nonneg hs0 ha0.le]

end general

theorem tau_pos (k : ℕ) : 0 < tau k := tauG_pos Real.one_lt_goldenRatio k

/-- Upper bound: `τ_k ≤ φ^{-k}`. -/
theorem tau_le (k : ℕ) : tau k ≤ (φ ^ k)⁻¹ := tauG_le Real.one_lt_goldenRatio k

/-- `φ^k τ_k ≥ 1 - φ/2` for every `k` (so `c₀ = 1 - φ/2 ≈ 0.19 > 0`). -/
theorem tau_ge (k : ℕ) : 1 - φ / 2 ≤ φ ^ k * tau k := by
  have h1 := tauG_ge_aux Real.one_lt_goldenRatio Real.goldenRatio_lt_two Real.goldenRatio_sq k
  have h2 := geomG_le Real.one_lt_goldenRatio Real.goldenRatio_sq k
  have : tau k = tauG φ k := rfl
  rw [this]
  linarith

/-- `1 - φ/2 > 0.19`. -/
theorem one_sub_gold_div_two_pos : (0.19 : ℝ) < 1 - φ / 2 := by
  have : φ < 1.62 := by
    have h : √5 < 2.24 := by rw [Real.sqrt_lt' (by norm_num)]; norm_num
    show (1 + √5) / 2 < 1.62
    linarith
  linarith

/-- Packaged statement: `τ_k ∈ [(1 - φ/2) φ^{-k}, φ^{-k}]`. -/
theorem tau_bounds (k : ℕ) :
    (1 - φ / 2) * (φ ^ k)⁻¹ ≤ tau k ∧ tau k ≤ (φ ^ k)⁻¹ := by
  refine ⟨?_, tau_le k⟩
  have hp : 0 < φ ^ k := pow_pos Real.goldenRatio_pos k
  have := tau_ge k
  rw [← div_eq_mul_inv, div_le_iff₀ hp]
  linarith

end Ouroboros.Bees.Tilt
