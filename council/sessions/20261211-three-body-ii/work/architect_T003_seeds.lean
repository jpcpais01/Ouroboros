import Mathlib

/-!
ARCHITECT T003 (session 20261211-three-body-ii): three Lean seeds for the proposed laws.

* `kepler_density` : the pointwise inequality behind the rotation floor (Law A):
    (1/2) w^2 ρ^2 + w^2 a^3 / ρ ≥ (3/2) w^2 a^2   (ρ, a > 0),  equality iff ρ = a.
  With a^3 = M / w^2 this is  (1/2) w^2 ρ^2 + M/ρ ≥ (3/2) (M w)^{2/3}.
* `first_law_scaled` : the algebra of the first law (Law B).  If along a family (parameter s)
    A = -3 E τ      (virial)        and        A' = L θ' - E τ'   (variation of the action),
  then  (τ (-E)^{3/2})' = (1/2) (-E)^{1/2} L θ'.
* `routh_quartic` : the Gascheau–Routh criterion as a fact about the quartic
    λ^4 + w^2 λ^2 + (27/4) β w^4   (β = σ₂/M², w ≠ 0):
  it has four distinct purely imaginary roots  iff  27 β < 1 (stated through x = λ²: two distinct
  negative real roots).
-/

/-- Pointwise Kepler density bound, cube-root-free form. -/
theorem kepler_density {w ρ a : ℝ} (hρ : 0 < ρ) (ha : 0 < a) :
    (3/2) * w^2 * a^2 ≤ (1/2) * w^2 * ρ^2 + w^2 * a^3 / ρ := by
  have key : 0 ≤ w^2 * ((ρ - a)^2 * (ρ + 2*a)) := by positivity
  rw [← sub_nonneg]
  have : (1/2) * w^2 * ρ^2 + w^2 * a^3 / ρ - (3/2) * w^2 * a^2
      = w^2 * ((ρ - a)^2 * (ρ + 2*a)) / (2 * ρ) := by
    field_simp
    ring
  rw [this]
  positivity

/-- Equality case of `kepler_density`. -/
theorem kepler_density_eq {w ρ a : ℝ} (hw : w ≠ 0) (hρ : 0 < ρ) (ha : 0 < a)
    (h : (1/2) * w^2 * ρ^2 + w^2 * a^3 / ρ = (3/2) * w^2 * a^2) : ρ = a := by
  have h2 : w^2 * ((ρ - a)^2 * (ρ + 2*a)) = 0 := by
    field_simp at h
    nlinarith [h]
  have hw2 : w^2 ≠ 0 := pow_ne_zero 2 hw
  have h3 : (ρ - a)^2 * (ρ + 2*a) = 0 := by
    rcases mul_eq_zero.mp h2 with h' | h'
    · exact absurd h' hw2
    · exact h'
  have h4 : ρ + 2*a ≠ 0 := by positivity
  have h5 : (ρ - a)^2 = 0 := by
    rcases mul_eq_zero.mp h3 with h' | h'
    · exact h'
    · exact absurd h' h4
  have := pow_eq_zero_iff (two_ne_zero) |>.mp h5
  linarith

/-- The algebra of the first law: virial `A = -3 E τ` plus `dA = L dθ - E dτ` give
`d(τ |E|^{3/2}) = (1/2) |E|^{1/2} L dθ`. -/
theorem first_law_scaled {E τ θ A : ℝ → ℝ} {E' τ' θ' A' L s : ℝ}
    (hE : HasDerivAt E E' s) (hτ : HasDerivAt τ τ' s) (_hθ : HasDerivAt θ θ' s)
    (hA : HasDerivAt A A' s)
    (hneg : E s < 0)
    (virial : ∀ u, A u = -3 * E u * τ u)
    (variation : A' = L * θ' - E s * τ') :
    HasDerivAt (fun u => τ u * (-(E u)) ^ (3/2 : ℝ))
      ((1/2) * (-(E s)) ^ (1/2 : ℝ) * L * θ') s := by
  have hpos : 0 < -(E s) := by linarith
  -- derivative of A from the virial identity
  have hA2 : HasDerivAt A (-3 * E' * τ s + -3 * E s * τ') s := by
    have h1 : HasDerivAt (fun u => -3 * E u * τ u) (-3 * E' * τ s + -3 * E s * τ') s := by
      have h0 := ((hE.const_mul (-3 : ℝ)).mul hτ)
      exact h0
    have : A = fun u => -3 * E u * τ u := funext virial
    rw [this]; exact h1
  have hEq : A' = -3 * E' * τ s + -3 * E s * τ' := hA.unique hA2
  have hrel : L * θ' = -3 * E' * τ s - 2 * E s * τ' := by linarith [variation, hEq]
  have hpow : HasDerivAt (fun u => (-(E u)) ^ (3/2 : ℝ))
      (-E' * (3/2 : ℝ) * (-(E s)) ^ ((3/2 : ℝ) - 1)) s :=
    (hE.neg).rpow_const (Or.inl hpos.ne')
  have hprod := hτ.mul hpow
  have h32 : (-(E s)) ^ (3/2 : ℝ) = (-(E s)) * (-(E s)) ^ (1/2 : ℝ) := by
    rw [show (3/2 : ℝ) = 1 + 1/2 by norm_num, Real.rpow_add hpos, Real.rpow_one]
  have h12 : (-(E s)) ^ ((3/2 : ℝ) - 1) = (-(E s)) ^ (1/2 : ℝ) := by norm_num
  convert hprod using 1
  rw [h12, h32]
  have : (1/2) * (-(E s)) ^ (1/2 : ℝ) * L * θ'
      = (1/2) * (-(E s)) ^ (1/2 : ℝ) * (L * θ') := by ring
  rw [this, hrel]
  ring

/-- Gascheau–Routh, quartic form (in `x = λ²`, `W = w² > 0`): `x² + W x + (27/4) β W² = 0` has two
distinct negative real roots iff `27 β < 1` (given `β > 0`). -/
theorem routh_quartic {W β : ℝ} (hW : 0 < W) (hβ : 0 < β) :
    (∃ x y : ℝ, x < 0 ∧ y < 0 ∧ x ≠ y ∧ x^2 + W*x + (27/4)*β*W^2 = 0 ∧ y^2 + W*y + (27/4)*β*W^2 = 0)
      ↔ 27 * β < 1 := by
  constructor
  · rintro ⟨x, y, _, _, hxy, hx, hy⟩
    -- x + y = -W, x y = (27/4) β W², and (x - y)² > 0
    have hsub : (x - y) * (x + y + W) = 0 := by ring_nf; nlinarith [hx, hy]
    have hsum : x + y + W = 0 := by
      rcases mul_eq_zero.mp hsub with h | h
      · exact absurd (sub_eq_zero.mp h) hxy
      · exact h
    have hprod : x * y = (27/4) * β * W^2 := by nlinarith [hx, hy, hsum]
    have hd : 0 < (x - y)^2 := by
      have : x - y ≠ 0 := sub_ne_zero.mpr hxy
      positivity
    have : (x - y)^2 = W^2 * (1 - 27 * β) := by nlinarith [hsum, hprod]
    have h2 : 0 < W^2 * (1 - 27 * β) := by linarith
    have hW2 : 0 < W^2 := by positivity
    have := (mul_pos_iff_of_pos_left hW2).mp h2
    linarith
  · intro h
    have hd : 0 < 1 - 27 * β := by linarith
    set r := Real.sqrt (1 - 27 * β) with hr
    have hr0 : 0 < r := Real.sqrt_pos.mpr hd
    have hr2 : r^2 = 1 - 27 * β := Real.sq_sqrt hd.le
    have hr1 : r < 1 := by nlinarith [hr2, hr0]
    refine ⟨W * (-1 + r) / 2, W * (-1 - r) / 2, ?_, ?_, ?_, ?_, ?_⟩
    · nlinarith
    · nlinarith
    · intro heq
      have : W * r = 0 := by linarith
      rcases mul_eq_zero.mp this with h' | h'
      · linarith
      · linarith
    · nlinarith [hr2]
    · nlinarith [hr2]
