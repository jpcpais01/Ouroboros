import Mathlib
import Ouroboros.Collatz.Basins

/-!
# The single-scale race

Session 20261209-collatz-ii, ARCHITECT (T025).

`above y = {N | ∀ k, y ≤ T^[k] N}`: the starting points whose orbit never goes below `y`
(the set whose density Tao-type "almost all orbits get low" theorems bound from above).

* `basin_T_subset_above` : if `y` is the least positive integer that never reaches `1`, then
  `y` is odd, `y ≥ 3`, and the whole backward tree of `T y` never goes below `y`.
* `race` : if all `1 ≤ n < V` reach `1`, and for every odd `y ≥ V`
  `upperDensity (above y) < lowerDensity (basin (T y))`, then every `n ≥ 1` reaches `1`
  (no nontrivial cycle AND no divergent orbit).
* `race_gen` (SKEPTIC T029) : the same for any pair `δlo ≤ δhi` with `δhi` monotone,
  e.g. lower/upper logarithmic density (the form that matches Tao's theorem).
* `race_iff_of_P` : given Mazur's (P) (positive lower density of the tree of every `a`
  with `3 ∤ a`), the Collatz conjecture is EQUIVALENT to that family of inequalities.

So the whole conjecture is one comparison of two density-level quantities at the same
scale `y`: an upper bound for "orbits that stay above `y`" (Tao's side) against a lower
bound for one tree at `T y ≡ 2 (mod 3)` (Mazur's side).
-/

namespace Ouroboros.Collatz

open Filter

/-- Starting points whose orbit never goes below `y`. -/
def above (y : ℕ) : Set ℕ := {N | ∀ k, y ≤ T^[k] N}

/-- Once an orbit hits `1` it stays in `{1,2}`. -/
lemma iterate_one_or_two {m s : ℕ} (hs : T^[s] m = 1) :
    ∀ b, T^[s + b] m = 1 ∨ T^[s + b] m = 2 := by
  intro b
  induction b with
  | zero => left; simpa using hs
  | succ b ih =>
    rw [← add_assoc, Function.iterate_succ_apply']
    rcases ih with h | h <;> rw [h] <;> decide

/-- If an orbit hits `1` at time `s`, it hits `1` again at some time `≥ j`, for any `j`. -/
lemma hits_one_late {m s : ℕ} (hs : T^[s] m = 1) (j : ℕ) : ∃ b, j ≤ b ∧ T^[b] m = 1 := by
  rcases iterate_one_or_two hs j with h | h
  · exact ⟨s + j, by omega, h⟩
  · refine ⟨s + (j + 1), by omega, ?_⟩
    rw [← add_assoc, Function.iterate_succ_apply', h]; decide

/-- The structural core. Let `y` be the least positive integer whose orbit never hits `1`.
Then `y ≥ 3`, `y` is odd, and every element of the tree of `T y` stays `≥ y` forever. -/
theorem basin_T_subset_above {y : ℕ} (hy1 : 1 ≤ y) (hyb : ∀ k, T^[k] y ≠ 1)
    (hmin : ∀ m, 1 ≤ m → (∀ k, T^[k] m ≠ 1) → y ≤ m) :
    3 ≤ y ∧ y % 2 = 1 ∧ basin (T y) ⊆ above y := by
  have hy_ne1 : y ≠ 1 := fun h => hyb 0 (by simpa using h)
  have hy_ne2 : y ≠ 2 := fun h => hyb 1 (by simp [h, T_two])
  -- y is odd: otherwise T y = y/2 < y is a smaller bad point
  have hodd : y % 2 = 1 := by
    rcases Nat.mod_two_eq_zero_or_one y with h | h
    · exfalso
      have hTy : T y = y / 2 := T_even h
      have hpos : 1 ≤ T y := T_pos hy1
      have hbad : ∀ k, T^[k] (T y) ≠ 1 := fun k hk =>
        hyb (k + 1) (by rw [Function.iterate_succ_apply]; exact hk)
      have := hmin (T y) hpos hbad
      omega
    · exact h
  refine ⟨by omega, hodd, ?_⟩
  rintro m ⟨j, hj⟩
  have hTy1 : 1 ≤ T y := T_pos hy1
  -- m ≥ 1, since the orbit of 0 is constant 0
  have hm1 : 1 ≤ m := by
    rcases Nat.eq_zero_or_pos m with h | h
    · exfalso
      subst h
      have h0 : ∀ i, T^[i] 0 = 0 := by
        intro i; induction i with
        | zero => rfl
        | succ i ih => rw [Function.iterate_succ_apply', ih]; decide
      rw [h0] at hj; omega
    · exact h
  intro k
  apply hmin _ (iterate_pos hm1 k)
  intro i hi
  rw [← Function.iterate_add_apply] at hi
  obtain ⟨b, hjb, hb⟩ := hits_one_late hi j
  obtain ⟨c, rfl⟩ : ∃ c, b = c + j := ⟨b - j, by omega⟩
  rw [Function.iterate_add_apply, hj, ← Function.iterate_succ_apply] at hb
  exact hyb _ hb

lemma upperDensity_empty : upperDensity (∅ : Set ℕ) = 0 := by
  have : cnt (∅ : Set ℕ) = fun _ => 0 := by
    funext N; simp [cnt]
  simp [upperDensity, this]

/-- **The single-scale race.** -/
theorem race (V : ℕ) (hV : ∀ n, 1 ≤ n → n < V → ∃ k, T^[k] n = 1)
    (hrace : ∀ y, V ≤ y → 3 ≤ y → y % 2 = 1 →
      upperDensity (above y) < lowerDensity (basin (T y))) :
    ∀ n, 1 ≤ n → ∃ k, T^[k] n = 1 := by
  classical
  by_contra hcon
  push Not at hcon
  have hex : ∃ n, 1 ≤ n ∧ ∀ k, T^[k] n ≠ 1 := hcon
  set y := Nat.find hex with hydef
  obtain ⟨hy1, hyb⟩ : 1 ≤ y ∧ ∀ k, T^[k] y ≠ 1 := Nat.find_spec hex
  have hmin : ∀ m, 1 ≤ m → (∀ k, T^[k] m ≠ 1) → y ≤ m :=
    fun m h1 h2 => Nat.find_min' hex ⟨h1, h2⟩
  obtain ⟨hy3, hodd, hsub⟩ := basin_T_subset_above hy1 hyb hmin
  have hVy : V ≤ y := by
    by_contra h
    obtain ⟨k, hk⟩ := hV y hy1 (by omega)
    exact hyb k hk
  have h1 := hrace y hVy hy3 hodd
  have h2 := lower_le_upper (basin (T y))
  have h3 := upperDensity_mono hsub
  linarith

/-- With Mazur's (P), the conjecture is equivalent to the race at every odd `y ≥ 3`. -/
theorem race_iff_of_P
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a)) :
    (∀ n, 1 ≤ n → ∃ k, T^[k] n = 1) ↔
      ∀ y, 3 ≤ y → y % 2 = 1 → upperDensity (above y) < lowerDensity (basin (T y)) := by
  constructor
  · intro hC y hy3 hodd
    have hempty : above y = ∅ := by
      ext N
      simp only [above, Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false, not_forall,
        not_le]
      rcases Nat.eq_zero_or_pos N with h | h
      · refine ⟨0, ?_⟩; subst h; simp; omega
      · obtain ⟨k, hk⟩ := hC N h
        exact ⟨k, by omega⟩
    rw [hempty, upperDensity_empty]
    apply hP _ (T_pos (by omega))
    rw [T_odd hodd]
    omega
  · intro h
    exact race 0 (fun n _ hn => absurd hn (Nat.not_lt_zero _))
      (fun y _ hy3 hodd => h y hy3 hodd)

/-- SKEPTIC T029: the race for ANY pair `δlo ≤ δhi` with `δhi` monotone. Use it with lower and
upper LOGARITHMIC density, which is what Tao 2019 controls (Tao's theorem is a log-density
statement; it does not reach the natural-density `race`). Mazur's (P) passes to the lower log
density, since it dominates the lower natural density. -/
theorem race_gen (δlo δhi : Set ℕ → ℝ) (hle : ∀ S, δlo S ≤ δhi S) (hmono : Monotone δhi)
    (V : ℕ) (hV : ∀ n, 1 ≤ n → n < V → ∃ k, T^[k] n = 1)
    (hrace : ∀ y, V ≤ y → 3 ≤ y → y % 2 = 1 → δhi (above y) < δlo (basin (T y))) :
    ∀ n, 1 ≤ n → ∃ k, T^[k] n = 1 := by
  classical
  by_contra hcon
  push_neg at hcon
  have hex : ∃ n, 1 ≤ n ∧ ∀ k, T^[k] n ≠ 1 := hcon
  obtain ⟨hy1, hyb⟩ := Nat.find_spec hex
  have hmin : ∀ m, 1 ≤ m → (∀ k, T^[k] m ≠ 1) → Nat.find hex ≤ m :=
    fun m h1 h2 => Nat.find_min' hex ⟨h1, h2⟩
  obtain ⟨hy3, hodd, hsub⟩ := basin_T_subset_above hy1 hyb hmin
  have hVy : V ≤ Nat.find hex := by
    by_contra h
    obtain ⟨k, hk⟩ := hV _ hy1 (by omega)
    exact hyb k hk
  have h1 := hrace _ hVy hy3 hodd
  have h2 := hle (basin (T (Nat.find hex)))
  have h3 := hmono hsub
  linarith

end Ouroboros.Collatz
