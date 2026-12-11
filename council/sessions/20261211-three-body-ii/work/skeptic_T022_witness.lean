import Ouroboros.ThreeBody.Bridge

/-!
SKEPTIC T022: `NewtonFamily` is inhabited, so `NewtonFamily.first_law` is not vacuous.

Witness: Euler's collinear circular solution, three equal masses `4/5` at `-e^{it}, 0, e^{it}`
(`Ω² r³ = 5m/4 = 1`), and the family `q_s(t) = q(t + s)` with relative period `τ(s) = 1 + s` and
rotation angle `θ(s) = 1 + s`.  The variation field is `ξ = v`, `η = a` (not zero).
-/

open Real Set Filter Topology Complex
open Ouroboros.ThreeBody.Newton Ouroboros.ThreeBody.Bridge

namespace Ouroboros.ThreeBody.SkepticWitness

/-- `e x = exp(i x)`. -/
noncomputable def e (x : ℝ) : ℂ := Complex.exp (x * Complex.I)

theorem norm_e (x : ℝ) : ‖e x‖ = 1 := by
  unfold e; exact Complex.norm_exp_ofReal_mul_I x

theorem e_ne (x : ℝ) : e x ≠ 0 := Complex.exp_ne_zero _

theorem hasDerivAt_e (x : ℝ) : HasDerivAt e (Complex.I * e x) x := by
  unfold e
  have h1 : HasDerivAt (fun y : ℝ => ((y : ℂ)) * Complex.I) Complex.I x := by
    simpa using (Complex.ofRealCLM.hasDerivAt (x := x)).mul_const Complex.I
  have := h1.cexp
  convert this using 1
  ring

/-- positions on the line: `-1, 0, 1`. -/
noncomputable def c : Fin 3 → ℝ := ![-1, 0, 1]

noncomputable def mE : Fin 3 → ℝ := fun _ => 4 / 5

noncomputable def qE (s t : ℝ) (i : Fin 3) : ℂ := (c i : ℂ) * e (s + t)
noncomputable def vE (s t : ℝ) (i : Fin 3) : ℂ := (c i : ℂ) * (Complex.I * e (s + t))
noncomputable def aE (s t : ℝ) (i : Fin 3) : ℂ := -((c i : ℂ) * e (s + t))

theorem accel_qE (s t : ℝ) (i : Fin 3) : accel mE (qE s t) i = aE s t i := by
  have hn : ∀ r : ℝ, ‖(r : ℂ) * e (s + t)‖ = |r| := fun r => by
    rw [norm_mul, norm_e, mul_one, Complex.norm_real, Real.norm_eq_abs]
  have hd : ∀ j k : Fin 3, qE s t j - qE s t k = ((c j - c k : ℝ) : ℂ) * e (s + t) := fun j k => by
    unfold qE; push_cast; ring
  unfold accel
  simp only [hd, hn, Fin.sum_univ_three]
  fin_cases i <;> simp [c, mE, aE] <;> ring_nf <;> norm_num <;> ring

theorem hasDerivAt_e_shift (a x : ℝ) : HasDerivAt (fun y => e (a + y)) (Complex.I * e (a + x)) x := by
  have h1 : HasDerivAt (fun y : ℝ => a + y) 1 x := by simpa using (hasDerivAt_id x).const_add a
  have h := HasDerivAt.scomp x (hasDerivAt_e (a + x)) h1
  simpa [Function.comp_def] using h

theorem hasDerivAt_e_shift' (a x : ℝ) : HasDerivAt (fun y => e (y + a)) (Complex.I * e (x + a)) x := by
  have h1 : HasDerivAt (fun y : ℝ => y + a) 1 x := by simpa using (hasDerivAt_id x).add_const a
  have h := HasDerivAt.scomp x (hasDerivAt_e (x + a)) h1
  simpa [Function.comp_def] using h

theorem c_inj : ∀ i j : Fin 3, i ≠ j → c i ≠ c j := by
  intro i j hij
  fin_cases i <;> fin_cases j <;> simp_all [c] <;> norm_num

/-- Euler's collinear circular solution (and each of its time shifts) solves Newton's equations. -/
theorem isNewton_E (s : ℝ) : IsNewton mE (qE s) (vE s) univ where
  dq t _ i := by
    unfold qE vE
    exact (hasDerivAt_e_shift s t).const_mul _
  dv t _ i := by
    rw [accel_qE]
    unfold vE aE
    have h := ((hasDerivAt_e_shift s t).const_mul Complex.I).const_mul (c i : ℂ)
    convert h using 1
    rw [← mul_assoc Complex.I, Complex.I_mul_I]
    ring
  noColl t _ i j hij := by
    unfold qE
    intro h
    have := mul_right_cancel₀ (e_ne (s + t)) h
    exact c_inj i j hij (by exact_mod_cast this)

theorem e_add (x y : ℝ) : e (x + y) = e x * e y := by
  unfold e
  rw [← Complex.exp_add]
  congr 1
  push_cast
  ring

/-- **`NewtonFamily` is inhabited**: the time-shift family of Euler's circular solution, with
`τ(s) = 1 + s`, `θ(s) = 1 + s`, at `s₀ = 0`.  The variation is `ξ = v`, `η = a`. -/
theorem newtonFamily_E :
    NewtonFamily mE qE vE (fun s => 1 + s) (fun s => 1 + s) 0 1 1 (vE 0) (aE 0) where
  sol := Eventually.of_forall isNewton_E
  per := Eventually.of_forall fun s i => by
    show (c i : ℂ) * e (s + (1 + s)) = Complex.exp (((1 + s : ℝ) : ℂ) * Complex.I) * ((c i : ℂ) * e (s + 0))
    rw [show s + (1 + s) = (1 + s) + (s + 0) by ring, e_add (1 + s) (s + 0)]
    unfold e
    ring
  perv := Eventually.of_forall fun s i => by
    show (c i : ℂ) * (Complex.I * e (s + (1 + s)))
      = Complex.exp (((1 + s : ℝ) : ℂ) * Complex.I) * ((c i : ℂ) * (Complex.I * e (s + 0)))
    rw [show s + (1 + s) = (1 + s) + (s + 0) by ring, e_add (1 + s) (s + 0)]
    unfold e
    ring
  hτ := by simpa using (hasDerivAt_id (0 : ℝ)).const_add 1
  hθ := by simpa using (hasDerivAt_id (0 : ℝ)).const_add 1
  hξ t i := by
    unfold qE vE
    exact (hasDerivAt_e_shift' t 0).const_mul _
  hη t i := by
    unfold vE aE
    have h := ((hasDerivAt_e_shift' t 0).const_mul Complex.I).const_mul (c i : ℂ)
    convert h using 1
    rw [← mul_assoc Complex.I, Complex.I_mul_I]
    ring
  jac1 t i := by
    have h := (isNewton_E 0).dv t (mem_univ t) i
    rw [accel_qE] at h
    exact h
  jac2 t i := by
    -- d/dt a = -v, and the linearised force along ξ = v is -v
    have hlin : accelLin mE (qE 0 t) (vE 0 t) i = -vE 0 t i := by
      have h1 := accel_hasDerivAt mE (q := fun r => qE 0 r) (ξ := vE 0 t) (s₀ := t)
        (fun j => (isNewton_E 0).dq t (mem_univ t) j) ((isNewton_E 0).noColl t (mem_univ t)) i
      have h2 : HasDerivAt (fun r => accel mE (qE 0 r) i) (-vE 0 t i) t := by
        simp only [accel_qE]
        unfold aE vE
        exact ((hasDerivAt_e_shift 0 t).const_mul (c i : ℂ)).neg
      exact h1.unique h2
    rw [hlin]
    unfold aE vE
    exact ((hasDerivAt_e_shift 0 t).const_mul (c i : ℂ)).neg
  hqj i := by
    unfold qE e
    fun_prop
  hvj i := by
    unfold vE e
    fun_prop

/-- The conclusion of the first law on the witness: `E < 0` and `d/ds [(1+s)|E|^{3/2}] = |E|^{1/2} L / 2`. -/
theorem first_law_E :
    energy mE (qE 0 0) (vE 0 0) < 0 ∧
    HasDerivAt (fun s => (1 + s) * (-energy mE (qE s 0) (vE s 0)) ^ ((3 : ℝ) / 2))
      ((-energy mE (qE 0 0) (vE 0 0)) ^ ((1 : ℝ) / 2) * (angMom mE (qE 0 0) (vE 0 0) * 1 / 2)) 0 :=
  newtonFamily_E.first_law (fun _ => by unfold mE; norm_num) (by norm_num)

end Ouroboros.ThreeBody.SkepticWitness
