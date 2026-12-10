import Mathlib
/-! INTUITIONIST T036, Lemma D (corner diagonal) for the doubled lattice
  S(a,c) = {(x, a x)} ∪ {(x, a x + c)} over ZMod p.
  (i)  the half-2 point at x0 = c/(1-a) lies on the main diagonal, so with the half-1 corner (0,0) it gives the
       cross difference (x0,x0) of gcd x0 (x0 read in [1,p-1]);
  (ii) the half-1 point at -x0 lies on the diagonal through the half-2 point (0,c): a(-x0) = c + (-x0);
  (iii) parallel lemma: two lattice permutations x ↦ a x, x ↦ b x + c are disjoint only if b = a. -/
theorem corner_diag {p : ℕ} [Fact p.Prime] (a c : ZMod p) (ha : a ≠ 1) :
    a * (c / (1 - a)) + c = c / (1 - a) := by
  have h : (1 - a) ≠ 0 := sub_ne_zero.mpr (Ne.symm ha)
  field_simp
  ring

theorem corner_diag2 {p : ℕ} [Fact p.Prime] (a c : ZMod p) (ha : a ≠ 1) :
    a * (-(c / (1 - a))) = c + (-(c / (1 - a))) := by
  have h : (1 - a) ≠ 0 := sub_ne_zero.mpr (Ne.symm ha)
  field_simp
  ring

theorem parallel {p : ℕ} [Fact p.Prime] (a b c : ZMod p)
    (hdisj : ∀ x : ZMod p, a * x ≠ b * x + c) : b = a := by
  by_contra hne
  have h : (a - b) ≠ 0 := sub_ne_zero.mpr (Ne.symm hne)
  apply hdisj (c / (a - b))
  field_simp
  ring
