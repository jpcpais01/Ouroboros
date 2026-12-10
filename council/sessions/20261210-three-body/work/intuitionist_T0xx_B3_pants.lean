import Mathlib

/-!
# Breakout B3 (INTUITIONIST): the algebraic core of the strong-force pants theorems

Global coordinate `ζ = a + i b` on the shape sphere (equal masses, `U = Σ 1/r_ij²`, `E = 0`, `L = 0`,
normalised so that length = action): collision points `C₀ = ∞`, `C₁,₂ = ∓1`, Lagrange points `±i√3`,
Euler point `E₀ = 0`, collinear equator = real axis.  The reduced Jacobi–Maupertuis metric is
`g = lam(a,b) |dζ|²` with
  `lam = (1/(|ζ|²+3)) (1 + 4/|ζ-1|² + 4/|ζ+1|²) = P / ((|ζ|²+3) |ζ²-1|²)`,  `P = (|ζ|²+3)² + 4 b²`.

What is verified here (everything else in the B3 turn is paper proof or numerics):
* `lam_closed_form` : the two expressions for `lam` agree (real-algebraic identity).
* `curvature_numerator` : with `P_a, P_b, ΔP` written out, `(P ΔP - |∇P|²)(r²+3)² - 12 P²`
  `= 4((r²+3)² - 12 b²)(5(r²+3)² + 4 b²)`.  Since `log|ζ²-1|⁻²` is harmonic, this is the statement
  `K = -2|ζ²+3|²|ζ²-1|²(5(r²+3)²+4b²) / ((r²+3) P³)`, i.e. `K ≤ 0` with equality only at `ζ = ±i√3`.
  (That `P_a, P_b, ΔP` are the derivatives of `P` is elementary and sympy-checked, not Lean-checked.)
* `lagrange_factor` : `(r²+3)² - 12 b² = (a² + (b-√3)²)(a² + (b+√3)²)`  (zero set = Lagrange points).
* `floor_density` : in half-strip coordinates `w = x+iy` (`ζ = cosh w`) the density satisfies
  `ρ² ≥ 1 + 2/(sinh²x + sin²y) > 1`; stated for `S = sinh² x ≥ 0`, `t = sin² y ∈ [0,1]`.
* `block_cocycle` : if `x (j+1) = c - x j - A j` for all `j` and `x` is `2m`-periodic then
  `Σ_{j<2m} (-1)^j A j = 0`  (Gauss–Bonnet bookkeeping ⇒ Σ_L = Σ_R).
* `turn_run` : if `x (k+1) = x k + A k` on a run then `x a = x 0 + Σ_{k<a} A k`.
-/

namespace Ouroboros.ThreeBody.Pants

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

end Ouroboros.ThreeBody.Pants
