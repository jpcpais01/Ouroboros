import Mathlib
/-! ARCHITECT, idea round, session 20261210-three-body.
Word-level core of the reversibility selection rule for the Suvakov-Dmitrasinovic / Li-Liao ansatz.
Letters a, A = a⁻¹, b, B = b⁻¹ (Suvakov-Dmitrasinovic convention as used in the Li-Liao catalogue).
The orbit's reversing symmetry (rotation by pi) ∘ (swap 1 2) ∘ (time reversal) acts on words by
`bar w = ρ (w⁻¹)` with ρ : a ↦ B, b ↦ A.  We prove: a word fixed by `bar` of even length 2n is
`u ++ bar u` with `u` its first half, and it has equal a- and b-exponent sums. -/

inductive Ltr | a | A | b | B
  deriving DecidableEq, Repr

namespace Ltr
def inv : Ltr → Ltr
  | a => A | A => a | b => B | B => b
def rho : Ltr → Ltr
  | a => B | B => a | b => A | A => b
/-- exponent of `a` carried by one letter -/
def ea : Ltr → ℤ
  | a => 1 | A => -1 | _ => 0
/-- exponent of `b` carried by one letter -/
def eb : Ltr → ℤ
  | b => 1 | B => -1 | _ => 0
end Ltr

open Ltr

/-- `bar w = ρ(w⁻¹)`: read the loop backwards and apply the rotation σ₁₂. -/
def bar (w : List Ltr) : List Ltr := (w.reverse.map inv).map rho

lemma bar_append (u v : List Ltr) : bar (u ++ v) = bar v ++ bar u := by
  simp [bar, List.reverse_append, List.map_append]

lemma length_bar (u : List Ltr) : (bar u).length = u.length := by simp [bar]

/-- Half-word theorem: a `bar`-symmetric word of length `2n` is `u ++ bar u`, `u` = first half. -/
theorem half_word (w : List Ltr) (n : ℕ) (hn : w.length = 2 * n) (h : bar w = w) :
    w = w.take n ++ bar (w.take n) := by
  set u := w.take n with hu
  set v := w.drop n with hv
  have hw : u ++ v = w := List.take_append_drop n w
  have hlt : u.length = n := by rw [hu, List.length_take]; omega
  have hld : v.length = n := by rw [hv, List.length_drop]; omega
  have key : bar v ++ bar u = u ++ v := by rw [← bar_append, hw]; exact h
  have hl : (bar v).length = u.length := by rw [length_bar, hld, hlt]
  obtain ⟨_, h2⟩ := List.append_inj key hl
  rw [← hw, h2]

/-- Selection rule on homology: a `bar`-symmetric word has equal a- and b-exponent sums. -/
theorem exp_eq (w : List Ltr) (h : bar w = w) :
    (w.map ea).sum = (w.map eb).sum := by
  have hfun : ∀ x : Ltr, ea (rho (inv x)) = eb x := by intro x; cases x <;> rfl
  have : ((bar w).map ea).sum = (w.map eb).sum := by
    simp only [bar, List.map_map, List.map_reverse, List.sum_reverse]
    congr 1
    apply List.map_congr_left
    intro x _; exact hfun x
  rw [h] at this; exact this
