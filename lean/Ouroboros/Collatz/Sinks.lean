import Mathlib
import Ouroboros.Collatz.Feeder

-- Library copy (ARCHITECT, session 20261210-collatz-iii) of council/sessions/20261210-collatz-iii/work/intuitionist_T020_sinks.lean

/-!
# Orbit-minimum (sink) decomposition of `above y`  (INTUITIONIST T020)

A *ladder point* (sink) is `a ∈ above a`: the orbit of `a` never goes below `a`.
Every orbit has a minimum value; if `n ∈ above y` but `n ∉ above Y`, that minimum `a`
satisfies `y ≤ a < Y`, is a ladder point, and `n` first enters `[0, a]` exactly at `a`,
i.e. `n ∈ pruned (a+1) a`.  Hence, for any monotone finitely-subadditive `δ`,
`δ (above y) ≤ ∑_{a ∈ [y,Y), a ladder} δ (pruned (a+1) a) + δ (above Y)`.
-/

namespace Ouroboros.Collatz

open Function

theorem exists_orbit_min (n : ℕ) :
    ∃ j, ∀ k, T^[j] n ≤ T^[k] n := by
  classical
  have hex : ∃ v, ∃ k, T^[k] n = v := ⟨n, 0, rfl⟩
  let v := Nat.find hex
  obtain ⟨j, hj⟩ := Nat.find_spec hex
  refine ⟨j, fun k => ?_⟩
  rw [hj]
  exact Nat.find_min' hex ⟨k, rfl⟩

/-- Orbit-minimum decomposition, pointwise form. -/
theorem above_mem_ladder_pruned {y Y n : ℕ} (hn : n ∈ above y) (hY : n ∉ above Y) :
    ∃ a, y ≤ a ∧ a < Y ∧ a ∈ above a ∧ n ∈ pruned (a + 1) a := by
  classical
  obtain ⟨j0, hmin⟩ := exists_orbit_min n
  set a := T^[j0] n with ha
  have hexa : ∃ j, T^[j] n = a := ⟨j0, rfl⟩
  let j := Nat.find hexa
  have hj : T^[j] n = a := Nat.find_spec hexa
  refine ⟨a, hn j0, ?_, ?_, ?_⟩
  · simp only [above, Set.mem_ofPred_eq, not_forall, not_le] at hY
    obtain ⟨k, hk⟩ := hY
    exact lt_of_le_of_lt (hmin k) hk
  · intro k
    show a ≤ T^[k] a
    rw [← hj, ← iterate_add_apply]
    rw [hj]; exact hmin (k + j)
  · refine ⟨j, hj, Nat.lt_succ_self a, fun i hi => ?_⟩
    have hne : T^[i] n ≠ a := fun h => Nat.find_min hexa hi h
    have hle : a ≤ T^[i] n := hmin i
    omega

/-- Set form. -/
theorem above_subset_sinks (y Y : ℕ) :
    above y ⊆ (⋃ a ∈ {a | y ≤ a ∧ a < Y ∧ a ∈ above a}, pruned (a + 1) a) ∪ above Y := by
  intro n hn
  by_cases hY : n ∈ above Y
  · exact Or.inr hY
  · obtain ⟨a, h1, h2, h3, h4⟩ := above_mem_ladder_pruned hn hY
    exact Or.inl (Set.mem_biUnion ⟨h1, h2, h3⟩ h4)

open Classical in
/-- Density form: for any monotone, finitely subadditive, nonnegative `δ`,
`δ(above y) ≤ ∑_{a ∈ [y,Y) ladder} δ(pruned (a+1) a) + δ(above Y)`. -/
theorem above_le_sum_sinks (δ : Set ℕ → ℝ)
    (hmono : ∀ A B, A ⊆ B → δ A ≤ δ B)
    (hsub : ∀ A B, δ (A ∪ B) ≤ δ A + δ B)
    (hempty : δ ∅ = 0) (y Y : ℕ) :
    δ (above y) ≤
      (∑ a ∈ (Finset.Ico y Y).filter (fun a => a ∈ above a), δ (pruned (a + 1) a))
        + δ (above Y) := by
  classical
  have hfin : ∀ s : Finset ℕ, δ (⋃ a ∈ s, pruned (a + 1) a) ≤ ∑ a ∈ s, δ (pruned (a + 1) a) := by
    intro s
    induction s using Finset.induction_on with
    | empty => simp [hempty]
    | insert b s hb ih =>
      rw [Finset.sum_insert hb, Finset.set_biUnion_insert]
      exact (hsub _ _).trans (by linarith)
  have hsubset : above y ⊆
      (⋃ a ∈ (Finset.Ico y Y).filter (fun a => a ∈ above a), pruned (a + 1) a) ∪ above Y := by
    intro n hn
    rcases above_subset_sinks y Y hn with h | h
    · left
      simp only [Set.mem_iUnion, Set.mem_ofPred_eq] at h
      obtain ⟨a, ⟨h1, h2, h3⟩, h4⟩ := h
      simp only [Set.mem_iUnion, Finset.mem_filter, Finset.mem_Ico]
      exact ⟨a, ⟨⟨h1, h2⟩, h3⟩, h4⟩
    · exact Or.inr h
  calc δ (above y) ≤ δ ((⋃ a ∈ (Finset.Ico y Y).filter (fun a => a ∈ above a),
          pruned (a + 1) a) ∪ above Y) := hmono _ _ hsubset
    _ ≤ _ := (hsub _ _).trans (by linarith [hfin ((Finset.Ico y Y).filter (fun a => a ∈ above a))])

/-- Sink pieces are disjoint: `n` has one orbit minimum. -/
theorem pruned_sinks_disjoint {a a' n : ℕ} (ha : a ∈ above a) (ha' : a' ∈ above a')
    (h : n ∈ pruned (a + 1) a) (h' : n ∈ pruned (a' + 1) a') : a = a' := by
  obtain ⟨j, hj, -, hpre⟩ := h
  obtain ⟨j', hj', -, hpre'⟩ := h'
  -- every orbit value of n is ≥ a: before j by hpre, from j on by ha
  have hall : ∀ {b j : ℕ}, T^[j] n = b → b ∈ above b → (∀ i < j, b + 1 ≤ T^[i] n) →
      ∀ k, b ≤ T^[k] n := by
    intro b j hj hb hpre k
    by_cases hk : k < j
    · have := hpre k hk; omega
    · obtain ⟨t, rfl⟩ := Nat.exists_eq_add_of_le (not_lt.mp hk)
      rw [add_comm, iterate_add_apply, hj]; exact hb t
  have h1 := hall hj ha hpre j'
  have h2 := hall hj' ha' hpre' j
  rw [hj'] at h1; rw [hj] at h2; omega

end Ouroboros.Collatz
