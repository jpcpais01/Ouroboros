import Mathlib

/-! Smoke test: the council's Lean environment works. -/

theorem ouroboros_smoke (n : ℕ) : (∑ i ∈ Finset.range (n + 1), i) * 2 = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, add_mul, ih]
    ring

theorem ouroboros_irrational_sqrt2 : Irrational (Real.sqrt 2) := irrational_sqrt_two
