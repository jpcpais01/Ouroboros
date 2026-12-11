import Mathlib

/-!
INTUITIONIST, turn T029 (files named T027).  The joint of Law K and the tumbling law: the real-number algebra.

Notation: `k = 1/b` are the three curvatures of the period, `T* = T0* + k θ²/4` along the three families born at a
planar `L = 0` orbit; `k3` belongs to the planar family (`k3 = dL*/dθ = 1/χ*`).
Nothing here is about a flow: the hypotheses are the laws, the conclusions are what they imply together.
-/

namespace Ouroboros.ThreeBody.Joint

/-- The tumbling factor in curvature variables. -/
theorem tumbling_factor_curv (bi bj bk : ℝ) (hi : bi ≠ 0) (_hj : bj ≠ 0) (_hk : bk ≠ 0) :
    (1 - bj / bi) * (1 - bk / bi) = (1 - bi⁻¹ / bj⁻¹) * (1 - bi⁻¹ / bk⁻¹) := by
  field_simp

/-- In curvature variables the tumbling pair is hyperbolic iff `(kj - ki)(kk - ki) kj kk < 0`:
the unstable family is the one separated from `0` by the other two in the cyclic order of `{ki, kj, kk, 0}`. -/
theorem tumbling_neg_iff_curv (ki kj kk : ℝ) (hj : kj ≠ 0) (hk : kk ≠ 0) :
    (1 - ki / kj) * (1 - ki / kk) < 0 ↔ (kj - ki) * (kk - ki) * (kj * kk) < 0 := by
  have h : (1 - ki / kj) * (1 - ki / kk) * (kj * kk) ^ 2 = (kj - ki) * (kk - ki) * (kj * kk) := by
    field_simp
  have hpos : 0 < (kj * kk) ^ 2 := by positivity
  rw [← h]
  constructor
  · intro h1; exact mul_neg_of_neg_of_pos h1 hpos
  · intro h1
    by_contra h2
    rw [not_lt] at h2
    have := mul_nonneg h2 hpos.le
    linarith

/-- **Hill product formula at a birth (algebra).**  Inputs: Law K on the planar family at `γ₀` (`Δ0 = -Hpl k3`);
Law K in space on the family `Γ_i` (`s Δred = -H3 ki`, `s = 4 sin²(θ/2)` the forced tilt pair);
the tumbling law to leading order (`Δred = Δ0 (1 - ki/kj)(1 - ki/kk) θ²`).
Output: the spatial Hill determinant of `Γ_i` is the planar Hill determinant of `γ₀`, times `det B = 1/(ka kb)`
(the vertical Hill determinant), times `s θ² (kj - ki)(kk - ki)` (the Hessian of the period on the sphere of axes). -/
theorem hill_product (Hpl H3 D0 Dred s θ ki kj kk k3 ka kb : ℝ)
    (hi : ki ≠ 0) (hj : kj ≠ 0) (hk : kk ≠ 0) (h3 : k3 ≠ 0) (ha : ka ≠ 0) (hb : kb ≠ 0)
    (hperm : ki * kj * kk = ka * kb * k3)
    (hK0 : D0 = -(Hpl * k3)) (hK3 : s * Dred = -(H3 * ki))
    (hT : Dred = D0 * ((1 - ki / kj) * (1 - ki / kk)) * θ ^ 2) :
    H3 = Hpl * (ka * kb)⁻¹ * (s * θ ^ 2 * ((kj - ki) * (kk - ki))) := by
  have e1 : H3 * ki * (kj * kk) = s * Hpl * k3 * θ ^ 2 * ((kj - ki) * (kk - ki)) := by
    have : H3 * ki = -(s * Dred) := by linarith
    rw [this, hT, hK0]
    field_simp
  have hab : ka * kb ≠ 0 := mul_ne_zero ha hb
  have e2 : H3 * (ka * kb * k3) = s * Hpl * k3 * θ ^ 2 * ((kj - ki) * (kk - ki)) := by
    rw [← hperm]; linarith
  have e3 : H3 * (ka * kb) = s * Hpl * θ ^ 2 * ((kj - ki) * (kk - ki)) := by
    have := mul_right_cancel₀ h3 (by linarith : H3 * (ka * kb) * k3 = s * Hpl * θ ^ 2 * ((kj - ki) * (kk - ki)) * k3)
    exact this
  field_simp
  linarith

/-- **Stability from two indices.**  `e1 = (-1)^{ind_planar(γ₀)}`, `e3 = (-1)^{ind_space(Γ_i)}` (Law K (ii) twice),
Law K (i) in the plane and in space, and the splitting `Δred = Δ0 · Δtumb`.  Then the tumbling pair is elliptic
(`Δtumb > 0`) iff `e1 e3 ki k3 > 0`. -/
theorem tumbling_sign_of_indices (Hpl H3 D0 Dred Dtumb s ki k3 e1 e3 : ℝ)
    (he1 : e1 ^ 2 = 1) (he3 : e3 ^ 2 = 1) (hs : 0 < s) (h3 : k3 ≠ 0)
    (hP1 : 0 < Hpl * e1) (hP3 : 0 < H3 * e3)
    (hK0 : D0 = -(Hpl * k3)) (hK3 : s * Dred = -(H3 * ki)) (hsplit : Dred = D0 * Dtumb) :
    0 < Dtumb ↔ 0 < e1 * e3 * (ki * k3) := by
  have hHpl : Hpl ≠ 0 := by rintro rfl; simp at hP1
  have hA : 0 < s * (Hpl * k3) ^ 2 := by have := mul_ne_zero hHpl h3; positivity
  have hP : 0 < (Hpl * e1) * (H3 * e3) := mul_pos hP1 hP3
  have key : Dtumb * (s * (Hpl * k3) ^ 2) = ((Hpl * e1) * (H3 * e3)) * (e1 * e3 * (ki * k3)) := by
    have h1 : s * (Hpl * k3 * Dtumb) = H3 * ki := by rw [hsplit, hK0] at hK3; linarith
    calc Dtumb * (s * (Hpl * k3) ^ 2) = (s * (Hpl * k3 * Dtumb)) * (Hpl * k3) := by ring
      _ = H3 * ki * (Hpl * k3) := by rw [h1]
      _ = H3 * ki * (Hpl * k3) * (e1 ^ 2 * e3 ^ 2) := by rw [he1, he3]; ring
      _ = ((Hpl * e1) * (H3 * e3)) * (e1 * e3 * (ki * k3)) := by ring
  constructor
  · intro h
    have h2 : 0 < Dtumb * (s * (Hpl * k3) ^ 2) := mul_pos h hA
    rw [key] at h2
    exact (pos_iff_pos_of_mul_pos h2).mp hP
  · intro h
    have h2 : 0 < Dtumb * (s * (Hpl * k3) ^ 2) := by rw [key]; exact mul_pos hP h
    exact (pos_iff_pos_of_mul_pos h2).mpr hA

/-- **Lefschetz count on the momentum sphere (the arithmetic).**  Six fixed points in three antipodal pairs,
each of index `±1`, indices summing to the Euler characteristic `2`: exactly one pair has index `-1`. -/
theorem one_saddle_axis (s1 s2 s3 : ℤ) (h1 : s1 = 1 ∨ s1 = -1) (h2 : s2 = 1 ∨ s2 = -1) (h3 : s3 = 1 ∨ s3 = -1)
    (hsum : 2 * (s1 + s2 + s3) = 2) :
    (s1 = -1 ∧ s2 = 1 ∧ s3 = 1) ∨ (s1 = 1 ∧ s2 = -1 ∧ s3 = 1) ∨ (s1 = 1 ∧ s2 = 1 ∧ s3 = -1) := by
  rcases h1 with rfl | rfl <;> rcases h2 with rfl | rfl <;> rcases h3 with rfl | rfl <;> simp_all

/-- General form: `n` axes, `p` of index `+1` and `q` of index `-1`: `p = q + 1`. -/
theorem lefschetz_axes (p q : ℕ) (hsum : 2 * ((p : ℤ) - q) = 2) : p = q + 1 := by omega

end Ouroboros.ThreeBody.Joint
