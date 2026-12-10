import Mathlib
import Ouroboros.Collatz.Basins
import Ouroboros.Collatz.Race
import Ouroboros.Collatz.Feeder

/-!
# Barrier inclusion: a tree whose smallest member is `≥ b` lies inside ONE pruned entrance set.

CRAFTSMAN, session 20261210-collatz-iii.

`entersAt b n p` : the first orbit value of `n` below `b` is `p`.
`pruned b p`     : `{n | entersAt b n p}` (the Visionary's pruned tree / entrance set, T008).

* `entersAt_unique`        : the entrance point is unique, so the sets `pruned b p` are pairwise disjoint.
* `basin_subset_pruned`    : if every member of `B(z)` is `≥ b` and `z` enters below `b` at `p`,
                             then `B(z) ⊆ pruned b p`.
* `upperDensity_basin_le`  : hence `d̄ B(z) ≤ d̄ (pruned b p)`  (any monotone density works).
* `theoremM_of_FE`         : if `d̄ (pruned b p) ≤ ε b` for all `p`, then every tree with all members `≥ b`
                             (whose root eventually goes below `b`) has `d̄ ≤ ε b`.
* `noFatRay_of_FE`         : FE0 (`ε b → 0`) + "min of the basin → ∞ along the ray" ⇒ `d̄ B(xᵢ) → 0`.
-/

namespace Ouroboros.Collatz

/-- `p` is the first value of the orbit of `n` below the barrier `b`. -/
def entersAt (b n p : ℕ) : Prop := ∃ j, T^[j] n = p ∧ p < b ∧ ∀ i < j, b ≤ T^[i] n

/-- The pruned entrance set of `p` at barrier `b`. -/
def pruned (b p : ℕ) : Set ℕ := {n | entersAt b n p}

theorem entersAt_unique {b n p q : ℕ} (hp : entersAt b n p) (hq : entersAt b n q) : p = q := by
  obtain ⟨j, rfl, hjb, hj⟩ := hp
  obtain ⟨j', rfl, hj'b, hj'⟩ := hq
  rcases lt_trichotomy j j' with h | h | h
  · exact absurd (hj' j h) (by omega)
  · rw [h]
  · exact absurd (hj j' h) (by omega)

theorem pruned_disjoint {b p q : ℕ} (h : p ≠ q) : Disjoint (pruned b p) (pruned b q) :=
  Set.disjoint_left.2 fun _ hp hq => h (entersAt_unique hp hq)

/-- Every orbit point before reaching `z` is itself in `B(z)`. -/
lemma iterate_mem_basin {n z k : ℕ} (hk : T^[k] n = z) {i : ℕ} (hi : i ≤ k) :
    T^[i] n ∈ basin z :=
  ⟨k - i, by rw [← Function.iterate_add_apply, Nat.sub_add_cancel hi, hk]⟩

/-- **Barrier inclusion.** -/
theorem basin_subset_pruned {b z p : ℕ} (hz : ∀ w ∈ basin z, b ≤ w) (hp : entersAt b z p) :
    basin z ⊆ pruned b p := by
  intro n ⟨k, hk⟩
  obtain ⟨j, hj, hpb, hjb⟩ := hp
  refine ⟨j + k, ?_, hpb, fun i hi => ?_⟩
  · rw [Function.iterate_add_apply, hk, hj]
  · by_cases hik : i ≤ k
    · exact hz _ (iterate_mem_basin hk hik)
    · have : T^[i] n = T^[i - k] z := by
        rw [← hk, ← Function.iterate_add_apply, Nat.sub_add_cancel (by omega)]
      rw [this]; exact hjb _ (by omega)

theorem upperDensity_basin_le {b z p : ℕ} (hz : ∀ w ∈ basin z, b ≤ w) (hp : entersAt b z p) :
    upperDensity (basin z) ≤ upperDensity (pruned b p) :=
  upperDensity_mono (basin_subset_pruned hz hp)

/-- If the orbit of `z` ever goes below `b`, it has an entrance point. -/
theorem exists_entersAt {b z : ℕ} (h : ∃ k, T^[k] z < b) : ∃ p, entersAt b z p := by
  classical
  refine ⟨T^[Nat.find h] z, Nat.find h, rfl, Nat.find_spec h, fun i hi => ?_⟩
  exact not_lt.1 (Nat.find_min h hi)

/-- **Theorem M from FE (natural upper density, no other input).** -/
theorem theoremM_of_FE {b : ℕ} {ε : ℝ} (hFE : ∀ p, upperDensity (pruned b p) ≤ ε) {z : ℕ}
    (hz : ∀ w ∈ basin z, b ≤ w) (hdown : ∃ k, T^[k] z < b) :
    upperDensity (basin z) ≤ ε := by
  obtain ⟨p, hp⟩ := exists_entersAt hdown
  exact (upperDensity_basin_le hz hp).trans (hFE p)

/-- **No fat ray from FE0.** `hmin` is the Architect's ray lemma (min of `B(xᵢ)` tends to `∞`). -/
theorem noFatRay_of_FE (ε : ℕ → ℝ) (hε : Filter.Tendsto ε Filter.atTop (nhds 0))
    (hFE : ∀ b p, upperDensity (pruned b p) ≤ ε b)
    (x : ℕ → ℕ) (hray : ∀ i, T (x (i + 1)) = x i)
    (hmin : ∀ b, ∀ᶠ i in Filter.atTop, ∀ w ∈ basin (x i), b ≤ w) :
    Filter.Tendsto (fun i => upperDensity (basin (x i))) Filter.atTop (nhds 0) := by
  -- every ray point reaches x 0
  have hreach : ∀ i, T^[i] (x i) = x 0 := by
    intro i; induction i with
    | zero => rfl
    | succ i ih => rw [Function.iterate_succ_apply, hray, ih]
  rw [Metric.tendsto_atTop]
  intro δ hδ
  obtain ⟨B0, hB0⟩ := (Metric.tendsto_atTop.1 hε) δ hδ
  set b := max B0 (x 0 + 1)
  obtain ⟨I, hI⟩ := Filter.eventually_atTop.1 (hmin b)
  refine ⟨I, fun i hi => ?_⟩
  have hdown : ∃ k, T^[k] (x i) < b := ⟨i, by rw [hreach]; omega⟩
  have h1 := theoremM_of_FE (hFE b) (hI i hi) hdown
  have h0 : 0 ≤ upperDensity (basin (x i)) := by
    unfold upperDensity
    exact Filter.le_limsup_of_frequently_le (Filter.Frequently.of_forall fun N => cnt_nonneg _ _)
      (bdd_above _)
  have h2 := hB0 b (le_max_left _ _)
  rw [Real.dist_eq, sub_zero] at h2 ⊢
  rw [abs_of_nonneg h0]
  have := le_abs_self (ε b)
  linarith

/-- **Feeder bound from FE, for any monotone density.** If every pruned entrance set at barrier `b`
and the set `above b` (orbits never below `b`) have `δ ≤ ε b`, then every tree all of whose members
exceed `M` has `δ ≤ ε (M+1)`. This is exactly the hypothesis `hfeed` of the Architect's
`noFatRay_of_feeder` / `N_iff_finite_of_P_feeder` (Feeder.lean). -/
theorem feeder_of_FE (δ : Set ℕ → ℝ) (hmono : Monotone δ) (ε : ℕ → ℝ)
    (hFE : ∀ b p, δ (pruned b p) ≤ ε b) (hA : ∀ b, δ (above b) ≤ ε b) :
    ∀ M z, (∀ n ∈ basin z, M < n) → δ (basin z) ≤ ε (M + 1) := by
  intro M z hz
  have hz' : ∀ w ∈ basin z, M + 1 ≤ w := fun w hw => hz w hw
  by_cases hdown : ∃ k, T^[k] z < M + 1
  · obtain ⟨p, hp⟩ := exists_entersAt hdown
    exact (hmono (basin_subset_pruned hz' hp)).trans (hFE _ p)
  · push Not at hdown
    have hsub : basin z ⊆ above (M + 1) := by
      intro n hn j
      obtain ⟨k, hk⟩ := hn
      by_cases hjk : j ≤ k
      · exact hz' _ (iterate_mem_basin hk hjk)
      · have : T^[j] n = T^[j - k] z := by
          rw [← hk, ← Function.iterate_add_apply, Nat.sub_add_cancel (by omega)]
        rw [this]; exact hdown _
    exact (hmono hsub).trans (hA (M + 1))

/-- **(P) + FE + Tao-type `above` bound, in log density ⇒ ((N) ⟺ no divergent orbit).** -/
theorem N_iff_finite_of_P_FE_log
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a))
    (ε : ℕ → ℝ) (hε : Filter.Tendsto ε Filter.atTop (nhds 0))
    (hFE : ∀ b p, upperLogDensity (pruned b p) ≤ ε b)
    (hA : ∀ b, upperLogDensity (above b) ≤ ε b) :
    Filter.Tendsto (fun a => lowerDensity (basin a)) Filter.atTop (nhds 0) ↔
      ∀ n, (orbit n).Finite :=
  N_iff_finite_of_P_logFeeder hP (fun M => ε (M + 1))
    (hε.comp (Filter.tendsto_add_atTop_nat 1))
    (feeder_of_FE upperLogDensity upperLogDensity_mono ε hFE hA)

end Ouroboros.Collatz
