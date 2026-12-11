import Mathlib

/-!
CRAFTSMAN T013.  The stability index of a reciprocal pair, as a fact about one quadratic.
A reduced Floquet pair `λ, 1/λ` of a periodic orbit is the root pair of `z^2 - a z + 1`, `a = λ + 1/λ` real
(or the pair belongs to a complex quadruplet).  The census (`craftsman_T013_census.py`) classifies orbits by `a, b`.
These two lemmas are the criterion it uses:  `|a| ≤ 2`  ⇒ both roots on the unit circle;
`2 < a` ⇒ a real root `> 1` (direct hyperbolic);  `a < -2` ⇒ a real root `< -1` (inverse hyperbolic).
-/

namespace CraftsmanT013

/-- `|a| ≤ 2`: every complex root of `z^2 - a z + 1` has `|z|^2 = 1`. -/
theorem index_elliptic (a : ℝ) (ha : |a| ≤ 2) (z : ℂ) (hz : z ^ 2 - (a : ℂ) * z + 1 = 0) :
    Complex.normSq z = 1 := by
  have hre := congrArg Complex.re hz
  have him := congrArg Complex.im hz
  simp [pow_two] at hre him
  rw [Complex.normSq_apply]
  have h2 := abs_le.mp ha
  by_cases hy : z.im = 0
  · -- real root: forces a^2 ≥ 4, hence a = ±2 and z = ±1
    rw [hy] at hre ⊢
    have hx : z.re ^ 2 - a * z.re + 1 = 0 := by nlinarith
    have hd : (2 * z.re - a) ^ 2 = a ^ 2 - 4 := by nlinarith
    have ha2 : a ^ 2 ≤ 4 := by nlinarith [h2.1, h2.2]
    have hz0 : (2 * z.re - a) ^ 2 = 0 := by nlinarith [sq_nonneg (2 * z.re - a)]
    have hz1 : 2 * z.re - a = 0 := by exact pow_eq_zero_iff (two_ne_zero) |>.mp hz0
    nlinarith
  · have hx : 2 * z.re = a := by
      have : z.im * (2 * z.re - a) = 0 := by nlinarith
      rcases mul_eq_zero.mp this with h | h
      · exact absurd h hy
      · linarith
    nlinarith

/-- `2 < a`: the quadratic has a real root larger than 1 (a multiplier outside the unit circle). -/
theorem index_hyperbolic (a : ℝ) (ha : 2 < a) : ∃ x : ℝ, 1 < x ∧ x ^ 2 - a * x + 1 = 0 := by
  have hd : 0 < a ^ 2 - 4 := by nlinarith
  refine ⟨(a + Real.sqrt (a ^ 2 - 4)) / 2, ?_, ?_⟩
  · have := Real.sqrt_pos.mpr hd
    linarith
  · have hs : Real.sqrt (a ^ 2 - 4) ^ 2 = a ^ 2 - 4 := Real.sq_sqrt hd.le
    nlinarith

/-- `a < -2`: a real root smaller than `-1` (period-doubling side). -/
theorem index_inverse_hyperbolic (a : ℝ) (ha : a < -2) : ∃ x : ℝ, x < -1 ∧ x ^ 2 - a * x + 1 = 0 := by
  obtain ⟨x, hx1, hx⟩ := index_hyperbolic (-a) (by linarith)
  exact ⟨-x, by linarith, by nlinarith⟩

/-- Traces: if the four reduced multipliers are `l, 1/l, m, 1/m` then with `a = l + 1/l`, `b = m + 1/m`
the sum of the multipliers is `a + b` and the sum of their squares is `a^2 + b^2 - 4`
(the two numbers the census reads off `tr P` and `tr P^2`). -/
theorem trace_identities (l m : ℂ) (hl : l ≠ 0) (hm : m ≠ 0) :
    l + l⁻¹ + m + m⁻¹ = (l + l⁻¹) + (m + m⁻¹) ∧
    l ^ 2 + l⁻¹ ^ 2 + m ^ 2 + m⁻¹ ^ 2 = (l + l⁻¹) ^ 2 + (m + m⁻¹) ^ 2 - 4 := by
  refine ⟨by ring, ?_⟩
  field_simp
  ring

/-- `det (1 - P_red) = (2 - a)(2 - b)`: the product of `(1 - λ)` over the four multipliers. -/
theorem det_one_sub (l m : ℂ) (hl : l ≠ 0) (hm : m ≠ 0) :
    (1 - l) * (1 - l⁻¹) * ((1 - m) * (1 - m⁻¹)) = (2 - (l + l⁻¹)) * (2 - (m + m⁻¹)) := by
  field_simp
  ring

/-! ### The square law (orbits with a half-period symmetry: classes I.A, I.B)

If `x(t + T/2) = g x(t)` then the reduced monodromy is a square, `P = Q^2`, `Q = g⁻¹ ∘ Φ_{T/2}`, so each multiplier is
`λ = μ^2` and each index is `a = α^2 - 2` with `α = μ + 1/μ` the index of `Q`.  For real `α` this gives `a ≥ -2`:
such an orbit has no inverse-hyperbolic index.  (Census: 0 of 456 indices below -2 in class I, 114 of 370 in class II.) -/

theorem square_index (μ : ℂ) (hμ : μ ≠ 0) : μ ^ 2 + μ⁻¹ ^ 2 = (μ + μ⁻¹) ^ 2 - 2 := by
  field_simp
  ring

theorem square_index_ge (α : ℝ) : -2 ≤ α ^ 2 - 2 := by nlinarith [sq_nonneg α]

/-- matrix form, one degree of freedom: a real 2×2 matrix of determinant 1 has `tr (Q^2) = (tr Q)^2 - 2 ≥ -2`. -/
theorem trace_sq_fin_two (Q : Matrix (Fin 2) (Fin 2) ℝ) (h : Q.det = 1) :
    (Q * Q).trace = Q.trace ^ 2 - 2 ∧ -2 ≤ (Q * Q).trace := by
  have key : (Q * Q).trace = Q.trace ^ 2 - 2 := by
    rw [Matrix.det_fin_two] at h
    simp [Matrix.trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two]
    nlinarith
  exact ⟨key, by rw [key]; nlinarith [sq_nonneg Q.trace]⟩

/-- the cube (a third-period symmetry, e.g. a choreography): `a = α^3 - 3α`, which is `-2` only at `α = 1` or `α = -2`. -/
theorem cube_index (μ : ℂ) (hμ : μ ≠ 0) : μ ^ 3 + μ⁻¹ ^ 3 = (μ + μ⁻¹) ^ 3 - 3 * (μ + μ⁻¹) := by
  field_simp
  ring

theorem cube_index_eq_neg_two (α : ℝ) : α ^ 3 - 3 * α = -2 ↔ α = 1 ∨ α = -2 := by
  constructor
  · intro h
    have : (α - 1) ^ 2 * (α + 2) = 0 := by nlinarith
    rcases mul_eq_zero.mp this with h1 | h1
    · left; have := pow_eq_zero_iff (two_ne_zero) |>.mp h1; linarith
    · right; linarith
  · rintro (h | h) <;> subst h <;> norm_num

end CraftsmanT013
