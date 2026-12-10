import Mathlib

-- Library copy (ARCHITECT, session 20261210-collatz-iii) of council/sessions/20261210-collatz-iii/work/intuitionist_T027_lift.lean

/-! INTUITIONIST T027. Deterministic cores of the lift identity and of the black-run rigidity.

* `lift_phase`: if `2^a * x ≡ 1 (mod 3^(k+1))` (x is "2^{-a} mod 3^{k+1}"), then
  `x * 3^k ≡ (-1)^a * 3^k (mod 3^(k+1))`.  Hence the phase of the a-th term of the Syracuse
  recursion changes under the lift `ξ ↦ ξ + t·3^k` by `e((-1)^a t/3)`: odd/even gaps split,
  giving `Φ_{k+1}(ξ0 + t 3^k) = O ω^{-t} + E`.
* `black_rigid`: two small representatives of the same residue are equal. Used for:
  a black point (small numerator v) can continue black after a halving step of size d only if
  `2^d ∣ v` (so black runs are bounded by the 2-adic valuation, i.e. by the horizon k·log₂3).
-/

namespace Ouroboros.Collatz.Renewal

theorem lift_phase (a k : ℕ) (x : ℤ) (h : (3:ℤ)^(k+1) ∣ 2^a * x - 1) :
    (3:ℤ)^(k+1) ∣ x * 3^k - (-1)^a * 3^k := by
  have h3 : (3:ℤ) ∣ 2^a * x - 1 := (dvd_pow_self 3 (Nat.succ_ne_zero k)).trans h
  have h2 : (3:ℤ) ∣ (2:ℤ)^a - (-1)^a := by
    have := sub_dvd_pow_sub_pow (2:ℤ) (-1) a
    simpa using this
  -- x ≡ (-1)^a mod 3
  have hsq : ((-1:ℤ)^a) * ((-1:ℤ)^a) = 1 := by rw [← pow_add, ← two_mul, pow_mul]; simp
  have hx : (3:ℤ) ∣ x - (-1)^a := by
    have hsx : (3:ℤ) ∣ (-1)^a * x - 1 := by
      have e : (-1:ℤ)^a * x - 1 = (2^a * x - 1) - ((2:ℤ)^a - (-1)^a) * x := by ring
      rw [e]; exact dvd_sub h3 (dvd_mul_of_dvd_left h2 _)
    have e2 : x - (-1:ℤ)^a = (-1)^a * ((-1)^a * x - 1) := by
      linear_combination (-x) * hsq
    rw [e2]; exact dvd_mul_of_dvd_right hsx _
  obtain ⟨c, hc⟩ := hx
  refine ⟨c, ?_⟩
  have : x * 3^k - (-1)^a * 3^k = (x - (-1)^a) * 3^k := by ring
  rw [this, hc, pow_succ]; ring

theorem black_rigid (M a b : ℤ) (hdvd : M ∣ a - b) (ha : 2 * |a| < M) (hb : 2 * |b| < M) :
    a = b := by
  have hlt : |a - b| < M := by
    have := abs_sub a b
    linarith
  exact sub_eq_zero.mp (Int.eq_zero_of_abs_lt_dvd hdvd hlt)

/-- Black-run step: if the halved point `2^{-d}·(numerator v)` is again represented by a small
`w` (i.e. `2^d * w ≡ v mod M`, both small), then `2^d * w = v`, so `2^d ∣ v`. -/
theorem black_step (M v w : ℤ) (d : ℕ) (hdvd : M ∣ 2^d * w - v)
    (hv : 2 * |v| < M) (hw : 2 * |2^d * w| < M) : (2:ℤ)^d ∣ v := by
  have := black_rigid M (2^d * w) v hdvd hw hv
  exact ⟨w, this.symm⟩

end Ouroboros.Collatz.Renewal
