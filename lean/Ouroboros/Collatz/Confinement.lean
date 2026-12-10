import Mathlib
import Ouroboros.Collatz.Feeder

-- Library copy (ARCHITECT, session 20261210-collatz-iii) of council/sessions/20261210-collatz-iii/work/architect_T024_confinement.lean

/-!
# Confinement of fat points (HERETIC T022 §3, formalized by ARCHITECT)

If a density `δ` satisfies a Theorem-M type bound (`δ(B z) < η` whenever every member of the
backward tree `B z` exceeds `M`), then every `η`-fat point `z` lies on the forward orbit of some
`m ≤ M`.  With the rated Theorem M (`logRate K c M → 0`) this holds for every `η > 0` with an
explicit `M(η)`: the `η`-fat points lie on finitely many forward orbits.
This is pure logic over `basin`/`orbit`; all analytic content sits in the hypothesis.
-/

namespace Ouroboros.Collatz

open Filter

/-- A fat tree has a small member, and the root lies on that member's forward orbit. -/
theorem fat_mem_orbit_small (δ : Set ℕ → ℝ) (M : ℕ) (η : ℝ)
    (hM : ∀ z, (∀ n ∈ basin z, M < n) → δ (basin z) < η)
    {z : ℕ} (hz : η ≤ δ (basin z)) : ∃ m ≤ M, z ∈ orbit m := by
  by_contra h
  push Not at h
  have hall : ∀ n ∈ basin z, M < n := by
    intro n hn
    by_contra hle
    push Not at hle
    obtain ⟨k, hk⟩ := hn
    exact h n hle ⟨k, hk⟩
  exact absurd hz (not_le.mpr (hM z hall))

/-- **Confinement.** The `η`-fat points lie on the forward orbits of `0, 1, …, M`. -/
theorem confinement (δ : Set ℕ → ℝ) (M : ℕ) (η : ℝ)
    (hM : ∀ z, (∀ n ∈ basin z, M < n) → δ (basin z) < η) :
    {z | η ≤ δ (basin z)} ⊆ ⋃ m ∈ Finset.range (M + 1), orbit m := by
  intro z hz
  obtain ⟨m, hm, hzm⟩ := fat_mem_orbit_small δ M η hM hz
  exact Set.mem_biUnion (Finset.mem_coe.mpr (Finset.mem_range.mpr (Nat.lt_succ_of_le hm))) hzm

/-- **Confinement with the rated Theorem M.** If `δ(B z) ≤ logRate K c M` whenever all members of
`B z` exceed `M` (the session's rated Theorem M, `c > 0`), then for every `η > 0` there is `M`
such that all `η`-fat points lie on the forward orbits of `0, …, M`. -/
theorem confinement_rate (δ : Set ℕ → ℝ) (K : ℝ) {c : ℝ} (hc : 0 < c)
    (hfeed : ∀ M z, (∀ n ∈ basin z, M < n) → δ (basin z) ≤ logRate K c M)
    {η : ℝ} (hη : 0 < η) :
    ∃ M : ℕ, {z | η ≤ δ (basin z)} ⊆ ⋃ m ∈ Finset.range (M + 1), orbit m := by
  have hev : ∀ᶠ M in atTop, logRate K c M < η :=
    (logRate_tendsto K hc).eventually (gt_mem_nhds hη)
  obtain ⟨M, hM⟩ := hev.exists
  exact ⟨M, confinement δ M η (fun z hz => lt_of_le_of_lt (hfeed M z hz) hM)⟩

end Ouroboros.Collatz
