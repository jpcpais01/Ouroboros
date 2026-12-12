import Mathlib

/-!
# Bees II, A3 signatures (ARCHITECT, T010).  Statements only; every proof is `sorry`.

Target homes: `lean/Ouroboros/Bees/Lower.lean` (Theorem L; imports `Pedigree.lean`, `Layer.lean`,
`Tilt.lean`).  Section 1 below is a VERBATIM copy of the definitions in `Pedigree.lean`
(CRAFTSMAN) so that this file compiles alone; in `Lower.lean` replace it by
`import Ouroboros.Bees.Pedigree` and `open Ouroboros.Bees.Pedigree`.
Names used from other files: `Tilt.tau`, `Tilt.tau_ge : 1 - φ/2 ≤ φ^k * tau k`,
`Layer.sum_exp_step_le` (SKEPTIC) with `lam = φ`.
-/

open Finset
open scoped goldenRatio

/-! ### 1. Definitions (copy of `Pedigree.lean`) -/
namespace Ouroboros.Bees.Pedigree

abbrev Layer (N M : ℕ) : Type := (Fin N → Fin N × Fin M) × (Fin M → Fin N)
abbrev Gen (N M : ℕ) : Type := Finset (Fin N) × Finset (Fin M)

variable {N M : ℕ}

def step (ω : Layer N M) (S : Gen N M) : Gen N M :=
  (univ.filter (fun i => (ω.1 i).1 ∈ S.1 ∨ (ω.1 i).2 ∈ S.2),
   univ.filter (fun j => ω.2 j ∈ S.1))

abbrev Ped (N M t : ℕ) : Type := Fin t → Layer N M

def desc : (t : ℕ) → Ped N M t → Gen N M → Gen N M
  | 0, _, S => S
  | t + 1, ω, S => desc t (Fin.tail ω) (step (ω 0) S)

def full (N M : ℕ) : Gen N M := (univ, univ)

def anc (a : Fin N ⊕ Fin M) : Gen N M :=
  match a with
  | Sum.inl i => ({i}, ∅)
  | Sum.inr j => (∅, {j})

def HasUA {t : ℕ} (ω : Ped N M t) : Prop := ∃ a : Fin N ⊕ Fin M, desc t ω (anc a) = full N M

instance {t : ℕ} (ω : Ped N M t) : Decidable (HasUA ω) := by unfold HasUA; infer_instance

end Ouroboros.Bees.Pedigree

/-! ### 2. Theorem L: signatures -/
namespace Ouroboros.Bees.Lower
open Ouroboros.Bees.Pedigree

variable {N M : ℕ}

/-- Perron weights (scaled so that both are in `(0,1]`):
`wF = min 1 (rφ)`, `wM = wF / (rφ)`, `r = M/N`.  Then `wF + r wM = φ wF` and `wF / r = φ wM`
(i.e. `N wF + M wM = φ N wF`, `N wF = φ M wM`), the hypotheses of `Layer.sum_exp_step_le` with `lam = φ`. -/
noncomputable def wF (N M : ℕ) : ℝ := min 1 ((M : ℝ) / N * φ)
noncomputable def wM (N M : ℕ) : ℝ := wF N M / ((M : ℝ) / N * φ)

/-- The weighted size `X(S) = wF |S_F| + wM |S_M|`. -/
noncomputable def X (N M : ℕ) (S : Gen N M) : ℝ := wF N M * S.1.card + wM N M * S.2.card

/-- The map `g x = φ (e^x - 1)` (Perron eigenvalue times the Poisson log-pgf increment). -/
noncomputable def g (x : ℝ) : ℝ := φ * (Real.exp x - 1)

theorem perron_F (hN : 0 < N) (hM : 0 < M) :
    (N : ℝ) * wF N M + M * wM N M = φ * (N * wF N M) := by sorry
theorem perron_M (hN : 0 < N) (hM : 0 < M) :
    (N : ℝ) * wF N M = φ * (M * wM N M) := by sorry
theorem wF_pos_le (hN : 0 < N) (hM : 0 < M) : 0 < wF N M ∧ wF N M ≤ 1 := by sorry
theorem wM_pos_le (hN : 0 < N) (hM : 0 < M) : 0 < wM N M ∧ wM N M ≤ 1 := by sorry

/-- `X(full) = φ · min N (φ M)`. -/
theorem X_full (hN : 0 < N) (hM : 0 < M) :
    X N M (full N M) = φ * min (N : ℝ) (φ * M) := by sorry

/-- `X({a}) ≤ 1`. -/
theorem X_anc_le (hN : 0 < N) (hM : 0 < M) (a : Fin N ⊕ Fin M) : X N M (anc a) ≤ 1 := by sorry

/-- (E2) One step.  This is `Layer.sum_exp_step_le` with `lam = φ`, transported along
`Layer.step = Pedigree.step` (they are the same function; `by simp [...]`). -/
theorem step_mgf (hN : 0 < N) (hM : 0 < M) (S : Gen N M) {θ : ℝ} (hθ : 0 ≤ θ) :
    ∑ ω : Layer N M, Real.exp (θ * X N M (step ω S))
      ≤ (Fintype.card (Layer N M) : ℝ) * Real.exp (g θ * X N M S) := by sorry

/-- (iteration; induction on `t` with `S` universally quantified; peel `ω 0`, use `Fin.consEquiv`
or `Fin.cons` bijection `Ped (t+1) ≃ Layer × Ped t`). -/
theorem desc_mgf (hN : 0 < N) (hM : 0 < M) (t : ℕ) (S : Gen N M) {θ : ℝ} (hθ : 0 ≤ θ) :
    ∑ ω : Ped N M t, Real.exp (θ * X N M (desc t ω S))
      ≤ (Fintype.card (Ped N M t) : ℝ) * Real.exp ((g^[t] θ) * X N M S) := by sorry

/-- The backward recursion inverts `g`: `g (τ_{k+1}) = τ_k`, hence `g^[t] (τ_t) = 1`
(`τ = Tilt.tau`, restated here by its defining recursion to keep this file standalone). -/
noncomputable def tau : ℕ → ℝ
  | 0 => 1
  | k + 1 => Real.log (1 + tau k / φ)
theorem g_tau_succ (k : ℕ) : g (tau (k + 1)) = tau k := by sorry
theorem iterate_g_tau (t : ℕ) : g^[t] (tau t) = 1 := by sorry

/-- Chernoff bound for ONE initial set: for every `S`, the number of depth-`t` pedigrees in which `S`
has covered the whole generation is at most `|Ped t| exp(X S - c₀ φ^{-t} · φ min(N, φM))`, `c₀ = 1 - φ/2`. -/
theorem cover_count_le (hN : 0 < N) (hM : 0 < M) (t : ℕ) (S : Gen N M) :
    (((Finset.univ : Finset (Ped N M t)).filter fun ω => desc t ω S = full N M).card : ℝ)
      ≤ (Fintype.card (Ped N M t) : ℝ) *
        Real.exp (X N M S - (1 - φ / 2) * (φ ^ t)⁻¹ * (φ * min (N : ℝ) (φ * M))) := by sorry

/-- **Theorem L** (exact, every `N, M ≥ 1`, every `t`): the number of depth-`t` pedigrees with a
common ancestor of the whole present generation (`HasUA`, equivalently `T_MRCA ≤ t`) is at most
`(N+M) |Ped t| exp(1 - c₀ φ^{-t} φ min(N, φM))`, `c₀ = 1 - φ/2 > 0.19`. -/
theorem theoremL (hN : 0 < N) (hM : 0 < M) (t : ℕ) :
    (((Finset.univ : Finset (Ped N M t)).filter fun ω => HasUA ω).card : ℝ)
      ≤ ((N : ℝ) + M) * (Fintype.card (Ped N M t) : ℝ) *
          Real.exp (1 - (1 - φ / 2) * (φ ^ t)⁻¹ * (φ * min (N : ℝ) (φ * M))) := by sorry

/-- Corollary (quantitative form, the one people will quote).  If
`φ^t ≤ (1 - φ/2) φ min(N, φM) / (2 ln (N+M))` then
`#{ω | HasUA ω} / |Ped t| ≤ e / (N+M)`. -/
theorem theoremL_cor (hN : 0 < N) (hM : 0 < M) (t : ℕ)
    (ht : φ ^ t ≤ (1 - φ / 2) * φ * min (N : ℝ) (φ * M) / (2 * Real.log (N + M))) :
    (((Finset.univ : Finset (Ped N M t)).filter fun ω => HasUA ω).card : ℝ)
        / (Fintype.card (Ped N M t) : ℝ) ≤ Real.exp 1 / (N + M) := by sorry

end Ouroboros.Bees.Lower
