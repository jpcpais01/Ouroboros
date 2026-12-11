import Mathlib

/-!
INTUITIONIST T002 (seed).  The algebraic core of the "first law" of three-body families.

Along a one-parameter family (parameter `s`) of relative periodic orbits, write
`E s < 0` (energy), `τ s` (relative period), `θ s` (rotation per relative period), `L s` (angular momentum),
`S s = ∫₀^τ 2K dt` (the unreduced action `∮ p dq`).  Two inputs, both on paper for now:
* `hS`  : the virial theorem for a homogeneous potential of degree -1,  `S = 2 |E| τ = -2 E τ`;
* `hvar`: the first-variation formula                                 `S' = τ E' + L θ'`.
Conclusion: the scale-invariant period `T* = τ |E|^{3/2}` satisfies `(T*)' = (1/2) (L |E|^{1/2}) θ'`.
-/

theorem first_law_core (E τ θ L S : ℝ → ℝ) (s E' τ' θ' : ℝ)
    (hE : HasDerivAt E E' s) (hτ : HasDerivAt τ τ' s) (_hθ : HasDerivAt θ θ' s)
    (hneg : E s < 0)
    (hS : ∀ x, S x = -2 * E x * τ x)
    (hvar : HasDerivAt S (τ s * E' + L s * θ') s) :
    HasDerivAt (fun x => τ x * (-E x) ^ ((3 : ℝ) / 2))
      (1 / 2 * (L s * (-E s) ^ ((1 : ℝ) / 2)) * θ') s := by
  -- the derivative of S computed from the virial identity
  have hS' : HasDerivAt S (-2 * E' * τ s + -2 * E s * τ') s := by
    have h1 : HasDerivAt (fun x => -2 * E x * τ x) (-2 * E' * τ s + -2 * E s * τ') s := by
      exact (hE.const_mul (-2 : ℝ)).mul hτ
    have hfun : S = fun x => -2 * E x * τ x := funext hS
    rw [hfun]; exact h1
  have key : -2 * E' * τ s + -2 * E s * τ' = τ s * E' + L s * θ' := hS'.unique hvar
  have hpos : 0 < -E s := by linarith
  have hpow : HasDerivAt (fun x => (-E x) ^ ((3 : ℝ) / 2))
      (-E' * ((3 : ℝ) / 2) * (-E s) ^ ((3 : ℝ) / 2 - 1)) s := by
    have := (hE.neg).rpow_const (p := (3 : ℝ) / 2) (Or.inl hpos.ne')
    simpa using this
  have hprod := hτ.mul hpow
  have h32 : (-E s) ^ ((3 : ℝ) / 2) = (-E s) * (-E s) ^ ((1 : ℝ) / 2) := by
    have : ((3 : ℝ) / 2) = 1 + 1 / 2 := by norm_num
    rw [this, Real.rpow_add hpos, Real.rpow_one]
  have h12 : (-E s) ^ ((3 : ℝ) / 2 - 1) = (-E s) ^ ((1 : ℝ) / 2) := by norm_num
  convert hprod using 1
  rw [h12, h32]
  have : τ' * (-E s) = (3 * τ s * E' + L s * θ') / 2 := by linarith
  linear_combination (-1) * ((-E s) ^ ((1 : ℝ) / 2)) * this
