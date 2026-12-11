import Mathlib
import Ouroboros.ThreeBody.Newton

/-!
# The tumbling law: Lean-reachable core

HERETIC, session 20261211-three-body-ii (T016; the theorem and its paper proof: the HERETIC's turn T025,
`work/heretic_T025_turn.md`).

A planar solution of the three-body problem is looked at from three-dimensional space.  An out-of-plane
(vertical) variation of three bodies with fixed centre of mass is a *tilt* `ζ_i = c₁ x_i + c₂ y_i`
(`tilt_existsUnique`), and the vertical variational equation becomes Euler's equation for the momentum
`p = G ċ` of the tilt, `G` the planar inertia tensor (`tiltMom_hasDerivAt`):

  `ṗ = L · Jr · ċ`,  `Jr = [[0,-1],[1,0]]`,   so `p` is constant when `L = 0` (`tiltMom_const`),

and for every `L` the vector `p + L · Jr c` is conserved (`tiltAngMom_hasDerivAt`): it is the in-plane
angular momentum of the variation up to a quarter turn (`angMom_tilt`).  `G` is singular exactly at the
syzygies (`inertiaDet_eq`), where `G⁻¹` has a double pole whose residue is proportional to `L`
(`syzygy_residue`); at `L = 0` there is no residue (`syzygy_no_residue`), which is why the finite part
`B = f.p. ∮ G⁻¹ dt` exists.  This is (T1) and Lemma 2 of the paper proof.

The second half is the linear algebra of the Euler map `j ↦ j - (𝔅 j) × j` on the angular momentum, which
the paper proof shows to be the slaved return map of the body momentum near a periodic orbit with zero
angular momentum (Steps 3 to 6 of the paper proof):

* `tumbling_symm`, `tumbling_symm_energy` : the tensor `𝔅` read off the monodromy is symmetric
  (symplecticity), also when the slaved variations carry a period shift; `period_stationary`: that shift
  vanishes (the period is stationary at `J = 0`);
* `eulerField_eq_zero_iff` : with three distinct principal values, the zeros of `(𝔅 j) × j` are the three
  principal axes (these are the three relative periodic families);
* `eulerField_axis`, `axis_det`, `axis_charpoly` : the linearisation at an axis, with determinant
  `(b_i - b_j)(b_i - b_k)` and characteristic polynomial `ν² + (b_i - b_j)(b_i - b_k)`;
* `exactly_one_middle`  : the determinant is negative at exactly one axis;
* `birth_trace`         : a unimodular `2 × 2` block `1 + ε 𝓔` has trace `2 - ε² det 𝓔` (the stability index
  of the tumbling pair is `2 - ε² (b_i - b_j)(b_i - b_k)` to leading order);
* `middle_axis_hyperbolic`, `pos_root_of_det_neg`, `middle_axis_unstable`, `hyperbolic_of_trace_gt_two` :
  the middle axis is hyperbolic, robustly under perturbations of the block that keep `det < 0`;
* `extreme_axis_elliptic`, `no_real_root_of_disc_neg`, `norm_eq_one_of_reciprocal_pair`,
  `extreme_axis_stable` : at an extreme axis the exponents are not real, and a non-real member of a
  reciprocal real pair has modulus one;
* `intermediate_period` : at equal angular momentum the hyperbolic family is the one of intermediate period;
* `vertical_birth_form`, `vertical_birth_pos_iff` : (T4), the planar family is vertically stable at birth
  iff `χ ∉ [b₁, b₂]`; `period_birth_form`: `T* = T₀* + θ² / (4 b*)`;
* `slaving_det`         : the Schur complement that slaves the shape variables to the momentum.

Added in T032 (final statement of the theorem, `work/heretic_T032_turn.md`):

* `vertAngMom_hasDerivAt`, `vertAngMom_const`, `vertJ_tilt` (SKEPTIC, T030): the in-plane angular momentum
  `j` of ANY vertical variation is constant on a closed interval, through the syzygies, with no hypothesis
  on the area, on `L` or on the masses.  This is the "one constant `j`" of Step 2; `tiltMom_const` alone
  lives between syzygies;
* `tumbling_pair_real_of_neg`, `tumbling_pair_unit_of_pos` : the exact dichotomy for a reciprocal pair with
  `2 - λ - λ⁻¹ = s` real: `s < 0` gives a real positive pair off `1`, `0 < s < 4` a pair exactly on the unit
  circle.  With `slaving_det` these are what the final Step 8 uses; `birth_trace`, `middle_axis_unstable`,
  `extreme_axis_stable` are the leading-order MODEL of the block and are not steps of the proof;
* `mirror_pins_axes`, `rotation_forces_degenerate` : a mirror symmetry of the orbit fixes the in-plane
  principal axes; a rotation symmetry of order `≥ 3` forces `b₁ = b₂`, so (H2) fails;
* `unfolding_branch_point`, `unfolding_det_neg_iff` : the algebra of the CRAFTSMAN's unfolding law (T031)
  when the periodic member of the planar family has `L = δ ≠ 0`.
* `vertAccel_hasDerivAt` : `vertAccel` is the derivative at `ε = 0` of the vertical Newtonian force at the
  spatial configuration `(q_i, ε ζ_i)`.  The three-body problem in space is NOT defined in this library;
  this lemma is the only formal link between the vertical variational equation used here and it.

What is **not** in Lean (it is in the paper proof): the reduction to the return map on the quotient by
rotations (slice, Poincaré section, implicit function theorem for the slaved shape and on the momentum
sphere), the finite-part integral itself (contour integration in complex time), the spatial first law, and
the perturbation theory of the eigenvalue `1` (an implicit function theorem for the roots).
-/

open Real Set Matrix

namespace Ouroboros.ThreeBody.Tumbling

open Ouroboros.ThreeBody.Newton

/-! ### (T1) Tilts and the Euler form of the vertical variational equation -/

/-- The tilt with coefficients `(c₁, c₂)`: the height `c₁ x_i + c₂ y_i` given to body `i`.
It is the infinitesimal rotation of the configuration about the in-plane axis `(c₂, -c₁)`. -/
def tilt (c₁ c₂ : ℝ) (q : Fin 3 → ℂ) (i : Fin 3) : ℝ := c₁ * (q i).re + c₂ * (q i).im

/-- The linearised vertical acceleration of body `i` for the heights `ζ` over the planar configuration
`q`: `Σ_j m_j (ζ_j - ζ_i) / r_ij³`.  (To first order in the heights the distances do not change.) -/
noncomputable def vertAccel (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) (ζ : Fin 3 → ℝ) (i : Fin 3) : ℝ :=
  ∑ j, m j / ‖q j - q i‖ ^ 3 * (ζ j - ζ i)

/-- Entries of the planar inertia tensor `G = Σ m_i q_i q_iᵀ`. -/
def gxx (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) : ℝ := ∑ i, m i * (q i).re ^ 2
/-- Entries of the planar inertia tensor `G = Σ m_i q_i q_iᵀ`. -/
def gxy (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) : ℝ := ∑ i, m i * ((q i).re * (q i).im)
/-- Entries of the planar inertia tensor `G = Σ m_i q_i q_iᵀ`. -/
def gyy (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) : ℝ := ∑ i, m i * (q i).im ^ 2

/-- First component of the tilt momentum `p = G d`, `d = ċ`. -/
def tiltMomX (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) (d₁ d₂ : ℝ) : ℝ := gxx m q * d₁ + gxy m q * d₂
/-- Second component of the tilt momentum `p = G d`, `d = ċ`. -/
def tiltMomY (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) (d₁ d₂ : ℝ) : ℝ := gxy m q * d₁ + gyy m q * d₂

/-- Newton's equations are linear in the positions with the same weights as the vertical variational
equation: the vertical force on a tilt is the tilt of the accelerations. -/
theorem vertAccel_tilt (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) (c₁ c₂ : ℝ) (i : Fin 3) :
    vertAccel m q (tilt c₁ c₂ q) i = c₁ * (accel m q i).re + c₂ * (accel m q i).im := by
  simp only [vertAccel, tilt, accel_re, accel_im, Finset.mul_sum]
  rw [← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun j _ => by ring

/-- Algebraic core of (T1) (T016): the three equations `2 q̇_i · ċ + q_i · c̈ = 0` give
`G c̈ + Ġ ċ - L Jr ċ = 0`.  No hypothesis on the masses, the centre of mass or `L`. -/
theorem euler_form (m1 m2 m3 x1 y1 x2 y2 x3 y3 u1 v1 u2 v2 u3 v3 c1' c2' c1'' c2'' : ℝ)
    (h1 : 2 * (u1 * c1' + v1 * c2') + x1 * c1'' + y1 * c2'' = 0)
    (h2 : 2 * (u2 * c1' + v2 * c2') + x2 * c1'' + y2 * c2'' = 0)
    (h3 : 2 * (u3 * c1' + v3 * c2') + x3 * c1'' + y3 * c2'' = 0) :
    (m1 * x1 ^ 2 + m2 * x2 ^ 2 + m3 * x3 ^ 2) * c1'' + (m1 * x1 * y1 + m2 * x2 * y2 + m3 * x3 * y3) * c2''
      + 2 * (m1 * x1 * u1 + m2 * x2 * u2 + m3 * x3 * u3) * c1'
      + (m1 * (u1 * y1 + x1 * v1) + m2 * (u2 * y2 + x2 * v2) + m3 * (u3 * y3 + x3 * v3)) * c2'
      + (m1 * (x1 * v1 - y1 * u1) + m2 * (x2 * v2 - y2 * u2) + m3 * (x3 * v3 - y3 * u3)) * c2' = 0
    ∧
    (m1 * x1 * y1 + m2 * x2 * y2 + m3 * x3 * y3) * c1'' + (m1 * y1 ^ 2 + m2 * y2 ^ 2 + m3 * y3 ^ 2) * c2''
      + (m1 * (u1 * y1 + x1 * v1) + m2 * (u2 * y2 + x2 * v2) + m3 * (u3 * y3 + x3 * v3)) * c1'
      + 2 * (m1 * y1 * v1 + m2 * y2 * v2 + m3 * y3 * v3) * c2'
      - (m1 * (x1 * v1 - y1 * u1) + m2 * (x2 * v2 - y2 * u2) + m3 * (x3 * v3 - y3 * u3)) * c1' = 0 := by
  constructor
  · linear_combination m1 * x1 * h1 + m2 * x2 * h2 + m3 * x3 * h3
  · linear_combination m1 * y1 * h1 + m2 * y2 * h2 + m3 * y3 * h3

section Solution

variable {m : Fin 3 → ℝ} {q v : ℝ → Fin 3 → ℂ} {J : Set ℝ} {t : ℝ}

/-- If the tilt `ζ = c · q` with `ċ = d`, `ḋ = e` solves the vertical variational equation at time `t`
(in first-order form: the vertical velocity `η = d · q + c · v` has derivative `vertAccel`), then
`2 q̇_i · d + q_i · e = 0` for every body. -/
theorem tilt_equation (hN : IsNewton m q v J) (ht : t ∈ J) {c₁ c₂ d₁ d₂ : ℝ → ℝ} {e₁ e₂ : ℝ}
    (hc₁ : HasDerivAt c₁ (d₁ t) t) (hc₂ : HasDerivAt c₂ (d₂ t) t)
    (hd₁ : HasDerivAt d₁ e₁ t) (hd₂ : HasDerivAt d₂ e₂ t)
    (hvert : ∀ i, HasDerivAt (fun s => tilt (d₁ s) (d₂ s) (q s) i + tilt (c₁ s) (c₂ s) (v s) i)
      (vertAccel m (q t) (tilt (c₁ t) (c₂ t) (q t)) i) t) (i : Fin 3) :
    2 * ((v t i).re * d₁ t + (v t i).im * d₂ t) + (q t i).re * e₁ + (q t i).im * e₂ = 0 := by
  have x := hasDerivAt_re (hN.dq t ht i)
  have y := hasDerivAt_im (hN.dq t ht i)
  have ux := hasDerivAt_re (hN.dv t ht i)
  have uy := hasDerivAt_im (hN.dv t ht i)
  have h1 := ((hd₁.mul x).add (hd₂.mul y)).add ((hc₁.mul ux).add (hc₂.mul uy))
  have h2 : HasDerivAt (fun s => tilt (d₁ s) (d₂ s) (q s) i + tilt (c₁ s) (c₂ s) (v s) i)
      (e₁ * (q t i).re + d₁ t * (v t i).re + (e₂ * (q t i).im + d₂ t * (v t i).im)
        + (d₁ t * (v t i).re + c₁ t * (accel m (q t) i).re
          + (d₂ t * (v t i).im + c₂ t * (accel m (q t) i).im))) t := by
    convert h1 using 1
    funext s
    simp [tilt]
  have h3 := h2.unique (hvert i)
  rw [vertAccel_tilt] at h3
  linarith

/-- **(T1), Euler form of the vertical variational equation, for Newton's equations.**
Along a planar solution, let the tilt `ζ_i = c(s) · q_i(s)` solve the vertical variational equation at
time `t`.  Then the tilt momentum `p = G ċ` satisfies `ṗ = L · Jr · ċ`, `Jr` the quarter turn:
`ṗ₁ = -L ċ₂`, `ṗ₂ = L ċ₁`.  Any masses, any angular momentum `L`, no hypothesis on the centre of mass. -/
theorem tiltMom_hasDerivAt (hN : IsNewton m q v J) (ht : t ∈ J) {c₁ c₂ d₁ d₂ : ℝ → ℝ} {e₁ e₂ : ℝ}
    (hc₁ : HasDerivAt c₁ (d₁ t) t) (hc₂ : HasDerivAt c₂ (d₂ t) t)
    (hd₁ : HasDerivAt d₁ e₁ t) (hd₂ : HasDerivAt d₂ e₂ t)
    (hvert : ∀ i, HasDerivAt (fun s => tilt (d₁ s) (d₂ s) (q s) i + tilt (c₁ s) (c₂ s) (v s) i)
      (vertAccel m (q t) (tilt (c₁ t) (c₂ t) (q t)) i) t) :
    HasDerivAt (fun s => tiltMomX m (q s) (d₁ s) (d₂ s)) (-(angMom m (q t) (v t)) * d₂ t) t ∧
    HasDerivAt (fun s => tiltMomY m (q s) (d₁ s) (d₂ s)) (angMom m (q t) (v t) * d₁ t) t := by
  have key := tilt_equation hN ht hc₁ hc₂ hd₁ hd₂ hvert
  have x := fun i => hasDerivAt_re (hN.dq t ht i)
  have y := fun i => hasDerivAt_im (hN.dq t ht i)
  have inner := fun i => ((x i).mul hd₁).add ((y i).mul hd₂)
  constructor
  · have term := fun i => ((x i).mul (inner i)).const_mul (m i)
    have h := ((term 0).add (term 1)).add (term 2)
    convert h using 1
    · funext s
      simp [tiltMomX, gxx, gxy, Fin.sum_univ_three]
      ring
    · simp only [angMom, wedge, Fin.sum_univ_three, Pi.mul_apply, Pi.add_apply]
      linear_combination (-(m 0 * (q t 0).re)) * key 0 - m 1 * (q t 1).re * key 1
        - m 2 * (q t 2).re * key 2
  · have term := fun i => ((y i).mul (inner i)).const_mul (m i)
    have h := ((term 0).add (term 1)).add (term 2)
    convert h using 1
    · funext s
      simp [tiltMomY, gyy, gxy, Fin.sum_univ_three]
      ring
    · simp only [angMom, wedge, Fin.sum_univ_three, Pi.mul_apply, Pi.add_apply]
      linear_combination (-(m 0 * (q t 0).im)) * key 0 - m 1 * (q t 1).im * key 1
        - m 2 * (q t 2).im * key 2

/-- **Zero angular momentum: the tilt momentum is conserved.**  On a closed interval of a solution with
`L = 0`, a tilt solving the vertical variational equation has constant `p = G ċ`.  (Hence
`c(t) = c(a) + (∫ G⁻¹) p` between syzygies: all vertical multipliers are `1`.) -/
theorem tiltMom_const {a b : ℝ} (hN : IsNewton m q v (Icc a b)) (hL : angMom m (q a) (v a) = 0)
    {c₁ c₂ d₁ d₂ e₁ e₂ : ℝ → ℝ}
    (hc₁ : ∀ t ∈ Icc a b, HasDerivAt c₁ (d₁ t) t) (hc₂ : ∀ t ∈ Icc a b, HasDerivAt c₂ (d₂ t) t)
    (hd₁ : ∀ t ∈ Icc a b, HasDerivAt d₁ (e₁ t) t) (hd₂ : ∀ t ∈ Icc a b, HasDerivAt d₂ (e₂ t) t)
    (hvert : ∀ t ∈ Icc a b, ∀ i,
      HasDerivAt (fun s => tilt (d₁ s) (d₂ s) (q s) i + tilt (c₁ s) (c₂ s) (v s) i)
        (vertAccel m (q t) (tilt (c₁ t) (c₂ t) (q t)) i) t) :
    ∀ t ∈ Icc a b, tiltMomX m (q t) (d₁ t) (d₂ t) = tiltMomX m (q a) (d₁ a) (d₂ a) ∧
      tiltMomY m (q t) (d₁ t) (d₂ t) = tiltMomY m (q a) (d₁ a) (d₂ a) := by
  have hLt : ∀ t ∈ Icc a b, angMom m (q t) (v t) = 0 := fun t ht => (angMom_const hN t ht).trans hL
  have hX : ∀ t ∈ Icc a b, HasDerivAt (fun s => tiltMomX m (q s) (d₁ s) (d₂ s)) 0 t := by
    intro t ht
    have h := (tiltMom_hasDerivAt hN ht (hc₁ t ht) (hc₂ t ht) (hd₁ t ht) (hd₂ t ht) (hvert t ht)).1
    rwa [hLt t ht, neg_zero, zero_mul] at h
  have hY : ∀ t ∈ Icc a b, HasDerivAt (fun s => tiltMomY m (q s) (d₁ s) (d₂ s)) 0 t := by
    intro t ht
    have h := (tiltMom_hasDerivAt hN ht (hc₁ t ht) (hc₂ t ht) (hd₁ t ht) (hd₂ t ht) (hvert t ht)).2
    rwa [hLt t ht, zero_mul] at h
  exact fun t ht => ⟨eq_of_hasDerivAt_zero hX t ht, eq_of_hasDerivAt_zero hY t ht⟩

end Solution

/-- The in-plane angular momentum of a tilt.  The spatial state is `(x_i, y_i, ζ_i)` with velocity
`(ẋ_i, ẏ_i, η_i)`, `ζ = c · q`, `η = d · q + c · v`.  Then
`J_x = Σ m (y η - ζ ẏ) = p₂ - c₁ L` and `J_y = Σ m (ζ ẋ - x η) = -p₁ - c₂ L`.
At `L = 0`: `(J_x, J_y) = -Jr p`, the tilt momentum is the in-plane angular momentum turned by a quarter. -/
theorem angMom_tilt (m : Fin 3 → ℝ) (q v : Fin 3 → ℂ) (c₁ c₂ d₁ d₂ : ℝ) :
    (∑ i, m i * ((q i).im * (tilt d₁ d₂ q i + tilt c₁ c₂ v i) - tilt c₁ c₂ q i * (v i).im)
        = tiltMomY m q d₁ d₂ - c₁ * angMom m q v) ∧
    (∑ i, m i * (tilt c₁ c₂ q i * (v i).re - (q i).re * (tilt d₁ d₂ q i + tilt c₁ c₂ v i))
        = -tiltMomX m q d₁ d₂ - c₂ * angMom m q v) := by
  constructor <;>
  · simp only [tilt, tiltMomX, tiltMomY, gxx, gxy, gyy, angMom, wedge, Fin.sum_univ_three]
    ring

/-- **Three bodies: every vertical displacement with fixed centre of mass is a tilt**, in exactly one way,
as long as the configuration is not collinear.  (Two vertical degrees of freedom, two in-plane rotation
axes.)  This is special to three bodies. -/
theorem tilt_existsUnique {m : Fin 3 → ℝ} {q : Fin 3 → ℂ} (hm : m 2 ≠ 0)
    (hx : ∑ i, m i * (q i).re = 0) (hy : ∑ i, m i * (q i).im = 0) (hΔ : area q ≠ 0)
    (ζ : Fin 3 → ℝ) (hζ : ∑ i, m i * ζ i = 0) :
    ∃! c : ℝ × ℝ, ∀ i, ζ i = tilt c.1 c.2 q i := by
  simp only [Fin.sum_univ_three] at hx hy hζ
  set w : ℝ := (q 0).re * (q 1).im - (q 0).im * (q 1).re with hw
  have hMw : (m 0 + m 1 + m 2) * w = m 2 * area q := by
    simp only [area, wedge, Complex.sub_re, Complex.sub_im, hw]
    linear_combination (-((q 1).re - (q 0).re)) * hy + ((q 1).im - (q 0).im) * hx
  have hw0 : w ≠ 0 := by
    intro h0
    rw [h0, mul_zero] at hMw
    exact (mul_ne_zero hm hΔ) hMw.symm
  have h0 : ∀ c : ℝ × ℝ, ζ 0 = tilt c.1 c.2 q 0 → ζ 1 = tilt c.1 c.2 q 1 →
      c.1 * w = ζ 0 * (q 1).im - ζ 1 * (q 0).im ∧ c.2 * w = (q 0).re * ζ 1 - (q 1).re * ζ 0 := by
    intro c e0 e1
    simp only [tilt] at e0 e1
    constructor
    · rw [e0, e1, hw]; ring
    · rw [e0, e1, hw]; ring
  refine ⟨((ζ 0 * (q 1).im - ζ 1 * (q 0).im) / w, ((q 0).re * ζ 1 - (q 1).re * ζ 0) / w), ?_, ?_⟩
  · have e0 : ζ 0 = tilt ((ζ 0 * (q 1).im - ζ 1 * (q 0).im) / w)
        (((q 0).re * ζ 1 - (q 1).re * ζ 0) / w) q 0 := by
      simp only [tilt]
      field_simp
      rw [hw]; ring
    have e1 : ζ 1 = tilt ((ζ 0 * (q 1).im - ζ 1 * (q 0).im) / w)
        (((q 0).re * ζ 1 - (q 1).re * ζ 0) / w) q 1 := by
      simp only [tilt]
      field_simp
      rw [hw]; ring
    have e2 : ζ 2 = tilt ((ζ 0 * (q 1).im - ζ 1 * (q 0).im) / w)
        (((q 0).re * ζ 1 - (q 1).re * ζ 0) / w) q 2 := by
      apply mul_left_cancel₀ hm
      simp only [tilt] at e0 e1 ⊢
      linear_combination hζ - m 0 * e0 - m 1 * e1
        - ((ζ 0 * (q 1).im - ζ 1 * (q 0).im) / w) * hx - (((q 0).re * ζ 1 - (q 1).re * ζ 0) / w) * hy
    intro i
    fin_cases i
    · exact e0
    · exact e1
    · exact e2
  · intro c hc
    obtain ⟨h1, h2⟩ := h0 c (hc 0) (hc 1)
    ext
    · exact (eq_div_iff hw0).mpr h1
    · exact (eq_div_iff hw0).mpr h2

/-- `det G = (m₀ m₁ m₂ / M) Δ²` with the centre of mass at the origin: the planar inertia tensor is
singular exactly at the syzygies, with a double zero of its determinant at a simple zero of `Δ`. -/
theorem inertiaDet_eq {m : Fin 3 → ℝ} {q : Fin 3 → ℂ} (hM : m 0 + m 1 + m 2 ≠ 0)
    (hx : ∑ i, m i * (q i).re = 0) (hy : ∑ i, m i * (q i).im = 0) :
    (m 0 + m 1 + m 2) * (gxx m q * gyy m q - gxy m q ^ 2) = m 0 * m 1 * m 2 * area q ^ 2 := by
  simp only [Fin.sum_univ_three] at hx hy
  have h01 : (m 0 + m 1 + m 2) * ((q 0).re * (q 1).im - (q 0).im * (q 1).re) = m 2 * area q := by
    simp only [area, wedge, Complex.sub_re, Complex.sub_im]
    linear_combination (-((q 1).re - (q 0).re)) * hy + ((q 1).im - (q 0).im) * hx
  have h02 : (m 0 + m 1 + m 2) * ((q 0).re * (q 2).im - (q 0).im * (q 2).re) = -(m 1 * area q) := by
    simp only [area, wedge, Complex.sub_re, Complex.sub_im]
    linear_combination (-((q 2).re - (q 0).re)) * hy + ((q 2).im - (q 0).im) * hx
  have h12 : (m 0 + m 1 + m 2) * ((q 1).re * (q 2).im - (q 1).im * (q 2).re) = m 0 * area q := by
    simp only [area, wedge, Complex.sub_re, Complex.sub_im]
    linear_combination (-((q 2).re - (q 1).re)) * hy + ((q 2).im - (q 1).im) * hx
  have hCB : gxx m q * gyy m q - gxy m q ^ 2
      = m 0 * m 1 * ((q 0).re * (q 1).im - (q 0).im * (q 1).re) ^ 2
        + m 0 * m 2 * ((q 0).re * (q 2).im - (q 0).im * (q 2).re) ^ 2
        + m 1 * m 2 * ((q 1).re * (q 2).im - (q 1).im * (q 2).re) ^ 2 := by
    simp only [gxx, gyy, gxy, Fin.sum_univ_three]
    ring
  have key : ∀ M w01 w02 w12 D m0 m1 m2 : ℝ, M ≠ 0 → M * w01 = m2 * D → M * w02 = -(m1 * D) →
      M * w12 = m0 * D → M = m0 + m1 + m2 →
      M * (m0 * m1 * w01 ^ 2 + m0 * m2 * w02 ^ 2 + m1 * m2 * w12 ^ 2) = m0 * m1 * m2 * D ^ 2 := by
    intro M w01 w02 w12 D m0 m1 m2 hM0 e01 e02 e12 hsum
    apply mul_left_cancel₀ hM0
    have e : M * (M * (m0 * m1 * w01 ^ 2 + m0 * m2 * w02 ^ 2 + m1 * m2 * w12 ^ 2))
        = m0 * m1 * (M * w01) ^ 2 + m0 * m2 * (M * w02) ^ 2 + m1 * m2 * (M * w12) ^ 2 := by ring
    rw [e, e01, e02, e12, hsum]
    ring
  rw [hCB]
  exact key _ _ _ _ _ _ _ _ hM h01 h02 h12 rfl

/-- The in-plane block of the three-dimensional inertia tensor of a planar configuration is
`𝕀 = I·1 - G = [[G_yy, -G_xy], [-G_xy, G_xx]]`, and `𝕀 · G = det G · 1`.  So `𝕀⁻¹ = G / det G`
is `G⁻¹` conjugated by the quarter turn: on rotation axes the tumbling tensor is `f.p. ∮ 𝕀⁻¹ dt`. -/
theorem inPlaneInertia_mul (a b d : ℝ) :
    !![d, -b; -b, a] * !![a, b; b, d] = (a * d - b ^ 2) • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> ring

/-- The quarter-turn conjugation: `Jrᵀ · G · Jr = 𝕀` for symmetric `G`. -/
theorem quarterTurn_conj (a b d : ℝ) :
    (!![0, -1; 1, 0] : Matrix (Fin 2) (Fin 2) ℝ)ᵀ * !![a, b; b, d] * !![0, -1; 1, 0]
      = !![d, -b; -b, a] := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]

/-! ### The tumbling tensor is symmetric -/

/-- **Symmetry of the tumbling tensor.**  `ω` an alternating form preserved by `M` (the monodromy),
`X a` isotropic vectors (the rotation fields at zero angular momentum), `Y b` dual vectors
(`ω (X a) (Y b) = δ_ab`: the variation `Y b` carries unit angular momentum about the axis `b`), and
`M (Y b) = Y b + Σ_a 𝔅_ab X a` (after one period the variation has turned by the rotation vector
`𝔅 e_b`).  Then `𝔅` is symmetric. -/
theorem tumbling_symm {V ι : Type*} [AddCommGroup V] [Module ℝ V] [Fintype ι] [DecidableEq ι]
    (ω : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (hω : ∀ u v, ω u v = -ω v u)
    (M : V →ₗ[ℝ] V) (hM : ∀ u v, ω (M u) (M v) = ω u v)
    (X Y : ι → V) (hiso : ∀ a b, ω (X a) (X b) = 0)
    (hdual : ∀ a b, ω (X a) (Y b) = if a = b then 1 else 0)
    (B : ι → ι → ℝ) (hY : ∀ b, M (Y b) = Y b + ∑ a, B a b • X a) :
    ∀ a b, B a b = B b a := by
  intro a b
  have h := hM (Y a) (Y b)
  rw [hY a, hY b] at h
  have hYX : ∀ c d, ω (Y c) (X d) = -(if d = c then 1 else 0) := fun c d => by rw [hω, hdual]
  simp only [map_add, map_sum, map_smul, LinearMap.add_apply, LinearMap.sum_apply,
    LinearMap.smul_apply, smul_eq_mul, hiso, hdual, hYX, mul_zero, Finset.sum_const_zero, add_zero,
    mul_neg, mul_ite, mul_one, Finset.sum_neg_distrib, Finset.sum_ite_eq',
    Finset.mem_univ, ite_true] at h
  linarith

/-! ### The Euler field on the momentum sphere and its zeros -/

/-- The Euler field `(𝔅 j) × j` in a principal frame, `𝔅 = diag (b 0, b 1, b 2)`.
The body momentum moves by `j ↦ j - (𝔅 j) × j + …` once per period. -/
def eulerField (b j : Fin 3 → ℝ) : Fin 3 → ℝ := (fun i => b i * j i) ⨯₃ j

theorem eulerField_apply (b j : Fin 3 → ℝ) :
    eulerField b j = ![(b 1 - b 2) * j 1 * j 2, (b 2 - b 0) * j 2 * j 0, (b 0 - b 1) * j 0 * j 1] := by
  simp only [eulerField, cross_apply]
  congr 1
  · ring
  · congr 1
    · ring
    · congr 1
      ring

/-- The Euler field is tangent to the momentum spheres (`|j|²` is the Casimir). -/
theorem eulerField_tangent (b j : Fin 3 → ℝ) : j ⬝ᵥ eulerField b j = 0 :=
  dot_cross_self _ _

/-- The Euler field is tangent to the level sets of the energy `j · 𝔅 j`. -/
theorem eulerField_energy (b j : Fin 3 → ℝ) : (fun i => b i * j i) ⬝ᵥ eulerField b j = 0 :=
  dot_self_cross _ _

/-- **Exactly three families.**  With three distinct principal values, the Euler field vanishes at `j`
iff `j` lies on a principal axis. -/
theorem eulerField_eq_zero_iff {b : Fin 3 → ℝ} (h01 : b 0 ≠ b 1) (h02 : b 0 ≠ b 2) (h12 : b 1 ≠ b 2)
    (j : Fin 3 → ℝ) :
    eulerField b j = 0 ↔ (j 1 = 0 ∧ j 2 = 0) ∨ (j 2 = 0 ∧ j 0 = 0) ∨ (j 0 = 0 ∧ j 1 = 0) := by
  rw [eulerField_apply]
  constructor
  · intro h
    have e0 := congrFun h 0
    have e1 := congrFun h 1
    have e2 := congrFun h 2
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
      Matrix.tail_cons, Pi.zero_apply] at e0 e1 e2
    have a0 : j 1 * j 2 = 0 := by
      rcases mul_eq_zero.mp (by rw [← e0]; ring : (b 1 - b 2) * (j 1 * j 2) = 0) with h | h
      · exact absurd (sub_eq_zero.mp h) h12
      · exact h
    have a1 : j 2 * j 0 = 0 := by
      rcases mul_eq_zero.mp (by rw [← e1]; ring : (b 2 - b 0) * (j 2 * j 0) = 0) with h | h
      · exact absurd (sub_eq_zero.mp h).symm h02
      · exact h
    have a2 : j 0 * j 1 = 0 := by
      rcases mul_eq_zero.mp (by rw [← e2]; ring : (b 0 - b 1) * (j 0 * j 1) = 0) with h | h
      · exact absurd (sub_eq_zero.mp h) h01
      · exact h
    rcases mul_eq_zero.mp a0 with h1 | h2
    · rcases mul_eq_zero.mp a1 with h2 | h0
      · exact Or.inl ⟨h1, h2⟩
      · exact Or.inr (Or.inr ⟨h0, h1⟩)
    · rcases mul_eq_zero.mp a2 with h0 | h1
      · exact Or.inr (Or.inl ⟨h2, h0⟩)
      · exact Or.inl ⟨h1, h2⟩
  · rintro (⟨h1, h2⟩ | ⟨h2, h0⟩ | ⟨h0, h1⟩) <;> ext i <;> fin_cases i <;> simp [*]

/-- The Euler field near the axis `e₂`: at `j = (w₁, w₂, 1)` it is
`((b₁ - b₂) w₂, (b₂ - b₀) w₁, (b₀ - b₁) w₁ w₂)`.  So the Euler map `j ↦ j - ε (𝔅 j) × j` is, to first
order at the axis, `w ↦ (1 + ε 𝓔) w` with `𝓔 = [[0, b₂ - b₁], [b₀ - b₂, 0]]`. -/
theorem eulerField_axis (b : Fin 3 → ℝ) (w₁ w₂ : ℝ) :
    eulerField b ![w₁, w₂, 1] = ![(b 1 - b 2) * w₂, (b 2 - b 0) * w₁, (b 0 - b 1) * w₁ * w₂] := by
  rw [eulerField_apply]
  simp

/-- The linearisation `𝓔 = [[0, b₂ - b₁], [b₀ - b₂, 0]]` at the axis with principal value `b₂` has trace
`0` and determinant `(b₂ - b₀)(b₂ - b₁)`: positive at an extreme axis, negative at the middle one. -/
theorem axis_det (b0 b1 b2 : ℝ) :
    (!![0, b2 - b1; b0 - b2, 0] : Matrix (Fin 2) (Fin 2) ℝ).det = (b2 - b0) * (b2 - b1) ∧
    (!![0, b2 - b1; b0 - b2, 0] : Matrix (Fin 2) (Fin 2) ℝ).trace = 0 := by
  constructor
  · rw [Matrix.det_fin_two_of]; ring
  · simp [Matrix.trace_fin_two]

/-! ### Stability of the tumbling pair -/

/-- **Stability index at birth.**  A unimodular `2 × 2` block `1 + ε 𝓔`, `𝓔 = [[a, b], [c, d]]`, has trace
`2 - ε² det 𝓔`.  With `det 𝓔 = (b_i - b_j)(b_i - b_k) + O(ε)` this is the index of the tumbling pair. -/
theorem birth_trace (a b c d ε : ℝ) (hdet : (1 + ε * a) * (1 + ε * d) - (ε * b) * (ε * c) = 1) :
    (1 + ε * a) + (1 + ε * d) = 2 - ε ^ 2 * (a * d - b * c) := by
  linear_combination hdet

/-- Middle axis: a real positive exponent with an eigenvector (T016). -/
theorem middle_axis_hyperbolic (bi bk bj : ℝ) (h1 : bi < bk) (h2 : bk < bj) :
    ∃ lam : ℝ, 0 < lam ∧ lam ^ 2 = (bj - bk) * (bk - bi) ∧
      ∃ w1 w2 : ℝ, (w1 ≠ 0 ∨ w2 ≠ 0) ∧ (bk - bj) * w2 = lam * w1 ∧ (bi - bk) * w1 = lam * w2 := by
  have hpos : 0 < (bj - bk) * (bk - bi) := mul_pos (by linarith) (by linarith)
  refine ⟨Real.sqrt ((bj - bk) * (bk - bi)), Real.sqrt_pos.mpr hpos, Real.sq_sqrt hpos.le, ?_⟩
  have hs : Real.sqrt ((bj - bk) * (bk - bi)) ^ 2 = (bj - bk) * (bk - bi) := Real.sq_sqrt hpos.le
  refine ⟨bk - bj, Real.sqrt ((bj - bk) * (bk - bi)), Or.inl (by linarith), ?_, ?_⟩
  · ring
  · nlinarith [hs]

/-- Extreme axis: the squared exponent `(bk - bj)(bi - bk)` is negative, so the linearised motion is a
rotation (T016). -/
theorem extreme_axis_elliptic (bi bk bj : ℝ) (h : (bk < bi ∧ bk < bj) ∨ (bi < bk ∧ bj < bk)) :
    (bk - bj) * (bi - bk) < 0 := by
  rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · exact mul_neg_of_neg_of_pos (by linarith) (by linarith)
  · exact mul_neg_of_pos_of_neg (by linarith) (by linarith)

/-- The sign of `det 𝓔` decides: `(b_i - b_j)(b_i - b_k) < 0` iff `b_i` lies strictly between the others. -/
theorem axis_det_neg_iff (bi bj bk : ℝ) :
    (bi - bj) * (bi - bk) < 0 ↔ (bj < bi ∧ bi < bk) ∨ (bk < bi ∧ bi < bj) := by
  constructor
  · intro h
    rcases lt_trichotomy bi bj with h1 | h1 | h1
    · rcases lt_trichotomy bi bk with h2 | h2 | h2
      · exact absurd h (not_lt.mpr (mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)))
      · rw [h2, sub_self, mul_zero] at h; exact absurd h (lt_irrefl _)
      · exact Or.inr ⟨h2, h1⟩
    · rw [h1, sub_self, zero_mul] at h; exact absurd h (lt_irrefl _)
    · rcases lt_trichotomy bi bk with h2 | h2 | h2
      · exact Or.inl ⟨h1, h2⟩
      · rw [h2, sub_self, mul_zero] at h; exact absurd h (lt_irrefl _)
      · exact absurd h (not_lt.mpr (mul_nonneg (by linarith) (by linarith)))
  · rintro (⟨h1, h2⟩ | ⟨h1, h2⟩)
    · exact mul_neg_of_pos_of_neg (by linarith) (by linarith)
    · exact mul_neg_of_neg_of_pos (by linarith) (by linarith)

/-- A reciprocal pair with index `λ + 1/λ = τ > 2` is real and hyperbolic: there is a multiplier `λ > 1`. -/
theorem hyperbolic_of_trace_gt_two (τ : ℝ) (h : 2 < τ) : ∃ lam : ℝ, 1 < lam ∧ lam ^ 2 - τ * lam + 1 = 0 := by
  have hpos : 0 < τ ^ 2 - 4 := by nlinarith
  have hs : Real.sqrt (τ ^ 2 - 4) ^ 2 = τ ^ 2 - 4 := Real.sq_sqrt hpos.le
  have hsp : 0 < Real.sqrt (τ ^ 2 - 4) := Real.sqrt_pos.mpr hpos
  refine ⟨(τ + Real.sqrt (τ ^ 2 - 4)) / 2, by linarith, ?_⟩
  nlinarith [hs]

/-- **Middle axis, index form.**  If the tumbling block is unimodular and `det 𝓔 < 0` (middle axis), then for
`ε ≠ 0` its index exceeds `2`, so the pair is real with a multiplier `> 1`. -/
theorem middle_axis_unstable (a b c d ε : ℝ) (hε : ε ≠ 0)
    (hdet : (1 + ε * a) * (1 + ε * d) - (ε * b) * (ε * c) = 1) (hneg : a * d - b * c < 0) :
    ∃ lam : ℝ, 1 < lam ∧ lam ^ 2 - ((1 + ε * a) + (1 + ε * d)) * lam + 1 = 0 := by
  apply hyperbolic_of_trace_gt_two
  rw [birth_trace a b c d ε hdet]
  have : 0 < ε ^ 2 := by positivity
  nlinarith

/-- **Extreme axis, index form.**  If `det 𝓔 > 0` and `ε² det 𝓔 < 4`, the index lies in `(-2, 2)`: elliptic. -/
theorem extreme_axis_stable (a b c d ε : ℝ) (hε : ε ≠ 0)
    (hdet : (1 + ε * a) * (1 + ε * d) - (ε * b) * (ε * c) = 1) (hpos : 0 < a * d - b * c)
    (hsmall : ε ^ 2 * (a * d - b * c) < 4) :
    -2 < (1 + ε * a) + (1 + ε * d) ∧ (1 + ε * a) + (1 + ε * d) < 2 := by
  rw [birth_trace a b c d ε hdet]
  have : 0 < ε ^ 2 := by positivity
  constructor
  · linarith
  · nlinarith

/-! ### (T4) The planar family: vertical stability at birth -/

/-- With `θ = χ ε` (rotation per period of the planar family) the leading index defect
`ε² (χ - b₁)(χ - b₂)` reads `(1 - b₁/χ)(1 - b₂/χ) θ²`. -/
theorem vertical_birth_form (χ b₁ b₂ ε : ℝ) (hχ : χ ≠ 0) :
    ε ^ 2 * ((χ - b₁) * (χ - b₂)) = (1 - b₁ / χ) * (1 - b₂ / χ) * (χ * ε) ^ 2 := by
  field_simp

/-- **(T4)** The planar family is born vertically elliptic iff `χ` lies outside `[b₁, b₂]`. -/
theorem vertical_birth_pos_iff (χ b₁ b₂ : ℝ) (h : b₁ ≤ b₂) :
    0 < (χ - b₁) * (χ - b₂) ↔ χ < b₁ ∨ b₂ < χ := by
  constructor
  · intro hp
    by_contra hcon
    rw [not_or, not_lt, not_lt] at hcon
    exact absurd hp (not_lt.mpr (mul_nonpos_of_nonneg_of_nonpos (by linarith) (by linarith)))
  · rintro (h1 | h2)
    · exact mul_pos_of_neg_of_neg (by linarith) (by linarith)
    · exact mul_pos (by linarith) (by linarith)

/-- The period along a family: with `θ = b ε` and `b* = b / √|E|`, the first-law increment
`b ε² √|E| / 4` is `θ² / (4 b*)`. -/
theorem period_birth_form (b ε s : ℝ) (hb : b ≠ 0) (hs : s ≠ 0) :
    b * ε ^ 2 * s / 4 = (b * ε) ^ 2 / (4 * (b / s)) := by
  field_simp

/-! ### Slaving the shape variables -/

/-- **Schur complement.**  For the block matrix `[[A, C], [D, P]]` with `P` invertible,
`det = det P · det (A - C P⁻¹ D)`.  Applied to `[[1 + ε a - λ, c], [ε d, P_red - λ]]`: the multipliers near
`1` of a relative periodic orbit near a zero-momentum orbit are those of `1 + ε (a - c (P_red - λ)⁻¹ d)`,
i.e. the shape variables are slaved to the momentum. -/
theorem slaving_det {n k : Type*} [Fintype n] [DecidableEq n] [Fintype k] [DecidableEq k]
    (A : Matrix k k ℝ) (C : Matrix k n ℝ) (D : Matrix n k ℝ) (P : Matrix n n ℝ) (hP : IsUnit P.det) :
    (fromBlocks A C D P).det = P.det * (A - C * P⁻¹ * D).det := by
  have := invertibleOfIsUnitDet P hP
  rw [det_fromBlocks₂₂, invOf_eq_nonsing_inv]

/-! ### (T1), any angular momentum: the in-plane angular momentum of the variation is conserved -/

section Solution2

variable {m : Fin 3 → ℝ} {q v : ℝ → Fin 3 → ℂ} {J : Set ℝ} {t : ℝ}

/-- **Conservation of the in-plane angular momentum of a vertical variation, any `L`.**
With `p = G ċ` the tilt momentum, `p + L · Jr c` is constant along the vertical variational equation:
in components, `p₁ + L c₂` and `p₂ - L c₁` have derivative `0`.  By `angMom_tilt` these are `-J_y` and `J_x`:
the statement is the conservation of the in-plane angular momentum of the varied spatial solution. -/
theorem tiltAngMom_hasDerivAt (hN : IsNewton m q v J) (ht : t ∈ J) {c₁ c₂ d₁ d₂ : ℝ → ℝ} {e₁ e₂ : ℝ}
    (hc₁ : HasDerivAt c₁ (d₁ t) t) (hc₂ : HasDerivAt c₂ (d₂ t) t)
    (hd₁ : HasDerivAt d₁ e₁ t) (hd₂ : HasDerivAt d₂ e₂ t)
    (hvert : ∀ i, HasDerivAt (fun s => tilt (d₁ s) (d₂ s) (q s) i + tilt (c₁ s) (c₂ s) (v s) i)
      (vertAccel m (q t) (tilt (c₁ t) (c₂ t) (q t)) i) t) :
    HasDerivAt (fun s => tiltMomX m (q s) (d₁ s) (d₂ s) + angMom m (q s) (v s) * c₂ s) 0 t ∧
    HasDerivAt (fun s => tiltMomY m (q s) (d₁ s) (d₂ s) - angMom m (q s) (v s) * c₁ s) 0 t := by
  obtain ⟨hx, hy⟩ := tiltMom_hasDerivAt hN ht hc₁ hc₂ hd₁ hd₂ hvert
  have hL := angMom_hasDerivAt hN ht
  constructor
  · have h := hx.add (hL.mul hc₂)
    convert h using 1
    ring
  · have h := hy.sub (hL.mul hc₁)
    convert h using 1
    ring

end Solution2

/-! ### The pole of `G⁻¹` at a syzygy: its residue is proportional to `L` -/

/-- **Residue identity at a syzygy.**  Collinear configuration `q_i = s_i n` with the centre of mass on the
line's origin (`Σ m_i s_i = 0`), arbitrary velocities.  Write `Ġ = Σ m (q vᵀ + v qᵀ)` for the derivative of the
inertia tensor, `Δ̇ = areaDot`, `Δ₂ = (v₁ - v₀) ∧ (v₂ - v₀)` (so that `Δ̈ = 2 Δ₂` at a syzygy, by
`areaDot_hasDerivAt`), and `b = s₀ (v₁ - v₂) + s₁ (v₂ - v₀) + s₂ (v₀ - v₁)`.  Then

  `Ġ · Δ̇ - Δ̈ · G = L · (n bᵀ + b nᵀ)`.

Since `G⁻¹ = adj G / det G` with `det G = (m₀m₁m₂/M) Δ²` (`inertiaDet_eq`) and `adj G` has the entries of `G`,
the residue of `G⁻¹` at a transversal syzygy is `(M / m₀m₁m₂) · adj (Ġ Δ̇ - Δ̈ G) / Δ̇³`: it is proportional to the
angular momentum. -/
theorem syzygy_residue {m s : Fin 3 → ℝ} {n₁ n₂ : ℝ} {q v : Fin 3 → ℂ}
    (hre : ∀ i, (q i).re = s i * n₁) (him : ∀ i, (q i).im = s i * n₂)
    (hC : ∑ i, m i * s i = 0) :
    (2 * ∑ i, m i * ((q i).re * (v i).re)) * areaDot q v
        - 2 * wedge (v 1 - v 0) (v 2 - v 0) * gxx m q
      = angMom m q v * (2 * n₁ * (s 0 * ((v 1).re - (v 2).re) + s 1 * ((v 2).re - (v 0).re)
          + s 2 * ((v 0).re - (v 1).re))) ∧
    (∑ i, m i * ((v i).re * (q i).im + (q i).re * (v i).im)) * areaDot q v
        - 2 * wedge (v 1 - v 0) (v 2 - v 0) * gxy m q
      = angMom m q v * (n₁ * (s 0 * ((v 1).im - (v 2).im) + s 1 * ((v 2).im - (v 0).im)
            + s 2 * ((v 0).im - (v 1).im))
          + n₂ * (s 0 * ((v 1).re - (v 2).re) + s 1 * ((v 2).re - (v 0).re)
            + s 2 * ((v 0).re - (v 1).re))) ∧
    (2 * ∑ i, m i * ((q i).im * (v i).im)) * areaDot q v
        - 2 * wedge (v 1 - v 0) (v 2 - v 0) * gyy m q
      = angMom m q v * (2 * n₂ * (s 0 * ((v 1).im - (v 2).im) + s 1 * ((v 2).im - (v 0).im)
          + s 2 * ((v 0).im - (v 1).im))) := by
  simp only [Fin.sum_univ_three] at hC
  simp only [Fin.sum_univ_three, areaDot, wedge, gxx, gxy, gyy, angMom, Complex.sub_re, Complex.sub_im,
    hre, him]
  refine ⟨?_, ?_, ?_⟩
  · linear_combination (-2 * n₁ ^ 2 * (s 0 * (v 1).re * (v 2).im - s 0 * (v 2).re * (v 1).im
      - s 1 * (v 0).re * (v 2).im + s 1 * (v 2).re * (v 0).im + s 2 * (v 0).re * (v 1).im
      - s 2 * (v 1).re * (v 0).im)) * hC
  · linear_combination (-2 * n₁ * n₂ * (s 0 * (v 1).re * (v 2).im - s 0 * (v 2).re * (v 1).im
      - s 1 * (v 0).re * (v 2).im + s 1 * (v 2).re * (v 0).im + s 2 * (v 0).re * (v 1).im
      - s 2 * (v 1).re * (v 0).im)) * hC
  · linear_combination (-2 * n₂ ^ 2 * (s 0 * (v 1).re * (v 2).im - s 0 * (v 2).re * (v 1).im
      - s 1 * (v 0).re * (v 2).im + s 1 * (v 2).re * (v 0).im + s 2 * (v 0).re * (v 1).im
      - s 2 * (v 1).re * (v 0).im)) * hC

/-- **No residue at `L = 0`.**  At a syzygy of a zero-angular-momentum state, `Ġ · Δ̇ = Δ̈ · G` entry by entry
(`Δ̈ = 2 Δ₂`): the double pole of `G⁻¹` (and of `𝕀⁻¹`) has zero residue, so the finite part
`f.p. ∮ G⁻¹ dt` exists and equals the integral over a contour shifted off the real axis. -/
theorem syzygy_no_residue {m s : Fin 3 → ℝ} {n₁ n₂ : ℝ} {q v : Fin 3 → ℂ}
    (hre : ∀ i, (q i).re = s i * n₁) (him : ∀ i, (q i).im = s i * n₂)
    (hC : ∑ i, m i * s i = 0) (hL : angMom m q v = 0) :
    (2 * ∑ i, m i * ((q i).re * (v i).re)) * areaDot q v
      = 2 * wedge (v 1 - v 0) (v 2 - v 0) * gxx m q ∧
    (∑ i, m i * ((v i).re * (q i).im + (q i).re * (v i).im)) * areaDot q v
      = 2 * wedge (v 1 - v 0) (v 2 - v 0) * gxy m q ∧
    (2 * ∑ i, m i * ((q i).im * (v i).im)) * areaDot q v
      = 2 * wedge (v 1 - v 0) (v 2 - v 0) * gyy m q := by
  obtain ⟨h1, h2, h3⟩ := syzygy_residue (v := v) hre him hC
  rw [hL, zero_mul] at h1 h2 h3
  exact ⟨sub_eq_zero.mp h1, sub_eq_zero.mp h2, sub_eq_zero.mp h3⟩

/-! ### The tumbling tensor with the energy direction: the period is stationary -/

/-- **Symmetry of the tumbling tensor, with the flow direction.**  As `tumbling_symm`, but the slaved
variations are allowed a period shift: `M (Y b) = Y b + Σ_a 𝔅_ab X a + c_b X_H`, where `X_H` (the flow
direction) is `ω`-orthogonal to the rotation fields and the `Y b` are taken at fixed energy
(`ω X_H (Y b) = 0`).  Then `𝔅` is still symmetric. -/
theorem tumbling_symm_energy {V ι : Type*} [AddCommGroup V] [Module ℝ V] [Fintype ι] [DecidableEq ι]
    (ω : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (hω : ∀ u v, ω u v = -ω v u)
    (M : V →ₗ[ℝ] V) (hM : ∀ u v, ω (M u) (M v) = ω u v)
    (X Y : ι → V) (XH : V) (hiso : ∀ a b, ω (X a) (X b) = 0) (hXH : ∀ a, ω XH (X a) = 0)
    (hdual : ∀ a b, ω (X a) (Y b) = if a = b then 1 else 0) (hE : ∀ b, ω XH (Y b) = 0)
    (B : ι → ι → ℝ) (c : ι → ℝ) (hY : ∀ b, M (Y b) = Y b + ∑ a, B a b • X a + c b • XH) :
    ∀ a b, B a b = B b a := by
  intro a b
  have h := hM (Y a) (Y b)
  rw [hY a, hY b] at h
  have hYX : ∀ c d, ω (Y c) (X d) = -(if d = c then 1 else 0) := fun c d => by rw [hω, hdual]
  have hYH : ∀ b, ω (Y b) XH = 0 := fun b => by rw [hω, hE, neg_zero]
  have hXXH : ∀ a, ω (X a) XH = 0 := fun a => by rw [hω, hXH, neg_zero]
  have hHH : ω XH XH = 0 := by have := hω XH XH; linarith
  simp only [map_add, map_sum, map_smul, LinearMap.add_apply, LinearMap.sum_apply,
    LinearMap.smul_apply, smul_eq_mul, hiso, hdual, hYX, hYH, hXXH, hXH, hE, hHH, mul_zero,
    Finset.sum_const_zero, add_zero, mul_neg, mul_ite, mul_one, Finset.sum_neg_distrib,
    Finset.sum_ite_eq', Finset.mem_univ, ite_true] at h
  linarith

/-- **The period is stationary at zero angular momentum.**  If moreover `Y_E` is the tangent of a family of
periodic orbits in the energy (`ω X_H Y_E = 1`, zero angular momentum: `ω (X a) Y_E = 0`, and
`M Y_E = Y_E + κ X_H`, no rotation: this is the scaling family), then the period shifts `c_b` of the slaved
variations all vanish: to first order in the angular momentum the period does not change. -/
theorem period_stationary {V ι : Type*} [AddCommGroup V] [Module ℝ V] [Fintype ι] [DecidableEq ι]
    (ω : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (hω : ∀ u v, ω u v = -ω v u)
    (M : V →ₗ[ℝ] V) (hM : ∀ u v, ω (M u) (M v) = ω u v)
    (X Y : ι → V) (XH YE : V) (hXH : ∀ a, ω XH (X a) = 0)
    (hE : ∀ b, ω XH (Y b) = 0) (hYE : ω XH YE = 1) (hYE0 : ∀ a, ω (X a) YE = 0)
    (B : ι → ι → ℝ) (c : ι → ℝ) (κ : ℝ) (hY : ∀ b, M (Y b) = Y b + ∑ a, B a b • X a + c b • XH)
    (hME : M YE = YE + κ • XH) :
    ∀ b, c b = 0 := by
  intro b
  have h := hM YE (Y b)
  rw [hME, hY b] at h
  have hXYE : ∀ a, ω YE (X a) = 0 := fun a => by rw [hω, hYE0, neg_zero]
  have hYEH : ω YE XH = -1 := by rw [hω, hYE]
  have hHH : ω XH XH = 0 := by have := hω XH XH; linarith
  simp only [map_add, map_sum, map_smul, LinearMap.add_apply,
    LinearMap.smul_apply, smul_eq_mul, hXH, hE, hXYE, hYEH, hHH, mul_zero,
    Finset.sum_const_zero, add_zero, mul_neg, mul_one] at h
  linarith

/-! ### Stability of the tumbling pair: the two alternatives, robustly -/

/-- Characteristic polynomial of the linearised Euler field at an axis: `det (𝓔 - ν) = ν² + (b₂-b₀)(b₂-b₁)`. -/
theorem axis_charpoly (b0 b1 b2 ν : ℝ) :
    (!![0 - ν, b2 - b1; b0 - b2, 0 - ν] : Matrix (Fin 2) (Fin 2) ℝ).det = ν ^ 2 + (b2 - b0) * (b2 - b1) := by
  rw [Matrix.det_fin_two_of]; ring

/-- **Middle axis, robust form.**  A real quadratic `ν² - τ ν + d` with `d < 0` has a positive root, whatever
`τ` is: the hyperbolic exponent of the middle axis survives every perturbation of the `2 × 2` block that
keeps its determinant negative (in particular the `O(ε)` corrections of the return map). -/
theorem pos_root_of_det_neg (τ d : ℝ) (hd : d < 0) : ∃ ν : ℝ, 0 < ν ∧ ν ^ 2 - τ * ν + d = 0 := by
  have hpos : 0 < τ ^ 2 - 4 * d := by nlinarith [sq_nonneg τ]
  have hs : Real.sqrt (τ ^ 2 - 4 * d) ^ 2 = τ ^ 2 - 4 * d := Real.sq_sqrt hpos.le
  have hgt : |τ| < Real.sqrt (τ ^ 2 - 4 * d) := by
    rw [← Real.sqrt_sq_eq_abs]
    exact Real.sqrt_lt_sqrt (sq_nonneg τ) (by linarith)
  refine ⟨(τ + Real.sqrt (τ ^ 2 - 4 * d)) / 2, ?_, ?_⟩
  · have := neg_abs_le τ
    linarith
  · nlinarith [hs]

/-- **Extreme axis: no real exponent.**  If `4 d > τ²` (in particular `d > 0` and `τ` small) the quadratic
`ν² - τ ν + d` has no real root. -/
theorem no_real_root_of_disc_neg (τ d : ℝ) (h : τ ^ 2 < 4 * d) (ν : ℝ) : ν ^ 2 - τ * ν + d ≠ 0 := by
  intro h0
  nlinarith [sq_nonneg (2 * ν - τ)]

/-- **A non-real multiplier of a reciprocal real pair lies on the unit circle.**  The multipliers of a real
symplectic map come in pairs `{λ, λ⁻¹}` closed under complex conjugation.  If `λ` is not real, then
`conj λ = λ⁻¹`, i.e. `|λ| = 1`: an elliptic pair cannot leave the unit circle without first becoming real. -/
theorem norm_eq_one_of_reciprocal_pair (lam : ℂ) (h0 : lam ≠ 0) (him : lam.im ≠ 0)
    (hpair : (starRingEnd ℂ) lam = lam ∨ (starRingEnd ℂ) lam = lam⁻¹) : ‖lam‖ = 1 := by
  rcases hpair with h | h
  · exact absurd (Complex.conj_eq_iff_im.mp h) him
  · have h1 : lam * (starRingEnd ℂ) lam = 1 := by rw [h, mul_inv_cancel₀ h0]
    rw [Complex.mul_conj] at h1
    have h2 : Complex.normSq lam = 1 := by exact_mod_cast h1
    rw [Complex.normSq_eq_norm_sq] at h2
    have h3 : (‖lam‖ - 1) * (‖lam‖ + 1) = 0 := by ring_nf; linarith
    rcases mul_eq_zero.mp h3 with h4 | h4
    · linarith
    · have := norm_nonneg lam; linarith

/-! ### The intermediate-period law -/

/-- **At equal angular momentum the unstable family is the one of intermediate period.**  Along the family
about the axis `i`, `T*_i = T₀* + (c) b_i` with the same `c = L*² / 4 > 0` for the three families.  The axis is
the middle one (`(b_i - b_j)(b_i - b_k) < 0`, hyperbolic) iff its period lies strictly between the other two. -/
theorem intermediate_period (T0 c bi bj bk : ℝ) (hc : 0 < c) :
    (bi - bj) * (bi - bk) < 0 ↔
      (T0 + c * bj < T0 + c * bi ∧ T0 + c * bi < T0 + c * bk) ∨
      (T0 + c * bk < T0 + c * bi ∧ T0 + c * bi < T0 + c * bj) := by
  rw [axis_det_neg_iff]
  constructor
  · rintro (⟨h1, h2⟩ | ⟨h1, h2⟩)
    · exact Or.inl ⟨by nlinarith, by nlinarith⟩
    · exact Or.inr ⟨by nlinarith, by nlinarith⟩
  · rintro (⟨h1, h2⟩ | ⟨h1, h2⟩)
    · exact Or.inl ⟨by nlinarith, by nlinarith⟩
    · exact Or.inr ⟨by nlinarith, by nlinarith⟩

/-- **Exactly one of the three families is born hyperbolic.**  For three distinct principal values, the
determinant `(b_i - b_j)(b_i - b_k)` of the linearised Euler field is negative at exactly one axis (the middle
one) and positive at the other two. -/
theorem exactly_one_middle (b0 b1 b2 : ℝ) (h01 : b0 ≠ b1) (h02 : b0 ≠ b2) (h12 : b1 ≠ b2) :
    ((b0 - b1) * (b0 - b2) < 0 ∧ 0 < (b1 - b0) * (b1 - b2) ∧ 0 < (b2 - b0) * (b2 - b1)) ∨
    (0 < (b0 - b1) * (b0 - b2) ∧ (b1 - b0) * (b1 - b2) < 0 ∧ 0 < (b2 - b0) * (b2 - b1)) ∨
    (0 < (b0 - b1) * (b0 - b2) ∧ 0 < (b1 - b0) * (b1 - b2) ∧ (b2 - b0) * (b2 - b1) < 0) := by
  rcases lt_or_gt_of_ne h01 with a | a <;> rcases lt_or_gt_of_ne h02 with b | b <;>
    rcases lt_or_gt_of_ne h12 with c | c
  · exact Or.inr (Or.inl ⟨by nlinarith, by nlinarith, by nlinarith⟩)
  · exact Or.inr (Or.inr ⟨by nlinarith, by nlinarith, by nlinarith⟩)
  · exact absurd (lt_trans a c) (not_lt.mpr b.le)
  · exact Or.inl ⟨by nlinarith, by nlinarith, by nlinarith⟩
  · exact Or.inl ⟨by nlinarith, by nlinarith, by nlinarith⟩
  · exact absurd (lt_trans c a) (not_lt.mpr b.le)
  · exact Or.inr (Or.inr ⟨by nlinarith, by nlinarith, by nlinarith⟩)
  · exact Or.inr (Or.inl ⟨by nlinarith, by nlinarith, by nlinarith⟩)

/-! ### One constant across the syzygies (SKEPTIC, T030 §3; moved here from `work/skeptic_T027_wronskian.lean`)

`tiltMom_const` proves that the tilt momentum `p = G ċ` is constant, but its hypotheses are the tilt
coefficients `c(t)` and their derivatives, which exist only where the configuration is not collinear: it
lives BETWEEN syzygies.  Step 2 of the paper proof needs one constant `j` across them.  This is that
statement, without the tilt chart: for ANY vertical variation `(ζ, η = ζ̇)` of a planar Newton solution the
in-plane angular momentum of the variation

  `j_x = Σ m_i (y_i η_i - ζ_i ẏ_i)`,   `j_y = Σ m_i (ζ_i ẋ_i - x_i η_i)`

is constant on the whole interval: no hypothesis on the area (syzygies are allowed), on `L`, on the masses
or on the centre of mass.  By `angMom_tilt` it equals `(p₂ - c₁ L, -p₁ - c₂ L)` wherever the tilt chart
exists (`vertJ_tilt`).  Statements and proofs are the SKEPTIC's, unchanged. -/

/-- `x`-component of the angular momentum of the vertical variation `(ζ, η)` over the planar state `(q, v)`. -/
def vertJx (m : Fin 3 → ℝ) (q v : Fin 3 → ℂ) (ζ η : Fin 3 → ℝ) : ℝ :=
  ∑ i, m i * ((q i).im * η i - ζ i * (v i).im)

/-- `y`-component of the angular momentum of the vertical variation `(ζ, η)` over the planar state `(q, v)`. -/
def vertJy (m : Fin 3 → ℝ) (q v : Fin 3 → ℂ) (ζ η : Fin 3 → ℝ) : ℝ :=
  ∑ i, m i * (ζ i * (v i).re - (q i).re * η i)

/-- Newton's third law for the vertical variation: the torque of the linearised vertical forces cancels the
torque of the planar forces on the heights. -/
theorem vert_torque_zero (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) (ζ : Fin 3 → ℝ) :
    (∑ i, m i * ((q i).im * vertAccel m q ζ i - ζ i * (accel m q i).im) = 0) ∧
    (∑ i, m i * (ζ i * (accel m q i).re - (q i).re * vertAccel m q ζ i) = 0) := by
  simp only [vertAccel, accel_re, accel_im, Fin.sum_univ_three]
  rw [norm_sub_rev (q 1) (q 0), norm_sub_rev (q 2) (q 0), norm_sub_rev (q 2) (q 1)]
  constructor <;> ring

section Wronskian

variable {m : Fin 3 → ℝ} {q v : ℝ → Fin 3 → ℂ} {J : Set ℝ} {t : ℝ}

/-- **The in-plane angular momentum of a vertical variation is conserved, through syzygies.** -/
theorem vertAngMom_hasDerivAt (hN : IsNewton m q v J) (ht : t ∈ J) {ζ η : ℝ → Fin 3 → ℝ}
    (hζ : ∀ i, HasDerivAt (fun s => ζ s i) (η t i) t)
    (hη : ∀ i, HasDerivAt (fun s => η s i) (vertAccel m (q t) (ζ t) i) t) :
    HasDerivAt (fun s => vertJx m (q s) (v s) (ζ s) (η s)) 0 t ∧
    HasDerivAt (fun s => vertJy m (q s) (v s) (ζ s) (η s)) 0 t := by
  have x := fun i => hasDerivAt_re (hN.dq t ht i)
  have y := fun i => hasDerivAt_im (hN.dq t ht i)
  have ux := fun i => hasDerivAt_re (hN.dv t ht i)
  have uy := fun i => hasDerivAt_im (hN.dv t ht i)
  obtain ⟨tx, ty⟩ := vert_torque_zero m (q t) (ζ t)
  simp only [Fin.sum_univ_three] at tx ty
  constructor
  · have term := fun i => (((y i).mul (hη i)).sub ((hζ i).mul (uy i))).const_mul (m i)
    have h := ((term 0).add (term 1)).add (term 2)
    convert h using 1
    · funext s
      simp [vertJx, Fin.sum_univ_three]
    · linear_combination -tx
  · have term := fun i => (((hζ i).mul (ux i)).sub ((x i).mul (hη i))).const_mul (m i)
    have h := ((term 0).add (term 1)).add (term 2)
    convert h using 1
    · funext s
      simp [vertJy, Fin.sum_univ_three]
    · linear_combination -ty

/-- **One constant across the syzygies.**  On a closed interval of a planar Newton solution, every vertical
variation has constant in-plane angular momentum.  No non-collinearity hypothesis. -/
theorem vertAngMom_const {a b : ℝ} (hN : IsNewton m q v (Icc a b)) {ζ η : ℝ → Fin 3 → ℝ}
    (hζ : ∀ t ∈ Icc a b, ∀ i, HasDerivAt (fun s => ζ s i) (η t i) t)
    (hη : ∀ t ∈ Icc a b, ∀ i, HasDerivAt (fun s => η s i) (vertAccel m (q t) (ζ t) i) t) :
    ∀ t ∈ Icc a b, vertJx m (q t) (v t) (ζ t) (η t) = vertJx m (q a) (v a) (ζ a) (η a) ∧
      vertJy m (q t) (v t) (ζ t) (η t) = vertJy m (q a) (v a) (ζ a) (η a) := by
  have hX : ∀ t ∈ Icc a b, HasDerivAt (fun s => vertJx m (q s) (v s) (ζ s) (η s)) 0 t :=
    fun t ht => (vertAngMom_hasDerivAt hN ht (hζ t ht) (hη t ht)).1
  have hY : ∀ t ∈ Icc a b, HasDerivAt (fun s => vertJy m (q s) (v s) (ζ s) (η s)) 0 t :=
    fun t ht => (vertAngMom_hasDerivAt hN ht (hζ t ht) (hη t ht)).2
  exact fun t ht => ⟨eq_of_hasDerivAt_zero hX t ht, eq_of_hasDerivAt_zero hY t ht⟩

end Wronskian

/-- Dictionary with the tilt chart (`angMom_tilt`): for a tilt `ζ = c · q`, `η = d · q + c · v`,
`j_x = p₂ - c₁ L` and `j_y = -p₁ - c₂ L`. -/
theorem vertJ_tilt (m : Fin 3 → ℝ) (q v : Fin 3 → ℂ) (c₁ c₂ d₁ d₂ : ℝ) :
    vertJx m q v (tilt c₁ c₂ q) (fun i => tilt d₁ d₂ q i + tilt c₁ c₂ v i)
        = tiltMomY m q d₁ d₂ - c₁ * angMom m q v ∧
    vertJy m q v (tilt c₁ c₂ q) (fun i => tilt d₁ d₂ q i + tilt c₁ c₂ v i)
        = -tiltMomX m q d₁ d₂ - c₂ * angMom m q v :=
  angMom_tilt m q v c₁ c₂ d₁ d₂

/-! ### The tumbling pair: the exact dichotomy (final form of Step 8)

The final proof of (e) does not perturb roots.  It uses the exact identity
`det (1 - DΠ) = det (1 - D_u U) · det (1 - Da)` (`slaving_det`; INTUITIONIST T029 §1, remark 2), which gives
`s := 2 - λ - λ⁻¹ = ε² (b_i - b_j)(b_i - b_k) (1 + O(ε))` for the reciprocal pair near `1`, and then the two
lemmas below: they hold for ANY non-zero complex `λ` with `2 - λ - λ⁻¹` real, with no smallness and no model
of the block.  (`birth_trace`, `middle_axis_unstable`, `extreme_axis_stable` are the leading-order model and
are not used by the final proof.) -/

/-- **Middle axis.**  A reciprocal pair with `2 - λ - λ⁻¹ = s < 0` is real, positive and not `1`:
one of `λ, λ⁻¹` is a real multiplier `> 1`. -/
theorem tumbling_pair_real_of_neg (lam : ℂ) (h0 : lam ≠ 0) (s : ℝ)
    (hs : 2 - (lam + lam⁻¹) = (s : ℂ)) (hneg : s < 0) :
    lam.im = 0 ∧ 0 < lam.re ∧ lam.re ≠ 1 := by
  have hq : lam * lam - (2 - (s : ℂ)) * lam + 1 = 0 := by
    have h1 : lam⁻¹ = 2 - (s : ℂ) - lam := by linear_combination -hs
    have h2 : lam * lam⁻¹ = 1 := mul_inv_cancel₀ h0
    rw [h1] at h2
    linear_combination -h2
  have hre := congrArg Complex.re hq
  have him := congrArg Complex.im hq
  simp only [Complex.add_re, Complex.sub_re, Complex.mul_re, Complex.add_im, Complex.sub_im,
    Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, Complex.one_re, Complex.one_im,
    Complex.zero_re, Complex.zero_im, Complex.re_ofNat, Complex.im_ofNat] at hre him
  have hy : lam.im = 0 := by
    by_contra hy
    have hx : 2 * lam.re = 2 - s := by
      have : lam.im * (2 * lam.re - (2 - s)) = 0 := by linear_combination him
      rcases mul_eq_zero.mp this with h | h
      · exact absurd h hy
      · linarith
    have hpos : 0 < lam.im ^ 2 := by positivity
    nlinarith
  refine ⟨hy, ?_, ?_⟩
  · rw [hy] at hre
    nlinarith [sq_nonneg lam.re]
  · intro h1
    rw [hy, h1] at hre
    linarith

/-- **Extreme axis.**  A reciprocal pair with `2 - λ - λ⁻¹ = s`, `0 < s < 4`, lies exactly on the unit
circle and is not real. -/
theorem tumbling_pair_unit_of_pos (lam : ℂ) (h0 : lam ≠ 0) (s : ℝ)
    (hs : 2 - (lam + lam⁻¹) = (s : ℂ)) (hpos : 0 < s) (hlt : s < 4) :
    ‖lam‖ = 1 ∧ lam.im ≠ 0 := by
  have hq : lam * lam - (2 - (s : ℂ)) * lam + 1 = 0 := by
    have h1 : lam⁻¹ = 2 - (s : ℂ) - lam := by linear_combination -hs
    have h2 : lam * lam⁻¹ = 1 := mul_inv_cancel₀ h0
    rw [h1] at h2
    linear_combination -h2
  have hre := congrArg Complex.re hq
  have him := congrArg Complex.im hq
  simp only [Complex.add_re, Complex.sub_re, Complex.mul_re, Complex.add_im, Complex.sub_im,
    Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, Complex.one_re, Complex.one_im,
    Complex.zero_re, Complex.zero_im, Complex.re_ofNat, Complex.im_ofNat] at hre him
  have hy : lam.im ≠ 0 := by
    intro hy
    rw [hy] at hre
    nlinarith [sq_nonneg (2 * lam.re - (2 - s))]
  have hx : 2 * lam.re = 2 - s := by
    have : lam.im * (2 * lam.re - (2 - s)) = 0 := by linear_combination him
    rcases mul_eq_zero.mp this with h | h
    · exact absurd h hy
    · linarith
  refine ⟨?_, hy⟩
  have hn : Complex.normSq lam = 1 := by
    rw [Complex.normSq_apply]
    nlinarith
  rw [Complex.normSq_eq_norm_sq] at hn
  have h3 : (‖lam‖ - 1) * (‖lam‖ + 1) = 0 := by ring_nf; linarith
  rcases mul_eq_zero.mp h3 with h4 | h4
  · linarith
  · have := norm_nonneg lam; linarith

/-! ### What symmetry does to the hypotheses, and the unfolding when (H0) fails

* `mirror_pins_axes`: if the orbit has a symmetry whose spatial part is a reflection `S` of the plane (with
  any time shift, time reversal, or permutation of equal masses), then `S B S = B`, and `B` is diagonal in
  the frame of the mirror: the two in-plane axes are symmetry axes (the Wulff–Schebesch situation).
* `rotation_forces_degenerate`: if the spatial part is a rotation that is not `±1` (order `≥ 3`), `B` is a
  multiple of the identity and (H2) fails (SKEPTIC T030 §4).
* `unfolding_branch_point`: the CRAFTSMAN's unfolding law (T031 §3).  If the periodic member of the planar
  family has angular momentum `δ ≠ 0`, the in-plane family `i` attaches to the planar family where
  `θ(t) = χ (t - δ)` equals `b_i t`, i.e. at `t = χ δ / (χ - b_i)`. -/

/-- A symmetric `2 × 2` matrix `[[a, b], [b, d]]` invariant under the mirror `diag(1, -1)` is diagonal. -/
theorem mirror_pins_axes (a b d : ℝ)
    (h : !![1, 0; 0, -1] * !![a, b; b, d] * !![1, 0; 0, -1] = !![a, b; b, d]) : b = 0 := by
  have h01 := congrFun (congrFun h 0) 1
  simp [Matrix.mul_apply, Fin.sum_univ_two] at h01
  linarith

/-- A symmetric `2 × 2` matrix commuting with a rotation `[[c, -s], [s, c]]`, `s ≠ 0` (not `±1`), is a
multiple of the identity: its two principal values coincide. -/
theorem rotation_forces_degenerate (a b d c s : ℝ) (hs : s ≠ 0)
    (h : !![c, -s; s, c] * !![a, b; b, d] = !![a, b; b, d] * !![c, -s; s, c]) : b = 0 ∧ a = d := by
  have h00 := congrFun (congrFun h 0) 0
  have h01 := congrFun (congrFun h 0) 1
  simp [Matrix.mul_apply, Fin.sum_univ_two] at h00 h01
  have hb : b = 0 := by
    have : s * b = 0 := by linarith
    rcases mul_eq_zero.mp this with h | h
    · exact absurd h hs
    · exact h
  refine ⟨hb, ?_⟩
  rw [hb] at h01
  have : s * (a - d) = 0 := by linarith
  rcases mul_eq_zero.mp this with h | h
  · exact absurd h hs
  · linarith

/-- **Unfolding law (algebra).**  With planar response `θ(t) = χ (t - δ)` and in-plane principal value
`b ≠ χ`, the branching condition `b t = χ (t - δ)` holds exactly at `t = χ δ / (χ - b)`. -/
theorem unfolding_branch_point (χ b δ t : ℝ) (h : χ ≠ b) :
    b * t = χ * (t - δ) ↔ t = χ * δ / (χ - b) := by
  have hne : χ - b ≠ 0 := sub_ne_zero.mpr h
  rw [eq_div_iff hne]
  constructor <;> intro h1 <;> linarith

/-- **Unfolding law, stability form.**  The transverse determinant of the planar family at angular momentum
`t` is `(b₁ t - χ (t - δ)) (b₂ t - χ (t - δ))`; it is negative (planar family vertically unstable) exactly
when `t` separates the two branch conditions. -/
theorem unfolding_det_neg_iff (χ b₁ b₂ δ t : ℝ) :
    (b₁ * t - χ * (t - δ)) * (b₂ * t - χ * (t - δ)) < 0 ↔
      (b₁ * t < χ * (t - δ) ∧ χ * (t - δ) < b₂ * t) ∨ (b₂ * t < χ * (t - δ) ∧ χ * (t - δ) < b₁ * t) := by
  constructor
  · intro h
    rcases mul_neg_iff.mp h with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · exact Or.inr ⟨by linarith, by linarith⟩
    · exact Or.inl ⟨by linarith, by linarith⟩
  · rintro (⟨h1, h2⟩ | ⟨h1, h2⟩)
    · exact mul_neg_of_neg_of_pos (by linarith) (by linarith)
    · exact mul_neg_of_pos_of_neg (by linarith) (by linarith)

/-! ### `vertAccel` is the linearised vertical force of the spatial problem -/

/-- One term of the vertical force: the `z`-component of the attraction of a body at horizontal distance
`r > 0` and height difference `ε d`, as a function of `ε`, has derivative `μ d / r³` at `ε = 0`. -/
theorem vertForce_term_hasDerivAt (μ r d : ℝ) (hr : 0 < r) :
    HasDerivAt (fun ε : ℝ => μ * (ε * d) / Real.sqrt (r ^ 2 + (ε * d) ^ 2) ^ 3) (μ / r ^ 3 * d) 0 := by
  have h1 : HasDerivAt (fun ε : ℝ => ε * d) d 0 := by
    simpa using (hasDerivAt_id (0 : ℝ)).mul_const d
  have h2 : HasDerivAt (fun ε : ℝ => r ^ 2 + (ε * d) ^ 2) 0 0 := by
    have := (h1.pow 2).const_add (r ^ 2)
    simpa using this
  have hpos : r ^ 2 + ((0 : ℝ) * d) ^ 2 ≠ 0 := by
    have : 0 < r ^ 2 := by positivity
    simp only [zero_mul, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, add_zero]
    exact this.ne'
  have h3 := (h2.sqrt hpos).pow 3
  have h4 := (h1.const_mul μ).div h3 (by
    have : 0 < r ^ 2 := by positivity
    simp [Real.sqrt_sq hr.le]; exact hr.ne')
  convert h4 using 1
  have hs : Real.sqrt (r ^ 2) = r := Real.sqrt_sq hr.le
  simp [hs]
  field_simp

/-- **`vertAccel` is the linearised vertical force.**  Put the three bodies at the spatial positions
`(q_i, ε ζ_i)`.  The `z`-component of the Newtonian acceleration of body `i`,
`Σ_j m_j ε (ζ_j - ζ_i) / (|q_j - q_i|² + ε² (ζ_j - ζ_i)²)^{3/2}`, has derivative `vertAccel m q ζ i` at
`ε = 0`.  (The in-plane components are even in `ε`, so they do not change to first order.)  This is the
only link between `vertAccel`, which is a definition, and the three-body problem in space, which is not
defined in this library. -/
theorem vertAccel_hasDerivAt (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) (ζ : Fin 3 → ℝ) (i : Fin 3)
    (hq : ∀ j, j ≠ i → q j ≠ q i) :
    HasDerivAt (fun ε : ℝ => ∑ j, m j * (ε * (ζ j - ζ i)) /
        Real.sqrt (‖q j - q i‖ ^ 2 + (ε * (ζ j - ζ i)) ^ 2) ^ 3) (vertAccel m q ζ i) 0 := by
  unfold vertAccel
  apply HasDerivAt.fun_sum
  intro j _
  by_cases hj : j = i
  · subst hj
    simp
    exact hasDerivAt_const _ _
  · exact vertForce_term_hasDerivAt (m j) ‖q j - q i‖ (ζ j - ζ i) (norm_pos_iff.mpr (sub_ne_zero.mpr (hq j hj)))

end Ouroboros.ThreeBody.Tumbling
