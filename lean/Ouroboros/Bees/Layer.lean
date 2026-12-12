import Mathlib
import Ouroboros.Bees.Pedigree

/-!
# Bees II, A2: one layer of the haplodiploid pedigree, the exact chain, and one-step MGF domination

Model (one generation step).  A generation consists of `N` females and `M` males.  Every female of the
*younger* generation chooses a mother (one of the `N` older females) and a father (one of the `M` older
males); every male of the younger generation chooses a mother only.  All choices are independent and
uniform, so a `Layer N M` (the choices of one generation) is a point of a finite product space and
"probability" is `card / card (Layer N M)`.

For a set `S` of older individuals (a `Cohort`: a set of females and a set of males), `step ω S` is the
set of its *children* in the younger generation (individuals having a parent in `S`).

Results (no probability theory, only finite sums):

* `card_layers_step` : the exact binomial chain as a natural-number identity,
  `#{ω | children = (A, B)} = c^|A| (NM - c)^(N-|A|) s_F^|B| (N - s_F)^(M-|B|)`,
  where `c = NM - (N - s_F)(M - s_M)` is the number of (mother, father) pairs meeting `S`.
* `sum_exp_step` : the exact moment generating function of the weighted number of children.
* `sum_exp_step_le` : one-step MGF domination for weights `w` that are a sub-eigenvector.
* `sum_exp_step_le_golden` : the same with the Perron weights and `λ = φ`:
  `∑_ω exp(θ (wF F' + wM M')) ≤ |Layer| · exp(φ (e^θ - 1) (wF sF + wM sM))`.
-/

open Finset
open scoped goldenRatio
open Ouroboros.Bees.Pedigree

namespace Ouroboros.Bees

/-! `Layer N M` (the parent choices of one generation: `ω.1 i = (mother, father)` of the `i`-th young
female, `ω.2 j` = mother of the `j`-th young male), `Gen N M` and `step` are the definitions of
`Ouroboros.Bees.Pedigree` (imported, single source of truth).  `Cohort` is kept as a local name for `Gen`. -/

/-- A set of individuals of one generation: its females (`Fin N`) and its males (`Fin M`).
Alias of `Ouroboros.Bees.Pedigree.Gen`. -/
abbrev Cohort (N M : ℕ) : Type := Gen N M

variable {N M : ℕ}

/-- The (mother, father) pairs of a young female that meet `S`: the mother is in `S.1` or the father is
in `S.2`. -/
def parentPairs (S : Cohort N M) : Finset (Fin N × Fin M) :=
  univ.filter fun p => p.1 ∈ S.1 ∨ p.2 ∈ S.2

/-- `step ω S` (defined in `Pedigree.lean`) in terms of parent pairs: a young female is a child of `S`
iff her (mother, father) pair meets `S`; a young male iff his mother is in `S.1`. -/
theorem step_eq_parentPairs (ω : Layer N M) (S : Cohort N M) :
    step ω S = (univ.filter fun i => ω.1 i ∈ parentPairs S, univ.filter fun j => ω.2 j ∈ S.1) := by
  simp [step, parentPairs]

/-- The number `c_F = N M - (N - s_F)(M - s_M)` of (mother, father) pairs meeting `S`
(`s_F = |S.1|`, `s_M = |S.2|`), written with the complement count. -/
def cF (S : Cohort N M) : ℕ := N * M - (N - S.1.card) * (M - S.2.card)

/-- The number of (mother, father) pairs meeting `S` is `N M - (N - s_F)(M - s_M)`
(inclusion-exclusion by complement). -/
theorem card_parentPairs (S : Cohort N M) : (parentPairs S).card = cF S := by
  have h1 : (parentPairs S)ᶜ = S.1ᶜ ×ˢ S.2ᶜ := by
    ext p
    simp [parentPairs, not_or]
  have h2 : (parentPairs S).card + (parentPairs S)ᶜ.card = N * M := by
    rw [Finset.card_add_card_compl]
    simp
  have h3 : (parentPairs S)ᶜ.card = (N - S.1.card) * (M - S.2.card) := by
    rw [h1, Finset.card_product, Finset.card_compl, Finset.card_compl]
    simp
  unfold cF
  omega

/-- A set `A` of young females and a set `B` of young males are the children of `S` under `ω`
iff every young female is in `A` exactly when her parent pair meets `S`, and likewise for males. -/
theorem step_eq_iff (ω : Layer N M) (S : Cohort N M) (A : Finset (Fin N)) (B : Finset (Fin M)) :
    step ω S = (A, B) ↔
      (∀ i, ω.1 i ∈ parentPairs S ↔ i ∈ A) ∧ (∀ j, ω.2 j ∈ S.1 ↔ j ∈ B) := by
  rw [step_eq_parentPairs, Prod.mk.injEq, Finset.ext_iff, Finset.ext_iff]
  simp only [Finset.mem_filter, Finset.mem_univ, true_and]

/-- **The exact chain (card formula).**  The number of layers `ω` whose set of children of `S` is exactly
`(A, B)` is
`c^|A| (N M - c)^(N-|A|) s_F^|B| (N - s_F)^(M-|B|)`, with `c = N M - (N - s_F)(M - s_M)`,
`s_F = |S.1|`, `s_M = |S.2|`.  Dividing by `|Layer| = (N M)^N N^M` this says: the young females are
children of `S` independently with probability `c/(N M)`, the young males independently with
probability `s_F/N`; i.e. `(F', M')` is a pair of independent binomials. -/
theorem card_layers_step (S : Cohort N M) (A : Finset (Fin N)) (B : Finset (Fin M)) :
    (univ.filter fun ω : Layer N M => step ω S = (A, B)).card
      = cF S ^ A.card * (N * M - cF S) ^ (N - A.card)
        * (S.1.card ^ B.card * (N - S.1.card) ^ (M - B.card)) := by
  classical
  have hset : (univ.filter fun ω : Layer N M => step ω S = (A, B)) =
      (Fintype.piFinset fun i : Fin N => if i ∈ A then parentPairs S else (parentPairs S)ᶜ) ×ˢ
      (Fintype.piFinset fun j : Fin M => if j ∈ B then S.1 else S.1ᶜ) := by
    ext ω
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, step_eq_iff, Finset.mem_product,
      Fintype.mem_piFinset]
    constructor
    · rintro ⟨h1, h2⟩
      refine ⟨fun i => ?_, fun j => ?_⟩
      · by_cases hi : i ∈ A
        · simp [hi, (h1 i).2 hi]
        · have : ω.1 i ∉ parentPairs S := fun h => hi ((h1 i).1 h)
          simp [hi, this]
      · by_cases hj : j ∈ B
        · simp [hj, (h2 j).2 hj]
        · have : ω.2 j ∉ S.1 := fun h => hj ((h2 j).1 h)
          simp [hj, this]
    · rintro ⟨h1, h2⟩
      refine ⟨fun i => ?_, fun j => ?_⟩
      · by_cases hi : i ∈ A
        · have := h1 i
          simp [hi] at this
          simp [hi, this]
        · have := h1 i
          simp [hi] at this
          simp [hi, this]
      · by_cases hj : j ∈ B
        · have := h2 j
          simp [hj] at this
          simp [hj, this]
        · have := h2 j
          simp [hj] at this
          simp [hj, this]
  rw [hset, Finset.card_product, Fintype.card_piFinset, Fintype.card_piFinset]
  have hPc : (parentPairs S)ᶜ.card = N * M - cF S := by
    rw [Finset.card_compl, card_parentPairs]
    simp
  have hSc : S.1ᶜ.card = N - S.1.card := by
    rw [Finset.card_compl]; simp
  have hAc : (univ.filter fun i : Fin N => ¬ i ∈ A).card = N - A.card := by
    rw [Finset.filter_not, Finset.filter_mem_eq_inter, Finset.univ_inter, Finset.card_sdiff_of_subset
      (Finset.subset_univ _)]
    simp
  have hBc : (univ.filter fun j : Fin M => ¬ j ∈ B).card = M - B.card := by
    rw [Finset.filter_not, Finset.filter_mem_eq_inter, Finset.univ_inter, Finset.card_sdiff_of_subset
      (Finset.subset_univ _)]
    simp
  have hA : (∏ i : Fin N, (if i ∈ A then parentPairs S else (parentPairs S)ᶜ).card)
      = cF S ^ A.card * (N * M - cF S) ^ (N - A.card) := by
    simp_rw [apply_ite Finset.card]
    rw [Finset.prod_ite, Finset.prod_const, Finset.prod_const, Finset.filter_mem_eq_inter,
      Finset.univ_inter, hAc, card_parentPairs, hPc]
  have hB : (∏ j : Fin M, (if j ∈ B then S.1 else S.1ᶜ).card)
      = S.1.card ^ B.card * (N - S.1.card) ^ (M - B.card) := by
    simp_rw [apply_ite Finset.card]
    rw [Finset.prod_ite, Finset.prod_const, Finset.prod_const, Finset.filter_mem_eq_inter,
      Finset.univ_inter, hBc, hSc]
  rw [hA, hB]


/-! ### The moment generating function of the number of children -/

/-- The number of layers: `|Layer N M| = (N M)^N · N^M`. -/
theorem card_layer : Fintype.card (Layer N M) = (N * M) ^ N * N ^ M := by
  simp [Fintype.card_prod, Fintype.card_fin, mul_comm]

/-- A sum over all functions `ι → X` of a product of one-coordinate factors factorises:
`∑_d ∏_i g (d i) = (∑_x g x)^|ι|`. -/
theorem sum_pi_prod {ι X : Type*} [Fintype ι] [DecidableEq ι] [Fintype X] (g : X → ℝ) :
    ∑ d : ι → X, ∏ i, g (d i) = (∑ x, g x) ^ Fintype.card ι := by
  classical
  rw [← Fintype.piFinset_univ, Finset.sum_prod_piFinset]
  simp

/-- A sum over a product type of a product of functions of the two coordinates factorises. -/
theorem sum_prod_mul {α β : Type*} [Fintype α] [Fintype β] (f : α → ℝ) (g : β → ℝ) :
    ∑ p : α × β, f p.1 * g p.2 = (∑ a, f a) * ∑ b, g b := by
  rw [Fintype.sum_prod_type, Finset.sum_mul_sum]

/-- `exp (a * 1_{x ∈ T}) = 1 + 1_{x ∈ T} (exp a - 1)`: the two-point form of an exponential of an indicator. -/
theorem exp_mul_ite (a : ℝ) (p : Prop) [Decidable p] :
    Real.exp (a * (if p then (1 : ℝ) else 0)) = 1 + (if p then Real.exp a - 1 else 0) := by
  by_cases h : p <;> simp [h]

/-- `∑_x (1 + 1_{x ∈ T} a) = |X| + |T| a`. -/
theorem sum_one_add_ite {X : Type*} [Fintype X] [DecidableEq X] (T : Finset X) (a : ℝ) :
    ∑ x, (1 + (if x ∈ T then a else 0)) = Fintype.card X + T.card * a := by
  rw [Finset.sum_add_distrib, Finset.sum_ite_mem, Finset.univ_inter, Finset.sum_const,
    Finset.sum_const, nsmul_eq_mul, nsmul_eq_mul]
  simp

/-- **Exact MGF of the weighted number of children.**  For every `θ, wF, wM`,
`∑_ω exp (θ (wF · F' + wM · M')) = (N M + c (e^{θ wF} - 1))^N · (N + s_F (e^{θ wM} - 1))^M`,
where `F' = |(step ω S).1|`, `M' = |(step ω S).2|`, `c = cF S`, `s_F = |S.1|`.
(Equivalently `|Layer| · E[exp(θ (wF F' + wM M'))]` for the independent binomials `F', M'`.) -/
theorem sum_exp_step (θ wF wM : ℝ) (S : Cohort N M) :
    ∑ ω : Layer N M, Real.exp (θ * (wF * ((step ω S).1.card : ℝ) + wM * ((step ω S).2.card : ℝ)))
      = ((N * M : ℝ) + cF S * (Real.exp (θ * wF) - 1)) ^ N
        * ((N : ℝ) + S.1.card * (Real.exp (θ * wM) - 1)) ^ M := by
  classical
  have hF : ∀ ω : Layer N M, ((step ω S).1.card : ℝ) = ∑ i : Fin N, (if ω.1 i ∈ parentPairs S then (1 : ℝ) else 0) := by
    intro ω
    rw [step_eq_parentPairs]
    show (((univ.filter fun i => ω.1 i ∈ parentPairs S).card : ℕ) : ℝ) = _
    rw [Finset.card_filter]; push_cast; rfl
  have hM : ∀ ω : Layer N M, ((step ω S).2.card : ℝ) = ∑ j : Fin M, (if ω.2 j ∈ S.1 then (1 : ℝ) else 0) := by
    intro ω
    rw [step_eq_parentPairs]
    show (((univ.filter fun j => ω.2 j ∈ S.1).card : ℕ) : ℝ) = _
    rw [Finset.card_filter]; push_cast; rfl
  have hexp : ∀ ω : Layer N M, Real.exp (θ * (wF * ((step ω S).1.card : ℝ) + wM * ((step ω S).2.card : ℝ)))
      = (∏ i : Fin N, (1 + (if ω.1 i ∈ parentPairs S then Real.exp (θ * wF) - 1 else 0)))
        * ∏ j : Fin M, (1 + (if ω.2 j ∈ S.1 then Real.exp (θ * wM) - 1 else 0)) := by
    intro ω
    rw [hF, hM, mul_add, Real.exp_add]
    congr 1
    · rw [Finset.mul_sum, Finset.mul_sum, Real.exp_sum]
      refine Finset.prod_congr rfl fun i _ => ?_
      rw [← exp_mul_ite (θ * wF), mul_assoc]
    · rw [Finset.mul_sum, Finset.mul_sum, Real.exp_sum]
      refine Finset.prod_congr rfl fun j _ => ?_
      rw [← exp_mul_ite (θ * wM), mul_assoc]
  simp_rw [hexp]
  rw [sum_prod_mul (fun d : Fin N → Fin N × Fin M => ∏ i, (1 + (if d i ∈ parentPairs S then Real.exp (θ * wF) - 1 else 0)))
      (fun s : Fin M → Fin N => ∏ j, (1 + (if s j ∈ S.1 then Real.exp (θ * wM) - 1 else 0))),
    sum_pi_prod (ι := Fin N) (fun x : Fin N × Fin M =>
      1 + (if x ∈ parentPairs S then Real.exp (θ * wF) - 1 else 0)),
    sum_pi_prod (ι := Fin M) (fun x : Fin N =>
      1 + (if x ∈ S.1 then Real.exp (θ * wM) - 1 else 0))]
  rw [sum_one_add_ite, sum_one_add_ite, card_parentPairs]
  simp


/-! ### One-step MGF domination (E2) -/

/-- Convexity: `e^{θ w} - 1 ≤ w (e^θ - 1)` for `θ ≥ 0` (indeed all `θ`) and `0 ≤ w ≤ 1`. -/
theorem exp_mul_sub_one_le (θ w : ℝ) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) :
    Real.exp (θ * w) - 1 ≤ w * (Real.exp θ - 1) := by
  have h := convexOn_exp.2 (Set.mem_univ θ) (Set.mem_univ (0 : ℝ)) hw0 (sub_nonneg.2 hw1)
    (by ring)
  simp only [smul_eq_mul, mul_zero, add_zero, Real.exp_zero, mul_one] at h
  rw [mul_comm θ w]
  nlinarith

/-- `(a + c x)^n ≤ a^n exp (n c x / a)` for `a > 0`, `c x ≥ 0`: `1 + y ≤ e^y`. -/
theorem pow_add_le_pow_mul_exp (n : ℕ) {a y : ℝ} (ha : 0 < a) (hy : 0 ≤ y) :
    (a + y) ^ n ≤ a ^ n * Real.exp (n * (y / a)) := by
  have h1 : a + y ≤ a * Real.exp (y / a) := by
    have := Real.add_one_le_exp (y / a)
    have h2 : a * (y / a + 1) ≤ a * Real.exp (y / a) := mul_le_mul_of_nonneg_left this ha.le
    have h3 : a * (y / a + 1) = y + a := by field_simp
    linarith
  calc (a + y) ^ n ≤ (a * Real.exp (y / a)) ^ n :=
        pow_le_pow_left₀ (by positivity) h1 n
    _ = a ^ n * Real.exp (n * (y / a)) := by
        rw [mul_pow, ← Real.exp_nat_mul]

/-- The number of (mother, father) pairs meeting `S` is at most `N s_M + M s_F`. -/
theorem cF_le (S : Cohort N M) : cF S ≤ N * S.2.card + M * S.1.card := by
  have h1 : S.1.card ≤ N := by simpa using Finset.card_le_univ S.1
  have h2 : S.2.card ≤ M := by simpa using Finset.card_le_univ S.2
  unfold cF
  obtain ⟨a, ha⟩ : ∃ a, N = S.1.card + a := ⟨N - S.1.card, by omega⟩
  obtain ⟨b, hb⟩ : ∃ b, M = S.2.card + b := ⟨M - S.2.card, by omega⟩
  have e1 : N - S.1.card = a := by omega
  have e2 : M - S.2.card = b := by omega
  rw [e1, e2]
  have hNM : N * M = (S.1.card + a) * (S.2.card + b) := by rw [← ha, ← hb]
  rw [Nat.sub_le_iff_le_add, hNM]
  nlinarith [Nat.zero_le (S.1.card * S.2.card)]


/-- **One-step MGF domination (E2), general form.**  Let `wF, wM ∈ [0,1]` be weights and `lam ≥ 0` satisfy
the sub-eigenvector inequalities
`N wF + M wM ≤ lam · N wF` and `N wF ≤ lam · M wM`
(i.e. `wF + r wM ≤ lam wF` and `wF / r ≤ lam wM` with `r = M / N`; this is `h A ≤ lam h` for the mean
matrix `A = [[1, 1/r], [r, 0]]` of the descendant counts).  Then for `θ ≥ 0` and every cohort `S`,
`∑_ω exp (θ (wF F' + wM M')) ≤ |Layer| · exp (lam (e^θ - 1) (wF s_F + wM s_M))`,
where `F', M'` are the numbers of children of `S` among the young females and males.
In probabilistic language `E[exp(θ S') | S] ≤ exp(lam (e^θ - 1) S)` for `S = wF s_F + wM s_M`. -/
theorem sum_exp_step_le (hN : 0 < N) (hM : 0 < M) {θ wF wM lam : ℝ} (hθ : 0 ≤ θ)
    (hF0 : 0 ≤ wF) (hF1 : wF ≤ 1) (hM0 : 0 ≤ wM) (hM1 : wM ≤ 1)
    (h1 : (N : ℝ) * wF + M * wM ≤ lam * (N * wF)) (h2 : (N : ℝ) * wF ≤ lam * (M * wM))
    (S : Cohort N M) :
    ∑ ω : Layer N M, Real.exp (θ * (wF * ((step ω S).1.card : ℝ) + wM * ((step ω S).2.card : ℝ)))
      ≤ Fintype.card (Layer N M)
        * Real.exp (lam * (Real.exp θ - 1) * (wF * S.1.card + wM * S.2.card)) := by
  rw [sum_exp_step, card_layer]
  have hn : (0 : ℝ) < N := by exact_mod_cast hN
  have hm : (0 : ℝ) < M := by exact_mod_cast hM
  set E := Real.exp θ - 1 with hE
  have hE0 : 0 ≤ E := by
    have := Real.add_one_le_exp θ
    have h0 : 1 ≤ Real.exp θ := by
      have := Real.one_le_exp hθ
      exact this
    linarith
  set xF := Real.exp (θ * wF) - 1 with hxF
  set xM := Real.exp (θ * wM) - 1 with hxM
  have hxF1 : xF ≤ wF * E := exp_mul_sub_one_le θ wF hF0 hF1
  have hxM1 : xM ≤ wM * E := exp_mul_sub_one_le θ wM hM0 hM1
  have hxF0 : 0 ≤ xF := by
    have := Real.one_le_exp (mul_nonneg hθ hF0); linarith
  have hxM0 : 0 ≤ xM := by
    have := Real.one_le_exp (mul_nonneg hθ hM0); linarith
  have hcle : (cF S : ℝ) ≤ N * S.2.card + M * S.1.card := by exact_mod_cast cF_le S
  set c : ℝ := (cF S : ℝ) with hc
  set sF : ℝ := (S.1.card : ℝ) with hsF
  set sM : ℝ := (S.2.card : ℝ) with hsM
  have hc0 : 0 ≤ c := Nat.cast_nonneg _
  have hsF0 : 0 ≤ sF := Nat.cast_nonneg _
  have hsM0 : 0 ≤ sM := Nat.cast_nonneg _
  have hA := pow_add_le_pow_mul_exp N (a := (N : ℝ) * M) (y := c * xF) (by positivity)
    (mul_nonneg hc0 hxF0)
  have hB := pow_add_le_pow_mul_exp M (a := (N : ℝ)) (y := sF * xM) hn
    (mul_nonneg hsF0 hxM0)
  -- exponent bound
  have hexp : (N : ℝ) * (c * xF / (N * M)) + M * (sF * xM / N)
      ≤ lam * E * (wF * sF + wM * sM) := by
    have hT1 : (N : ℝ) * (c * xF / (N * M)) = c * xF / M := by field_simp
    have hcx : c * xF ≤ (N * sM + M * sF) * (wF * E) :=
      mul_le_mul hcle hxF1 hxF0 (by positivity)
    have hT1' : c * xF / M ≤ (N * sM + M * sF) * (wF * E) / M :=
      div_le_div_of_nonneg_right hcx hm.le
    have hT2 : (M : ℝ) * (sF * xM / N) ≤ M * (sF * (wM * E) / N) := by
      gcongr
    have hh1 : wF + M * wM / N ≤ lam * wF := by
      rw [← sub_nonneg]
      have : lam * wF - (wF + M * wM / N) = (lam * (N * wF) - (N * wF + M * wM)) / N := by
        field_simp
      rw [this]; exact div_nonneg (by linarith) hn.le
    have hh2 : (N : ℝ) * wF / M ≤ lam * wM := by
      rw [div_le_iff₀ hm]; linarith
    have hsum : (N * sM + M * sF) * (wF * E) / M + M * (sF * (wM * E) / N)
        = E * (sM * (N * wF / M) + sF * (wF + M * wM / N)) := by
      field_simp
      ring
    rw [hT1]
    calc c * xF / M + M * (sF * xM / N)
        ≤ (N * sM + M * sF) * (wF * E) / M + M * (sF * (wM * E) / N) := add_le_add hT1' hT2
      _ = E * (sM * (N * wF / M) + sF * (wF + M * wM / N)) := hsum
      _ ≤ E * (sM * (lam * wM) + sF * (lam * wF)) := by
          gcongr
      _ = lam * E * (wF * sF + wM * sM) := by ring
  calc ((N : ℝ) * M + c * xF) ^ N * ((N : ℝ) + sF * xM) ^ M
      ≤ (((N : ℝ) * M) ^ N * Real.exp (N * (c * xF / (N * M)))) *
        ((N : ℝ) ^ M * Real.exp (M * (sF * xM / N))) := by
        gcongr
    _ = (((N * M) ^ N * N ^ M : ℕ) : ℝ) * Real.exp ((N : ℝ) * (c * xF / (N * M)) + M * (sF * xM / N)) := by
        rw [Real.exp_add]; push_cast; ring
    _ ≤ (((N * M) ^ N * N ^ M : ℕ) : ℝ) * Real.exp (lam * E * (wF * sF + wM * sM)) := by
        gcongr


/-! ### The Perron weights -/

/-- Perron weight of a female: `min 1 (φ r)` with `r = M / N` the sex ratio.  Together with
`goldenWM` it is the left Perron vector `h = (1, 1 / (r φ))` of the mean matrix `A = [[1, 1/r], [r, 0]]`
(`h A = φ h`), rescaled by `1 / max h` so that both weights lie in `[0, 1]`. -/
noncomputable def goldenWF (N M : ℕ) : ℝ := min 1 (φ * M / N)

/-- Perron weight of a male: `min 1 (1 / (r φ))`, `r = M / N`; see `goldenWF`. -/
noncomputable def goldenWM (N M : ℕ) : ℝ := min 1 (N / (φ * M))

theorem goldenWF_nonneg (N M : ℕ) : 0 ≤ goldenWF N M := by
  unfold goldenWF
  have := Real.goldenRatio_pos
  exact le_min zero_le_one (by positivity)

theorem goldenWF_le_one (N M : ℕ) : goldenWF N M ≤ 1 := min_le_left _ _

theorem goldenWM_nonneg (N M : ℕ) : 0 ≤ goldenWM N M := by
  unfold goldenWM
  have := Real.goldenRatio_pos
  exact le_min zero_le_one (by positivity)

theorem goldenWM_le_one (N M : ℕ) : goldenWM N M ≤ 1 := min_le_left _ _

/-- The Perron weights are a (right-hand) eigen-inequality, first row: `N wF + M wM ≤ φ · N wF`
(equality in both cases of the minimum; this is `wF + r wM = φ wF`, `r = M / N`). -/
theorem golden_h1 (hN : 0 < N) (hM : 0 < M) :
    (N : ℝ) * goldenWF N M + M * goldenWM N M ≤ φ * (N * goldenWF N M) := by
  have hn : (0 : ℝ) < N := by exact_mod_cast hN
  have hm : (0 : ℝ) < M := by exact_mod_cast hM
  have hφ := Real.goldenRatio_pos
  have hsq := Real.goldenRatio_sq
  unfold goldenWF goldenWM
  rcases le_total 1 (φ * M / N) with h | h
  · have h' : (N : ℝ) / (φ * M) ≤ 1 := by
      rw [div_le_one (by positivity)]; rw [le_div_iff₀ hn] at h; linarith
    rw [min_eq_left h, min_eq_right h']
    have : (M : ℝ) * (N / (φ * M)) = N / φ := by field_simp
    rw [this]
    have h3 : (N : ℝ) / φ = N * (φ - 1) := by
      have e : (φ - 1) * φ = 1 := by nlinarith
      rw [div_eq_iff hφ.ne', mul_assoc, e, mul_one]
    rw [h3]; nlinarith
  · have h' : (1 : ℝ) ≤ N / (φ * M) := by
      rw [le_div_iff₀ (by positivity)]; rw [div_le_one hn] at h; linarith
    rw [min_eq_right h, min_eq_left h']
    have : (N : ℝ) * (φ * M / N) = φ * M := by field_simp
    rw [this]; nlinarith

/-- The Perron weights, second row: `N wF ≤ φ · M wM` (`wF / r = φ wM`, `r = M / N`). -/
theorem golden_h2 (hN : 0 < N) (hM : 0 < M) :
    (N : ℝ) * goldenWF N M ≤ φ * (M * goldenWM N M) := by
  have hn : (0 : ℝ) < N := by exact_mod_cast hN
  have hm : (0 : ℝ) < M := by exact_mod_cast hM
  have hφ := Real.goldenRatio_pos
  unfold goldenWF goldenWM
  rcases le_total 1 (φ * M / N) with h | h
  · have h' : (N : ℝ) / (φ * M) ≤ 1 := by
      rw [div_le_one (by positivity)]; rw [le_div_iff₀ hn] at h; linarith
    rw [min_eq_left h, min_eq_right h']
    have : φ * (M * (N / (φ * M))) = N := by field_simp
    rw [this]; linarith
  · have h' : (1 : ℝ) ≤ N / (φ * M) := by
      rw [le_div_iff₀ (by positivity)]; rw [div_le_one hn] at h; linarith
    rw [min_eq_right h, min_eq_left h']
    have : (N : ℝ) * (φ * M / N) = φ * M := by field_simp
    rw [this]; linarith

/-- **One-step MGF domination with the Perron weights (E2).**  For `θ ≥ 0` and every cohort `S` of the older
generation (`s_F` females, `s_M` males),
`∑_ω exp (θ (wF F' + wM M')) ≤ |Layer| · exp (φ (e^θ - 1) (wF s_F + wM s_M))`,
with `wF = min 1 (φ M / N)`, `wM = min 1 (N / (φ M))`, `F', M'` the numbers of children of `S`.
The sex ratio `r = M / N` enters only through the weights; the growth rate `φ` does not depend on it. -/
theorem sum_exp_step_le_golden (hN : 0 < N) (hM : 0 < M) {θ : ℝ} (hθ : 0 ≤ θ) (S : Cohort N M) :
    ∑ ω : Layer N M, Real.exp (θ * (goldenWF N M * ((step ω S).1.card : ℝ)
        + goldenWM N M * ((step ω S).2.card : ℝ)))
      ≤ Fintype.card (Layer N M)
        * Real.exp (φ * (Real.exp θ - 1) * (goldenWF N M * S.1.card + goldenWM N M * S.2.card)) :=
  sum_exp_step_le hN hM hθ (goldenWF_nonneg N M) (goldenWF_le_one N M) (goldenWM_nonneg N M)
    (goldenWM_le_one N M) (golden_h1 hN hM) (golden_h2 hN hM) S


/-- The Perron-weighted size `Z(S) = wF |S.1| + wM |S.2|` of a cohort (the scalar `S` of the domination). -/
noncomputable def goldenZ (N M : ℕ) (S : Cohort N M) : ℝ :=
  goldenWF N M * S.1.card + goldenWM N M * S.2.card

/-- E2 in the form used for the induction over generations: for `θ ≥ 0` and every cohort `S`,
`∑_ω exp (θ Z(step ω S)) ≤ |Layer| · exp (φ (e^θ - 1) Z(S))`.
Iterating (first layer peeled, `θ ↦ φ (e^θ - 1)`) gives the bound for all `t` layers. -/
theorem sum_exp_goldenZ_step_le (hN : 0 < N) (hM : 0 < M) {θ : ℝ} (hθ : 0 ≤ θ) (S : Cohort N M) :
    ∑ ω : Layer N M, Real.exp (θ * goldenZ N M (step ω S))
      ≤ Fintype.card (Layer N M) * Real.exp (φ * (Real.exp θ - 1) * goldenZ N M S) :=
  sum_exp_step_le_golden hN hM hθ S

end Ouroboros.Bees
