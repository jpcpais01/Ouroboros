import Mathlib

/-!
# The planar three-body problem: Newton's equations and the classical integrals

ARCHITECT, session 20261211-three-body-ii (T013).

The plane is `ℂ`, a configuration is `q : Fin 3 → ℂ`, a velocity is `v : Fin 3 → ℂ`, the masses are
`m : Fin 3 → ℝ`, and `G = 1`.  Nothing assumes that the centre of mass is at the origin.

* `IsNewton m q v J` : `q' = v`, `v' = accel m q` at every time of `J`, and no collision on `J`.
* `kinetic`, `potential` (`U > 0`), `energy = K - U`, `linMom`, `angMom`, `inertia`, `inertiaDot`,
  `area` (`Δ`, twice the signed area of the triangle: `Δ = 0` iff the bodies are collinear, a *syzygy*),
  `areaDot` (`Δ̇`), `stiffness` (`Q`), `relAngMom` (`M ×` the angular momentum about the centre of mass).
* `linMom_hasDerivAt`, `angMom_hasDerivAt`, `energy_hasDerivAt` : the derivatives of `P`, `L`, `E` along a
  solution vanish; `linMom_const`, `angMom_const`, `energy_const` : they are constant on a closed interval.
* `inertia_hasDerivAt`, `lagrange_jacobi` : `I' = İ` and `Ï = 4K - 2U`.
* `area_hasDerivAt`, `areaDot_hasDerivAt` : `Δ' = Δ̇` and the **area equation** `Δ̈ = -Q Δ + 2 Δ₂`, where
  `Δ₂ = area v` is the area of the velocity triangle (all masses, any angular momentum).
-/

open Real Set

namespace Ouroboros.ThreeBody.Newton

/-! ### Definitions -/

/-- `u ∧ v`, the signed area of the parallelogram on `u, v`. -/
def wedge (u v : ℂ) : ℝ := u.re * v.im - u.im * v.re

/-- The Euclidean inner product of the plane. -/
def dot (u v : ℂ) : ℝ := u.re * v.re + u.im * v.im

/-- Newtonian acceleration of body `i` (`G = 1`): `Σ_j m_j (q_j - q_i) / |q_j - q_i|³`.
The sum runs over all `j`; the term `j = i` is `(m_i / 0) * 0 = 0`. -/
noncomputable def accel (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) (i : Fin 3) : ℂ :=
  ∑ j, ((m j / ‖q j - q i‖ ^ 3 : ℝ) : ℂ) * (q j - q i)

/-- `q, v` solve Newton's equations at every time of `J`, with no collision there.
`HasDerivAt` is the two-sided derivative, also at the end points of `J`: the solution is a pair of functions
on `ℝ` which solves the equations at each time of `J`. -/
structure IsNewton (m : Fin 3 → ℝ) (q v : ℝ → Fin 3 → ℂ) (J : Set ℝ) : Prop where
  dq : ∀ t ∈ J, ∀ i, HasDerivAt (fun s => q s i) (v t i) t
  dv : ∀ t ∈ J, ∀ i, HasDerivAt (fun s => v s i) (accel m (q t) i) t
  noColl : ∀ t ∈ J, ∀ i j, i ≠ j → q t i ≠ q t j

/-- Kinetic energy `K = Σ m_i |v_i|² / 2`. -/
noncomputable def kinetic (m : Fin 3 → ℝ) (v : Fin 3 → ℂ) : ℝ := ∑ i, m i * ‖v i‖ ^ 2 / 2

/-- The force function `U = Σ_{i<j} m_i m_j / r_ij > 0` (minus the potential energy). -/
noncomputable def potential (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) : ℝ :=
  m 0 * m 1 / ‖q 0 - q 1‖ + m 0 * m 2 / ‖q 0 - q 2‖ + m 1 * m 2 / ‖q 1 - q 2‖

/-- Total energy `E = K - U`. -/
noncomputable def energy (m : Fin 3 → ℝ) (q v : Fin 3 → ℂ) : ℝ := kinetic m v - potential m q

/-- Total linear momentum `P = Σ m_i v_i`. -/
noncomputable def linMom (m : Fin 3 → ℝ) (v : Fin 3 → ℂ) : ℂ := ∑ i, (m i : ℂ) * v i

/-- Total angular momentum about the origin, `L = Σ m_i q_i ∧ v_i`. -/
def angMom (m : Fin 3 → ℝ) (q v : Fin 3 → ℂ) : ℝ := ∑ i, m i * wedge (q i) (v i)

/-- Moment of inertia about the origin, `I = Σ m_i |q_i|²`. -/
noncomputable def inertia (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) : ℝ := ∑ i, m i * ‖q i‖ ^ 2

/-- The time derivative of `I` at the state `(q, v)`: `İ = 2 Σ m_i q_i · v_i`. -/
def inertiaDot (m : Fin 3 → ℝ) (q v : Fin 3 → ℂ) : ℝ := 2 * ∑ i, m i * dot (q i) (v i)

/-- `Δ = (q₁ - q₀) ∧ (q₂ - q₀)`: twice the signed area of the triangle.
`area q = 0` iff the three bodies are collinear (a syzygy). -/
def area (q : Fin 3 → ℂ) : ℝ := wedge (q 1 - q 0) (q 2 - q 0)

/-- The time derivative of `Δ` at the state `(q, v)`. -/
def areaDot (q v : Fin 3 → ℂ) : ℝ := wedge (v 1 - v 0) (q 2 - q 0) + wedge (q 1 - q 0) (v 2 - v 0)

/-- `Q = Σ_{i<j} (m_i + m_j) / r_ij³`, the coefficient of the area equation `Δ̈ = -Q Δ + 2 Δ₂`. -/
noncomputable def stiffness (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) : ℝ :=
  (m 0 + m 1) / ‖q 0 - q 1‖ ^ 3 + (m 0 + m 2) / ‖q 0 - q 2‖ ^ 3 + (m 1 + m 2) / ‖q 1 - q 2‖ ^ 3

/-- `Σ_{i<j} m_i m_j (q_j - q_i) ∧ (v_j - v_i)`: the total mass times the angular momentum about the centre
of mass, in the frame of the centre of mass.  See `relAngMom_eq`. -/
def relAngMom (m : Fin 3 → ℝ) (q v : Fin 3 → ℂ) : ℝ :=
  m 0 * m 1 * wedge (q 1 - q 0) (v 1 - v 0) + m 0 * m 2 * wedge (q 2 - q 0) (v 2 - v 0)
    + m 1 * m 2 * wedge (q 2 - q 1) (v 2 - v 1)

/-! ### Elementary facts -/

/-- Lagrange's identity: `Σ_{i<j} m_i m_j (q_j-q_i) ∧ (v_j-v_i) = M L - (Σ m_i q_i) ∧ P`. -/
theorem relAngMom_eq (m : Fin 3 → ℝ) (q v : Fin 3 → ℂ) :
    relAngMom m q v = (m 0 + m 1 + m 2) * angMom m q v - wedge (∑ i, (m i : ℂ) * q i) (linMom m v) := by
  simp [relAngMom, angMom, linMom, wedge, Fin.sum_univ_three]
  ring

/-- With zero total momentum, zero angular momentum about the origin is zero angular momentum about the
centre of mass. -/
theorem relAngMom_eq_zero {m : Fin 3 → ℝ} {q v : Fin 3 → ℂ} (hP : linMom m v = 0)
    (hL : angMom m q v = 0) : relAngMom m q v = 0 := by
  rw [relAngMom_eq, hP, hL]
  simp [wedge]

theorem kinetic_nonneg {m : Fin 3 → ℝ} (hm : ∀ i, 0 ≤ m i) (v : Fin 3 → ℂ) : 0 ≤ kinetic m v :=
  Finset.sum_nonneg fun i _ => div_nonneg (mul_nonneg (hm i) (sq_nonneg _)) zero_le_two

/-- `U = K - E ≥ -E`. -/
theorem neg_energy_le_potential {m : Fin 3 → ℝ} (hm : ∀ i, 0 ≤ m i) (q v : Fin 3 → ℂ) :
    -energy m q v ≤ potential m q := by
  have := kinetic_nonneg hm v
  unfold energy
  linarith

theorem accel_re (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) (i : Fin 3) :
    (accel m q i).re = ∑ j, m j / ‖q j - q i‖ ^ 3 * ((q j).re - (q i).re) := by
  simp only [accel, Complex.re_sum, Complex.re_ofReal_mul, Complex.sub_re]

theorem accel_im (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) (i : Fin 3) :
    (accel m q i).im = ∑ j, m j / ‖q j - q i‖ ^ 3 * ((q j).im - (q i).im) := by
  simp only [accel, Complex.im_sum, Complex.im_ofReal_mul, Complex.sub_im]

theorem hasDerivAt_re {f : ℝ → ℂ} {f' : ℂ} {t : ℝ} (h : HasDerivAt f f' t) :
    HasDerivAt (fun s => (f s).re) f'.re t :=
  Complex.reCLM.hasFDerivAt.comp_hasDerivAt t h

theorem hasDerivAt_im {f : ℝ → ℂ} {f' : ℂ} {t : ℝ} (h : HasDerivAt f f' t) :
    HasDerivAt (fun s => (f s).im) f'.im t :=
  Complex.imCLM.hasFDerivAt.comp_hasDerivAt t h

/-- The derivative of `1 / |z(t)|` is `-(z · z') / |z|³`. -/
theorem hasDerivAt_norm_inv {z : ℝ → ℂ} {z' : ℂ} {t : ℝ} (h : HasDerivAt z z' t) (hz : z t ≠ 0) :
    HasDerivAt (fun s => ‖z s‖⁻¹) (-(dot (z t) z') / ‖z t‖ ^ 3) t := by
  have hx := hasDerivAt_re h
  have hy := hasDerivAt_im h
  have hn := (hx.mul hx).add (hy.mul hy)
  have hpos : 0 < (z t).re * (z t).re + (z t).im * (z t).im := by
    rw [← Complex.normSq_apply]
    exact Complex.normSq_pos.mpr hz
  have hs := hn.sqrt hpos.ne'
  have hr : 0 < √((z t).re * (z t).re + (z t).im * (z t).im) := Real.sqrt_pos.mpr hpos
  have hi := hs.inv hr.ne'
  convert hi using 1
  · funext s
    simp [Complex.norm_def, Complex.normSq_apply]
  · rw [Complex.norm_def, Complex.normSq_apply]
    simp only [dot, Pi.mul_apply, Pi.add_apply]
    field_simp
    ring

/-- A function with zero derivative at every point of `[a, b]` is constant there. -/
theorem eq_of_hasDerivAt_zero {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F] {f : ℝ → F} {a b : ℝ}
    (h : ∀ t ∈ Icc a b, HasDerivAt f 0 t) : ∀ t ∈ Icc a b, f t = f a :=
  constant_of_has_deriv_right_zero (fun t ht => (h t ht).continuousAt.continuousWithinAt)
    (fun t ht => (h t (Ico_subset_Icc_self ht)).hasDerivWithinAt)

/-! ### Conservation laws -/

section Solution

variable {m : Fin 3 → ℝ} {q v : ℝ → Fin 3 → ℂ} {J : Set ℝ} {t : ℝ}

/-- Conservation of linear momentum, infinitesimal form. -/
theorem linMom_hasDerivAt (hN : IsNewton m q v J) (ht : t ∈ J) :
    HasDerivAt (fun s => linMom m (v s)) 0 t := by
  have h := (((hN.dv t ht 0).const_mul (m 0 : ℂ)).add ((hN.dv t ht 1).const_mul (m 1 : ℂ))).add
    ((hN.dv t ht 2).const_mul (m 2 : ℂ))
  convert h using 1
  · funext s
    simp [linMom, Fin.sum_univ_three]
  · simp only [accel, Fin.sum_univ_three, norm_sub_rev (q t 1) (q t 0), norm_sub_rev (q t 2) (q t 0),
      norm_sub_rev (q t 2) (q t 1)]
    push_cast
    ring

/-- Conservation of angular momentum, infinitesimal form. -/
theorem angMom_hasDerivAt (hN : IsNewton m q v J) (ht : t ∈ J) :
    HasDerivAt (fun s => angMom m (q s) (v s)) 0 t := by
  have x := fun i => hasDerivAt_re (hN.dq t ht i)
  have y := fun i => hasDerivAt_im (hN.dq t ht i)
  have vx := fun i => hasDerivAt_re (hN.dv t ht i)
  have vy := fun i => hasDerivAt_im (hN.dv t ht i)
  have term := fun i => (((x i).mul (vy i)).sub ((y i).mul (vx i))).const_mul (m i)
  have h := ((term 0).add (term 1)).add (term 2)
  convert h using 1
  · funext s
    simp [angMom, wedge, Fin.sum_univ_three]
  · simp only [accel_re, accel_im, Fin.sum_univ_three, norm_sub_rev (q t 1) (q t 0),
      norm_sub_rev (q t 2) (q t 0), norm_sub_rev (q t 2) (q t 1)]
    ring

/-- Conservation of energy, infinitesimal form.  This is where the absence of collisions is used. -/
theorem energy_hasDerivAt (hN : IsNewton m q v J) (ht : t ∈ J) :
    HasDerivAt (fun s => energy m (q s) (v s)) 0 t := by
  have vx := fun i => hasDerivAt_re (hN.dv t ht i)
  have vy := fun i => hasDerivAt_im (hN.dv t ht i)
  have kin := fun i => ((((vx i).mul (vx i)).add ((vy i).mul (vy i))).const_mul (m i)).div_const 2
  have pair := fun i j (hij : i ≠ j) => (hasDerivAt_norm_inv ((hN.dq t ht i).sub (hN.dq t ht j))
    (sub_ne_zero.mpr (hN.noColl t ht i j hij))).const_mul (m i * m j)
  have h := (((kin 0).add (kin 1)).add (kin 2)).sub
    (((pair 0 1 (by decide)).add (pair 0 2 (by decide))).add (pair 1 2 (by decide)))
  convert h using 1
  · funext s
    simp [energy, kinetic, potential, Fin.sum_univ_three, Complex.sq_norm, Complex.normSq_apply,
      div_eq_mul_inv]
  · simp only [accel_re, accel_im, Fin.sum_univ_three, dot, Pi.sub_apply, Complex.sub_re, Complex.sub_im,
      norm_sub_rev (q t 1) (q t 0), norm_sub_rev (q t 2) (q t 0), norm_sub_rev (q t 2) (q t 1)]
    ring

/-- Linear momentum is constant on a closed interval of a solution. -/
theorem linMom_const {a b : ℝ} (hN : IsNewton m q v (Icc a b)) :
    ∀ t ∈ Icc a b, linMom m (v t) = linMom m (v a) :=
  eq_of_hasDerivAt_zero fun _ ht => linMom_hasDerivAt hN ht

/-- Angular momentum is constant on a closed interval of a solution. -/
theorem angMom_const {a b : ℝ} (hN : IsNewton m q v (Icc a b)) :
    ∀ t ∈ Icc a b, angMom m (q t) (v t) = angMom m (q a) (v a) :=
  eq_of_hasDerivAt_zero fun _ ht => angMom_hasDerivAt hN ht

/-- Energy is constant on a closed interval of a (collision-free) solution. -/
theorem energy_const {a b : ℝ} (hN : IsNewton m q v (Icc a b)) :
    ∀ t ∈ Icc a b, energy m (q t) (v t) = energy m (q a) (v a) :=
  eq_of_hasDerivAt_zero fun _ ht => energy_hasDerivAt hN ht

/-! ### The area equation -/

/-- `Δ' = Δ̇`. -/
theorem area_hasDerivAt (hN : IsNewton m q v J) (ht : t ∈ J) :
    HasDerivAt (fun s => area (q s)) (areaDot (q t) (v t)) t := by
  have x := fun i => hasDerivAt_re (hN.dq t ht i)
  have y := fun i => hasDerivAt_im (hN.dq t ht i)
  have h := (((x 1).sub (x 0)).mul ((y 2).sub (y 0))).sub (((y 1).sub (y 0)).mul ((x 2).sub (x 0)))
  convert h using 1
  · funext s
    simp [area, wedge]
  · simp [areaDot, wedge]
    ring

/-- **The area equation** (all masses, any angular momentum): along a solution of Newton's equations
`Δ̈ = -Q Δ + 2 Δ₂`, with `Q = Σ (m_i + m_j) / r_ij³` and `Δ₂` the area of the velocity triangle. -/
theorem areaDot_hasDerivAt (hN : IsNewton m q v J) (ht : t ∈ J) :
    HasDerivAt (fun s => areaDot (q s) (v s))
      (-(stiffness m (q t)) * area (q t) + 2 * area (v t)) t := by
  have x := fun i => hasDerivAt_re (hN.dq t ht i)
  have y := fun i => hasDerivAt_im (hN.dq t ht i)
  have vx := fun i => hasDerivAt_re (hN.dv t ht i)
  have vy := fun i => hasDerivAt_im (hN.dv t ht i)
  have h := ((((vx 1).sub (vx 0)).mul ((y 2).sub (y 0))).sub (((vy 1).sub (vy 0)).mul ((x 2).sub (x 0)))).add
    ((((x 1).sub (x 0)).mul ((vy 2).sub (vy 0))).sub (((y 1).sub (y 0)).mul ((vx 2).sub (vx 0))))
  convert h using 1
  · funext s
    simp [areaDot, wedge]
  · simp only [accel_re, accel_im, Fin.sum_univ_three, stiffness, area, wedge, Complex.sub_re,
      Complex.sub_im, Pi.sub_apply, norm_sub_rev (q t 1) (q t 0), norm_sub_rev (q t 2) (q t 0),
      norm_sub_rev (q t 2) (q t 1)]
    ring

/-! ### The Lagrange–Jacobi identity -/

/-- `I' = İ`. -/
theorem inertia_hasDerivAt (hN : IsNewton m q v J) (ht : t ∈ J) :
    HasDerivAt (fun s => inertia m (q s)) (inertiaDot m (q t) (v t)) t := by
  have x := fun i => hasDerivAt_re (hN.dq t ht i)
  have y := fun i => hasDerivAt_im (hN.dq t ht i)
  have term := fun i => (((x i).mul (x i)).add ((y i).mul (y i))).const_mul (m i)
  have h := ((term 0).add (term 1)).add (term 2)
  convert h using 1
  · funext s
    simp [inertia, Fin.sum_univ_three, Complex.sq_norm, Complex.normSq_apply]
  · simp only [inertiaDot, dot, Fin.sum_univ_three]
    ring

/-- **Lagrange–Jacobi**: `Ï = 4K - 2U` along a collision-free solution (inertia about the origin; no
assumption on the centre of mass). -/
theorem lagrange_jacobi (hN : IsNewton m q v J) (ht : t ∈ J) :
    HasDerivAt (fun s => inertiaDot m (q s) (v s)) (4 * kinetic m (v t) - 2 * potential m (q t)) t := by
  have x := fun i => hasDerivAt_re (hN.dq t ht i)
  have y := fun i => hasDerivAt_im (hN.dq t ht i)
  have vx := fun i => hasDerivAt_re (hN.dv t ht i)
  have vy := fun i => hasDerivAt_im (hN.dv t ht i)
  have term := fun i => (((x i).mul (vx i)).add ((y i).mul (vy i))).const_mul (m i)
  have h := (((term 0).add (term 1)).add (term 2)).const_mul 2
  convert h using 1
  · funext s
    simp [inertiaDot, dot, Fin.sum_univ_three]
  · have e : ∀ i j, i ≠ j → m i * m j / ‖q t i - q t j‖
        = m i * m j * (((q t i).re - (q t j).re) ^ 2 + ((q t i).im - (q t j).im) ^ 2)
          / ‖q t i - q t j‖ ^ 3 := by
      intro i j hij
      have hr : ‖q t i - q t j‖ ≠ 0 := norm_ne_zero_iff.mpr (sub_ne_zero.mpr (hN.noColl t ht i j hij))
      have hsq : ((q t i).re - (q t j).re) ^ 2 + ((q t i).im - (q t j).im) ^ 2 = ‖q t i - q t j‖ ^ 2 := by
        rw [Complex.sq_norm, Complex.normSq_apply, Complex.sub_re, Complex.sub_im]
        ring
      rw [hsq]
      field_simp
    simp only [kinetic, potential, Fin.sum_univ_three, Complex.sq_norm, Complex.normSq_apply, accel_re,
      accel_im, norm_sub_rev (q t 1) (q t 0), norm_sub_rev (q t 2) (q t 0), norm_sub_rev (q t 2) (q t 1)]
    rw [e 0 1 (by decide), e 0 2 (by decide), e 1 2 (by decide)]
    ring

end Solution

end Ouroboros.ThreeBody.Newton
