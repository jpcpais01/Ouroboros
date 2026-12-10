import Mathlib

/-!
HERETIC T019. Brake (retracing) loops are null-homotopic: the algebraic core.

Syzygy letters are crossings of the three equator arcs; crossing an arc and crossing it back cancel, so the
letters are involutions in the orbifold group `Z/2 * Z/2 * Z/2` (index-2 subgroup = π₁ of the pants).  A periodic
brake orbit retraces itself: its raw syzygy word over one period is `l ++ l.reverse`.  We prove that such a word is
trivial in ANY group in which every letter is an involution, hence its reduced syzygy class is empty.
-/

theorem prod_append_reverse_of_involutive {G : Type*} [Group G] (l : List G)
    (h : ∀ x ∈ l, x * x = 1) : (l ++ l.reverse).prod = 1 := by
  induction l with
  | nil => simp
  | cons a t ih =>
    have ha : a * a = 1 := h a (by simp)
    have ht : ∀ x ∈ t, x * x = 1 := fun x hx => h x (by simp [hx])
    have iht := ih ht
    simp only [List.cons_append, List.prod_cons, List.reverse_cons, List.prod_append,
      List.prod_cons, List.prod_nil, mul_one] at iht ⊢
    -- goal: a * (t.prod * (t.reverse.prod * a)) = 1
    calc a * (t.prod * (t.reverse.prod * a)) = a * ((t.prod * t.reverse.prod) * a) := by group
      _ = 1 := by rw [iht, one_mul, ha]

/-- The same statement for the cyclic word read from any starting point (a rotation of a trivial word is trivial). -/
theorem prod_rotate_eq_one {G : Type*} [Group G] (l : List G) (n : ℕ) (h : l.prod = 1) :
    (l.rotate n).prod = 1 := by
  exact List.prod_rotate_eq_one_of_prod_eq_one h n
