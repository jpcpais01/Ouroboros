import Ouroboros.ThreeBody.Newton
import Ouroboros.ThreeBody.FirstLaw

/-!
# The bridge: the first law as a theorem about Newtonian three-body orbits

ARCHITECT, session 20261211-three-body-ii (T019).

`FirstLaw.lean` (INTUITIONIST, T015) proves the first law of relative periodic families for an abstract
system `x'' = -∇V(x)` on a real inner product space, `V` homogeneous of degree `-α`.  `Newton.lean`
(T013) states the planar three-body equations in plain coordinates (`IsNewton`).  This file joins them.

**The model.**  `Config = PiLp 2 (Fin 3 → ℂ)`, the Euclidean space `ℂ³ = ℝ⁶`.  The configuration space with
its mass metric `Σ m_i |dq_i|²` is represented in *mass-weighted coordinates* `x_i = √m_i q_i` (`wt`),
where the mass metric is the Euclidean one.  `V m x = -U(q)`.

**The dictionary** (all proven): `(1/2)‖wt v‖² = K` (`norm_sq_wt`), `V (wt q) = -U` (`V_wt`),
`(1/2)‖wt v‖² + V (wt q) = E` (`energy_wt`), `⟪wt v, J (wt q)⟫ = L` (`angMom_wt`), rotations act on every
body (`rot_wt`), `-∇V` is the Newtonian force (`hasFDerivAt_V`), `V` is homogeneous of degree `-1`
(`V_homog`).

**Results.**
* `isSolution_of_isNewton` : a collision-free `IsNewton` solution on `ℝ` (positive masses) is an
  `IsSolution` of the abstract system.
* `energy_neg_of_relPeriodic`, `virial_of_relPeriodic` : `E < 0` and `∫₀^τ 2K = 2|E|τ` for a relative
  periodic three-body solution.
* `NewtonFamily` / `NewtonFamily.first_law` : fixed masses, `dT* = (1/2) L* dθ` (Hénon 1977), with its
  corollaries `first_law_unscaled`, `kepler_third`, `stationary_of_angMom_zero`.
* `NewtonMassFamily` / `NewtonMassFamily.first_law` : varying masses,
  `dT*/ds = (1/2)|E|^{1/2} (L θ' + Σ_i (m_i'/m_i) ∫₀^τ (K_i + U_i) dt)`  (the mass shares);
  `sum_integral_shareEnergy` : `Σ_i ∫₀^τ (K_i + U_i) = 5|E|τ` (the shares add up to `5/2`);
  `NewtonMassFamily.five_halves`.

**What is still a hypothesis.**  The regularity of the family in the parameter (fields `hξ`, `hη`,
`jac1`, `jac2`, `hqj`, `hvj` of `NewtonFamily`): differentiability in `s`, the Jacobi equation for the
variation, joint differentiability at the end point.  They follow from smooth dependence of the flow on
initial data, which is not formalised.  No instance of a family is constructed here.
-/

open Real Set Filter Topology
open scoped RealInnerProductSpace

namespace Ouroboros.ThreeBody.Bridge

open Ouroboros.ThreeBody.Newton Ouroboros.ThreeBody.FirstLaw ContinuousLinearMap

/-- The configuration space of three bodies in the plane `ℂ`, with its Euclidean (`L²`) norm. -/
abbrev Config := PiLp 2 (fun _ : Fin 3 => ℂ)

/-- Mass-weighted coordinates. -/
noncomputable def wt (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) : Config :=
  WithLp.toLp 2 (fun i => (√(m i) : ℝ) • q i)

/-- Back from mass-weighted coordinates to positions. -/
noncomputable def unwt (m : Fin 3 → ℝ) (x : Config) : Fin 3 → ℂ := fun i => (√(m i))⁻¹ • x i

@[simp] theorem wt_apply (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) (i : Fin 3) : wt m q i = (√(m i) : ℝ) • q i := rfl

theorem unwt_wt {m : Fin 3 → ℝ} (hm : ∀ i, 0 < m i) (q : Fin 3 → ℂ) : unwt m (wt m q) = q := by
  funext i
  have : √(m i) ≠ 0 := (Real.sqrt_pos.mpr (hm i)).ne'
  simp [unwt, this]

theorem inner_complex (z w : ℂ) : ⟪z, w⟫ = dot z w := by
  simp [Complex.inner, dot]
  ring

theorem inner_config (x y : Config) :
    ⟪x, y⟫ = dot (x 0) (y 0) + dot (x 1) (y 1) + dot (x 2) (y 2) := by
  simp [PiLp.inner_apply, Fin.sum_univ_three, Complex.inner, dot]
  ring

theorem norm_sq_config (x : Config) : ‖x‖ ^ 2 = ‖x 0‖ ^ 2 + ‖x 1‖ ^ 2 + ‖x 2‖ ^ 2 := by
  rw [EuclideanSpace.norm_sq_eq, Fin.sum_univ_three]


/-! ### The dictionary: norm, potential, energy -/

theorem norm_sq_wt {m : Fin 3 → ℝ} (hm : ∀ i, 0 ≤ m i) (v : Fin 3 → ℂ) :
    1 / 2 * ‖wt m v‖ ^ 2 = kinetic m v := by
  rw [norm_sq_config]
  simp only [wt_apply, norm_smul, Real.norm_eq_abs, abs_of_nonneg (Real.sqrt_nonneg _), mul_pow,
    Real.sq_sqrt (hm _), kinetic, Fin.sum_univ_three]
  ring

/-- The potential energy `V = -U` in mass-weighted coordinates. -/
noncomputable def V (m : Fin 3 → ℝ) (x : Config) : ℝ := -potential m (unwt m x)

theorem V_wt {m : Fin 3 → ℝ} (hm : ∀ i, 0 < m i) (q : Fin 3 → ℂ) : V m (wt m q) = -potential m q := by
  rw [V, unwt_wt hm]

/-- The energy of the abstract system is the three-body energy `K - U`. -/
theorem energy_wt {m : Fin 3 → ℝ} (hm : ∀ i, 0 < m i) (q v : Fin 3 → ℂ) :
    1 / 2 * ‖wt m v‖ ^ 2 + V m (wt m q) = energy m q v := by
  rw [norm_sq_wt (fun i => (hm i).le), V_wt hm, energy]
  ring

theorem potential_pos {m : Fin 3 → ℝ} (hm : ∀ i, 0 < m i) {q : Fin 3 → ℂ}
    (hq : ∀ i j, i ≠ j → q i ≠ q j) : 0 < potential m q := by
  have r : ∀ i j, i ≠ j → 0 < ‖q i - q j‖ := fun i j hij => norm_pos_iff.mpr (sub_ne_zero.mpr (hq i j hij))
  have := r 0 1 (by decide)
  have := r 0 2 (by decide)
  have := r 1 2 (by decide)
  have := hm 0
  have := hm 1
  have := hm 2
  unfold potential
  positivity

/-- `V` is homogeneous of degree `-1` (everywhere, collisions included). -/
theorem V_homog (m : Fin 3 → ℝ) (x : Config) {c : ℝ} (hc : 0 < c) :
    V m (c • x) = c ^ (-1 : ℝ) * V m x := by
  have e : ∀ i j, unwt m (c • x) i - unwt m (c • x) j = c • (unwt m x i - unwt m x j) := by
    intro i j
    simp only [unwt, PiLp.smul_apply, smul_sub]
    rw [smul_comm c, smul_comm c]
  simp only [V, potential, e, norm_smul, Real.norm_eq_abs, abs_of_pos hc, Real.rpow_neg_one]
  field_simp


/-! ### Rotations of the plane, acting on configurations -/

/-- Rotation of every body by the angle `φ` about the origin. -/
noncomputable def rot (φ : ℝ) : Config →L[ℝ] Config :=
  Complex.exp (φ * Complex.I) • ContinuousLinearMap.id ℝ Config

/-- The generator of the rotations: every body turned by a right angle. -/
noncomputable def rotJ : Config →L[ℝ] Config := Complex.I • ContinuousLinearMap.id ℝ Config

@[simp] theorem rot_apply (φ : ℝ) (x : Config) (i : Fin 3) :
    rot φ x i = Complex.exp (φ * Complex.I) * x i := rfl

@[simp] theorem rotJ_apply (x : Config) (i : Fin 3) : rotJ x i = Complex.I * x i := rfl

theorem rot_wt (m : Fin 3 → ℝ) (φ : ℝ) (q : Fin 3 → ℂ) :
    rot φ (wt m q) = wt m (fun i => Complex.exp (φ * Complex.I) * q i) := by
  ext i
  simp only [rot_apply, wt_apply, Complex.real_smul]
  ring

theorem rot_isometry (φ : ℝ) (x y : Config) : ⟪rot φ x, rot φ y⟫ = ⟪x, y⟫ := by
  have key : ∀ z w : ℂ, dot (Complex.exp (φ * Complex.I) * z) (Complex.exp (φ * Complex.I) * w)
      = dot z w := by
    intro z w
    have h := Complex.exp_ofReal_mul_I_re φ
    have h' := Complex.exp_ofReal_mul_I_im φ
    simp only [dot, Complex.mul_re, Complex.mul_im, h, h']
    linear_combination (z.re * w.re + z.im * w.im) * Real.cos_sq_add_sin_sq φ
  simp only [inner_config, rot_apply, key]

theorem rot_hasDerivAt (φ : ℝ) : HasDerivAt rot ((rot φ).comp rotJ) φ := by
  have h1 : HasDerivAt (fun φ : ℝ => Complex.exp (φ * Complex.I))
      (Complex.exp (φ * Complex.I) * Complex.I) φ := by
    have := ((hasDerivAt_id (φ : ℂ)).mul_const Complex.I).cexp.comp_ofReal
    simpa using this
  have h2 := h1.smul_const (ContinuousLinearMap.id ℝ Config)
  have e : (rot φ).comp rotJ
      = (Complex.exp (φ * Complex.I) * Complex.I) • ContinuousLinearMap.id ℝ Config := by
    ext x i
    simp [mul_assoc]
  rw [e]
  exact h2

/-- The abstract angular momentum `⟪v, J q⟫` is the three-body angular momentum `Σ m_i q_i ∧ v_i`. -/
theorem angMom_wt {m : Fin 3 → ℝ} (hm : ∀ i, 0 ≤ m i) (q v : Fin 3 → ℂ) :
    ⟪wt m v, rotJ (wt m q)⟫ = angMom m q v := by
  simp only [inner_config, rotJ_apply, wt_apply, dot, angMom, wedge, Fin.sum_univ_three,
    Complex.real_smul, Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
    Complex.I_re, Complex.I_im]
  have e := fun i => Real.mul_self_sqrt (hm i)
  linear_combination ((q 0).re * (v 0).im - (q 0).im * (v 0).re) * e 0
    + ((q 1).re * (v 1).im - (q 1).im * (v 1).re) * e 1
    + ((q 2).re * (v 2).im - (q 2).im * (v 2).re) * e 2


/-! ### The gradient of the potential -/

/-- The Fréchet derivative of `y ↦ 1 / |D y|` for a continuous linear map `D` into the plane. -/
theorem hasFDerivAt_norm_inv_clm {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (D : E →L[ℝ] ℂ) {x : E} (hx : D x ≠ 0) :
    HasFDerivAt (fun y => ‖D y‖⁻¹) (-(‖D x‖⁻¹ ^ 3) • (innerSL ℝ (D x)).comp D) x := by
  have hpos : 0 < ‖D x‖ := norm_pos_iff.mpr hx
  have h1 : HasFDerivAt (fun y => ‖D y‖ ^ 2) ((2 • innerSL ℝ (D x)).comp D) x :=
    (hasStrictFDerivAt_norm_sq (D x)).hasFDerivAt.comp x D.hasFDerivAt
  have h2 := h1.sqrt (pow_pos hpos 2).ne'
  have hne : √(‖D x‖ ^ 2) ≠ 0 := by rw [Real.sqrt_sq hpos.le]; exact hpos.ne'
  have h3 := (hasDerivAt_inv hne).comp_hasFDerivAt x h2
  convert h3 using 1
  · funext y
    simp [Real.sqrt_sq (norm_nonneg _)]
  · ext w
    simp only [Real.sqrt_sq hpos.le, smul_apply, ContinuousLinearMap.comp_apply,
      smul_eq_mul, nsmul_eq_mul]
    field_simp
    ring

/-- The position of body `i` as a continuous linear function of the mass-weighted configuration. -/
noncomputable def posL (m : Fin 3 → ℝ) (i : Fin 3) : Config →L[ℝ] ℂ :=
  (√(m i))⁻¹ • PiLp.proj 2 (fun _ : Fin 3 => ℂ) i

@[simp] theorem posL_apply (m : Fin 3 → ℝ) (i : Fin 3) (x : Config) : posL m i x = unwt m x i := rfl

/-- The force in mass-weighted coordinates: `(√m_i · a_i)_i`, with `a_i` the Newtonian accelerations. -/
noncomputable def force (m : Fin 3 → ℝ) (x : Config) : Config := wt m (accel m (unwt m x))

/-- The differential of `V`: `dV(x)·w = -⟪force x, w⟫`. -/
noncomputable def gradV (m : Fin 3 → ℝ) (x : Config) : Config →L[ℝ] ℝ := -innerSL ℝ (force m x)

/-- **`-∇V` is the Newtonian force** (in the mass metric), at every collision-free configuration. -/
theorem hasFDerivAt_V {m : Fin 3 → ℝ} (hm : ∀ i, 0 < m i) {x : Config}
    (hx : ∀ i j, i ≠ j → unwt m x i ≠ unwt m x j) : HasFDerivAt (V m) (gradV m x) x := by
  have pair := fun i j (hij : i ≠ j) =>
    (hasFDerivAt_norm_inv_clm (posL m i - posL m j) (x := x)
      (by simpa using sub_ne_zero.mpr (hx i j hij))).const_mul (m i * m j)
  have h := (((pair 0 1 (by decide)).add (pair 0 2 (by decide))).add (pair 1 2 (by decide))).neg
  convert h using 1
  · funext y
    simp [V, potential, div_eq_mul_inv]
  · obtain ⟨s, hs, rfl⟩ : ∃ s : Fin 3 → ℝ, (∀ i, 0 < s i) ∧ m = fun i => s i ^ 2 :=
      ⟨fun i => √(m i), fun i => Real.sqrt_pos.mpr (hm i), funext fun i => (Real.sq_sqrt (hm i).le).symm⟩
    ext w
    have := (hs 0).ne'
    have := (hs 1).ne'
    have := (hs 2).ne'
    simp only [gradV, force, neg_apply, innerSL_apply_apply, add_apply, smul_apply,
      ContinuousLinearMap.comp_apply, sub_apply, posL_apply]
    generalize unwt (fun i => s i ^ 2) x = q
    simp only [inner_config, inner_complex, wt_apply, Real.sqrt_sq (hs _).le, dot, Complex.real_smul, Complex.mul_re,
      Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, accel_re, accel_im, Fin.sum_univ_three,
      smul_eq_mul, Complex.sub_re, Complex.sub_im, unwt,
      norm_sub_rev (q 1) (q 0), norm_sub_rev (q 2) (q 0), norm_sub_rev (q 2) (q 1)]
    field_simp
    ring


/-! ### The bridge: a Newtonian three-body solution is a solution of the abstract system -/

/-- A curve of configurations is differentiable as soon as every body's position is. -/
theorem hasDerivAt_config {f : ℝ → Config} {f' : Config} {t : ℝ}
    (h : ∀ i, HasDerivAt (fun s => f s i) (f' i) t) : HasDerivAt f f' t := by
  have h1 : HasDerivAt (fun s => (fun i => f s i : Fin 3 → ℂ)) (fun i => f' i) t := hasDerivAt_pi.2 h
  exact ((PiLp.continuousLinearEquiv 2 ℝ (fun _ : Fin 3 => ℂ)).symm :
    (Fin 3 → ℂ) →L[ℝ] Config).hasFDerivAt.comp_hasDerivAt t h1

theorem hasDerivAt_wt (m : Fin 3 → ℝ) {f : ℝ → Fin 3 → ℂ} {f' : Fin 3 → ℂ} {t : ℝ}
    (h : ∀ i, HasDerivAt (fun s => f s i) (f' i) t) : HasDerivAt (fun s => wt m (f s)) (wt m f') t :=
  hasDerivAt_config fun i => (h i).const_smul (√(m i))

/-- **The bridge.**  A collision-free solution of the planar three-body equations with positive masses,
defined for all times, is a solution of the abstract system `x'' = -∇V(x)` on the mass-weighted
configuration space, with `V = -U`. -/
theorem isSolution_of_isNewton {m : Fin 3 → ℝ} (hm : ∀ i, 0 < m i) {q v : ℝ → Fin 3 → ℂ}
    (h : IsNewton m q v univ) :
    IsSolution (V m) (gradV m) (fun t => wt m (q t)) (fun t => wt m (v t))
      (fun t => wt m (accel m (q t))) where
  hq t := hasDerivAt_wt m (h.dq t (mem_univ t))
  hv t := hasDerivAt_wt m (h.dv t (mem_univ t))
  hV t := hasFDerivAt_V hm (by rw [unwt_wt hm]; exact h.noColl t (mem_univ t))
  newton t w := by simp [gradV, force, unwt_wt hm]

theorem homogAlong_V (m : Fin 3 → ℝ) (x : ℝ → Config) : HomogAlong (V m) 1 x :=
  fun t _ hc => V_homog m (x t) hc


/-! ### One orbit: negative energy and the virial theorem for relative periodic solutions -/

section OneOrbit

variable {m : Fin 3 → ℝ} {q v : ℝ → Fin 3 → ℂ} {τ θ : ℝ}

theorem inner_return (hper : ∀ i, q τ i = Complex.exp (θ * Complex.I) * q 0 i)
    (hperv : ∀ i, v τ i = Complex.exp (θ * Complex.I) * v 0 i) :
    ⟪wt m (q τ), wt m (v τ)⟫ = ⟪wt m (q 0), wt m (v 0)⟫ := by
  rw [funext hper, funext hperv, ← rot_wt, ← rot_wt, rot_isometry]

/-- **Negative energy.**  A collision-free relative periodic solution of the three-body problem
(`q(τ) = e^{iθ} q(0)`, `v(τ) = e^{iθ} v(0)`, `τ > 0`, positive masses) has `E < 0`. -/
theorem energy_neg_of_relPeriodic (hm : ∀ i, 0 < m i) (h : IsNewton m q v univ) (hτ : 0 < τ)
    (hper : ∀ i, q τ i = Complex.exp (θ * Complex.I) * q 0 i)
    (hperv : ∀ i, v τ i = Complex.exp (θ * Complex.I) * v 0 i) :
    energy m (q 0) (v 0) < 0 := by
  rw [← energy_wt hm]
  refine (isSolution_of_isNewton hm h).energy_neg (homogAlong_V m _) one_lt_two (fun t => ?_) hτ
    (inner_return hper hperv)
  rw [V_wt hm, neg_lt_zero]
  exact potential_pos hm (h.noColl t (mem_univ t))

/-- **The virial theorem** for a relative periodic solution of the three-body problem:
`∫₀^τ 2K dt = 2 |E| τ`, i.e. `⟨K⟩ = -E` (and so `⟨U⟩ = -2E`, action `= 3|E|τ`). -/
theorem virial_of_relPeriodic (hm : ∀ i, 0 < m i) (h : IsNewton m q v univ)
    (hper : ∀ i, q τ i = Complex.exp (θ * Complex.I) * q 0 i)
    (hperv : ∀ i, v τ i = Complex.exp (θ * Complex.I) * v 0 i) :
    ∫ t in (0 : ℝ)..τ, 2 * kinetic m (v t) = -2 * energy m (q 0) (v 0) * τ := by
  have key := (isSolution_of_isNewton hm h).virial_kinetic (homogAlong_V m _) (inner_return hper hperv)
  rw [energy_wt hm] at key
  have e : (fun t => 2 * kinetic m (v t)) = fun t => ‖wt m (v t)‖ ^ 2 := by
    funext t
    rw [← norm_sq_wt (fun i => (hm i).le)]
    ring
  rw [e]
  linarith

end OneOrbit

/-! ### The linearised force -/

/-- The linearisation of the Newtonian acceleration at the configuration `q` in the direction `ξ`. -/
noncomputable def accelLin (m : Fin 3 → ℝ) (q ξ : Fin 3 → ℂ) (i : Fin 3) : ℂ :=
  ∑ j, (((m j / ‖q j - q i‖ ^ 3 : ℝ) : ℂ) * (ξ j - ξ i)
    - ((3 * m j * dot (q j - q i) (ξ j - ξ i) / ‖q j - q i‖ ^ 5 : ℝ) : ℂ) * (q j - q i))

/-- Along a differentiable curve of collision-free configurations, the acceleration is differentiable,
with derivative the linearised acceleration. -/
theorem accel_hasDerivAt (m : Fin 3 → ℝ) {q : ℝ → Fin 3 → ℂ} {ξ : Fin 3 → ℂ} {s₀ : ℝ}
    (hq : ∀ i, HasDerivAt (fun s => q s i) (ξ i) s₀) (hnc : ∀ i j, i ≠ j → q s₀ i ≠ q s₀ j)
    (i : Fin 3) : HasDerivAt (fun s => accel m (q s) i) (accelLin m (q s₀) ξ i) s₀ := by
  unfold accel accelLin
  refine HasDerivAt.fun_sum fun j _ => ?_
  by_cases hji : j = i
  · subst hji
    simpa using hasDerivAt_const s₀ (0 : ℂ)
  · have hz : HasDerivAt (fun s => q s j - q s i) (ξ j - ξ i) s₀ := (hq j).sub (hq i)
    have hne : q s₀ j - q s₀ i ≠ 0 := sub_ne_zero.mpr (hnc j i hji)
    have hr : ‖q s₀ j - q s₀ i‖ ≠ 0 := norm_ne_zero_iff.mpr hne
    have hn : HasDerivAt (fun s => ‖q s j - q s i‖⁻¹)
        (-dot (q s₀ j - q s₀ i) (ξ j - ξ i) / ‖q s₀ j - q s₀ i‖ ^ 3) s₀ := hasDerivAt_norm_inv hz hne
    have hc : HasDerivAt (fun s => ((m j * ‖q s j - q s i‖⁻¹ ^ 3 : ℝ) : ℂ))
        ((m j * (3 * ‖q s₀ j - q s₀ i‖⁻¹ ^ 2
          * (-dot (q s₀ j - q s₀ i) (ξ j - ξ i) / ‖q s₀ j - q s₀ i‖ ^ 3)) : ℝ) : ℂ) s₀ := by
      simpa using ((hn.pow 3).const_mul (m j)).ofReal_comp
    have hp : HasDerivAt (fun s => ((m j * ‖q s j - q s i‖⁻¹ ^ 3 : ℝ) : ℂ) * (q s j - q s i)) _ s₀ :=
      hc.mul hz
    convert hp using 1
    · funext s
      simp [div_eq_mul_inv]
    · push_cast
      field_simp
      ring


/-! ### Families of relative periodic three-body orbits, fixed masses -/

/-- Chain rule for a fixed potential along a curve of configurations (`δV = 0`). -/
theorem hasDerivAt_comp_add_zero {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F]
    {U : F → ℝ} {U' : F →L[ℝ] ℝ} {X : ℝ → F} {ξ : F} {s₀ : ℝ}
    (hU : HasFDerivAt U U' (X s₀)) (hX : HasDerivAt X ξ s₀) :
    HasDerivAt (fun s => U (X s)) (U' ξ + 0) s₀ := by
  have h1 : HasDerivAt (fun s => U (X s)) (U' ξ) s₀ := hU.comp_hasDerivAt s₀ hX
  exact h1.congr_deriv (by simp)

/-- **A one-parameter family of relative periodic solutions of the planar three-body problem**, with
fixed masses, differentiable in the parameter at `s₀`.  Everything is stated in the plain coordinates of
`Newton.lean`: `q s t i` is the position of body `i` at time `t` in the `s`-th orbit.

* `sol`  : every member (near `s₀`) is a collision-free solution of Newton's equations for all times;
* `per`, `perv` : it is relative periodic, `q(τ) = e^{iθ} q(0)` and `v(τ) = e^{iθ} v(0)`, with relative
  period `τ s` and rotation angle `θ s`;
* `hτ`, `hθ` : `τ`, `θ` are differentiable at `s₀`;
* `hξ`, `hη` : positions and velocities are differentiable in `s` at `s₀`, at every fixed time; the
  derivatives are `ξ`, `η`;
* `jac1`, `jac2` : the variation is a Jacobi field, `ξ' = η` and `η' = DF(q)·ξ` (the linearised force;
  this is the symmetry of mixed partial derivatives, `∂ₜ∂ₛ = ∂ₛ∂ₜ`);
* `hqj`, `hvj` : positions and velocities are jointly differentiable in `(s, t)` at the single point
  `(s₀, τ s₀)`.

All of these hold for a `C¹` curve of initial data of relative periodic orbits (smooth dependence of the
flow on initial conditions; not formalised here). -/
structure NewtonFamily (m : Fin 3 → ℝ) (q v : ℝ → ℝ → Fin 3 → ℂ) (τ θ : ℝ → ℝ)
    (s₀ τ' θ' : ℝ) (ξ η : ℝ → Fin 3 → ℂ) : Prop where
  sol : ∀ᶠ s in 𝓝 s₀, IsNewton m (q s) (v s) univ
  per : ∀ᶠ s in 𝓝 s₀, ∀ i, q s (τ s) i = Complex.exp (θ s * Complex.I) * q s 0 i
  perv : ∀ᶠ s in 𝓝 s₀, ∀ i, v s (τ s) i = Complex.exp (θ s * Complex.I) * v s 0 i
  hτ : HasDerivAt τ τ' s₀
  hθ : HasDerivAt θ θ' s₀
  hξ : ∀ t i, HasDerivAt (fun s => q s t i) (ξ t i) s₀
  hη : ∀ t i, HasDerivAt (fun s => v s t i) (η t i) s₀
  jac1 : ∀ t i, HasDerivAt (fun r => ξ r i) (η t i) t
  jac2 : ∀ t i, HasDerivAt (fun r => η r i) (accelLin m (q s₀ t) (ξ t) i) t
  hqj : ∀ i, DifferentiableAt ℝ (fun p : ℝ × ℝ => q p.1 p.2 i) (s₀, τ s₀)
  hvj : ∀ i, DifferentiableAt ℝ (fun p : ℝ × ℝ => v p.1 p.2 i) (s₀, τ s₀)

namespace NewtonFamily

variable {m : Fin 3 → ℝ} {q v : ℝ → ℝ → Fin 3 → ℂ} {τ θ : ℝ → ℝ} {s₀ τ' θ' : ℝ}
  {ξ η : ℝ → Fin 3 → ℂ}

/-- The derivative of the energy along the family (at `t = 0`). -/
noncomputable def energyDeriv (m : Fin 3 → ℝ) (q v : ℝ → ℝ → Fin 3 → ℂ) (s₀ : ℝ)
    (ξ η : ℝ → Fin 3 → ℂ) : ℝ :=
  ⟪wt m (v s₀ 0), wt m (η 0)⟫ + gradV m (wt m (q s₀ 0)) (wt m (ξ 0))

/-- The energy is differentiable along the family. -/
theorem energy_hasDerivAt (hm : ∀ i, 0 < m i) (h : NewtonFamily m q v τ θ s₀ τ' θ' ξ η) :
    HasDerivAt (fun s => energy m (q s 0) (v s 0)) (energyDeriv m q v s₀ ξ η) s₀ := by
  have h0 := isSolution_of_isNewton hm h.sol.self_of_nhds
  have h1 := ((hasDerivAt_wt m (h.hη 0)).norm_sq).const_mul (1 / 2 : ℝ)
  have h2 := (h0.hV 0).comp_hasDerivAt s₀ (hasDerivAt_wt m (h.hξ 0))
  have h3 := h1.add h2
  convert h3 using 1
  · funext s
    exact (energy_wt hm _ _).symm
  · unfold energyDeriv
    ring

/-- **The bridge for families**: a family of relative periodic three-body orbits satisfies the
hypotheses of the abstract first law (`FirstLaw.RelPeriodicFamily`) on the mass-weighted configuration
space, with the fixed potential `V = -U` (so `δV = 0`), rotation group `rot`, and `α = 1`. -/
theorem relPeriodicFamily (hm : ∀ i, 0 < m i) (h : NewtonFamily m q v τ θ s₀ τ' θ' ξ η) :
    RelPeriodicFamily (fun _ => V m) (fun _ => gradV m) 1 rot rotJ
      (fun s t => wt m (q s t)) (fun s t => wt m (v s t)) (fun s t => wt m (accel m (q s t)))
      (fun s => energy m (q s 0) (v s 0)) τ θ s₀ (energyDeriv m q v s₀ ξ η) τ' θ'
      (fun t => wt m (ξ t)) (fun t => wt m (η t)) (fun t => wt m (accelLin m (q s₀ t) (ξ t)))
      (fun _ => 0) where
  hRiso := rot_isometry
  hRder := rot_hasDerivAt
  hsol := h.sol.mono fun s hs => isSolution_of_isNewton hm hs
  hhom := Eventually.of_forall fun s => homogAlong_V m _
  hE := Eventually.of_forall fun s => (energy_wt hm _ _).symm
  hper := h.per.mono fun s hs => by rw [funext hs, rot_wt]
  hperv := h.perv.mono fun s hs => by rw [funext hs, rot_wt]
  hEd := h.energy_hasDerivAt hm
  hτ := h.hτ
  hθ := h.hθ
  hξ t := hasDerivAt_wt m (h.hξ t)
  hη t := hasDerivAt_wt m (h.hη t)
  hζ t := hasDerivAt_wt m
    (accel_hasDerivAt m (h.hξ t) (h.sol.self_of_nhds.noColl t (mem_univ t)))
  hVs t := by
    have h0 := isSolution_of_isNewton hm h.sol.self_of_nhds
    exact hasDerivAt_comp_add_zero (h0.hV t) (hasDerivAt_wt m (h.hξ t))
  hδV := continuous_const
  hξη t := hasDerivAt_wt m (h.jac1 t)
  hηζ t := hasDerivAt_wt m (h.jac2 t)
  hQj := (differentiableAt_piLp 2).2 fun i => (h.hqj i).const_smul (√(m i))
  hWj := (differentiableAt_piLp 2).2 fun i => (h.hvj i).const_smul (√(m i))

/-- **The first law of relative periodic three-body families** (Hénon 1977, scale-invariant form), as a
statement about Newton's equations.  With `E = K - U`, `L = Σ m_i q_i ∧ v_i` and `T* = τ |E|^{3/2}`:

`E < 0`   and   `dT*/ds = (1/2) |E|^{1/2} L · dθ/ds`,   i.e.  `dT* = (1/2) L* dθ`,  `L* = L |E|^{1/2}`. -/
theorem first_law (hm : ∀ i, 0 < m i) (h : NewtonFamily m q v τ θ s₀ τ' θ' ξ η) (hτpos : 0 < τ s₀) :
    energy m (q s₀ 0) (v s₀ 0) < 0 ∧
    HasDerivAt (fun s => τ s * (-energy m (q s 0) (v s 0)) ^ ((3 : ℝ) / 2))
      ((-energy m (q s₀ 0) (v s₀ 0)) ^ ((1 : ℝ) / 2) * (angMom m (q s₀ 0) (v s₀ 0) * θ' / 2)) s₀ := by
  have hneg : ∀ t, V m (wt m (q s₀ t)) < 0 := fun t => by
    rw [V_wt hm, neg_lt_zero]
    exact potential_pos hm (h.sol.self_of_nhds.noColl t (mem_univ t))
  obtain ⟨hE, hd⟩ := (h.relPeriodicFamily hm).first_law_newton hneg hτpos
  refine ⟨hE, ?_⟩
  convert hd using 1
  simp [angMom_wt (fun i => (hm i).le)]

/-- **The first law, unscaled**: `3 τ E' + 2 E τ' + L θ' = 0` along a family of relative periodic
three-body orbits (`E'` the derivative of the energy along the family). -/
theorem first_law_unscaled (hm : ∀ i, 0 < m i) (h : NewtonFamily m q v τ θ s₀ τ' θ' ξ η) :
    3 * τ s₀ * energyDeriv m q v s₀ ξ η + 2 * energy m (q s₀ 0) (v s₀ 0) * τ'
      + angMom m (q s₀ 0) (v s₀ 0) * θ' = 0 := by
  have key := (h.relPeriodicFamily hm).unscaled
  simp only [angMom_wt (fun i => (hm i).le), intervalIntegral.integral_zero, mul_zero] at key
  linarith

/-- **Kepler's third law for three-body families**: along a family of relative periodic orbits with
constant rotation angle (in particular a family of periodic orbits), `T* = τ |E|^{3/2}` is stationary. -/
theorem kepler_third (hm : ∀ i, 0 < m i) (h : NewtonFamily m q v τ θ s₀ τ' θ' ξ η) (hτpos : 0 < τ s₀)
    (hθ' : θ' = 0) :
    HasDerivAt (fun s => τ s * (-energy m (q s 0) (v s 0)) ^ ((3 : ℝ) / 2)) 0 s₀ := by
  have hd := (h.first_law hm hτpos).2
  convert hd using 1
  simp [hθ']

/-- **Stationarity at zero angular momentum**: at an orbit with `L = 0`, `T*` is stationary along every
family of relative periodic orbits through it (whatever the rotation angle does). -/
theorem stationary_of_angMom_zero (hm : ∀ i, 0 < m i) (h : NewtonFamily m q v τ θ s₀ τ' θ' ξ η)
    (hτpos : 0 < τ s₀) (hL : angMom m (q s₀ 0) (v s₀ 0) = 0) :
    HasDerivAt (fun s => τ s * (-energy m (q s 0) (v s 0)) ^ ((3 : ℝ) / 2)) 0 s₀ := by
  have hd := (h.first_law hm hτpos).2
  convert hd using 1
  simp [hL]

end NewtonFamily


/-! ### Families with varying masses: the mass form of the first law -/

/-- The derivative of the mass-weighted coordinates `wt (m s) (q s)` when both the masses and the
configuration move: `(√m_i ξ_i + (μ_i / (2√m_i)) q_i)_i`, with `μ = dm/ds`, `ξ = dq/ds`. -/
noncomputable def wtDeriv (m μ : Fin 3 → ℝ) (q ξ : Fin 3 → ℂ) : Config :=
  WithLp.toLp 2 (fun i => (√(m i) : ℝ) • ξ i + (μ i / (2 * √(m i))) • q i)

@[simp] theorem wtDeriv_apply (m μ : Fin 3 → ℝ) (q ξ : Fin 3 → ℂ) (i : Fin 3) :
    wtDeriv m μ q ξ i = (√(m i) : ℝ) • ξ i + (μ i / (2 * √(m i))) • q i := rfl

theorem hasDerivAt_wt_var {m : ℝ → Fin 3 → ℝ} {μ : Fin 3 → ℝ} {f : ℝ → Fin 3 → ℂ} {f' : Fin 3 → ℂ}
    {s₀ : ℝ} (hm : ∀ i, HasDerivAt (fun s => m s i) (μ i) s₀) (hpos : ∀ i, 0 < m s₀ i)
    (h : ∀ i, HasDerivAt (fun s => f s i) (f' i) s₀) :
    HasDerivAt (fun s => wt (m s) (f s)) (wtDeriv (m s₀) μ (f s₀) f') s₀ :=
  hasDerivAt_config fun i => ((hm i).sqrt (hpos i).ne').smul (h i)

/-- `wtDeriv` is linear in `(q, ξ)`: differentiation along a curve at fixed masses. -/
theorem hasDerivAt_wtDeriv (m μ : Fin 3 → ℝ) {f g : ℝ → Fin 3 → ℂ} {f' g' : Fin 3 → ℂ} {t : ℝ}
    (hf : ∀ i, HasDerivAt (fun r => f r i) (f' i) t) (hg : ∀ i, HasDerivAt (fun r => g r i) (g' i) t) :
    HasDerivAt (fun r => wtDeriv m μ (f r) (g r)) (wtDeriv m μ f' g') t :=
  hasDerivAt_config fun i => ((hg i).const_smul (√(m i))).add ((hf i).const_smul (μ i / (2 * √(m i))))

/-- The acceleration along a curve of configurations **and masses**: the derivative is the linearised
acceleration plus the acceleration produced by the mass increments (`accel` is linear in the masses). -/
theorem accel_hasDerivAt_var {m : ℝ → Fin 3 → ℝ} {μ : Fin 3 → ℝ} {q : ℝ → Fin 3 → ℂ} {ξ : Fin 3 → ℂ}
    {s₀ : ℝ} (hm : ∀ i, HasDerivAt (fun s => m s i) (μ i) s₀)
    (hq : ∀ i, HasDerivAt (fun s => q s i) (ξ i) s₀) (hnc : ∀ i j, i ≠ j → q s₀ i ≠ q s₀ j)
    (i : Fin 3) :
    HasDerivAt (fun s => accel (m s) (q s) i) (accelLin (m s₀) (q s₀) ξ i + accel μ (q s₀) i) s₀ := by
  unfold accel accelLin
  rw [← Finset.sum_add_distrib]
  refine HasDerivAt.fun_sum fun j _ => ?_
  by_cases hji : j = i
  · subst hji
    simpa using hasDerivAt_const s₀ (0 : ℂ)
  · have hz : HasDerivAt (fun s => q s j - q s i) (ξ j - ξ i) s₀ := (hq j).sub (hq i)
    have hne : q s₀ j - q s₀ i ≠ 0 := sub_ne_zero.mpr (hnc j i hji)
    have hr : ‖q s₀ j - q s₀ i‖ ≠ 0 := norm_ne_zero_iff.mpr hne
    have hn : HasDerivAt (fun s => ‖q s j - q s i‖⁻¹)
        (-dot (q s₀ j - q s₀ i) (ξ j - ξ i) / ‖q s₀ j - q s₀ i‖ ^ 3) s₀ := hasDerivAt_norm_inv hz hne
    have hc : HasDerivAt (fun s => ((m s j * ‖q s j - q s i‖⁻¹ ^ 3 : ℝ) : ℂ))
        ((μ j * ‖q s₀ j - q s₀ i‖⁻¹ ^ 3 + m s₀ j * (3 * ‖q s₀ j - q s₀ i‖⁻¹ ^ 2
          * (-dot (q s₀ j - q s₀ i) (ξ j - ξ i) / ‖q s₀ j - q s₀ i‖ ^ 3)) : ℝ) : ℂ) s₀ := by
      simpa using ((hm j).mul (hn.pow 3)).ofReal_comp
    have hp : HasDerivAt (fun s => ((m s j * ‖q s j - q s i‖⁻¹ ^ 3 : ℝ) : ℂ) * (q s j - q s i)) _ s₀ :=
      hc.mul hz
    convert hp using 1
    · funext s
      simp [div_eq_mul_inv]
    · push_cast
      field_simp
      ring

/-- The derivative of the force function `U` along a curve of configurations and masses. -/
noncomputable def potentialDeriv (m μ : Fin 3 → ℝ) (q ξ : Fin 3 → ℂ) : ℝ :=
  ((μ 0 * m 1 + m 0 * μ 1) / ‖q 0 - q 1‖ - m 0 * m 1 * dot (q 0 - q 1) (ξ 0 - ξ 1) / ‖q 0 - q 1‖ ^ 3)
  + ((μ 0 * m 2 + m 0 * μ 2) / ‖q 0 - q 2‖ - m 0 * m 2 * dot (q 0 - q 2) (ξ 0 - ξ 2) / ‖q 0 - q 2‖ ^ 3)
  + ((μ 1 * m 2 + m 1 * μ 2) / ‖q 1 - q 2‖ - m 1 * m 2 * dot (q 1 - q 2) (ξ 1 - ξ 2) / ‖q 1 - q 2‖ ^ 3)

theorem potential_hasDerivAt_var {m : ℝ → Fin 3 → ℝ} {μ : Fin 3 → ℝ} {q : ℝ → Fin 3 → ℂ}
    {ξ : Fin 3 → ℂ} {s₀ : ℝ} (hm : ∀ i, HasDerivAt (fun s => m s i) (μ i) s₀)
    (hq : ∀ i, HasDerivAt (fun s => q s i) (ξ i) s₀) (hnc : ∀ i j, i ≠ j → q s₀ i ≠ q s₀ j) :
    HasDerivAt (fun s => potential (m s) (q s)) (potentialDeriv (m s₀) μ (q s₀) ξ) s₀ := by
  have pair : ∀ i j, i ≠ j → HasDerivAt (fun s => m s i * m s j * ‖q s i - q s j‖⁻¹)
      ((μ i * m s₀ j + m s₀ i * μ j) * ‖q s₀ i - q s₀ j‖⁻¹
        + m s₀ i * m s₀ j * (-dot (q s₀ i - q s₀ j) (ξ i - ξ j) / ‖q s₀ i - q s₀ j‖ ^ 3)) s₀ := by
    intro i j hij
    have hz : HasDerivAt (fun s => q s i - q s j) (ξ i - ξ j) s₀ := (hq i).sub (hq j)
    exact ((hm i).mul (hm j)).mul (hasDerivAt_norm_inv hz (sub_ne_zero.mpr (hnc i j hij)))
  have h := ((pair 0 1 (by decide)).add (pair 0 2 (by decide))).add (pair 1 2 (by decide))
  convert h using 1
  · funext s
    simp [potential, div_eq_mul_inv]
  · unfold potentialDeriv
    ring


/-- `δV`: the derivative of the potential `V = -U` in the masses at a **frozen mass-weighted
configuration** (so the positions `q_i = x_i / √m_i` move with the masses):
`δV = -Σ_{i≠j} μ_i m_j / r_ij + (1/2) Σ_i μ_i q_i · a_i`.
(In the double sum the terms `j = i` are `x / 0 = 0`.) -/
noncomputable def massDeltaV (m μ : Fin 3 → ℝ) (q : Fin 3 → ℂ) : ℝ :=
  -(∑ i, ∑ j, μ i * m j / ‖q i - q j‖) + 1 / 2 * ∑ i, μ i * dot (q i) (accel m q i)

/-- The chain rule in mass-weighted coordinates: `dV·(dx/ds) + δV = -dU/ds`. -/
theorem gradV_wtDeriv {m : Fin 3 → ℝ} (hm : ∀ i, 0 < m i) (μ : Fin 3 → ℝ) {q : Fin 3 → ℂ}
    (hq : ∀ i j, i ≠ j → q i ≠ q j) (ξ : Fin 3 → ℂ) :
    gradV m (wt m q) (wtDeriv m μ q ξ) + massDeltaV m μ q = -potentialDeriv m μ q ξ := by
  obtain ⟨s, hs, rfl⟩ : ∃ s : Fin 3 → ℝ, (∀ i, 0 < s i) ∧ m = fun i => s i ^ 2 :=
    ⟨fun i => √(m i), fun i => Real.sqrt_pos.mpr (hm i), funext fun i => (Real.sq_sqrt (hm i).le).symm⟩
  have := (hs 0).ne'
  have := (hs 1).ne'
  have := (hs 2).ne'
  simp only [gradV, force, unwt_wt hm, neg_apply, innerSL_apply_apply, inner_config, wt_apply,
    wtDeriv_apply, Real.sqrt_sq (hs _).le, dot, Complex.real_smul, Complex.mul_re, Complex.mul_im,
    Complex.add_re, Complex.add_im, Complex.ofReal_re, Complex.ofReal_im, accel_re, accel_im,
    Fin.sum_univ_three, Complex.sub_re, Complex.sub_im, massDeltaV, potentialDeriv, sub_self, norm_zero,
    div_zero, norm_sub_rev (q 1) (q 0), norm_sub_rev (q 2) (q 0), norm_sub_rev (q 2) (q 1)]
  have h01 : ‖q 0 - q 1‖ ≠ 0 := norm_ne_zero_iff.mpr (sub_ne_zero.mpr (hq 0 1 (by decide)))
  have h02 : ‖q 0 - q 2‖ ≠ 0 := norm_ne_zero_iff.mpr (sub_ne_zero.mpr (hq 0 2 (by decide)))
  have h12 : ‖q 1 - q 2‖ ≠ 0 := norm_ne_zero_iff.mpr (sub_ne_zero.mpr (hq 1 2 (by decide)))
  generalize ‖q 0 - q 1‖ = r01 at h01 ⊢
  generalize ‖q 0 - q 2‖ = r02 at h02 ⊢
  generalize ‖q 1 - q 2‖ = r12 at h12 ⊢
  field_simp
  ring


/-- The energy attributed to body `i`: its kinetic energy plus the whole of every pair term it takes
part in, `K_i + U_i = m_i |v_i|² / 2 + Σ_{j ≠ i} m_i m_j / r_ij` (the term `j = i` of the sum is
`x / 0 = 0`).  The *share* of body `i` on a relative periodic orbit is `s_i = ⟨K_i + U_i⟩ / (2 |E|)`. -/
noncomputable def shareEnergy (m : Fin 3 → ℝ) (q v : Fin 3 → ℂ) (i : Fin 3) : ℝ :=
  m i * ‖v i‖ ^ 2 / 2 + ∑ j, m i * m j / ‖q i - q j‖

theorem sum_shareEnergy (m : Fin 3 → ℝ) (q v : Fin 3 → ℂ) :
    ∑ i, shareEnergy m q v i = kinetic m v + 2 * potential m q := by
  simp only [shareEnergy, kinetic, potential, Fin.sum_univ_three, sub_self, norm_zero, div_zero,
    norm_sub_rev (q 1) (q 0), norm_sub_rev (q 2) (q 0), norm_sub_rev (q 2) (q 1)]
  ring

theorem dot_rot (φ : ℝ) (z w : ℂ) :
    dot (Complex.exp (φ * Complex.I) * z) (Complex.exp (φ * Complex.I) * w) = dot z w := by
  have h := Complex.exp_ofReal_mul_I_re φ
  have h' := Complex.exp_ofReal_mul_I_im φ
  simp only [dot, Complex.mul_re, Complex.mul_im, h, h']
  linear_combination (z.re * w.re + z.im * w.im) * Real.cos_sq_add_sin_sq φ

section MassIntegral

variable {m : Fin 3 → ℝ} {q v : ℝ → Fin 3 → ℂ} {τ θ : ℝ}

theorem continuous_pos (h : IsNewton m q v univ) (i : Fin 3) : Continuous fun t => q t i :=
  continuous_iff_continuousAt.2 fun t => (h.dq t (mem_univ t) i).continuousAt

theorem continuous_vel (h : IsNewton m q v univ) (i : Fin 3) : Continuous fun t => v t i :=
  continuous_iff_continuousAt.2 fun t => (h.dv t (mem_univ t) i).continuousAt

theorem continuous_accel (h : IsNewton m q v univ) (m' : Fin 3 → ℝ) (i : Fin 3) :
    Continuous fun t => accel m' (q t) i :=
  continuous_iff_continuousAt.2 fun t =>
    (accel_hasDerivAt m' (h.dq t (mem_univ t)) (h.noColl t (mem_univ t)) i).continuousAt

theorem continuous_inv_dist (h : IsNewton m q v univ) (c : ℝ) (i j : Fin 3) :
    Continuous fun t => c / ‖q t i - q t j‖ := by
  by_cases hij : i = j
  · subst hij
    simpa using continuous_const
  · simp only [div_eq_mul_inv]
    exact continuous_const.mul (continuous_iff_continuousAt.2 fun t =>
      (hasDerivAt_norm_inv ((h.dq t (mem_univ t) i).sub (h.dq t (mem_univ t) j))
        (sub_ne_zero.mpr (h.noColl t (mem_univ t) i j hij))).continuousAt)

theorem continuous_dot {f g : ℝ → ℂ} (hf : Continuous f) (hg : Continuous g) :
    Continuous fun t => dot (f t) (g t) :=
  ((Complex.continuous_re.comp hf).mul (Complex.continuous_re.comp hg)).add
    ((Complex.continuous_im.comp hf).mul (Complex.continuous_im.comp hg))

theorem continuous_sum3 {f : Fin 3 → ℝ → ℝ} (h : ∀ i, Continuous (f i)) :
    Continuous fun t => ∑ i, f i t :=
  continuous_finsetSum _ fun i _ => h i

theorem continuous_massDeltaV (h : IsNewton m q v univ) (μ : Fin 3 → ℝ) :
    Continuous fun t => massDeltaV m μ (q t) := by
  have c1 : Continuous fun t => ∑ i, ∑ j, μ i * m j / ‖q t i - q t j‖ :=
    continuous_sum3 (f := fun i t => ∑ j, μ i * m j / ‖q t i - q t j‖) fun i =>
      continuous_sum3 (f := fun j t => μ i * m j / ‖q t i - q t j‖) fun j =>
        continuous_inv_dist h _ i j
  have c2 : Continuous fun t => ∑ i, μ i * dot (q t i) (accel m (q t) i) :=
    continuous_sum3 (f := fun i t => μ i * dot (q t i) (accel m (q t) i)) fun i =>
      continuous_const.mul (continuous_dot (continuous_pos h i) (continuous_accel h m i))
  exact c1.neg.add (continuous_const.mul c2)

theorem continuous_shareEnergy (h : IsNewton m q v univ) (i : Fin 3) :
    Continuous fun t => shareEnergy m (q t) (v t) i := by
  have c1 : Continuous fun t => m i * ‖v t i‖ ^ 2 / 2 :=
    (continuous_const.mul ((continuous_vel h i).norm.pow 2)).div_const 2
  have c2 : Continuous fun t => ∑ j, m i * m j / ‖q t i - q t j‖ :=
    continuous_sum3 (f := fun j t => m i * m j / ‖q t i - q t j‖) fun j => continuous_inv_dist h _ i j
  exact c1.add c2

theorem continuous_kinetic (h : IsNewton m q v univ) : Continuous fun t => kinetic m (v t) :=
  continuous_sum3 (f := fun i t => m i * ‖v t i‖ ^ 2 / 2) fun i =>
    (continuous_const.mul ((continuous_vel h i).norm.pow 2)).div_const 2

/-- **The mass term of the first law is the sum of the shares.**  On a relative periodic solution,
`-∫₀^τ δV dt = Σ_i (μ_i / m_i) ∫₀^τ (K_i + U_i) dt`.
Proof: `Σ (μ_i/m_i)(K_i + U_i) + δV = d/dt [(1/2) Σ μ_i q_i · v_i]`, and `q_i · v_i` is invariant under
rotations, so it returns to its initial value after one relative period. -/
theorem integral_massDeltaV (hm : ∀ i, 0 < m i) (h : IsNewton m q v univ) (μ : Fin 3 → ℝ)
    (hper : ∀ i, q τ i = Complex.exp (θ * Complex.I) * q 0 i)
    (hperv : ∀ i, v τ i = Complex.exp (θ * Complex.I) * v 0 i) :
    -∫ t in (0 : ℝ)..τ, massDeltaV m μ (q t)
      = ∑ i, μ i / m i * ∫ t in (0 : ℝ)..τ, shareEnergy m (q t) (v t) i := by
  -- the function whose derivative is the difference
  have hG : ∀ t, HasDerivAt (fun t => 1 / 2 * ∑ i, μ i * dot (q t i) (v t i))
      ((∑ i, μ i / m i * shareEnergy m (q t) (v t) i) + massDeltaV m μ (q t)) t := by
    intro t
    have x := fun i => hasDerivAt_re (h.dq t (mem_univ t) i)
    have y := fun i => hasDerivAt_im (h.dq t (mem_univ t) i)
    have vx := fun i => hasDerivAt_re (h.dv t (mem_univ t) i)
    have vy := fun i => hasDerivAt_im (h.dv t (mem_univ t) i)
    have term := fun i => (((x i).mul (vx i)).add ((y i).mul (vy i))).const_mul (μ i)
    have hsum := (((term 0).add (term 1)).add (term 2)).const_mul (1 / 2 : ℝ)
    convert hsum using 1
    · funext s
      simp [dot, Fin.sum_univ_three]
    · have := (hm 0).ne'
      have := (hm 1).ne'
      have := (hm 2).ne'
      simp only [shareEnergy, massDeltaV, dot, Fin.sum_univ_three, Complex.sq_norm,
        Complex.normSq_apply, sub_self, norm_zero, div_zero]
      field_simp
      ring
  have hcs : Continuous fun t => ∑ i, μ i / m i * shareEnergy m (q t) (v t) i :=
    continuous_finsetSum _ fun i _ => continuous_const.mul (continuous_shareEnergy h i)
  have hcd := continuous_massDeltaV h μ
  have hint := intervalIntegral.integral_eq_sub_of_hasDerivAt (a := 0) (b := τ) (fun t _ => hG t)
    ((hcs.add hcd).intervalIntegrable _ _)
  have hret : (1 / 2 * ∑ i, μ i * dot (q τ i) (v τ i)) = 1 / 2 * ∑ i, μ i * dot (q 0 i) (v 0 i) := by
    simp only [hper, hperv, dot_rot]
  rw [hret, sub_self, intervalIntegral.integral_add (hcs.intervalIntegrable _ _)
    (hcd.intervalIntegrable _ _)] at hint
  have hsum : ∫ t in (0 : ℝ)..τ, ∑ i, μ i / m i * shareEnergy m (q t) (v t) i
      = ∑ i, μ i / m i * ∫ t in (0 : ℝ)..τ, shareEnergy m (q t) (v t) i := by
    rw [intervalIntegral.integral_finsetSum (f := fun i t => μ i / m i * shareEnergy m (q t) (v t) i)
      (fun i _ => (continuous_const.mul (continuous_shareEnergy h i)).intervalIntegrable _ _)]
    simp only [intervalIntegral.integral_const_mul]
  rw [hsum] at hint
  linarith

/-- **The sum rule**: on a relative periodic solution the three share energies add up to
`∫₀^τ (K + 2U) dt = 5 |E| τ`.  (So the shares `s_i = ⟨K_i + U_i⟩ / (2|E|)` add up to `5/2`.) -/
theorem sum_integral_shareEnergy (hm : ∀ i, 0 < m i) (h : IsNewton m q v univ)
    (hper : ∀ i, q τ i = Complex.exp (θ * Complex.I) * q 0 i)
    (hperv : ∀ i, v τ i = Complex.exp (θ * Complex.I) * v 0 i) :
    ∑ i, ∫ t in (0 : ℝ)..τ, shareEnergy m (q t) (v t) i = -5 * energy m (q 0) (v 0) * τ := by
  rw [← intervalIntegral.integral_finsetSum (f := fun i t => shareEnergy m (q t) (v t) i)
    (fun i _ => (continuous_shareEnergy h i).intervalIntegrable _ _)]
  have hpt : ∀ t, ∑ i, shareEnergy m (q t) (v t) i
      = 3 / 2 * (2 * kinetic m (v t)) + -2 * energy m (q 0) (v 0) := by
    intro t
    have e := (isSolution_of_isNewton hm h).energy_const t
    simp only [energy_wt hm] at e
    rw [sum_shareEnergy]
    unfold energy at e ⊢
    linarith
  simp only [hpt]
  have hK : Continuous fun t => 2 * kinetic m (v t) := continuous_const.mul (continuous_kinetic h)
  rw [intervalIntegral.integral_add (f := fun t => 3 / 2 * (2 * kinetic m (v t)))
    (g := fun _ => -2 * energy m (q 0) (v 0)) ((continuous_const.mul hK).intervalIntegrable _ _)
    (continuous_const.intervalIntegrable _ _), intervalIntegral.integral_const_mul,
    virial_of_relPeriodic hm h hper hperv, intervalIntegral.integral_const]
  simp only [sub_zero, smul_eq_mul]
  ring

end MassIntegral


/-- **A one-parameter family of relative periodic three-body orbits with varying masses** `m s`,
differentiable in the parameter at `s₀`; `μ i` is the derivative of the mass of body `i`.
Same fields as `NewtonFamily`, except that the Jacobi equation carries the force of the mass increments:
`η' = DF(q)·ξ + a_μ(q)`, where `a_μ` is the Newtonian acceleration computed with the masses `μ`. -/
structure NewtonMassFamily (m : ℝ → Fin 3 → ℝ) (μ : Fin 3 → ℝ) (q v : ℝ → ℝ → Fin 3 → ℂ)
    (τ θ : ℝ → ℝ) (s₀ τ' θ' : ℝ) (ξ η : ℝ → Fin 3 → ℂ) : Prop where
  mpos : ∀ᶠ s in 𝓝 s₀, ∀ i, 0 < m s i
  hm : ∀ i, HasDerivAt (fun s => m s i) (μ i) s₀
  sol : ∀ᶠ s in 𝓝 s₀, IsNewton (m s) (q s) (v s) univ
  per : ∀ᶠ s in 𝓝 s₀, ∀ i, q s (τ s) i = Complex.exp (θ s * Complex.I) * q s 0 i
  perv : ∀ᶠ s in 𝓝 s₀, ∀ i, v s (τ s) i = Complex.exp (θ s * Complex.I) * v s 0 i
  hτ : HasDerivAt τ τ' s₀
  hθ : HasDerivAt θ θ' s₀
  hξ : ∀ t i, HasDerivAt (fun s => q s t i) (ξ t i) s₀
  hη : ∀ t i, HasDerivAt (fun s => v s t i) (η t i) s₀
  jac1 : ∀ t i, HasDerivAt (fun r => ξ r i) (η t i) t
  jac2 : ∀ t i, HasDerivAt (fun r => η r i)
    (accelLin (m s₀) (q s₀ t) (ξ t) i + accel μ (q s₀ t) i) t
  hqj : ∀ i, DifferentiableAt ℝ (fun p : ℝ × ℝ => q p.1 p.2 i) (s₀, τ s₀)
  hvj : ∀ i, DifferentiableAt ℝ (fun p : ℝ × ℝ => v p.1 p.2 i) (s₀, τ s₀)

namespace NewtonMassFamily

variable {m : ℝ → Fin 3 → ℝ} {μ : Fin 3 → ℝ} {q v : ℝ → ℝ → Fin 3 → ℂ} {τ θ : ℝ → ℝ}
  {s₀ τ' θ' : ℝ} {ξ η : ℝ → Fin 3 → ℂ}

/-- The derivative of the energy along the family. -/
noncomputable def energyDeriv (m : ℝ → Fin 3 → ℝ) (μ : Fin 3 → ℝ) (q v : ℝ → ℝ → Fin 3 → ℂ) (s₀ : ℝ)
    (ξ η : ℝ → Fin 3 → ℂ) : ℝ :=
  ⟪wt (m s₀) (v s₀ 0), wtDeriv (m s₀) μ (v s₀ 0) (η 0)⟫ - potentialDeriv (m s₀) μ (q s₀ 0) (ξ 0)

theorem energy_hasDerivAt (h : NewtonMassFamily m μ q v τ θ s₀ τ' θ' ξ η) :
    HasDerivAt (fun s => energy (m s) (q s 0) (v s 0)) (energyDeriv m μ q v s₀ ξ η) s₀ := by
  have hpos := h.mpos.self_of_nhds
  have h1 := ((hasDerivAt_wt_var h.hm hpos (h.hη 0)).norm_sq).const_mul (1 / 2 : ℝ)
  have h2 := potential_hasDerivAt_var h.hm (h.hξ 0) (h.sol.self_of_nhds.noColl 0 (mem_univ 0))
  have h3 := h1.sub h2
  have hev : (fun s => energy (m s) (q s 0) (v s 0))
      =ᶠ[𝓝 s₀] fun s => 1 / 2 * ‖wt (m s) (v s 0)‖ ^ 2 - potential (m s) (q s 0) := by
    filter_upwards [h.mpos] with s hs
    rw [norm_sq_wt (fun i => (hs i).le), energy]
  refine (h3.congr_of_eventuallyEq hev).congr_deriv ?_
  unfold energyDeriv
  ring

/-- **The bridge for families with varying masses**: the hypotheses of the abstract first law hold on the
mass-weighted configuration space, with the parameter-dependent potential `V (m s)` and
`δV = massDeltaV`. -/
theorem relPeriodicFamily (h : NewtonMassFamily m μ q v τ θ s₀ τ' θ' ξ η) :
    RelPeriodicFamily (fun s => V (m s)) (fun s => gradV (m s)) 1 rot rotJ
      (fun s t => wt (m s) (q s t)) (fun s t => wt (m s) (v s t))
      (fun s t => wt (m s) (accel (m s) (q s t)))
      (fun s => energy (m s) (q s 0) (v s 0)) τ θ s₀ (energyDeriv m μ q v s₀ ξ η) τ' θ'
      (fun t => wtDeriv (m s₀) μ (q s₀ t) (ξ t)) (fun t => wtDeriv (m s₀) μ (v s₀ t) (η t))
      (fun t => wtDeriv (m s₀) μ (accel (m s₀) (q s₀ t))
        (fun i => accelLin (m s₀) (q s₀ t) (ξ t) i + accel μ (q s₀ t) i))
      (fun t => massDeltaV (m s₀) μ (q s₀ t)) where
  hRiso := rot_isometry
  hRder := rot_hasDerivAt
  hsol := (h.mpos.and h.sol).mono fun s hs => isSolution_of_isNewton hs.1 hs.2
  hhom := Eventually.of_forall fun s => homogAlong_V (m s) _
  hE := h.mpos.mono fun s hs => (energy_wt hs _ _).symm
  hper := h.per.mono fun s hs => by rw [funext hs, rot_wt]
  hperv := h.perv.mono fun s hs => by rw [funext hs, rot_wt]
  hEd := h.energy_hasDerivAt
  hτ := h.hτ
  hθ := h.hθ
  hξ t := hasDerivAt_wt_var h.hm h.mpos.self_of_nhds (h.hξ t)
  hη t := hasDerivAt_wt_var h.hm h.mpos.self_of_nhds (h.hη t)
  hζ t := hasDerivAt_wt_var h.hm h.mpos.self_of_nhds
    (accel_hasDerivAt_var h.hm (h.hξ t) (h.sol.self_of_nhds.noColl t (mem_univ t)))
  hVs t := by
    have hnc := h.sol.self_of_nhds.noColl t (mem_univ t)
    have h1 := (potential_hasDerivAt_var h.hm (h.hξ t) hnc).neg
    have hev : (fun s => V (m s) (wt (m s) (q s t))) =ᶠ[𝓝 s₀] fun s => -potential (m s) (q s t) := by
      filter_upwards [h.mpos] with s hs using V_wt hs _
    exact (h1.congr_of_eventuallyEq hev).congr_deriv
      (gradV_wtDeriv h.mpos.self_of_nhds μ hnc (ξ t)).symm
  hδV := continuous_massDeltaV h.sol.self_of_nhds μ
  hξη t := hasDerivAt_wtDeriv (m s₀) μ (h.sol.self_of_nhds.dq t (mem_univ t)) (h.jac1 t)
  hηζ t := hasDerivAt_wtDeriv (m s₀) μ (h.sol.self_of_nhds.dv t (mem_univ t)) (h.jac2 t)
  hQj := (differentiableAt_piLp 2).2 fun i =>
    ((((h.hm i).sqrt (h.mpos.self_of_nhds i).ne').differentiableAt).comp (s₀, τ s₀)
      differentiableAt_fst).smul (h.hqj i)
  hWj := (differentiableAt_piLp 2).2 fun i =>
    ((((h.hm i).sqrt (h.mpos.self_of_nhds i).ne').differentiableAt).comp (s₀, τ s₀)
      differentiableAt_fst).smul (h.hvj i)

/-- **The first law with mass shares, for the Newtonian three-body problem.**
Along a family of relative periodic orbits whose masses also vary (`μ_i = dm_i/ds`), with
`T* = τ |E|^{3/2}`:

`E < 0`  and  `dT*/ds = (1/2) |E|^{1/2} ( L · dθ/ds + Σ_i (μ_i / m_i) ∫₀^τ (K_i + U_i) dt )`,

i.e. `d ln T* = (1/2)(L*/T*) dθ + Σ_i s_i d ln m_i` with the shares `s_i = ⟨K_i + U_i⟩ / (2|E|)`. -/
theorem first_law (h : NewtonMassFamily m μ q v τ θ s₀ τ' θ' ξ η) (hτpos : 0 < τ s₀) :
    energy (m s₀) (q s₀ 0) (v s₀ 0) < 0 ∧
    HasDerivAt (fun s => τ s * (-energy (m s) (q s 0) (v s 0)) ^ ((3 : ℝ) / 2))
      ((-energy (m s₀) (q s₀ 0) (v s₀ 0)) ^ ((1 : ℝ) / 2) *
        ((angMom (m s₀) (q s₀ 0) (v s₀ 0) * θ'
          + ∑ i, μ i / m s₀ i * ∫ t in (0 : ℝ)..τ s₀, shareEnergy (m s₀) (q s₀ t) (v s₀ t) i) / 2)) s₀ := by
  have hpos := h.mpos.self_of_nhds
  have h0 := h.sol.self_of_nhds
  have hneg : ∀ t, V (m s₀) (wt (m s₀) (q s₀ t)) < 0 := fun t => by
    rw [V_wt hpos, neg_lt_zero]
    exact potential_pos hpos (h0.noColl t (mem_univ t))
  obtain ⟨hE, hd⟩ := h.relPeriodicFamily.first_law_newton hneg hτpos
  refine ⟨hE, ?_⟩
  have hint := integral_massDeltaV hpos h0 μ h.per.self_of_nhds h.perv.self_of_nhds
  convert hd using 1
  rw [angMom_wt (fun i => (hpos i).le), ← hint]
  ring

/-- **The `5/2` law.**  If all masses are scaled at the same logarithmic rate (`μ_i = m_i`) and the
rotation angle is kept fixed, then `dT*/ds = (5/2) T*`: the scale-invariant period of a family of
relative periodic orbits is homogeneous of degree `5/2` in the masses. -/
theorem five_halves (h : NewtonMassFamily m μ q v τ θ s₀ τ' θ' ξ η) (hτpos : 0 < τ s₀)
    (hμ : ∀ i, μ i = m s₀ i) (hθ' : θ' = 0) :
    HasDerivAt (fun s => τ s * (-energy (m s) (q s 0) (v s 0)) ^ ((3 : ℝ) / 2))
      (5 / 2 * (τ s₀ * (-energy (m s₀) (q s₀ 0) (v s₀ 0)) ^ ((3 : ℝ) / 2))) s₀ := by
  obtain ⟨hE, hd⟩ := h.first_law hτpos
  have hpos := h.mpos.self_of_nhds
  have hsum := sum_integral_shareEnergy hpos h.sol.self_of_nhds h.per.self_of_nhds h.perv.self_of_nhds
  convert hd using 1
  have e1 : ∀ i, μ i / m s₀ i = 1 := fun i => by rw [hμ i, div_self (hpos i).ne']
  simp only [e1, one_mul, hsum, hθ', mul_zero, zero_add]
  have hE' : 0 < -energy (m s₀) (q s₀ 0) (v s₀ 0) := by linarith
  have e2 : (-energy (m s₀) (q s₀ 0) (v s₀ 0)) ^ ((3 : ℝ) / 2)
      = (-energy (m s₀) (q s₀ 0) (v s₀ 0)) ^ ((1 : ℝ) / 2) * (-energy (m s₀) (q s₀ 0) (v s₀ 0)) := by
    rw [← Real.rpow_add_one hE'.ne']
    norm_num
  rw [e2]
  ring

end NewtonMassFamily

end Ouroboros.ThreeBody.Bridge
