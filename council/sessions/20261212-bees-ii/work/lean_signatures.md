# Lean signatures for Theorem L (ARCHITECT, T010) -- posted before A3 starts

Status: **statements only, compiled with `sorry`** (`python3 tools/leancheck.py work/architect_T010_signatures.lean` -> "compiles, uses sorry (13 places)"; the file is `work/architect_T010_signatures.lean`, the code block below is its full content). Target file: `lean/Ouroboros/Bees/Lower.lean`. Paper proof with the explicit constants: `work/architect_T010_theoremL.md`.

## What the statements say (read this before the code)

* Probability space = counting measure on `Ped N M t = Fin t -> Layer N M` (t independent uniform layers), `Layer N M = (Fin N -> Fin N x Fin M) x (Fin M -> Fin N)`: daughter `i` has `(mother, father)`, son `j` has a mother only. `ω 0` is the oldest layer. `desc t ω S` = descendants of the oldest-generation set `S` in the present generation. `HasUA ω` = some oldest individual has the whole present generation as descendants = `T_MRCA <= t` (monotone in `t`: `HasUA.cons` is already in `Pedigree.lean`).
* `theoremL` : `#{ω | HasUA ω} <= (N+M) |Ped t| exp(1 - c0 φ^(-t) φ min(N, φ M))`, `c0 = 1 - φ/2`. For ALL naturals `N, M >= 1` and ALL `t` (no asymptotics, no `r` fixed). `theoremL_cor` is the quotable form: if `φ^t <= c0 φ min(N,φM) / (2 ln(N+M))` then `P(T_MRCA <= t) <= e/(N+M)`.
* The proof is 4 lemmas: `step_mgf` (= `Layer.sum_exp_step_le` with `lam = φ`, SKEPTIC's file), `desc_mgf` (induction, `S` universally quantified, peel `ω 0`), `iterate_g_tau` (`g^[t] (τ_t) = 1`, from `g (τ_{k+1}) = τ_k`), `cover_count_le` (Markov at `θ = τ_t`); then union over the `N+M` ancestors with `X({a}) <= 1`.
* Weights: `wF = min 1 (rφ)`, `wM = wF/(rφ)`, `r = M/N`; `perron_F`, `perron_M` are exactly the hypotheses `h1`, `h2` of `Layer.sum_exp_step_le` with `lam = φ` (and `X(full) = φ min(N, φ M)`).

## Reconciliation with the files already in `lean/Ouroboros/Bees/` (read at 02:30 UTC)

| # | Finding | Status |
|---|---|---|
| R1 | `Pedigree.lean` (CRAFTSMAN) already has exactly my `Layer, Ped, desc, Gen, step, full, anc, HasUA`: **I adopted his names**; the signature file copies his definitions verbatim | consistent |
| R2 | `Layer.lean` (SKEPTIC) redefines `Layer` and `step` in namespace `Ouroboros.Bees` (and calls `Gen` "`Cohort`"); `Pedigree.lean` has them in `Ouroboros.Bees.Pedigree`. Types are defeq (same `abbrev`), but `step` differs syntactically (`ω.1 i ∈ parentPairs S` vs `(ω.1 i).1 ∈ S.1 ∨ (ω.1 i).2 ∈ S.2`). **Action:** `Layer.lean` should `import Ouroboros.Bees.Pedigree` and drop its duplicate `Layer/Cohort/step` (preferred), or `Lower.lean` proves `Layer.step ω S = Pedigree.step ω S` (by `simp [parentPairs]`) and never opens both namespaces unqualified | **MISMATCH (cosmetic, must be fixed before assembly)** |
| R3 | `Layer.lean` docstring writes the mean matrix as `A = [[1,1/r],[r,0]]` acting as `h A <= lam h`; `Fib.lean` has `A = [[1,r],[1/r,0]]` with right eigenvector `vR = (1, 1/(rφ))`. The numerical hypotheses actually used in `sum_exp_step_le` (`N wF + M wM <= lam N wF`, `N wF <= lam M wM`) are the right-eigenvector conditions for Fib's `A`, i.e. **my `wF,wM` satisfy them with equality**. Transposed convention in the docstring only | consistent (docstring) |
| R4 | `Layer.lean` header promises `sum_exp_step_le_golden` (Perron weights, `lam = φ`); it is not in the file yet. The version I need: `∑ ω, exp(θ (wF F' + wM M')) <= |Layer| exp(φ (e^θ-1)(wF sF + wM sM))` with `wF, wM` as in my file (define `wF wM` once, in `Layer.lean`, and import them in `Lower.lean`). It follows from `sum_exp_step_le` plus `perron_F/perron_M` | **pending** |
| R5 | `Layer.lean` `cF_le` has two `sorry` (the identity `N*M = a*b + (N*sM + M*sF - sF*sM)` is TRUE: with `N = sF + a`, `M = sM + b` both sides are `sF sM + sF b + a sM + ab`; `omega` cannot do it, use `nlinarith`/`ring_nf` after `subst`, or avoid ℕ-subtraction by proving the real inequality `cF <= N sM + M sF` directly from `card_parentPairs`) | pending, statement correct |
| R6 | `Tilt.lean`: `Tilt.tau`, `tau_ge : 1 - φ/2 <= φ^k * tau k`, `tau_pos`, `tau_le` match my `c0 = 1 - φ/2` and the recursion `τ_{k+1} = ln(1 + τ_k/φ)` (my file restates `tau` locally only to compile alone; in `Lower.lean` use `Tilt.tau`) | consistent |
| R7 | `Tilt.exp_mul_sub_one_le` and `Layer.exp_mul_sub_one_le` are the same lemma (different namespaces, harmless) | consistent |
| R8 | `Fib.lean` is not needed for Theorem L (only for the window / Phase II) | n/a |

**Sanity check of the statements by brute force** (`work/architect_T010_check.py`): for `(N,M)` in `{1,2,3}^2`, all subsets `S`, `θ ∈ {0.1,0.5,1,2}`, exact enumeration of the `(NM)^N N^M` layers: `step_mgf` holds in every case (max ratio LHS/RHS = 1.0, attained at `S = ∅`); `theoremL`'s bound is `>= P(HasUA)` for all `(N,M,t) , t ≤ 2` (vacuous at these sizes, as it must be: it is a large-`N` bound). So no sign error in the statements.

## The file (`work/architect_T010_signatures.lean`)

```lean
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
```
