import Mathlib
import Ouroboros.Collatz.Cycles

/-!
# The X*-bound: every rational cycle of type (A, p) has a point of size at most X*(A, p)

CRAFTSMAN, session 20261209-collatz-ii, turn T017 (LINE 3, HD = C-011).

A cycle of the 3x+1 map on ℚ ∩ ℤ₂ (any denominator), read at its odd points in Syracuse form, is a
real sequence with `2^{a_i} z_{i+1} = 3 z_i + 1` and `z_p = z_0`. The path identity
(`Cycles.path_weight`) gives `∏_{i<p} (1 + 1/(3 z_i)) = 2^A / 3^p`, `A = Σ a_i`. Hence:

* `exists_le_xstar_pos` : if every `z_i > 0`, some `i < p` has `2^A/3^p ≤ (1 + 1/(3 z_i))^p`,
  i.e. `z_i ≤ X* := 1 / (3 ((2^A/3^p)^{1/p} - 1))`.
* `exists_le_xstar_neg` : if every `z_i < 0` (and `3 z_i + 1 ≠ 0`), some `i < p` has
  `(1 + 1/(3 z_i))^p ≤ 2^A/3^p`, i.e. `|z_i| ≤ X* := 1 / (3 (1 - (2^A/3^p)^{1/p}))`.

The point: X* depends only on the type `(A, p)` (≈ p / (3 |A ln 2 - p ln 3|)), NOT on the
denominator. HD (min |x| ≤ 17 b) can therefore fail at type (A, p) only for denominators
`b < X*/17` dividing `2^A - 3^p`; this is what makes the computer check of HD for all cycle lengths
`K ≤ 3161` finite (`craftsman_T017_hd_plan.py`, `craftsman_T017_cycfind.c`).
-/

namespace Ouroboros.Collatz

open Finset

/-- A nonempty finite product of nonnegative reals is at most (largest factor)^card. -/
lemma exists_prod_le_pow {p : ℕ} (hp : 1 ≤ p) (g : ℕ → ℝ) (hg : ∀ i ∈ range p, 0 ≤ g i) :
    ∃ i ∈ range p, ∏ j ∈ range p, g j ≤ g i ^ p := by
  have hne : (range p).Nonempty := ⟨0, mem_range.2 (by omega)⟩
  obtain ⟨i, hi, hmax⟩ := exists_max_image (range p) g hne
  refine ⟨i, hi, ?_⟩
  calc ∏ j ∈ range p, g j ≤ ∏ _j ∈ range p, g i :=
        Finset.prod_le_prod₀ hg (fun j hj => hmax j hj)
    _ = g i ^ p := by rw [prod_const, card_range]

/-- A nonempty finite product of nonnegative reals is at least (smallest factor)^card. -/
lemma exists_pow_le_prod {p : ℕ} (hp : 1 ≤ p) (g : ℕ → ℝ) (hg : ∀ i ∈ range p, 0 ≤ g i) :
    ∃ i ∈ range p, g i ^ p ≤ ∏ j ∈ range p, g j := by
  have hne : (range p).Nonempty := ⟨0, mem_range.2 (by omega)⟩
  obtain ⟨i, hi, hmin⟩ := exists_min_image (range p) g hne
  refine ⟨i, hi, ?_⟩
  calc g i ^ p = ∏ _j ∈ range p, g i := by rw [prod_const, card_range]
    _ ≤ ∏ j ∈ range p, g j := Finset.prod_le_prod₀ (fun j _ => hg i hi) (fun j hj => hmin j hj)

/-- The real-valued cycle product: on a real Syracuse cycle,
`∏_{i<p} (1 + 1/(3 z_i)) = 2^A / 3^p`. -/
theorem real_cycle_product (z : ℕ → ℝ) (a : ℕ → ℕ) (hz : ∀ i, z i ≠ 0)
    (hz' : ∀ i, 3 * z i + 1 ≠ 0) (hstep : ∀ i, 2 ^ (a i) * z (i + 1) = 3 * z i + 1)
    (p : ℕ) (hcyc : z p = z 0) :
    ∏ i ∈ range p, (1 + 1 / (3 * z i)) = (2 : ℝ) ^ (expSum a p) / 3 ^ p := by
  have hw := path_weight z a hz hz' hstep p
  simp only [hcyc, div_self (hz 0), one_mul] at hw
  rw [prod_inv_distrib] at hw
  have hA : ∏ i ∈ range p, (3 / 2 ^ (a i) : ℝ) = 3 ^ p / 2 ^ (expSum a p) := by
    rw [prod_div_distrib, prod_const, card_range, prod_pow_eq_pow_sum, expSum]
  rw [hA] at hw
  have hP : ∏ i ∈ range p, (1 + 1 / (3 * z i)) ≠ 0 := by
    rw [prod_ne_zero_iff]; intro i _
    have h1 : (1 + 1 / (3 * z i)) = (3 * z i + 1) / (3 * z i) := by field_simp [hz i]
    rw [h1]; exact div_ne_zero (hz' i) (mul_ne_zero (by norm_num) (hz i))
  rw [show (2 : ℝ) ^ expSum a p / 3 ^ p = (3 ^ p / 2 ^ expSum a p)⁻¹ by rw [inv_div], hw, inv_inv]

/-- **X*-bound, positive cycles.** Some point satisfies `2^A/3^p ≤ (1 + 1/(3 z_i))^p`,
i.e. `z_i ≤ 1/(3((2^A/3^p)^{1/p} - 1))`. -/
theorem exists_le_xstar_pos (z : ℕ → ℝ) (a : ℕ → ℕ) (hpos : ∀ i, 0 < z i)
    (hstep : ∀ i, 2 ^ (a i) * z (i + 1) = 3 * z i + 1) (p : ℕ) (hp : 1 ≤ p)
    (hcyc : z p = z 0) :
    ∃ i ∈ range p, (2 : ℝ) ^ (expSum a p) / 3 ^ p ≤ (1 + 1 / (3 * z i)) ^ p := by
  have hz : ∀ i, z i ≠ 0 := fun i => (hpos i).ne'
  have hz' : ∀ i, 3 * z i + 1 ≠ 0 := fun i => by have := hpos i; positivity
  rw [← real_cycle_product z a hz hz' hstep p hcyc]
  exact exists_prod_le_pow hp _ (fun i _ => by have := hpos i; positivity)

/-- **X*-bound, negative cycles.** If all points are `< -1/3` (true for every negative cycle:
`1 + 1/(3 z_i) > 0` is forced by the product being positive; we assume it), some point satisfies
`(1 + 1/(3 z_i))^p ≤ 2^A/3^p`, i.e. `|z_i| ≤ 1/(3(1 - (2^A/3^p)^{1/p}))`. -/
theorem exists_le_xstar_neg (z : ℕ → ℝ) (a : ℕ → ℕ) (hneg : ∀ i, z i < -1 / 3)
    (hstep : ∀ i, 2 ^ (a i) * z (i + 1) = 3 * z i + 1) (p : ℕ) (hp : 1 ≤ p)
    (hcyc : z p = z 0) :
    ∃ i ∈ range p, (1 + 1 / (3 * z i)) ^ p ≤ (2 : ℝ) ^ (expSum a p) / 3 ^ p := by
  have hz : ∀ i, z i ≠ 0 := fun i => by have := hneg i; intro h; rw [h] at this; norm_num at this
  have hz' : ∀ i, 3 * z i + 1 ≠ 0 := fun i => by have := hneg i; intro h; linarith
  rw [← real_cycle_product z a hz hz' hstep p hcyc]
  refine exists_pow_le_prod hp _ (fun i _ => ?_)
  have h := hneg i
  have h3 : 3 * z i < -1 := by linarith
  have h1 : (1 + 1 / (3 * z i)) = (3 * z i + 1) / (3 * z i) := by field_simp [hz i]
  rw [h1]; exact div_nonneg_of_nonpos (by linarith) (by linarith)

end Ouroboros.Collatz
