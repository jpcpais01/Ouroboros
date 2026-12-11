import Ouroboros.ThreeBody.Bridge

/-!
(Library copy of `council/sessions/20261211-three-body-ii/work/skeptic_T022_witness.lean`, SKEPTIC T026 §3, moved here by
the ARCHITECT at T028 at the SKEPTIC's invitation; only the namespace is renamed, to `Ouroboros.ThreeBody.Witness`.)

SKEPTIC T022: `NewtonFamily` is inhabited, so `NewtonFamily.first_law` is not vacuous.

Witness: Euler's collinear circular solution, three equal masses `4/5` at `-e^{it}, 0, e^{it}`
(`Ω² r³ = 5m/4 = 1`), and the family `q_s(t) = q(t + s)` with relative period `τ(s) = 1 + s` and
rotation angle `θ(s) = 1 + s`.  The variation field is `ξ = v`, `η = a` (not zero).
-/

open Real Set Filter Topology Complex
open Ouroboros.ThreeBody.Newton Ouroboros.ThreeBody.Bridge

namespace Ouroboros.ThreeBody.Witness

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


/-! ### A witness with varying masses: `NewtonMassFamily` is inhabited with `μ ≠ 0`

Euler's solution again, now with masses `m(s) = (4/5)(1+s)²` and angular velocity `1 + s`
(`Ω² r³ = 5m/4`): `q_s(t) = c e^{i(1+s)t}`, relative period `τ = 1`, angle `θ(s) = 1 + s`.
Here `μ_i = 8/5`, `ξ = t·i·q`, `η = i q - t q`, and `jac2` has a non-zero mass term. -/

noncomputable def mM (s : ℝ) : Fin 3 → ℝ := fun _ => (1 + s) ^ 2 * (4 / 5)
noncomputable def qM (s t : ℝ) (i : Fin 3) : ℂ := (c i : ℂ) * e ((1 + s) * t)
noncomputable def vM (s t : ℝ) (i : Fin 3) : ℂ :=
  (c i : ℂ) * (((1 + s : ℝ) : ℂ) * (Complex.I * e ((1 + s) * t)))
noncomputable def ξM (t : ℝ) (i : Fin 3) : ℂ := (c i : ℂ) * ((t : ℂ) * (Complex.I * e t))
noncomputable def ηM (t : ℝ) (i : Fin 3) : ℂ := (c i : ℂ) * (Complex.I * e t - (t : ℂ) * e t)

theorem hasDerivAt_e_lin (a x : ℝ) :
    HasDerivAt (fun y => e (a * y)) ((a : ℂ) * (Complex.I * e (a * x))) x := by
  have h1 : HasDerivAt (fun y : ℝ => a * y) a x := by simpa using (hasDerivAt_id x).const_mul a
  have h := HasDerivAt.scomp x (hasDerivAt_e (a * x)) h1
  simpa [Function.comp_def] using h

theorem hasDerivAt_e_lin' (t x : ℝ) :
    HasDerivAt (fun y => e ((1 + y) * t)) ((t : ℂ) * (Complex.I * e ((1 + x) * t))) x := by
  have hf : (fun y => e ((1 + y) * t)) = fun y => e t * e (t * y) := by
    funext y
    rw [← e_add]
    congr 1
    ring
  rw [hf, show (1 + x) * t = t + t * x by ring, e_add]
  have h := (hasDerivAt_e_lin t x).const_mul (e t)
  convert h using 1
  ring

theorem accel_smul (k : ℝ) (q : Fin 3 → ℂ) (i : Fin 3) :
    accel (fun _ => k * (4 / 5)) q i = (k : ℂ) * accel mE q i := by
  unfold accel mE
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  push_cast
  ring

theorem qM_eq (s t : ℝ) : qM s t = qE ((1 + s) * t) 0 := by
  funext i; simp [qM, qE]

theorem accel_qM (k s t : ℝ) (i : Fin 3) :
    accel (fun _ => k * (4 / 5)) (qM s t) i = -((k : ℂ) * ((c i : ℂ) * e ((1 + s) * t))) := by
  rw [accel_smul, qM_eq, accel_qE]
  simp [aE]

theorem isNewton_M (s : ℝ) : IsNewton (mM s) (qM s) (vM s) univ where
  dq t _ i := by
    unfold qM vM
    exact (hasDerivAt_e_lin (1 + s) t).const_mul _
  dv t _ i := by
    unfold mM
    rw [accel_qM]
    unfold vM
    have h := (((hasDerivAt_e_lin (1 + s) t).const_mul Complex.I).const_mul
      (((1 + s : ℝ) : ℂ))).const_mul (c i : ℂ)
    convert h using 1
    push_cast
    linear_combination (-(c i : ℂ) * (1 + (s : ℂ)) ^ 2 * e ((1 + s) * t)) * Complex.I_mul_I
  noColl t _ i j hij := by
    unfold qM
    intro h
    have := mul_right_cancel₀ (e_ne ((1 + s) * t)) h
    exact c_inj i j hij (by exact_mod_cast this)

theorem e_zero : e 0 = 1 := by simp [e]

/-- **`NewtonMassFamily` is inhabited with non-zero mass increments** `μ_i = 8/5`. -/
theorem newtonMassFamily_M :
    NewtonMassFamily mM (fun _ => 8 / 5) qM vM (fun _ => 1) (fun s => 1 + s) 0 0 1 ξM ηM where
  mpos := by
    filter_upwards [eventually_gt_nhds (show (-1 : ℝ) < 0 by norm_num)] with s hs i
    have : 0 < 1 + s := by linarith
    unfold mM; positivity
  hm i := by
    unfold mM
    have h := ((((hasDerivAt_id (0 : ℝ)).const_add 1).pow 2).mul_const (4 / 5 : ℝ))
    convert h using 1
    simp; norm_num
  sol := Eventually.of_forall isNewton_M
  per := Eventually.of_forall fun s i => by
    simp only [qM, mul_one, mul_zero, e_zero]
    unfold e
    ring
  perv := Eventually.of_forall fun s i => by
    simp only [vM, mul_one, mul_zero, e_zero]
    unfold e
    ring
  hτ := hasDerivAt_const _ _
  hθ := by simpa using (hasDerivAt_id (0 : ℝ)).const_add 1
  hξ t i := by
    unfold qM ξM
    have h := (hasDerivAt_e_lin' t 0).const_mul (c i : ℂ)
    simpa using h
  hη t i := by
    unfold vM ηM
    have h1 : HasDerivAt (fun y : ℝ => ((1 + y : ℝ) : ℂ)) 1 0 := by
      simpa using ((hasDerivAt_id (0 : ℝ)).const_add 1).ofReal_comp
    have h := ((h1.mul ((hasDerivAt_e_lin' t 0).const_mul Complex.I)).const_mul (c i : ℂ))
    convert h using 1
    simp
    left
    linear_combination (-((t : ℂ) * e t)) * Complex.I_mul_I
  jac1 t i := by
    unfold ξM ηM
    have h1 : HasDerivAt (fun y : ℝ => (y : ℂ)) 1 t := by
      simpa using (hasDerivAt_id t).ofReal_comp
    have he : HasDerivAt e (Complex.I * e t) t := hasDerivAt_e t
    have h := (h1.mul (he.const_mul Complex.I)).const_mul (c i : ℂ)
    convert h using 1
    linear_combination (-(c i : ℂ) * (t : ℂ) * e t) * Complex.I_mul_I
  jac2 t i := by
    -- the linearised force along ξ: differentiate the acceleration (fixed masses `mE`) along `s ↦ qM s t`
    have hlin : accelLin (mM 0) (qM 0 t) (ξM t) i = -((c i : ℂ) * ((t : ℂ) * (Complex.I * e t))) := by
      have hq : ∀ j, HasDerivAt (fun s => qM s t j) (ξM t j) 0 := fun j => by
        unfold qM ξM
        have h := (hasDerivAt_e_lin' t 0).const_mul (c j : ℂ)
        simpa using h
      have h1 := accel_hasDerivAt (mM 0) (q := fun s => qM s t) (ξ := ξM t) (s₀ := 0) hq
        ((isNewton_M 0).noColl t (mem_univ t)) i
      have h2 : HasDerivAt (fun s => accel (mM 0) (qM s t) i)
          (-((c i : ℂ) * ((t : ℂ) * (Complex.I * e t)))) 0 := by
        have hm0 : mM 0 = fun _ => (1 : ℝ) * (4 / 5) := by funext j; simp [mM]
        simp only [hm0, accel_qM]
        have h : HasDerivAt (fun s => -((c i : ℂ) * e ((1 + s) * t)))
            (-((c i : ℂ) * ((t : ℂ) * (Complex.I * e ((1 + 0) * t))))) 0 :=
          ((hasDerivAt_e_lin' t 0).const_mul (c i : ℂ)).neg
        convert h using 1 <;> simp
      exact h1.unique h2
    have hμ : accel (fun _ => (8 / 5 : ℝ)) (qM 0 t) i = -(2 * ((c i : ℂ) * e t)) := by
      have : (fun _ : Fin 3 => (8 / 5 : ℝ)) = fun _ => (2 : ℝ) * (4 / 5) := by funext j; norm_num
      rw [this, accel_qM]
      simp
    rw [hlin, hμ]
    unfold ηM
    have h1 : HasDerivAt (fun y : ℝ => (y : ℂ)) 1 t := by
      simpa using (hasDerivAt_id t).ofReal_comp
    have he : HasDerivAt e (Complex.I * e t) t := hasDerivAt_e t
    have h := ((he.const_mul Complex.I).sub (h1.mul he)).const_mul (c i : ℂ)
    convert h using 1
    linear_combination (-(c i : ℂ) * e t) * Complex.I_mul_I
  hqj i := by
    unfold qM e
    fun_prop
  hvj i := by
    unfold vM e
    fun_prop

/-- The mass form of the first law on this witness. -/
theorem first_law_M :
    energy (mM 0) (qM 0 0) (vM 0 0) < 0 ∧
    HasDerivAt (fun s => 1 * (-energy (mM s) (qM s 0) (vM s 0)) ^ ((3 : ℝ) / 2))
      ((-energy (mM 0) (qM 0 0) (vM 0 0)) ^ ((1 : ℝ) / 2) *
        ((angMom (mM 0) (qM 0 0) (vM 0 0) * 1
          + ∑ i, (8 / 5) / mM 0 i * ∫ t in (0 : ℝ)..1, shareEnergy (mM 0) (qM 0 t) (vM 0 t) i) / 2)) 0 :=
  newtonMassFamily_M.first_law (by norm_num)

end Ouroboros.ThreeBody.Witness
