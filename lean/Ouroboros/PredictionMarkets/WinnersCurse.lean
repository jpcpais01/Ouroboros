import Mathlib

/-!
# Winner's curse: the price of a search over `K` rules
(session 20261212-prediction-markets, ARCHITECT T009)

If the estimation errors `ε k = μ̂_k - μ_k` of `K` candidate rules are each sub-Gaussian with variance proxy `c`
(for instance `c = σ²/n_eff`), then the in-sample maximum overshoots the best true edge by at most
`sqrt (2 c log K)` in expectation, whatever the dependence between the rules:

  `E[max_k μ̂_k] ≤ max_k μ_k + sqrt (2 c log K)`.

`winners_curse` is the statement about the errors; `winners_curse_estimates` is the translation.
Sharp (up to constants) for independent Gaussians; for NESTED families (thresholds) the true price is
much smaller (`~ sqrt(2 log log n)`), which is a separate, unproven-here statement.
-/

open MeasureTheory ProbabilityTheory Finset Real
open scoped NNReal

namespace Ouroboros.PredictionMarkets

/-- Elementary optimisation: `E ≤ L/t + c t/2` for all `t > 0` forces `E ≤ sqrt (2 c L)`. -/
theorem le_sqrt_of_forall {E L c : ℝ} (hL : 0 ≤ L) (hc : 0 ≤ c)
    (h : ∀ t : ℝ, 0 < t → E ≤ L / t + c * t / 2) : E ≤ Real.sqrt (2 * c * L) := by
  by_contra hcon
  push Not at hcon
  have hR : 0 ≤ Real.sqrt (2 * c * L) := Real.sqrt_nonneg _
  rcases eq_or_lt_of_le hc with hc0 | hcpos
  · -- c = 0 : E ≤ L / t for all t, hence E ≤ 0
    subst hc0
    have : Real.sqrt (2 * 0 * L) = 0 := by simp
    rw [this] at hcon
    have := h (L / E + 1) (by positivity)
    have hE : 0 < E := hcon
    have h1 : E ≤ L / (L / E + 1) + 0 * (L / E + 1) / 2 := this
    rw [zero_mul, zero_div, add_zero] at h1
    have h2 : L / (L / E + 1) < E := by
      rw [div_lt_iff₀ (by positivity)]
      have : L / E * E = L := by field_simp
      nlinarith
    linarith
  · rcases eq_or_lt_of_le hL with hL0 | hLpos
    · subst hL0
      have : Real.sqrt (2 * c * 0) = 0 := by simp
      rw [this] at hcon
      have hE : 0 < E := hcon
      have := h (E / c) (by positivity)
      have h1 : E ≤ 0 / (E / c) + c * (E / c) / 2 := this
      have : c * (E / c) = E := by field_simp
      rw [this, zero_div] at h1
      linarith
    · have ht : 0 < Real.sqrt (2 * L / c) := Real.sqrt_pos.mpr (by positivity)
      have h1 := h _ ht
      have e1 : L / Real.sqrt (2 * L / c) + c * Real.sqrt (2 * L / c) / 2 = Real.sqrt (2 * c * L) := by
        have hs : Real.sqrt (2 * L / c) ^ 2 = 2 * L / c := Real.sq_sqrt (by positivity)
        have hs2 : Real.sqrt (2 * c * L) ^ 2 = 2 * c * L := Real.sq_sqrt (by positivity)
        have hp : 0 < Real.sqrt (2 * c * L) := Real.sqrt_pos.mpr (by positivity)
        set u := Real.sqrt (2 * L / c)
        set v := Real.sqrt (2 * c * L)
        have huv : v = c * u := by
          have : (c * u) ^ 2 = v ^ 2 := by rw [mul_pow, hs, hs2]; field_simp
          have hcu : 0 ≤ c * u := by positivity
          nlinarith [sq_nonneg (c * u - v), sq_nonneg (c * u + v), hp, hcu]
        rw [huv]
        have : L = c * u ^ 2 / 2 := by
          have : 2 * L = c * u ^ 2 := by rw [hs]; field_simp
          linarith
        rw [this]; field_simp; ring
      linarith

variable {Ω ι : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]

theorem measurable_sup'_fun [Fintype ι] [Nonempty ι] {g : ι → Ω → ℝ}
    (hm : ∀ k, Measurable (g k)) :
    Measurable (fun ω => Finset.univ.sup' Finset.univ_nonempty fun k => g k ω) := by
  have := Finset.measurable_sup' (s := (Finset.univ : Finset ι)) Finset.univ_nonempty
    (f := g) (fun k _ => hm k)
  convert this using 1
  ext ω; simp [Finset.sup'_apply]

/-- The pointwise maximum of finitely many integrable measurable functions is integrable. -/
theorem integrable_sup'_fun [Fintype ι] [Nonempty ι] {g : ι → Ω → ℝ}
    (hm : ∀ k, Measurable (g k)) (hi : ∀ k, Integrable (g k) μ) :
    Integrable (fun ω => Finset.univ.sup' Finset.univ_nonempty fun k => g k ω) μ := by
  have hmeas := measurable_sup'_fun hm
  refine Integrable.mono' (g := fun ω => ∑ k, |g k ω|)
    (integrable_finsetSum _ (fun k _ => (hi k).abs)) hmeas.aestronglyMeasurable ?_
  refine ae_of_all _ (fun ω => ?_)
  rw [Real.norm_eq_abs, abs_le]
  obtain ⟨k0⟩ := ‹Nonempty ι›
  constructor
  · have h1 : -(|g k0 ω|) ≤ g k0 ω := neg_abs_le _
    have h2 : g k0 ω ≤ (Finset.univ.sup' Finset.univ_nonempty fun k => g k ω) :=
      Finset.le_sup' (fun k => g k ω) (Finset.mem_univ k0)
    have h3 : |g k0 ω| ≤ ∑ k, |g k ω| :=
      Finset.single_le_sum (f := fun k => |g k ω|) (fun k _ => abs_nonneg _) (Finset.mem_univ k0)
    linarith
  · obtain ⟨k1, _, hk1⟩ := Finset.exists_mem_eq_sup' Finset.univ_nonempty (fun k => g k ω)
    have h2 : (Finset.univ.sup' Finset.univ_nonempty fun k => g k ω) = g k1 ω := hk1
    have h3 : |g k1 ω| ≤ ∑ k, |g k ω| :=
      Finset.single_le_sum (f := fun k => |g k ω|) (fun k _ => abs_nonneg _) (Finset.mem_univ k1)
    have := le_abs_self (g k1 ω)
    linarith

/-- **Winner's curse bound.**  `K = card ι` errors, each `c`-sub-Gaussian (no independence needed):
`E[max_k ε_k] ≤ sqrt (2 c log K)`. -/
theorem winners_curse [Fintype ι] [Nonempty ι] {ε : ι → Ω → ℝ} {c : ℝ≥0}
    (hmeas : ∀ k, Measurable (ε k)) (hsub : ∀ k, HasSubgaussianMGF (ε k) c μ) :
    ∫ ω, (Finset.univ.sup' Finset.univ_nonempty fun k => ε k ω) ∂μ
      ≤ Real.sqrt (2 * c * Real.log (Fintype.card ι)) := by
  have hint : ∀ k, Integrable (ε k) μ := fun k => (hsub k).integrable
  have hMint := integrable_sup'_fun hmeas hint
  set M : Ω → ℝ := fun ω => Finset.univ.sup' Finset.univ_nonempty fun k => ε k ω with hM
  have hMmeas : Measurable M := measurable_sup'_fun hmeas
  have hK : (1 : ℝ) ≤ Fintype.card ι := by exact_mod_cast Fintype.card_pos
  have hL : 0 ≤ Real.log (Fintype.card ι) := Real.log_nonneg hK
  refine le_sqrt_of_forall hL (by positivity) ?_
  intro t ht
  -- exp (t E M) ≤ E exp (t M) ≤ Σ_k E exp (t ε_k) ≤ K exp (c t²/2)
  have hexp_int : ∀ k, Integrable (fun ω => Real.exp (t * ε k ω)) μ :=
    fun k => (hsub k).integrable_exp_mul t
  have hbound : ∀ ω, Real.exp (t * M ω) ≤ ∑ k, Real.exp (t * ε k ω) := by
    intro ω
    obtain ⟨k1, _, hk1⟩ := Finset.exists_mem_eq_sup' Finset.univ_nonempty (fun k => ε k ω)
    have h2 : M ω = ε k1 ω := hk1
    rw [h2]
    exact Finset.single_le_sum (f := fun k => Real.exp (t * ε k ω)) (fun k _ => (Real.exp_pos _).le)
      (Finset.mem_univ k1)
  have hexpM_meas : Measurable (fun ω => Real.exp (t * M ω)) :=
    Real.measurable_exp.comp (hMmeas.const_mul t)
  have hexpM_int : Integrable (fun ω => Real.exp (t * M ω)) μ := by
    refine Integrable.mono' (g := fun ω => ∑ k, Real.exp (t * ε k ω))
      (integrable_finsetSum _ (fun k _ => hexp_int k))
      hexpM_meas.aestronglyMeasurable (ae_of_all _ fun ω => ?_)
    rw [Real.norm_eq_abs, abs_of_pos (Real.exp_pos _)]
    exact hbound ω
  have jensen : Real.exp (t * ∫ ω, M ω ∂μ) ≤ ∫ ω, Real.exp (t * M ω) ∂μ := by
    have := (convexOn_exp).map_integral_le (μ := μ) (f := fun ω => t * M ω) (g := Real.exp)
      Real.continuous_exp.continuousOn isClosed_univ (ae_of_all _ fun _ => Set.mem_univ _)
      (hMint.const_mul t) hexpM_int
    simpa [integral_const_mul] using this
  have h1 : ∫ ω, Real.exp (t * M ω) ∂μ ≤ ∑ k, ∫ ω, Real.exp (t * ε k ω) ∂μ := by
    rw [← integral_finsetSum _ (fun k _ => hexp_int k)]
    exact integral_mono hexpM_int (integrable_finsetSum _ (fun k _ => hexp_int k)) hbound
  have h2 : ∀ k, ∫ ω, Real.exp (t * ε k ω) ∂μ ≤ Real.exp (c * t ^ 2 / 2) := by
    intro k
    have := (hsub k).mgf_le t
    simpa [mgf] using this
  have h3 : ∑ k, ∫ ω, Real.exp (t * ε k ω) ∂μ ≤ Fintype.card ι * Real.exp (c * t ^ 2 / 2) := by
    calc _ ≤ ∑ _k : ι, Real.exp (c * t ^ 2 / 2) := Finset.sum_le_sum (fun k _ => h2 k)
      _ = _ := by simp
  have h4 : Real.exp (t * ∫ ω, M ω ∂μ) ≤ Fintype.card ι * Real.exp (c * t ^ 2 / 2) :=
    jensen.trans (h1.trans h3)
  have hKpos : (0 : ℝ) < Fintype.card ι := lt_of_lt_of_le one_pos hK
  have h5 : t * ∫ ω, M ω ∂μ ≤ Real.log (Fintype.card ι) + c * t ^ 2 / 2 := by
    have := Real.log_le_log (Real.exp_pos _) h4
    rwa [Real.log_exp, Real.log_mul hKpos.ne' (Real.exp_pos _).ne', Real.log_exp] at this
  rw [← sub_nonneg]
  have e : Real.log (Fintype.card ι) / t + c * t / 2 - ∫ ω, M ω ∂μ
      = (Real.log (Fintype.card ι) + c * t ^ 2 / 2 - t * ∫ ω, M ω ∂μ) / t := by
    field_simp
  rw [e]
  exact div_nonneg (by linarith) ht.le

/-- Translation: `K` rules with true edges `m k` and estimates `m k + ε k`: the expected best in-sample
edge exceeds the best true edge by at most `sqrt (2 c log K)`. -/
theorem winners_curse_estimates [Fintype ι] [Nonempty ι] {ε : ι → Ω → ℝ} {c : ℝ≥0} {m : ι → ℝ}
    (hmeas : ∀ k, Measurable (ε k)) (hsub : ∀ k, HasSubgaussianMGF (ε k) c μ) :
    ∫ ω, (Finset.univ.sup' Finset.univ_nonempty fun k => m k + ε k ω) ∂μ
      ≤ (Finset.univ.sup' Finset.univ_nonempty m) + Real.sqrt (2 * c * Real.log (Fintype.card ι)) := by
  have hw := winners_curse (μ := μ) hmeas hsub
  have hMint := integrable_sup'_fun (μ := μ) hmeas (fun k => (hsub k).integrable)
  have hLint := integrable_sup'_fun (μ := μ) (g := fun k ω => m k + ε k ω)
    (fun k => (hmeas k).const_add _) (fun k => (integrable_const (m k)).add (hsub k).integrable)
  have hpt : ∀ ω, (Finset.univ.sup' Finset.univ_nonempty fun k => m k + ε k ω)
      ≤ (Finset.univ.sup' Finset.univ_nonempty m) + (Finset.univ.sup' Finset.univ_nonempty fun k => ε k ω) := by
    intro ω
    apply Finset.sup'_le
    intro k _
    exact add_le_add (Finset.le_sup' m (Finset.mem_univ k)) (Finset.le_sup' (fun k => ε k ω) (Finset.mem_univ k))
  calc ∫ ω, (Finset.univ.sup' Finset.univ_nonempty fun k => m k + ε k ω) ∂μ
      ≤ ∫ ω, ((Finset.univ.sup' Finset.univ_nonempty m)
          + (Finset.univ.sup' Finset.univ_nonempty fun k => ε k ω)) ∂μ :=
        integral_mono hLint ((integrable_const _).add hMint) hpt
    _ = (Finset.univ.sup' Finset.univ_nonempty m)
          + ∫ ω, (Finset.univ.sup' Finset.univ_nonempty fun k => ε k ω) ∂μ := by
        rw [integral_add (integrable_const _) hMint]; simp
    _ ≤ _ := by linarith

end Ouroboros.PredictionMarkets
