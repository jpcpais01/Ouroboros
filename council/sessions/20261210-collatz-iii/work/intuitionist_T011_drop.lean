import Mathlib
import Ouroboros.Collatz.Basins

/-!
Intuitionist T011. Deterministic half of the LD step of Lemma A.
For the accelerated map `T`, after `k` steps of which `m` are odd,
  `2^k * T^k N ≤ 3^m * N + 2^k * ((3/2)^m - 1)`,
i.e. `T^k N ≤ 3^m N / 2^k + (3/2)^m - 1`.  (In Syracuse terms: n odd steps, A_n halvings,
`Syr^n N ≤ 3^n 2^{-A_n} N + (3/2)^n`.)  Consequence `stay_above`: if the orbit is still `> x`
at time `k`, then `2^k * (x+1) ≤ 3^m N + 2^k (3/2)^m`, which forces few halvings.
-/

namespace Ouroboros.Collatz

/-- number of odd steps among the first `k` steps of the orbit of `N` -/
def oddCount (N k : ℕ) : ℕ := ∑ j ∈ Finset.range k, if T^[j] N % 2 = 1 then 1 else 0

theorem drop_bound (N k : ℕ) :
    (2:ℝ)^k * (T^[k] N : ℝ) ≤ 3^(oddCount N k) * N + 2^k * ((3/2:ℝ)^(oddCount N k) - 1) := by
  induction k with
  | zero => simp [oddCount]
  | succ k ih =>
    rw [Function.iterate_succ_apply']
    set t := T^[k] N with ht
    have hm : oddCount N (k+1) = oddCount N k + (if t % 2 = 1 then 1 else 0) := by
      unfold oddCount; rw [Finset.sum_range_succ]
    have h32 : (1:ℝ) ≤ (3/2:ℝ)^(oddCount N k) := one_le_pow₀ (by norm_num)
    have h2k : (0:ℝ) < 2^k := by positivity
    rcases Nat.mod_two_eq_zero_or_one t with h | h
    · rw [hm, if_neg (by omega), add_zero, T_even h]
      have : ((t/2 : ℕ) : ℝ) = (t:ℝ)/2 := by
        rw [Nat.cast_div (Nat.dvd_of_mod_eq_zero h) (by norm_num)]; norm_num
      rw [this, pow_succ]
      nlinarith
    · rw [hm, if_pos h, T_odd h]
      have : (((3*t+1)/2 : ℕ) : ℝ) = (3*(t:ℝ)+1)/2 := by
        have hd : 2 ∣ 3*t+1 := by omega
        rw [Nat.cast_div hd (by norm_num)]; push_cast; ring
      rw [this, pow_succ, pow_succ, pow_succ]
      nlinarith

/-- If the orbit is still above `x` at time `k`, the number of halvings is limited:
`2^k * (x+1) ≤ 3^m N + 2^k (3/2)^m`. -/
theorem stay_above (N k x : ℕ) (h : x < T^[k] N) :
    (2:ℝ)^k * ((x:ℝ) + 1) ≤ 3^(oddCount N k) * N + 2^k * (3/2:ℝ)^(oddCount N k) := by
  have h1 := drop_bound N k
  have h2 : ((x:ℝ) + 1) ≤ (T^[k] N : ℝ) := by exact_mod_cast h
  have h2k : (0:ℝ) < 2^k := by positivity
  nlinarith


/-- Subsequence repair of the partial-block gap (abstract form). If the log averages `f Y`
converge to `L` (existence: Theorem C) and along a subsequence `φ J` (the full-block chain
`Y_J = x^{α^J}`) they are eventually within `ε` of `ν`, then `|L - ν| ≤ ε`. No uniformity in
the chain parameter is needed. -/
theorem limit_close_of_subseq (f : ℕ → ℝ) (L ν ε : ℝ) (hf : Filter.Tendsto f Filter.atTop (nhds L))
    (φ : ℕ → ℕ) (hφ : Filter.Tendsto φ Filter.atTop Filter.atTop)
    (hclose : ∀ᶠ J in Filter.atTop, |f (φ J) - ν| ≤ ε) : |L - ν| ≤ ε := by
  have h1 : Filter.Tendsto (fun J => |f (φ J) - ν|) Filter.atTop (nhds (|L - ν|)) :=
    ((hf.comp hφ).sub_const ν).abs
  exact le_of_tendsto h1 hclose

end Ouroboros.Collatz
