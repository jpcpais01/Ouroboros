import Mathlib
import Ouroboros.ThreeBody.FirstLaw

/-!
# Law K, part (i): the linear algebra (session 20261211-three-body-ii, ARCHITECT T022)

Law K (INTUITIONIST T015 §3, audited by SKEPTIC T020 §2): for a relative periodic orbit of the planar
`N`-body problem, with `M̂ = dR_{-θ} dΦ_τ`, `S = span (X_H, X_J)`, `C = S^ω`, `P_red` the map induced by
`M̂` on `C / S`, and `𝓗 = det N` for `N : W / S → C` induced by `M̂ - 1`,

  `det (1 - P_red) = -(2 E² / (3 T*)) · 𝓗 · dL*/dθ`.

This file proves the finite-dimensional part and connects it to `FirstLaw.henon_jacobian`.

* **Part 1, the Hill brick** (CRAFTSMAN T021 §1.3; block matrices over a commutative ring, `det B` a unit).
  For `M = [[A, B], [C, D]]` and `S = C + (D - 1) B⁻¹ (1 - A)`: the factorisation `hill_factor`,
  `det (M - 1) = (-1)^n det B · det S` (`det_sub_one_eq`), the kernel of `M - 1`
  (`sub_one_mulVec_eq_zero_iff`), `S = D B⁻¹ + B⁻¹ A - B⁻¹ - B⁻ᵀ` and `Sᵀ = S` for symplectic `M`
  (`hillS_eq_of_symplectic`, `hillS_symm`), the block-triangular Gram matrix of `β(u, v) = ω((M - 1) u, v)`
  (`gram_congr`), its determinant on a complement of the kernel (`det_gram_hillFrame`), and over `ℝ` the
  sign `(-1)^{(n-k) + neg S} sign det B` when `Q` diagonalises `S` (`det_gram_hillFrame_sign`).
* **Part 2, Lemma A** (ARCHITECT T019 §4).  `tangent_symm`: Hénon's relation is the symplecticity of the
  monodromy on the symmetry block.  `AdaptedFrame`: the frame `(X_a ; Y_a ; w_i)`.  In such a frame `M - 1`
  kills `S` and lands in `C` (`toMatrix_X_col`, `toMatrix_Y_row`), `redMap` is the induced map on `C / S`
  (`redMap_spec`), and `𝓗 = det B · det (P_red - 1)` when the `Y_a` are tangent to the family
  (`det_hillMatrix_of_tangent`); for arbitrary duals `Y_a` the corner is a Schur complement
  (`det_hillMatrix_schur`).  `det β = 𝓗 · det ω|_w` (`det_betaGram`) links the two bricks, and `𝓗` is the
  same in every adapted frame with the given `X_a` (`det_hillMatrix_indep`).
* **Part 3, Law K (i)**: `henon_relation`, `first_law_of_henon`, `lawK_det`, `lawK`, `multiplier_one_iff`;
  and the form without a two-parameter family: `lawK_scaling`, `lawK_isoenergetic` (the scaling vector
  splits off the energy direction; only the isoenergetic family tangent is a hypothesis; no calculus);
  `scaling_vector_of_family`: the hypotheses of `lawK` imply those of `lawK_scaling`.
* **Part 4**: the chain rule behind the hypotheses (`family_tangent`, `integral_tangent`).
* **Part 5**: a witness (`adaptedFrame_shear`, `lawK_hypotheses_consistent`): the hypotheses of Lemma A and of
  `lawK_det` are jointly satisfiable (model with `C / S = 0`).

## What is assumed and what is proved

Hypotheses of `lawK` (nothing about a flow is proved here):
1. `AdaptedFrame ω M̂ b`: `ω` alternating, `M̂` preserves `ω`, `M̂ X_a = X_a`, `ω(X_a, X_b) = 0`,
   `ω(X_a, Y_b) = δ_ab`, `ω(X_a, w_i) = 0`, and `(X, Y, w)` is a basis.  (That the monodromy of a
   relative periodic orbit is symplectic and fixes `X_H`, `X_J`, and that such a basis exists, is not
   formalised.  Non-degeneracy of `ω` is not needed.)
2. `hYE`, `hYL`: `(M̂ - 1) Y_a = -∂_a τ · X_H + ∂_a ϑ · X_J`: the `Y_a` are the tangents `∂z/∂E`, `∂z/∂L` of a
   two-parameter family of relative periodic orbits.  `family_tangent` derives this equation from the
   derivative of `(z, τ, θ) ↦ R_{-θ} Φ_τ z`; the existence of the family is not formalised (it holds iff
   `P_red - 1` is invertible; without it use `det_hillMatrix_schur`).
3. The family is a scaling family, `τ(E, L) = T*(L√(-E)) / (-E)^{3/2}`, `ϑ(E, L) = θ(L√(-E))`, with `T*`
   and `θ` differentiable at `ℓ₀`; `τE, τL, ϑE, ϑL` are its partial derivatives at `(E₀, L₀)`.
4. For the last form: `κ · dθ/dL* = 1`, `T* ≠ 0`, `dim C / S` even.

`lawK_scaling` / `lawK_isoenergetic` replace 2 and 3 by: a vector `Z` with `(M̂ - 1) Z = -3τ X_H` (the
scaling tangent), `Y_E = (Z - L Y_L) / (-2E)`, and the one equation `(M̂ - 1) Y_L = -τ_L X_H + ϑ_L X_J`.

Proved from these: Hénon's relation `∂ϑ/∂E = -∂τ/∂L`, the first law `dT*/dℓ = (1/2) ℓ dθ/dℓ` (it is not
assumed), the block-triangular form of `N`, and the identity.
`𝓗` is the determinant of `N` in the frame; it does not depend on the frame once `X_H`, `X_J` are given
(`det_hillMatrix_indep`; SKEPTIC T020 §2, remark 2).  Part (ii) of Law K (`sign 𝓗 = (-1)^ind`) is not in
this file; Part 1 is its linear-algebra half (what is missing there: the Morse index theorem, and
`sign det B(T) = (-1)^{#conjugate instants}`).
-/

open Matrix

namespace Ouroboros.ThreeBody.LawK

set_option linter.unusedSectionVars false

/-! ## Part 1: the Hill brick (block matrices) -/

section Hill

variable {R : Type*} [CommRing R] {n r : Type*} [Fintype n] [DecidableEq n] [Fintype r] [DecidableEq r]

/-- The second variation on broken Jacobi fields. -/
noncomputable def hillS (A B C D : Matrix n n R) : Matrix n n R := C + (D - 1) * B⁻¹ * (1 - A)

/-- The standard symplectic Gram matrix in coordinates `(ξ, π)`: `ω(u, v) = ξ_u · π_v - π_u · ξ_v`. -/
def Jc (n R : Type*) [CommRing R] [DecidableEq n] : Matrix (n ⊕ n) (n ⊕ n) R := fromBlocks 0 1 (-1) 0

omit [Fintype n] in
theorem fromBlocks_sub_one (A B C D : Matrix n n R) :
    fromBlocks A B C D - 1 = fromBlocks (A - 1) B C (D - 1) := by
  rw [← fromBlocks_one, sub_eq_add_neg, fromBlocks_neg, fromBlocks_add]
  simp [sub_eq_add_neg]

theorem hill_factor (A B C D : Matrix n n R) (hB : IsUnit B.det) :
    fromBlocks A B C D - 1
      = fromBlocks 1 0 ((D - 1) * B⁻¹) 1 * fromBlocks (A - 1) B (hillS A B C D) 0 := by
  rw [fromBlocks_sub_one, fromBlocks_multiply]
  congr 1
  · simp
  · simp
  · simp only [hillS, Matrix.one_mul]
    noncomm_ring
  · simp [Matrix.mul_assoc, nonsing_inv_mul _ hB]

theorem det_fromBlocks_zero₂₂' (P B S : Matrix n n R) (hB : IsUnit B.det) :
    (fromBlocks P B S 0).det = (-1) ^ Fintype.card n * B.det * S.det := by
  have h : fromBlocks P B S 0 * fromBlocks 1 0 (B⁻¹ * (1 - P)) 1 = fromBlocks 1 B S 0 := by
    rw [fromBlocks_multiply]
    congr 1
    · rw [← Matrix.mul_assoc, mul_nonsing_inv _ hB]; simp
    · simp
    · simp
    · simp
  have h2 := congrArg det h
  rw [det_mul, det_fromBlocks_zero₁₂, det_fromBlocks_one₁₁] at h2
  simp only [det_one, mul_one, zero_sub] at h2
  rw [h2, det_neg, det_mul]
  ring

/-- **Hill's determinant, non-degenerate form.** -/
theorem det_sub_one_eq (A B C D : Matrix n n R) (hB : IsUnit B.det) :
    (fromBlocks A B C D - 1).det = (-1) ^ Fintype.card n * B.det * (hillS A B C D).det := by
  rw [hill_factor A B C D hB, det_mul, det_fromBlocks_zero₁₂, det_fromBlocks_zero₂₂' _ _ _ hB]
  simp

/-- The kernel of `M - 1`: `(ξ, π)` is fixed by `M` iff `S ξ = 0` and `π = B⁻¹ (1 - A) ξ`. -/
theorem sub_one_mulVec_eq_zero_iff (A B C D : Matrix n n R) (hB : IsUnit B.det) (ξ π : n → R) :
    (fromBlocks A B C D - 1) *ᵥ Sum.elim ξ π = 0
      ↔ hillS A B C D *ᵥ ξ = 0 ∧ π = B⁻¹ *ᵥ ((1 - A) *ᵥ ξ) := by
  rw [fromBlocks_sub_one, fromBlocks_mulVec]
  have key : ∀ x y : n → R, (Sum.elim x y : n ⊕ n → R) = 0 ↔ x = 0 ∧ y = 0 := by
    intro x y
    constructor
    · intro h
      exact ⟨funext fun i => by simpa using congrFun h (Sum.inl i),
        funext fun i => by simpa using congrFun h (Sum.inr i)⟩
    · rintro ⟨rfl, rfl⟩
      ext i; cases i <;> rfl
  rw [key]
  simp only [Sum.elim_comp_inl, Sum.elim_comp_inr]
  have hπ : (A - 1) *ᵥ ξ + B *ᵥ π = 0 ↔ π = B⁻¹ *ᵥ ((1 - A) *ᵥ ξ) := by
    constructor
    · intro h
      have h1 : B *ᵥ π = (1 - A) *ᵥ ξ := by
        have : (1 - A) *ᵥ ξ = -((A - 1) *ᵥ ξ) := by rw [← neg_mulVec]; simp
        rw [this]; exact eq_neg_of_add_eq_zero_right h
      rw [← h1, mulVec_mulVec, nonsing_inv_mul _ hB, one_mulVec]
    · intro h
      rw [h, mulVec_mulVec, mul_nonsing_inv _ hB, one_mulVec, ← add_mulVec]
      simp
  rw [hπ]
  constructor
  · rintro ⟨h1, h2⟩
    refine ⟨?_, h1⟩
    rw [h1] at h2
    rw [hillS, add_mulVec, ← mulVec_mulVec, ← mulVec_mulVec]
    exact h2
  · rintro ⟨h1, h2⟩
    refine ⟨h2, ?_⟩
    rw [h2]
    rw [hillS, add_mulVec, ← mulVec_mulVec, ← mulVec_mulVec] at h1
    exact h1

omit [Fintype n] in
theorem fromBlocks_transpose_mem {A B C D : Matrix n n R} [Fintype n]
    (hM : fromBlocks A B C D ∈ symplecticGroup n R) :
    fromBlocks Aᵀ Cᵀ Bᵀ Dᵀ ∈ symplecticGroup n R := by
  rw [← fromBlocks_transpose]; exact SymplecticGroup.transpose_mem hM

/-- `D B⁻¹` is symmetric for a symplectic monodromy. -/
theorem D_mul_inv_symm {A B C D : Matrix n n R} (hB : IsUnit B.det)
    (hM : fromBlocks A B C D ∈ symplecticGroup n R) : D * B⁻¹ = (B⁻¹)ᵀ * Dᵀ := by
  obtain ⟨-, h2, -⟩ := SymplecticGroup.fromBlocks_mem_iff.1 hM
  have hBt : IsUnit Bᵀ.det := by rwa [det_transpose]
  rw [transpose_nonsing_inv]
  calc D * B⁻¹ = (Bᵀ)⁻¹ * (Bᵀ * D) * B⁻¹ := by
        rw [← Matrix.mul_assoc, nonsing_inv_mul _ hBt, Matrix.one_mul]
    _ = (Bᵀ)⁻¹ * (Dᵀ * B) * B⁻¹ := by rw [h2]
    _ = (Bᵀ)⁻¹ * Dᵀ := by
        rw [Matrix.mul_assoc, Matrix.mul_assoc, mul_nonsing_inv _ hB, Matrix.mul_one]

/-- `B⁻¹ A` is symmetric for a symplectic monodromy. -/
theorem inv_mul_A_symm {A B C D : Matrix n n R} (hB : IsUnit B.det)
    (hM : fromBlocks A B C D ∈ symplecticGroup n R) : B⁻¹ * A = Aᵀ * (B⁻¹)ᵀ := by
  obtain ⟨h1, -, -⟩ := SymplecticGroup.fromBlocks_mem_iff.1 (fromBlocks_transpose_mem hM)
  simp only [transpose_transpose] at h1
  -- `h1 : A * Bᵀ = B * Aᵀ`
  have hBt : IsUnit Bᵀ.det := by rwa [det_transpose]
  rw [transpose_nonsing_inv]
  calc B⁻¹ * A = B⁻¹ * (A * Bᵀ) * (Bᵀ)⁻¹ := by
        rw [Matrix.mul_assoc, Matrix.mul_assoc, mul_nonsing_inv _ hBt, Matrix.mul_one]
    _ = B⁻¹ * (B * Aᵀ) * (Bᵀ)⁻¹ := by rw [h1]
    _ = Aᵀ * (Bᵀ)⁻¹ := by rw [← Matrix.mul_assoc, nonsing_inv_mul _ hB, Matrix.one_mul]

/-- For a symplectic monodromy `S = D B⁻¹ + B⁻¹ A - B⁻¹ - B⁻ᵀ` (the Hessian of the generating function). -/
theorem hillS_eq_of_symplectic {A B C D : Matrix n n R} (hB : IsUnit B.det)
    (hM : fromBlocks A B C D ∈ symplecticGroup n R) :
    hillS A B C D = D * B⁻¹ + B⁻¹ * A - B⁻¹ - (B⁻¹)ᵀ := by
  obtain ⟨-, -, h3⟩ := SymplecticGroup.fromBlocks_mem_iff.1 hM
  -- `Dᵀ A - Bᵀ C = 1`
  have h3' : Dᵀ * A - Bᵀ * C = 1 := by
    have := congrArg transpose h3
    simpa [transpose_sub, transpose_mul] using this
  have hBt : IsUnit Bᵀ.det := by rwa [det_transpose]
  have hC : C = D * B⁻¹ * A - (B⁻¹)ᵀ := by
    have : Bᵀ * C = Dᵀ * A - 1 := by rw [← h3']; abel
    calc C = (Bᵀ)⁻¹ * (Bᵀ * C) := by rw [← Matrix.mul_assoc, nonsing_inv_mul _ hBt, Matrix.one_mul]
      _ = (B⁻¹)ᵀ * Dᵀ * A - (B⁻¹)ᵀ := by
        rw [this, transpose_nonsing_inv]; noncomm_ring
      _ = D * B⁻¹ * A - (B⁻¹)ᵀ := by rw [← D_mul_inv_symm hB hM]
  rw [hillS, hC]
  noncomm_ring

/-- **`S` is symmetric** when the monodromy is symplectic. -/
theorem hillS_symm {A B C D : Matrix n n R} (hB : IsUnit B.det)
    (hM : fromBlocks A B C D ∈ symplecticGroup n R) : (hillS A B C D)ᵀ = hillS A B C D := by
  rw [hillS_eq_of_symplectic hB hM]
  simp only [transpose_sub, transpose_add, transpose_mul, transpose_transpose]
  rw [← D_mul_inv_symm hB hM, ← inv_mul_A_symm hB hM]
  abel

/-- The coordinate change `(ξ, π) ↦ (ξ, η)`, `η = (A - 1) ξ + B π`. -/
def hillΦ (A B : Matrix n n R) : Matrix (n ⊕ n) (n ⊕ n) R := fromBlocks 1 0 (A - 1) B

/-- The Gram matrix of `β(u, v) = ω((M - 1) u, v)` in the coordinates `(ξ, η)`: block triangular with
diagonal blocks `-Sᵀ` and `B⁻¹`. -/
noncomputable def hillGram (A B C D : Matrix n n R) : Matrix (n ⊕ n) (n ⊕ n) R :=
  fromBlocks (-(hillS A B C D)ᵀ) 0 (-(B⁻¹ * (A - 1) + (B⁻¹)ᵀ * (D - 1)ᵀ)) B⁻¹

/-- **The Gram matrix of `β` is block triangular** (no symplecticity needed):
`(M - 1)ᵀ J = Φᵀ · [[-Sᵀ, 0], [*, B⁻¹]] · Φ`. -/
theorem gram_congr (A B C D : Matrix n n R) (hB : IsUnit B.det) :
    (fromBlocks A B C D - 1)ᵀ * Jc n R = (hillΦ A B)ᵀ * hillGram A B C D * hillΦ A B := by
  have hBt : IsUnit Bᵀ.det := by rwa [det_transpose]
  have e1 : Bᵀ * (B⁻¹)ᵀ = 1 := by rw [transpose_nonsing_inv, mul_nonsing_inv _ hBt]
  rw [fromBlocks_sub_one, hillΦ, hillGram, Jc, fromBlocks_transpose, fromBlocks_transpose,
    fromBlocks_multiply, fromBlocks_multiply, fromBlocks_multiply]
  congr 1
  · simp only [hillS, transpose_add, transpose_mul, transpose_sub, transpose_one]
    noncomm_ring
  · simp [Matrix.mul_assoc, nonsing_inv_mul _ hB]
  · simp only [transpose_zero, Matrix.zero_mul, neg_zero, zero_add, Matrix.mul_add, Matrix.mul_neg,
      Matrix.mul_one, Matrix.mul_zero]
    rw [← Matrix.mul_assoc Bᵀ (B⁻¹)ᵀ, e1, Matrix.one_mul, Matrix.mul_assoc]
    abel
  · simp [Matrix.mul_assoc, nonsing_inv_mul _ hB]

/-- The frame `U = Φ⁻¹ · diag(Q, 1)`: its first block of columns is `(ξ, π) = (Q e, B⁻¹ (1 - A) Q e)`
(the vectors with `η = 0`), its second block is `(0, B⁻¹ e)` (the vectors with `ξ = 0`, `η = e`). -/
noncomputable def hillFrame (A B : Matrix n n R) (Q : Matrix n r R) : Matrix (n ⊕ n) (r ⊕ n) R :=
  fromBlocks Q 0 (B⁻¹ * (1 - A) * Q) B⁻¹

omit [Fintype r] [DecidableEq r] in
theorem hillΦ_mul_hillFrame (A B : Matrix n n R) (hB : IsUnit B.det) (Q : Matrix n r R) :
    hillΦ A B * hillFrame A B Q = fromBlocks Q 0 0 1 := by
  rw [hillΦ, hillFrame, fromBlocks_multiply]
  congr 1
  · simp
  · simp
  · rw [← Matrix.mul_assoc, ← Matrix.mul_assoc, mul_nonsing_inv _ hB, Matrix.one_mul,
      ← Matrix.add_mul]
    simp
  · simp [mul_nonsing_inv _ hB]

omit [Fintype r] [DecidableEq r] in
/-- **The Gram matrix of `β` on the frame `U`** (CRAFTSMAN T021 §1.3, the determinant brick).  If the
columns of `Q` span a complement of `ker S`, the columns of `U` span a complement of
`ker (M - 1) = {(ξ, B⁻¹(1-A)ξ) : S ξ = 0}`, and the Gram matrix of `β(u, v) = ω((M - 1) u, v)` on it is
block triangular with diagonal blocks `-Qᵀ Sᵀ Q` and `B⁻¹`. -/
theorem gram_hillFrame (A B C D : Matrix n n R) (hB : IsUnit B.det) (Q : Matrix n r R) :
    (hillFrame A B Q)ᵀ * ((fromBlocks A B C D - 1)ᵀ * Jc n R) * hillFrame A B Q
      = fromBlocks (-(Qᵀ * (hillS A B C D)ᵀ * Q)) 0
          (-(B⁻¹ * (A - 1) + (B⁻¹)ᵀ * (D - 1)ᵀ) * Q) B⁻¹ := by
  have h := hillΦ_mul_hillFrame A B hB Q
  have ht : (hillFrame A B Q)ᵀ * (hillΦ A B)ᵀ = fromBlocks Qᵀ 0 0 1 := by
    rw [← transpose_mul, h, fromBlocks_transpose]; simp
  rw [gram_congr A B C D hB]
  calc (hillFrame A B Q)ᵀ * ((hillΦ A B)ᵀ * hillGram A B C D * hillΦ A B) * hillFrame A B Q
      = ((hillFrame A B Q)ᵀ * (hillΦ A B)ᵀ) * hillGram A B C D * (hillΦ A B * hillFrame A B Q) := by
        simp only [Matrix.mul_assoc]
    _ = _ := by
        rw [h, ht, hillGram, fromBlocks_multiply, fromBlocks_multiply]
        congr 1 <;> simp [Matrix.mul_assoc]

/-- **Hill parity brick.** With `r` the number of columns of `Q`:
`det (β on the frame U) = (-1)^r · det (Qᵀ Sᵀ Q) · det B⁻¹`.
For a symplectic monodromy `Sᵀ = S` (`hillS_symm`); over `ℝ`, with `Q` a basis of a complement of
`ker S`, `r = n - k` and `sign det (Qᵀ S Q) = (-1)^{neg S}`, so the sign of `det β` on `V / ker (M - 1)`
is `(-1)^{n-k} (-1)^{neg S} sign det B`. -/
theorem det_gram_hillFrame (A B C D : Matrix n n R) (hB : IsUnit B.det) (Q : Matrix n r R) :
    ((hillFrame A B Q)ᵀ * ((fromBlocks A B C D - 1)ᵀ * Jc n R) * hillFrame A B Q).det
      = (-1) ^ Fintype.card r * (Qᵀ * (hillS A B C D)ᵀ * Q).det * (B⁻¹).det := by
  rw [gram_hillFrame A B C D hB, det_fromBlocks_zero₁₂, det_neg]

end Hill

/-! ### The Hill brick over `ℝ`: the sign -/

section HillSign

variable {n r : Type*} [Fintype n] [DecidableEq n] [Fintype r] [DecidableEq r]

omit [DecidableEq r] in
theorem prod_eq_neg_one_pow_mul_abs (d : r → ℝ) :
    ∏ i, d i = (-1) ^ (Finset.univ.filter fun i => d i < 0).card * ∏ i, |d i| := by
  rw [Finset.card_eq_sum_ones, Finset.sum_filter, ← Finset.prod_pow_eq_pow_sum, ← Finset.prod_mul_distrib]
  refine Finset.prod_congr rfl fun i _ => ?_
  split_ifs with h
  · rw [abs_of_neg h]; ring
  · rw [abs_of_nonneg (not_lt.1 h)]; ring

/-- **Hill parity, sign form** (CRAFTSMAN T021 §1.3).  Over `ℝ`, if `Q` diagonalises the form `S` on a
complement of its kernel, `Qᵀ Sᵀ Q = diag d` with all `d i ≠ 0`, then
`det β = (-1)^{r + neg} · |∏ d| / det B`, `neg = #{i : d i < 0}` (the negative index of `S`),
`r = n - dim ker S`: `sign det β = (-1)^{(n - k) + neg S} · sign det B`. -/
theorem det_gram_hillFrame_sign (A B C D : Matrix n n ℝ) (hB : IsUnit B.det) (Q : Matrix n r ℝ)
    (d : r → ℝ) (hd : Qᵀ * (hillS A B C D)ᵀ * Q = diagonal d) :
    ((hillFrame A B Q)ᵀ * ((fromBlocks A B C D - 1)ᵀ * Jc n ℝ) * hillFrame A B Q).det
      = (-1) ^ (Fintype.card r + (Finset.univ.filter fun i => d i < 0).card)
          * ((∏ i, |d i|) / B.det) := by
  rw [det_gram_hillFrame A B C D hB, hd, det_diagonal, prod_eq_neg_one_pow_mul_abs, det_nonsing_inv,
    Ring.inverse_eq_inv']
  ring

end HillSign

/-! ## Part 2: Lemma A (symplectic linear algebra in an adapted frame) -/

section Frame

variable {R : Type*} [CommRing R] {W : Type*} [AddCommGroup W] [Module R W]
variable {κ ι : Type*} [Fintype κ] [DecidableEq κ] [Fintype ι] [DecidableEq ι]

omit [Fintype κ] [Fintype ι] [DecidableEq ι] in
/-- A map preserving `ω` and fixing `X` moves every vector inside the `ω`-orthogonal of `X`. -/
theorem omega_fixed_sub_one {ω : LinearMap.BilinForm R W} {M : W →ₗ[R] W}
    (hM : ∀ u v, ω (M u) (M v) = ω u v) {X : W} (hX : M X = X) (v : W) :
    ω X ((M - 1) v) = 0 := by
  have h := hM X v
  rw [hX] at h
  simp [h]

omit [DecidableEq ι] [Fintype ι] in
/-- **Hénon's relation is the symplecticity of the monodromy on the symmetry block** (Lemma A, first
half).  If `X_a` span an isotropic subspace, `ω(X_a, Y_b) = δ_ab`, and the symplectic map `M` moves the
`Y_a` inside the span of the `X_b`, `M Y_a = Y_a + Σ_b B_ab X_b`, then `B` is symmetric. -/
theorem tangent_symm {ω : LinearMap.BilinForm R W} (hω : ω.IsAlt) {M : W →ₗ[R] W}
    (hM : ∀ u v, ω (M u) (M v) = ω u v) {X Y : κ → W}
    (hXX : ∀ a a', ω (X a) (X a') = 0)
    (hXY : ∀ a a', ω (X a) (Y a') = if a = a' then 1 else 0)
    {B : Matrix κ κ R} (hY : ∀ a, M (Y a) = Y a + ∑ a', B a a' • X a') : B.IsSymm := by
  have hYX : ∀ a a', ω (Y a) (X a') = -(if a' = a then 1 else 0) := by
    intro a a'; rw [← hXY]; exact (hω.neg_eq (X a') (Y a)).symm
  ext a c
  have h := hM (Y c) (Y a)
  rw [hY, hY] at h
  simp only [map_add, map_sum, map_smul, LinearMap.add_apply, LinearMap.sum_apply,
    LinearMap.smul_apply, hXX, hXY, hYX, smul_eq_mul, mul_zero, Finset.sum_const_zero, add_zero,
    mul_neg, mul_ite, mul_one, Finset.sum_neg_distrib, Finset.sum_ite_eq',
    Finset.mem_univ, ite_true] at h
  rw [Matrix.transpose_apply]
  linear_combination h

/-- An **adapted frame** for a symplectic map `M` with fixed vectors: a basis
`(X_a ; Y_a ; w_i)` of `W`, indexed by `κ ⊕ κ ⊕ ι`, such that
* `ω` is alternating and `M` preserves it;
* the `X_a` are fixed by `M` and span an isotropic subspace `S`;
* `ω(X_a, Y_b) = δ_ab` (the `Y_a` are dual to the `X_a`);
* the `w_i` lie in `C = S^ω`.
For a relative periodic orbit: `κ = Fin 2`, `X = (X_H, X_J)`, `M = dR_{-θ} dΦ_τ`. -/
structure AdaptedFrame (ω : LinearMap.BilinForm R W) (M : W →ₗ[R] W)
    (b : Module.Basis (κ ⊕ κ ⊕ ι) R W) : Prop where
  alt : ω.IsAlt
  symp : ∀ u v, ω (M u) (M v) = ω u v
  fixed : ∀ a, M (b (Sum.inl a)) = b (Sum.inl a)
  isotropic : ∀ a a', ω (b (Sum.inl a)) (b (Sum.inl a')) = 0
  dual : ∀ a a', ω (b (Sum.inl a)) (b (Sum.inr (Sum.inl a'))) = if a = a' then 1 else 0
  orth : ∀ a i, ω (b (Sum.inl a)) (b (Sum.inr (Sum.inr i))) = 0

variable (b : Module.Basis (κ ⊕ κ ⊕ ι) R W) (M : W →ₗ[R] W)

/-- `B_ab`: the `X_b`-coordinate of `(M - 1) Y_a`. -/
noncomputable def tangentBlock : Matrix κ κ R := fun a a' => b.repr ((M - 1) (b (Sum.inr (Sum.inl a)))) (Sum.inl a')

/-- `u_ai`: the `X_a`-coordinate of `(M - 1) w_i`. -/
noncomputable def uBlock : Matrix κ ι R := fun a i => b.repr ((M - 1) (b (Sum.inr (Sum.inr i)))) (Sum.inl a)

/-- `l_ia`: the `w_i`-coordinate of `(M - 1) Y_a`.  It vanishes when the `Y_a` are tangent to the family. -/
noncomputable def lBlock : Matrix ι κ R :=
  fun i a => b.repr ((M - 1) (b (Sum.inr (Sum.inl a)))) (Sum.inr (Sum.inr i))

/-- `P_red`: the matrix of the map induced by `M` on `C / S` in the basis `[w_i]`. -/
noncomputable def redMap : Matrix ι ι R := fun i j => b.repr (M (b (Sum.inr (Sum.inr j)))) (Sum.inr (Sum.inr i))

/-- `N : W / S → C` induced by `M - 1`, in the bases `([Y_a], [w_i])` and `(X_a, w_i)`: the rows `X, w`
and the columns `Y, w` of the matrix of `M - 1`.  Its determinant is `𝓗`. -/
noncomputable def hillMatrix : Matrix (κ ⊕ ι) (κ ⊕ ι) R :=
  (LinearMap.toMatrix b b (M - 1)).submatrix (Sum.elim Sum.inl (Sum.inr ∘ Sum.inr)) Sum.inr

theorem hillMatrix_eq :
    hillMatrix b M = fromBlocks (tangentBlock b M)ᵀ (uBlock b M) (lBlock b M) (redMap b M - 1) := by
  ext i j
  rcases i with a | i <;> rcases j with a' | j <;>
    simp [hillMatrix, tangentBlock, uBlock, lBlock, redMap, LinearMap.toMatrix_apply,
      Matrix.one_apply, eq_comm]

variable {b M} {ω : LinearMap.BilinForm R W}

/-- In an adapted frame the `Y_a`-coordinate of a vector `v` is `ω(X_a, v)`. -/
theorem AdaptedFrame.repr_Y (hF : AdaptedFrame ω M b) (a : κ) (v : W) :
    b.repr v (Sum.inr (Sum.inl a)) = ω (b (Sum.inl a)) v := by
  calc b.repr v (Sum.inr (Sum.inl a))
      = ∑ i, b.repr v i * ω (b (Sum.inl a)) (b i) := by
        rw [Fintype.sum_sum_type, Fintype.sum_sum_type]
        simp [hF.isotropic, hF.dual, hF.orth]
    _ = ω (b (Sum.inl a)) (∑ i, b.repr v i • b i) := by
        simp only [map_sum, map_smul, smul_eq_mul]
    _ = ω (b (Sum.inl a)) v := by rw [b.sum_repr]

/-- `C = S^ω` is the set of vectors without `Y`-coordinates. -/
theorem AdaptedFrame.mem_C_iff (hF : AdaptedFrame ω M b) (v : W) :
    (∀ a, ω (b (Sum.inl a)) v = 0) ↔ ∀ a, b.repr v (Sum.inr (Sum.inl a)) = 0 := by
  simp [hF.repr_Y]

/-- `M - 1` maps `W` into `C`: the `Y`-rows of its matrix vanish. -/
theorem AdaptedFrame.toMatrix_Y_row (hF : AdaptedFrame ω M b) (a : κ) (j : κ ⊕ κ ⊕ ι) :
    LinearMap.toMatrix b b (M - 1) (Sum.inr (Sum.inl a)) j = 0 := by
  rw [LinearMap.toMatrix_apply, hF.repr_Y]
  exact omega_fixed_sub_one hF.symp (hF.fixed a) _

/-- `M - 1` kills `S`: the `X`-columns of its matrix vanish. -/
theorem AdaptedFrame.toMatrix_X_col (hF : AdaptedFrame ω M b) (i : κ ⊕ κ ⊕ ι) (a : κ) :
    LinearMap.toMatrix b b (M - 1) i (Sum.inl a) = 0 := by
  rw [LinearMap.toMatrix_apply]
  simp [hF.fixed a]

omit [Fintype κ] [Fintype ι] [DecidableEq ι] in
/-- `M` preserves `C`. -/
theorem AdaptedFrame.map_mem_C (hF : AdaptedFrame ω M b) {v : W}
    (hv : ∀ a, ω (b (Sum.inl a)) v = 0) (a : κ) : ω (b (Sum.inl a)) (M v) = 0 := by
  have h := hF.symp (b (Sum.inl a)) v
  rw [hF.fixed a] at h
  rw [h, hv]

/-- **`redMap` is the map induced by `M` on `C / S`**: for `v ∈ C` the `w`-coordinates of `M v` are
`P_red` applied to the `w`-coordinates of `v`. -/
theorem AdaptedFrame.redMap_spec (hF : AdaptedFrame ω M b) {v : W}
    (hv : ∀ a, ω (b (Sum.inl a)) v = 0) (i : ι) :
    b.repr (M v) (Sum.inr (Sum.inr i))
      = ∑ j, redMap b M i j * b.repr v (Sum.inr (Sum.inr j)) := by
  have hY := (hF.mem_C_iff v).1 hv
  calc b.repr (M v) (Sum.inr (Sum.inr i))
      = b.repr (M (∑ k, b.repr v k • b k)) (Sum.inr (Sum.inr i)) := by rw [b.sum_repr]
    _ = ∑ k, b.repr v k * b.repr (M (b k)) (Sum.inr (Sum.inr i)) := by
        simp only [map_sum, map_smul, Finset.sum_apply', Finsupp.smul_apply, smul_eq_mul]
    _ = ∑ j, redMap b M i j * b.repr v (Sum.inr (Sum.inr j)) := by
        rw [Fintype.sum_sum_type, Fintype.sum_sum_type]
        simp [hF.fixed, hY, redMap, mul_comm]

omit [Fintype ι] in
/-- If `(M - 1) Y_a = Σ_b B_ab X_b` (the `Y_a` are tangent to the family of relative periodic orbits),
the corner block is `B` and the block `l` vanishes. -/
theorem blocks_of_tangent {B : Matrix κ κ R}
    (hY : ∀ a, (M - 1) (b (Sum.inr (Sum.inl a))) = ∑ a', B a a' • b (Sum.inl a')) :
    tangentBlock b M = B ∧ lBlock b M = 0 := by
  constructor
  · ext a a'
    simp [tangentBlock, hY, Finsupp.single_apply]
  · ext i a
    simp [lBlock, hY]

/-- **Lemma A, second half (INTUITIONIST T015 §3.2): `𝓗 = det B · det (P_red - 1)`** in a frame whose
`Y_a` are tangent to the family. -/
theorem det_hillMatrix_of_tangent {B : Matrix κ κ R}
    (hY : ∀ a, (M - 1) (b (Sum.inr (Sum.inl a))) = ∑ a', B a a' • b (Sum.inl a')) :
    (hillMatrix b M).det = B.det * (redMap b M - 1).det := by
  obtain ⟨h1, h2⟩ := blocks_of_tangent hY
  rw [hillMatrix_eq, h1, h2, det_fromBlocks_zero₂₁, det_transpose]

/-- **Lemma A, Schur form (SKEPTIC T020 §2, remark 1).**  For arbitrary duals `Y_a` (no tangency), if
`P_red - 1` is invertible then `𝓗 = det (P_red - 1) · det (Bᵀ - u (P_red - 1)⁻¹ l)`: the corner block of
the triangular form is the Schur complement. -/
theorem det_hillMatrix_schur (h : IsUnit (redMap b M - 1).det) :
    (hillMatrix b M).det = (redMap b M - 1).det *
      ((tangentBlock b M)ᵀ - uBlock b M * (redMap b M - 1)⁻¹ * lBlock b M).det := by
  let _ := invertibleOfIsUnitDet _ h
  rw [hillMatrix_eq, det_fromBlocks₂₂, invOf_eq_nonsing_inv]

/-- Hénon's relation in an adapted frame: the tangent block is symmetric. -/
theorem AdaptedFrame.tangent_symm (hF : AdaptedFrame ω M b) {B : Matrix κ κ R}
    (hY : ∀ a, (M - 1) (b (Sum.inr (Sum.inl a))) = ∑ a', B a a' • b (Sum.inl a')) : B.IsSymm := by
  refine LawK.tangent_symm hF.alt hF.symp (X := fun a => b (Sum.inl a))
    (Y := fun a => b (Sum.inr (Sum.inl a))) hF.isotropic hF.dual ?_
  intro a
  have h2 : M (b (Sum.inr (Sum.inl a))) - b (Sum.inr (Sum.inl a))
      = ∑ a', B a a' • b (Sum.inl a') := by simpa using hY a
  rw [← h2]; abel

/-! ### The link between the two bricks: `det β = 𝓗 · det (ω on w)` -/

/-- The Gram matrix of `β(u, v) = ω((M - 1) u, v)` on the frame `([Y_a], [w_i])` of `W / S`. -/
noncomputable def betaGram (ω : LinearMap.BilinForm R W) (b : Module.Basis (κ ⊕ κ ⊕ ι) R W)
    (M : W →ₗ[R] W) : Matrix (κ ⊕ ι) (κ ⊕ ι) R :=
  fun i j => ω ((M - 1) (b (Sum.inr i))) (b (Sum.inr j))

/-- The Gram matrix of `ω` on the `w_i` (the symplectic form of `C / S`). -/
noncomputable def omegaW (ω : LinearMap.BilinForm R W) (b : Module.Basis (κ ⊕ κ ⊕ ι) R W) :
    Matrix ι ι R :=
  fun i j => ω (b (Sum.inr (Sum.inr i))) (b (Sum.inr (Sum.inr j)))

/-- The mixed Gram matrix `ω(w_i, Y_a)`. -/
noncomputable def omegaWY (ω : LinearMap.BilinForm R W) (b : Module.Basis (κ ⊕ κ ⊕ ι) R W) :
    Matrix ι κ R :=
  Matrix.of fun i a => ω (b (Sum.inr (Sum.inr i))) (b (Sum.inr (Sum.inl a)))

/-- `β = Nᵀ · G` with `G = [[1, 0], [ω(w, Y), ω(w, w)]]`: the form `β` of CRAFTSMAN T021 §1.3 on
`W / S` is the matrix `N` of Law K paired by `ω`. -/
theorem AdaptedFrame.betaGram_eq (hF : AdaptedFrame ω M b) :
    betaGram ω b M = (hillMatrix b M)ᵀ *
      fromBlocks 1 0 (omegaWY ω b) (omegaW ω b) := by
  ext i j
  have hrow : ∀ a, b.repr ((M - 1) (b (Sum.inr i))) (Sum.inr (Sum.inl a)) = 0 := by
    intro a
    have := hF.toMatrix_Y_row a (Sum.inr i)
    rwa [LinearMap.toMatrix_apply] at this
  have hexp : ω ((M - 1) (b (Sum.inr i))) (b (Sum.inr j))
      = ∑ k, b.repr ((M - 1) (b (Sum.inr i))) k * ω (b k) (b (Sum.inr j)) := by
    conv_lhs => rw [← b.sum_repr ((M - 1) (b (Sum.inr i)))]
    simp only [map_sum, map_smul, LinearMap.sum_apply, LinearMap.smul_apply, smul_eq_mul]
  have hN1 : ∀ a, (hillMatrix b M)ᵀ i (Sum.inl a)
      = b.repr ((M - 1) (b (Sum.inr i))) (Sum.inl a) := by
    intro a
    rw [Matrix.transpose_apply, hillMatrix, Matrix.submatrix_apply, LinearMap.toMatrix_apply]
    rfl
  have hN2 : ∀ x, (hillMatrix b M)ᵀ i (Sum.inr x)
      = b.repr ((M - 1) (b (Sum.inr i))) (Sum.inr (Sum.inr x)) := by
    intro x
    rw [Matrix.transpose_apply, hillMatrix, Matrix.submatrix_apply, LinearMap.toMatrix_apply]
    rfl
  rw [betaGram, hexp, Fintype.sum_sum_type, Fintype.sum_sum_type, Matrix.mul_apply,
    Fintype.sum_sum_type]
  simp only [hrow, zero_mul, Finset.sum_const_zero, zero_add, hN1, hN2]
  generalize b.repr ((M - 1) (b (Sum.inr i))) = c
  rcases j with a' | j'
  · simp only [fromBlocks_apply₁₁, fromBlocks_apply₂₁, Matrix.one_apply, mul_ite, mul_one, mul_zero,
      Finset.sum_ite_eq', Finset.mem_univ, ite_true, hF.dual, omegaWY, Matrix.of_apply]
  · simp only [fromBlocks_apply₁₂, fromBlocks_apply₂₂, Matrix.zero_apply, mul_zero,
      Finset.sum_const_zero, zero_add, omegaW, hF.orth]

/-- **`det β = 𝓗 · det (ω|_w)`.**  Over `ℝ`, where the Gram determinant of a non-degenerate alternating
form is positive, the sign of `𝓗` is the sign of `det β` on `W / S`, which does not depend on the frame. -/
theorem AdaptedFrame.det_betaGram (hF : AdaptedFrame ω M b) :
    (betaGram ω b M).det = (hillMatrix b M).det * (omegaW ω b).det := by
  rw [hF.betaGram_eq, det_mul, det_transpose, det_fromBlocks_zero₁₂, det_one, one_mul]

end Frame

/-! ### `𝓗` is an invariant of `(ω, M̂, X)` -/

section Indep

variable {R : Type*} [CommRing R] {W : Type*} [AddCommGroup W] [Module R W]
variable {κ ι : Type*} [Fintype κ] [DecidableEq κ] [Fintype ι] [DecidableEq ι]
variable {ω : LinearMap.BilinForm R W} {M : W →ₗ[R] W} {b b' : Module.Basis (κ ⊕ κ ⊕ ι) R W}

omit [Fintype κ] [Fintype ι] in
/-- Two adapted frames with the same `X`: the `X`-columns of the change of basis are trivial. -/
theorem toMatrix_frame_X_col (hX : ∀ a, b' (Sum.inl a) = b (Sum.inl a)) (i : κ ⊕ κ ⊕ ι) (a : κ) :
    b.toMatrix b' i (Sum.inl a) = if i = Sum.inl a then 1 else 0 := by
  rw [Module.Basis.toMatrix_apply, hX, Module.Basis.repr_self, Finsupp.single_apply]
  simp [eq_comm]

/-- Two adapted frames with the same `X`: the `Y`-rows of the change of basis are trivial. -/
theorem AdaptedFrame.toMatrix_frame_Y_row (hF : AdaptedFrame ω M b) (hF' : AdaptedFrame ω M b')
    (hX : ∀ a, b' (Sum.inl a) = b (Sum.inl a)) (a : κ) (j : κ ⊕ κ ⊕ ι) :
    b.toMatrix b' (Sum.inr (Sum.inl a)) j = if j = Sum.inr (Sum.inl a) then 1 else 0 := by
  rw [Module.Basis.toMatrix_apply, hF.repr_Y, ← hX]
  rcases j with a' | a' | i
  · simp [hF'.isotropic]
  · simp [hF'.dual, eq_comm]
  · simp [hF'.orth]

/-- **`𝓗` does not depend on the frame** (SKEPTIC T020 §2, remark 2).  Two adapted frames of the same
`(ω, M)` with the same fixed vectors `X_a` give the same `det N`: the duals `Y_a` are determined modulo
`C` by `ω(X_a, Y_b) = δ_ab`, and a change of the `w_i` acts on the source `W / S` and on the target `C`
with the same determinant. -/
theorem AdaptedFrame.det_hillMatrix_indep (hF : AdaptedFrame ω M b) (hF' : AdaptedFrame ω M b')
    (hX : ∀ a, b' (Sum.inl a) = b (Sum.inl a)) :
    (hillMatrix b' M).det = (hillMatrix b M).det := by
  have hX' : ∀ a, b (Sum.inl a) = b' (Sum.inl a) := fun a => (hX a).symm
  set P := b.toMatrix b' with hP
  set P' := b'.toMatrix b with hP'
  have hPP : P' * P = 1 := Module.Basis.toMatrix_mul_toMatrix_flip b' b
  have hconj : LinearMap.toMatrix b' b' (M - 1) = P' * LinearMap.toMatrix b b (M - 1) * P :=
    (basis_toMatrix_mul_linearMap_toMatrix_mul_basis_toMatrix b' b b' b (M - 1)).symm
  -- the three sub-blocks
  have key : hillMatrix b' M
      = P'.submatrix (Sum.elim Sum.inl (Sum.inr ∘ Sum.inr)) (Sum.elim Sum.inl (Sum.inr ∘ Sum.inr))
        * hillMatrix b M * P.submatrix Sum.inr Sum.inr := by
    ext i j
    simp only [hillMatrix, hconj, submatrix_apply, Matrix.mul_apply, Fintype.sum_sum_type,
      hF.toMatrix_X_col, hF.toMatrix_Y_row, mul_zero, zero_mul, Finset.sum_const_zero, zero_add,
      add_zero, Sum.elim_inl, Sum.elim_inr, Function.comp_apply]
  have hl : P'.submatrix (Sum.elim Sum.inl (Sum.inr ∘ Sum.inr)) (Sum.elim Sum.inl (Sum.inr ∘ Sum.inr))
      = fromBlocks 1 (P'.submatrix Sum.inl (Sum.inr ∘ Sum.inr)) 0
          (P'.submatrix (Sum.inr ∘ Sum.inr) (Sum.inr ∘ Sum.inr)) := by
    ext i j
    rcases i with a | i <;> rcases j with a' | j <;>
      simp [hP', toMatrix_frame_X_col hX', Matrix.one_apply]
  have hr : P.submatrix Sum.inr Sum.inr
      = fromBlocks 1 0 (P.submatrix (Sum.inr ∘ Sum.inr) (Sum.inr ∘ Sum.inl))
          (P.submatrix (Sum.inr ∘ Sum.inr) (Sum.inr ∘ Sum.inr)) := by
    ext i j
    rcases i with a | i <;> rcases j with a' | j <;>
      simp [hP, hF.toMatrix_frame_Y_row hF' hX, Matrix.one_apply, eq_comm]
  have hww : P'.submatrix (Sum.inr ∘ Sum.inr) (Sum.inr ∘ Sum.inr)
      * P.submatrix (Sum.inr ∘ Sum.inr) (Sum.inr ∘ Sum.inr) = (1 : Matrix ι ι R) := by
    ext i j
    have h := congrFun (congrFun hPP (Sum.inr (Sum.inr i))) (Sum.inr (Sum.inr j))
    rw [Matrix.mul_apply, Fintype.sum_sum_type, Fintype.sum_sum_type] at h
    simp only [hP', hP, toMatrix_frame_X_col hX', hF.toMatrix_frame_Y_row hF' hX] at h
    simpa [Matrix.mul_apply, Matrix.one_apply] using h
  have hdet : (P'.submatrix (Sum.inr ∘ Sum.inr) (Sum.inr ∘ Sum.inr)).det
      * (P.submatrix (Sum.inr ∘ Sum.inr) (Sum.inr ∘ Sum.inr)).det = 1 := by
    rw [← det_mul, hww, det_one]
  rw [key, det_mul, det_mul, hl, hr, det_fromBlocks_zero₂₁, det_fromBlocks_zero₁₂, det_one, one_mul,
    one_mul]
  linear_combination (hillMatrix b M).det * hdet

end Indep

/-! ## Part 3: Law K (i) -/

section LawK

open Real Filter Topology

variable {W : Type*} [AddCommGroup W] [Module ℝ W] {ι : Type*} [Fintype ι] [DecidableEq ι]
  {ω : LinearMap.BilinForm ℝ W} {M : W →ₗ[ℝ] W} {b : Module.Basis (Fin 2 ⊕ Fin 2 ⊕ ι) ℝ W}
  {τE τL ϑE ϑL : ℝ}

/-- The period–angle block `B` of the family tangents `Y_E = ∂z/∂E`, `Y_L = ∂z/∂L`:
`(M̂ - 1) Y_a = -∂_a τ · X_H + ∂_a ϑ · X_J`. -/
def periodAngleBlock (τE τL ϑE ϑL : ℝ) : Matrix (Fin 2) (Fin 2) ℝ := !![-τE, ϑE; -τL, ϑL]

theorem tangent_two
    (hYE : (M - 1) (b (Sum.inr (Sum.inl 0))) = (-τE) • b (Sum.inl 0) + ϑE • b (Sum.inl 1))
    (hYL : (M - 1) (b (Sum.inr (Sum.inl 1))) = (-τL) • b (Sum.inl 0) + ϑL • b (Sum.inl 1)) :
    ∀ a, (M - 1) (b (Sum.inr (Sum.inl a)))
      = ∑ a', periodAngleBlock τE τL ϑE ϑL a a' • b (Sum.inl a') := by
  intro a
  fin_cases a
  · simpa [periodAngleBlock, Fin.sum_univ_two] using hYE
  · simpa [periodAngleBlock, Fin.sum_univ_two] using hYL

/-- **Hénon's relation `∂ϑ/∂E = -∂τ/∂L` from the symplecticity of the monodromy.** -/
theorem henon_relation (hF : AdaptedFrame ω M b)
    (hYE : (M - 1) (b (Sum.inr (Sum.inl 0))) = (-τE) • b (Sum.inl 0) + ϑE • b (Sum.inl 1))
    (hYL : (M - 1) (b (Sum.inr (Sum.inl 1))) = (-τL) • b (Sum.inl 0) + ϑL • b (Sum.inl 1)) :
    ϑE = -τL := by
  have h := hF.tangent_symm (tangent_two hYE hYL)
  have h01 := congrFun (congrFun h 1) 0
  simpa [periodAngleBlock] using h01

/-- `𝓗 = -(∂τ/∂E · ∂ϑ/∂L - ∂τ/∂L · ∂ϑ/∂E) · det (P_red - 1)`. -/
theorem det_hillMatrix_periodAngle
    (hYE : (M - 1) (b (Sum.inr (Sum.inl 0))) = (-τE) • b (Sum.inl 0) + ϑE • b (Sum.inl 1))
    (hYL : (M - 1) (b (Sum.inr (Sum.inl 1))) = (-τL) • b (Sum.inl 0) + ϑL • b (Sum.inl 1)) :
    (hillMatrix b M).det = -(τE * ϑL - τL * ϑE) * (redMap b M - 1).det := by
  rw [det_hillMatrix_of_tangent (tangent_two hYE hYL), periodAngleBlock, det_fin_two_of]
  ring

/-- **The first law from the symplecticity of the monodromy** (third proof; INTUITIONIST T015 §3.2).
On a scaling family `τ(E, L) = T*(L√(-E)) / (-E)^{3/2}`, `ϑ(E, L) = θ(L√(-E))`, Hénon's relation
`∂ϑ/∂E = -∂τ/∂L` is the first law `dT*/dℓ = (1/2) ℓ dθ/dℓ`. -/
theorem first_law_of_henon {Ts θs : ℝ → ℝ} {r L₀ θ1 T1 : ℝ} (hr0 : 0 < r)
    (hθ : HasDerivAt θs θ1 (L₀ * r)) (hTs : HasDerivAt Ts T1 (L₀ * r))
    (hτL : HasDerivAt (fun L => Ts (L * r) / (r * r * r)) τL L₀)
    (hϑE : HasDerivAt (fun E => θs (L₀ * √(-E))) ϑE (-(r * r)))
    (hH : ϑE = -τL) : T1 = 1 / 2 * (L₀ * r) * θ1 := by
  have hs : √(-(-(r * r))) = r := by rw [neg_neg, Real.sqrt_mul_self hr0.le]
  have hr2 : (0 : ℝ) < r * r := mul_pos hr0 hr0
  have hsq : HasDerivAt (fun E : ℝ => √(-E)) (-1 / (2 * r)) (-(r * r)) := by
    have := (hasDerivAt_neg' (-(r * r))).sqrt (by rw [neg_neg]; exact hr2.ne')
    rwa [hs] at this
  have hgE : HasDerivAt (fun E : ℝ => L₀ * √(-E)) (L₀ * (-1 / (2 * r))) (-(r * r)) :=
    hsq.const_mul L₀
  have hgL : HasDerivAt (fun L : ℝ => L * r) r L₀ := by
    simpa using (hasDerivAt_id L₀).mul_const r
  have hpt : L₀ * r = (fun E : ℝ => L₀ * √(-E)) (-(r * r)) := by
    show L₀ * r = L₀ * √(-(-(r * r)))
    rw [hs]
  have c3 : HasDerivAt (fun E : ℝ => θs (L₀ * √(-E))) (θ1 * (L₀ * (-1 / (2 * r)))) (-(r * r)) :=
    hθ.comp_of_eq (-(r * r)) hgE hpt
  have c2 : HasDerivAt (fun L : ℝ => Ts (L * r) / (r * r * r)) (T1 * r / (r * r * r)) L₀ :=
    (hTs.comp L₀ hgL).div_const _
  have e1 : ϑE = θ1 * (L₀ * (-1 / (2 * r))) := hϑE.unique c3
  have e2 : τL = T1 * r / (r * r * r) := hτL.unique c2
  rw [e1, e2] at hH
  have hr : r ≠ 0 := hr0.ne'
  field_simp at hH
  linarith

/-- **Law K (i), determinant form** (INTUITIONIST T015 §3.1–3.2; audited by SKEPTIC T020 §2).
Hypotheses:
* `hF`: `(X_H, X_J ; Y_E, Y_L ; w_i)` is an adapted frame for the monodromy `M̂ = dR_{-θ} dΦ_τ`
  (`ω` alternating, `M̂` symplectic, `M̂ X = X`, `ω(X_a, X_b) = 0`, `ω(X_a, Y_b) = δ_ab`, `w_i ∈ C`);
* `hYE`, `hYL`: `Y_E`, `Y_L` are the tangents of the two-parameter family `z(E, L)`:
  `(M̂ - 1) ∂_a z = -∂_a τ X_H + ∂_a ϑ X_J` (see `family_tangent`);
* the family is a scaling family: `τ(E, L) = T*(L√(-E)) / (-E)^{3/2}`, `ϑ(E, L) = θ(L√(-E))`, with `T*`, `θ`
  differentiable at `ℓ₀ = L₀ r`, `E₀ = -r²`, and `τE, τL, ϑE, ϑL` the partial derivatives at `(E₀, L₀)`.
Conclusions: the first law `dT*/dℓ = (1/2) ℓ₀ dθ/dℓ` (not assumed), and
`𝓗 = det N = -(3 T* / (2 E₀²)) · (dθ/dL*) · det (P_red - 1)`, where `E₀² = r⁴`. -/
theorem lawK_det (hF : AdaptedFrame ω M b)
    (hYE : (M - 1) (b (Sum.inr (Sum.inl 0))) = (-τE) • b (Sum.inl 0) + ϑE • b (Sum.inl 1))
    (hYL : (M - 1) (b (Sum.inr (Sum.inl 1))) = (-τL) • b (Sum.inl 0) + ϑL • b (Sum.inl 1))
    {Ts θs : ℝ → ℝ} {r L₀ θ1 T1 : ℝ} (hr0 : 0 < r)
    (hθ : HasDerivAt θs θ1 (L₀ * r)) (hTs : HasDerivAt Ts T1 (L₀ * r))
    (hτE : HasDerivAt (fun E => Ts (L₀ * √(-E)) / ((-E) * √(-E))) τE (-(r * r)))
    (hτL : HasDerivAt (fun L => Ts (L * r) / (r * r * r)) τL L₀)
    (hϑE : HasDerivAt (fun E => θs (L₀ * √(-E))) ϑE (-(r * r)))
    (hϑL : HasDerivAt (fun L => θs (L * r)) ϑL L₀) :
    T1 = 1 / 2 * (L₀ * r) * θ1 ∧
    (hillMatrix b M).det
      = -(3 * Ts (L₀ * r) / (2 * r ^ 4)) * θ1 * (redMap b M - 1).det := by
  have hfl := first_law_of_henon hr0 hθ hTs hτL hϑE (henon_relation hF hYE hYL)
  refine ⟨hfl, ?_⟩
  obtain ⟨d1, d2, d3, d4, hjac⟩ := FirstLaw.henon_jacobian hr0 hθ (hfl ▸ hTs)
  rw [det_hillMatrix_periodAngle hYE hYL, hτE.unique d1, hτL.unique d2, hϑE.unique d3,
    hϑL.unique d4, hjac]
  ring

/-- **Law K (i)** in the form of T015:
`det (1 - P_red) = -(2 E₀² / (3 T*)) · 𝓗 · dL*/dθ`,
at a point of the family where `θ` is a regular parameter (`κ = dL*/dθ` is the inverse of
`θ1 = dθ/dL*`), `T* ≠ 0`, and `dim C/S` is even (it is `4N - 8` for `N` bodies in the plane). -/
theorem lawK (hF : AdaptedFrame ω M b)
    (hYE : (M - 1) (b (Sum.inr (Sum.inl 0))) = (-τE) • b (Sum.inl 0) + ϑE • b (Sum.inl 1))
    (hYL : (M - 1) (b (Sum.inr (Sum.inl 1))) = (-τL) • b (Sum.inl 0) + ϑL • b (Sum.inl 1))
    {Ts θs : ℝ → ℝ} {r L₀ θ1 T1 κ : ℝ} (hr0 : 0 < r)
    (hθ : HasDerivAt θs θ1 (L₀ * r)) (hTs : HasDerivAt Ts T1 (L₀ * r))
    (hτE : HasDerivAt (fun E => Ts (L₀ * √(-E)) / ((-E) * √(-E))) τE (-(r * r)))
    (hτL : HasDerivAt (fun L => Ts (L * r) / (r * r * r)) τL L₀)
    (hϑE : HasDerivAt (fun E => θs (L₀ * √(-E))) ϑE (-(r * r)))
    (hϑL : HasDerivAt (fun L => θs (L * r)) ϑL L₀)
    (hκ : κ * θ1 = 1) (hT : Ts (L₀ * r) ≠ 0) (hι : Even (Fintype.card ι)) :
    (1 - redMap b M).det
      = -(2 * (-(r * r)) ^ 2 / (3 * Ts (L₀ * r))) * (hillMatrix b M).det * κ := by
  obtain ⟨-, h⟩ := lawK_det hF hYE hYL hr0 hθ hTs hτE hτL hϑE hϑL
  have hneg : (1 - redMap b M).det = (redMap b M - 1).det := by
    rw [← neg_sub, det_neg, hι.neg_one_pow, one_mul]
  have hr : r ≠ 0 := hr0.ne'
  have e : ∀ T D : ℝ, T ≠ 0 → -(2 * (-(r * r)) ^ 2 / (3 * T))
      * (-(3 * T / (2 * r ^ 4)) * θ1 * D) * κ = D * (κ * θ1) := by
    intro T D hT0
    field_simp
  rw [hneg, h, e _ _ hT, hκ, mul_one]

/-- (K1), algebraic half: where `dθ/dL* ≠ 0` and `T* ≠ 0`, the reduced map has the multiplier `+1`
exactly when `𝓗 = 0`. -/
theorem multiplier_one_iff (hF : AdaptedFrame ω M b)
    (hYE : (M - 1) (b (Sum.inr (Sum.inl 0))) = (-τE) • b (Sum.inl 0) + ϑE • b (Sum.inl 1))
    (hYL : (M - 1) (b (Sum.inr (Sum.inl 1))) = (-τL) • b (Sum.inl 0) + ϑL • b (Sum.inl 1))
    {Ts θs : ℝ → ℝ} {r L₀ θ1 T1 : ℝ} (hr0 : 0 < r)
    (hθ : HasDerivAt θs θ1 (L₀ * r)) (hTs : HasDerivAt Ts T1 (L₀ * r))
    (hτE : HasDerivAt (fun E => Ts (L₀ * √(-E)) / ((-E) * √(-E))) τE (-(r * r)))
    (hτL : HasDerivAt (fun L => Ts (L * r) / (r * r * r)) τL L₀)
    (hϑE : HasDerivAt (fun E => θs (L₀ * √(-E))) ϑE (-(r * r)))
    (hϑL : HasDerivAt (fun L => θs (L * r)) ϑL L₀)
    (hθ1 : θ1 ≠ 0) (hT : Ts (L₀ * r) ≠ 0) :
    (redMap b M - 1).det = 0 ↔ (hillMatrix b M).det = 0 := by
  obtain ⟨-, h⟩ := lawK_det hF hYE hYL hr0 hθ hTs hτE hτL hϑE hϑL
  rw [h]
  have hr : r ≠ 0 := hr0.ne'
  have hc : -(3 * Ts (L₀ * r) / (2 * r ^ 4)) * θ1 ≠ 0 := by
    refine mul_ne_zero (neg_ne_zero.2 (div_ne_zero (by positivity) (by positivity))) hθ1
  constructor
  · intro h0; rw [h0, mul_zero]
  · intro h0; exact (mul_eq_zero.1 h0).resolve_left hc

/-! ### Law K (i) without a two-parameter family: the scaling vector

The energy direction is always split off, exactly, by the scaling symmetry.  Let `Z` be the scaling
tangent at the orbit: `(M̂ - 1) Z = c X_H` (`c = -3τ` for Newton, by `family_tangent` on the scaling curve,
where `τ ↦ λ³ τ` and `θ` is constant), `ω(X_H, Z) = dH(Z) = e` (`= -2E`), `ω(X_J, Z) = dJ(Z) = L`.  Then
`Y_E = e⁻¹ (Z - L Y_L)` is dual to `X_H`, and only the **isoenergetic** family tangent `Y_L` is needed. -/

/-- In an adapted frame whose `Y_E` is the normalised scaling tangent `e⁻¹ (Z - L Y_L)`, the constants
are forced: `e = ω(X_H, Z)` and `L = ω(X_J, Z)`. -/
theorem scaling_pairings (hF : AdaptedFrame ω M b) {Z : W} {e L : ℝ} (he : e ≠ 0)
    (hY0 : b (Sum.inr (Sum.inl 0)) = e⁻¹ • (Z - L • b (Sum.inr (Sum.inl 1)))) :
    ω (b (Sum.inl 0)) Z = e ∧ ω (b (Sum.inl 1)) Z = L := by
  have hZ : Z = e • b (Sum.inr (Sum.inl 0)) + L • b (Sum.inr (Sum.inl 1)) := by
    rw [hY0, smul_smul, mul_inv_cancel₀ he, one_smul]; abel
  constructor
  · rw [hZ, map_add, map_smul, map_smul, hF.dual, hF.dual]; simp
  · rw [hZ, map_add, map_smul, map_smul, hF.dual, hF.dual]; simp

/-- **Law K (i), scaling form (no two-parameter family, no calculus).**  Hypotheses: an adapted frame
`(X_H, X_J ; Y_E, Y_L ; w_i)`; a vector `Z` with `(M̂ - 1) Z = c X_H`; `Y_E = e⁻¹ (Z - L Y_L)`; and `Y_L`
tangent to the isoenergetic family, `(M̂ - 1) Y_L = -τ_L X_H + ϑ_L X_J`.  Conclusions:
* the isoenergetic first law `e τ_L = L ϑ_L` (for Newton `e = -2E`: `2E ∂τ/∂L + L ∂θ/∂L = 0` at fixed `E`),
  from the symplecticity of `M̂` alone;
* `𝓗 = (c / e) · ϑ_L · det (P_red - 1)` (for Newton `c / e = 3τ / (2E)`). -/
theorem lawK_scaling (hF : AdaptedFrame ω M b) {Z : W} {c e L : ℝ} (he : e ≠ 0)
    (hZ : (M - 1) Z = c • b (Sum.inl 0))
    (hY0 : b (Sum.inr (Sum.inl 0)) = e⁻¹ • (Z - L • b (Sum.inr (Sum.inl 1))))
    (hYL : (M - 1) (b (Sum.inr (Sum.inl 1))) = (-τL) • b (Sum.inl 0) + ϑL • b (Sum.inl 1)) :
    e * τL = L * ϑL ∧ (hillMatrix b M).det = c / e * ϑL * (redMap b M - 1).det := by
  have hYE : (M - 1) (b (Sum.inr (Sum.inl 0)))
      = (-(-(e⁻¹ * (c + L * τL)))) • b (Sum.inl 0) + (-(e⁻¹ * L * ϑL)) • b (Sum.inl 1) := by
    rw [hY0, map_smul, map_sub, map_smul, hZ, hYL]
    module
  have hH := henon_relation hF hYE hYL
  have h1 : e * τL = L * ϑL := by
    have : e⁻¹ * L * ϑL = τL := by linarith
    rw [← this]; field_simp
  refine ⟨h1, ?_⟩
  rw [det_hillMatrix_periodAngle hYE hYL]
  field_simp
  ring

/-- **Law K (i), isoenergetic form for Newton** (`c = -3τ`, `e = -2E`):
`det (1 - P_red) = (2E / (3τ)) · 𝓗 · (∂L/∂θ)_E`, where `κE = (∂L/∂θ)_E` is the inverse of the isoenergetic
twist `ϑ_L = (∂θ/∂L)_E`.  Since `τ = T* |E|^{-3/2}` and `(∂L/∂θ)_E = |E|^{-1/2} dL*/dθ`, this is
`-(2E² / (3T*)) · 𝓗 · dL*/dθ`: the statement of `lawK`, with the scaling family replaced by one vector. -/
theorem lawK_isoenergetic (hF : AdaptedFrame ω M b) {Z : W} {τ E L κE : ℝ} (hE : E ≠ 0) (hτ : τ ≠ 0)
    (hZ : (M - 1) Z = (-(3 * τ)) • b (Sum.inl 0))
    (hY0 : b (Sum.inr (Sum.inl 0)) = (-(2 * E))⁻¹ • (Z - L • b (Sum.inr (Sum.inl 1))))
    (hYL : (M - 1) (b (Sum.inr (Sum.inl 1))) = (-τL) • b (Sum.inl 0) + ϑL • b (Sum.inl 1))
    (hκ : κE * ϑL = 1) (hι : Even (Fintype.card ι)) :
    (1 - redMap b M).det = 2 * E / (3 * τ) * (hillMatrix b M).det * κE := by
  obtain ⟨-, h⟩ := lawK_scaling hF (neg_ne_zero.2 (mul_ne_zero two_ne_zero hE)) hZ hY0 hYL
  have hneg : (1 - redMap b M).det = (redMap b M - 1).det := by
    rw [← neg_sub, det_neg, hι.neg_one_pow, one_mul]
  have e : ∀ D : ℝ, 2 * E / (3 * τ) * (-(3 * τ) / -(2 * E) * ϑL * D) * κE = D * (κE * ϑL) := by
    intro D
    field_simp
  rw [hneg, h, e, hκ, mul_one]

/-- **The scaling vector of a scaling family.**  Under the hypotheses of `lawK_det` (family tangents of a
scaling family obeying the first law), `Z = -2E₀ Y_E + L₀ Y_L` satisfies `(M̂ - 1) Z = -3τ X_H`, with
`τ = T* / r³`: the hypotheses of `lawK` imply those of `lawK_scaling` (with `e = -2E₀ = 2r²`, `c = -3τ`),
and the two forms of Law K (i) agree. -/
theorem scaling_vector_of_family
    (hYE : (M - 1) (b (Sum.inr (Sum.inl 0))) = (-τE) • b (Sum.inl 0) + ϑE • b (Sum.inl 1))
    (hYL : (M - 1) (b (Sum.inr (Sum.inl 1))) = (-τL) • b (Sum.inl 0) + ϑL • b (Sum.inl 1))
    {Ts θs : ℝ → ℝ} {r L₀ θ1 : ℝ} (hr0 : 0 < r)
    (hθ : HasDerivAt θs θ1 (L₀ * r)) (hTs : HasDerivAt Ts (1 / 2 * (L₀ * r) * θ1) (L₀ * r))
    (hτE : HasDerivAt (fun E => Ts (L₀ * √(-E)) / ((-E) * √(-E))) τE (-(r * r)))
    (hτL : HasDerivAt (fun L => Ts (L * r) / (r * r * r)) τL L₀)
    (hϑE : HasDerivAt (fun E => θs (L₀ * √(-E))) ϑE (-(r * r)))
    (hϑL : HasDerivAt (fun L => θs (L * r)) ϑL L₀) :
    (M - 1) ((2 * (r * r)) • b (Sum.inr (Sum.inl 0)) + L₀ • b (Sum.inr (Sum.inl 1)))
      = (-(3 * (Ts (L₀ * r) / (r * r * r)))) • b (Sum.inl 0) := by
  obtain ⟨d1, d2, d3, d4, -⟩ := FirstLaw.henon_jacobian hr0 hθ hTs
  have hr : r ≠ 0 := hr0.ne'
  have c0 : 2 * (r * r) * (-τE) + L₀ * (-τL) = -(3 * (Ts (L₀ * r) / (r * r * r))) := by
    rw [hτE.unique d1, hτL.unique d2]
    field_simp
    ring
  have c1 : 2 * (r * r) * ϑE + L₀ * ϑL = 0 := by
    rw [hϑE.unique d3, hϑL.unique d4]
    field_simp
    ring
  rw [map_add, map_smul, map_smul, hYE, hYL, ← c0]
  have : (2 * (r * r)) • ((-τE) • b (Sum.inl 0) + ϑE • b (Sum.inl 1))
      + L₀ • ((-τL) • b (Sum.inl 0) + ϑL • b (Sum.inl 1))
      = (2 * (r * r) * (-τE) + L₀ * (-τL)) • b (Sum.inl 0)
        + (2 * (r * r) * ϑE + L₀ * ϑL) • b (Sum.inl 1) := by module
  rw [this, c1, zero_smul, add_zero]

end LawK

/-! ## Part 4: where the hypotheses `hYE`, `hYL` and the duality come from (chain rule) -/

section Family

open Filter Topology

variable {W : Type*} [NormedAddCommGroup W] [NormedSpace ℝ W]

/-- **The family tangent equation.**  Let `G (z, τ, θ) = R_{-θ} Φ_τ z` and let `s ↦ (z s, τ s, θ s)`
be a differentiable curve of relative periodic points, `G (z s, τ s, θ s) = z s`.  If the derivative of
`G` at the base point is `(v, a, c) ↦ M̂ v + a X_H - c X_J` (the monodromy, the Hamiltonian vector field
and the rotation field), then `(M̂ - 1) z' = -τ' X_H + θ' X_J`. -/
theorem family_tangent {G : W × ℝ × ℝ → W} {G' : W × ℝ × ℝ →L[ℝ] W} {z : ℝ → W} {τ θ : ℝ → ℝ}
    {s₀ : ℝ} {z' : W} {τ' θ' : ℝ} {Mh : W →ₗ[ℝ] W} {XH XJ : W}
    (hG : HasFDerivAt G G' (z s₀, τ s₀, θ s₀))
    (hG' : ∀ v a c, G' (v, a, c) = Mh v + a • XH - c • XJ)
    (hz : HasDerivAt z z' s₀) (hτ : HasDerivAt τ τ' s₀) (hθ : HasDerivAt θ θ' s₀)
    (hfix : ∀ᶠ s in 𝓝 s₀, G (z s, τ s, θ s) = z s) :
    (Mh - 1) z' = (-τ') • XH + θ' • XJ := by
  have h1 : HasDerivAt (fun s => G (z s, τ s, θ s)) (G' (z', τ', θ')) s₀ :=
    hG.comp_hasDerivAt s₀ (hz.prodMk (hτ.prodMk hθ))
  have h2 : HasDerivAt (fun s => G (z s, τ s, θ s)) z' s₀ := hz.congr_of_eventuallyEq hfix
  have h3 := h1.unique h2
  rw [hG'] at h3
  have h4 : (Mh - 1) z' = Mh z' - z' := rfl
  rw [h4, neg_smul]
  calc Mh z' - z' = Mh z' - (Mh z' + τ' • XH - θ' • XJ) := by rw [h3]
    _ = -(τ' • XH) + θ' • XJ := by abel

/-- **Normalisation of the tangents by the integrals.**  If `H` has differential `dH` at `z s₀` and
`H (z s) = c s` along the curve, then `dH z' = c'`.  With `dH = ω(X_H, ·)` and the family parametrised by
`(E, L)` this gives `ω(X_H, ∂_E z) = 1`, `ω(X_H, ∂_L z) = 0`, and likewise for `J`. -/
theorem integral_tangent {H : W → ℝ} {dH : W →L[ℝ] ℝ} {z : ℝ → W} {c : ℝ → ℝ} {s₀ : ℝ} {z' : W}
    {c' : ℝ} (hH : HasFDerivAt H dH (z s₀)) (hz : HasDerivAt z z' s₀) (hc : HasDerivAt c c' s₀)
    (h : ∀ᶠ s in 𝓝 s₀, H (z s) = c s) : dH z' = c' :=
  (hH.comp_hasDerivAt s₀ hz).unique (hc.congr_of_eventuallyEq h)

end Family

/-! ## Part 5: a witness (the hypotheses of Lemma A are consistent)

The shear `M (x, y) = (x + Bᵀ y, y)` on `R^κ × R^κ` with the standard symplectic form, `B` symmetric:
the linear model of a family of relative periodic orbits whose reduced space `C / S` is a point
(the planar two-body problem, `ι = ∅`).  Here `𝓗 = det B`. -/

section Witness

open Real

variable {κ : Type*} [Fintype κ] [DecidableEq κ]

/-- The standard basis of `ℝ^(κ ⊕ κ)`, indexed as an adapted frame with `ι = Empty`. -/
noncomputable def shearBasis (κ : Type*) [Fintype κ] [DecidableEq κ] :
    Module.Basis (κ ⊕ κ ⊕ Empty) ℝ (κ ⊕ κ → ℝ) :=
  (Pi.basisFun ℝ (κ ⊕ κ)).reindex
    ((Equiv.sumEmpty (κ ⊕ κ) Empty).symm.trans (Equiv.sumAssoc κ κ Empty))

theorem shearBasis_X (a : κ) : shearBasis κ (Sum.inl a) = Pi.single (Sum.inl a) 1 := by
  simp [shearBasis]

theorem shearBasis_Y (a : κ) : shearBasis κ (Sum.inr (Sum.inl a)) = Pi.single (Sum.inr a) 1 := by
  simp [shearBasis]

/-- The shear with corner block `B`. -/
noncomputable def shear (B : Matrix κ κ ℝ) : (κ ⊕ κ → ℝ) →ₗ[ℝ] (κ ⊕ κ → ℝ) :=
  Matrix.toLin' (fromBlocks 1 Bᵀ 0 1)

theorem shear_tangent (B : Matrix κ κ ℝ) (a : κ) :
    (shear B - 1) (shearBasis κ (Sum.inr (Sum.inl a)))
      = ∑ a', B a a' • shearBasis κ (Sum.inl a') := by
  ext i
  rcases i with i | i
  · simp [shear, shearBasis_X, shearBasis_Y, Matrix.mulVec_single, Pi.single_apply]
  · simp [shear, shearBasis_X, shearBasis_Y, Matrix.mulVec_single, Pi.single_apply,
      Matrix.one_apply]

theorem adaptedFrame_shear {B : Matrix κ κ ℝ} (hB : B.IsSymm) :
    AdaptedFrame (Matrix.toBilin' (Jc κ ℝ)) (shear B) (shearBasis κ) where
  alt := by
    intro v
    simp [Matrix.toBilin'_apply', Jc, fromBlocks_mulVec, dotProduct, Fintype.sum_sum_type,
      Matrix.neg_mulVec, mul_comm]
  symp := by
    intro u v
    have key : (fromBlocks 1 Bᵀ 0 1 : Matrix (κ ⊕ κ) (κ ⊕ κ) ℝ)ᵀ * Jc κ ℝ * fromBlocks 1 Bᵀ 0 1
        = Jc κ ℝ := by
      rw [Jc, fromBlocks_transpose, fromBlocks_multiply, fromBlocks_multiply]
      congr 1 <;> simp [hB.eq]
    simp only [shear, Matrix.toBilin'_apply', Matrix.toLin'_apply]
    rw [Matrix.dotProduct_mulVec, Matrix.vecMul_mulVec, ← Matrix.dotProduct_mulVec,
      Matrix.mulVec_mulVec, key]
  fixed := by
    intro a
    rw [shearBasis_X, shear, Matrix.toLin'_apply, Matrix.mulVec_single]
    ext i
    rcases i with i | i <;> simp [Pi.single_apply, Matrix.one_apply]
  isotropic := by
    intro a a'
    simp [shearBasis_X, Matrix.toBilin'_single, Jc]
  dual := by
    intro a a'
    simp [shearBasis_X, shearBasis_Y, Matrix.toBilin'_single, Jc, Matrix.one_apply]
  orth := fun _ i => i.elim

/-- In the witness `𝓗 = det B`: every value of the corner determinant occurs. -/
theorem det_hillMatrix_shear (B : Matrix κ κ ℝ) :
    (hillMatrix (shearBasis κ) (shear B)).det = B.det := by
  rw [det_hillMatrix_of_tangent (shear_tangent B)]
  simp

/-- **The hypotheses of `lawK_det` are jointly satisfiable.**  For every scaling family obeying the first
law (the hypotheses of `FirstLaw.henon_jacobian`), the shear whose corner is the period–angle block is an
adapted frame with tangent family, with `ι = ∅` (the model of the planar two-body rosettes, where `P_red`
is trivial). -/
theorem lawK_hypotheses_consistent {Ts θs : ℝ → ℝ} {r L₀ θ1 : ℝ} (hr0 : 0 < r)
    (hθ : HasDerivAt θs θ1 (L₀ * r))
    (hT : HasDerivAt Ts (1 / 2 * (L₀ * r) * θ1) (L₀ * r)) :
    ∃ τE τL ϑE ϑL : ℝ,
      HasDerivAt (fun E => Ts (L₀ * √(-E)) / ((-E) * √(-E))) τE (-(r * r)) ∧
      HasDerivAt (fun L => Ts (L * r) / (r * r * r)) τL L₀ ∧
      HasDerivAt (fun E => θs (L₀ * √(-E))) ϑE (-(r * r)) ∧
      HasDerivAt (fun L => θs (L * r)) ϑL L₀ ∧
      AdaptedFrame (Matrix.toBilin' (Jc (Fin 2) ℝ)) (shear (periodAngleBlock τE τL ϑE ϑL))
        (shearBasis (Fin 2)) ∧
      (shear (periodAngleBlock τE τL ϑE ϑL) - 1) (shearBasis (Fin 2) (Sum.inr (Sum.inl 0)))
        = (-τE) • shearBasis (Fin 2) (Sum.inl 0) + ϑE • shearBasis (Fin 2) (Sum.inl 1) ∧
      (shear (periodAngleBlock τE τL ϑE ϑL) - 1) (shearBasis (Fin 2) (Sum.inr (Sum.inl 1)))
        = (-τL) • shearBasis (Fin 2) (Sum.inl 0) + ϑL • shearBasis (Fin 2) (Sum.inl 1) := by
  obtain ⟨d1, d2, d3, d4, -⟩ := FirstLaw.henon_jacobian hr0 hθ hT
  refine ⟨_, _, _, _, d1, d2, d3, d4, adaptedFrame_shear ?_, ?_, ?_⟩
  · ext i j
    fin_cases i <;> fin_cases j <;> simp [periodAngleBlock]
  · have h := shear_tangent (periodAngleBlock
      ((3 / 2 * Ts (L₀ * r) - (L₀ * r) ^ 2 * θ1 / 4) / r ^ 5) ((L₀ * r) * θ1 / (2 * r ^ 2))
      (-((L₀ * r) * θ1 / (2 * r ^ 2))) (θ1 * r)) 0
    rw [h, Fin.sum_univ_two]
    simp [periodAngleBlock]
  · have h := shear_tangent (periodAngleBlock
      ((3 / 2 * Ts (L₀ * r) - (L₀ * r) ^ 2 * θ1 / 4) / r ^ 5) ((L₀ * r) * θ1 / (2 * r ^ 2))
      (-((L₀ * r) * θ1 / (2 * r ^ 2))) (θ1 * r)) 1
    rw [h, Fin.sum_univ_two]
    simp [periodAngleBlock]

end Witness

end Ouroboros.ThreeBody.LawK
