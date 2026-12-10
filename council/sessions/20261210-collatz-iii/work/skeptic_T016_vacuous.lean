import Mathlib
import Ouroboros.Collatz.Feeder

/-! SKEPTIC T016. Sanity checks on the rated statements of Feeder.lean.
(1) Mathlib convention: `(0:ℝ) ^ (-c) = 0` for `c ≠ 0`, `Real.log 0 = Real.log 1 = 0`.
    So any rate of the form `K * (log b)^(-c)` vanishes at b = 0, 1, and a hypothesis
    `∀ b, δ (above b) ≤ K (log b)^(-c)` is unsatisfiable (above 0 = univ).  The current
    `logRate` uses `log (b+2)`, which avoids this; we check it is positive. -/

namespace Ouroboros.Collatz

theorem rpow_log_zero_trap {c : ℝ} (hc : 0 < c) : (Real.log (0:ℝ)) ^ (-c) = 0 := by
  rw [Real.log_zero, Real.zero_rpow (by linarith)]

theorem logRate_pos {K c : ℝ} (hK : 0 < K) (b : ℕ) : 0 < logRate K c b := by
  unfold logRate
  have : (1:ℝ) < (b:ℝ) + 2 := by have := Nat.cast_nonneg (α := ℝ) b; linarith
  exact mul_pos hK (Real.rpow_pos_of_pos (Real.log_pos this) _)

lemma iterate_T_zero (k : ℕ) : T^[k] 0 = 0 := by
  induction k with
  | zero => rfl
  | succ k ih => rw [Function.iterate_succ_apply', ih]; simp [T]

/-- The old (pre-04:49) form `hfeed M z : … ≤ K (log M)^(-c)` was contradictory with (P):
at M = 0 it forces d̄_log B(1) ≤ 0.  Stated abstractly here with an arbitrary rate `r`. -/
theorem old_rate_form_false
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a))
    (r : ℕ → ℝ) (hr0 : r 0 = 0)
    (hfeed : ∀ M z, (∀ n ∈ basin z, M < n) → upperLogDensity (basin z) ≤ r M) : False := by
  have hpos : ∀ n ∈ basin 1, 0 < n := by
    intro n ⟨k, hk⟩
    rcases Nat.eq_zero_or_pos n with h | h
    · subst h; rw [iterate_T_zero] at hk; exact absurd hk (by norm_num)
    · exact h
  have h1 := hfeed 0 1 hpos
  have h2 := hP 1 le_rfl (by norm_num)
  have h3 := lowerDensity_le_upperLogDensity (basin 1)
  linarith

end Ouroboros.Collatz
