import Mathlib

/-! Smoke test: the council's Lean environment works. -/

theorem ouroboros_smoke (n : ℕ) : ∑ i ∈ Finset.range (n + 1), (i : ℕ) = n * (n + 1) / 2 := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ih]
    have : k * (k + 1) % 2 = 0 := Nat.even_iff.mp (Nat.even_mul_succ_self k)
    omega
