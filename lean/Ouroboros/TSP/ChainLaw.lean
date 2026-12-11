import Mathlib

/-!
# The Chain Law (HERETIC T014): the counting step

Session 20261211-tsp.  Setting of the informal statement: `G` 4-regular 4-edge-connected containing a doubled path
`w_0 = w_1 = ⋯ = w_L` with end edges `e₁,e₂` at `w_0` and `e₃,e₄` at `w_L`; `R` a random valid removal (even,
`G - R` connected).  The *state classification* (proven on paper in T014, audited T018, NOT formalized here) says:
every valid `R` is in exactly one of the states `X`, `Z_1, …, Z_L`, `Z_0`, and

* each of the `L + 2` "slots" (the `L` digons and the two end pairs) consists of two edges `a k`, `b k`;
* an edge of slot `k` can be in `R` only in state `X` or in the slot's own state `Z k`
  (for the end pairs `Z k` is the sub-state "`R ⊇ {e₁,e₂}`", resp. "`R ⊇ {e₃,e₄}`", of `Z_0`);
* in state `X` exactly one of `a k`, `b k` is in `R`;
* the states `Z k` are pairwise disjoint and disjoint from `X`.

These four facts are the hypotheses `hA hB hX hXZ hZZ` below (with `A k ω` = "`a k ∈ R(ω)`", `B k ω` = "`b k ∈ R(ω)`").
What Lean proves is the probabilistic counting: from marginals `≥ q` on all `2(L+2)` edges,
`Pr[X] ≥ 2q - 2(1-2q)/L`.
-/

open Finset

namespace Ouroboros.TSP

variable {Ω ι : Type*} [Fintype Ω] [Fintype ι]

/-- One slot: `Pr[a ∈ R] + Pr[b ∈ R] ≤ Pr[X] + 2 Pr[Z]`. -/
theorem chain_slot (p : Ω → ℝ) (hp : ∀ ω, 0 ≤ p ω)
    (X Z A B : Ω → Prop) [DecidablePred X] [DecidablePred Z] [DecidablePred A] [DecidablePred B]
    (hA : ∀ ω, A ω → X ω ∨ Z ω) (hB : ∀ ω, B ω → X ω ∨ Z ω)
    (hX : ∀ ω, X ω → ¬ (A ω ∧ B ω)) :
    ∑ ω with A ω, p ω + ∑ ω with B ω, p ω ≤ ∑ ω with X ω, p ω + 2 * ∑ ω with Z ω, p ω := by
  simp only [Finset.sum_filter, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun ω _ => ?_
  have h := hp ω
  have hA' := hA ω
  have hB' := hB ω
  have hX' := hX ω
  by_cases a : A ω <;> by_cases b : B ω <;> by_cases x : X ω <;> by_cases z : Z ω <;>
    simp only [a, b, x, z, ↓reduceIte] <;> first | linarith | (exfalso; tauto)

/-- **Chain Law, general counting form.** `N = |ι|` slots; if every slot edge has marginal `≥ q`, then
`N · (q - Pr[X]/2) ≤ 1 - Pr[X]`. -/
theorem chain_law_card (p : Ω → ℝ) (hp : ∀ ω, 0 ≤ p ω) (hp1 : ∑ ω, p ω = 1)
    (X : Ω → Prop) (Z A B : ι → Ω → Prop)
    [DecidablePred X] [∀ k, DecidablePred (Z k)] [∀ k, DecidablePred (A k)] [∀ k, DecidablePred (B k)]
    (hA : ∀ k ω, A k ω → X ω ∨ Z k ω) (hB : ∀ k ω, B k ω → X ω ∨ Z k ω)
    (hX : ∀ k ω, X ω → ¬ (A k ω ∧ B k ω))
    (hXZ : ∀ k ω, Z k ω → ¬ X ω)
    (hZZ : ∀ k k' ω, Z k ω → Z k' ω → k = k')
    (q : ℝ) (hqA : ∀ k, q ≤ ∑ ω with A k ω, p ω) (hqB : ∀ k, q ≤ ∑ ω with B k ω, p ω) :
    (Fintype.card ι : ℝ) * (q - (∑ ω with X ω, p ω) / 2) ≤ 1 - ∑ ω with X ω, p ω := by
  classical
  have hslot : ∀ k, q - (∑ ω with X ω, p ω) / 2 ≤ ∑ ω with Z k ω, p ω := by
    intro k
    have := chain_slot p hp X (Z k) (A k) (B k) (hA k) (hB k) (hX k)
    linarith [hqA k, hqB k]
  have hsum : (Fintype.card ι : ℝ) * (q - (∑ ω with X ω, p ω) / 2) ≤ ∑ k, ∑ ω with Z k ω, p ω := by
    have := Finset.sum_le_sum (s := (Finset.univ : Finset ι)) fun k _ => hslot k
    rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at this
    exact this
  have hZ : ∑ k, ∑ ω with Z k ω, p ω ≤ ∑ ω, (if X ω then 0 else p ω) := by
    simp only [Finset.sum_filter]
    rw [Finset.sum_comm]
    refine Finset.sum_le_sum fun ω _ => ?_
    by_cases hx : X ω
    · have : ∀ k, ¬ Z k ω := fun k hz => hXZ k ω hz hx
      simp [hx, this]
    · simp only [hx, ↓reduceIte]
      by_cases hex : ∃ k, Z k ω
      · obtain ⟨k0, hk0⟩ := hex
        rw [Finset.sum_eq_single k0]
        · simp [hk0]
        · intro k _ hk
          have : ¬ Z k ω := fun hz => hk (hZZ k k0 ω hz hk0)
          simp [this]
        · intro h; exact absurd (Finset.mem_univ k0) h
      · push Not at hex
        simp [hex, hp ω]
  have hnotX : ∑ ω, (if X ω then 0 else p ω) = 1 - ∑ ω with X ω, p ω := by
    rw [Finset.sum_filter, ← hp1, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun ω _ => ?_
    by_cases hx : X ω <;> simp [hx]
  linarith

/-- **Chain Law (T014).** A chain of `L ≥ 1` doubled edges with its two end pairs gives `L + 2` slots; if every
chain copy and every end edge is removed with probability `≥ q`, then `Pr[X] ≥ 2q - 2(1-2q)/L`. -/
theorem chain_law (L : ℕ) (hL : 0 < L) (p : Ω → ℝ) (hp : ∀ ω, 0 ≤ p ω) (hp1 : ∑ ω, p ω = 1)
    (X : Ω → Prop) (Z A B : Fin (L + 2) → Ω → Prop)
    [DecidablePred X] [∀ k, DecidablePred (Z k)] [∀ k, DecidablePred (A k)] [∀ k, DecidablePred (B k)]
    (hA : ∀ k ω, A k ω → X ω ∨ Z k ω) (hB : ∀ k ω, B k ω → X ω ∨ Z k ω)
    (hX : ∀ k ω, X ω → ¬ (A k ω ∧ B k ω))
    (hXZ : ∀ k ω, Z k ω → ¬ X ω)
    (hZZ : ∀ k k' ω, Z k ω → Z k' ω → k = k')
    (q : ℝ) (hqA : ∀ k, q ≤ ∑ ω with A k ω, p ω) (hqB : ∀ k, q ≤ ∑ ω with B k ω, p ω) :
    2 * q - 2 * (1 - 2 * q) / L ≤ ∑ ω with X ω, p ω := by
  have h := chain_law_card p hp hp1 X Z A B hA hB hX hXZ hZZ q hqA hqB
  rw [Fintype.card_fin] at h
  push_cast at h
  have hL' : (0 : ℝ) < L := by exact_mod_cast hL
  rw [sub_le_iff_le_add, ← sub_le_iff_le_add', le_div_iff₀ hL']
  nlinarith [h]

end Ouroboros.TSP
