import Mathlib
import Ouroboros.Collatz.FatPoints

/-!
VISIONARY T029. Coalescence gates: a SECOND-MOMENT (two-particle) criterion for (N).

`coal Y` = pairs `(m, n)` whose orbits share a point of the window `[Y, 2Y)`.
If for every `ε > 0` there are arbitrarily large `Y` at which the lower pair density of
`coal Y` is `< ε`, then no point of `[Y, 2Y)` is `√ε`-fat (in lower density); hence the
Skeptic's gate hypothesis holds, hence (N), hence (with Mazur's (P)) every orbit is finite.

Key identity: `cnt2 (S ×ˢ S) N = (cnt S N)^2` (a fat point makes ε² of all PAIRS coalesce),
so pair statistics see single atoms, unlike the first moment (visit counts).

The two crossing lemmas and `N_of_gates` are the Skeptic's (work/skeptic_T025_gates.lean),
copied here verbatim in a separate namespace so this file compiles on its own.
-/

namespace Ouroboros.Collatz.Coalescence
open Filter Set Function Ouroboros.Collatz

/-- Proportion of pairs in `[0,N)²` lying in `R`. -/
noncomputable def cnt2 (R : Set (ℕ × ℕ)) (N : ℕ) : ℝ :=
  by classical exact
    (((Finset.range N ×ˢ Finset.range N).filter (· ∈ R)).card : ℝ) / (N : ℝ) ^ 2

/-- Pairs whose orbits meet in the window `[Y, 2Y)`. -/
def coal (Y : ℕ) : Set (ℕ × ℕ) :=
  {p | ∃ y, Y ≤ y ∧ y < 2 * Y ∧ p.1 ∈ basin y ∧ p.2 ∈ basin y}

lemma cnt2_mono {R R' : Set (ℕ × ℕ)} (h : R ⊆ R') (N : ℕ) : cnt2 R N ≤ cnt2 R' N := by
  classical
  unfold cnt2
  apply div_le_div_of_nonneg_right _ (by positivity)
  exact_mod_cast Finset.card_le_card (fun p hp => by
    simp only [Finset.mem_filter] at hp ⊢; exact ⟨hp.1, h hp.2⟩)

lemma cnt2_prod (S : Set ℕ) (N : ℕ) : cnt2 (S ×ˢ S) N = (cnt S N) ^ 2 := by
  classical
  unfold cnt2 cnt
  rw [div_pow]
  congr 1
  norm_cast
  rw [sq, ← Finset.card_product]
  congr 1
  ext p
  simp only [Finset.mem_filter, Finset.mem_product, Set.mem_prod]
  tauto

/-- **A fat point makes a fat set of coalescing pairs.** If `x ∈ [Y,2Y)` then
`cnt2 (coal Y) N ≥ (cnt (basin x) N)^2` for every `N`. -/
lemma cnt2_coal_ge {Y x : ℕ} (h1 : Y ≤ x) (h2 : x < 2 * Y) (N : ℕ) :
    (cnt (basin x) N) ^ 2 ≤ cnt2 (coal Y) N := by
  rw [← cnt2_prod]
  apply cnt2_mono
  rintro ⟨m, n⟩ ⟨hm, hn⟩
  exact ⟨x, h1, h2, hm, hn⟩

/-- **Coalescence ⟹ gates.** If at arbitrarily large scales `Y` the pairs coalescing in
`[Y,2Y)` are frequently (in `N`) a proportion `< ε`, then every point of that window has
lower density `< 2√ε`; stated with `ε²/4` to keep it algebra-free. -/
theorem gates_of_coalescence
    (hcoal : ∀ ε > 0, ∀ M : ℕ, ∃ Y, M ≤ Y ∧ ∃ᶠ N in atTop, cnt2 (coal Y) N < ε) :
    ∀ ε > 0, ∀ M : ℕ, ∃ Y, M ≤ Y ∧ ∀ x, Y ≤ x → x < 2 * Y →
      lowerDensity (basin x) < ε := by
  intro ε hε M
  obtain ⟨Y, hMY, hfreq⟩ := hcoal (ε ^ 2 / 4) (by positivity) M
  refine ⟨Y, hMY, fun x h1 h2 => ?_⟩
  by_contra hcon
  push Not at hcon
  -- eventually cnt (basin x) N > ε/2
  have hev : ∀ᶠ N in atTop, ε / 2 < cnt (basin x) N :=
    Filter.eventually_lt_of_lt_liminf (lt_of_lt_of_le (by linarith) hcon)
      (bdd_below _)
  have hev2 : ∀ᶠ N in atTop, ε ^ 2 / 4 ≤ cnt2 (coal Y) N := by
    filter_upwards [hev] with N hN
    have h3 := cnt2_coal_ge h1 h2 N
    have h4 : (ε / 2) ^ 2 ≤ (cnt (basin x) N) ^ 2 :=
      pow_le_pow_left₀ (by positivity) hN.le 2
    nlinarith
  obtain ⟨N, hN1, hN2⟩ := (hfreq.and_eventually hev2).exists
  linarith

/-! ### Skeptic's gate machinery (copied from work/skeptic_T025_gates.lean) -/

lemma T_le_two_mul (m : ℕ) : T m ≤ 2 * m := by
  rcases Nat.mod_two_eq_zero_or_one m with h | h
  · rw [T_even h]; omega
  · rw [T_odd h]; omega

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

/-! ### Main results -/

/-- **(N) from coalescence at sparse scales** (unconditional). -/
theorem N_of_coalescence
    (hcoal : ∀ ε > 0, ∀ M : ℕ, ∃ Y, M ≤ Y ∧ ∃ᶠ N in atTop, cnt2 (coal Y) N < ε) :
    Tendsto (fun a => lowerDensity (basin a)) atTop (nhds 0) :=
  N_of_gates lowerDensity lowerDensity_mono lowerDensity_nonneg lowerDensity_le_one
    lowerDensity_superadd (gates_of_coalescence hcoal)

/-- **With (P)** (Mazur, unverified): if two random integers rarely have orbits meeting in
`[Y,2Y)` at arbitrarily large scales `Y`, then no orbit diverges. -/
theorem no_divergence_of_P_coalescence
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a))
    (hcoal : ∀ ε > 0, ∀ M : ℕ, ∃ Y, M ≤ Y ∧ ∃ᶠ N in atTop, cnt2 (coal Y) N < ε) :
    ∀ n, (orbit n).Finite :=
  ((N_iff_of_P_lowerDensity hP).1 (N_of_coalescence hcoal)).1

end Ouroboros.Collatz.Coalescence
