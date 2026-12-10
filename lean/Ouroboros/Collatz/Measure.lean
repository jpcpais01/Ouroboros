import Mathlib

/-!
# The 3-adic Syracuse measure is L²-critical: the abstract skeleton

Session 20261209-collatz-ii, VISIONARY (T017).

Setting (on paper, see transcript T017).  `μ` = law of `X = ∑_{k≥1} 3^{k-1} 2^{-(a_1+…+a_k)}` on `ℤ_3`,
`a_i` iid `Geom(1/2)`.  If `μ = g · Haar`, then `g = ∑_a u_a` a.e. with
`u_a(x) = 3·2^{-a}·g(ψ_a x)·1[2^a x ≡ 1 (3)]`, `ψ_a x = (2^a x - 1)/3`, and the change of variables
`x ↦ ψ_a x` (Haar scales by 3) gives `∫ u_a² = (3·2^{-a})²/3 · ∫ g²`.

* `collatz_l2_constant d` : `∑_{a≥1} (d·2^{-a})²/d = d/3`.  It equals `1` exactly for `d = 3`:
  the diagonal of `‖g‖²` reproduces `‖g‖²` with no room to spare (critical), and for `d ≥ 5` it
  is supercritical.  (`collatz_l2_critical` is the case `d = 3`.)
* `sq_tsum_ge` : pointwise, `(∑ u_a)² ≥ ∑ u_a² + 2 u_i u_j` for `i ≠ j` (in `ℝ≥0∞`).
* `lintegral_sq_eq_top_of_overlap` : on any measure space, if `g = ∑' u_a`, the diagonal energies
  add up to `∫ g²` (criticality), and two distinct pieces overlap with positive correlation,
  then `∫ g² = ∞`.  This is the abstract core of Theorem 3 (`g ∉ L²`).  The two hypotheses
  `hdiag`, `hcross` are discharged on paper (change of variables; positivity Theorem 2).
-/

open MeasureTheory
open scoped ENNReal

namespace Ouroboros.Collatz.Measure

/-- The L² bookkeeping constant of the `d x + 1` Syracuse measure: `∑_{a≥1} (d 2^{-a})²/d = d/3`. -/
theorem collatz_l2_constant (d : ℝ) (hd : d ≠ 0) :
    ∑' a : ℕ, (d * (1 / 2 : ℝ) ^ (a + 1)) ^ 2 / d = d / 3 := by
  have h : ∀ a : ℕ, (d * (1 / 2 : ℝ) ^ (a + 1)) ^ 2 / d = (d / 4) * (1 / 4 : ℝ) ^ a := by
    intro a
    have h4 : (1 / 2 : ℝ) ^ (a + 1) * (1 / 2 : ℝ) ^ (a + 1) = (1 / 4) * (1 / 4 : ℝ) ^ a := by
      rw [← mul_pow, pow_succ]; norm_num; ring
    rw [sq, mul_mul_mul_comm, h4]
    field_simp
  simp_rw [h]
  rw [tsum_mul_left, tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
  norm_num
  ring

/-- `d = 3` is exactly critical: the diagonal of `‖Lg‖²` equals `‖g‖²`. -/
theorem collatz_l2_critical :
    ∑' a : ℕ, (3 * (1 / 2 : ℝ) ^ (a + 1)) ^ 2 / 3 = 1 := by
  rw [collatz_l2_constant 3 (by norm_num)]
  norm_num

/-- Pointwise: the square of a sum of nonnegative terms dominates the diagonal plus one
off-diagonal pair. -/
theorem sq_tsum_ge (u : ℕ → ℝ≥0∞) {i j : ℕ} (hij : i ≠ j) :
    (∑' a, u a ^ 2) + 2 * (u i * u j) ≤ (∑' a, u a) ^ 2 := by
  -- (∑ u)^2 = ∑_a ∑_b u_a u_b
  have hsq : (∑' a, u a) ^ 2 = ∑' a, ∑' b, u a * u b := by
    rw [sq, ← ENNReal.tsum_mul_right]
    congr 1; ext a
    rw [ENNReal.tsum_mul_left]
  rw [hsq]
  -- termwise lower bound
  have hterm : ∀ a, u a ^ 2 + ((if a = i then u i * u j else 0) + (if a = j then u j * u i else 0))
      ≤ ∑' b, u a * u b := by
    intro a
    by_cases hai : a = i
    · subst hai
      have hne : j ≠ a := fun h => hij h.symm
      simp only [if_pos rfl, if_neg hne.symm, add_zero]
      have := ENNReal.sum_le_tsum (f := fun b => u a * u b) ({a, j} : Finset ℕ)
      rw [Finset.sum_pair (Ne.symm hne)] at this
      simpa [sq] using this
    · by_cases haj : a = j
      · subst haj
        simp only [if_neg hai, if_pos rfl, zero_add]
        have := ENNReal.sum_le_tsum (f := fun b => u a * u b) ({a, i} : Finset ℕ)
        rw [Finset.sum_pair hai] at this
        simpa [sq] using this
      · simp only [if_neg hai, if_neg haj, add_zero]
        have := ENNReal.le_tsum (f := fun b => u a * u b) a
        simpa [sq] using this
  calc (∑' a, u a ^ 2) + 2 * (u i * u j)
      = ∑' a, (u a ^ 2 + ((if a = i then u i * u j else 0) + (if a = j then u j * u i else 0))) := by
        rw [ENNReal.tsum_add, ENNReal.tsum_add, tsum_ite_eq, tsum_ite_eq, mul_comm (u j) (u i), two_mul]
    _ ≤ ∑' a, ∑' b, u a * u b := ENNReal.tsum_le_tsum hterm

/-- **Abstract no-L² theorem.**  If `g = ∑' u_a` pointwise, the diagonal energies sum to
`∫ g²` (criticality, `collatz_l2_critical` + change of variables), and two distinct pieces
have positive overlap, then `∫ g² = ∞`. -/
theorem lintegral_sq_eq_top_of_overlap {Ω : Type*} [MeasurableSpace Ω] (m : Measure Ω)
    (g : Ω → ℝ≥0∞) (u : ℕ → Ω → ℝ≥0∞) (hmeas : ∀ a, AEMeasurable (u a) m)
    (hsum : ∀ x, g x = ∑' a, u a x)
    (hdiag : ∑' a, ∫⁻ x, u a x ^ 2 ∂m = ∫⁻ x, g x ^ 2 ∂m)
    {i j : ℕ} (hij : i ≠ j) (hcross : 0 < ∫⁻ x, u i x * u j x ∂m) :
    ∫⁻ x, g x ^ 2 ∂m = ∞ := by
  by_contra hfin
  have hpt : ∀ x, (∑' a, u a x ^ 2) + 2 * (u i x * u j x) ≤ g x ^ 2 := by
    intro x; rw [hsum x]; exact sq_tsum_ge (fun a => u a x) hij
  have hle : (∫⁻ x, g x ^ 2 ∂m) + 2 * ∫⁻ x, u i x * u j x ∂m ≤ ∫⁻ x, g x ^ 2 ∂m := by
    calc (∫⁻ x, g x ^ 2 ∂m) + 2 * ∫⁻ x, u i x * u j x ∂m
        = (∫⁻ x, ∑' a, u a x ^ 2 ∂m) + ∫⁻ x, 2 * (u i x * u j x) ∂m := by
          rw [lintegral_tsum (fun a => (hmeas a).pow_const 2), hdiag,
            lintegral_const_mul' _ _ (by norm_num)]
      _ ≤ ∫⁻ x, ((∑' a, u a x ^ 2) + 2 * (u i x * u j x)) ∂m := le_lintegral_add _ _
      _ ≤ ∫⁻ x, g x ^ 2 ∂m := lintegral_mono hpt
  have h0 : 2 * ∫⁻ x, u i x * u j x ∂m ≤ 0 :=
    (ENNReal.add_le_add_iff_left hfin).1 (hle.trans (le_of_eq (add_zero _).symm))
  have : (0:ℝ≥0∞) < 2 * ∫⁻ x, u i x * u j x ∂m := by
    exact ENNReal.mul_pos (by norm_num) hcross.ne'
  exact absurd h0 (not_le.2 this)

end Ouroboros.Collatz.Measure
