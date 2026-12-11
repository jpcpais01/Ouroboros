import Mathlib
/-!
CRAFTSMAN T012.  Lean bricks for the syzygy clock (SCHOLAR T006 Theorem B = SKEPTIC T007 Theorem S = HERETIC T008 A0-A2).

* `area_accel`      (A0): with Newton's accelerations, `ü ∧ v + u ∧ v̈ = -Q (u ∧ v)`       (all masses, any L)
* `area_kinematic`  (KIN): `2 I (u̇ ∧ v̇) - İ Δ̇ + 4 K Δ = 2 L (u̇·v - u·v̇)`              (all masses, any L)
* `liouville_alg`   : the Liouville substitution `y = Δ/√I` as algebra
* `cheb3`, `pm3`, `clock_frequency` : `Q - U/I ≥ U³/9` for three unit masses
* `sturm_pos`, `sturm_clock` : `y'' = -q y`, `q ≥ ω²` on `[a, a+π/ω]`  ⟹  `y` vanishes there
* `scalar_clock`    : the whole clock for scalar functions `D, D', I, I', Q, K, U` obeying the area ODE, Lagrange-Jacobi, `İ² ≤ 8IK`, `ω² ≤ Q - U/I`
* `sides_cauchy_schwarz` : `İ² ≤ 8 I K` for three unit masses in relative coordinates
Relative coordinates: `u = q₁ - q₀`, `v = q₂ - q₀`, centre of mass at rest.
-/
open Real Set

/-- (A0) The force terms of `Δ̈` are all multiples of `Δ = u ∧ v`. -/
theorem area_accel (m0 m1 m2 u1 u2 v1 v2 r01 r02 r12 : ℝ) (h01 : r01 ≠ 0) (h02 : r02 ≠ 0) (h12 : r12 ≠ 0) :
    (-(m0 + m1) * u1 / r01 ^ 3 + m2 * ((v1 - u1) / r12 ^ 3 - v1 / r02 ^ 3)) * v2
      - (-(m0 + m1) * u2 / r01 ^ 3 + m2 * ((v2 - u2) / r12 ^ 3 - v2 / r02 ^ 3)) * v1
      + u1 * (-(m0 + m2) * v2 / r02 ^ 3 - m1 * ((v2 - u2) / r12 ^ 3 + u2 / r01 ^ 3))
      - u2 * (-(m0 + m2) * v1 / r02 ^ 3 - m1 * ((v1 - u1) / r12 ^ 3 + u1 / r01 ^ 3))
    = -((m0 + m1) / r01 ^ 3 + (m0 + m2) / r02 ^ 3 + (m1 + m2) / r12 ^ 3) * (u1 * v2 - u2 * v1) := by
  field_simp
  ring

/-- (KIN) The kinematic identity behind the area oscillator, with its exact angular-momentum term.
`a = u̇`, `b = v̇`.  `I`, `İ`, `K`, `L` are the centre-of-mass-frame moment of inertia, its derivative,
kinetic energy and angular momentum, written in relative coordinates. -/
theorem area_kinematic (m0 m1 m2 u1 u2 v1 v2 a1 a2 b1 b2 : ℝ) (hM : m0 + m1 + m2 ≠ 0) :
    2 * ((m0 * m1 * (u1 ^ 2 + u2 ^ 2) + m0 * m2 * (v1 ^ 2 + v2 ^ 2)
            + m1 * m2 * ((v1 - u1) ^ 2 + (v2 - u2) ^ 2)) / (m0 + m1 + m2)) * (a1 * b2 - a2 * b1)
      - (2 * (m0 * m1 * (u1 * a1 + u2 * a2) + m0 * m2 * (v1 * b1 + v2 * b2)
            + m1 * m2 * ((v1 - u1) * (b1 - a1) + (v2 - u2) * (b2 - a2))) / (m0 + m1 + m2))
          * (a1 * v2 - a2 * v1 + u1 * b2 - u2 * b1)
      + 4 * ((m0 * m1 * (a1 ^ 2 + a2 ^ 2) + m0 * m2 * (b1 ^ 2 + b2 ^ 2)
            + m1 * m2 * ((b1 - a1) ^ 2 + (b2 - a2) ^ 2)) / (2 * (m0 + m1 + m2))) * (u1 * v2 - u2 * v1)
    = 2 * ((m0 * m1 * (u1 * a2 - u2 * a1) + m0 * m2 * (v1 * b2 - v2 * b1)
            + m1 * m2 * ((v1 - u1) * (b2 - a2) - (v2 - u2) * (b1 - a1))) / (m0 + m1 + m2))
        * ((a1 * v1 + a2 * v2) - (u1 * b1 + u2 * b2)) := by
  field_simp
  ring

/-- The Liouville substitution as algebra.  `s = √I`.  If `Δ̈ = -QΔ + (İΔ̇ - 4KΔ)/I` (A0 + KIN at `L = 0`) and
`Ï = 4K - 2U` (Lagrange–Jacobi), then the second derivative of `Δ/√I` is `-(Q - U/I + 6(K - İ²/(8I))/I)·Δ/√I`. -/
theorem liouville_alg (s D dD ddD dI ddI Q K U : ℝ) (hs : 0 < s)
    (hD : ddD = -Q * D + (dI * dD - 4 * K * D) / s ^ 2) (hI : ddI = 4 * K - 2 * U) :
    ddD / s - dD * dI / s ^ 3 - D * ddI / (2 * s ^ 3) + 3 * D * dI ^ 2 / (4 * s ^ 5)
      = -(Q - U / s ^ 2 + 6 * (K - dI ^ 2 / (8 * s ^ 2)) / s ^ 2) * (D / s) := by
  subst hD hI
  field_simp
  ring

lemma cheb_pair (a b : ℝ) (ha : 0 < a) (hb : 0 < b) : 1 / a + 1 / b ≤ a ^ 2 / b ^ 3 + b ^ 2 / a ^ 3 := by
  have h : a ^ 2 / b ^ 3 + b ^ 2 / a ^ 3 - (1 / a + 1 / b)
      = (a - b) ^ 2 * (a + b) * (a ^ 2 + a * b + b ^ 2) / (a ^ 3 * b ^ 3) := by
    field_simp
    ring
  have h2 : 0 ≤ (a - b) ^ 2 * (a + b) * (a ^ 2 + a * b + b ^ 2) / (a ^ 3 * b ^ 3) := by positivity
  linarith

/-- Chebyshev's sum inequality for the sides of a triangle (any three positive reals). -/
theorem cheb3 (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    3 * (1 / a + 1 / b + 1 / c) ≤ (a ^ 2 + b ^ 2 + c ^ 2) * (1 / a ^ 3 + 1 / b ^ 3 + 1 / c ^ 3) := by
  have e : (a ^ 2 + b ^ 2 + c ^ 2) * (1 / a ^ 3 + 1 / b ^ 3 + 1 / c ^ 3)
      = (1 / a + 1 / b + 1 / c) + (a ^ 2 / b ^ 3 + b ^ 2 / a ^ 3) + (a ^ 2 / c ^ 3 + c ^ 2 / a ^ 3)
        + (b ^ 2 / c ^ 3 + c ^ 2 / b ^ 3) := by
    field_simp
    ring
  linarith [cheb_pair a b ha hb, cheb_pair a c ha hc, cheb_pair b c hb hc]

/-- Power mean (Kepler's third law as an inequality). -/
theorem pm3 (x y z : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z) :
    (x + y + z) ^ 3 ≤ 9 * (x ^ 3 + y ^ 3 + z ^ 3) := by
  nlinarith [mul_nonneg (add_nonneg hx hy) (sq_nonneg (x - y)), mul_nonneg (add_nonneg hx hz) (sq_nonneg (x - z)),
    mul_nonneg (add_nonneg hy hz) (sq_nonneg (y - z)),
    mul_nonneg (add_nonneg (add_nonneg hx hy) hz) (sq_nonneg (x - y)),
    mul_nonneg (add_nonneg (add_nonneg hx hy) hz) (sq_nonneg (x - z)),
    mul_nonneg (add_nonneg (add_nonneg hx hy) hz) (sq_nonneg (y - z))]

/-- The frequency bound of the clock for three unit masses with sides `a b c`:
`Q - U/I ≥ U³/9`, where `Q = 2 Σ r⁻³`, `U = Σ r⁻¹`, `I = (Σ r²)/3`. -/
theorem clock_frequency (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    (1 / a + 1 / b + 1 / c) ^ 3 / 9
      ≤ 2 * (1 / a ^ 3 + 1 / b ^ 3 + 1 / c ^ 3) - (1 / a + 1 / b + 1 / c) / ((a ^ 2 + b ^ 2 + c ^ 2) / 3) := by
  have hI : 0 < (a ^ 2 + b ^ 2 + c ^ 2) / 3 := by positivity
  have h1 : (1 / a + 1 / b + 1 / c) / ((a ^ 2 + b ^ 2 + c ^ 2) / 3) ≤ 1 / a ^ 3 + 1 / b ^ 3 + 1 / c ^ 3 := by
    rw [div_le_iff₀ hI]
    have := cheb3 a b c ha hb hc
    nlinarith
  have h2 := pm3 (1 / a) (1 / b) (1 / c) (by positivity) (by positivity) (by positivity)
  have e : (1 / a) ^ 3 + (1 / b) ^ 3 + (1 / c) ^ 3 = 1 / a ^ 3 + 1 / b ^ 3 + 1 / c ^ 3 := by
    simp [one_div, inv_pow]
  rw [e] at h2
  linarith

/-- Sturm comparison, positive case: a positive solution of `y'' = -q y` with `q ≥ ω²` cannot live on a closed
interval of length `π/ω`. -/
theorem sturm_pos (y y' q : ℝ → ℝ) (a ω : ℝ) (hω : 0 < ω)
    (hy : ∀ t ∈ Icc a (a + π / ω), HasDerivAt y (y' t) t)
    (hy' : ∀ t ∈ Icc a (a + π / ω), HasDerivAt y' (-(q t) * y t) t)
    (hq : ∀ t ∈ Icc a (a + π / ω), ω ^ 2 ≤ q t)
    (hpos : ∀ t ∈ Icc a (a + π / ω), 0 < y t) : False := by
  have hab : a ≤ a + π / ω := by
    have : 0 < π / ω := div_pos pi_pos hω
    linarith
  let W : ℝ → ℝ := fun t => y' t * sin (ω * (t - a)) - ω * y t * cos (ω * (t - a))
  have hW : ∀ t ∈ Icc a (a + π / ω), HasDerivAt W ((ω ^ 2 - q t) * y t * sin (ω * (t - a))) t := by
    intro t ht
    have h1 : HasDerivAt (fun t => ω * (t - a)) ω t := by
      simpa using ((hasDerivAt_id t).sub_const a).const_mul ω
    have hs := (Real.hasDerivAt_sin (ω * (t - a))).comp t h1
    have hc := (Real.hasDerivAt_cos (ω * (t - a))).comp t h1
    have h : HasDerivAt W (-(q t) * y t * sin (ω * (t - a)) + y' t * (cos (ω * (t - a)) * ω)
        - (ω * y' t * cos (ω * (t - a)) + ω * y t * (-sin (ω * (t - a)) * ω))) t :=
      ((hy' t ht).mul hs).sub (((hy t ht).const_mul ω).mul hc)
    convert h using 1
    ring
  have hanti : AntitoneOn W (Icc a (a + π / ω)) := by
    apply antitoneOn_of_deriv_nonpos (convex_Icc a (a + π / ω))
    · intro t ht
      exact (hW t ht).continuousAt.continuousWithinAt
    · intro t ht
      rw [interior_Icc] at ht
      exact (hW t (Ioo_subset_Icc_self ht)).differentiableAt.differentiableWithinAt
    · intro t ht
      rw [interior_Icc] at ht
      have htI := Ioo_subset_Icc_self ht
      rw [(hW t htI).deriv]
      have hsin : 0 ≤ sin (ω * (t - a)) := by
        apply sin_nonneg_of_nonneg_of_le_pi
        · exact mul_nonneg hω.le (by linarith [ht.1])
        · have h3 : t - a ≤ π / ω := by linarith [ht.2]
          calc ω * (t - a) ≤ ω * (π / ω) := mul_le_mul_of_nonneg_left h3 hω.le
            _ = π := by field_simp
      have h1 : ω ^ 2 - q t ≤ 0 := by linarith [hq t htI]
      have h2 : 0 ≤ y t * sin (ω * (t - a)) := mul_nonneg (hpos t htI).le hsin
      have h3 : (ω ^ 2 - q t) * (y t * sin (ω * (t - a))) ≤ 0 := mul_nonpos_of_nonpos_of_nonneg h1 h2
      linarith [h3, mul_assoc (ω ^ 2 - q t) (y t) (sin (ω * (t - a)))]
  have hWa : W a = -(ω * y a) := by simp [W]
  have hWb : W (a + π / ω) = ω * y (a + π / ω) := by
    have e : ω * (π / ω) = π := by
      field_simp
    simp [W, e]
  have ha_mem : a ∈ Icc a (a + π / ω) := left_mem_Icc.mpr hab
  have hb_mem : a + π / ω ∈ Icc a (a + π / ω) := right_mem_Icc.mpr hab
  have hle := hanti ha_mem hb_mem hab
  have p1 := mul_pos hω (hpos a ha_mem)
  have p2 := mul_pos hω (hpos _ hb_mem)
  rw [hWa, hWb] at hle
  linarith

/-- **The clock lemma (S4).**  If `y'' = -q y` and `q ≥ ω² > 0` on the closed window `[a, a + π/ω]`,
then `y` vanishes somewhere in that window. -/
theorem sturm_clock (y y' q : ℝ → ℝ) (a ω : ℝ) (hω : 0 < ω)
    (hy : ∀ t ∈ Icc a (a + π / ω), HasDerivAt y (y' t) t)
    (hy' : ∀ t ∈ Icc a (a + π / ω), HasDerivAt y' (-(q t) * y t) t)
    (hq : ∀ t ∈ Icc a (a + π / ω), ω ^ 2 ≤ q t) :
    ∃ t ∈ Icc a (a + π / ω), y t = 0 := by
  by_contra hne
  push Not at hne
  have hab : a ≤ a + π / ω := by
    have : 0 < π / ω := div_pos pi_pos hω
    linarith
  have key : ∀ z z' : ℝ → ℝ, (∀ t ∈ Icc a (a + π / ω), HasDerivAt z (z' t) t) →
      (∀ t ∈ Icc a (a + π / ω), HasDerivAt z' (-(q t) * z t) t) →
      (∀ t ∈ Icc a (a + π / ω), z t ≠ 0) → 0 < z a → False := by
    intro z z' hz hz' hzne hza
    apply sturm_pos z z' q a ω hω hz hz' hq
    intro t ht
    by_contra hnp
    have hlt : z t < 0 := lt_of_le_of_ne (not_lt.mp hnp) (hzne t ht)
    have hzc : ContinuousOn z (Icc a t) := fun s hs =>
      (hz s ⟨hs.1, hs.2.trans ht.2⟩).continuousAt.continuousWithinAt
    have hmem : (0 : ℝ) ∈ z '' Icc a t := intermediate_value_Icc' ht.1 hzc ⟨hlt.le, hza.le⟩
    obtain ⟨c, hc, hc0⟩ := hmem
    exact hzne c ⟨hc.1, hc.2.trans ht.2⟩ hc0
  rcases lt_or_gt_of_ne (hne a (left_mem_Icc.mpr hab)) with h | h
  · apply key (fun t => -y t) (fun t => -y' t)
    · intro t ht
      exact (hy t ht).neg
    · intro t ht
      have h2 := (hy' t ht).neg
      convert h2 using 1
      ring
    · intro t ht
      simpa using hne t ht
    · simpa using h
  · exact key y y' hy hy' hne h

/-- **The scalar clock (middle layer of Theorem S).**  Real functions `D` (= `Δ`), `I` on a closed window, with
* `D'' = -Q D + (I' D' - 4 K D)/I`   (this is (A0) + (KIN) at zero angular momentum),
* `I'' = 4K - 2U`                    (Lagrange–Jacobi),
* `I > 0`, `I'² ≤ 8 I K`             (Cauchy–Schwarz / Sundman),
* `ω² ≤ Q - U/I`                     (the triangle inequality `clock_frequency` plus `U ≥ h`),
on `[a, a + π/ω]`.  Then `D` vanishes somewhere in the window.
Proof: `y = D/√I` satisfies `y'' = -(Q - U/I + 6(K - I'²/(8I))/I) y`, then `sturm_clock`. -/
theorem scalar_clock (D D' I I' Q K U : ℝ → ℝ) (a ω : ℝ) (hω : 0 < ω)
    (hD : ∀ t ∈ Icc a (a + π / ω), HasDerivAt D (D' t) t)
    (hD' : ∀ t ∈ Icc a (a + π / ω),
      HasDerivAt D' (-(Q t) * D t + (I' t * D' t - 4 * K t * D t) / I t) t)
    (hI : ∀ t ∈ Icc a (a + π / ω), HasDerivAt I (I' t) t)
    (hI' : ∀ t ∈ Icc a (a + π / ω), HasDerivAt I' (4 * K t - 2 * U t) t)
    (hIpos : ∀ t ∈ Icc a (a + π / ω), 0 < I t)
    (hCS : ∀ t ∈ Icc a (a + π / ω), I' t ^ 2 ≤ 8 * I t * K t)
    (hfreq : ∀ t ∈ Icc a (a + π / ω), ω ^ 2 ≤ Q t - U t / I t) :
    ∃ t ∈ Icc a (a + π / ω), D t = 0 := by
  have hs : ∀ t ∈ Icc a (a + π / ω), HasDerivAt (fun t => Real.sqrt (I t)) (I' t / (2 * Real.sqrt (I t))) t :=
    fun t ht => (hI t ht).sqrt (hIpos t ht).ne'
  have hspos : ∀ t ∈ Icc a (a + π / ω), 0 < Real.sqrt (I t) := fun t ht => Real.sqrt_pos.mpr (hIpos t ht)
  have hsq : ∀ t ∈ Icc a (a + π / ω), Real.sqrt (I t) ^ 2 = I t := fun t ht => Real.sq_sqrt (hIpos t ht).le
  have hy : ∀ t ∈ Icc a (a + π / ω),
      HasDerivAt (fun t => D t / Real.sqrt (I t))
        ((D' t * Real.sqrt (I t) - D t * (I' t / (2 * Real.sqrt (I t)))) / Real.sqrt (I t) ^ 2) t :=
    fun t ht => (hD t ht).div (hs t ht) (hspos t ht).ne'
  have hy' : ∀ t ∈ Icc a (a + π / ω),
      HasDerivAt (fun t => (D' t * Real.sqrt (I t) - D t * (I' t / (2 * Real.sqrt (I t)))) / Real.sqrt (I t) ^ 2)
        (-(Q t - U t / I t + 6 * (K t - I' t ^ 2 / (8 * I t)) / I t) * (D t / Real.sqrt (I t))) t := by
    intro t ht
    have hsp := hspos t ht
    have h2s : (2 * Real.sqrt (I t)) ≠ 0 := by positivity
    have hnum := ((hD' t ht).mul (hs t ht)).sub
      ((hD t ht).mul ((hI' t ht).div ((hs t ht).const_mul 2) h2s))
    have hden := (hs t ht).pow 2
    have h := hnum.div hden (pow_ne_zero 2 hsp.ne')
    convert h using 1
    have hI2 : I t = Real.sqrt (I t) ^ 2 := (hsq t ht).symm
    simp only [Pi.mul_apply, Pi.div_apply, Pi.sub_apply, Pi.pow_apply]
    generalize Real.sqrt (I t) = s at hsp h2s hI2 ⊢
    rw [hI2]
    field_simp
    ring
  obtain ⟨t, ht, h0⟩ := sturm_clock (fun t => D t / Real.sqrt (I t))
    (fun t => (D' t * Real.sqrt (I t) - D t * (I' t / (2 * Real.sqrt (I t)))) / Real.sqrt (I t) ^ 2)
    (fun t => Q t - U t / I t + 6 * (K t - I' t ^ 2 / (8 * I t)) / I t) a ω hω hy hy' (by
      intro t ht
      have h1 := hfreq t ht
      have h2 := hCS t ht
      have h3 := hIpos t ht
      have h4 : I' t ^ 2 / (8 * I t) ≤ K t := by
        rw [div_le_iff₀ (by positivity)]
        linarith
      have h5 : 0 ≤ 6 * (K t - I' t ^ 2 / (8 * I t)) / I t :=
        div_nonneg (by linarith) h3.le
      linarith)
  refine ⟨t, ht, ?_⟩
  have hsp := hspos t ht
  rcases div_eq_zero_iff.mp h0 with h | h
  · exact h
  · exact absurd h hsp.ne'

/-- Cauchy–Schwarz for the three sides (weights `w = mᵢmⱼ ≥ 0`): `(Σ w r·ṙ)² ≤ (Σ w |r|²)(Σ w |ṙ|²)`.
With `I = Σ w|r|²/M`, `İ = 2 Σ w r·ṙ/M`, `2K = Σ w|ṙ|²/M` this is `İ² ≤ 8 I K`. -/
theorem sides_cauchy_schwarz (w1 w2 w3 x1 y1 x2 y2 x3 y3 a1 b1 a2 b2 a3 b3 : ℝ)
    (h1 : 0 ≤ w1) (h2 : 0 ≤ w2) (h3 : 0 ≤ w3) :
    (w1 * (x1 * a1 + y1 * b1) + w2 * (x2 * a2 + y2 * b2) + w3 * (x3 * a3 + y3 * b3)) ^ 2
      ≤ (w1 * (x1 ^ 2 + y1 ^ 2) + w2 * (x2 ^ 2 + y2 ^ 2) + w3 * (x3 ^ 2 + y3 ^ 2))
        * (w1 * (a1 ^ 2 + b1 ^ 2) + w2 * (a2 ^ 2 + b2 ^ 2) + w3 * (a3 ^ 2 + b3 ^ 2)) := by
  have key : (w1 * (x1 ^ 2 + y1 ^ 2) + w2 * (x2 ^ 2 + y2 ^ 2) + w3 * (x3 ^ 2 + y3 ^ 2))
        * (w1 * (a1 ^ 2 + b1 ^ 2) + w2 * (a2 ^ 2 + b2 ^ 2) + w3 * (a3 ^ 2 + b3 ^ 2))
      - (w1 * (x1 * a1 + y1 * b1) + w2 * (x2 * a2 + y2 * b2) + w3 * (x3 * a3 + y3 * b3)) ^ 2
      = w1 * w1 * (x1 * b1 - y1 * a1) ^ 2 + w2 * w2 * (x2 * b2 - y2 * a2) ^ 2 + w3 * w3 * (x3 * b3 - y3 * a3) ^ 2
        + w1 * w2 * ((x1 * a2 - x2 * a1) ^ 2 + (x1 * b2 - y2 * a1) ^ 2 + (y1 * a2 - x2 * b1) ^ 2 + (y1 * b2 - y2 * b1) ^ 2)
        + w1 * w3 * ((x1 * a3 - x3 * a1) ^ 2 + (x1 * b3 - y3 * a1) ^ 2 + (y1 * a3 - x3 * b1) ^ 2 + (y1 * b3 - y3 * b1) ^ 2)
        + w2 * w3 * ((x2 * a3 - x3 * a2) ^ 2 + (x2 * b3 - y3 * a2) ^ 2 + (y2 * a3 - x3 * b2) ^ 2 + (y2 * b3 - y3 * b2) ^ 2) := by
    ring
  have hpos : 0 ≤ w1 * w1 * (x1 * b1 - y1 * a1) ^ 2 + w2 * w2 * (x2 * b2 - y2 * a2) ^ 2 + w3 * w3 * (x3 * b3 - y3 * a3) ^ 2
        + w1 * w2 * ((x1 * a2 - x2 * a1) ^ 2 + (x1 * b2 - y2 * a1) ^ 2 + (y1 * a2 - x2 * b1) ^ 2 + (y1 * b2 - y2 * b1) ^ 2)
        + w1 * w3 * ((x1 * a3 - x3 * a1) ^ 2 + (x1 * b3 - y3 * a1) ^ 2 + (y1 * a3 - x3 * b1) ^ 2 + (y1 * b3 - y3 * b1) ^ 2)
        + w2 * w3 * ((x2 * a3 - x3 * a2) ^ 2 + (x2 * b3 - y3 * a2) ^ 2 + (y2 * a3 - x3 * b2) ^ 2 + (y2 * b3 - y3 * b2) ^ 2) := by
    positivity
  linarith
