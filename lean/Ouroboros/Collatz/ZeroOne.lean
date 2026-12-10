import Mathlib

-- Library copy (ARCHITECT, session 20261210-collatz-iii) of council/sessions/20261210-collatz-iii/work/visionary_T016_zeroone.lean

/-!
# Prop Z (VISIONARY T016): an invariant set of intermediate density blocks pair coalescence.

For ANY self-map `f : ℕ → ℕ` (so for 3x+1, 3x-1, 3x+5 alike) and any totally invariant set
`S` (`n ∈ S ↔ f n ∈ S`):
* `orbits_disjoint_of_invariant` : a point of `S` and a point outside `S` never meet
  (`f^[i] a ≠ f^[j] b` for all `i j`);
* `meet_card_le` : among the `X²` pairs in `[0,X)²`, the number of pairs whose orbits meet is
  at most `X² - 2·s·(X-s)`, where `s = #(S ∩ [0,X))`.
So "almost all pairs coalesce" forces every totally invariant set to have density 0 or 1.
-/

namespace Ouroboros.Collatz.ZeroOne

theorem iterate_mem_iff (f : ℕ → ℕ) (S : Set ℕ) (hS : ∀ n, n ∈ S ↔ f n ∈ S) :
    ∀ i n, f^[i] n ∈ S ↔ n ∈ S := by
  intro i
  induction i with
  | zero => intro n; simp
  | succ i ih => intro n; rw [Function.iterate_succ_apply, ih, ← hS]

theorem orbits_disjoint_of_invariant (f : ℕ → ℕ) (S : Set ℕ) (hS : ∀ n, n ∈ S ↔ f n ∈ S)
    {a b : ℕ} (ha : a ∈ S) (hb : b ∉ S) : ∀ i j, f^[i] a ≠ f^[j] b := by
  intro i j h
  have h1 : f^[i] a ∈ S := (iterate_mem_iff f S hS i a).2 ha
  have h2 : f^[j] b ∉ S := fun h' => hb ((iterate_mem_iff f S hS j b).1 h')
  exact h2 (h ▸ h1)

open Classical in
/-- Pairs in `[0,X)²` whose orbits meet. -/
noncomputable def meetPairs (f : ℕ → ℕ) (X : ℕ) : Finset (ℕ × ℕ) :=
  ((Finset.range X) ×ˢ (Finset.range X)).filter (fun p => ∃ i j, f^[i] p.1 = f^[j] p.2)

open Classical in
theorem meet_card_le (f : ℕ → ℕ) (S : Set ℕ) (hS : ∀ n, n ∈ S ↔ f n ∈ S) (X : ℕ) :
    (meetPairs f X).card
      + 2 * (((Finset.range X).filter (· ∈ S)).card * ((Finset.range X).filter (· ∉ S)).card)
      ≤ X * X := by
  set A := (Finset.range X).filter (· ∈ S)
  set B := (Finset.range X).filter (· ∉ S)
  have hAB : Disjoint (A ×ˢ B) (B ×ˢ A) := by
    rw [Finset.disjoint_left]
    rintro ⟨x, y⟩ h1 h2
    simp only [Finset.mem_product, A, B, Finset.mem_filter] at h1 h2
    exact h2.1.2 h1.1.2
  have hM : Disjoint (meetPairs f X) (A ×ˢ B ∪ B ×ˢ A) := by
    rw [Finset.disjoint_left]
    rintro ⟨x, y⟩ hm h
    simp only [meetPairs, Finset.mem_filter] at hm
    obtain ⟨i, j, hij⟩ := hm.2
    simp only [Finset.mem_union, Finset.mem_product, A, B, Finset.mem_filter] at h
    rcases h with h | h
    · exact orbits_disjoint_of_invariant f S hS h.1.2 h.2.2 i j hij
    · exact orbits_disjoint_of_invariant f S hS h.2.2 h.1.2 j i hij.symm
  have hsub : meetPairs f X ∪ (A ×ˢ B ∪ B ×ˢ A) ⊆ (Finset.range X) ×ˢ (Finset.range X) := by
    intro p hp
    simp only [Finset.mem_union, meetPairs, Finset.mem_filter, Finset.mem_product, A, B] at hp
    simp only [Finset.mem_product]
    rcases hp with h | (h | h)
    · exact h.1
    · exact ⟨h.1.1, h.2.1⟩
    · exact ⟨h.1.1, h.2.1⟩
  have := Finset.card_le_card hsub
  rw [Finset.card_union_of_disjoint hM, Finset.card_union_of_disjoint hAB,
    Finset.card_product, Finset.card_product, Finset.card_product, Finset.card_range] at this
  linarith [Nat.mul_comm A.card B.card]

end Ouroboros.Collatz.ZeroOne
