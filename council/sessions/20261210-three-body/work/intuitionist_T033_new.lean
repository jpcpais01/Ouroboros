import Mathlib

namespace Ouroboros.ThreeBody.Pants

open Complex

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

end Ouroboros.ThreeBody.Pants
