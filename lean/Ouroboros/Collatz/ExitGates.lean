import Mathlib
import Ouroboros.Collatz.Gates

-- Library copy (ARCHITECT, session 20261210-collatz-iii) of council/sessions/20261210-collatz-iii/work/craftsman_T019_exitgate.lean

/-!
CRAFTSMAN T019. Exit gates.
`exitGate X` = points `u ∈ [X, 3X/2]` whose whole forward orbit stays `≥ X`.
* `eventually_above_of_infinite` : an infinite orbit is eventually `≥ X`, for every `X`.
* `exit_gate` : if `n < X` and the orbit of `n` is eventually `≥ X`, then `n` lies in the basin of an
  exit gate (its last upcrossing point of `X`).
* `fat_exit_gate` : an infinite orbit through `n < X` passes an exit gate `u` with `B(n) ⊆ B(u)`;
  so a fat divergent orbit puts a fat point on the (sparse) gate set at every scale.
-/

namespace Ouroboros.Collatz
open Function

/-- Exit gates at level `X`. -/
def exitGate (X : ℕ) : Set ℕ := {u | X ≤ u ∧ 2 * u ≤ 3 * X ∧ ∀ j, X ≤ T^[j] u}

/-- An infinite orbit is eventually above every level. -/
theorem eventually_above_of_infinite {n : ℕ} (hinf : (orbit n).Infinite) (X : ℕ) :
    ∃ k0, ∀ k ≥ k0, X ≤ T^[k] n := by
  classical
  by_contra hcon
  push Not at hcon
  -- infinitely many times below X
  have hI : {k | T^[k] n < X}.Infinite := by
    refine Set.infinite_of_not_bddAbove ?_
    rintro ⟨B, hB⟩
    obtain ⟨k, hk, hkX⟩ := hcon (B + 1)
    have := hB hkX; omega
  have hmaps : Set.MapsTo (fun k => T^[k] n) {k | T^[k] n < X} (Set.Iio X) := fun k hk => hk
  obtain ⟨a, ha, b, hb, hab, heq⟩ := hI.exists_ne_map_eq_of_mapsTo hmaps (Set.finite_Iio X)
  -- eventual periodicity: wlog a < b
  have key : ∀ a b : ℕ, a < b → T^[a] n = T^[b] n → (orbit n).Finite := by
    intro a b hab heq
    set p := b - a with hp
    have hper : ∀ i, T^[a + i + p] n = T^[a + i] n := by
      intro i
      have : a + i + p = i + b := by omega
      rw [this, Function.iterate_add_apply, ← heq, ← Function.iterate_add_apply]
      congr 1; omega
    have hred : ∀ k, ∃ k' < b, T^[k] n = T^[k'] n := by
      intro k
      induction k using Nat.strong_induction_on with
      | _ k ih =>
        by_cases hk : k < b
        · exact ⟨k, hk, rfl⟩
        · obtain ⟨k', hk', hkk⟩ := ih (k - p) (by omega)
          refine ⟨k', hk', ?_⟩
          rw [← hkk]
          have := hper (k - p - a)
          have e1 : a + (k - p - a) + p = k := by omega
          have e2 : a + (k - p - a) = k - p := by omega
          rw [e1, e2] at this; exact this
    have : orbit n ⊆ (fun k => T^[k] n) '' Set.Iio b := by
      rintro _ ⟨k, rfl⟩
      obtain ⟨k', hk', h⟩ := hred k
      exact ⟨k', hk', h.symm⟩
    exact ((Set.finite_Iio b).image _).subset this
  rcases lt_or_gt_of_ne hab with h | h
  · exact hinf (key a b h heq)
  · exact hinf (key b a h heq.symm)

/-- **Exit gate.** If `n < X` and the orbit of `n` is eventually `≥ X`, then `n` lies in the
basin of an exit gate at level `X` (the last upcrossing point). -/
theorem exit_gate {n X : ℕ} (hn : n < X) (hev : ∃ k0, ∀ k ≥ k0, X ≤ T^[k] n) :
    ∃ u ∈ exitGate X, n ∈ basin u := by
  classical
  let k0 := Nat.find hev
  have hk0 : ∀ k ≥ k0, X ≤ T^[k] n := Nat.find_spec hev
  have hk0ne : k0 ≠ 0 := by
    intro h; have := hk0 0 (by omega); simp at this; omega
  obtain ⟨j, hj⟩ : ∃ j, k0 = j + 1 := ⟨k0 - 1, by omega⟩
  have hjlt : T^[j] n < X := by
    by_contra hge
    push Not at hge
    have hmin := Nat.find_min hev (show j < k0 by omega)
    apply hmin
    intro k hk
    rcases Nat.eq_or_lt_of_le hk with h | h
    · rw [← h]; exact hge
    · exact hk0 k (by omega)
  refine ⟨T^[k0] n, ⟨hk0 k0 le_rfl, ?_, ?_⟩, ⟨k0, rfl⟩⟩
  · have hT : T^[k0] n = T (T^[j] n) := by rw [hj, Function.iterate_succ_apply']
    rw [hT]
    rcases Nat.mod_two_eq_zero_or_one (T^[j] n) with h | h
    · rw [T_even h]; omega
    · rw [T_odd h]; omega
  · intro i
    rw [← Function.iterate_add_apply]
    exact hk0 _ (by omega)

/-- The divergent part below `X` is covered by the basins of the exit gates at level `X`. -/
theorem divergent_subset_gates (X : ℕ) :
    {n | n < X ∧ (orbit n).Infinite} ⊆ ⋃ u ∈ exitGate X, basin u := by
  rintro n ⟨hn, hinf⟩
  obtain ⟨u, hu, hnu⟩ := exit_gate hn (eventually_above_of_infinite hinf X)
  exact Set.mem_biUnion hu hnu

/-- **Fat exit gate.** An infinite orbit through `n < X` passes an exit gate `u` at level `X`
with `B(n) ⊆ B(u)`. -/
theorem fat_exit_gate {n X : ℕ} (hinf : (orbit n).Infinite) (hn : n < X) :
    ∃ u ∈ exitGate X, basin n ⊆ basin u := by
  classical
  obtain ⟨k0, hk0⟩ := eventually_above_of_infinite hinf X
  have hev : ∃ k0, ∀ k ≥ k0, X ≤ T^[k] n := ⟨k0, hk0⟩
  obtain ⟨u, hu, k, hk⟩ := exit_gate hn hev
  refine ⟨u, hu, ?_⟩
  rw [← hk]; exact basin_subset_iterate n k

end Ouroboros.Collatz
