import Mathlib

/-!
# The first law of families of relative periodic orbits (session 20261211-three-body-ii, INTUITIONIST)

Setting: a natural mechanical system on a real inner product space `F` (for the planar `N`-body problem: the
mass-weighted configuration space), with a potential `V` that is positively homogeneous of degree `-α`
(Newton: `α = 1`, `V = -U`).  A solution is a triple `q, v, a : ℝ → F` with `q' = v`, `v' = a` and Newton's
equation in weak form `⟪a t, w⟫ = -(dV (q t)) w`.

Part 1 (one solution): Euler's identity, the Lagrange–Jacobi identity, conservation of energy, `E < 0`
for relative periodic solutions, and the virial theorem in integral form.

Part 2 (families): the scaling Noether identity for Jacobi fields and the first law.
-/

open Real Set Filter Topology
open scoped RealInnerProductSpace

namespace Ouroboros.ThreeBody.FirstLaw

variable {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-! ## Part 1: one solution -/

/-- **Euler's identity.** If `V` is differentiable at `x` and positively homogeneous of degree `-α` along
the ray through `x`, then `dV(x)·x = -α V(x)`. -/
theorem euler_homogeneous {V : F → ℝ} {V' : F →L[ℝ] ℝ} {x : F} {α : ℝ}
    (hV : HasFDerivAt V V' x)
    (hhom : ∀ c : ℝ, 0 < c → V (c • x) = c ^ (-α) * V x) :
    V' x = -α * V x := by
  have h1 : HasDerivAt (fun c : ℝ => c • x) x 1 := by
    simpa using (hasDerivAt_id (1 : ℝ)).smul_const x
  have hV1 : HasFDerivAt V V' ((1 : ℝ) • x) := by simpa using hV
  have h2 : HasDerivAt (fun c : ℝ => V (c • x)) (V' x) 1 := hV1.comp_hasDerivAt 1 h1
  have h3 : HasDerivAt (fun c : ℝ => c ^ (-α) * V x) (-α * V x) 1 := by
    have := (Real.hasDerivAt_rpow_const (x := (1 : ℝ)) (p := -α) (Or.inl one_ne_zero)).mul_const (V x)
    simpa using this
  have hev : (fun c : ℝ => V (c • x)) =ᶠ[𝓝 (1 : ℝ)] fun c : ℝ => c ^ (-α) * V x := by
    filter_upwards [lt_mem_nhds (zero_lt_one : (0 : ℝ) < 1)] with c hc using hhom c hc
  exact h2.unique (h3.congr_of_eventuallyEq hev)

/-- A solution of Newton's equation `q'' = -∇V(q)` on all of `ℝ`, written as a first-order system
(`q' = v`, `v' = a`) with the equation in weak form: `⟪a t, w⟫ = -(dV (q t)) w` for every `w`.
`V' x` is the Fréchet derivative of `V` at the points `x = q t` of the trajectory. -/
structure IsSolution (V : F → ℝ) (V' : F → F →L[ℝ] ℝ) (q v a : ℝ → F) : Prop where
  hq : ∀ t, HasDerivAt q (v t) t
  hv : ∀ t, HasDerivAt v (a t) t
  hV : ∀ t, HasFDerivAt V (V' (q t)) (q t)
  newton : ∀ t w, ⟪a t, w⟫ = -(V' (q t)) w

/-- `V` is positively homogeneous of degree `-α` along the rays through the points of the trajectory `q`. -/
def HomogAlong (V : F → ℝ) (α : ℝ) (q : ℝ → F) : Prop :=
  ∀ t, ∀ c : ℝ, 0 < c → V (c • q t) = c ^ (-α) * V (q t)

/-- **Lagrange–Jacobi, kinematic part.** `d/dt ⟪q, v⟫ = ‖v‖² + ⟪q, a⟫`. -/
theorem hasDerivAt_inner_qv {q v a : ℝ → F} {t : ℝ}
    (hq : HasDerivAt q (v t) t) (hv : HasDerivAt v (a t) t) :
    HasDerivAt (fun t => ⟪q t, v t⟫) (‖v t‖ ^ 2 + ⟪q t, a t⟫) t := by
  have := hq.inner ℝ hv
  convert this using 1
  rw [real_inner_self_eq_norm_sq]; ring

namespace IsSolution

variable {V : F → ℝ} {V' : F → F →L[ℝ] ℝ} {q v a : ℝ → F} {α : ℝ}

/-- For a homogeneous potential of degree `-α`: `⟪q, q''⟫ = α V(q)` along a solution. -/
theorem inner_q_a (h : IsSolution V V' q v a) (hom : HomogAlong V α q) (t : ℝ) :
    ⟪q t, a t⟫ = α * V (q t) := by
  rw [real_inner_comm, h.newton t (q t), euler_homogeneous (h.hV t) (hom t)]
  ring

/-- **Lagrange–Jacobi identity** for a homogeneous potential of degree `-α`:
`d/dt ⟪q, q'⟫ = ‖q'‖² + α V(q)` (so `Ï/2 = 2K + αV`; Newton: `2K - U`). -/
theorem lagrange_jacobi (h : IsSolution V V' q v a) (hom : HomogAlong V α q) (t : ℝ) :
    HasDerivAt (fun t => ⟪q t, v t⟫) (‖v t‖ ^ 2 + α * V (q t)) t := by
  have := hasDerivAt_inner_qv (h.hq t) (h.hv t)
  rwa [h.inner_q_a hom t] at this

/-- The energy `K + V` has zero derivative along a solution. -/
theorem hasDerivAt_energy (h : IsSolution V V' q v a) (t : ℝ) :
    HasDerivAt (fun t => 1 / 2 * ‖v t‖ ^ 2 + V (q t)) 0 t := by
  have h1 : HasDerivAt (fun t => ‖v t‖ ^ 2) (2 * ⟪v t, a t⟫) t := (h.hv t).norm_sq
  have h2 : HasDerivAt (fun t => V (q t)) ((V' (q t)) (v t)) t :=
    (h.hV t).comp_hasDerivAt t (h.hq t)
  have h3 := (h1.const_mul (1 / 2 : ℝ)).add h2
  convert h3 using 1
  have := h.newton t (v t)
  rw [real_inner_comm] at this
  rw [this]; ring

/-- **Conservation of energy.** -/
theorem energy_const (h : IsSolution V V' q v a) (t : ℝ) :
    1 / 2 * ‖v t‖ ^ 2 + V (q t) = 1 / 2 * ‖v 0‖ ^ 2 + V (q 0) := by
  have hd : Differentiable ℝ (fun t => 1 / 2 * ‖v t‖ ^ 2 + V (q t)) :=
    fun t => (h.hasDerivAt_energy t).differentiableAt
  exact is_const_of_deriv_eq_zero hd (fun t => (h.hasDerivAt_energy t).deriv) t 0

/-- **Negative energy.** A solution for an attractive (`V < 0`) homogeneous potential of degree `-α`,
`α < 2`, whose virial function `⟪q, q'⟫` returns to its initial value after a time `τ > 0` (in particular
every relative periodic solution) has negative energy.  Proof: Rolle, applied to `⟪q, q'⟫`. -/
theorem energy_neg (h : IsSolution V V' q v a) (hom : HomogAlong V α q) (hα : α < 2)
    (hneg : ∀ t, V (q t) < 0) {τ : ℝ} (hτ : 0 < τ) (hG : ⟪q τ, v τ⟫ = ⟪q 0, v 0⟫) :
    1 / 2 * ‖v 0‖ ^ 2 + V (q 0) < 0 := by
  have hc : ContinuousOn (fun t => ⟪q t, v t⟫) (Icc 0 τ) :=
    fun t _ => (h.lagrange_jacobi hom t).continuousAt.continuousWithinAt
  obtain ⟨c, _, hc0⟩ := exists_hasDerivAt_eq_zero hτ hc hG.symm
    (fun t _ => h.lagrange_jacobi hom t)
  rw [← h.energy_const c]
  nlinarith [hneg c]

/-- **Virial theorem, integral form.** If `⟪q, q'⟫` returns to its initial value after the time `τ`, then
`∫₀^τ (‖q'‖² + α V(q)) dt = 0`, i.e. `2⟨K⟩ = -α⟨V⟩`. -/
theorem virial_integral (h : IsSolution V V' q v a) (hom : HomogAlong V α q)
    {τ : ℝ} (hG : ⟪q τ, v τ⟫ = ⟪q 0, v 0⟫) :
    ∫ t in (0 : ℝ)..τ, (‖v t‖ ^ 2 + α * V (q t)) = 0 := by
  have hcont : Continuous (fun t => ‖v t‖ ^ 2 + α * V (q t)) := by
    have hv : Continuous v := continuous_iff_continuousAt.2 fun t => (h.hv t).continuousAt
    have hVq : Continuous (fun t => V (q t)) := continuous_iff_continuousAt.2 fun t =>
      ((h.hV t).comp_hasDerivAt t (h.hq t)).continuousAt
    exact (hv.norm.pow 2).add (continuous_const.mul hVq)
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun t _ => h.lagrange_jacobi hom t)
    (hcont.intervalIntegrable _ _)]
  simp [hG]

/-- **Virial theorem, action form.** With `E` the energy:
`(2 - α) ∫₀^τ ‖q'‖² dt = -2 α E τ`.  Newton (`α = 1`): `∫₀^τ 2K dt = -2 E τ = 2 |E| τ`. -/
theorem virial_kinetic (h : IsSolution V V' q v a) (hom : HomogAlong V α q)
    {τ : ℝ} (hG : ⟪q τ, v τ⟫ = ⟪q 0, v 0⟫) :
    (2 - α) * ∫ t in (0 : ℝ)..τ, ‖v t‖ ^ 2 = -2 * α * (1 / 2 * ‖v 0‖ ^ 2 + V (q 0)) * τ := by
  have hv : Continuous v := continuous_iff_continuousAt.2 fun t => (h.hv t).continuousAt
  have hK : Continuous (fun t => ‖v t‖ ^ 2) := hv.norm.pow 2
  have key := h.virial_integral hom hG
  have hrw : (fun t => ‖v t‖ ^ 2 + α * V (q t))
      = fun t => (1 - α / 2) * ‖v t‖ ^ 2 + α * (1 / 2 * ‖v 0‖ ^ 2 + V (q 0)) := by
    funext t
    have := h.energy_const t
    linear_combination α * this
  rw [hrw] at key
  have h1 : ∫ t in (0 : ℝ)..τ, ((1 - α / 2) * ‖v t‖ ^ 2 + α * (1 / 2 * ‖v 0‖ ^ 2 + V (q 0)))
      = (1 - α / 2) * (∫ t in (0 : ℝ)..τ, ‖v t‖ ^ 2) + τ * (α * (1 / 2 * ‖v 0‖ ^ 2 + V (q 0))) := by
    rw [intervalIntegral.integral_add (f := fun t => (1 - α / 2) * ‖v t‖ ^ 2)
      (g := fun _ => α * (1 / 2 * ‖v 0‖ ^ 2 + V (q 0)))
      ((continuous_const.mul hK).intervalIntegrable _ _) (continuous_const.intervalIntegrable _ _),
      intervalIntegral.integral_const_mul, intervalIntegral.integral_const]
    simp
  rw [h1] at key
  linear_combination 2 * key

end IsSolution

/-! ## Part 2: families.  The scaling Noether identity and the first law -/

/-- **The scaling Noether identity for Jacobi fields** (pointwise in time).
Let `(q, v, a)` be a solution and `(ξ, η, ζ)` a variation of it (`ξ' = η`, `η' = ζ`), with
* `hE`  : the linearised energy relation `δE = ⟪v, η⟫ + dV(q)·ξ + δV`,
* `hEu` : the linearised Euler relation `⟪ξ, a⟫ + ⟪q, ζ⟫ = α (dV(q)·ξ + δV)`,
where `δV` is the variation of the potential itself at the point `q t` (zero for a fixed potential; the
mass terms of the first law for the `N`-body problem).  Then
`d/dt (α ⟪v, ξ⟫ + 2 ⟪q, η⟫) = (2 + α) δE - (2 - α) δV`. -/
theorem scaling_noether {q v a ξ η ζ : ℝ → F} {V'q : F →L[ℝ] ℝ} {α δE δV t : ℝ}
    (hq : HasDerivAt q (v t) t) (hv : HasDerivAt v (a t) t)
    (hξ : HasDerivAt ξ (η t) t) (hη : HasDerivAt η (ζ t) t)
    (hN : ⟪a t, ξ t⟫ = -V'q (ξ t))
    (hE : δE = ⟪v t, η t⟫ + V'q (ξ t) + δV)
    (hEu : ⟪ξ t, a t⟫ + ⟪q t, ζ t⟫ = α * (V'q (ξ t) + δV)) :
    HasDerivAt (fun t => α * ⟪v t, ξ t⟫ + 2 * ⟪q t, η t⟫) ((2 + α) * δE - (2 - α) * δV) t := by
  have h1 := ((hv.inner ℝ hξ).const_mul α).add ((hq.inner ℝ hη).const_mul 2)
  convert h1 using 1
  rw [real_inner_comm] at hEu
  rw [hE]
  linear_combination (2 - α) * hN - 2 * hEu

/-- The generator `J` of a one-parameter group of isometries is skew. -/
theorem generator_skew {R : ℝ → F →L[ℝ] F} {J : F →L[ℝ] F}
    (hRiso : ∀ φ x y, ⟪R φ x, R φ y⟫ = ⟪x, y⟫)
    (hRder : ∀ φ, HasDerivAt R ((R φ).comp J) φ) (x y : F) :
    ⟪x, J y⟫ = -⟪J x, y⟫ := by
  have hx : HasDerivAt (fun φ => R φ x) (R 0 (J x)) 0 := by
    simpa using (hRder 0).clm_apply (hasDerivAt_const (0 : ℝ) x)
  have hy : HasDerivAt (fun φ => R φ y) (R 0 (J y)) 0 := by
    simpa using (hRder 0).clm_apply (hasDerivAt_const (0 : ℝ) y)
  have h1 := hx.inner ℝ hy
  have h2 : HasDerivAt (fun φ => ⟪R φ x, R φ y⟫) 0 0 := by
    have : (fun φ => ⟪R φ x, R φ y⟫) = fun _ => ⟪x, y⟫ := funext fun φ => hRiso φ x y
    rw [this]; exact hasDerivAt_const _ _
  have h3 := h1.unique h2
  simp only [hRiso] at h3
  linarith

/-- **Derivative of the relative periodicity condition.**  If `X s (τ s) = R (θ s) (X s 0)` for `s` near
`s₀`, then `∂ₛX + τ' ∂ₜX = θ' R J X₀ + R ∂ₛX₀` at `(s₀, τ s₀)`. -/
theorem boundary_deriv {R : ℝ → F →L[ℝ] F} {J : F →L[ℝ] F} {X : ℝ → ℝ → F} {τ θ : ℝ → ℝ}
    {s₀ τ' θ' : ℝ} {xs xt x0 : F}
    (hRder : HasDerivAt R ((R (θ s₀)).comp J) (θ s₀))
    (hper : ∀ᶠ s in 𝓝 s₀, X s (τ s) = R (θ s) (X s 0))
    (hτ : HasDerivAt τ τ' s₀) (hθ : HasDerivAt θ θ' s₀)
    (hs : HasDerivAt (fun s => X s (τ s₀)) xs s₀)
    (ht : HasDerivAt (X s₀) xt (τ s₀))
    (h0 : HasDerivAt (fun s => X s 0) x0 s₀)
    (hj : DifferentiableAt ℝ (fun p : ℝ × ℝ => X p.1 p.2) (s₀, τ s₀)) :
    xs + τ' • xt = θ' • R (θ s₀) (J (X s₀ 0)) + R (θ s₀) x0 := by
  set D := fderiv ℝ (fun p : ℝ × ℝ => X p.1 p.2) (s₀, τ s₀) with hD
  have hjD : HasFDerivAt (fun p : ℝ × ℝ => X p.1 p.2) D (s₀, τ s₀) := hj.hasFDerivAt
  -- the two partial derivatives
  have hD1 : D (1, 0) = xs := by
    have hc : HasDerivAt (fun s : ℝ => (s, τ s₀)) ((1 : ℝ), (0 : ℝ)) s₀ :=
      (hasDerivAt_id s₀).prodMk (hasDerivAt_const s₀ (τ s₀))
    have := hjD.comp_hasDerivAt s₀ hc
    exact this.unique hs
  have hD2 : D (0, 1) = xt := by
    have hc : HasDerivAt (fun t : ℝ => (s₀, t)) ((0 : ℝ), (1 : ℝ)) (τ s₀) :=
      (hasDerivAt_const (τ s₀) s₀).prodMk (hasDerivAt_id (τ s₀))
    have hjD' : HasFDerivAt (fun p : ℝ × ℝ => X p.1 p.2) D ((fun t : ℝ => (s₀, t)) (τ s₀)) := hjD
    have := hjD'.comp_hasDerivAt (τ s₀) hc
    exact this.unique ht
  -- the left side along the diagonal
  have hL : HasDerivAt (fun s => X s (τ s)) (xs + τ' • xt) s₀ := by
    have hc : HasDerivAt (fun s : ℝ => (s, τ s)) ((1 : ℝ), τ') s₀ := (hasDerivAt_id s₀).prodMk hτ
    have := hjD.comp_hasDerivAt s₀ hc
    have hsplit : ((1 : ℝ), τ') = ((1 : ℝ), (0 : ℝ)) + τ' • ((0 : ℝ), (1 : ℝ)) := by
      ext <;> simp
    rw [hsplit, map_add, map_smul, hD1, hD2] at this
    exact this
  -- the right side
  have hR : HasDerivAt (fun s => R (θ s) (X s 0))
      (θ' • R (θ s₀) (J (X s₀ 0)) + R (θ s₀) x0) s₀ := by
    have h1 : HasDerivAt (fun s => R (θ s)) (θ' • (R (θ s₀)).comp J) s₀ := hRder.scomp s₀ hθ
    have := h1.clm_apply h0
    simpa using this
  exact hL.unique (hR.congr_of_eventuallyEq hper)

/-- **The first law, unscaled form, with a parameter-dependent potential.**

Data: a one-parameter family `s ↦ (Q s, W s, A s)` of solutions (position, velocity, acceleration) for
potentials `V s`, each positively homogeneous of degree `-α` along the trajectories; each solution is
relative periodic, `Q s (τ s) = R (θ s) (Q s 0)` and the same for velocities, where `R` is a one-parameter
group of linear isometries with generator `J` (planar rotations: `J` = rotation by a right angle, and
`⟪W s 0, J (Q s 0)⟫` is the angular momentum).  `E s` is the energy of the `s`-th solution.

Regularity hypotheses (all at the single parameter value `s₀`):
* `hξ, hη, hζ` : `Q, W, A` are differentiable in `s` at every fixed time, with derivatives `ξ, η, ζ`;
* `hξη, hηζ`  : the variation is a Jacobi field, `ξ' = η`, `η' = ζ` (symmetry of mixed partials);
* `hQj, hWj`  : `Q` and `W` are jointly differentiable at the end point `(s₀, τ s₀)`;
* `hVs`       : `s ↦ V s (Q s t)` has derivative `dV(q)·ξ + δV t`; this defines `δV t`, the variation of
                the potential itself at the frozen configuration (`δV = 0` for a fixed potential);
* `hδV`       : `δV` is continuous;
* `E, τ, θ` are differentiable at `s₀`.

Conclusion: `(2+α) τ E' + 2α E τ' + (2-α) L θ' = (2-α) ∫₀^τ δV dt`.
Newton (`α = 1`): `3 τ dE + 2 E dτ + L dθ = ∫₀^τ δV dt`. -/
theorem first_law_unscaled_param
    {V : ℝ → F → ℝ} {V' : ℝ → F → F →L[ℝ] ℝ} {α : ℝ}
    {R : ℝ → F →L[ℝ] F} {J : F →L[ℝ] F}
    {Q W A : ℝ → ℝ → F} {E τ θ : ℝ → ℝ} {s₀ E' τ' θ' : ℝ} {ξ η ζ : ℝ → F} {δV : ℝ → ℝ}
    (hRiso : ∀ φ x y, ⟪R φ x, R φ y⟫ = ⟪x, y⟫)
    (hRder : ∀ φ, HasDerivAt R ((R φ).comp J) φ)
    (hsol : ∀ᶠ s in 𝓝 s₀, IsSolution (V s) (V' s) (Q s) (W s) (A s))
    (hhom : ∀ᶠ s in 𝓝 s₀, HomogAlong (V s) α (Q s))
    (hE : ∀ᶠ s in 𝓝 s₀, E s = 1 / 2 * ‖W s 0‖ ^ 2 + V s (Q s 0))
    (hper : ∀ᶠ s in 𝓝 s₀, Q s (τ s) = R (θ s) (Q s 0))
    (hperv : ∀ᶠ s in 𝓝 s₀, W s (τ s) = R (θ s) (W s 0))
    (hEd : HasDerivAt E E' s₀) (hτ : HasDerivAt τ τ' s₀) (hθ : HasDerivAt θ θ' s₀)
    (hξ : ∀ t, HasDerivAt (fun s => Q s t) (ξ t) s₀)
    (hη : ∀ t, HasDerivAt (fun s => W s t) (η t) s₀)
    (hζ : ∀ t, HasDerivAt (fun s => A s t) (ζ t) s₀)
    (hVs : ∀ t, HasDerivAt (fun s => V s (Q s t)) (V' s₀ (Q s₀ t) (ξ t) + δV t) s₀)
    (hδV : Continuous δV)
    (hξη : ∀ t, HasDerivAt ξ (η t) t) (hηζ : ∀ t, HasDerivAt η (ζ t) t)
    (hQj : DifferentiableAt ℝ (fun p : ℝ × ℝ => Q p.1 p.2) (s₀, τ s₀))
    (hWj : DifferentiableAt ℝ (fun p : ℝ × ℝ => W p.1 p.2) (s₀, τ s₀)) :
    (2 + α) * τ s₀ * E' + 2 * α * E s₀ * τ' + (2 - α) * ⟪W s₀ 0, J (Q s₀ 0)⟫ * θ'
      = (2 - α) * ∫ t in (0 : ℝ)..τ s₀, δV t := by
  have h0 := hsol.self_of_nhds
  have hom0 := hhom.self_of_nhds
  have hE0 := hE.self_of_nhds
  -- the linearised energy relation
  have hlinE : ∀ t, E' = ⟪W s₀ t, η t⟫ + V' s₀ (Q s₀ t) (ξ t) + δV t := by
    intro t
    have hev : E =ᶠ[𝓝 s₀] fun s => 1 / 2 * ‖W s t‖ ^ 2 + V s (Q s t) := by
      filter_upwards [hsol, hE] with s hs hEs
      rw [hEs, hs.energy_const t]
    have hd : HasDerivAt (fun s => 1 / 2 * ‖W s t‖ ^ 2 + V s (Q s t))
        (1 / 2 * (2 * ⟪W s₀ t, η t⟫) + (V' s₀ (Q s₀ t) (ξ t) + δV t)) s₀ :=
      (((hη t).norm_sq).const_mul (1 / 2 : ℝ)).add (hVs t)
    have := hEd.unique (hd.congr_of_eventuallyEq hev)
    rw [this]; ring
  -- the linearised Euler relation
  have hlinEu : ∀ t, ⟪ξ t, A s₀ t⟫ + ⟪Q s₀ t, ζ t⟫ = α * (V' s₀ (Q s₀ t) (ξ t) + δV t) := by
    intro t
    have hev : (fun s => ⟪Q s t, A s t⟫) =ᶠ[𝓝 s₀] fun s => α * V s (Q s t) := by
      filter_upwards [hsol, hhom] with s hs hh
      exact hs.inner_q_a hh t
    have hd1 : HasDerivAt (fun s => ⟪Q s t, A s t⟫) (⟪Q s₀ t, ζ t⟫ + ⟪ξ t, A s₀ t⟫) s₀ :=
      (hξ t).inner ℝ (hζ t)
    have hd2 : HasDerivAt (fun s => α * V s (Q s t)) (α * (V' s₀ (Q s₀ t) (ξ t) + δV t)) s₀ :=
      (hVs t).const_mul α
    have := hd1.unique (hd2.congr_of_eventuallyEq hev)
    linarith
  -- the Noether identity, integrated over one relative period
  have hΓ : ∀ t, HasDerivAt (fun t => α * ⟪W s₀ t, ξ t⟫ + 2 * ⟪Q s₀ t, η t⟫)
      ((2 + α) * E' - (2 - α) * δV t) t := fun t =>
    scaling_noether (h0.hq t) (h0.hv t) (hξη t) (hηζ t) (h0.newton t (ξ t)) (hlinE t) (hlinEu t)
  have hint : ∫ t in (0 : ℝ)..τ s₀, ((2 + α) * E' - (2 - α) * δV t)
      = (α * ⟪W s₀ (τ s₀), ξ (τ s₀)⟫ + 2 * ⟪Q s₀ (τ s₀), η (τ s₀)⟫)
        - (α * ⟪W s₀ 0, ξ 0⟫ + 2 * ⟪Q s₀ 0, η 0⟫) :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt (fun t _ => hΓ t)
      ((continuous_const.sub (continuous_const.mul hδV)).intervalIntegrable _ _)
  have hint2 : ∫ t in (0 : ℝ)..τ s₀, ((2 + α) * E' - (2 - α) * δV t)
      = (2 + α) * E' * τ s₀ - (2 - α) * ∫ t in (0 : ℝ)..τ s₀, δV t := by
    rw [intervalIntegral.integral_sub (f := fun _ => (2 + α) * E') (g := fun t => (2 - α) * δV t)
      (continuous_const.intervalIntegrable _ _)
      ((continuous_const.mul hδV).intervalIntegrable _ _), intervalIntegral.integral_const,
      intervalIntegral.integral_const_mul]
    simp only [sub_zero, smul_eq_mul]; ring
  have e1 := hint2.symm.trans hint
  -- the boundary terms
  have hB1 := boundary_deriv (hRder (θ s₀)) hper hτ hθ (hξ (τ s₀)) (h0.hq (τ s₀)) (hξ 0) hQj
  have hB2 := boundary_deriv (hRder (θ s₀)) hperv hτ hθ (hη (τ s₀)) (h0.hv (τ s₀)) (hη 0) hWj
  have hP1 := hper.self_of_nhds
  have hP2 := hperv.self_of_nhds
  have hw : ∀ x, ⟪W s₀ (τ s₀), R (θ s₀) x⟫ = ⟪W s₀ 0, x⟫ := fun x => by rw [hP2, hRiso]
  have hq' : ∀ x, ⟪Q s₀ (τ s₀), R (θ s₀) x⟫ = ⟪Q s₀ 0, x⟫ := fun x => by rw [hP1, hRiso]
  have I1 : ⟪W s₀ (τ s₀), ξ (τ s₀)⟫
      = θ' * ⟪W s₀ 0, J (Q s₀ 0)⟫ + ⟪W s₀ 0, ξ 0⟫ - τ' * ‖W s₀ (τ s₀)‖ ^ 2 := by
    have : ξ (τ s₀) = θ' • R (θ s₀) (J (Q s₀ 0)) + R (θ s₀) (ξ 0) - τ' • W s₀ (τ s₀) :=
      eq_sub_of_add_eq hB1
    rw [this, inner_sub_right, inner_add_right, inner_smul_right, inner_smul_right, hw, hw,
      real_inner_self_eq_norm_sq]
  have I2 : ⟪Q s₀ (τ s₀), η (τ s₀)⟫
      = θ' * ⟪Q s₀ 0, J (W s₀ 0)⟫ + ⟪Q s₀ 0, η 0⟫ - τ' * ⟪Q s₀ (τ s₀), A s₀ (τ s₀)⟫ := by
    have : η (τ s₀) = θ' • R (θ s₀) (J (W s₀ 0)) + R (θ s₀) (η 0) - τ' • A s₀ (τ s₀) :=
      eq_sub_of_add_eq hB2
    rw [this, inner_sub_right, inner_add_right, inner_smul_right, inner_smul_right, hq', hq']
  have sk : ⟪Q s₀ 0, J (W s₀ 0)⟫ = -⟪W s₀ 0, J (Q s₀ 0)⟫ := by
    rw [generator_skew hRiso hRder, real_inner_comm]
  have eu := h0.inner_q_a hom0 (τ s₀)
  have en : E s₀ = 1 / 2 * ‖W s₀ (τ s₀)‖ ^ 2 + V s₀ (Q s₀ (τ s₀)) := by
    rw [hE0, h0.energy_const (τ s₀)]
  linear_combination e1 + α * I1 + 2 * I2 + 2 * θ' * sk - 2 * τ' * eu + 2 * α * τ' * en

/-- **The first law, unscaled form, fixed potential** (fixed masses):
`(2+α) τ E' + 2α E τ' + (2-α) L θ' = 0`.  Newton: `3 τ dE + 2 E dτ + L dθ = 0`.
Same hypotheses as `first_law_unscaled_param` with a potential that does not depend on the parameter. -/
theorem first_law_unscaled
    {V : F → ℝ} {V' : F → F →L[ℝ] ℝ} {α : ℝ}
    {R : ℝ → F →L[ℝ] F} {J : F →L[ℝ] F}
    {Q W A : ℝ → ℝ → F} {E τ θ : ℝ → ℝ} {s₀ E' τ' θ' : ℝ} {ξ η ζ : ℝ → F}
    (hRiso : ∀ φ x y, ⟪R φ x, R φ y⟫ = ⟪x, y⟫)
    (hRder : ∀ φ, HasDerivAt R ((R φ).comp J) φ)
    (hsol : ∀ᶠ s in 𝓝 s₀, IsSolution V V' (Q s) (W s) (A s))
    (hhom : ∀ᶠ s in 𝓝 s₀, HomogAlong V α (Q s))
    (hE : ∀ᶠ s in 𝓝 s₀, E s = 1 / 2 * ‖W s 0‖ ^ 2 + V (Q s 0))
    (hper : ∀ᶠ s in 𝓝 s₀, Q s (τ s) = R (θ s) (Q s 0))
    (hperv : ∀ᶠ s in 𝓝 s₀, W s (τ s) = R (θ s) (W s 0))
    (hEd : HasDerivAt E E' s₀) (hτ : HasDerivAt τ τ' s₀) (hθ : HasDerivAt θ θ' s₀)
    (hξ : ∀ t, HasDerivAt (fun s => Q s t) (ξ t) s₀)
    (hη : ∀ t, HasDerivAt (fun s => W s t) (η t) s₀)
    (hζ : ∀ t, HasDerivAt (fun s => A s t) (ζ t) s₀)
    (hξη : ∀ t, HasDerivAt ξ (η t) t) (hηζ : ∀ t, HasDerivAt η (ζ t) t)
    (hQj : DifferentiableAt ℝ (fun p : ℝ × ℝ => Q p.1 p.2) (s₀, τ s₀))
    (hWj : DifferentiableAt ℝ (fun p : ℝ × ℝ => W p.1 p.2) (s₀, τ s₀)) :
    (2 + α) * τ s₀ * E' + 2 * α * E s₀ * τ' + (2 - α) * ⟪W s₀ 0, J (Q s₀ 0)⟫ * θ' = 0 := by
  have h0 := hsol.self_of_nhds
  have hVs : ∀ t, HasDerivAt (fun s => V (Q s t)) (V' (Q s₀ t) (ξ t) + (fun _ : ℝ => (0 : ℝ)) t) s₀ := by
    intro t
    have h1 : HasDerivAt (fun s => V (Q s t)) (V' (Q s₀ t) (ξ t)) s₀ :=
      (h0.hV t).comp_hasDerivAt s₀ (hξ t)
    exact h1.congr_deriv (by simp)
  have key := first_law_unscaled_param (V := fun _ => V) (V' := fun _ => V') (δV := fun _ => 0)
    hRiso hRder hsol hhom hE hper hperv hEd hτ hθ hξ hη hζ hVs continuous_const hξη hηζ hQj hWj
  simpa using key

/-- **Negative energy in a relative periodic family**: for an attractive potential, `α < 2`, `τ > 0`. -/
theorem energy_neg_of_relPeriodic
    {V : F → ℝ} {V' : F → F →L[ℝ] ℝ} {α : ℝ} {Rθ : F →L[ℝ] F} {q v a : ℝ → F} {τ : ℝ}
    (hRiso : ∀ x y, ⟪Rθ x, Rθ y⟫ = ⟪x, y⟫)
    (h : IsSolution V V' q v a) (hom : HomogAlong V α q) (hα : α < 2)
    (hneg : ∀ t, V (q t) < 0) (hτ : 0 < τ)
    (hper : q τ = Rθ (q 0)) (hperv : v τ = Rθ (v 0)) :
    1 / 2 * ‖v 0‖ ^ 2 + V (q 0) < 0 :=
  h.energy_neg hom hα hneg hτ (by rw [hper, hperv, hRiso])

/-- **From the unscaled to the scale-invariant form** (calculus only).  With `p = (2+α)/(2α)` and
`T* = τ (-E)^p`: if `(2+α) τ E' + 2α E τ' + c = 0` then `(T*)' = (-E)^(p-1) · c / (2α)`. -/
theorem scaled_of_unscaled {E τ : ℝ → ℝ} {s₀ E' τ' α c : ℝ}
    (hEd : HasDerivAt E E' s₀) (hτ : HasDerivAt τ τ' s₀) (hα : 0 < α) (hEneg : E s₀ < 0)
    (h : (2 + α) * τ s₀ * E' + 2 * α * E s₀ * τ' + c = 0) :
    HasDerivAt (fun s => τ s * (-E s) ^ ((2 + α) / (2 * α)))
      ((-E s₀) ^ ((2 + α) / (2 * α) - 1) * (c / (2 * α))) s₀ := by
  have hpos : 0 < -E s₀ := by linarith
  set p : ℝ := (2 + α) / (2 * α) with hp
  have hpow : HasDerivAt (fun s => (-E s) ^ p) (-E' * p * (-E s₀) ^ (p - 1)) s₀ :=
    (hEd.neg).rpow_const (Or.inl hpos.ne')
  have hprod := hτ.mul hpow
  have hsplit : (-E s₀) ^ p = (-E s₀) ^ (p - 1) * (-E s₀) := by
    rw [← Real.rpow_add_one hpos.ne' (p - 1)]; ring_nf
  have hc : c / (2 * α) = -E s₀ * τ' - p * τ s₀ * E' := by
    rw [hp]; field_simp; linarith
  convert hprod using 1
  rw [hsplit, hc]; ring

/-- **Hypotheses of the first law**, bundled: a one-parameter family `s ↦ (Q s, W s, A s)` of relative
periodic solutions for potentials `V s` homogeneous of degree `-α`, with energy `E s`, relative period `τ s`
and rotation angle `θ s`, differentiable in the parameter at `s₀`.  See `first_law_unscaled_param` for the
meaning of every field. -/
structure RelPeriodicFamily (V : ℝ → F → ℝ) (V' : ℝ → F → F →L[ℝ] ℝ) (α : ℝ)
    (R : ℝ → F →L[ℝ] F) (J : F →L[ℝ] F) (Q W A : ℝ → ℝ → F) (E τ θ : ℝ → ℝ)
    (s₀ E' τ' θ' : ℝ) (ξ η ζ : ℝ → F) (δV : ℝ → ℝ) : Prop where
  /-- `R φ` is a linear isometry for every `φ` -/
  hRiso : ∀ φ x y, ⟪R φ x, R φ y⟫ = ⟪x, y⟫
  /-- `R` is a one-parameter family with generator `J`: `dR/dφ = R ∘ J` -/
  hRder : ∀ φ, HasDerivAt R ((R φ).comp J) φ
  /-- every member of the family (near `s₀`) is a solution of Newton's equation for `V s` -/
  hsol : ∀ᶠ s in 𝓝 s₀, IsSolution (V s) (V' s) (Q s) (W s) (A s)
  /-- `V s` is homogeneous of degree `-α` along the trajectories -/
  hhom : ∀ᶠ s in 𝓝 s₀, HomogAlong (V s) α (Q s)
  /-- `E s` is the energy of the `s`-th solution -/
  hE : ∀ᶠ s in 𝓝 s₀, E s = 1 / 2 * ‖W s 0‖ ^ 2 + V s (Q s 0)
  /-- relative periodicity of the positions -/
  hper : ∀ᶠ s in 𝓝 s₀, Q s (τ s) = R (θ s) (Q s 0)
  /-- relative periodicity of the velocities -/
  hperv : ∀ᶠ s in 𝓝 s₀, W s (τ s) = R (θ s) (W s 0)
  hEd : HasDerivAt E E' s₀
  hτ : HasDerivAt τ τ' s₀
  hθ : HasDerivAt θ θ' s₀
  hξ : ∀ t, HasDerivAt (fun s => Q s t) (ξ t) s₀
  hη : ∀ t, HasDerivAt (fun s => W s t) (η t) s₀
  hζ : ∀ t, HasDerivAt (fun s => A s t) (ζ t) s₀
  /-- defines `δV t`: the variation of the potential itself at the frozen configuration `Q s₀ t` -/
  hVs : ∀ t, HasDerivAt (fun s => V s (Q s t)) (V' s₀ (Q s₀ t) (ξ t) + δV t) s₀
  hδV : Continuous δV
  /-- the variation is a Jacobi field: `ξ' = η` -/
  hξη : ∀ t, HasDerivAt ξ (η t) t
  /-- the variation is a Jacobi field: `η' = ζ` -/
  hηζ : ∀ t, HasDerivAt η (ζ t) t
  hQj : DifferentiableAt ℝ (fun p : ℝ × ℝ => Q p.1 p.2) (s₀, τ s₀)
  hWj : DifferentiableAt ℝ (fun p : ℝ × ℝ => W p.1 p.2) (s₀, τ s₀)

namespace RelPeriodicFamily

variable {V : ℝ → F → ℝ} {V' : ℝ → F → F →L[ℝ] ℝ} {α : ℝ}
  {R : ℝ → F →L[ℝ] F} {J : F →L[ℝ] F} {Q W A : ℝ → ℝ → F} {E τ θ : ℝ → ℝ}
  {s₀ E' τ' θ' : ℝ} {ξ η ζ : ℝ → F} {δV : ℝ → ℝ}

/-- The unscaled first law: `(2+α) τ E' + 2α E τ' + (2-α) L θ' = (2-α) ∫₀^τ δV dt`. -/
theorem unscaled (h : RelPeriodicFamily V V' α R J Q W A E τ θ s₀ E' τ' θ' ξ η ζ δV) :
    (2 + α) * τ s₀ * E' + 2 * α * E s₀ * τ' + (2 - α) * ⟪W s₀ 0, J (Q s₀ 0)⟫ * θ'
      = (2 - α) * ∫ t in (0 : ℝ)..τ s₀, δV t :=
  first_law_unscaled_param h.hRiso h.hRder h.hsol h.hhom h.hE h.hper h.hperv h.hEd h.hτ h.hθ
    h.hξ h.hη h.hζ h.hVs h.hδV h.hξη h.hηζ h.hQj h.hWj

/-- The energy of a relative periodic solution of an attractive homogeneous problem is negative. -/
theorem energy_neg (h : RelPeriodicFamily V V' α R J Q W A E τ θ s₀ E' τ' θ' ξ η ζ δV)
    (hα2 : α < 2) (hneg : ∀ t, V s₀ (Q s₀ t) < 0) (hτpos : 0 < τ s₀) : E s₀ < 0 := by
  rw [h.hE.self_of_nhds]
  exact energy_neg_of_relPeriodic (h.hRiso (θ s₀)) h.hsol.self_of_nhds h.hhom.self_of_nhds hα2 hneg
    hτpos h.hper.self_of_nhds h.hperv.self_of_nhds

/-- **The first law of relative periodic families** (potential homogeneous of degree `-α`, `0 < α < 2`,
attractive).  With `p = (2+α)/(2α)`, `T* = τ (-E)^p` and `L = ⟪W s₀ 0, J (Q s₀ 0)⟫`:
`E < 0` and `dT*/ds = (-E)^(p-1) · (2-α)/(2α) · (L θ' - ∫₀^τ δV dt)`. -/
theorem first_law (h : RelPeriodicFamily V V' α R J Q W A E τ θ s₀ E' τ' θ' ξ η ζ δV)
    (hα0 : 0 < α) (hα2 : α < 2) (hneg : ∀ t, V s₀ (Q s₀ t) < 0) (hτpos : 0 < τ s₀) :
    E s₀ < 0 ∧ HasDerivAt (fun s => τ s * (-E s) ^ ((2 + α) / (2 * α)))
      ((-E s₀) ^ ((2 + α) / (2 * α) - 1) *
        ((2 - α) * (⟪W s₀ 0, J (Q s₀ 0)⟫ * θ' - ∫ t in (0 : ℝ)..τ s₀, δV t) / (2 * α))) s₀ := by
  have hE := h.energy_neg hα2 hneg hτpos
  refine ⟨hE, ?_⟩
  have hu := h.unscaled
  exact scaled_of_unscaled h.hEd h.hτ hα0 hE (by linarith)

/-- **The first law, Newtonian case** (`α = 1`, `V = -U`).  With `T* = τ |E|^{3/2}`:
`E < 0` and `dT*/ds = |E|^{1/2} · (L θ' - ∫₀^τ δV dt) / 2`.
For a fixed potential (`δV = 0`) this is `dT* = (1/2) L* dθ`, `L* = L |E|^{1/2}` (Hénon 1977 in
scale-invariant form); the term `-∫ δV` carries the mass shares. -/
theorem first_law_newton (h : RelPeriodicFamily V V' 1 R J Q W A E τ θ s₀ E' τ' θ' ξ η ζ δV)
    (hneg : ∀ t, V s₀ (Q s₀ t) < 0) (hτpos : 0 < τ s₀) :
    E s₀ < 0 ∧ HasDerivAt (fun s => τ s * (-E s) ^ ((3 : ℝ) / 2))
      ((-E s₀) ^ ((1 : ℝ) / 2) *
        ((⟪W s₀ 0, J (Q s₀ 0)⟫ * θ' - ∫ t in (0 : ℝ)..τ s₀, δV t) / 2)) s₀ := by
  obtain ⟨hE, hd⟩ := h.first_law one_pos (by norm_num) hneg hτpos
  refine ⟨hE, ?_⟩
  have e1 : ((2 : ℝ) + 1) / (2 * 1) = 3 / 2 := by norm_num
  have e2 : ((3 : ℝ) / 2) - 1 = 1 / 2 := by norm_num
  simp only [e1, e2] at hd
  convert hd using 1
  ring

/-- **Kepler's third law for families** (Newton).  Along a family of relative periodic solutions of a
fixed potential (`δV = 0`) with constant rotation angle (`θ' = 0`), `T* = τ |E|^{3/2}` is stationary. -/
theorem kepler_third (h : RelPeriodicFamily V V' 1 R J Q W A E τ θ s₀ E' τ' θ' ξ η ζ δV)
    (hneg : ∀ t, V s₀ (Q s₀ t) < 0) (hτpos : 0 < τ s₀) (hδ : ∀ t, δV t = 0) (hθ' : θ' = 0) :
    HasDerivAt (fun s => τ s * (-E s) ^ ((3 : ℝ) / 2)) 0 s₀ := by
  have hd := (h.first_law_newton hneg hτpos).2
  convert hd using 1
  simp [hδ, hθ']

/-- **Stationarity at zero angular momentum** (Newton, fixed potential): if `L = 0` at `s₀` then
`T*` is stationary at `s₀`, whatever the family does. -/
theorem stationary_of_angMom_zero
    (h : RelPeriodicFamily V V' 1 R J Q W A E τ θ s₀ E' τ' θ' ξ η ζ δV)
    (hneg : ∀ t, V s₀ (Q s₀ t) < 0) (hτpos : 0 < τ s₀) (hδ : ∀ t, δV t = 0)
    (hL : ⟪W s₀ 0, J (Q s₀ 0)⟫ = 0) :
    HasDerivAt (fun s => τ s * (-E s) ^ ((3 : ℝ) / 2)) 0 s₀ := by
  have hd := (h.first_law_newton hneg hτpos).2
  convert hd using 1
  simp [hδ, hL]

end RelPeriodicFamily

/-! ## Part 3: Hénon's relation and the Jacobian of `(E, L) ↦ (τ, θ)` -/

/-- **Hénon's relation and the period–angle Jacobian on a scaling family** (Newton).
Let `ℓ ↦ (T* ℓ, θ ℓ)` be a family of relative periodic orbits in scale-invariant variables
(`ℓ = L |E|^{1/2}`), obeying the first law `dT*/dℓ = (1/2) ℓ dθ/dℓ`.  By scaling the family fills a
two-parameter family with `τ(E, L) = T*(L√(-E)) / ((-E)√(-E))` and `ϑ(E, L) = θ(L√(-E))`.
At the point `E₀ = -r²` (`r = |E₀|^{1/2} > 0`), `L = L₀`, with `ℓ₀ = L₀ r` and `θ1 = dθ/dℓ (ℓ₀)`:
* `∂τ/∂E = (3/2 T* - ℓ₀² θ1 / 4) / r⁵`, `∂τ/∂L = ℓ₀ θ1 / (2 r²)`,
  `∂ϑ/∂E = -ℓ₀ θ1 / (2 r²)`, `∂ϑ/∂L = θ1 r`;
* hence `∂τ/∂L = -∂ϑ/∂E` (Hénon's relation), and
* `∂τ/∂E · ∂ϑ/∂L - ∂τ/∂L · ∂ϑ/∂E = 3 T* θ1 / (2 r⁴) = 3 T* (dθ/dL*) / (2 E²)`:
  the Jacobian of `(E, L) ↦ (τ, θ)` has the sign of `dθ/dL*`. -/
theorem henon_jacobian {Ts θs : ℝ → ℝ} {r L₀ θ1 : ℝ} (hr0 : 0 < r)
    (hθ : HasDerivAt θs θ1 (L₀ * r))
    (hT : HasDerivAt Ts (1 / 2 * (L₀ * r) * θ1) (L₀ * r)) :
    HasDerivAt (fun E => Ts (L₀ * √(-E)) / ((-E) * √(-E)))
      ((3 / 2 * Ts (L₀ * r) - (L₀ * r) ^ 2 * θ1 / 4) / r ^ 5) (-(r * r)) ∧
    HasDerivAt (fun L => Ts (L * r) / (r * r * r)) ((L₀ * r) * θ1 / (2 * r ^ 2)) L₀ ∧
    HasDerivAt (fun E => θs (L₀ * √(-E))) (-((L₀ * r) * θ1 / (2 * r ^ 2))) (-(r * r)) ∧
    HasDerivAt (fun L => θs (L * r)) (θ1 * r) L₀ ∧
    (3 / 2 * Ts (L₀ * r) - (L₀ * r) ^ 2 * θ1 / 4) / r ^ 5 * (θ1 * r)
      - (L₀ * r) * θ1 / (2 * r ^ 2) * (-((L₀ * r) * θ1 / (2 * r ^ 2)))
      = 3 * Ts (L₀ * r) * θ1 / (2 * r ^ 4) := by
  have hs : √(-(-(r * r))) = r := by rw [neg_neg, Real.sqrt_mul_self hr0.le]
  have hr2 : (0 : ℝ) < r * r := mul_pos hr0 hr0
  -- derivatives of the inner maps
  have hsq : HasDerivAt (fun E : ℝ => √(-E)) (-1 / (2 * r)) (-(r * r)) := by
    have := (hasDerivAt_neg' (-(r * r))).sqrt (by rw [neg_neg]; exact hr2.ne')
    rwa [hs] at this
  have hgE : HasDerivAt (fun E : ℝ => L₀ * √(-E)) (L₀ * (-1 / (2 * r))) (-(r * r)) :=
    hsq.const_mul L₀
  have hgL : HasDerivAt (fun L : ℝ => L * r) r L₀ := by
    simpa using (hasDerivAt_id L₀).mul_const r
  have hdE : HasDerivAt (fun E : ℝ => (-E) * √(-E)) (-1 * r + (r * r) * (-1 / (2 * r))) (-(r * r)) := by
    have := (hasDerivAt_neg' (-(r * r))).mul hsq
    rwa [hs, neg_neg] at this
  have hpt : L₀ * r = (fun E : ℝ => L₀ * √(-E)) (-(r * r)) := by
    show L₀ * r = L₀ * √(-(-(r * r)))
    rw [hs]
  have c1 : HasDerivAt (fun E : ℝ => Ts (L₀ * √(-E)))
      (1 / 2 * (L₀ * r) * θ1 * (L₀ * (-1 / (2 * r)))) (-(r * r)) :=
    hT.comp_of_eq (-(r * r)) hgE hpt
  have c3 : HasDerivAt (fun E : ℝ => θs (L₀ * √(-E))) (θ1 * (L₀ * (-1 / (2 * r)))) (-(r * r)) :=
    hθ.comp_of_eq (-(r * r)) hgE hpt
  have c2 : HasDerivAt (fun L : ℝ => Ts (L * r)) (1 / 2 * (L₀ * r) * θ1 * r) L₀ :=
    hT.comp L₀ hgL
  have c4 : HasDerivAt (fun L : ℝ => θs (L * r)) (θ1 * r) L₀ := hθ.comp L₀ hgL
  have hden : (-(-(r * r))) * √(-(-(r * r))) ≠ 0 := by
    rw [hs, neg_neg]; positivity
  have d1 : HasDerivAt (fun E => Ts (L₀ * √(-E)) / ((-E) * √(-E)))
      ((3 / 2 * Ts (L₀ * r) - (L₀ * r) ^ 2 * θ1 / 4) / r ^ 5) (-(r * r)) := by
    have h2 := c1.div hdE hden
    rw [hs, neg_neg] at h2
    refine h2.congr_deriv ?_
    field_simp
    ring
  have d2 : HasDerivAt (fun L => Ts (L * r) / (r * r * r)) ((L₀ * r) * θ1 / (2 * r ^ 2)) L₀ := by
    refine (c2.div_const (r * r * r)).congr_deriv ?_
    field_simp
  have d3 : HasDerivAt (fun E => θs (L₀ * √(-E))) (-((L₀ * r) * θ1 / (2 * r ^ 2))) (-(r * r)) := by
    refine c3.congr_deriv ?_
    field_simp
  refine ⟨d1, d2, d3, c4, ?_⟩
  field_simp
  ring

end Ouroboros.ThreeBody.FirstLaw
