import Mathlib

/-!
SKEPTIC T020 (session 20261211-three-body-ii): the exact form of the exception clause in CRAFTSMAN's square law (T017).

`P = Q²`, `μ` an eigenvalue of `Q`, `a = μ² + μ⁻²` the corresponding index of `P`.
CRAFTSMAN's `square_index_ge` proves `a ≥ -2` when `α = μ + μ⁻¹` is real.  The statement that is true without
that assumption: if the index `a` is real and `a < -2`, then `μ` is purely imaginary.  (For a real symplectic
`4 × 4` matrix `Q` the eigenvalues are then `±i r, ±i / r`, so `P` has the double index `a = b = -(r² + r⁻²)`.)
-/

/-- An index `a = μ² + μ⁻²` of a square that is real and below `-2` forces `μ` onto the imaginary axis. -/
theorem square_index_lt_neg_two (μ : ℂ) (hμ : μ ≠ 0) (a : ℝ)
    (h : μ ^ 2 + μ⁻¹ ^ 2 = (a : ℂ)) (ha : a < -2) : μ.re = 0 := by
  have hα : (μ + μ⁻¹) ^ 2 = (a : ℂ) + 2 := by
    rw [← h]; field_simp; ring
  have hre := congrArg Complex.re hα
  have him := congrArg Complex.im hα
  simp only [pow_two, Complex.mul_re, Complex.mul_im, Complex.add_re, Complex.add_im, Complex.ofReal_re,
    Complex.ofReal_im] at hre him
  norm_num at hre him
  have hn : 0 < Complex.normSq μ := Complex.normSq_pos.mpr hμ
  -- α.re = 0   (simp has already unfolded `μ⁻¹.re = μ.re / |μ|²`, `μ⁻¹.im = -μ.im / |μ|²`)
  have hαre : μ.re + μ.re / Complex.normSq μ = 0 := by
    by_contra hne
    have h2 : (μ.re + μ.re / Complex.normSq μ) * (μ.im + -μ.im / Complex.normSq μ) = 0 := by linarith
    rcases mul_eq_zero.mp h2 with h3 | h3
    · exact hne h3
    · rw [h3] at hre
      nlinarith [sq_nonneg (μ.re + μ.re / Complex.normSq μ)]
  have h3 : μ.re * (Complex.normSq μ + 1) = 0 := by
    field_simp at hαre
    linarith
  rcases mul_eq_zero.mp h3 with h4 | h4
  · exact h4
  · linarith

/-- Contrapositive, the form used on a census: an eigenvalue `μ` of the half-period map that is not on the
imaginary axis gives an index of the full-period map that is not a real number below `-2`. -/
theorem square_index_not_inverse_hyperbolic (μ : ℂ) (hμ : μ ≠ 0) (hre : μ.re ≠ 0) (a : ℝ)
    (h : μ ^ 2 + μ⁻¹ ^ 2 = (a : ℂ)) : -2 ≤ a := by
  by_contra hlt
  exact hre (square_index_lt_neg_two μ hμ a h (not_le.mp hlt))

/-- On the imaginary axis the index is `-(r² + r⁻²) ≤ -2`, with equality iff `r² = 1`. -/
theorem square_index_imaginary (r : ℝ) (hr : r ≠ 0) :
    ((Complex.I * r) ^ 2 + (Complex.I * r)⁻¹ ^ 2 = ((-(r ^ 2 + (r ^ 2)⁻¹) : ℝ) : ℂ)) ∧
    -(r ^ 2 + (r ^ 2)⁻¹) ≤ -2 := by
  constructor
  · rw [inv_pow, mul_pow, Complex.I_sq]
    push_cast
    rw [neg_one_mul, inv_neg]
    ring
  · have hp : 0 < r ^ 2 := by positivity
    have : 2 ≤ r ^ 2 + (r ^ 2)⁻¹ := by
      have h1 : r ^ 2 * (r ^ 2)⁻¹ = 1 := mul_inv_cancel₀ hp.ne'
      nlinarith [sq_nonneg (r ^ 2 - 1), inv_pos.mpr hp, sq_nonneg (r ^ 2 - (r ^ 2)⁻¹)]
    linarith
