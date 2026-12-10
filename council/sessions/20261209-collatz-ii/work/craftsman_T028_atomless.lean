import Mathlib

/-!
# The 3-adic shadow of RP: the stationary measure has no fat cylinders

CRAFTSMAN, session 20261209-collatz-ii, turn T028.

Let `μ_k : ZMod (3^k) → ℝ` be the level-`k` masses of a stationary measure of the random map
`x ↦ x/2`, `x ↦ (3x+1)/2` on `ℤ₃` (each with probability 1/2). Projecting stationarity to level `k`
gives, for every residue `a mod 3^k`,

  `μ_k(a) = μ_k(2a)/2 + [a ≡ 2 (mod 3)] · μ_{k-1}((2a-1)/3 mod 3^{k-1}) / 2`.

(`X/2 ∈ a + 3^kℤ₃ ⇔ X ∈ 2a + 3^kℤ₃`; `(3X+1)/2 ∈ a + 3^kℤ₃ ⇔ X ∈ (2a-1)/3 + 3^{k-1}ℤ₃`, possible only
when `a ≡ 2 (mod 3)`.)

* `max_le_two_thirds` : one level. If `f a = f(2a)/2 + [a ≡ 2 (3)] G(a)/2` on `ZMod n` (`3 ∣ n`)
  and `G ≤ M`, `G ≥ 0`, then `f ≤ (2/3) M` everywhere. Argmax argument: the max cannot sit on
  class 0 or 1 (there `f a = f(2a)/2`), and on class 2 the doubling partner `2a` is class 1,
  so `f a ≤ f a/4 + M/2`.
* `cylinder_mass_le` : iterating, every level-`k` cylinder has mass `≤ (2/3)^k`.

The map `φ` (here `a ↦ (2a-1)/3 mod 3^{k-1}`) is left abstract: the bound uses no property of it.
-/

namespace Ouroboros.Collatz.Atomless

theorem max_le_two_thirds {n : ℕ} [NeZero n] (h3 : 3 ∣ n) (f G : ZMod n → ℝ) (M : ℝ)
    (hG : ∀ a, G a ≤ M) (hG0 : ∀ a, 0 ≤ G a)
    (hf : ∀ a, f a = f (2 * a) / 2 +
      (if ZMod.castHom h3 (ZMod 3) a = 2 then G a / 2 else 0)) :
    ∀ a, f a ≤ 2 / 3 * M := by
  have hM : 0 ≤ M := le_trans (hG0 0) (hG 0)
  obtain ⟨m, -, hm⟩ := Finset.exists_max_image (Finset.univ : Finset (ZMod n)) f
    ⟨0, Finset.mem_univ _⟩
  have hmax : ∀ a, f a ≤ f m := fun a => hm a (Finset.mem_univ _)
  suffices f m ≤ 2 / 3 * M from fun a => le_trans (hmax a) this
  set c := ZMod.castHom h3 (ZMod 3) m with hc
  have h2 : ZMod.castHom h3 (ZMod 3) (2 * m) = 2 * c := by
    rw [hc, map_mul, map_ofNat]
  have key := hf m
  by_cases hc2 : c = 2
  · rw [if_pos hc2] at key
    have k2 := hf (2 * m)
    have : ZMod.castHom h3 (ZMod 3) (2 * m) ≠ 2 := by
      rw [h2, hc2]; decide
    rw [if_neg this] at k2
    have := hmax (2 * (2 * m))
    have := hG m
    nlinarith
  · rw [if_neg hc2] at key
    have := hmax (2 * m)
    linarith

/-- Iterated over levels: every level-`k` cylinder of a stationary measure has mass `≤ (2/3)^k`. -/
theorem cylinder_mass_le (μ : ∀ k : ℕ, ZMod (3 ^ k) → ℝ)
    (φ : ∀ k : ℕ, ZMod (3 ^ (k + 1)) → ZMod (3 ^ k))
    (h0 : ∀ a, μ 0 a ≤ 1) (hpos : ∀ k a, 0 ≤ μ k a)
    (hstat : ∀ k (a : ZMod (3 ^ (k + 1))), μ (k + 1) a = μ (k + 1) (2 * a) / 2 +
      (if ZMod.castHom (dvd_pow_self 3 (Nat.succ_ne_zero k)) (ZMod 3) a = 2
        then μ k (φ k a) / 2 else 0)) :
    ∀ k a, μ k a ≤ (2 / 3 : ℝ) ^ k := by
  intro k
  induction k with
  | zero => simpa using h0
  | succ k ih =>
    intro a
    have := max_le_two_thirds (dvd_pow_self 3 (Nat.succ_ne_zero k)) (μ (k + 1))
      (fun b => μ k (φ k b)) ((2 / 3 : ℝ) ^ k) (fun b => ih _) (fun b => hpos _ _)
      (hstat k) a
    calc μ (k + 1) a ≤ 2 / 3 * (2 / 3 : ℝ) ^ k := this
      _ = (2 / 3 : ℝ) ^ (k + 1) := by ring

end Ouroboros.Collatz.Atomless
