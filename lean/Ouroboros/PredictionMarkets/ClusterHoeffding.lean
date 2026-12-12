import Mathlib

/-!
# Clustered Hoeffding: a valid test for "net edge > 0" with effective sample size `(Σ w)² / Σ w²`
(session 20261212-prediction-markets, ARCHITECT T009)

Clusters (events) `g ∈ s` have independent net profits `X g` (cluster sums), `X g ∈ [a g, b g]` with range
`w g = b g - a g` (a cluster of `n_g` contracts, each with net profit in an interval of length 1, has
`w g ≤ n_g`).  No assumption is made on the dependence of the markets INSIDE a cluster.

* `cluster_hoeffding`   : `P(Σ (X g - E X g) ≥ ε) ≤ exp(-2 ε² / Σ w²)`;
* `cluster_test_valid`  : if `Σ E X g ≤ 0` (the null "no net edge") then `P(Σ X g ≥ t) ≤ exp(-2 t²/Σ w²)`;
                           reject at level `α` when `Σ X g ≥ sqrt(Σ w² · log(1/α) / 2)`;
* `neff_le_card`        : `N_eff := (Σ w)²/Σ w² ≤ #clusters` (Cauchy–Schwarz), `= #clusters` for equal ranges.
The independence of clusters (distinct events) is a HYPOTHESIS here; the transcript discusses when it fails
(same-day shocks) and what to do (blocks by resolution week, or the e-process test).
-/

open MeasureTheory ProbabilityTheory Finset Real
open scoped NNReal

namespace Ouroboros.PredictionMarkets

variable {Ω ι : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]

/-- **Hoeffding for independent cluster sums with the effective sample size `(Σ w)²/Σ w²`.** -/
theorem cluster_hoeffding {X : ι → Ω → ℝ} (hind : iIndepFun X μ) (s : Finset ι) {a b : ι → ℝ}
    (hm : ∀ i ∈ s, AEMeasurable (X i) μ) (hb : ∀ i ∈ s, ∀ᵐ ω ∂μ, X i ω ∈ Set.Icc (a i) (b i))
    {ε : ℝ} (hε : 0 ≤ ε) :
    μ.real {ω | ε ≤ ∑ i ∈ s, (X i ω - μ[X i])} ≤ exp (-2 * ε ^ 2 / ∑ i ∈ s, (b i - a i) ^ 2) := by
  have hY : iIndepFun (fun i ω => X i ω - μ[X i]) μ := by
    have := hind.comp (fun i x => x - μ[X i]) (fun i => measurable_id.sub_const _)
    exact this
  have hsub : ∀ i ∈ s, HasSubgaussianMGF (fun ω => X i ω - μ[X i]) ((‖b i - a i‖₊ / 2) ^ 2) μ :=
    fun i hi => hasSubgaussianMGF_of_mem_Icc (hm i hi) (hb i hi)
  have h := HasSubgaussianMGF.measure_sum_ge_le_of_iIndepFun hY hsub hε
  have hc : ∑ i ∈ s, (((‖b i - a i‖₊ / 2) ^ 2 : ℝ≥0) : ℝ) = (∑ i ∈ s, (b i - a i) ^ 2) / 4 := by
    rw [Finset.sum_div]
    apply Finset.sum_congr rfl
    intro i _
    push_cast
    rw [Real.norm_eq_abs, div_pow, sq_abs]; norm_num
  refine le_trans h (le_of_eq ?_)
  congr 1
  push_cast at hc ⊢
  rw [hc]
  by_cases h0 : ∑ i ∈ s, (b i - a i) ^ 2 = 0
  · simp [h0]
  · field_simp
    ring

/-- **A valid one-sided test of "no net edge" under arbitrary dependence inside clusters.** -/
theorem cluster_test_valid {X : ι → Ω → ℝ} (hind : iIndepFun X μ) (s : Finset ι) {a b : ι → ℝ}
    (hm : ∀ i ∈ s, AEMeasurable (X i) μ) (hb : ∀ i ∈ s, ∀ᵐ ω ∂μ, X i ω ∈ Set.Icc (a i) (b i))
    (hnull : ∑ i ∈ s, μ[X i] ≤ 0) {t : ℝ} (ht : 0 ≤ t) :
    μ.real {ω | t ≤ ∑ i ∈ s, X i ω} ≤ exp (-2 * t ^ 2 / ∑ i ∈ s, (b i - a i) ^ 2) := by
  refine le_trans (measureReal_mono ?_) (cluster_hoeffding hind s hm hb ht)
  intro ω hω
  simp only [Set.mem_ofPred_eq] at hω ⊢
  rw [Finset.sum_sub_distrib]
  linarith

/-- Effective sample size `N_eff = (Σ w)² / Σ w²` never exceeds the number of clusters. -/
theorem neff_le_card (s : Finset ι) (w : ι → ℝ) (hpos : ∃ i ∈ s, w i ≠ 0) :
    (∑ i ∈ s, w i) ^ 2 / ∑ i ∈ s, w i ^ 2 ≤ (s.card : ℝ) := by
  have hq : 0 < ∑ i ∈ s, w i ^ 2 := by
    obtain ⟨j, hj, hwj⟩ := hpos
    exact Finset.sum_pos' (fun i _ => sq_nonneg _) ⟨j, hj, by positivity⟩
  rw [div_le_iff₀ hq]
  have := Finset.sum_mul_sq_le_sq_mul_sq s (fun _ => (1 : ℝ)) w
  simpa [mul_comm] using this

end Ouroboros.PredictionMarkets
