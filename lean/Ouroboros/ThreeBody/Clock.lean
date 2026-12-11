import Ouroboros.ThreeBody.Newton
import Ouroboros.ThreeBody.Sturm

/-!
# The syzygy clock (Tsygvintsev's theorem), all masses

ARCHITECT, session 20261211-three-body-ii (T013).

The theorem is A. Tsygvintsev's (*On the existence of syzygies in the three-body problem*, Nonlinearity 36
(2023) 6827-6838, Theorem 2.1; found for the council by SCHOLAR T010).  This file is a formalisation of it by
his route, `δ = √Δ`; the council's own route `y = Δ/√I` (SCHOLAR T006, SKEPTIC T007, HERETIC T008, scalar core
by CRAFTSMAN T012) gives the same constant for equal masses and a weaker one otherwise.

Notation: `Δ = area q`, `Δ̇ = areaDot q v`, `Δ₂ = area v`, `Q = stiffness m q`, `U = potential m q`,
`Σ = clockConst m`, `M L_c = relAngMom m q v`.

## Algebra (no dynamics)
* `disc_le_relAngMom_sq`        : `m₀ m₁ m₂ M (4 Δ Δ₂ - Δ̇²) ≤ (M L_c)²` for every state.
* `four_area_mul_le_areaDot_sq` : `4 Δ Δ₂ ≤ Δ̇²` when `L_c = 0` (Tsygvintsev's inequality).
* `potential_cube_le`           : `U³ ≤ Σ² Q` (his Lemma 2.1, Hölder).

## Analysis
* `sqrt_oscillator`, `sqrt_clock` : scalar functions with `D'' = -Q D + 2 D₂`, `4 D D₂ ≤ D'²`, `2ω² ≤ Q` on
  `[a, a + π/ω]` vanish somewhere in that window (through `Sturm.sturm_pos_aux`).

## The three-body theorem
* `sqrt_area_oscillator`       : along a solution, where `Δ > 0`: `(√Δ)'' = -Ω² √Δ`, `Ω² = areaFreq`.
* `potential_cube_le_areaFreq` : `U³ ≤ 2 Σ² Ω²` when `L_c = 0`.
* `syzygy_clock_potential`     : `U ≥ h` on the window, `2 Σ² ω² ≤ h³`  ⟹  a syzygy in `[a, a + π/ω]`.
* `syzygy_clock`               : `P = 0`, `L = 0`, `E < 0` at time `a`, `2 Σ² ω² = |E|³`  ⟹  the same.
* `syzygy_clock_explicit`      : the window `[a, a + √2 π Σ |E|^{-3/2}]`.
* `syzygy_clock_unit_masses`   : three unit masses, window `[a, a + 3π |E|^{-3/2}]`.
-/

open Real Set

namespace Ouroboros.ThreeBody.Newton

/-! ### Algebra: the discriminant inequality -/

/-- For a symmetric `2 × 2` matrix `[[p, q], [q, r]]` and a positive semidefinite one `[[s, t], [t, w]]`
(`s > 0`): `tr(M adj S)² ≥ 4 det M det S`. -/
theorem mixed_disc_nonneg {p q r s t w : ℝ} (hs : 0 < s) (hdet : 0 ≤ s * w - t ^ 2) :
    4 * (p * r - q ^ 2) * (s * w - t ^ 2) ≤ (p * w - 2 * q * t + r * s) ^ 2 := by
  have key : s ^ 2 * ((p * w - 2 * q * t + r * s) ^ 2 - 4 * (p * r - q ^ 2) * (s * w - t ^ 2))
      = (s * (r * s - p * w) + 2 * t * (p * t - q * s)) ^ 2
        + 4 * ((s * w - t ^ 2) * (p * t - q * s) ^ 2) := by ring
  have h1 : 0 ≤ s ^ 2 * ((p * w - 2 * q * t + r * s) ^ 2 - 4 * (p * r - q ^ 2) * (s * w - t ^ 2)) := by
    rw [key]
    have := mul_nonneg hdet (sq_nonneg (p * t - q * s))
    positivity
  have h2 := (mul_nonneg_iff_of_pos_left (by positivity : (0 : ℝ) < s ^ 2)).mp h1
  linarith

/-- `M ×` the mass metric of the relative coordinates `(u, v) = (q₁ - q₀, q₂ - q₀)`, as a bilinear form on
the pairs `(x₁, x₂)`, `(y₁, y₂)`. -/
private def gform (m0 m1 m2 x1 x2 y1 y2 : ℝ) : ℝ :=
  m1 * (m0 + m2) * x1 * y1 - m1 * m2 * (x1 * y2 + x2 * y1) + m2 * (m0 + m1) * x2 * y2

/-- **The discriminant inequality in relative coordinates**, for any angular momentum.
`u = q₁ - q₀`, `v = q₂ - q₀`, `a = u̇`, `b = v̇`; `Δ = u ∧ v`, `Δ̇ = a ∧ v + u ∧ b`, `Δ₂ = a ∧ b`:
`m₀ m₁ m₂ M (4 Δ Δ₂ - Δ̇²) ≤ (M L_c)²`. -/
theorem disc_real (m0 m1 m2 u1 u2 v1 v2 a1 a2 b1 b2 : ℝ) (h0 : 0 < m0) (h1 : 0 < m1) (h2 : 0 < m2) :
    m0 * m1 * m2 * (m0 + m1 + m2)
        * (4 * (u1 * v2 - u2 * v1) * (a1 * b2 - a2 * b1) - (a1 * v2 - a2 * v1 + u1 * b2 - u2 * b1) ^ 2)
      ≤ (m0 * m1 * (u1 * a2 - u2 * a1) + m0 * m2 * (v1 * b2 - v2 * b1)
          + m1 * m2 * ((v1 - u1) * (b2 - a2) - (v2 - u2) * (b1 - a1))) ^ 2 := by
  have hP : 0 < m0 * m1 * m2 * (m0 + m1 + m2) := by positivity
  by_cases hD : u1 * v2 - u2 * v1 = 0
  · rw [hD]
    have := mul_nonneg hP.le (sq_nonneg (a1 * v2 - a2 * v1 + u1 * b2 - u2 * b1))
    nlinarith [sq_nonneg (m0 * m1 * (u1 * a2 - u2 * a1) + m0 * m2 * (v1 * b2 - v2 * b1)
          + m1 * m2 * ((v1 - u1) * (b2 - a2) - (v2 - u2) * (b1 - a1)))]
  · have hs : 0 < gform m0 m1 m2 u1 v1 u1 v1 := by
      have e : gform m0 m1 m2 u1 v1 u1 v1
          = m0 * m1 * u1 ^ 2 + m0 * m2 * v1 ^ 2 + m1 * m2 * (v1 - u1) ^ 2 := by
        simp only [gform]; ring
      rw [e]
      by_cases hu : u1 = 0
      · have hv : v1 ≠ 0 := by
          rintro rfl
          exact hD (by rw [hu]; ring)
        positivity
      · positivity
    have hdet : gform m0 m1 m2 u1 v1 u1 v1 * gform m0 m1 m2 u2 v2 u2 v2 - gform m0 m1 m2 u1 v1 u2 v2 ^ 2
        = (u1 * v2 - u2 * v1) ^ 2 * (m0 * m1 * m2 * (m0 + m1 + m2)) := by
      simp only [gform]; ring
    have hE := mixed_disc_nonneg (p := gform m0 m1 m2 a1 b1 u1 v1)
      (q := (gform m0 m1 m2 a1 b1 u2 v2 + gform m0 m1 m2 a2 b2 u1 v1) / 2)
      (r := gform m0 m1 m2 a2 b2 u2 v2) (s := gform m0 m1 m2 u1 v1 u1 v1)
      (t := gform m0 m1 m2 u1 v1 u2 v2) (w := gform m0 m1 m2 u2 v2 u2 v2) hs
      (by rw [hdet]; positivity)
    have hpos : 0 < (u1 * v2 - u2 * v1) ^ 2 * (m0 * m1 * m2 * (m0 + m1 + m2)) := by positivity
    have key : (u1 * v2 - u2 * v1) ^ 2 * (m0 * m1 * m2 * (m0 + m1 + m2))
        * ((m0 * m1 * (u1 * a2 - u2 * a1) + m0 * m2 * (v1 * b2 - v2 * b1)
              + m1 * m2 * ((v1 - u1) * (b2 - a2) - (v2 - u2) * (b1 - a1))) ^ 2
            - m0 * m1 * m2 * (m0 + m1 + m2)
              * (4 * (u1 * v2 - u2 * v1) * (a1 * b2 - a2 * b1)
                  - (a1 * v2 - a2 * v1 + u1 * b2 - u2 * b1) ^ 2))
        = (gform m0 m1 m2 a1 b1 u1 v1 * gform m0 m1 m2 u2 v2 u2 v2
              - 2 * ((gform m0 m1 m2 a1 b1 u2 v2 + gform m0 m1 m2 a2 b2 u1 v1) / 2)
                * gform m0 m1 m2 u1 v1 u2 v2
              + gform m0 m1 m2 a2 b2 u2 v2 * gform m0 m1 m2 u1 v1 u1 v1) ^ 2
          - 4 * (gform m0 m1 m2 a1 b1 u1 v1 * gform m0 m1 m2 a2 b2 u2 v2
              - ((gform m0 m1 m2 a1 b1 u2 v2 + gform m0 m1 m2 a2 b2 u1 v1) / 2) ^ 2)
            * (gform m0 m1 m2 u1 v1 u1 v1 * gform m0 m1 m2 u2 v2 u2 v2
              - gform m0 m1 m2 u1 v1 u2 v2 ^ 2) := by
      simp only [gform]; ring
    have h3 : 0 ≤ (u1 * v2 - u2 * v1) ^ 2 * (m0 * m1 * m2 * (m0 + m1 + m2))
        * ((m0 * m1 * (u1 * a2 - u2 * a1) + m0 * m2 * (v1 * b2 - v2 * b1)
              + m1 * m2 * ((v1 - u1) * (b2 - a2) - (v2 - u2) * (b1 - a1))) ^ 2
            - m0 * m1 * m2 * (m0 + m1 + m2)
              * (4 * (u1 * v2 - u2 * v1) * (a1 * b2 - a2 * b1)
                  - (a1 * v2 - a2 * v1 + u1 * b2 - u2 * b1) ^ 2)) := by
      rw [key]; linarith
    have h4 := (mul_nonneg_iff_of_pos_left hpos).mp h3
    linarith

/-- **Tsygvintsev's inequality with its angular-momentum term** (all positive masses, any state):
`m₀ m₁ m₂ M (4 Δ Δ₂ - Δ̇²) ≤ (M L_c)²`, where `Δ₂ = area v` and `M L_c = relAngMom m q v`. -/
theorem disc_le_relAngMom_sq {m : Fin 3 → ℝ} (hm : ∀ i, 0 < m i) (q v : Fin 3 → ℂ) :
    m 0 * m 1 * m 2 * (m 0 + m 1 + m 2) * (4 * area q * area v - areaDot q v ^ 2)
      ≤ relAngMom m q v ^ 2 := by
  have h := disc_real (m 0) (m 1) (m 2) ((q 1).re - (q 0).re) ((q 1).im - (q 0).im)
    ((q 2).re - (q 0).re) ((q 2).im - (q 0).im) ((v 1).re - (v 0).re) ((v 1).im - (v 0).im)
    ((v 2).re - (v 0).re) ((v 2).im - (v 0).im) (hm 0) (hm 1) (hm 2)
  simp only [area, areaDot, relAngMom, wedge, Complex.sub_re, Complex.sub_im]
  linear_combination h

/-- **Tsygvintsev's inequality**: at zero angular momentum about the centre of mass, `4 Δ Δ₂ ≤ Δ̇²`. -/
theorem four_area_mul_le_areaDot_sq {m : Fin 3 → ℝ} (hm : ∀ i, 0 < m i) {q v : Fin 3 → ℂ}
    (hL : relAngMom m q v = 0) : 4 * area q * area v ≤ areaDot q v ^ 2 := by
  have h := disc_le_relAngMom_sq hm q v
  rw [hL] at h
  have hP : 0 < m 0 * m 1 * m 2 * (m 0 + m 1 + m 2) := by
    have := hm 0; have := hm 1; have := hm 2
    positivity
  by_contra hc
  push Not at hc
  have := mul_pos hP (sub_pos.mpr hc)
  linarith

/-! ### Algebra: the frequency bound `U³ ≤ Σ² Q` -/

/-- Weighted power mean for three terms: `(Σ c y)³ ≤ (Σ c)² Σ c y³`. -/
theorem weighted_power_mean_cubes {c1 c2 c3 y1 y2 y3 : ℝ} (h1 : 0 < c1) (h2 : 0 < c2) (h3 : 0 < c3)
    (k1 : 0 ≤ y1) (k2 : 0 ≤ y2) (k3 : 0 ≤ y3) :
    (c1 * y1 + c2 * y2 + c3 * y3) ^ 3 ≤ (c1 + c2 + c3) ^ 2 * (c1 * y1 ^ 3 + c2 * y2 ^ 3 + c3 * y3 ^ 3) := by
  have hC : 0 < c1 + c2 + c3 := by positivity
  have hS : 0 ≤ c1 * y1 + c2 * y2 + c3 * y3 := by positivity
  have key : (c1 + c2 + c3) * ((c1 + c2 + c3) ^ 2 * (c1 * y1 ^ 3 + c2 * y2 ^ 3 + c3 * y3 ^ 3)
        - (c1 * y1 + c2 * y2 + c3 * y3) ^ 3)
      = c1 * (((c1 + c2 + c3) * y1 - (c1 * y1 + c2 * y2 + c3 * y3)) ^ 2
            * ((c1 + c2 + c3) * y1 + 2 * (c1 * y1 + c2 * y2 + c3 * y3)))
        + c2 * (((c1 + c2 + c3) * y2 - (c1 * y1 + c2 * y2 + c3 * y3)) ^ 2
            * ((c1 + c2 + c3) * y2 + 2 * (c1 * y1 + c2 * y2 + c3 * y3)))
        + c3 * (((c1 + c2 + c3) * y3 - (c1 * y1 + c2 * y2 + c3 * y3)) ^ 2
            * ((c1 + c2 + c3) * y3 + 2 * (c1 * y1 + c2 * y2 + c3 * y3))) := by ring
  have h0 : 0 ≤ (c1 + c2 + c3) * ((c1 + c2 + c3) ^ 2 * (c1 * y1 ^ 3 + c2 * y2 ^ 3 + c3 * y3 ^ 3)
        - (c1 * y1 + c2 * y2 + c3 * y3) ^ 3) := by
    rw [key]
    positivity
  have := (mul_nonneg_iff_of_pos_left hC).mp h0
  linarith

/-- **Tsygvintsev's constant** `Σ(m) = Σ_{i<j} (m_i m_j)^{3/2} (m_i + m_j)^{-1/2}`.
For three unit masses it is `3/√2` (`clockConst_one`). -/
noncomputable def clockConst (m : Fin 3 → ℝ) : ℝ :=
  √((m 0 * m 1) ^ 3 / (m 0 + m 1)) + √((m 0 * m 2) ^ 3 / (m 0 + m 2)) + √((m 1 * m 2) ^ 3 / (m 1 + m 2))

theorem clockConst_pos {m : Fin 3 → ℝ} (hm : ∀ i, 0 < m i) : 0 < clockConst m := by
  have := hm 0; have := hm 1; have := hm 2
  unfold clockConst
  positivity

private theorem holder_term {a b x : ℝ} (ha : 0 < a) (hb : 0 < b) (hx : 0 ≤ x) :
    0 < √(a ^ 3 / b) ∧ 0 ≤ a * x / √(a ^ 3 / b) ∧ √(a ^ 3 / b) * (a * x / √(a ^ 3 / b)) = a * x
      ∧ √(a ^ 3 / b) * (a * x / √(a ^ 3 / b)) ^ 3 = b * x ^ 3 := by
  have hc : 0 < √(a ^ 3 / b) := Real.sqrt_pos.mpr (by positivity)
  have hc2 : √(a ^ 3 / b) ^ 2 = a ^ 3 / b := Real.sq_sqrt (by positivity)
  refine ⟨hc, by positivity, by field_simp, ?_⟩
  generalize √(a ^ 3 / b) = c at hc hc2
  have e : c * (a * x / c) ^ 3 = a ^ 3 * x ^ 3 / c ^ 2 := by
    field_simp
  rw [e, hc2]
  field_simp

/-- **The frequency bound** (Tsygvintsev's Lemma 2.1; Hölder): `U³ ≤ Σ² Q` for every configuration. -/
theorem potential_cube_le {m : Fin 3 → ℝ} (hm : ∀ i, 0 < m i) (q : Fin 3 → ℂ) :
    potential m q ^ 3 ≤ clockConst m ^ 2 * stiffness m q := by
  have m0 := hm 0; have m1 := hm 1; have m2 := hm 2
  obtain ⟨c1, y1, e1, f1⟩ := holder_term (a := m 0 * m 1) (b := m 0 + m 1) (x := ‖q 0 - q 1‖⁻¹)
    (by positivity) (by positivity) (by positivity)
  obtain ⟨c2, y2, e2, f2⟩ := holder_term (a := m 0 * m 2) (b := m 0 + m 2) (x := ‖q 0 - q 2‖⁻¹)
    (by positivity) (by positivity) (by positivity)
  obtain ⟨c3, y3, e3, f3⟩ := holder_term (a := m 1 * m 2) (b := m 1 + m 2) (x := ‖q 1 - q 2‖⁻¹)
    (by positivity) (by positivity) (by positivity)
  have h := weighted_power_mean_cubes c1 c2 c3 y1 y2 y3
  rw [e1, e2, e3, f1, f2, f3] at h
  simpa only [potential, stiffness, clockConst, div_eq_mul_inv, inv_pow] using h

/-! ### The scalar clock -/

/-- **The oscillator for `δ = √D`** (Tsygvintsev's substitution).  If `D' = D'` and
`D'' = -Q D + 2 D₂` at `t`, and `D t > 0`, then `δ = √D` has `δ' = D'/(2δ)` and
`δ'' = -(Q/2 + (D'² - 4 D D₂)/(4 D²)) δ` at `t`. -/
theorem sqrt_oscillator {D D' : ℝ → ℝ} {Q D2 t : ℝ} (hD : HasDerivAt D (D' t) t)
    (hD' : HasDerivAt D' (-Q * D t + 2 * D2) t) (hpos : 0 < D t) :
    HasDerivAt (fun s => √(D s)) (D' t / (2 * √(D t))) t ∧
    HasDerivAt (fun s => D' s / (2 * √(D s)))
      (-(Q / 2 + (D' t ^ 2 - 4 * D t * D2) / (4 * D t ^ 2)) * √(D t)) t := by
  have hs : HasDerivAt (fun s => √(D s)) (D' t / (2 * √(D t))) t := hD.sqrt hpos.ne'
  refine ⟨hs, ?_⟩
  have hr : 0 < √(D t) := Real.sqrt_pos.mpr hpos
  have h := hD'.div (hs.const_mul 2) (by positivity)
  convert h using 1
  have e : D t = √(D t) ^ 2 := (Real.sq_sqrt hpos.le).symm
  generalize √(D t) = r at hr e
  rw [e]
  field_simp
  ring

/-- A positive solution of `D'' = -Q D + 2 D₂` with `4 D D₂ ≤ D'²` and `2 ω² ≤ Q` cannot live on a closed
window of length `π/ω`. -/
theorem sqrt_clock_pos {D D' D2 Q : ℝ → ℝ} {a ω : ℝ} (hω : 0 < ω)
    (hD : ∀ t ∈ Icc a (a + π / ω), HasDerivAt D (D' t) t)
    (hD' : ∀ t ∈ Icc a (a + π / ω), HasDerivAt D' (-(Q t) * D t + 2 * D2 t) t)
    (hdisc : ∀ t ∈ Icc a (a + π / ω), 4 * D t * D2 t ≤ D' t ^ 2)
    (hQ : ∀ t ∈ Icc a (a + π / ω), 2 * ω ^ 2 ≤ Q t)
    (hpos : ∀ t ∈ Icc a (a + π / ω), 0 < D t) : False := by
  refine Sturm.sturm_pos_aux (y := fun s => √(D s)) (y' := fun s => D' s / (2 * √(D s)))
    (Ω2 := fun t => Q t / 2 + (D' t ^ 2 - 4 * D t * D2 t) / (4 * D t ^ 2)) hω
    (fun t ht => (sqrt_oscillator (hD t ht) (hD' t ht) (hpos t ht)).1)
    (fun t ht => (sqrt_oscillator (hD t ht) (hD' t ht) (hpos t ht)).2)
    (fun t ht => ?_) (fun t ht => Real.sqrt_pos.mpr (hpos t ht))
  have h1 := hQ t ht
  have h2 : 0 ≤ (D' t ^ 2 - 4 * D t * D2 t) / (4 * D t ^ 2) :=
    div_nonneg (by linarith [hdisc t ht]) (by positivity)
  linarith

/-- **The scalar clock.**  If `D'' = -Q D + 2 D₂`, `4 D D₂ ≤ D'²` and `2 ω² ≤ Q` on the closed window
`[a, a + π/ω]`, then `D` vanishes somewhere in the window. -/
theorem sqrt_clock {D D' D2 Q : ℝ → ℝ} {a ω : ℝ} (hω : 0 < ω)
    (hD : ∀ t ∈ Icc a (a + π / ω), HasDerivAt D (D' t) t)
    (hD' : ∀ t ∈ Icc a (a + π / ω), HasDerivAt D' (-(Q t) * D t + 2 * D2 t) t)
    (hdisc : ∀ t ∈ Icc a (a + π / ω), 4 * D t * D2 t ≤ D' t ^ 2)
    (hQ : ∀ t ∈ Icc a (a + π / ω), 2 * ω ^ 2 ≤ Q t) :
    ∃ t ∈ Icc a (a + π / ω), D t = 0 := by
  by_contra hne
  push Not at hne
  have hπω : 0 < π / ω := div_pos pi_pos hω
  have hab : a ≤ a + π / ω := by linarith
  have hcont : ContinuousOn D (Icc a (a + π / ω)) :=
    fun t ht => (hD t ht).continuousAt.continuousWithinAt
  rcases lt_or_gt_of_ne (hne a (left_mem_Icc.mpr hab)) with ha | ha
  · -- `D < 0` on the window: apply the positive case to `-D`
    refine sqrt_clock_pos (D := fun t => -D t) (D' := fun t => -D' t) (D2 := fun t => -D2 t) (Q := Q) hω
      (fun t ht => (hD t ht).neg) (fun t ht => ?_) (fun t ht => ?_) hQ (fun t ht => ?_)
    · have h := (hD' t ht).neg
      convert h using 1
      ring
    · have := hdisc t ht
      simp only [neg_sq]
      linarith
    · by_contra hcon
      have hyt : 0 < D t := lt_of_le_of_ne (by simpa using hcon) (Ne.symm (hne t ht))
      have hsub : Icc a t ⊆ Icc a (a + π / ω) := Icc_subset_Icc le_rfl ht.2
      obtain ⟨s, hs, hs0⟩ := intermediate_value_Icc ht.1 (hcont.mono hsub) ⟨ha.le, hyt.le⟩
      exact hne s (hsub hs) hs0
  · refine sqrt_clock_pos hω hD hD' hdisc hQ (fun t ht => ?_)
    by_contra hcon
    have hyt : D t < 0 := lt_of_le_of_ne (not_lt.mp hcon) (hne t ht)
    have hsub : Icc a t ⊆ Icc a (a + π / ω) := Icc_subset_Icc le_rfl ht.2
    obtain ⟨s, hs, hs0⟩ := intermediate_value_Icc' ht.1 (hcont.mono hsub) ⟨hyt.le, ha.le⟩
    exact hne s (hsub hs) hs0

/-! ### The syzygy clock for Newton's equations -/

section Clock

variable {m : Fin 3 → ℝ} {q v : ℝ → Fin 3 → ℂ} {a ω : ℝ}

/-- The frequency of the area oscillator: `Ω² = Q/2 + (Δ̇² - 4 Δ Δ₂) / (4 Δ²)`. -/
noncomputable def areaFreq (m : Fin 3 → ℝ) (q v : Fin 3 → ℂ) : ℝ :=
  stiffness m q / 2 + (areaDot q v ^ 2 - 4 * area q * area v) / (4 * area q ^ 2)

/-- **The second-derivative identity** (any angular momentum, all masses): along a solution of Newton's
equations, at a time where `Δ > 0`, the function `δ = √Δ` satisfies `δ' = Δ̇/(2δ)` and `δ'' = -Ω² δ`. -/
theorem sqrt_area_oscillator {J : Set ℝ} {t : ℝ} (hN : IsNewton m q v J) (ht : t ∈ J)
    (hpos : 0 < area (q t)) :
    HasDerivAt (fun s => √(area (q s))) (areaDot (q t) (v t) / (2 * √(area (q t)))) t ∧
    HasDerivAt (fun s => areaDot (q s) (v s) / (2 * √(area (q s))))
      (-(areaFreq m (q t) (v t)) * √(area (q t))) t :=
  sqrt_oscillator (D := fun s => area (q s)) (D' := fun s => areaDot (q s) (v s))
    (area_hasDerivAt hN ht) (areaDot_hasDerivAt hN ht) hpos

/-- **At zero angular momentum the oscillator is at least as stiff as `Q/2 ≥ U³ / (2 Σ²)`**:
`U³ ≤ 2 Σ(m)² Ω²` (all positive masses; `L_c = 0`). -/
theorem potential_cube_le_areaFreq (hm : ∀ i, 0 < m i) {q v : Fin 3 → ℂ}
    (hL : relAngMom m q v = 0) : potential m q ^ 3 ≤ 2 * clockConst m ^ 2 * areaFreq m q v := by
  have h1 := potential_cube_le hm q
  have h2 : 0 ≤ (areaDot q v ^ 2 - 4 * area q * area v) / (4 * area q ^ 2) :=
    div_nonneg (by linarith [four_area_mul_le_areaDot_sq hm hL]) (by positivity)
  have h3 : 0 ≤ clockConst m ^ 2 := sq_nonneg _
  unfold areaFreq
  nlinarith [mul_nonneg h3 h2]

/-- **Syzygy clock, potential form** (all positive masses).
Let `(q, v)` solve the planar three-body equations without collision on the closed window
`[a, a + π/ω]`, with zero angular momentum about the centre of mass there, and suppose `U ≥ h ≥ 0` on
the window, where `2 Σ(m)² ω² ≤ h³`.  Then the three bodies are collinear at some time of the window. -/
theorem syzygy_clock_potential (hm : ∀ i, 0 < m i) (hω : 0 < ω) {h : ℝ} (hh : 0 ≤ h)
    (hωh : 2 * clockConst m ^ 2 * ω ^ 2 ≤ h ^ 3)
    (hN : IsNewton m q v (Icc a (a + π / ω)))
    (hL : ∀ t ∈ Icc a (a + π / ω), relAngMom m (q t) (v t) = 0)
    (hU : ∀ t ∈ Icc a (a + π / ω), h ≤ potential m (q t)) :
    ∃ t ∈ Icc a (a + π / ω), area (q t) = 0 := by
  refine sqrt_clock (D := fun t => area (q t)) (D' := fun t => areaDot (q t) (v t))
    (D2 := fun t => area (v t)) (Q := fun t => stiffness m (q t)) hω
    (fun t ht => area_hasDerivAt hN ht) (fun t ht => areaDot_hasDerivAt hN ht)
    (fun t ht => four_area_mul_le_areaDot_sq hm (hL t ht)) (fun t ht => ?_)
  have hc := clockConst_pos hm
  have h1 := potential_cube_le hm (q t)
  have h2 : h ^ 3 ≤ potential m (q t) ^ 3 := pow_le_pow_left₀ hh (hU t ht) 3
  have h3 : clockConst m ^ 2 * (2 * ω ^ 2) ≤ clockConst m ^ 2 * stiffness m (q t) := by linarith
  exact le_of_mul_le_mul_left h3 (by positivity)

/-- **Syzygy clock** (Tsygvintsev 2023, Theorem 2.1), in the form `π/ω` with `2 Σ(m)² ω² = |E|³`.
Let `(q, v)` solve the planar three-body equations with positive masses, without collision, on the closed
window `[a, a + π/ω]`.  If at the initial time `a` the total momentum is zero, the angular momentum is zero
and the energy is `E < 0`, then the three bodies are collinear at some time of the window. -/
theorem syzygy_clock (hm : ∀ i, 0 < m i) (hω : 0 < ω) {E : ℝ} (hE : E < 0)
    (hωE : 2 * clockConst m ^ 2 * ω ^ 2 = (-E) ^ 3)
    (hN : IsNewton m q v (Icc a (a + π / ω)))
    (hP : linMom m (v a) = 0) (hL : angMom m (q a) (v a) = 0) (hEn : energy m (q a) (v a) = E) :
    ∃ t ∈ Icc a (a + π / ω), area (q t) = 0 := by
  refine syzygy_clock_potential hm hω (h := -E) (by linarith) hωE.le hN (fun t ht => ?_) (fun t ht => ?_)
  · exact relAngMom_eq_zero ((linMom_const hN t ht).trans hP) ((angMom_const hN t ht).trans hL)
  · have h1 := neg_energy_le_potential (fun i => (hm i).le) (q t) (v t)
    rw [energy_const hN t ht, hEn] at h1
    exact h1

end Clock

/-! ### Explicit window lengths -/

/-- Tsygvintsev's time `T₁ = √2 π Σ(m) |E|^{-3/2}`. -/
noncomputable def clockTime (m : Fin 3 → ℝ) (E : ℝ) : ℝ := √2 * π * clockConst m / (-E) ^ (3 / 2 : ℝ)

theorem clockConst_one : clockConst (fun _ => 1) = 3 / √2 := by
  unfold clockConst
  norm_num
  ring

theorem clockTime_one (E : ℝ) : clockTime (fun _ => 1) E = 3 * π / (-E) ^ (3 / 2 : ℝ) := by
  rw [clockTime, clockConst_one]
  have : (0 : ℝ) < √2 := by positivity
  field_simp

section Explicit

variable {m : Fin 3 → ℝ} {q v : ℝ → Fin 3 → ℂ} {a : ℝ}

/-- **Syzygy clock, explicit window** (Tsygvintsev 2023, Theorem 2.1).
A collision-free solution of the planar three-body problem with positive masses on
`[a, a + √2 π Σ(m) |E|^{-3/2}]`, with zero total momentum, zero angular momentum and energy `E < 0`
(all three read at the initial time `a`), has a syzygy in that closed window. -/
theorem syzygy_clock_explicit (hm : ∀ i, 0 < m i) {E : ℝ} (hE : E < 0)
    (hN : IsNewton m q v (Icc a (a + clockTime m E)))
    (hP : linMom m (v a) = 0) (hL : angMom m (q a) (v a) = 0) (hEn : energy m (q a) (v a) = E) :
    ∃ t ∈ Icc a (a + clockTime m E), area (q t) = 0 := by
  have hc := clockConst_pos hm
  have hpow : 0 < (-E) ^ (3 / 2 : ℝ) := Real.rpow_pos_of_pos (by linarith) _
  have h2 : (0 : ℝ) < √2 := by positivity
  have hω : 0 < (-E) ^ (3 / 2 : ℝ) / (√2 * clockConst m) := by positivity
  have hT : π / ((-E) ^ (3 / 2 : ℝ) / (√2 * clockConst m)) = clockTime m E := by
    rw [clockTime]
    field_simp
  have hsq : ((-E) ^ (3 / 2 : ℝ)) ^ 2 = (-E) ^ 3 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by linarith)]
    norm_num
  have hωE : 2 * clockConst m ^ 2 * ((-E) ^ (3 / 2 : ℝ) / (√2 * clockConst m)) ^ 2 = (-E) ^ 3 := by
    rw [div_pow, mul_pow, Real.sq_sqrt (by norm_num), hsq]
    field_simp
  rw [← hT] at hN ⊢
  exact syzygy_clock hm hω hE hωE hN hP hL hEn

/-- **Syzygy clock for three unit masses**: every closed window of length `3π |E|^{-3/2}` of a
collision-free solution with `P = 0`, `L = 0`, `E < 0` contains a syzygy. -/
theorem syzygy_clock_unit_masses {E : ℝ} (hE : E < 0)
    (hN : IsNewton (fun _ => 1) q v (Icc a (a + 3 * π / (-E) ^ (3 / 2 : ℝ))))
    (hP : linMom (fun _ => 1) (v a) = 0) (hL : angMom (fun _ => 1) (q a) (v a) = 0)
    (hEn : energy (fun _ => 1) (q a) (v a) = E) :
    ∃ t ∈ Icc a (a + 3 * π / (-E) ^ (3 / 2 : ℝ)), area (q t) = 0 := by
  rw [← clockTime_one] at hN ⊢
  exact syzygy_clock_explicit (fun _ => one_pos) hE hN hP hL hEn

end Explicit

end Ouroboros.ThreeBody.Newton
