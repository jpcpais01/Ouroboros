import Mathlib

/-!
# VISIONARY T014: the polynomial core of Law U (the eights over the mass plane)

Share coordinates `x = s₃ - 5/6`, `y = (s₁ - s₂)/2`; mass coordinates `ξ = ln m₃ - ln √(m₁ m₂)`, `η = ln (m₁/m₂)`.
The cubic share potential `Φ = (A/2) Σ s_k² + B s₁ s₂ s₃` and the mass map `(ξ, η) = -∇Φ`.
Everything here is algebra about this model; nothing here is about the three-body problem itself.
-/

namespace UmbilicCore

/-- the cubic share potential -/
noncomputable def Phi (A B x y : ℝ) : ℝ := (A/2) * (3*x^2/2 + 2*y^2) + B * x * (x^2/4 - y^2)
/-- masses from shares -/
noncomputable def xi (A B x y : ℝ) : ℝ := -(3*A/2)*x - (3*B/4)*x^2 + B*y^2
noncomputable def eta (A B x y : ℝ) : ℝ := -2*A*y + 2*B*x*y

/-- `ξ = -∂Φ/∂x`. -/
theorem xi_is_neg_dPhi_dx (A B x y : ℝ) : HasDerivAt (fun t => Phi A B t y) (-(xi A B x y)) x := by
  unfold Phi xi
  have h : HasDerivAt (fun t : ℝ => (A/2) * (3*t^2/2 + 2*y^2) + B * t * (t^2/4 - y^2))
      ((A/2) * (3*(2*x)/2) + (B * 1 * (x^2/4 - y^2) + B * x * (2*x/4))) x := by
    have h1 : HasDerivAt (fun t : ℝ => t^2) (2*x) x := by simpa using hasDerivAt_pow 2 x
    have hid : HasDerivAt (fun t : ℝ => t) 1 x := hasDerivAt_id x
    have h2 := (((h1.const_mul 3).div_const 2).add_const (2*y^2)).const_mul (A/2)
    have h3 := ((hid.const_mul B).mul ((h1.div_const 4).sub_const (y^2)))
    exact h2.add h3
  convert h using 1
  ring

/-- `η = -∂Φ/∂y`. -/
theorem eta_is_neg_dPhi_dy (A B x y : ℝ) : HasDerivAt (fun t => Phi A B x t) (-(eta A B x y)) y := by
  unfold Phi eta
  have h : HasDerivAt (fun t : ℝ => (A/2) * (3*x^2/2 + 2*t^2) + B * x * (x^2/4 - t^2))
      ((A/2) * (2*(2*y)) + B * x * (-(2*y))) y := by
    have h1 : HasDerivAt (fun t : ℝ => t^2) (2*y) y := by simpa using hasDerivAt_pow 2 y
    have h2 := (((h1.const_mul 2).const_add (3*x^2/2)).const_mul (A/2))
    have h3 := ((h1.const_sub (x^2/4)).const_mul (B*x))
    exact h2.add h3
  convert h using 1
  ring

/-- The Jacobian determinant of the map shares → masses (entries are the partial derivatives of `xi`, `eta`,
written out) is `3 (A² - B² |w|²)`, `|w|² = x² + (4/3) y²`: the singular set is a circle. -/
theorem jacobian_det (A B x y : ℝ) :
    (-(3*A/2) - (3*B/2)*x) * (-2*A + 2*B*x) - (2*B*y) * (2*B*y) = 3 * (A^2 - B^2 * (x^2 + 4*y^2/3)) := by
  ring

/-- The image of the singular circle is a deltoid of inradius `ε_f = 3A²/(4B)` in the plane `ξ + i (√3/2) η`. -/
theorem caustic_is_deltoid (A B ψ : ℝ) (hB : B ≠ 0) :
    xi A B ((A/B) * Real.cos ψ) ((Real.sqrt 3 / 2) * (A/B) * Real.sin ψ)
        = -(3*A^2/(4*B)) * (2 * Real.cos ψ + Real.cos (2*ψ)) ∧
    (Real.sqrt 3 / 2) * eta A B ((A/B) * Real.cos ψ) ((Real.sqrt 3 / 2) * (A/B) * Real.sin ψ)
        = -(3*A^2/(4*B)) * (2 * Real.sin ψ - Real.sin (2*ψ)) := by
  have h3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hs : Real.sin ψ ^ 2 = 1 - Real.cos ψ ^ 2 := by
    have := Real.sin_sq_add_cos_sq ψ; linarith
  unfold xi eta
  rw [Real.cos_two_mul, Real.sin_two_mul]
  constructor
  · field_simp
    ring_nf
    rw [h3, hs]
    ring
  · field_simp
    ring_nf
    rw [h3]
    ring

/-- Isosceles masses (`η = 0`), symmetric eights (`y = 0`): they exist iff `ξ ≤ ε_f` (the fold of Moore's eight). -/
theorem symmetric_eight_iff (A B ξ : ℝ) (hB : 0 < B) :
    (∃ x, xi A B x 0 = ξ) ↔ ξ ≤ 3*A^2/(4*B) := by
  have key : ∀ x, xi A B x 0 = 3*A^2/(4*B) - (3*B/4) * (x + A/B)^2 := by
    intro x; unfold xi; field_simp; ring
  constructor
  · rintro ⟨x, hx⟩
    rw [key] at hx
    have : 0 ≤ (3*B/4) * (x + A/B)^2 := by positivity
    linarith
  · intro h
    refine ⟨-(A/B) + Real.sqrt ((3*A^2/(4*B) - ξ) / (3*B/4)), ?_⟩
    rw [key]
    have hnn : 0 ≤ (3*A^2/(4*B) - ξ) / (3*B/4) := by
      apply div_nonneg <;> [linarith; positivity]
    have : (-(A/B) + Real.sqrt ((3*A^2/(4*B) - ξ) / (3*B/4)) + A/B)^2 = (3*A^2/(4*B) - ξ) / (3*B/4) := by
      rw [show -(A/B) + Real.sqrt ((3*A^2/(4*B) - ξ) / (3*B/4)) + A/B = Real.sqrt ((3*A^2/(4*B) - ξ) / (3*B/4)) by ring]
      exact Real.sq_sqrt hnn
    rw [this]
    field_simp
    ring

/-- Isosceles masses, eights that break the symmetry (`y ≠ 0`): they exist iff `ξ > -3 ε_f` (the cusp),
and they all have the same share `x = A/B`. -/
theorem asymmetric_eight_iff (A B ξ : ℝ) (hB : 0 < B) :
    (∃ x y, y ≠ 0 ∧ xi A B x y = ξ ∧ eta A B x y = 0) ↔ -3 * (3*A^2/(4*B)) < ξ := by
  have hB' : B ≠ 0 := hB.ne'
  constructor
  · rintro ⟨x, y, hy, hξ, hη⟩
    have hx : x = A/B := by
      unfold eta at hη
      have h2 : 2*y*(B*x - A) = 0 := by linarith
      rcases mul_eq_zero.mp h2 with h | h
      · exact absurd (by linarith : y = 0) hy
      · field_simp; linarith
    subst hx
    have e : xi A B (A/B) y = -3 * (3*A^2/(4*B)) + B*y^2 := by unfold xi; field_simp; ring
    rw [e] at hξ
    have : 0 < B*y^2 := by positivity
    linarith
  · intro h
    have hpos : 0 < (ξ + 3 * (3*A^2/(4*B))) / B := div_pos (by linarith) hB
    refine ⟨A/B, Real.sqrt ((ξ + 3 * (3*A^2/(4*B))) / B), (Real.sqrt_pos.mpr hpos).ne', ?_, ?_⟩
    · have e : ∀ y, xi A B (A/B) y = -3 * (3*A^2/(4*B)) + B*y^2 := by intro y; unfold xi; field_simp; ring
      rw [e, Real.sq_sqrt hpos.le]
      field_simp
      ring
    · unfold eta; field_simp; ring

/-- The second symmetric eight at equal masses (`x = -2A/B`: Simó's) and the area law:
its excess of `ln T*` over Moore's eight is `A³/B² = (2/3) ε_f |x|` (Archimedes' parabolic segment). -/
theorem simo_excess (A B : ℝ) (hB : B ≠ 0) :
    xi A B (-(2*A/B)) 0 = 0 ∧ eta A B (-(2*A/B)) 0 = 0 ∧
    Phi A B (-(2*A/B)) 0 = A^3/B^2 ∧ A^3/B^2 = (2/3) * (3*A^2/(4*B)) * (2*A/B) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · unfold xi; field_simp; ring
  · unfold eta; ring
  · unfold Phi; field_simp; ring
  · field_simp; ring

/-- Stability index at Simó's eight in the cubic model: the Jacobian determinant there is `-3` times its value
at Moore's eight (so the exponent of Simó's eight is `√3` times the rotation angle of Moore's, to leading order). -/
theorem simo_hessian_ratio (A B : ℝ) (hB : B ≠ 0) :
    3 * (A^2 - B^2 * ((-(2*A/B))^2 + 4*(0:ℝ)^2/3)) = -3 * (3 * (A^2 - B^2 * ((0:ℝ)^2 + 4*(0:ℝ)^2/3))) := by
  field_simp; ring

end UmbilicCore
