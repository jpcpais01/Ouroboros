import Mathlib

/-!
# Three-body problem, Tier II (model half): the algebraic core of the strong-force pants theorems

Session 20261210-three-body, breakout B3 (INTUITIONIST, T021) and its repair after the Skeptic's audit (T029),
collected in T033.  Work files: `council/sessions/20261210-three-body/work/intuitionist_T0xx_B3_pants.lean`,
`intuitionist_T033_new.lean`, `intuitionist_T033_part2.lean`.

Setting: equal masses, `U = Σ 1/r_ij²`, `E = 0`, `L = 0`.  The reduced Jacobi–Maupertuis metric on the shape
sphere, in the global coordinate `ζ = a + i b` (collisions `C₀ = ∞`, `C₁ = -1`, `C₂ = 1`; Lagrange points
`±i√3`; Euler points `E₀ = 0`, `E₁ = 3`, `E₂ = -3`; collinear equator `= ℝ ∪ ∞`), is `g = λ |dζ|²` with
`λ = (1 + 4/|ζ-1|² + 4/|ζ+1|²)/(|ζ|²+3)`  (`lam`, `lamC`).

What is verified here:
* metric and curvature algebra: `lam_closed_form`, `curvature_numerator`, `lagrange_factor`, `lagrange_factor_pos`
  (`K ≤ 0`, zero only at the Lagrange points; the derivatives of `P` fed to `curvature_numerator` are hand/sympy
  checked).
* **symmetries** (used to close the floor proof for every pair of arcs): the 3-cycle `τ ζ = (ζ+3)/(1-ζ)` satisfies
  `λ(τ ζ) |τ'(ζ)|² = λ(ζ)` (`tau_hasDerivAt`, `lamC_tau`): an isometry.  `Im τζ = 4 Im ζ / |1-ζ|²` (`tau_im`:
  it preserves each hemisphere); `τ³ = id` (`tau_tau_tau`); it permutes the collinear arcs
  `(-1,1) → (1,∞) → (-∞,-1) → (-1,1)` (`tau_arc0/1/2`, `tau_ofReal`) and the Euler points (`tau_euler`).
  The mirror and the transposition `ζ ↦ -ζ` also preserve `λ` (`lamC_conj`, `lamC_neg`).
* **the floor density**: with `ζ = cosh w`, `w = x + i y` (the upper hemisphere becomes the half-strip
  `x > 0, 0 < y < π`): `cosh_strip`, `normSq_sinh_strip` (`|dζ/dw|² = sinh² x + sin² y`), `strip_density`
  (`ρ² = λ(cosh w)|sinh w|²` in closed form), `strip_density_gt_one` (`ρ > 1` off the punctures);
  `floor_density`, `floor_strict`, `floor_strict_trig` (`ρ² ≥ 1 + 2/(S+t) > 1`).
* **length ≥ height**: `density_dominates` (`|dy| ≤ ρ |dw|` when `ρ ≥ 1`) and `length_ge_dy`
  (`|y(s₁) - y(s₀)| ≤ ∫ L` when `|y'| ≤ L`).
* **ceiling combinatorics**: `allpass_period3`, `allpass_six` (a cyclic syzygy sequence with no stutter and
  no turn has period 3 and length divisible by 6: it is `(abc)^{2k}`, the figure-eight class to a power).
* Gauss–Bonnet bookkeeping: `alt_sum_zero`, `block_cocycle`, `turn_run`.

Not formalized (paper proofs in T021/T033): the Riemannian geometry (pull-back of a conformal metric by a
holomorphic map, Cartan–Hadamard, flat strip theorem, Gauss–Bonnet), Montgomery's (M1)–(M3), and the
assembly of the floor `ℓ > π n_s` and the ceiling `ℓ ≤ D n_s` from these pieces.
-/

namespace Ouroboros.ThreeBody.Pants

open Complex

theorem lam_closed_form (a b : ℝ) (h1 : (a - 1)^2 + b^2 ≠ 0) (h2 : (a + 1)^2 + b^2 ≠ 0) :
    (1 + 4 / ((a - 1)^2 + b^2) + 4 / ((a + 1)^2 + b^2)) / (a^2 + b^2 + 3)
      = ((a^2 + b^2 + 3)^2 + 4 * b^2) /
          ((a^2 + b^2 + 3) * ((a^2 - b^2 - 1)^2 + 4 * a^2 * b^2)) := by
  have h3 : (a^2 + b^2 + 3) ≠ 0 := by positivity
  have h4 : (a^2 - b^2 - 1)^2 + 4 * a^2 * b^2 = ((a - 1)^2 + b^2) * ((a + 1)^2 + b^2) := by ring
  rw [h4]
  field_simp
  ring

theorem curvature_numerator (a b : ℝ) :
    let r2 := a^2 + b^2
    let P := (r2 + 3)^2 + 4 * b^2
    let Pa := 4 * a * (r2 + 3)
    let Pb := 4 * b * (r2 + 5)
    let LapP := 16 * r2 + 32
    (P * LapP - (Pa^2 + Pb^2)) * (r2 + 3)^2 - 12 * P^2
      = 4 * ((r2 + 3)^2 - 12 * b^2) * (5 * (r2 + 3)^2 + 4 * b^2) := by
  intro r2 P Pa Pb LapP
  simp only [r2, P, Pa, Pb, LapP]
  ring

theorem lagrange_factor (a b : ℝ) :
    (a^2 + b^2 + 3)^2 - 12 * b^2 = (a^2 + (b - Real.sqrt 3)^2) * (a^2 + (b + Real.sqrt 3)^2) := by
  have h : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have h4 : Real.sqrt 3 ^ 4 = 9 := by nlinarith [h]
  ring_nf
  rw [h, h4]
  ring

/-- the curvature numerator factor vanishes only at the Lagrange points `ζ = ±i√3`. -/
theorem lagrange_factor_pos (a b : ℝ) (h : ¬ (a = 0 ∧ (b = Real.sqrt 3 ∨ b = -Real.sqrt 3))) :
    0 < (a^2 + b^2 + 3)^2 - 12 * b^2 := by
  rw [lagrange_factor]
  apply mul_pos
  · by_contra hc
    push Not at hc
    have ha : a = 0 := by nlinarith [sq_nonneg a, sq_nonneg (b - Real.sqrt 3)]
    have hb : b = Real.sqrt 3 := by nlinarith [sq_nonneg a, sq_nonneg (b - Real.sqrt 3)]
    exact h ⟨ha, Or.inl hb⟩
  · by_contra hc
    push Not at hc
    have ha : a = 0 := by nlinarith [sq_nonneg a, sq_nonneg (b + Real.sqrt 3)]
    have hb : b = -Real.sqrt 3 := by nlinarith [sq_nonneg a, sq_nonneg (b + Real.sqrt 3)]
    exact h ⟨ha, Or.inr hb⟩

/-- Floor density: `ρ² - 1 ≥ 2/(S+t)` where `ρ² = (S + 4 - t + 4 S t/(S + 4 - t))/(S + t)`. -/
theorem floor_density (S t : ℝ) (hS : 0 ≤ S) (ht0 : 0 ≤ t) (ht1 : t ≤ 1) (hpos : 0 < S + t) :
    1 + 2 / (S + t) ≤ (S + 4 - t + 4 * S * t / (S + 4 - t)) / (S + t) := by
  have hd : 0 < S + 4 - t := by linarith
  have hq : 0 ≤ 4 * S * t / (S + 4 - t) := by positivity
  have e : 1 + 2 / (S + t) = (S + t + 2) / (S + t) := by field_simp
  rw [e]
  apply div_le_div_of_nonneg_right _ hpos.le
  linarith

theorem floor_strict (S t : ℝ) (hS : 0 ≤ S) (ht0 : 0 ≤ t) (ht1 : t ≤ 1) (hpos : 0 < S + t) :
    1 < (S + 4 - t + 4 * S * t / (S + 4 - t)) / (S + t) := by
  have hd : 0 < S + 4 - t := by linarith
  have hq : 0 ≤ 4 * S * t / (S + 4 - t) := by positivity
  rw [lt_div_iff₀ hpos]
  linarith

/-- the same in hyperbolic/trigonometric form, `ζ = cosh(x+iy)`. -/
theorem floor_strict_trig (x y : ℝ) (hpos : 0 < Real.sinh x ^ 2 + Real.sin y ^ 2) :
    1 < (Real.sinh x ^ 2 + Real.cos y ^ 2 + 3
          + 4 * Real.sinh x ^ 2 * Real.sin y ^ 2 / (Real.sinh x ^ 2 + Real.cos y ^ 2 + 3))
        / (Real.sinh x ^ 2 + Real.sin y ^ 2) := by
  have hc : Real.cos y ^ 2 = 1 - Real.sin y ^ 2 := by rw [← Real.sin_sq_add_cos_sq y]; ring
  have := floor_strict (Real.sinh x ^ 2) (Real.sin y ^ 2) (sq_nonneg _) (sq_nonneg _)
    (by nlinarith [Real.sin_sq_add_cos_sq y, sq_nonneg (Real.cos y)]) hpos
  rw [hc]
  convert this using 2; ring

theorem alt_sum_zero (m : ℕ) : ∑ j ∈ Finset.range (2 * m), (-1 : ℝ) ^ j = 0 := by
  induction m with
  | zero => simp
  | succ k ih =>
    rw [show 2 * (k + 1) = 2 * k + 1 + 1 by ring, Finset.sum_range_succ, Finset.sum_range_succ, ih,
      pow_succ, pow_mul]
    simp

theorem block_cocycle (m : ℕ) (c : ℝ) (x A : ℕ → ℝ)
    (hrec : ∀ j, x (j + 1) = c - x j - A j) (hper : x (2 * m) = x 0) :
    ∑ j ∈ Finset.range (2 * m), (-1 : ℝ) ^ j * A j = 0 := by
  have key : ∀ j, (-1 : ℝ) ^ j * A j
      = c * (-1 : ℝ) ^ j + ((-1 : ℝ) ^ (j + 1) * x (j + 1) - (-1 : ℝ) ^ j * x j) := by
    intro j
    have hA : A j = c - x j - x (j + 1) := by linarith [hrec j]
    rw [hA, pow_succ]; ring
  simp_rw [key, Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_range_sub
    (fun j => (-1 : ℝ) ^ j * x j)]
  rw [alt_sum_zero, hper, pow_mul]; simp

theorem turn_run (x A : ℕ → ℝ) (hrec : ∀ k, x (k + 1) = x k + A k) (a : ℕ) :
    x a = x 0 + ∑ k ∈ Finset.range a, A k := by
  induction a with
  | zero => simp
  | succ n ih => rw [hrec, ih, Finset.sum_range_succ]; ring

/-! ### Conformal factor and its symmetries -/


/-- conformal factor, real coordinates `ζ = a + i b`. -/
noncomputable def lam (a b : ℝ) : ℝ :=
  (1 + 4 / ((a - 1)^2 + b^2) + 4 / ((a + 1)^2 + b^2)) / (a^2 + b^2 + 3)

/-- conformal factor, complex form. -/
noncomputable def lamC (z : ℂ) : ℝ :=
  (1 + 4 / normSq (z - 1) + 4 / normSq (z + 1)) / (normSq z + 3)

theorem lamC_eq_lam (z : ℂ) : lamC z = lam z.re z.im := by
  simp [lamC, lam, normSq_apply]; ring_nf

/-- the 3-cycle `C₀ = ∞ → C₁ = -1 → C₂ = 1 → ∞`. -/
noncomputable def tau (z : ℂ) : ℂ := (z + 3) / (1 - z)

theorem tau_hasDerivAt (z : ℂ) (hz : z ≠ 1) : HasDerivAt tau (4 / (1 - z)^2) z := by
  have h1 : (1 - z) ≠ 0 := sub_ne_zero.mpr (Ne.symm hz)
  have hc : HasDerivAt (fun y : ℂ => y + 3) 1 z := (hasDerivAt_id z).add_const 3
  have hdd : HasDerivAt (fun y : ℂ => 1 - y) (-1) z := by
    simpa using (hasDerivAt_id z).const_sub 1
  have hq := hc.div hdd h1
  show HasDerivAt (fun y => (y + 3) / (1 - y)) _ z
  convert hq using 1
  ring

theorem tau_sub_one (z : ℂ) (hz : z ≠ 1) : tau z - 1 = 2 * (z + 1) / (1 - z) := by
  have h1 : (1 - z) ≠ 0 := sub_ne_zero.mpr (Ne.symm hz)
  unfold tau; field_simp; ring

theorem tau_add_one (z : ℂ) (hz : z ≠ 1) : tau z + 1 = 4 / (1 - z) := by
  have h1 : (1 - z) ≠ 0 := sub_ne_zero.mpr (Ne.symm hz)
  unfold tau; field_simp; ring

theorem normSq_add_three (z : ℂ) : normSq (z + 3) + 3 * normSq (1 - z) = 4 * (normSq z + 3) := by
  simp [normSq_apply]; ring

/-- **The 3-cycle is an isometry of the pants metric**: `λ(τ z) |τ'(z)|² = λ(z)`. -/
theorem lamC_tau (z : ℂ) (h1 : z ≠ 1) (h2 : z ≠ -1) :
    lamC (tau z) * normSq (4 / (1 - z)^2) = lamC z := by
  have hn : normSq (1 - z) ≠ 0 := by
    rw [Ne, normSq_eq_zero]; exact sub_ne_zero.mpr (Ne.symm h1)
  have hm : normSq (z + 1) ≠ 0 := by
    rw [Ne, normSq_eq_zero]; intro h; apply h2; linear_combination h
  have hzm : normSq (z - 1) = normSq (1 - z) := by
    rw [← normSq_neg]; ring_nf
  have hA : normSq (tau z) = normSq (z + 3) / normSq (1 - z) := by unfold tau; rw [map_div₀]
  have hB : normSq (tau z - 1) = 4 * normSq (z + 1) / normSq (1 - z) := by
    rw [tau_sub_one z h1, map_div₀, map_mul]; congr 1; simp [normSq_apply]; norm_num
  have hC : normSq (tau z + 1) = 16 / normSq (1 - z) := by
    rw [tau_add_one z h1, map_div₀]; simp [normSq_apply]; norm_num
  have hD : normSq (4 / (1 - z)^2) = 16 / normSq (1 - z)^2 := by
    rw [map_div₀, map_pow]; simp [normSq_apply]; norm_num
  have hpos : 0 < normSq z + 3 := by have := normSq_nonneg z; linarith
  have hE : normSq (z + 3) = 4 * (normSq z + 3) - 3 * normSq (1 - z) := by
    linarith [normSq_add_three z]
  unfold lamC
  rw [hA, hB, hC, hD, hzm, hE]
  have hq : (4 * (normSq z + 3) - 3 * normSq (1 - z)) / normSq (1 - z) + 3
      = 4 * (normSq z + 3) / normSq (1 - z) := by field_simp; ring
  rw [hq]
  field_simp
  ring

/-- the mirror `m : ζ ↦ ζ̄` and the transposition `ζ ↦ -ζ` are isometries (|derivative| = 1). -/
theorem lamC_conj (z : ℂ) : lamC (starRingEnd ℂ z) = lamC z := by
  simp [lamC, normSq_apply]

theorem lamC_neg (z : ℂ) : lamC (-z) = lamC z := by
  simp only [lamC, normSq_apply, neg_re, neg_im, sub_re, add_re, sub_im, add_im, one_re, one_im]
  ring_nf

/-- `τ` preserves the upper half-plane (upper hemisphere): `Im τ z = 4 Im z / |1-z|²`. -/
theorem tau_im (z : ℂ) : (tau z).im = 4 * z.im / normSq (1 - z) := by
  unfold tau; rw [div_im]; simp [normSq_apply]; ring

theorem tau_tau_tau (z : ℂ) (h1 : z ≠ 1) (h2 : z ≠ -1) : tau (tau (tau z)) = z := by
  have hn : (1 - z) ≠ 0 := sub_ne_zero.mpr (Ne.symm h1)
  have hp : (z + 1) ≠ 0 := by intro h; apply h2; linear_combination h
  have e1 : tau z ≠ 1 := by
    intro h; unfold tau at h; rw [div_eq_one_iff_eq hn] at h; apply h2; linear_combination h / 2
  have e2 : 1 - tau z ≠ 0 := sub_ne_zero.mpr (Ne.symm e1)
  have t2 : tau (tau z) = (z - 3) / (z + 1) := by
    unfold tau at e2 ⊢
    rw [div_add' _ _ _ hn, one_sub_div hn, div_div_div_cancel_right₀ hn]
    · rw [div_eq_div_iff _ hp]
      · ring
      · intro h; apply hp; linear_combination -h / 2
  have e3 : z + 1 - (z - 3) ≠ 0 := by ring_nf; norm_num
  rw [t2]; unfold tau
  rw [div_add' _ _ _ hp, one_sub_div hp, div_div_div_cancel_right₀ hp, div_eq_iff e3]
  ring

/-- Euler points `E₀ = 0 → E₁ = 3 → E₂ = -3 → E₀`. -/
theorem tau_euler : tau 0 = 3 ∧ tau 3 = -3 ∧ tau (-3) = 0 := by
  unfold tau; norm_num

/-- `τ` permutes the three collinear arcs: `(-1,1) → (1,∞) → (-∞,-1) → (-1,1)`. -/
theorem tau_arc0 (a : ℝ) (h0 : -1 < a) (h1 : a < 1) : 1 < (a + 3) / (1 - a) := by
  rw [lt_div_iff₀ (by linarith)]; linarith
theorem tau_arc1 (a : ℝ) (h1 : 1 < a) : (a + 3) / (1 - a) < -1 := by
  rw [div_lt_iff_of_neg (by linarith)]; linarith
theorem tau_arc2 (a : ℝ) (h1 : a < -1) : -1 < (a + 3) / (1 - a) ∧ (a + 3) / (1 - a) < 1 := by
  constructor
  · rw [lt_div_iff₀ (by linarith)]; linarith
  · rw [div_lt_iff₀ (by linarith)]; linarith
theorem tau_ofReal (a : ℝ) : tau (a : ℂ) = (((a + 3) / (1 - a) : ℝ) : ℂ) := by
  unfold tau; push_cast; ring

/-! ### Half-strip density, length ≥ height, ceiling combinatorics -/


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

/-- **every syzygy segment costs at least π (assembled, adjacent-arc form)**: a C¹ path `w = x + i y` in the
half-strip (off the puncture `w = 0`) from the ray `y = 0` to the ray `y = π` has `g`-length
`∫ ρ(w) |w'| ≥ π`, where `ρ² = λ(cosh w) |sinh w|²`.  For the other two pairs of arcs apply the isometry `τ`
(`lamC_tau`, `tau_im`, `tau_arc0/1/2`); strictness (`> π`) follows from `strip_density_gt_one` on paper. -/
theorem strip_path_length_ge_pi (x y x' y' : ℝ → ℝ) (s0 s1 : ℝ) (h01 : s0 ≤ s1)
    (hy : ∀ s ∈ Set.uIcc s0 s1, HasDerivAt y (y' s) s)
    (hy' : IntervalIntegrable y' MeasureTheory.volume s0 s1)
    (hoff : ∀ s ∈ Set.Icc s0 s1, 0 < Real.sinh (x s) ^ 2 + Real.sin (y s) ^ 2)
    (hL : IntervalIntegrable (fun s => Real.sqrt (lam (Real.cosh (x s) * Real.cos (y s))
        (Real.sinh (x s) * Real.sin (y s)) * (Real.sinh (x s) ^ 2 + Real.sin (y s) ^ 2))
        * Real.sqrt (x' s ^ 2 + y' s ^ 2)) MeasureTheory.volume s0 s1)
    (hstart : y s0 = 0) (hend : y s1 = Real.pi) :
    Real.pi ≤ ∫ s in s0..s1, Real.sqrt (lam (Real.cosh (x s) * Real.cos (y s))
        (Real.sinh (x s) * Real.sin (y s)) * (Real.sinh (x s) ^ 2 + Real.sin (y s) ^ 2))
        * Real.sqrt (x' s ^ 2 + y' s ^ 2) := by
  have h := length_ge_dy y y' _ s0 s1 h01 hy hy' hL (fun s hs => by
    apply density_dominates
    rw [Real.one_le_sqrt]
    exact (strip_density_gt_one (x s) (y s) (hoff s hs)).le)
  rw [hstart, hend, sub_zero, abs_of_pos Real.pi_pos] at h
  exact h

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
