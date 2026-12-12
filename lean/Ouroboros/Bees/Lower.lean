import Mathlib
import Ouroboros.Bees.Pedigree

/-!
# Theorem L: the finite-`N` lower bound for the haplodiploid `T_MRCA`

Setting (see `Pedigree.lean`): `N` females, `M` males per generation, uniform independent parent
choices, `Ped N M t` = the finite type of all depth-`t` pedigrees, `HasUA ω` = "some oldest
individual is an ancestor of everybody present" (= `T_MRCA ≤ t`).

Main results (all `sorry`-free, standard axioms):

* `step_mgf`      : one-step exponential-moment bound, exact counting (no measure theory):
                    `∑_ω exp(θ·wt(children S)) ≤ |Layer|·exp(lam (e^θ-1)·wt S)`, for weights
                    `a, b ∈ [0,1]` with `a + (M/N) b ≤ lam a`, `(N/M) a ≤ lam b`.
* `ped_mgf`       : the same over `t` layers, for EVERY initial set `S` (induction over `S`,
                    so no conditional expectation is needed): exponent `(gmap lam)^[t] θ`.
* `tau_lower`     : the inverse tilt sequence `τ_0 = 1`, `τ_{k+1} = ln(1 + τ_k/φ)` satisfies
                    `1 ≤ τ_k (φ^(k+2) - φ)`, i.e. `τ_k ≥ φ^-(k+2)`.
* `theoremL`      : **`P(T_MRCA ≤ t) ≤ (N+M) · exp(1 - min(N, φ M)/φ^(t+1))`** for all `N, M ≥ 1`,
                    all `t`, with `φ` the golden ratio.
* `theoremL_cor`  : if `t ≤ (1-ε) log_φ N` then the bound is `(N+M) exp(1 - κ N^ε/φ)`,
                    `κ = min(1, φ M/N)`.
* `probUA_tendsto_zero` : for fixed sex ratio `M = ⌈ρN⌉` and `0 < ε ≤ 1`,
                    `P(T_MRCA ≤ ⌊(1-ε) log_φ N⌋) → 0` (hence `T_MRCA ≥ (1-o(1)) log_φ N` whp).
* `probUA_mono`   : `P(T_MRCA ≤ t)` is nondecreasing in `t` (the probabilistic form of (M1));
                    `HasUA.cons` in `Pedigree.lean` is the pathwise form.

What the Lean statements say: the probability is the uniform probability on the finite set of
depth-`t` pedigrees (`probUA`). Nothing else is assumed. The proof uses no conditional
expectation: the one-step bound is a product-sum identity (`sum_fun_prod`), the induction over
layers is `Ped (t+1) ≃ Layer × Ped t`.

The constant `c₀ = φ^-2` in `τ_t ≥ c₀ φ^-t` is slightly better than the `1 - φ/2` estimated on
paper (T009); the limit value of `φ^t τ_t` is `0.5645…`.
-/

open Finset Ouroboros.Bees.Pedigree

namespace Ouroboros.Bees.Pedigree

variable {N M : ℕ}

/-- sum over functions of a product = product of sums -/
lemma sum_fun_prod {ι X : Type*} [Fintype ι] [Fintype X] [DecidableEq ι] (f : X → ℝ) :
    ∑ u : ι → X, ∏ i, f (u i) = (∑ x, f x) ^ Fintype.card ι := by
  have := Finset.prod_univ_sum (fun _ : ι => (univ : Finset X)) (fun _ x => f x)
  rw [Fintype.piFinset_univ] at this
  rw [← this]
  simp

/-- weighted size -/
noncomputable def wt (a b : ℝ) (S : Gen N M) : ℝ := a * S.1.card + b * S.2.card

lemma exp_wt_step (a b θ : ℝ) (ω : Layer N M) (S : Gen N M) :
    Real.exp (θ * wt a b (step ω S)) =
      (∏ i : Fin N, (if (ω.1 i).1 ∈ S.1 ∨ (ω.1 i).2 ∈ S.2 then Real.exp (θ * a) else 1)) *
      (∏ j : Fin M, (if ω.2 j ∈ S.1 then Real.exp (θ * b) else 1)) := by
  unfold wt step
  simp only [Finset.card_filter]
  push_cast
  rw [mul_add, Real.exp_add]
  congr 1
  · rw [← mul_assoc, mul_comm θ a, mul_assoc, Finset.mul_sum, Finset.mul_sum, Real.exp_sum]
    refine Finset.prod_congr rfl fun i _ => ?_
    split_ifs <;> simp
  · rw [← mul_assoc, mul_comm θ b, mul_assoc, Finset.mul_sum, Finset.mul_sum, Real.exp_sum]
    refine Finset.prod_congr rfl fun j _ => ?_
    split_ifs <;> simp


lemma sum_ite_one {ι : Type*} [Fintype ι] (p : ι → Prop) [DecidablePred p] (e : ℝ) :
    ∑ x : ι, (if p x then e else 1) = Fintype.card ι + (univ.filter p).card * (e - 1) := by
  have : ∀ x : ι, (if p x then e else 1) = 1 + (if p x then (e - 1) else 0) := by
    intro x; split_ifs <;> ring
  simp_rw [this]
  rw [Finset.sum_add_distrib, ← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul]
  simp [mul_sub]

lemma sum_layer (A : (Fin N → Fin N × Fin M) → ℝ) (B : (Fin M → Fin N) → ℝ) :
    ∑ ω : Layer N M, A ω.1 * B ω.2 = (∑ x, A x) * (∑ y, B y) := by
  rw [Fintype.sum_prod_type]
  exact (Finset.sum_mul_sum _ _ _ _).symm

lemma layer_sum (a b θ : ℝ) (ha : 0 ≤ θ * a) (hb : 0 ≤ θ * b) (S : Gen N M) :
    ∑ ω : Layer N M, Real.exp (θ * wt a b (step ω S)) ≤
      ((N * M : ℝ) + (S.1.card * M + N * S.2.card) * (Real.exp (θ * a) - 1)) ^ N *
      ((N : ℝ) + S.1.card * (Real.exp (θ * b) - 1)) ^ M := by
  classical
  simp_rw [exp_wt_step]
  rw [sum_layer (fun u : Fin N → Fin N × Fin M => ∏ i, (if (u i).1 ∈ S.1 ∨ (u i).2 ∈ S.2 then Real.exp (θ * a) else 1))
    (fun v : Fin M → Fin N => ∏ j, (if v j ∈ S.1 then Real.exp (θ * b) else 1))]
  rw [sum_fun_prod (fun x : Fin N × Fin M => if x.1 ∈ S.1 ∨ x.2 ∈ S.2 then Real.exp (θ * a) else 1),
      sum_fun_prod (fun m : Fin N => if m ∈ S.1 then Real.exp (θ * b) else 1)]
  simp only [Fintype.card_fin]
  rw [sum_ite_one, sum_ite_one]
  have hc : ((univ : Finset (Fin N × Fin M)).filter (fun x => x.1 ∈ S.1 ∨ x.2 ∈ S.2)).card
      ≤ S.1.card * M + N * S.2.card := by
    calc _ ≤ ((S.1 ×ˢ (univ : Finset (Fin M))) ∪ ((univ : Finset (Fin N)) ×ˢ S.2)).card := by
          apply Finset.card_le_card
          intro x hx
          simp only [mem_filter, mem_univ, true_and] at hx
          simp only [mem_union, mem_product, mem_univ, and_true, true_and]
          exact hx
      _ ≤ (S.1 ×ˢ (univ : Finset (Fin M))).card + ((univ : Finset (Fin N)) ×ˢ S.2).card :=
          Finset.card_union_le _ _
      _ = _ := by simp
  have hm : ((univ : Finset (Fin N)).filter (fun m => m ∈ S.1)) = S.1 := by
    ext m; simp
  rw [hm]
  have he : 0 ≤ Real.exp (θ * a) - 1 := by
    have := Real.add_one_le_exp (θ * a); linarith
  have hmono : (Fintype.card (Fin N × Fin M) : ℝ) +
      (((univ : Finset (Fin N × Fin M)).filter (fun x => x.1 ∈ S.1 ∨ x.2 ∈ S.2)).card : ℝ) *
        (Real.exp (θ * a) - 1) ≤
      (N * M : ℝ) + (S.1.card * M + N * S.2.card) * (Real.exp (θ * a) - 1) := by
    have : (((univ : Finset (Fin N × Fin M)).filter (fun x => x.1 ∈ S.1 ∨ x.2 ∈ S.2)).card : ℝ)
        ≤ S.1.card * M + N * S.2.card := by exact_mod_cast hc
    simp only [Fintype.card_prod, Fintype.card_fin]
    push_cast
    nlinarith
  have h0 : 0 ≤ (Fintype.card (Fin N × Fin M) : ℝ) +
      (((univ : Finset (Fin N × Fin M)).filter (fun x => x.1 ∈ S.1 ∨ x.2 ∈ S.2)).card : ℝ) *
        (Real.exp (θ * a) - 1) := by positivity
  have hb' : 0 ≤ Real.exp (θ * b) - 1 := by
    have := Real.add_one_le_exp (θ * b); linarith
  simp only [Fintype.card_fin]
  refine mul_le_mul_of_nonneg_right (pow_le_pow_left₀ h0 ?_ N) (by positivity)
  simp only [Fintype.card_prod, Fintype.card_fin] at hmono ⊢
  push_cast at hmono ⊢
  linarith


lemma exp_mul_sub_one_le {a θ : ℝ} (ha0 : 0 ≤ a) (ha1 : a ≤ 1) (hθ : 0 ≤ θ) :
    Real.exp (θ * a) - 1 ≤ a * (Real.exp θ - 1) := by
  have h := convexOn_exp.2 (Set.mem_univ 0) (Set.mem_univ θ) (sub_nonneg.2 ha1) ha0
    (by ring : (1 - a) + a = 1)
  simp only [smul_eq_mul, mul_zero, zero_add, Real.exp_zero, mul_one] at h
  have : θ * a = a * θ := mul_comm _ _
  rw [this]
  nlinarith

lemma pow_le_exp_mul {x : ℝ} (hx : 0 ≤ x) (k : ℕ) (c : ℝ) (hc : 0 < c) :
    (c + x) ^ k ≤ c ^ k * Real.exp (k * (x / c)) := by
  have h1 : c + x = c * (x / c + 1) := by field_simp; ring
  rw [h1, mul_pow, Real.exp_nat_mul]
  refine mul_le_mul_of_nonneg_left ?_ (by positivity)
  exact pow_le_pow_left₀ (by positivity) (by linarith [Real.add_one_le_exp (x / c)]) k

lemma card_layer (N M : ℕ) : (Fintype.card (Layer N M) : ℝ) = ((N * M : ℝ)) ^ N * (N : ℝ) ^ M := by
  simp [Fintype.card_prod, Fintype.card_fun]

/-- One-step exponential-moment bound (the heart of Theorem L).
For weights `0 ≤ a, b ≤ 1` with `a + (M/N) b ≤ lam a` and `(N/M) a ≤ lam b`, and every set `S`,
the average over all parent choices of `exp (θ · wt (children of S))` is at most
`exp (lam (e^θ - 1) wt S)`. -/
lemma step_mgf (hN : 0 < N) (hM : 0 < M) {a b lam θ : ℝ}
    (ha0 : 0 ≤ a) (ha1 : a ≤ 1) (hb0 : 0 ≤ b) (hb1 : b ≤ 1) (hθ : 0 ≤ θ)
    (h1 : a + (M : ℝ) / N * b ≤ lam * a) (h2 : (N : ℝ) / M * a ≤ lam * b) (S : Gen N M) :
    ∑ ω : Layer N M, Real.exp (θ * wt a b (step ω S)) ≤
      (Fintype.card (Layer N M) : ℝ) * Real.exp (lam * (Real.exp θ - 1) * wt a b S) := by
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hMr : (0 : ℝ) < M := by exact_mod_cast hM
  refine (layer_sum a b θ (by positivity) (by positivity) S).trans ?_
  set sF : ℝ := (S.1.card : ℝ) with hsF
  set sM : ℝ := (S.2.card : ℝ) with hsM
  have hsF0 : 0 ≤ sF := by positivity
  have hsM0 : 0 ≤ sM := by positivity
  set Ea := Real.exp (θ * a) - 1 with hEa
  set Eb := Real.exp (θ * b) - 1 with hEb
  have hEa0 : 0 ≤ Ea := by have := Real.add_one_le_exp (θ * a); have : 0 ≤ θ * a := by positivity
                           linarith [Real.add_one_le_exp (θ * a)]
  have hEb0 : 0 ≤ Eb := by have : 0 ≤ θ * b := by positivity
                           linarith [Real.add_one_le_exp (θ * b)]
  have hE0 : 0 ≤ Real.exp θ - 1 := by linarith [Real.add_one_le_exp θ]
  have hEa1 : Ea ≤ a * (Real.exp θ - 1) := exp_mul_sub_one_le ha0 ha1 hθ
  have hEb1 : Eb ≤ b * (Real.exp θ - 1) := exp_mul_sub_one_le hb0 hb1 hθ
  have hX : 0 ≤ (sF * M + N * sM) * Ea := by positivity
  have hY : 0 ≤ sF * Eb := by positivity
  have e1 := pow_le_exp_mul hX N ((N * M : ℝ)) (by positivity)
  have e2 := pow_le_exp_mul hY M (N : ℝ) (by positivity)
  rw [card_layer]
  calc _ ≤ ((N * M : ℝ) ^ N * Real.exp (N * ((sF * M + N * sM) * Ea / (N * M)))) *
        ((N : ℝ) ^ M * Real.exp (M * (sF * Eb / N))) := by
          exact mul_le_mul e1 e2 (by positivity) (by positivity)
    _ = ((N * M : ℝ) ^ N * (N : ℝ) ^ M) *
        Real.exp ((sF * M + N * sM) * Ea / M + M * (sF * Eb / N)) := by
          rw [mul_mul_mul_comm, ← Real.exp_add]
          congr 2
          field_simp
    _ ≤ _ := by
          gcongr
          have key : (sF * M + N * sM) * Ea / M + M * (sF * Eb / N)
              = sF * Ea + (N / M) * sM * Ea + (M / N) * sF * Eb := by field_simp
          rw [key]
          unfold wt
          have t1 : sF * Ea ≤ sF * (a * (Real.exp θ - 1)) := by gcongr
          have t2 : (N / M) * sM * Ea ≤ (N / M) * sM * (a * (Real.exp θ - 1)) := by gcongr
          have t3 : (M / N) * sF * Eb ≤ (M / N) * sF * (b * (Real.exp θ - 1)) := by gcongr
          have t4 : sF * (a + M / N * b) * (Real.exp θ - 1) ≤ sF * (lam * a) * (Real.exp θ - 1) := by
            gcongr
          have t5 : sM * (N / M * a) * (Real.exp θ - 1) ≤ sM * (lam * b) * (Real.exp θ - 1) := by
            gcongr
          nlinarith [t1, t2, t3, t4, t5]


/-! ### Iteration over `t` layers -/

lemma sum_ped_succ {t : ℕ} (F : Ped N M (t + 1) → ℝ) :
    ∑ ω : Ped N M (t + 1), F ω = ∑ ω₀ : Layer N M, ∑ ω : Ped N M t, F (Fin.cons ω₀ ω) := by
  rw [← (Fin.consEquiv (fun _ : Fin (t + 1) => Layer N M)).sum_comp, Fintype.sum_prod_type]
  rfl

lemma desc_cons {t : ℕ} (ω₀ : Layer N M) (ω : Ped N M t) (S : Gen N M) :
    desc (t + 1) (Fin.cons ω₀ ω : Ped N M (t + 1)) S = desc t ω (step ω₀ S) := by
  rw [desc_succ]; simp

lemma card_ped_real (t : ℕ) :
    (Fintype.card (Ped N M t) : ℝ) = (Fintype.card (Layer N M) : ℝ) ^ t := by
  simp [Fintype.card_fun]

/-- the one-step map of the exponent -/
noncomputable def gmap (lam θ : ℝ) : ℝ := lam * (Real.exp θ - 1)

lemma gmap_iter_nonneg {lam : ℝ} (hlam : 0 ≤ lam) {θ : ℝ} (hθ : 0 ≤ θ) (t : ℕ) :
    0 ≤ (gmap lam)^[t] θ := by
  induction t with
  | zero => simpa using hθ
  | succ t ih =>
    rw [Function.iterate_succ_apply']
    unfold gmap
    have := Real.add_one_le_exp ((gmap lam)^[t] θ)
    have h2 : 0 ≤ Real.exp ((gmap lam)^[t] θ) - 1 := by linarith
    exact mul_nonneg hlam h2

/-- Exponential-moment bound over `t` generations, for EVERY initial set `S`. -/
theorem ped_mgf (hN : 0 < N) (hM : 0 < M) {a b lam : ℝ}
    (ha0 : 0 ≤ a) (ha1 : a ≤ 1) (hb0 : 0 ≤ b) (hb1 : b ≤ 1) (hlam : 0 ≤ lam)
    (h1 : a + (M : ℝ) / N * b ≤ lam * a) (h2 : (N : ℝ) / M * a ≤ lam * b) :
    ∀ (t : ℕ) {θ : ℝ}, 0 ≤ θ → ∀ S : Gen N M,
      ∑ ω : Ped N M t, Real.exp (θ * wt a b (desc t ω S)) ≤
        (Fintype.card (Ped N M t) : ℝ) * Real.exp ((gmap lam)^[t] θ * wt a b S)
  | 0, θ, _, S => by simp
  | t + 1, θ, hθ, S => by
      rw [sum_ped_succ]
      simp_rw [desc_cons]
      have ih := fun ω₀ : Layer N M => ped_mgf hN hM ha0 ha1 hb0 hb1 hlam h1 h2 t hθ (step ω₀ S)
      calc _ ≤ ∑ ω₀ : Layer N M, (Fintype.card (Ped N M t) : ℝ) *
              Real.exp ((gmap lam)^[t] θ * wt a b (step ω₀ S)) := Finset.sum_le_sum fun ω₀ _ => ih ω₀
        _ = (Fintype.card (Ped N M t) : ℝ) * ∑ ω₀ : Layer N M,
              Real.exp ((gmap lam)^[t] θ * wt a b (step ω₀ S)) := by rw [Finset.mul_sum]
        _ ≤ (Fintype.card (Ped N M t) : ℝ) * ((Fintype.card (Layer N M) : ℝ) *
              Real.exp (lam * (Real.exp ((gmap lam)^[t] θ) - 1) * wt a b S)) := by
            gcongr
            exact step_mgf hN hM ha0 ha1 hb0 hb1 (gmap_iter_nonneg hlam hθ t) h1 h2 S
        _ = _ := by
            rw [Function.iterate_succ_apply', card_ped_real, card_ped_real, pow_succ]
            unfold gmap
            ring


/-! ### The tilt sequence -/

/-- `tau lam 0 = 1`, `tau lam (k+1) = log (1 + tau lam k / lam)`; the inverse of `gmap lam`. -/
noncomputable def tau (lam : ℝ) : ℕ → ℝ
  | 0 => 1
  | k + 1 => Real.log (1 + tau lam k / lam)

lemma tau_pos {lam : ℝ} (hlam : 0 < lam) : ∀ k, 0 < tau lam k
  | 0 => by simp [tau]
  | k + 1 => by
      have := tau_pos hlam k
      simp only [tau]
      exact Real.log_pos (by have : 0 < tau lam k / lam := by positivity
                             linarith)

lemma gmap_tau {lam : ℝ} (hlam : 0 < lam) (k : ℕ) : gmap lam (tau lam (k + 1)) = tau lam k := by
  have hp := tau_pos hlam k
  have : 0 < 1 + tau lam k / lam := by have : 0 < tau lam k / lam := by positivity
                                       linarith
  unfold gmap; simp only [tau]
  rw [Real.exp_log this]
  field_simp; ring

lemma gmap_iter_tau {lam : ℝ} (hlam : 0 < lam) : ∀ k, (gmap lam)^[k] (tau lam k) = 1
  | 0 => by simp [tau]
  | k + 1 => by
      rw [Function.iterate_succ_apply, gmap_tau hlam k]
      exact gmap_iter_tau hlam k

open Real in
/-- Lower bound for the tilt: `tau φ k ≥ 1/(φ^(k+2) - φ) ≥ φ^{-(k+2)}`. -/
lemma tau_lower : ∀ k, 1 ≤ tau goldenRatio k * (goldenRatio ^ (k + 2) - goldenRatio)
  | 0 => by
      simp only [tau, one_mul, zero_add]
      nlinarith [Real.goldenRatio_sq]
  | k + 1 => by
      have hφ := Real.goldenRatio_pos
      have hsq := Real.goldenRatio_sq
      have ih := tau_lower k
      set y := tau goldenRatio k with hy
      have hy0 : 0 < y := tau_pos hφ k
      set D := goldenRatio ^ (k + 2) - goldenRatio with hD
      have hpow : goldenRatio ^ (k + 1 + 2) - goldenRatio = goldenRatio * D + 1 := by
        have e : goldenRatio ^ (k + 1 + 2) = goldenRatio * goldenRatio ^ (k + 2) := by ring
        rw [hD, e]; linear_combination hsq
      rw [hpow]
      have hD0 : 0 < D := by
        by_contra h
        push_neg at h
        nlinarith
      -- log lower bound
      have hlog : y / (goldenRatio + y) ≤ tau goldenRatio (k + 1) := by
        have h1 : 0 < 1 + y / goldenRatio := by positivity
        have := Real.one_sub_inv_le_log_of_pos h1
        have e : 1 - (1 + y / goldenRatio)⁻¹ = y / (goldenRatio + y) := by field_simp; ring
        simp only [tau]
        rw [e] at this
        exact this
      have hpos : 0 < goldenRatio + y := by positivity
      calc (1 : ℝ) ≤ y / (goldenRatio + y) * (goldenRatio * D + 1) := by
            rw [div_mul_eq_mul_div, le_div_iff₀ hpos]
            nlinarith
        _ ≤ _ := by gcongr


/-! ### Chernoff bound and union bound over the oldest generation -/

lemma wt_full (a b : ℝ) : wt a b (full N M) = a * N + b * M := by simp [wt, full]

lemma wt_anc_le {a b : ℝ} (ha0 : 0 ≤ a) (ha1 : a ≤ 1) (hb0 : 0 ≤ b) (hb1 : b ≤ 1)
    (x : Fin N ⊕ Fin M) : wt a b (anc x) ≤ 1 := by
  cases x <;> simp [wt, anc, ha1, hb1]

lemma wt_nonneg {a b : ℝ} (ha0 : 0 ≤ a) (hb0 : 0 ≤ b) (S : Gen N M) : 0 ≤ wt a b S := by
  unfold wt; positivity

/-- Chernoff bound for one prescribed ancestor `x`. -/
theorem count_single (hN : 0 < N) (hM : 0 < M) {a b lam : ℝ}
    (ha0 : 0 ≤ a) (ha1 : a ≤ 1) (hb0 : 0 ≤ b) (hb1 : b ≤ 1) (hlam : 0 ≤ lam)
    (h1 : a + (M : ℝ) / N * b ≤ lam * a) (h2 : (N : ℝ) / M * a ≤ lam * b)
    (t : ℕ) {θ : ℝ} (hθ : 0 ≤ θ) (hθ1 : (gmap lam)^[t] θ ≤ 1) (x : Fin N ⊕ Fin M) :
    ((univ.filter (fun ω : Ped N M t => desc t ω (anc x) = full N M)).card : ℝ) ≤
      (Fintype.card (Ped N M t) : ℝ) * Real.exp (1 - θ * (a * N + b * M)) := by
  set E := univ.filter (fun ω : Ped N M t => desc t ω (anc x) = full N M) with hE
  have hmain := ped_mgf hN hM ha0 ha1 hb0 hb1 hlam h1 h2 t hθ (anc x)
  have h3 : (E.card : ℝ) * Real.exp (θ * (a * N + b * M)) ≤
      ∑ ω : Ped N M t, Real.exp (θ * wt a b (desc t ω (anc x))) := by
    calc (E.card : ℝ) * Real.exp (θ * (a * N + b * M))
        = ∑ ω ∈ E, Real.exp (θ * wt a b (desc t ω (anc x))) := by
          rw [Finset.sum_congr rfl (g := fun _ => Real.exp (θ * (a * N + b * M)))]
          · simp
          · intro ω hω
            rw [hE, mem_filter] at hω
            rw [hω.2, wt_full]
      _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _)
            (fun _ _ _ => (Real.exp_pos _).le)
  have h4 : Real.exp ((gmap lam)^[t] θ * wt a b (anc x)) ≤ Real.exp 1 := by
    apply Real.exp_le_exp.2
    have h5 := wt_anc_le ha0 ha1 hb0 hb1 x
    have h6 := wt_nonneg ha0 hb0 (anc x : Gen N M)
    have h7 := gmap_iter_nonneg hlam hθ t
    nlinarith
  have h8 : (E.card : ℝ) * Real.exp (θ * (a * N + b * M)) ≤
      (Fintype.card (Ped N M t) : ℝ) * Real.exp 1 :=
    h3.trans (hmain.trans (by gcongr))
  rw [Real.exp_sub, ← mul_div_assoc, le_div_iff₀ (Real.exp_pos _)]
  exact h8

/-- Union bound over the oldest generation. -/
theorem count_ua (hN : 0 < N) (hM : 0 < M) {a b lam : ℝ}
    (ha0 : 0 ≤ a) (ha1 : a ≤ 1) (hb0 : 0 ≤ b) (hb1 : b ≤ 1) (hlam : 0 ≤ lam)
    (h1 : a + (M : ℝ) / N * b ≤ lam * a) (h2 : (N : ℝ) / M * a ≤ lam * b)
    (t : ℕ) {θ : ℝ} (hθ : 0 ≤ θ) (hθ1 : (gmap lam)^[t] θ ≤ 1) :
    ((univ.filter (fun ω : Ped N M t => HasUA ω)).card : ℝ) ≤
      ((N : ℝ) + M) * (Fintype.card (Ped N M t) : ℝ) * Real.exp (1 - θ * (a * N + b * M)) := by
  have hsub : (univ.filter (fun ω : Ped N M t => HasUA ω)) ⊆
      (univ : Finset (Fin N ⊕ Fin M)).biUnion
        (fun x => univ.filter (fun ω : Ped N M t => desc t ω (anc x) = full N M)) := by
    intro ω hω
    obtain ⟨x, hx⟩ := (mem_filter.1 hω).2
    exact mem_biUnion.2 ⟨x, mem_univ _, mem_filter.2 ⟨mem_univ _, hx⟩⟩
  calc ((univ.filter (fun ω : Ped N M t => HasUA ω)).card : ℝ)
      ≤ (((univ : Finset (Fin N ⊕ Fin M)).biUnion
        (fun x => univ.filter (fun ω : Ped N M t => desc t ω (anc x) = full N M))).card : ℝ) := by
          exact_mod_cast Finset.card_le_card hsub
    _ ≤ ∑ x : Fin N ⊕ Fin M,
          ((univ.filter (fun ω : Ped N M t => desc t ω (anc x) = full N M)).card : ℝ) := by
          exact_mod_cast Finset.card_biUnion_le
    _ ≤ ∑ x : Fin N ⊕ Fin M,
          (Fintype.card (Ped N M t) : ℝ) * Real.exp (1 - θ * (a * N + b * M)) :=
          Finset.sum_le_sum fun x _ => count_single hN hM ha0 ha1 hb0 hb1 hlam h1 h2 t hθ hθ1 x
    _ = _ := by
          simp only [Finset.sum_const, Finset.card_univ, Fintype.card_sum, Fintype.card_fin,
            nsmul_eq_mul]
          push_cast; ring


/-! ### Theorem L -/

open Real in
lemma tau_ge_inv (t : ℕ) : 1 / goldenRatio ^ (t + 2) ≤ tau goldenRatio t := by
  have hφ := Real.goldenRatio_pos
  have h := tau_lower t
  have hy := tau_pos hφ t
  rw [div_le_iff₀ (by positivity)]
  have : goldenRatio ^ (t + 2) - goldenRatio ≤ goldenRatio ^ (t + 2) := by linarith
  nlinarith

/-- Algebra of the weights, for an abstract `g` with `g > 0`, `g^2 = g + 1`. -/
lemma weights_ok {N M : ℕ} (hN : 0 < N) (hM : 0 < M) {g : ℝ} (hg : 0 < g) (hsq : g ^ 2 = g + 1) :
    ∃ κ b : ℝ, 0 < κ ∧ κ ≤ 1 ∧ 0 ≤ b ∧ b ≤ 1 ∧ κ + (M : ℝ) / N * b ≤ g * κ ∧
      (N : ℝ) / M * κ ≤ g * b ∧ κ * N + b * M = κ * N * g ∧ min (N : ℝ) (g * M) = κ * N := by
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hMr : (0 : ℝ) < M := by exact_mod_cast hM
  set κ : ℝ := min 1 (g * M / N) with hκ
  have hκ0 : 0 < κ := lt_min one_pos (by positivity)
  have hκ1 : κ ≤ 1 := min_le_left _ _
  have hκ2 : κ ≤ g * M / N := min_le_right _ _
  set b : ℝ := κ * N / (g * M) with hb
  have hb0 : 0 ≤ b := by positivity
  have hb1 : b ≤ 1 := by
    rw [hb, div_le_one (by positivity)]
    rw [le_div_iff₀ hNr] at hκ2
    nlinarith
  have hMb : (M : ℝ) / N * b = κ / g := by rw [hb]; field_simp
  refine ⟨κ, b, hκ0, hκ1, hb0, hb1, ?_, ?_, ?_, ?_⟩
  · rw [hMb]
    have : κ / g = κ * (g - 1) := by
      field_simp; nlinarith [hsq]
    rw [this]; nlinarith
  · have : g * b = (N : ℝ) / M * κ := by rw [hb]; field_simp
    rw [this]
  · rw [hb]; field_simp; nlinarith [hsq]
  · rcases le_total 1 (g * M / N) with h | h
    · have e : κ = 1 := min_eq_left h
      rw [e, one_mul]; apply min_eq_left; rwa [le_div_iff₀ hNr, one_mul] at h
    · have e : κ = g * M / N := min_eq_right h
      rw [e, div_mul_cancel₀ _ hNr.ne']; apply min_eq_right; rwa [div_le_iff₀ hNr, one_mul] at h

open Real in
/-- **Theorem L (finite-`N` lower bound for `T_MRCA`).**
For every `N, M ≥ 1` (N females, M males), every depth `t`, the proportion of pedigrees of depth `t`
(uniform over all parent choices) having an individual of the oldest generation who is an ancestor
of everybody present satisfies
`P(T_MRCA ≤ t) ≤ (N+M) · exp(1 - min(N, φ M) / φ^(t+1))`, `φ` the golden ratio. -/
theorem theoremL (hN : 0 < N) (hM : 0 < M) (t : ℕ) :
    ((univ.filter (fun ω : Ped N M t => HasUA ω)).card : ℝ) / (Fintype.card (Ped N M t) : ℝ) ≤
      ((N : ℝ) + M) * Real.exp (1 - min (N : ℝ) (goldenRatio * M) / goldenRatio ^ (t + 1)) := by
  have hφ := Real.goldenRatio_pos
  have hsq := Real.goldenRatio_sq
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hMr : (0 : ℝ) < M := by exact_mod_cast hM
  have hθ := (tau_pos hφ t).le
  have hθ1 : (gmap goldenRatio)^[t] (tau goldenRatio t) ≤ 1 := (gmap_iter_tau hφ t).le
  have hτ := tau_ge_inv t
  have hcard : (0 : ℝ) < (Fintype.card (Ped N M t) : ℝ) := by
    rw [card_ped_real, card_layer]; positivity
  obtain ⟨κ, b, hκ0, hκ1, hb0, hb1, h1, h2, hW, hmin⟩ := weights_ok hN hM hφ hsq
  have key := count_ua hN hM hκ0.le hκ1 hb0 hb1 hφ.le h1 h2 t hθ hθ1
  rw [div_le_iff₀ hcard]
  refine key.trans ?_
  generalize goldenRatio = g at *
  have hexp : min (N : ℝ) (g * M) / g ^ (t + 1) ≤ tau g t * (κ * N + b * M) := by
    rw [hmin, hW]
    have hpow : g ^ (t + 2) = g ^ (t + 1) * g := by ring
    have : 1 / g ^ (t + 2) * (κ * N * g) = κ * N / g ^ (t + 1) := by
      rw [hpow]; field_simp
    rw [← this]
    gcongr
  have : Real.exp (1 - tau g t * (κ * N + b * M)) ≤
      Real.exp (1 - min (N : ℝ) (g * M) / g ^ (t + 1)) :=
    Real.exp_le_exp.2 (by linarith)
  calc _ ≤ ((N : ℝ) + M) * (Fintype.card (Ped N M t) : ℝ) *
        Real.exp (1 - min (N : ℝ) (g * M) / g ^ (t + 1)) := by gcongr
    _ = _ := by ring


/-! ### Corollary: no common ancestor before `(1-ε) log_φ N` -/

lemma min_eq_kappa {N M : ℕ} (hN : 0 < N) (g : ℝ) :
    min (N : ℝ) (g * M) = min 1 (g * M / N) * N := by
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  rcases le_total 1 (g * M / N) with h | h
  · rw [min_eq_left h, one_mul]; apply min_eq_left; rwa [le_div_iff₀ hNr, one_mul] at h
  · rw [min_eq_right h, div_mul_cancel₀ _ hNr.ne']; apply min_eq_right
    rwa [div_le_iff₀ hNr, one_mul] at h

open Real in
/-- `φ^t ≤ N^(1-ε)` when `t ≤ (1-ε) log_φ N`. -/
lemma phi_pow_le {N : ℕ} (hN : 0 < N) {ε : ℝ} (t : ℕ)
    (ht : (t : ℝ) ≤ (1 - ε) * Real.logb goldenRatio N) :
    goldenRatio ^ t ≤ (N : ℝ) ^ (1 - ε) := by
  have hφ := Real.goldenRatio_pos
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  calc goldenRatio ^ t = goldenRatio ^ (t : ℝ) := (Real.rpow_natCast _ _).symm
    _ ≤ goldenRatio ^ ((1 - ε) * Real.logb goldenRatio N) :=
        Real.rpow_le_rpow_of_exponent_le Real.one_lt_goldenRatio.le ht
    _ = (N : ℝ) ^ (1 - ε) := by
        rw [mul_comm, Real.rpow_mul hφ.le, Real.rpow_logb hφ Real.one_lt_goldenRatio.ne' hNr]

open Real in
theorem theoremL_cor (hN : 0 < N) (hM : 0 < M) {ε : ℝ} (t : ℕ)
    (ht : (t : ℝ) ≤ (1 - ε) * Real.logb goldenRatio N) :
    ((univ.filter (fun ω : Ped N M t => HasUA ω)).card : ℝ) / (Fintype.card (Ped N M t) : ℝ) ≤
      ((N : ℝ) + M) *
        Real.exp (1 - min 1 (goldenRatio * M / N) * (N : ℝ) ^ ε / goldenRatio) := by
  refine (theoremL hN hM t).trans ?_
  have hφ := Real.goldenRatio_pos
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hκ0 : 0 < min 1 (goldenRatio * (M : ℝ) / N) :=
    lt_min one_pos (by have : (0 : ℝ) < M := by exact_mod_cast hM
                       positivity)
  have hp := phi_pow_le hN t ht
  have hrw : (N : ℝ) ^ ε = N / (N : ℝ) ^ (1 - ε) := by
    rw [eq_div_iff (by positivity), ← Real.rpow_add hNr]; simp
  have : min 1 (goldenRatio * (M : ℝ) / N) * (N : ℝ) ^ ε / goldenRatio ≤
      min (N : ℝ) (goldenRatio * M) / goldenRatio ^ (t + 1) := by
    rw [min_eq_kappa hN, hrw, pow_succ]
    rw [show min 1 (goldenRatio * (M : ℝ) / N) * ((N : ℝ) / (N : ℝ) ^ (1 - ε)) / goldenRatio
        = min 1 (goldenRatio * (M : ℝ) / N) * N / ((N : ℝ) ^ (1 - ε) * goldenRatio) by
          field_simp]
    apply div_le_div_of_nonneg_left (by positivity) (by positivity)
    exact mul_le_mul_of_nonneg_right hp hφ.le
  gcongr


/-! ### The limit statement -/

open Filter Topology Real in
lemma poly_exp_tendsto (c ε : ℝ) (hc : 0 < c) (hε : 0 < ε) :
    Tendsto (fun N : ℕ => (N : ℝ) * Real.exp (-c * (N : ℝ) ^ ε)) atTop (𝓝 0) := by
  have h1 := tendsto_rpow_mul_exp_neg_mul_atTop_nhds_zero (1 / ε) c hc
  have h2 : Tendsto (fun N : ℕ => (N : ℝ) ^ ε) atTop atTop :=
    (tendsto_rpow_atTop hε).comp tendsto_natCast_atTop_atTop
  refine (h1.comp h2).congr' ?_
  filter_upwards [eventually_ge_atTop 0] with N _
  simp only [Function.comp]
  rw [← Real.rpow_mul (Nat.cast_nonneg N)]
  rw [mul_comm ε, one_div, inv_mul_cancel₀ hε.ne', Real.rpow_one]


/-- probability that a uniform random depth-`t` pedigree has a universal ancestor
(`P(T_MRCA ≤ t)`). -/
noncomputable def probUA (N M t : ℕ) : ℝ :=
  ((univ.filter (fun ω : Ped N M t => HasUA ω)).card : ℝ) / (Fintype.card (Ped N M t) : ℝ)

lemma probUA_nonneg (N M t : ℕ) : 0 ≤ probUA N M t := by unfold probUA; positivity

open Filter Topology Real in
/-- **Theorem L, asymptotic form.** For a fixed sex ratio `ρ > 0` (`M = ⌈ρ N⌉`) and `0 < ε ≤ 1`:
`P(T_MRCA ≤ ⌊(1-ε) log_φ N⌋) → 0` as `N → ∞`. -/
theorem probUA_tendsto_zero {ρ ε : ℝ} (hρ : 0 < ρ) (hε : 0 < ε) (hε1 : ε ≤ 1) :
    Tendsto (fun N : ℕ => probUA N ⌈ρ * N⌉₊ ⌊(1 - ε) * Real.logb goldenRatio N⌋₊) atTop (𝓝 0) := by
  have hφ := Real.goldenRatio_pos
  set κ₀ : ℝ := min 1 (goldenRatio * ρ) with hκ₀
  have hκ₀pos : 0 < κ₀ := lt_min one_pos (by positivity)
  have hlim : Tendsto (fun N : ℕ => ((2 + ρ) * Real.exp 1) *
      ((N : ℝ) * Real.exp (-(κ₀ / goldenRatio) * (N : ℝ) ^ ε))) atTop (𝓝 0) := by
    simpa using (poly_exp_tendsto (κ₀ / goldenRatio) ε (by positivity) hε).const_mul
      ((2 + ρ) * Real.exp 1)
  refine squeeze_zero' (Eventually.of_forall fun N => probUA_nonneg _ _ _) ?_ hlim
  filter_upwards [eventually_ge_atTop 1] with N hN1
  have hN : 0 < N := hN1
  have hNr : (1 : ℝ) ≤ N := by exact_mod_cast hN1
  have hMge : ρ * N ≤ (⌈ρ * N⌉₊ : ℝ) := Nat.le_ceil _
  have hMlt : (⌈ρ * N⌉₊ : ℝ) < ρ * N + 1 := Nat.ceil_lt_add_one (by positivity)
  have hM : 0 < ⌈ρ * N⌉₊ := Nat.ceil_pos.2 (by positivity)
  have hlog : 0 ≤ Real.logb goldenRatio N :=
    Real.logb_nonneg Real.one_lt_goldenRatio hNr
  have ht : ((⌊(1 - ε) * Real.logb goldenRatio N⌋₊ : ℕ) : ℝ) ≤ (1 - ε) * Real.logb goldenRatio N :=
    Nat.floor_le (mul_nonneg (by linarith) hlog)
  have key := theoremL_cor hN hM _ ht
  unfold probUA
  refine key.trans ?_
  have hκ : κ₀ ≤ min 1 (goldenRatio * (⌈ρ * N⌉₊ : ℝ) / N) := by
    apply min_le_min le_rfl
    rw [le_div_iff₀ (by positivity)]
    nlinarith
  have hx : 0 ≤ (N : ℝ) ^ ε := by positivity
  have h1 : Real.exp (1 - min 1 (goldenRatio * (⌈ρ * N⌉₊ : ℝ) / N) * (N : ℝ) ^ ε / goldenRatio) ≤
      Real.exp 1 * Real.exp (-(κ₀ / goldenRatio) * (N : ℝ) ^ ε) := by
    rw [← Real.exp_add]
    apply Real.exp_le_exp.2
    have : κ₀ * (N : ℝ) ^ ε ≤ min 1 (goldenRatio * (⌈ρ * N⌉₊ : ℝ) / N) * (N : ℝ) ^ ε :=
      mul_le_mul_of_nonneg_right hκ hx
    have e : -(κ₀ / goldenRatio) * (N : ℝ) ^ ε = -(κ₀ * (N : ℝ) ^ ε / goldenRatio) := by ring
    rw [e]
    have : κ₀ * (N : ℝ) ^ ε / goldenRatio ≤
        min 1 (goldenRatio * (⌈ρ * N⌉₊ : ℝ) / N) * (N : ℝ) ^ ε / goldenRatio :=
      div_le_div_of_nonneg_right this hφ.le
    linarith
  calc _ ≤ ((N : ℝ) + ⌈ρ * N⌉₊) * (Real.exp 1 * Real.exp (-(κ₀ / goldenRatio) * (N : ℝ) ^ ε)) := by
        gcongr
    _ ≤ ((2 + ρ) * N) * (Real.exp 1 * Real.exp (-(κ₀ / goldenRatio) * (N : ℝ) ^ ε)) := by
        gcongr
        nlinarith
    _ = _ := by ring


/-- Monotonicity of `P(T_MRCA ≤ t)` in `t` (probability level of (M1)). -/
theorem probUA_succ_ge (hN : 0 < N) (hM : 0 < M) (t : ℕ) :
    probUA N M t ≤ probUA N M (t + 1) := by
  have hL : (0 : ℝ) < Fintype.card (Layer N M) := by
    rw [card_layer]; have : (0 : ℝ) < N := by exact_mod_cast hN
    have : (0 : ℝ) < M := by exact_mod_cast hM
    positivity
  have hcard : (0 : ℝ) < Fintype.card (Ped N M t) := by
    rw [card_ped_real]; positivity
  have hc : ∀ s, ((univ.filter (fun ω : Ped N M s => HasUA ω)).card : ℝ) =
      ∑ ω : Ped N M s, if HasUA ω then (1 : ℝ) else 0 := by
    intro s; rw [Finset.sum_boole]
  unfold probUA
  rw [div_le_div_iff₀ hcard (by rw [card_ped_real]; positivity), hc, hc, sum_ped_succ,
    card_ped_real, card_ped_real, pow_succ]
  have h1 : ∀ ω₀ : Layer N M, ∑ ω : Ped N M t, (if HasUA ω then (1 : ℝ) else 0) ≤
      ∑ ω : Ped N M t, (if HasUA (Fin.cons ω₀ ω : Ped N M (t + 1)) then (1 : ℝ) else 0) := by
    intro ω₀
    refine Finset.sum_le_sum fun ω _ => ?_
    by_cases h : HasUA ω
    · simp [h, HasUA.cons ω₀ h]
    · simp only [h, if_false]; split_ifs <;> norm_num
  have h2 : (Fintype.card (Layer N M) : ℝ) * ∑ ω : Ped N M t, (if HasUA ω then (1 : ℝ) else 0) ≤
      ∑ ω₀ : Layer N M, ∑ ω : Ped N M t, (if HasUA (Fin.cons ω₀ ω : Ped N M (t + 1)) then (1 : ℝ) else 0) := by
    calc _ = ∑ _ω₀ : Layer N M, ∑ ω : Ped N M t, (if HasUA ω then (1 : ℝ) else 0) := by simp
      _ ≤ _ := Finset.sum_le_sum fun ω₀ _ => h1 ω₀
  have h3 : (0 : ℝ) ≤ (Fintype.card (Layer N M) : ℝ) ^ t := by positivity
  nlinarith [h2]

theorem probUA_mono (hN : 0 < N) (hM : 0 < M) {t t' : ℕ} (h : t ≤ t') :
    probUA N M t ≤ probUA N M t' := by
  induction h with
  | refl => exact le_rfl
  | step _ ih => exact ih.trans (probUA_succ_ge hN hM _)

end Ouroboros.Bees.Pedigree
