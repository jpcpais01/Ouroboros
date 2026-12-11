import Mathlib

/-!
# Crossing form: the accounting lemma, with the LP in the statement

**What this file is (label fixed after the SKEPTIC's audit T029):** the *accounting lemma* of the crossing form
(double counting plus weak duality).  It is NOT "the crossing-form proposition in Lean": `y ≥ 0` is required on
every charged cut, singletons included, so for metric costs the paper proof needs in addition the parsimonious
property (Goemans–Bertsimas) and complementary slackness; and `C` must be instantiated as the set of charged cuts.

Session 20261211-tsp (ARCHITECT T009, restated after the SKEPTIC's audit T013).

Objects.  `E` = edges; `C` = an index set of cuts; `δ S e` = "edge `e` crosses cut `S`"; `x : E → ℝ` a fractional
point; `c : E → ℝ` costs; `y : C → ℝ` dual weights; a "tour" is any multiplicity vector `F : E → ℕ` (connectivity
and parity are NOT used: the statements hold for arbitrary multisets of edges).

* `cost_le_crossing` : `c(F) ≤ ∑_S y_S |F ∩ δ(S)|` when `c_e ≤ ∑_{S ∋ e} y_S` **on the edges `F` uses**
  (an inequality, only on used edges: this is the Skeptic's correction to the T009 file).
* `two_mul_dual_le_lp` : weak duality, `2 ∑_S y_S ≤ c·x`, when `x ≥ 0`, `y ≥ 0`, `x(δ(S)) ≥ 2` on charged cuts and
  `∑_{S ∋ e} y_S ≤ c_e` on the support of `x`.
* `crossing_bound_lp` : if a law `p` on tours crosses every charged cut at most `2ρ` times in expectation, its
  expected cost is at most `ρ · c·x`.
* `crossing_exists_lp` : hence some tour in the support of the law costs at most `ρ · c·x`.

What stands in for graph theory and LP theory: `δ` is an arbitrary relation; that `x` is a subtour point enters only
through `hcut`; complementary slackness (`c_e = ∑ y_S` on `supp x`, and `x(δ(S)) = 2` when `y_S > 0`) is what makes
the hypotheses `hdual`, `hup`, `hcross` simultaneously satisfiable with `ρ` close to 1, and is not needed for the
implication itself.
-/

open Finset

namespace Ouroboros.TSP

variable {E C Ω : Type*} [Fintype E] [Fintype C] [Fintype Ω]

/-- `c(F) ≤ ∑_S y_S · |F ∩ δ(S)|`, given `c_e ≤ ∑_{S ∋ e} y_S` on the edges used by `F`. -/
theorem cost_le_crossing (δ : C → E → Prop) [∀ S e, Decidable (δ S e)]
    (y : C → ℝ) (c : E → ℝ) (F : E → ℕ)
    (hc : ∀ e, F e ≠ 0 → c e ≤ ∑ S, if δ S e then y S else 0) :
    ∑ e, (F e : ℝ) * c e ≤ ∑ S, y S * ∑ e, (if δ S e then (F e : ℝ) else 0) := by
  have h : ∑ S, y S * ∑ e, (if δ S e then (F e : ℝ) else 0)
      = ∑ e, (F e : ℝ) * ∑ S, (if δ S e then y S else 0) := by
    simp_rw [Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun e _ => Finset.sum_congr rfl fun S _ => ?_
    split_ifs <;> ring
  rw [h]
  refine Finset.sum_le_sum fun e _ => ?_
  by_cases hF : F e = 0
  · simp [hF]
  · exact mul_le_mul_of_nonneg_left (hc e hF) (Nat.cast_nonneg _)

/-- Weak duality for the cut-covering LP: `2 ∑_S y_S ≤ c·x`. -/
theorem two_mul_dual_le_lp (δ : C → E → Prop) [∀ S e, Decidable (δ S e)]
    (x c : E → ℝ) (y : C → ℝ)
    (hx : ∀ e, 0 ≤ x e) (hy : ∀ S, 0 ≤ y S)
    (hcut : ∀ S, y S ≠ 0 → 2 ≤ ∑ e, if δ S e then x e else 0)
    (hdual : ∀ e, x e ≠ 0 → (∑ S, if δ S e then y S else 0) ≤ c e) :
    2 * ∑ S, y S ≤ ∑ e, x e * c e := by
  calc 2 * ∑ S, y S = ∑ S, y S * 2 := by rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun S _ => by ring
    _ ≤ ∑ S, y S * ∑ e, (if δ S e then x e else 0) := by
        refine Finset.sum_le_sum fun S _ => ?_
        by_cases hS : y S = 0
        · simp [hS]
        · exact mul_le_mul_of_nonneg_left (hcut S hS) (hy S)
    _ = ∑ e, x e * ∑ S, (if δ S e then y S else 0) := by
        simp_rw [Finset.mul_sum]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun e _ => Finset.sum_congr rfl fun S _ => ?_
        split_ifs <;> ring
    _ ≤ ∑ e, x e * c e := by
        refine Finset.sum_le_sum fun e _ => ?_
        by_cases he : x e = 0
        · simp [he]
        · exact mul_le_mul_of_nonneg_left (hdual e he) (hx e)

/-- **Crossing bound, LP form.** If the law `p` on tours `F ω` crosses every charged cut at most `2ρ` times in
expectation, then its expected cost is at most `ρ · c·x`. -/
theorem crossing_bound_lp (δ : C → E → Prop) [∀ S e, Decidable (δ S e)]
    (x c : E → ℝ) (y : C → ℝ)
    (hx : ∀ e, 0 ≤ x e) (hy : ∀ S, 0 ≤ y S)
    (hcut : ∀ S, y S ≠ 0 → 2 ≤ ∑ e, if δ S e then x e else 0)
    (hdual : ∀ e, x e ≠ 0 → (∑ S, if δ S e then y S else 0) ≤ c e)
    (p : Ω → ℝ) (hp : ∀ ω, 0 ≤ p ω) (F : Ω → E → ℕ)
    (hup : ∀ ω e, p ω ≠ 0 → F ω e ≠ 0 → c e ≤ ∑ S, if δ S e then y S else 0)
    (ρ : ℝ) (hρ : 0 ≤ ρ)
    (hcross : ∀ S, ∑ ω, p ω * ∑ e, (if δ S e then (F ω e : ℝ) else 0) ≤ 2 * ρ) :
    ∑ ω, p ω * ∑ e, (F ω e : ℝ) * c e ≤ ρ * ∑ e, x e * c e := by
  calc ∑ ω, p ω * ∑ e, (F ω e : ℝ) * c e
      ≤ ∑ ω, p ω * ∑ S, y S * ∑ e, (if δ S e then (F ω e : ℝ) else 0) := by
        refine Finset.sum_le_sum fun ω _ => ?_
        by_cases hω : p ω = 0
        · simp [hω]
        · exact mul_le_mul_of_nonneg_left (cost_le_crossing δ y c (F ω) fun e he => hup ω e hω he) (hp ω)
    _ = ∑ S, y S * ∑ ω, p ω * ∑ e, (if δ S e then (F ω e : ℝ) else 0) := by
        simp only [Finset.mul_sum]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun S _ => Finset.sum_congr rfl fun ω _ =>
          Finset.sum_congr rfl fun e _ => ?_
        ring
    _ ≤ ∑ S, y S * (2 * ρ) := Finset.sum_le_sum fun S _ => mul_le_mul_of_nonneg_left (hcross S) (hy S)
    _ = ρ * (2 * ∑ S, y S) := by rw [← Finset.sum_mul]; ring
    _ ≤ ρ * ∑ e, x e * c e := mul_le_mul_of_nonneg_left (two_mul_dual_le_lp δ x c y hx hy hcut hdual) hρ

/-- **Crossing form, existence.** Under the hypotheses of `crossing_bound_lp`, for a probability law `p`, some tour
of positive probability costs at most `ρ · c·x`. -/
theorem crossing_exists_lp (δ : C → E → Prop) [∀ S e, Decidable (δ S e)]
    (x c : E → ℝ) (y : C → ℝ)
    (hx : ∀ e, 0 ≤ x e) (hy : ∀ S, 0 ≤ y S)
    (hcut : ∀ S, y S ≠ 0 → 2 ≤ ∑ e, if δ S e then x e else 0)
    (hdual : ∀ e, x e ≠ 0 → (∑ S, if δ S e then y S else 0) ≤ c e)
    (p : Ω → ℝ) (hp : ∀ ω, 0 ≤ p ω) (hp1 : ∑ ω, p ω = 1) (F : Ω → E → ℕ)
    (hup : ∀ ω e, p ω ≠ 0 → F ω e ≠ 0 → c e ≤ ∑ S, if δ S e then y S else 0)
    (ρ : ℝ) (hρ : 0 ≤ ρ)
    (hcross : ∀ S, ∑ ω, p ω * ∑ e, (if δ S e then (F ω e : ℝ) else 0) ≤ 2 * ρ) :
    ∃ ω, p ω ≠ 0 ∧ ∑ e, (F ω e : ℝ) * c e ≤ ρ * ∑ e, x e * c e := by
  by_contra h
  push Not at h
  have hb := crossing_bound_lp δ x c y hx hy hcut hdual p hp F hup ρ hρ hcross
  have hlt : ∑ ω, p ω * (ρ * ∑ e, x e * c e) < ∑ ω, p ω * ∑ e, (F ω e : ℝ) * c e := by
    obtain ⟨ω0, -, hω0⟩ : ∃ ω ∈ (Finset.univ : Finset Ω), p ω ≠ 0 := by
      by_contra hne
      push Not at hne
      have : ∑ ω, p ω = 0 := Finset.sum_eq_zero fun ω hω => hne ω hω
      linarith
    apply Finset.sum_lt_sum
    · intro ω _
      by_cases hω : p ω = 0
      · simp [hω]
      · exact mul_le_mul_of_nonneg_left (h ω hω).le (hp ω)
    · exact ⟨ω0, Finset.mem_univ _,
        mul_lt_mul_of_pos_left (h ω0 hω0) (lt_of_le_of_ne (hp ω0) (Ne.symm hω0))⟩
  rw [← Finset.sum_mul, hp1, one_mul] at hlt
  linarith

end Ouroboros.TSP
