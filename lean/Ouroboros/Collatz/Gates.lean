import Mathlib
import Ouroboros.Collatz.FatPoints

/-!
SKEPTIC T025. Gates: (N) needs only SPARSE scales.
Both escape modes of the trichotomy (fat divergent orbit, fat backward ray) must cross every
large dyadic window [Y, 2Y), because T n ≤ 2n and a backward step is at most ×2.
Hence: if for every ε > 0 there are arbitrarily large Y with NO ε-fat point in [Y, 2Y),
then (N) holds (liminf of the block maximum = 0 ⟹ limit = 0).
-/

namespace Ouroboros.Collatz
open Filter Set Function

lemma T_le_two_mul (m : ℕ) : T m ≤ 2 * m := by
  rcases Nat.mod_two_eq_zero_or_one m with h | h
  · rw [T_even h]; omega
  · rw [T_odd h]; omega

/-- An injective backward ray crosses every window `[Y, 2Y)` with `Y > x 0`. -/
lemma ray_crosses {x : ℕ → ℕ} (hinj : Injective x) (hT : ∀ i, T (x (i + 1)) = x i)
    {Y : ℕ} (hY : x 0 < Y) : ∃ i, Y ≤ x i ∧ x i < 2 * Y := by
  classical
  have hex : ∃ i, Y ≤ x i := by
    by_contra h
    push Not at h
    have : Set.range x ⊆ Set.Iio Y := by rintro _ ⟨i, rfl⟩; exact h i
    exact (Set.infinite_range_of_injective hinj) ((Set.finite_Iio Y).subset this)
  let i := Nat.find hex
  have hi : Y ≤ x i := Nat.find_spec hex
  have hi0 : i ≠ 0 := by intro h; have := hi; rw [h] at this; omega
  obtain ⟨j, hj⟩ : ∃ j, i = j + 1 := ⟨i - 1, by omega⟩
  have hjlt : x j < Y := by
    have := Nat.find_min hex (show j < i by omega); omega
  refine ⟨i, hi, ?_⟩
  have h2 := (T_eq_iff (x (j + 1)) (x j)).1 (hT j)
  rw [hj]; omega

/-- An infinite orbit crosses every window `[Y, 2Y)` with `Y > n`. -/
lemma orbit_crosses {n : ℕ} (hinf : (orbit n).Infinite) {Y : ℕ} (hY : n < Y) :
    ∃ k, Y ≤ T^[k] n ∧ T^[k] n < 2 * Y := by
  classical
  have hex : ∃ k, Y ≤ T^[k] n := by
    by_contra h
    push Not at h
    have : orbit n ⊆ Set.Iio Y := by rintro _ ⟨k, rfl⟩; exact h k
    exact hinf ((Set.finite_Iio Y).subset this)
  let k := Nat.find hex
  have hk : Y ≤ T^[k] n := Nat.find_spec hex
  have hk0 : k ≠ 0 := by intro h; have := hk; rw [h] at this; simp at this; omega
  obtain ⟨j, hj⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  have hjlt : T^[j] n < Y := by
    have := Nat.find_min hex (show j < k by omega); omega
  refine ⟨k, hk, ?_⟩
  rw [hj, Function.iterate_succ_apply']
  have := T_le_two_mul (T^[j] n); omega

/-- **Gates theorem.** For any monotone, `[0,1]`-valued, superadditive `δ`: if for every
`ε > 0` there are arbitrarily large `Y` such that no point of `[Y, 2Y)` is `ε`-fat, then
`δ(B(a)) → 0`. (The converse is trivial, so this is an equivalence.) -/
theorem N_of_gates (δ : Set ℕ → ℝ) (hmono : Monotone δ) (hnn : ∀ S, 0 ≤ δ S)
    (hle : ∀ S, δ S ≤ 1) (hsup : ∀ S S' : Set ℕ, Disjoint S S' → δ S + δ S' ≤ δ (S ∪ S'))
    (hgate : ∀ ε > 0, ∀ M : ℕ, ∃ Y, M ≤ Y ∧ ∀ x, Y ≤ x → x < 2 * Y → δ (basin x) < ε) :
    Tendsto (fun a => δ (basin a)) atTop (nhds 0) := by
  rw [N_iff δ hmono hnn hle hsup]
  intro ε hε
  refine ⟨?_, ?_⟩
  · rintro ⟨n, hn, hinf⟩
    obtain ⟨Y, hY, hYg⟩ := hgate ε hε (n + 1)
    obtain ⟨k, hk1, hk2⟩ := orbit_crosses hinf (show n < Y by omega)
    have := hYg _ hk1 hk2
    have := hmono (basin_subset_iterate n k)
    linarith
  · rintro ⟨x, hinj, hx⟩
    obtain ⟨Y, hY, hYg⟩ := hgate ε hε (x 0 + 1)
    obtain ⟨i, hi1, hi2⟩ := ray_crosses hinj (fun i => (hx i).1) (show x 0 < Y by omega)
    have := hYg _ hi1 hi2
    linarith [(hx i).2]

/-- **With (P)** (lower density; Mazur, unverified): gates at sparse scales ⟹ no divergent
orbit. This direction needs no König and no ray hypothesis. -/
theorem no_divergence_of_P_gates
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a))
    (hgate : ∀ ε > 0, ∀ M : ℕ, ∃ Y, M ≤ Y ∧ ∀ x, Y ≤ x → x < 2 * Y →
      lowerDensity (basin x) < ε) :
    ∀ n, (orbit n).Finite := by
  have hN := N_of_gates lowerDensity lowerDensity_mono lowerDensity_nonneg
    lowerDensity_le_one lowerDensity_superadd hgate
  exact ((N_iff_of_P_lowerDensity hP).1 hN).1

end Ouroboros.Collatz
