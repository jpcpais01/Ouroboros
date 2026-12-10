import Mathlib

namespace Ouroboros.ThreeBody.Pants
open Complex

noncomputable def lam (a b : ℝ) : ℝ :=
  (1 + 4 / ((a - 1)^2 + b^2) + 4 / ((a + 1)^2 + b^2)) / (a^2 + b^2 + 3)

/-- `cosh (x + i y) = cosh x cos y + i sinh x sin y`. -/
theorem cosh_strip (x y : ℝ) :
    Complex.cosh (x + y * I) = (Real.cosh x * Real.cos y : ℝ) + (Real.sinh x * Real.sin y : ℝ) * I := by
  rw [Complex.cosh_add, Complex.cosh_mul_I, Complex.sinh_mul_I]
  push_cast; ring

/-- `|sinh (x + i y)|² = sinh² x + sin² y`: the Jacobian factor of `ζ = cosh w`. -/
theorem normSq_sinh_strip (x y : ℝ) :
    normSq (Complex.sinh (x + y * I)) = Real.sinh x ^ 2 + Real.sin y ^ 2 := by
  have h : Complex.sinh (x + y * I)
      = (Real.sinh x * Real.cos y : ℝ) + (Real.cosh x * Real.sin y : ℝ) * I := by
    rw [Complex.sinh_add, Complex.cosh_mul_I, Complex.sinh_mul_I]; push_cast; ring
  rw [h, normSq_add_mul_I]
  have h1 := Real.cosh_sq x
  have h2 := Real.sin_sq_add_cos_sq y
  nlinarith [h1, h2]

/-- the conformal factor pulled back to the half-strip: `ρ² = λ(cosh w) |sinh w|²`. -/
theorem strip_density (x y : ℝ) (hpos : 0 < Real.sinh x ^ 2 + Real.sin y ^ 2) :
    lam (Real.cosh x * Real.cos y) (Real.sinh x * Real.sin y) * (Real.sinh x ^ 2 + Real.sin y ^ 2)
      = (Real.sinh x ^ 2 + 4 - Real.sin y ^ 2
          + 4 * Real.sinh x ^ 2 * Real.sin y ^ 2 / (Real.sinh x ^ 2 + 4 - Real.sin y ^ 2))
        / (Real.sinh x ^ 2 + Real.sin y ^ 2) := by
  set S := Real.sinh x ^ 2 with hS
  set t := Real.sin y ^ 2 with ht
  have hc : Real.cosh x ^ 2 = S + 1 := by rw [Real.cosh_sq x]
  have hcy : Real.cos y ^ 2 = 1 - t := by rw [ht]; linarith [Real.sin_sq_add_cos_sq y]
  have ht1 : t ≤ 1 := by rw [ht]; nlinarith [Real.sin_sq_add_cos_sq y, sq_nonneg (Real.cos y)]
  have hS0 : 0 ≤ S := sq_nonneg _
  have ht0 : 0 ≤ t := sq_nonneg _
  set a := Real.cosh x * Real.cos y
  set b := Real.sinh x * Real.sin y
  have hr : a^2 + b^2 = 1 + S - t := by
    simp only [a, b, mul_pow]; rw [hc, hcy]; ring
  have hb : b^2 = S * t := by simp only [b, mul_pow, hS, ht]
  have hprod : ((a - 1)^2 + b^2) * ((a + 1)^2 + b^2) = (S + t)^2 := by
    have : ((a - 1)^2 + b^2) * ((a + 1)^2 + b^2) = (a^2 + b^2 + 1)^2 - 4 * a^2 := by ring
    rw [this, hr]
    have ha : a^2 = (S + 1) * (1 - t) := by simp only [a, mul_pow]; rw [hc, hcy]
    rw [ha]; ring
  have hm : (a - 1)^2 + b^2 ≠ 0 := by
    intro h0; rw [h0, zero_mul] at hprod; nlinarith
  have hp : (a + 1)^2 + b^2 ≠ 0 := by
    intro h0; rw [h0, mul_zero] at hprod; nlinarith
  have hsum : ((a - 1)^2 + b^2) + ((a + 1)^2 + b^2) = 2 * (2 + S - t) := by
    have : ((a - 1)^2 + b^2) + ((a + 1)^2 + b^2) = 2 * (a^2 + b^2) + 2 := by ring
    rw [this, hr]; ring
  have hd : S + 4 - t ≠ 0 := by intro h0; linarith
  unfold lam
  rw [show a^2 + b^2 + 3 = S + 4 - t by rw [hr]; ring]
  have key : 1 + 4 / ((a - 1)^2 + b^2) + 4 / ((a + 1)^2 + b^2)
      = 1 + 4 * (((a - 1)^2 + b^2) + ((a + 1)^2 + b^2)) / (((a - 1)^2 + b^2) * ((a + 1)^2 + b^2)) := by
    field_simp; ring
  have hst : S + t ≠ 0 := ne_of_gt hpos
  rw [key, hprod, hsum]
  field_simp
  ring

/-- **pointwise floor**: the half-strip density exceeds 1 everywhere on the closed hemisphere minus punctures. -/
theorem strip_density_gt_one (x y : ℝ) (hpos : 0 < Real.sinh x ^ 2 + Real.sin y ^ 2) :
    1 < lam (Real.cosh x * Real.cos y) (Real.sinh x * Real.sin y) * (Real.sinh x ^ 2 + Real.sin y ^ 2) := by
  rw [strip_density x y hpos]
  have ht1 : Real.sin y ^ 2 ≤ 1 := by nlinarith [Real.sin_sq_add_cos_sq y, sq_nonneg (Real.cos y)]
  have hd : 0 < Real.sinh x ^ 2 + 4 - Real.sin y ^ 2 := by nlinarith [sq_nonneg (Real.sinh x)]
  have hq : 0 ≤ 4 * Real.sinh x ^ 2 * Real.sin y ^ 2 / (Real.sinh x ^ 2 + 4 - Real.sin y ^ 2) := by positivity
  rw [lt_div_iff₀ hpos]; linarith

/-- **length ≥ |Δy|**: if the length density `L` dominates `|y'|` along a C¹ path, the length is at least
the change in `y`.  Applied with `L = ρ |w'| ≥ |w'| ≥ |y'|`: a path from the ray `y = 0` to the ray `y = π`
has length `≥ π`. -/
theorem length_ge_dy (y y' L : ℝ → ℝ) (s0 s1 : ℝ) (h01 : s0 ≤ s1)
    (hy : ∀ s ∈ Set.uIcc s0 s1, HasDerivAt y (y' s) s)
    (hy' : IntervalIntegrable y' MeasureTheory.volume s0 s1)
    (hL : IntervalIntegrable L MeasureTheory.volume s0 s1)
    (hle : ∀ s ∈ Set.Icc s0 s1, |y' s| ≤ L s) :
    |y s1 - y s0| ≤ ∫ s in s0..s1, L s := by
  rw [← intervalIntegral.integral_eq_sub_of_hasDerivAt hy hy']
  calc |∫ s in s0..s1, y' s| ≤ ∫ s in s0..s1, |y' s| := intervalIntegral.abs_integral_le_integral_abs h01
    _ ≤ ∫ s in s0..s1, L s := intervalIntegral.integral_mono_on h01 hy'.abs hL hle

/-- the elementary step `|y'| ≤ |w'| ≤ ρ |w'|` when `ρ ≥ 1`. -/
theorem density_dominates (ρ dx dy : ℝ) (hρ : 1 ≤ ρ) : |dy| ≤ ρ * Real.sqrt (dx^2 + dy^2) := by
  have h1 : |dy| ≤ Real.sqrt (dx^2 + dy^2) := by
    rw [← Real.sqrt_sq_eq_abs]; exact Real.sqrt_le_sqrt (by nlinarith [sq_nonneg dx])
  have h2 : 0 ≤ Real.sqrt (dx^2 + dy^2) := Real.sqrt_nonneg _
  nlinarith

/-! ### The ceiling's combinatorics: an all-pass syzygy sequence is `(abc)^{2k}` -/

theorem fin3_fourth (a b c d : Fin 3) (h1 : b ≠ a) (h2 : c ≠ b) (h3 : c ≠ a) (h4 : d ≠ c) (h5 : d ≠ b) :
    d = a := by
  revert a b c d; decide

/-- no stutters (`s (i+1) ≠ s i`) and no turns (`s (i+2) ≠ s i`) force period 3. -/
theorem allpass_period3 (s : ℕ → Fin 3) (h1 : ∀ i, s (i + 1) ≠ s i) (h2 : ∀ i, s (i + 2) ≠ s i) :
    ∀ i, s (i + 3) = s i := by
  intro i
  exact fin3_fourth (s i) (s (i+1)) (s (i+2)) (s (i+3)) (h1 i) (h1 (i+1)) (h2 i) (h1 (i+2))
    (by have := h2 (i+1); simpa [add_assoc] using this)

theorem allpass_period3_mul (s : ℕ → Fin 3) (h3 : ∀ i, s (i + 3) = s i) : ∀ k i, s (i + 3 * k) = s i := by
  intro k; induction k with
  | zero => simp
  | succ k ih => intro i; rw [show i + 3 * (k + 1) = (i + 3 * k) + 3 by ring, h3, ih]

/-- **all-pass cyclic sequences have length divisible by 6** (length even, period 3): they are `(abc)^{2k}`. -/
theorem allpass_six (n : ℕ) (heven : Even n) (s : ℕ → Fin 3) (hper : ∀ i, s (i + n) = s i)
    (h1 : ∀ i, s (i + 1) ≠ s i) (h2 : ∀ i, s (i + 2) ≠ s i) : 6 ∣ n := by
  have h3 := allpass_period3_mul s (allpass_period3 s h1 h2)
  have hr : ∀ i, s (i + n % 3) = s i := by
    intro i
    have := hper (i + n % 3 - 0)
    rw [← h3 (n / 3) (i + n % 3)] at *
    have e : i + n % 3 + 3 * (n / 3) = i + n := by have := Nat.mod_add_div n 3; omega
    rw [e, hper]
  have h3n : 3 ∣ n := by
    have hlt := Nat.mod_lt n (by norm_num : 0 < 3)
    interval_cases hm : n % 3
    · exact Nat.dvd_of_mod_eq_zero hm
    · exact absurd (hr 0) (h1 0)
    · exact absurd (hr 0) (h2 0)
  have h2n : 2 ∣ n := even_iff_two_dvd.mp heven
  exact Nat.Coprime.mul_dvd_of_dvd_of_dvd (by norm_num) h2n h3n

end Ouroboros.ThreeBody.Pants
