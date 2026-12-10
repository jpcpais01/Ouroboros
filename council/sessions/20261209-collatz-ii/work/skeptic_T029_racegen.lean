import Mathlib
import Ouroboros.Collatz.Race

/-! SKEPTIC T029: the race for ANY pair `δlo ≤ δhi` with `δhi` monotone
(e.g. lower/upper LOGARITHMIC density, which is what Tao's theorem controls). -/

namespace Ouroboros.Collatz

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
