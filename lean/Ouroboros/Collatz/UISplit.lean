import Mathlib

/-!
# The (UI') ⇐ (UI of f) + (LA) split (Heretic, session 20261210-collatz-iii, T015)

Under the joint law `μ` of (residue, length), the conditional density factors as
`g_{m,S}(Y) = f(Y) ρ(Y,S)` with `ρ = P(S|Y)/P(S)`; the averaged UI tail `E_s ∫_{g_s>t} g_s`
is `μ {t < f ρ}`, which splits by a union bound (`tail_mul_le`). `tail_add_subset` is the
elementary "`h ≤ u + e`" perturbation step.
-/

open MeasureTheory

namespace Ouroboros.Collatz

theorem tail_mul_le {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) (f ρ : Ω → ℝ)
    (hf : ∀ ω, 0 ≤ f ω) (t M : ℝ) (hM : 0 < M) :
    μ {ω | t < f ω * ρ ω} ≤ μ {ω | t / M < f ω} + μ {ω | M < ρ ω} := by
  refine le_trans (measure_mono ?_) (measure_union_le _ _)
  intro ω hω
  simp only [Set.mem_setOf_eq, Set.mem_union] at hω ⊢
  by_contra h
  push Not at h
  obtain ⟨h1, h2⟩ := h
  have : f ω * ρ ω ≤ t := by
    calc f ω * ρ ω ≤ f ω * M := mul_le_mul_of_nonneg_left h2 (hf ω)
      _ ≤ t / M * M := mul_le_mul_of_nonneg_right h1 hM.le
      _ = t := by field_simp
  linarith

theorem tail_add_subset {Ω : Type*} (h u e : Ω → ℝ) (hle : ∀ ω, h ω ≤ u ω + e ω) (t : ℝ) :
    {ω | t < h ω} ⊆ {ω | t / 2 < u ω} ∪ {ω | t / 2 < e ω} := by
  intro ω hω
  simp only [Set.mem_setOf_eq, Set.mem_union] at hω ⊢
  by_contra hc
  push Not at hc
  linarith [hle ω, hc.1, hc.2]

end Ouroboros.Collatz
