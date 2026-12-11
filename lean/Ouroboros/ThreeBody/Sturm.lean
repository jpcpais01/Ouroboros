import Mathlib

/-!
# A Sturm comparison lemma on a closed window

ARCHITECT, session 20261211-three-body-ii (T009; moved here at T013).  No three-body content.

* `sturm_pos_aux` : a positive solution of `y'' = -Ω² y` with `ω² ≤ Ω²` cannot live on a closed window of
  length `π/ω`.
* `sturm_window` : if `y'' = -Ω² y` on the closed window `[a, a + π/ω]` and `ω² ≤ Ω²` there, then `y` has a
  zero in the window.  Proof: the Wronskian with `sin (ω (t - a))`, and the mean value theorem.
-/

open Real Set

namespace Ouroboros.ThreeBody.Sturm

/-- A positive solution of `y'' = -Ω² y` with `ω² ≤ Ω²` cannot live on a closed window of length `π/ω`. -/
theorem sturm_pos_aux {y y' Ω2 : ℝ → ℝ} {a ω : ℝ} (hω : 0 < ω)
    (hy : ∀ t ∈ Icc a (a + π / ω), HasDerivAt y (y' t) t)
    (hy' : ∀ t ∈ Icc a (a + π / ω), HasDerivAt y' (-(Ω2 t) * y t) t)
    (hΩ : ∀ t ∈ Icc a (a + π / ω), ω ^ 2 ≤ Ω2 t)
    (hpos : ∀ t ∈ Icc a (a + π / ω), 0 < y t) : False := by
  have hπω : 0 < π / ω := div_pos pi_pos hω
  have hab : a < a + π / ω := by linarith
  have hωb : ω * (a + π / ω - a) = π := by
    field_simp
    ring
  let W : ℝ → ℝ := fun t => y' t * sin (ω * (t - a)) - ω * y t * cos (ω * (t - a))
  let W' : ℝ → ℝ := fun t => -(Ω2 t - ω ^ 2) * y t * sin (ω * (t - a))
  have hW : ∀ t ∈ Icc a (a + π / ω), HasDerivAt W (W' t) t := by
    intro t ht
    have h1 : HasDerivAt (fun s : ℝ => ω * (s - a)) ω t := by
      simpa using ((hasDerivAt_id t).sub_const a).const_mul ω
    have hs := h1.sin
    have hc := h1.cos
    have h := ((hy' t ht).mul hs).sub (((hy t ht).const_mul ω).mul hc)
    convert h using 1
    simp only [W']
    ring
  have hcont : ContinuousOn W (Icc a (a + π / ω)) :=
    fun t ht => (hW t ht).continuousAt.continuousWithinAt
  obtain ⟨c, hc, hceq⟩ := exists_hasDerivAt_eq_slope W W' hab hcont
    (fun x hx => hW x (Ioo_subset_Icc_self hx))
  have hcI : c ∈ Icc a (a + π / ω) := Ioo_subset_Icc_self hc
  have hWa : W a = -(ω * y a) := by simp [W]
  have hWb : W (a + π / ω) = ω * y (a + π / ω) := by
    simp only [W]
    rw [hωb]
    simp
  have hya := hpos a (left_mem_Icc.mpr hab.le)
  have hyb := hpos _ (right_mem_Icc.mpr hab.le)
  have hslope : 0 < (W (a + π / ω) - W a) / (a + π / ω - a) := by
    apply div_pos
    · rw [hWa, hWb]; nlinarith [mul_pos hω hya, mul_pos hω hyb]
    · linarith
  have hsin : 0 ≤ sin (ω * (c - a)) := by
    apply sin_nonneg_of_nonneg_of_le_pi
    · exact mul_nonneg hω.le (by linarith [hc.1])
    · calc ω * (c - a) ≤ ω * (a + π / ω - a) :=
            mul_le_mul_of_nonneg_left (by linarith [hc.2]) hω.le
        _ = π := hωb
  have hW'c : W' c ≤ 0 := by
    have h1 : 0 ≤ Ω2 c - ω ^ 2 := by linarith [hΩ c hcI]
    have h2 : 0 ≤ (Ω2 c - ω ^ 2) * y c * sin (ω * (c - a)) :=
      mul_nonneg (mul_nonneg h1 (hpos c hcI).le) hsin
    simp only [W']
    linarith
  rw [hceq] at hW'c
  linarith

/-- **Sturm window lemma.** If `y'' = -Ω² y` on `[a, a + π/ω]` with `ω² ≤ Ω²` there (`ω > 0`),
then `y` vanishes somewhere in `[a, a + π/ω]`. -/
theorem sturm_window {y y' Ω2 : ℝ → ℝ} {a ω : ℝ} (hω : 0 < ω)
    (hy : ∀ t ∈ Icc a (a + π / ω), HasDerivAt y (y' t) t)
    (hy' : ∀ t ∈ Icc a (a + π / ω), HasDerivAt y' (-(Ω2 t) * y t) t)
    (hΩ : ∀ t ∈ Icc a (a + π / ω), ω ^ 2 ≤ Ω2 t) :
    ∃ t ∈ Icc a (a + π / ω), y t = 0 := by
  by_contra hne
  push Not at hne
  have hπω : 0 < π / ω := div_pos pi_pos hω
  have hab : a ≤ a + π / ω := by linarith
  have hcont : ContinuousOn y (Icc a (a + π / ω)) :=
    fun t ht => (hy t ht).continuousAt.continuousWithinAt
  -- constant sign, by the intermediate value theorem
  have sign : (∀ t ∈ Icc a (a + π / ω), 0 < y t) ∨ (∀ t ∈ Icc a (a + π / ω), y t < 0) := by
    rcases lt_or_gt_of_ne (hne a (left_mem_Icc.mpr hab)) with ha | ha
    · right
      intro t ht
      by_contra hcon
      have hyt : 0 < y t := lt_of_le_of_ne (not_lt.mp hcon) (Ne.symm (hne t ht))
      have hsub : Icc a t ⊆ Icc a (a + π / ω) := Icc_subset_Icc le_rfl ht.2
      obtain ⟨s, hs, hs0⟩ := intermediate_value_Icc ht.1 (hcont.mono hsub) ⟨ha.le, hyt.le⟩
      exact hne s (hsub hs) hs0
    · left
      intro t ht
      by_contra hcon
      have hyt : y t < 0 := lt_of_le_of_ne (not_lt.mp hcon) (hne t ht)
      have hsub : Icc a t ⊆ Icc a (a + π / ω) := Icc_subset_Icc le_rfl ht.2
      obtain ⟨s, hs, hs0⟩ := intermediate_value_Icc' ht.1 (hcont.mono hsub) ⟨hyt.le, ha.le⟩
      exact hne s (hsub hs) hs0
  rcases sign with hpos | hneg
  · exact sturm_pos_aux hω hy hy' hΩ hpos
  · refine sturm_pos_aux (y := fun t => -y t) (y' := fun t => -y' t) (Ω2 := Ω2) hω
      (fun t ht => (hy t ht).neg) (fun t ht => ?_) hΩ (fun t ht => by simpa using hneg t ht)
    have h := (hy' t ht).neg
    convert h using 1
    ring

end Ouroboros.ThreeBody.Sturm
