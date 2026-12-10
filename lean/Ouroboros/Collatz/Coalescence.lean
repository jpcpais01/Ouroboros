import Mathlib
import Ouroboros.Collatz.Gates

/-!
VISIONARY T032 (first drafted as T029). Coalescence, collision and Pareto gates: a SECOND-MOMENT (two-particle) criterion for (N).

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

/-! The Skeptic's gate machinery (`T_le_two_mul`, `ray_crosses`, `orbit_crosses`, `N_of_gates`)
was copied here in the work file; in the library it is imported from `Ouroboros.Collatz.Gates`. -/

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

/-! ### VISIONARY T032: collision (second moment) and Pareto-2 forms -/

/-- **Collision gates.** If at arbitrarily large scales the second moment of the visit
densities over the window, `∑_{x ∈ [Y,2Y)} δ(B x)²`, is small, the gates are open. -/
theorem gates_of_collision (δ : Set ℕ → ℝ) (hnn : ∀ S, 0 ≤ δ S)
    (hcol : ∀ ε > 0, ∀ M : ℕ, ∃ Y, M ≤ Y ∧
      ∑ x ∈ Finset.Ico Y (2 * Y), (δ (basin x)) ^ 2 < ε) :
    ∀ ε > 0, ∀ M : ℕ, ∃ Y, M ≤ Y ∧ ∀ x, Y ≤ x → x < 2 * Y → δ (basin x) < ε := by
  intro ε hε M
  obtain ⟨Y, hMY, hsum⟩ := hcol (ε ^ 2) (by positivity) M
  refine ⟨Y, hMY, fun x h1 h2 => ?_⟩
  have hx : x ∈ Finset.Ico Y (2 * Y) := Finset.mem_Ico.2 ⟨h1, h2⟩
  have hle : (δ (basin x)) ^ 2 ≤ ∑ x ∈ Finset.Ico Y (2 * Y), (δ (basin x)) ^ 2 :=
    Finset.single_le_sum (f := fun x => (δ (basin x)) ^ 2) (fun _ _ => sq_nonneg _) hx
  have h0 := hnn (basin x)
  by_contra hc
  push Not at hc
  have : ε ^ 2 ≤ (δ (basin x)) ^ 2 := pow_le_pow_left₀ hε.le hc 2
  linarith

/-- **Pareto gates.** Weight `w(x) = x · δ(B x)`. If at arbitrarily large scales the window
obeys a Pareto-2 tail bound `#{x ∈ [Y,2Y) : w x > t} ≤ C Y / t²` (one constant `C`, all `t > 0`),
the gates are open. -/
theorem gates_of_pareto (δ : Set ℕ → ℝ) (C : ℝ)
    (hpar : ∀ M : ℕ, ∃ Y, M ≤ Y ∧ ∀ t : ℝ, 0 < t →
      (((Finset.Ico Y (2 * Y)).filter (fun x : ℕ => t < (x : ℝ) * δ (basin x))).card : ℝ)
        ≤ C * Y / t ^ 2) :
    ∀ ε > 0, ∀ M : ℕ, ∃ Y, M ≤ Y ∧ ∀ x, Y ≤ x → x < 2 * Y → δ (basin x) < ε := by
  intro ε hε M
  obtain ⟨K, hK⟩ := exists_nat_gt (4 * C / ε ^ 2)
  obtain ⟨Y, hMY, hY⟩ := hpar (max M (K + 1))
  refine ⟨Y, le_trans (le_max_left _ _) hMY, fun x h1 h2 => ?_⟩
  by_contra hc
  push Not at hc
  have hYK : (K : ℝ) + 1 ≤ Y := by
    have := le_trans (le_max_right M (K + 1)) hMY; exact_mod_cast this
  have hYpos : (0 : ℝ) < Y := by linarith [(Nat.cast_nonneg K : (0:ℝ) ≤ K)]
  have ht : (0 : ℝ) < ε * Y / 2 := by positivity
  have hmem : x ∈ (Finset.Ico Y (2 * Y)).filter (fun x : ℕ => ε * Y / 2 < (x : ℝ) * δ (basin x)) := by
    refine Finset.mem_filter.2 ⟨Finset.mem_Ico.2 ⟨h1, h2⟩, ?_⟩
    have hxY : (Y : ℝ) ≤ x := by exact_mod_cast h1
    have : ε * Y ≤ (x : ℝ) * δ (basin x) := by nlinarith
    linarith
  have hcard : (1 : ℝ) ≤ (((Finset.Ico Y (2 * Y)).filter
      (fun x : ℕ => ε * Y / 2 < (x : ℝ) * δ (basin x))).card : ℝ) := by
    exact_mod_cast Finset.card_pos.2 ⟨x, hmem⟩
  have hb := hY _ ht
  have hrw : C * Y / (ε * Y / 2) ^ 2 = 4 * C / ε ^ 2 / Y := by
    field_simp; ring
  rw [hrw] at hb
  have hlt : 4 * C / ε ^ 2 / Y < 1 := by
    rw [div_lt_one hYpos]; linarith
  linarith

/-- **With (P)** (Mazur, unverified): a small window second moment at sparse scales
(collision probability of the visit measure) forbids divergence. -/
theorem no_divergence_of_P_collision
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a))
    (hcol : ∀ ε > 0, ∀ M : ℕ, ∃ Y, M ≤ Y ∧
      ∑ x ∈ Finset.Ico Y (2 * Y), (lowerDensity (basin x)) ^ 2 < ε) :
    ∀ n, (orbit n).Finite :=
  ((N_iff_of_P_lowerDensity hP).1
    (N_of_gates lowerDensity lowerDensity_mono lowerDensity_nonneg lowerDensity_le_one
      lowerDensity_superadd (gates_of_collision lowerDensity lowerDensity_nonneg hcol))).1

/-- **With (P)** (Mazur, unverified): a Pareto-2 tail for the weights `x · d(B x)` at
sparse scales forbids divergence. -/
theorem no_divergence_of_P_pareto
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a)) (C : ℝ)
    (hpar : ∀ M : ℕ, ∃ Y, M ≤ Y ∧ ∀ t : ℝ, 0 < t →
      (((Finset.Ico Y (2 * Y)).filter
        (fun x : ℕ => t < (x : ℝ) * lowerDensity (basin x))).card : ℝ) ≤ C * Y / t ^ 2) :
    ∀ n, (orbit n).Finite :=
  ((N_iff_of_P_lowerDensity hP).1
    (N_of_gates lowerDensity lowerDensity_mono lowerDensity_nonneg lowerDensity_le_one
      lowerDensity_superadd (gates_of_pareto lowerDensity C hpar))).1

end Ouroboros.Collatz.Coalescence
