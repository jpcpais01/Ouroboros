import Mathlib
open MeasureTheory

/-- HERETIC T011.  The reduction (UI') <= (UI of f) + (LA).
Under the joint law `μ` of (residue, length), the conditional density of the residue given the
length factors as `g_{m,S}(Y) = f(Y) * ρ(Y,S)`, where `f` is the unconditioned density and
`ρ = P(S|Y)/P(S)` is the joint density w.r.t. the product of marginals.  The averaged UI tail
`E_s ∫_{g_s>t} g_s` equals `μ {t < f * ρ}`, and this splits by a union bound. -/
theorem tail_mul_le {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) (f ρ : Ω → ℝ)
    (hf : ∀ ω, 0 ≤ f ω) (t M : ℝ) (hM : 0 < M) :
    μ {ω | t < f ω * ρ ω} ≤ μ {ω | t / M < f ω} + μ {ω | M < ρ ω} := by
  refine le_trans (measure_mono ?_) (measure_union_le _ _)
  intro ω hω
  simp only [Set.mem_setOf_eq, Set.mem_union] at hω ⊢
  by_contra h
  push_neg at h
  obtain ⟨h1, h2⟩ := h
  have : f ω * ρ ω ≤ t := by
    calc f ω * ρ ω ≤ f ω * M := mul_le_mul_of_nonneg_left h2 (hf ω)
      _ ≤ t / M * M := mul_le_mul_of_nonneg_right h1 hM.le
      _ = t := by field_simp
  linarith

/-- Size-biased form: for a probability density `h ≥ 0` w.r.t. `ν`, `∫_{h>t} h dν` is the
`h ν`-mass of `{h > t}`; we record the elementary bound used for the "+ error" step:
if `h ≤ u + e` pointwise with `u, e ≥ 0`, then `{h > t} ⊆ {u > t/2} ∪ {e > t/2}`. -/
theorem tail_add_subset {Ω : Type*} (h u e : Ω → ℝ) (hle : ∀ ω, h ω ≤ u ω + e ω) (t : ℝ) :
    {ω | t < h ω} ⊆ {ω | t / 2 < u ω} ∪ {ω | t / 2 < e ω} := by
  intro ω hω
  simp only [Set.mem_setOf_eq, Set.mem_union] at hω ⊢
  by_contra hc
  push_neg at hc
  linarith [hle ω, hc.1, hc.2]
