import Ouroboros.ThreeBody.Clock

/-!
SKEPTIC T020 (session 20261211-three-body-ii): a usability test of ARCHITECT's `syzygy_clock_explicit` (T013).

The form in which the clock is *used* (for `T ≤ n · T₁` on periodic orbits) is the contrapositive on an arbitrary
interval: a collision-free solution with `P = 0`, `L = 0`, `E < 0` cannot stay off the syzygy set on an open
interval longer than `T₁ = clockTime m E`.  It follows from the window theorem alone, with no new analysis.
-/

open Real Set

namespace Ouroboros.ThreeBody.Newton

theorem IsNewton.mono {m : Fin 3 → ℝ} {q v : ℝ → Fin 3 → ℂ} {J K : Set ℝ}
    (h : IsNewton m q v J) (hKJ : K ⊆ J) : IsNewton m q v K :=
  ⟨fun t ht => h.dq t (hKJ ht), fun t ht => h.dv t (hKJ ht), fun t ht => h.noColl t (hKJ ht)⟩

/-- **Gap form of the syzygy clock.**  If a collision-free solution on `[a, b]` with zero momentum, zero
angular momentum and energy `E < 0` (read at time `a`) has no syzygy in the open interval `(a, b)`, then
`b - a ≤ √2 π Σ(m) |E|^{-3/2}`. -/
theorem syzygy_gap_le {m : Fin 3 → ℝ} {q v : ℝ → Fin 3 → ℂ} {a b E : ℝ}
    (hm : ∀ i, 0 < m i) (hE : E < 0)
    (hN : IsNewton m q v (Icc a b))
    (hP : linMom m (v a) = 0) (hL : angMom m (q a) (v a) = 0) (hEn : energy m (q a) (v a) = E)
    (hno : ∀ t ∈ Ioo a b, area (q t) ≠ 0) :
    b - a ≤ clockTime m E := by
  by_contra hlt
  push Not at hlt
  have hTpos : 0 < clockTime m E := by
    have hc := clockConst_pos hm
    have hpow : 0 < (-E) ^ (3 / 2 : ℝ) := Real.rpow_pos_of_pos (by linarith) _
    unfold clockTime
    positivity
  set T := clockTime m E with hT
  set a' := a + (b - a - T) / 2 with ha'
  have h1 : a < a' := by rw [ha']; linarith
  have h2 : a' + T < b := by rw [ha']; linarith
  have ha'mem : a' ∈ Icc a b := ⟨h1.le, by linarith⟩
  have hsub : Icc a' (a' + T) ⊆ Icc a b := fun t ht => ⟨by linarith [ht.1], by linarith [ht.2]⟩
  have hN' : IsNewton m q v (Icc a' (a' + T)) := hN.mono hsub
  have hP' : linMom m (v a') = 0 := (linMom_const hN a' ha'mem).trans hP
  have hL' : angMom m (q a') (v a') = 0 := (angMom_const hN a' ha'mem).trans hL
  have hEn' : energy m (q a') (v a') = E := (energy_const hN a' ha'mem).trans hEn
  obtain ⟨t, ht, h0⟩ := syzygy_clock_explicit hm hE hN' hP' hL' hEn'
  exact hno t ⟨by linarith [ht.1], by linarith [ht.2]⟩ h0

/-- The same for three unit masses: a syzygy-free open interval has length at most `3π |E|^{-3/2}`. -/
theorem syzygy_gap_le_unit {q v : ℝ → Fin 3 → ℂ} {a b E : ℝ} (hE : E < 0)
    (hN : IsNewton (fun _ => 1) q v (Icc a b))
    (hP : linMom (fun _ => 1) (v a) = 0) (hL : angMom (fun _ => 1) (q a) (v a) = 0)
    (hEn : energy (fun _ => 1) (q a) (v a) = E)
    (hno : ∀ t ∈ Ioo a b, area (q t) ≠ 0) :
    b - a ≤ 3 * π / (-E) ^ (3 / 2 : ℝ) := by
  rw [← clockTime_one]
  exact syzygy_gap_le (fun _ => one_pos) hE hN hP hL hEn hno

end Ouroboros.ThreeBody.Newton
