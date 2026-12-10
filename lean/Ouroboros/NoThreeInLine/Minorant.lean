import Ouroboros.NoThreeInLine.TheoremH
/-!
# Effective Theorem H: the discrete Fejér minorant (SCHOLAR T032 §C), formalized by HERETIC T035

Everything except two concrete, named statements about one explicit genus-1 curve family is proved here.

Setting. `G p = (ZMod p)³`, `dot h x = h₁x₁ + h₂x₂ + h₃x₃`, `e t = ZMod.stdAddChar t = exp(2πi t/p)`.
`E* = curveE p k₁ k₂ = {(X₁, Y₁, X₂) : X₁Y₁ = k₁, X₂(X₁ + Y₁ - X₂) = k₂}`: a point of `H_{k₁}` and a point of `H_{k₂}`
whose coordinate sums agree mod `p`. `QA` (from `TheoremH`) counts those whose sums agree in `ℤ`.

## Part 1: the abstract minorant (unconditional)
* `sum_e_dot` : orthogonality, `Σ_h e(h·x) = p³ [x = 0]`.
* `key_identity` : `p³ Σ_{P ∈ E} N(P) = Σ_h |Â(h)|² e(h·c) S_E(-h)` with `N(P) = #{(a,b) ∈ A² : a - b = P - c}`.
* `parseval` : `Σ_h |Â(h)|² = p³ |A|`.
* `minorant` / `minorant_good` : if `|S_E(h)| ≤ B` for all `h ≠ 0`, then
  `|A|²|E| - B(p³|A| - |A|²) ≤ p³ |A| · #{P ∈ E : P - c ∈ A - A}`.

## Part 2: the kernel and no wrap-around (unconditional)
* `box m = {u ∈ [0,2m]³ : u₃ ≤ u₁ + u₂ ≤ u₃ + 2m}` (the region `|tᵢ| ≤ m, |t₁+t₂-t₃| ≤ m`, shifted);
  `card_box` : `3 |box m| ≥ 3N³ - (N-1)N(N+1) = 2N³ + N`, `N = 2m + 1` (corner count `six_mul_card_corner`).
* `Aker p` = its image in `G p` with `m = ⌊(p-3)/4⌋`, `ctr p = ((p-1)/2, (p-1)/2, (p-1)/2)`.
* `good_region` / `good_vals` : a covered point has representatives in `[1, p-2]` with `1 ≤ x + y - z ≤ p - 2`.
* `card_good_le_QA` : covered points of `E*` inject into the coincident pairs counted by `QA`.

## Part 3: the named hypotheses and the conclusions
* `WeilH p k₁ k₂` : `∀ h ≠ 0, ‖Σ_{P ∈ E*} e(h·P)‖ ≤ 8√p` (Bombieri–Weil for the genus-1 curve; NOT proved).
* `HasseH p k₁ k₂` : `p - 3 - 2√p ≤ |E*|` (Hasse; NOT proved).
* `QA_effective` : for every odd prime, `12 p³ QA ≥ (p-4)³(p - 3 + 6√p) - 96√p p³` (`QA ≳ p/12 - 8√p`).
* `hyp_pair_not_noThree_effective` : for every prime `p ≥ 9689` and `k₁ ≠ k₂`, under `WeilH ∧ HasseH`,
  `QA > 2` and `H_{k₁} ∪ H_{k₂}` is NOT no-three-in-line.
* `hyp_pair_not_noThree_sharp` : the same for every prime `p ≥ 8281`, via `QA > 0` (SKEPTIC T034,
  `ThmH.not_noThree_of_QA_pos`).
* `tripleCount_effective` : with the hypotheses also for `(-k₁, -k₂)`, `T(S) ≳ p/24 - 4√p`.

Primes `p < 8281` are NOT covered here (SCHOLAR's exhaustive scan `work/scholar_T027_window.c` covers them).
-/

namespace Ouroboros.NoThree
namespace Minorant
open Finset ComplexConjugate

abbrev G (p : ℕ) := ZMod p × ZMod p × ZMod p

/-- The dot product on `(ZMod p)³`. -/
def dot {p : ℕ} (h x : G p) : ZMod p := h.1 * x.1 + h.2.1 * x.2.1 + h.2.2 * x.2.2

/-- `e_p(t) = exp(2πi t / p)`, Mathlib's standard additive character of `ZMod p`. -/
noncomputable def e {p : ℕ} [NeZero p] (t : ZMod p) : ℂ := ZMod.stdAddChar t

variable {p : ℕ}

lemma dot_sub (h x y : G p) : dot h (x - y) = dot h x - dot h y := by
  simp only [dot, Prod.fst_sub, Prod.snd_sub]; ring
lemma dot_add (h x y : G p) : dot h (x + y) = dot h x + dot h y := by
  simp only [dot, Prod.fst_add, Prod.snd_add]; ring
lemma dot_neg_left (h x : G p) : dot (-h) x = - dot h x := by
  simp only [dot, Prod.fst_neg, Prod.snd_neg]; ring
lemma dot_zero_left (x : G p) : dot 0 x = 0 := by simp [dot]

variable [NeZero p]

lemma e_add (a b : ZMod p) : e (a + b) = e a * e b := AddChar.map_add_eq_mul (ZMod.stdAddChar) _ _
lemma e_zero : e (0 : ZMod p) = 1 := AddChar.map_zero_eq_one (ZMod.stdAddChar)
lemma e_neg (a : ZMod p) : e (-a) = conj (e a) := by
  unfold e; exact AddChar.map_neg_eq_conj (ZMod.stdAddChar) a
lemma norm_e (a : ZMod p) : ‖e a‖ = 1 := by
  unfold e; exact AddChar.norm_apply (ZMod.stdAddChar) a

lemma sum_e_mul (x : ZMod p) : ∑ h : ZMod p, e (h * x) = if x = 0 then (p : ℂ) else 0 := by
  have := AddChar.sum_mulShift (ψ := (ZMod.stdAddChar : AddChar (ZMod p) ℂ)) x
    (ZMod.isPrimitive_stdAddChar p)
  simpa [e, ZMod.card] using this

/-- **Orthogonality on `(ZMod p)³`.** -/
lemma sum_e_dot (x : G p) : ∑ h : G p, e (dot h x) = if x = 0 then (p : ℂ) ^ 3 else 0 := by
  have hsplit : ∀ h : G p, e (dot h x) = e (h.1 * x.1) * (e (h.2.1 * x.2.1) * e (h.2.2 * x.2.2)) := by
    intro h; simp only [dot, e_add, mul_assoc]
  have hprod : ∑ h : G p, e (dot h x) =
      (∑ a : ZMod p, e (a * x.1)) * ((∑ b : ZMod p, e (b * x.2.1)) * (∑ c : ZMod p, e (c * x.2.2))) := by
    simp_rw [hsplit]
    rw [Finset.sum_mul_sum, Finset.sum_mul_sum, Fintype.sum_prod_type]
    simp only [Fintype.sum_prod_type, Finset.mul_sum]
  rw [hprod, sum_e_mul, sum_e_mul, sum_e_mul]
  obtain ⟨x1, x2, x3⟩ := x
  simp only [Prod.mk_eq_zero]
  split_ifs <;> simp_all <;> ring

/-- The (unnormalized) Fourier coefficient `Σ_{x ∈ X} e(h·x)` of a finset `X ⊆ (ZMod p)³`. -/
noncomputable def fc (X : Finset (G p)) (h : G p) : ℂ := ∑ x ∈ X, e (dot h x)

/-- `N(P) = #{(a, b) ∈ A × A : a - b = P - c}`: `|A| ·` the autocorrelation kernel, centred at `c`. -/
noncomputable def cnt (A : Finset (G p)) (c P : G p) : ℕ := by
  classical
  exact ((A ×ˢ A).filter (fun ab => ab.1 - ab.2 = P - c)).card

lemma e_sub (a b : ZMod p) : e (a - b) = e a * conj (e b) := by
  rw [sub_eq_add_neg, e_add, e_neg]

lemma conj_fc (X : Finset (G p)) (h : G p) : conj (fc X h) = ∑ x ∈ X, conj (e (dot h x)) := by
  unfold fc; rw [map_sum]

lemma fc_neg (X : Finset (G p)) (h : G p) : fc X (-h) = ∑ x ∈ X, conj (e (dot h x)) := by
  unfold fc
  apply Finset.sum_congr rfl
  intro x _
  rw [dot_neg_left, e_neg]

/-- **The Fourier identity behind the minorant.** -/
lemma key_identity (A E : Finset (G p)) (c : G p) :
    (p : ℂ) ^ 3 * ∑ P ∈ E, (cnt A c P : ℂ) =
      ∑ h : G p, fc A h * conj (fc A h) * e (dot h c) * fc E (-h) := by
  classical
  have h1 : ∀ P, (p : ℂ) ^ 3 * (cnt A c P : ℂ) =
      ∑ ab ∈ A ×ˢ A, ∑ h : G p, e (dot h (ab.1 - ab.2 + c - P)) := by
    intro P
    unfold cnt
    rw [Finset.card_filter, Nat.cast_sum, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro ab _
    rw [sum_e_dot]
    have hiff : (ab.1 - ab.2 + c - P = 0) ↔ (ab.1 - ab.2 = P - c) := by
      constructor
      · intro h; rw [← sub_eq_zero, ← h]; abel
      · intro h; rw [h]; abel
    by_cases hh : ab.1 - ab.2 = P - c
    · simp [hh]
    · simp [hh, mt hiff.mp hh]
  rw [Finset.mul_sum]
  simp_rw [h1]
  calc ∑ P ∈ E, ∑ ab ∈ A ×ˢ A, ∑ h : G p, e (dot h (ab.1 - ab.2 + c - P))
      = ∑ P ∈ E, ∑ h : G p, ∑ ab ∈ A ×ˢ A, e (dot h (ab.1 - ab.2 + c - P)) := by
        apply Finset.sum_congr rfl; intro P _; exact Finset.sum_comm
    _ = ∑ h : G p, ∑ P ∈ E, ∑ ab ∈ A ×ˢ A, e (dot h (ab.1 - ab.2 + c - P)) := Finset.sum_comm
    _ = _ := by
        apply Finset.sum_congr rfl
        intro h _
        rw [conj_fc, fc_neg]
        unfold fc
        rw [Finset.sum_mul_sum]
        simp only [Finset.sum_mul, Finset.mul_sum]
        simp_rw [Finset.sum_product]
        apply Finset.sum_congr rfl; intro P _
        apply Finset.sum_congr rfl; intro a _
        apply Finset.sum_congr rfl; intro b _
        rw [dot_sub, dot_add, dot_sub, e_sub, e_add, e_sub]

omit [NeZero p] in
lemma cnt_self (A : Finset (G p)) (c : G p) : cnt A c c = A.card := by
  classical
  unfold cnt
  rw [← Finset.diag_card (s := A)]
  congr 1
  ext ab
  simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_diag, sub_self, sub_eq_zero]
  constructor
  · rintro ⟨⟨h1, _⟩, h3⟩; exact ⟨h1, h3⟩
  · rintro ⟨h1, h3⟩; exact ⟨⟨h1, h3 ▸ h1⟩, h3⟩

lemma fc_zero (X : Finset (G p)) : fc X 0 = X.card := by
  simp [fc, dot_zero_left, e_zero]

lemma fc_mul_conj (X : Finset (G p)) (h : G p) : fc X h * conj (fc X h) = ((‖fc X h‖ ^ 2 : ℝ) : ℂ) := by
  rw [Complex.mul_conj']; push_cast; rfl

/-- **Parseval** for a finset: `Σ_h |Σ_{a ∈ A} e(h·a)|² = p³ |A|`. -/
lemma parseval (A : Finset (G p)) (c : G p) : ∑ h : G p, ‖fc A h‖ ^ 2 = (p : ℝ) ^ 3 * A.card := by
  have hk := key_identity A {c} c
  rw [Finset.sum_singleton, cnt_self] at hk
  have : ∀ h : G p, fc A h * conj (fc A h) * e (dot h c) * fc {c} (-h) = ((‖fc A h‖ ^ 2 : ℝ) : ℂ) := by
    intro h
    rw [fc_mul_conj, fc_neg, Finset.sum_singleton, mul_assoc, Complex.mul_conj', norm_e]
    simp
  simp_rw [this] at hk
  exact_mod_cast hk.symm

/-- **The discrete Fejér minorant (abstract form).** For finsets `A, E ⊆ (ZMod p)³`, a centre `c`, and a bound
`‖Σ_{P ∈ E} e(h·P)‖ ≤ B` for every `h ≠ 0`:
`|A|² |E| - B (p³ |A| - |A|²) ≤ p³ Σ_{P ∈ E} #{(a, b) ∈ A² : a - b = P - c}`. -/
theorem minorant (A E : Finset (G p)) (c : G p) (B : ℝ) (hS : ∀ h : G p, h ≠ 0 → ‖fc E h‖ ≤ B) :
    (A.card : ℝ) ^ 2 * E.card - B * ((p : ℝ) ^ 3 * A.card - (A.card : ℝ) ^ 2) ≤
      (p : ℝ) ^ 3 * ∑ P ∈ E, (cnt A c P : ℝ) := by
  classical
  set F : G p → ℂ := fun h => fc A h * conj (fc A h) * e (dot h c) * fc E (-h) with hF
  have hk : (((p : ℝ) ^ 3 * ∑ P ∈ E, (cnt A c P : ℝ) : ℝ) : ℂ) = F 0 + ∑ h ∈ Finset.univ.erase 0, F h := by
    rw [Finset.add_sum_erase _ _ (Finset.mem_univ _)]
    push_cast
    exact key_identity A E c
  have hF0 : F 0 = (((A.card : ℝ) ^ 2 * E.card : ℝ) : ℂ) := by
    simp only [hF, neg_zero, fc_zero, dot_zero_left, e_zero, map_natCast]
    push_cast; ring
  have hnorm : ∀ h ∈ Finset.univ.erase (0 : G p), ‖F h‖ ≤ ‖fc A h‖ ^ 2 * B := by
    intro h hh
    have hh0 : h ≠ 0 := Finset.ne_of_mem_erase hh
    simp only [hF, norm_mul, norm_e, RCLike.norm_conj, mul_one]
    have := hS (-h) (neg_ne_zero.mpr hh0)
    have h2 : ‖fc A h‖ * ‖fc A h‖ = ‖fc A h‖ ^ 2 := by ring
    rw [h2]
    exact mul_le_mul_of_nonneg_left this (by positivity)
  have hpars := parseval A c
  rw [← Finset.add_sum_erase _ _ (Finset.mem_univ (0 : G p)), fc_zero] at hpars
  simp only [Complex.norm_natCast] at hpars
  have hrest : ‖∑ h ∈ Finset.univ.erase 0, F h‖ ≤ B * ((p : ℝ) ^ 3 * A.card - (A.card : ℝ) ^ 2) := by
    calc ‖∑ h ∈ Finset.univ.erase 0, F h‖ ≤ ∑ h ∈ Finset.univ.erase 0, ‖F h‖ := norm_sum_le _ _
      _ ≤ ∑ h ∈ Finset.univ.erase 0, ‖fc A h‖ ^ 2 * B := Finset.sum_le_sum hnorm
      _ = B * ((p : ℝ) ^ 3 * A.card - (A.card : ℝ) ^ 2) := by
        have : ∑ h ∈ Finset.univ.erase (0 : G p), ‖fc A h‖ ^ 2 = (p : ℝ) ^ 3 * A.card - (A.card : ℝ) ^ 2 := by
          linarith
        rw [← Finset.sum_mul, this, mul_comm]
  have hre := congrArg Complex.re hk
  rw [Complex.ofReal_re, Complex.add_re, hF0, Complex.ofReal_re] at hre
  have := Complex.abs_re_le_norm (∑ h ∈ Finset.univ.erase 0, F h)
  have := neg_abs_le (∑ h ∈ Finset.univ.erase 0, F h).re
  linarith

/-- `P` is *covered* by the kernel: `P - c ∈ A - A`. -/
def Good (A : Finset (G p)) (c P : G p) : Prop := ∃ a ∈ A, ∃ b ∈ A, a - b = P - c

instance (A : Finset (G p)) (c : G p) : DecidablePred (Good A c) := fun _ => by
  unfold Good; infer_instance

omit [NeZero p] in
lemma cnt_le_card (A : Finset (G p)) (c P : G p) : cnt A c P ≤ A.card := by
  classical
  unfold cnt
  calc ((A ×ˢ A).filter (fun ab => ab.1 - ab.2 = P - c)).card
      ≤ (((A ×ˢ A).filter (fun ab => ab.1 - ab.2 = P - c)).image Prod.fst).card := by
        apply le_of_eq; symm
        apply Finset.card_image_of_injOn
        intro x hx y hy hxy
        simp only [Finset.coe_filter, Finset.mem_product, Set.mem_ofPred_eq] at hx hy
        have h2 : x.2 = y.2 := by
          have e1 := hx.2; have e2 := hy.2
          rw [hxy] at e1
          have := e1.trans e2.symm
          exact (sub_right_inj).mp this
        exact Prod.ext hxy h2
    _ ≤ A.card := by
        apply Finset.card_le_card
        intro a ha
        simp only [Finset.mem_image, Finset.mem_filter, Finset.mem_product] at ha
        obtain ⟨x, ⟨⟨hx, _⟩, _⟩, rfl⟩ := ha
        exact hx

omit [NeZero p] in
lemma cnt_eq_zero (A : Finset (G p)) (c P : G p) (h : ¬ Good A c P) : cnt A c P = 0 := by
  classical
  unfold cnt
  rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
  intro ab hab hab'
  rw [Finset.mem_product] at hab
  exact h ⟨ab.1, hab.1, ab.2, hab.2, hab'⟩

/-- **Minorant, counted on covered points.** -/
theorem minorant_good (A E : Finset (G p)) (c : G p) (B : ℝ) (hS : ∀ h : G p, h ≠ 0 → ‖fc E h‖ ≤ B) :
    (A.card : ℝ) ^ 2 * E.card - B * ((p : ℝ) ^ 3 * A.card - (A.card : ℝ) ^ 2) ≤
      (p : ℝ) ^ 3 * A.card * ((E.filter (fun P => Good A c P)).card : ℝ) := by
  classical
  have h1 := minorant A E c B hS
  have h2 : ∑ P ∈ E, (cnt A c P : ℝ) ≤ A.card * ((E.filter (fun P => Good A c P)).card : ℝ) := by
    rw [← Finset.sum_filter_add_sum_filter_not E (fun P => Good A c P)]
    have hz : ∑ P ∈ E.filter (fun P => ¬ Good A c P), (cnt A c P : ℝ) = 0 := by
      apply Finset.sum_eq_zero
      intro P hP
      rw [Finset.mem_filter] at hP
      simp [cnt_eq_zero A c P hP.2]
    rw [hz, add_zero, mul_comm]
    calc ∑ P ∈ E.filter (fun P => Good A c P), (cnt A c P : ℝ)
        ≤ ∑ P ∈ E.filter (fun P => Good A c P), (A.card : ℝ) :=
          Finset.sum_le_sum (fun P _ => by exact_mod_cast cnt_le_card A c P)
      _ = _ := by rw [Finset.sum_const, nsmul_eq_mul]
  have hp3 : (0 : ℝ) ≤ (p : ℝ) ^ 3 := by positivity
  nlinarith [mul_le_mul_of_nonneg_left h2 hp3]

/-! ## The kernel's support: counting the lattice region -/

/-- `Σ_{b < N} (K - b) · 2 = K (K + 1)` for `K < N`. -/
lemma two_mul_sum_sub (K N : ℕ) (h : K < N) : 2 * ∑ b ∈ range N, (K - b) = K * (K + 1) := by
  have hsub : ∑ b ∈ range N, (K - b) = ∑ b ∈ range (K + 1), (K - b) := by
    symm
    apply Finset.sum_subset
    · intro b hb; simp only [mem_range] at hb ⊢; omega
    · intro b _ hb; simp only [mem_range] at hb; omega
  rw [hsub]
  have hr := Finset.sum_range_reflect (fun j => j) (K + 1)
  simp only [add_tsub_cancel_right] at hr
  rw [hr, mul_comm, Finset.sum_range_id_mul_two]
  simp [mul_comm]

lemma three_mul_sum_pronic (n : ℕ) : 3 * ∑ j ∈ range (n + 1), j * (j + 1) = n * (n + 1) * (n + 2) := by
  induction n with
  | zero => simp
  | succ n ih => rw [Finset.sum_range_succ, mul_add, ih]; ring

/-- The lattice region `u₃ ≤ u₁ + u₂ ≤ u₃ + 2m` in `[0, 2m]³` (shifted copy of
`{t ∈ [-m, m]³ : |t₁ + t₂ - t₃| ≤ m}`). -/
def box (m : ℕ) : Finset (ℕ × ℕ × ℕ) :=
  (range (2 * m + 1) ×ˢ range (2 * m + 1) ×ˢ range (2 * m + 1)).filter
    (fun u => u.2.2 ≤ u.1 + u.2.1 ∧ u.1 + u.2.1 ≤ u.2.2 + 2 * m)

/-- The corner `u₁ + u₂ < u₃`. -/
def corner (m : ℕ) : Finset (ℕ × ℕ × ℕ) :=
  (range (2 * m + 1) ×ˢ range (2 * m + 1) ×ˢ range (2 * m + 1)).filter (fun u => u.1 + u.2.1 < u.2.2)

lemma six_mul_card_corner (m : ℕ) : 6 * (corner m).card = 2 * m * (2 * m + 1) * (2 * m + 2) := by
  set N := 2 * m + 1 with hN
  have h1 : (corner m).card = ∑ a ∈ range N, ∑ b ∈ range N, (N - (a + b) - 1) := by
    unfold corner
    rw [Finset.card_filter, Finset.sum_product]
    apply Finset.sum_congr rfl; intro a _
    rw [Finset.sum_product]
    apply Finset.sum_congr rfl; intro b _
    rw [Finset.sum_boole]
    have : (range N).filter (fun c => a + b < c) = Ioo (a + b) N := by
      ext c; simp only [mem_filter, mem_range, mem_Ioo]; omega
    rw [this, Nat.card_Ioo]; rfl
  have h2 : ∀ a ∈ range N, 2 * ∑ b ∈ range N, (N - (a + b) - 1) = (N - 1 - a) * (N - 1 - a + 1) := by
    intro a ha
    rw [mem_range] at ha
    rw [← two_mul_sum_sub (N - 1 - a) N (by omega)]
    congr 1
    apply Finset.sum_congr rfl; intro b _; omega
  have h3 : 2 * (corner m).card = ∑ j ∈ range N, j * (j + 1) := by
    rw [h1, Finset.mul_sum, Finset.sum_congr rfl h2]
    have hr := Finset.sum_range_reflect (fun j => j * (j + 1)) N
    rw [← hr]
  have h4 := three_mul_sum_pronic (2 * m)
  rw [← hN] at h4
  rw [← h3] at h4
  have : 6 * (corner m).card = 3 * (2 * (corner m).card) := by ring
  rw [this, h4]

lemma card_box (m : ℕ) : 3 * (2 * m + 1) ^ 3 ≤ 3 * (box m).card + 2 * m * (2 * m + 1) * (2 * m + 2) := by
  classical
  set C := range (2 * m + 1) ×ˢ range (2 * m + 1) ×ˢ range (2 * m + 1) with hC
  have hcard : C.card = (2 * m + 1) ^ 3 := by simp [hC, card_product]; ring
  have hsplit := Finset.card_filter_add_card_filter_not
    (s := C) (fun u : ℕ × ℕ × ℕ => u.2.2 ≤ u.1 + u.2.1 ∧ u.1 + u.2.1 ≤ u.2.2 + 2 * m)
  set Y := C.filter (fun u : ℕ × ℕ × ℕ => u.2.2 + 2 * m < u.1 + u.2.1) with hY
  have hsub : C.filter (fun u : ℕ × ℕ × ℕ => ¬ (u.2.2 ≤ u.1 + u.2.1 ∧ u.1 + u.2.1 ≤ u.2.2 + 2 * m)) ⊆
      corner m ∪ Y := by
    intro u hu
    simp only [mem_filter, hC, mem_product, mem_range] at hu
    rw [mem_union]
    by_cases h : u.1 + u.2.1 < u.2.2
    · left; simp only [corner, mem_filter, mem_product, mem_range]; exact ⟨hu.1, h⟩
    · right; simp only [hY, hC, mem_filter, mem_product, mem_range]; exact ⟨hu.1, by omega⟩
  have hYle : Y.card ≤ (corner m).card := by
    apply Finset.card_le_card_of_injOn (fun u => (2 * m - u.1, 2 * m - u.2.1, 2 * m - u.2.2))
    · intro u hu
      simp only [hY, hC, coe_filter, mem_product, mem_range, Set.mem_ofPred_eq] at hu
      simp only [corner, coe_filter, mem_product, mem_range, Set.mem_ofPred_eq]
      omega
    · intro u hu v hv huv
      simp only [hY, hC, coe_filter, mem_product, mem_range, Set.mem_ofPred_eq] at hu hv
      simp only [Prod.mk.injEq] at huv
      ext <;> omega
  have hu := card_union_le (corner m) Y
  have hs := card_le_card hsub
  have h6 := six_mul_card_corner m
  have hb : (box m).card = (C.filter (fun u : ℕ × ℕ × ℕ =>
      u.2.2 ≤ u.1 + u.2.1 ∧ u.1 + u.2.1 ≤ u.2.2 + 2 * m)).card := rfl
  omega

/-! ## The concrete kernel for a hyperbola pair -/

/-- `m = ⌊(p - 3)/4⌋`, the half-width of the kernel. -/
def mP (p : ℕ) : ℕ := (p - 3) / 4

/-- The cast `ℕ³ → (ZMod p)³`. -/
def iota (p : ℕ) (u : ℕ × ℕ × ℕ) : G p := ((u.1 : ZMod p), (u.2.1 : ZMod p), (u.2.2 : ZMod p))

/-- The kernel set `A = {t ∈ [-m, m]³ : |t₁ + t₂ - t₃| ≤ m}` (shifted by `m` into `[0, 2m]³`), in `(ZMod p)³`. -/
def Aker (p : ℕ) : Finset (G p) := (box (mP p)).image (iota p)

/-- The centre `c = ((p-1)/2, (p-1)/2, (p-1)/2)`. -/
def ctr (p : ℕ) : G p :=
  ((((p - 1) / 2 : ℕ) : ZMod p), (((p - 1) / 2 : ℕ) : ZMod p), (((p - 1) / 2 : ℕ) : ZMod p))

/-- The affine curve `E* : X₁ Y₁ = k₁, X₂ (X₁ + Y₁ - X₂) = k₂` in `(ZMod p)³` (SCHOLAR T032 §C): a point is
`(X₁, Y₁, X₂)`, i.e. a point `(X₁, Y₁)` of `H_{k₁}` and a point `(X₂, Y₂)` of `H_{k₂}` with `X₁ + Y₁ ≡ X₂ + Y₂`. -/
def curveE (p : ℕ) [NeZero p] (k₁ k₂ : ZMod p) : Finset (G p) :=
  Finset.univ.filter (fun P => P.1 * P.2.1 = k₁ ∧ P.2.2 * (P.1 + P.2.1 - P.2.2) = k₂)

omit [NeZero p] in
lemma iota_injOn (hp : 2 * mP p + 1 ≤ p) : Set.InjOn (iota p) (box (mP p) : Set (ℕ × ℕ × ℕ)) := by
  intro u hu v hv huv
  simp only [box, coe_filter, mem_product, mem_range, Set.mem_ofPred_eq] at hu hv
  simp only [iota, Prod.mk.injEq] at huv
  obtain ⟨h1, h2, h3⟩ := huv
  have e1 := congrArg ZMod.val h1
  have e2 := congrArg ZMod.val h2
  have e3 := congrArg ZMod.val h3
  rw [ZMod.val_natCast_of_lt (by omega), ZMod.val_natCast_of_lt (by omega)] at e1 e2 e3
  exact Prod.ext e1 (Prod.ext e2 e3)

/-- **No wrap-around** (SCHOLAR T032): a point `P` covered by the kernel (`P - c ∈ A - A`) has integer
representatives `x, y, z ∈ [1, p-2]` with `1 ≤ x + y - z ≤ p - 2`. -/
lemma good_region (hodd : p % 2 = 1) (hp3 : 3 ≤ p) {P : G p} (hP : Good (Aker p) (ctr p) P) :
    ∃ x y z : ℕ, P = ((x : ZMod p), (y : ZMod p), (z : ZMod p)) ∧ 1 ≤ x ∧ x + 2 ≤ p ∧ 1 ≤ y ∧ y + 2 ≤ p ∧
      1 ≤ z ∧ z + 2 ≤ p ∧ z + 1 ≤ x + y ∧ x + y + 2 ≤ z + p := by
  obtain ⟨a, ha, b, hb, hab⟩ := hP
  obtain ⟨u, hu, rfl⟩ := Finset.mem_image.mp ha
  obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp hb
  simp only [box, mem_filter, mem_product, mem_range] at hu hv
  obtain ⟨⟨hu1, hu2, hu3⟩, hu4, hu5⟩ := hu
  obtain ⟨⟨hv1, hv2, hv3⟩, hv4, hv5⟩ := hv
  have hp1 : 1 ≤ p := Nat.pos_of_ne_zero (NeZero.ne p)
  have hm' : mP p = (p - 3) / 4 := rfl
  set c0 := (p - 1) / 2 with hc0
  set m := mP p with hm
  have hPe : P = iota p u - iota p v + ctr p := by rw [hab]; abel
  refine ⟨c0 + u.1 - v.1, c0 + u.2.1 - v.2.1, c0 + u.2.2 - v.2.2, ?_, ?_⟩
  · rw [hPe]
    simp only [iota, ctr, Prod.mk_sub_mk, Prod.mk_add_mk, ← hc0]
    have h1 : v.1 ≤ c0 + u.1 := by omega
    have h2 : v.2.1 ≤ c0 + u.2.1 := by omega
    have h3 : v.2.2 ≤ c0 + u.2.2 := by omega
    rw [Nat.cast_sub h1, Nat.cast_sub h2, Nat.cast_sub h3]
    push_cast
    refine Prod.ext ?_ (Prod.ext ?_ ?_) <;> simp only <;> ring
  · refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> omega

/-- Representatives of a covered point, as values. -/
lemma good_vals (hodd : p % 2 = 1) (hp3 : 3 ≤ p) {P : G p} (hP : Good (Aker p) (ctr p) P) :
    1 ≤ P.1.val ∧ 1 ≤ P.2.1.val ∧ 1 ≤ P.2.2.val ∧ P.2.2.val + 1 ≤ P.1.val + P.2.1.val ∧
      P.1.val + P.2.1.val + 2 ≤ P.2.2.val + p ∧ (P.1 + P.2.1 - P.2.2).val = P.1.val + P.2.1.val - P.2.2.val := by
  obtain ⟨x, y, z, rfl, h1, h2, h3, h4, h5, h6, h7, h8⟩ := good_region hodd hp3 hP
  simp only
  rw [ZMod.val_natCast_of_lt (by omega), ZMod.val_natCast_of_lt (by omega), ZMod.val_natCast_of_lt (by omega)]
  refine ⟨h1, h3, h5, h7, h8, ?_⟩
  have hc : (x : ZMod p) + y - z = ((x + y - z : ℕ) : ZMod p) := by
    rw [Nat.cast_sub (by omega : z ≤ x + y)]; push_cast; ring
  rw [hc, ZMod.val_natCast_of_lt (by omega)]


/-! ## From covered points of `E*` to the pair count `QA` -/

section Pairs

variable {p : ℕ} [hp : Fact p.Prime]

/-- The grid coordinate `X - 1 ∈ {0, …, p-2}` of a residue `X` (meaningful for `X ≠ 0`). -/
def fin1 (z : ZMod p) : Fin (p - 1) :=
  ⟨z.val - 1, by have := ZMod.val_lt z; have := hp.out.two_le; omega⟩

omit hp in
lemma res_fin1' (z : ZMod p) (hz : 1 ≤ z.val) (h : z.val - 1 < p - 1) :
    ThmH.res p ⟨z.val - 1, h⟩ = z := by
  unfold ThmH.res
  simp only
  rw [Nat.sub_add_cancel hz]
  have : NeZero p := ⟨by omega⟩
  exact ZMod.natCast_zmod_val z

lemma res_fin1 (z : ZMod p) (hz : 1 ≤ z.val) : ThmH.res p (fin1 z) = z := res_fin1' z hz _

/-- The pair `((X₁-1, Y₁-1), (X₂-1, Y₂-1))` with `Y₂ = X₁ + Y₁ - X₂`, attached to `P = (X₁, Y₁, X₂)`. -/
def pairOf (P : G p) : (Fin (p - 1) × Fin (p - 1)) × (Fin (p - 1) × Fin (p - 1)) :=
  ((fin1 P.1, fin1 P.2.1), (fin1 P.2.2, fin1 (P.1 + P.2.1 - P.2.2)))

/-- **Covered points of `E*` are coincident pairs.** Every point of `E*` covered by the kernel gives a pair
`(a, b) ∈ H_{k₁} × H_{k₂}` on a common anti-diagonal (in `ℤ`, no wrap-around), injectively. Hence
`#{P ∈ E* : P - c ∈ A - A} ≤ QA`. -/
theorem card_good_le_QA (hp2 : p ≠ 2) (k₁ k₂ : ZMod p) :
    ((curveE p k₁ k₂).filter (fun P => Good (Aker p) (ctr p) P)).card ≤ ThmH.QA p k₁ k₂ := by
  classical
  have hodd : p % 2 = 1 := by
    rcases hp.out.eq_two_or_odd with h' | h'
    · exact absurd h' hp2
    · exact h'
  have hp3 : 3 ≤ p := by have := hp.out.two_le; omega
  unfold ThmH.QA
  apply Finset.card_le_card_of_injOn pairOf
  · intro P hP
    simp only [coe_filter, curveE, mem_filter, mem_univ, true_and, Set.mem_ofPred_eq] at hP
    obtain ⟨⟨hk1, hk2⟩, hg⟩ := hP
    obtain ⟨v1, v2, v3, v4, v5, v6⟩ := good_vals hodd hp3 hg
    have v6' : 1 ≤ (P.1 + P.2.1 - P.2.2).val := by omega
    simp only [coe_filter, mem_product, Set.mem_ofPred_eq, pairOf, ThmH.mem_hyp, res_fin1 _ v1,
      res_fin1 _ v2, res_fin1 _ v3, res_fin1 _ v6']
    refine ⟨⟨hk1, hk2⟩, ?_⟩
    unfold ThmH.alab fin1
    simp only
    rw [v6]
    omega
  · intro P hP Q hQ hPQ
    simp only [coe_filter, curveE, mem_filter, mem_univ, true_and, Set.mem_ofPred_eq] at hP hQ
    obtain ⟨p1, p2, p3, -, -, -⟩ := good_vals hodd hp3 hP.2
    obtain ⟨q1, q2, q3, -, -, -⟩ := good_vals hodd hp3 hQ.2
    simp only [pairOf, Prod.mk.injEq, fin1, Fin.mk.injEq] at hPQ
    obtain ⟨⟨h1, h2⟩, h3, -⟩ := hPQ
    refine Prod.ext (ZMod.val_injective _ ?_) (Prod.ext (ZMod.val_injective _ ?_) (ZMod.val_injective _ ?_))
    all_goals omega

end Pairs

/-! ## The named hypotheses and the effective Theorem H -/

/-- **Bombieri–Weil, as a named hypothesis (NOT proved here; SCHOLAR T032 §C).** For every nonzero
`h ∈ (ZMod p)³`, the exponential sum of `f_h = h₁X₁ + h₂Y₁ + h₃X₂` over the affine genus-1 curve `E*` is at most
`8 √p` in absolute value. `ZMod.stdAddChar t = exp(2πi t/p)`. -/
def WeilH (p : ℕ) [NeZero p] (k₁ k₂ : ZMod p) : Prop :=
  ∀ h : ZMod p × ZMod p × ZMod p, h ≠ 0 →
    ‖∑ P ∈ curveE p k₁ k₂, (ZMod.stdAddChar (h.1 * P.1 + h.2.1 * P.2.1 + h.2.2 * P.2.2) : ℂ)‖ ≤
      8 * Real.sqrt p

/-- **Hasse, as a named hypothesis (NOT proved here).** `|E*| ≥ p + 1 - 2√p - 4`. -/
def HasseH (p : ℕ) [NeZero p] (k₁ k₂ : ZMod p) : Prop :=
  (p : ℝ) - 3 - 2 * Real.sqrt p ≤ (curveE p k₁ k₂).card

lemma card_Aker (p : ℕ) [NeZero p] (hp3 : 3 ≤ p) :
    3 * (2 * mP p + 1) ^ 3 ≤ 3 * (Aker p).card + 2 * mP p * (2 * mP p + 1) * (2 * mP p + 2) := by
  have h := card_box (mP p)
  have hm : mP p = (p - 3) / 4 := rfl
  rw [Aker, Finset.card_image_of_injOn (iota_injOn (by omega))]
  exact h

/-- **Theorem H, effective form (from the two named hypotheses).** For every odd prime `p` and all `k₁, k₂`:
`12 p³ · QA ≥ (p-4)³ (p - 3 + 6√p) - 96 √p p³`, i.e. `QA ≥ p/12 - 8√p - O(1)`. -/
theorem QA_effective {p : ℕ} [hp : Fact p.Prime] (hp2 : p ≠ 2) {k₁ k₂ : ZMod p}
    (hW : WeilH p k₁ k₂) (hH : HasseH p k₁ k₂) :
    ((p : ℝ) - 4) ^ 3 * ((p : ℝ) - 3 + 6 * Real.sqrt p) - 96 * Real.sqrt p * (p : ℝ) ^ 3 ≤
      12 * (p : ℝ) ^ 3 * (ThmH.QA p k₁ k₂ : ℝ) := by
  have hp3 : 3 ≤ p := by have := hp.out.two_le; omega
  set s := Real.sqrt p with hs
  have hs0 : 0 ≤ s := Real.sqrt_nonneg _
  have hss : s * s = (p : ℝ) := Real.mul_self_sqrt (by positivity)
  -- the minorant on covered points
  have hmin := minorant_good (Aker p) (curveE p k₁ k₂) (ctr p) (8 * s) (fun h hh => hW h hh)
  have hgood := card_good_le_QA hp2 k₁ k₂
  have hA := card_Aker p hp3
  set a : ℝ := ((Aker p).card : ℝ) with ha
  set E : ℝ := ((curveE p k₁ k₂).card : ℝ) with hE
  set g : ℝ := (((curveE p k₁ k₂).filter (fun P => Good (Aker p) (ctr p) P)).card : ℝ) with hg
  set N : ℝ := ((2 * mP p + 1 : ℕ) : ℝ) with hN
  have hgQ : g ≤ (ThmH.QA p k₁ k₂ : ℝ) := by rw [hg]; exact_mod_cast hgood
  have hAr : 3 * N ^ 3 ≤ 3 * a + (N - 1) * N * (N + 1) := by
    have : ((3 * (2 * mP p + 1) ^ 3 : ℕ) : ℝ) ≤
        ((3 * (Aker p).card + 2 * mP p * (2 * mP p + 1) * (2 * mP p + 2) : ℕ) : ℝ) := by exact_mod_cast hA
    push_cast at this
    rw [hN, ha]; push_cast; nlinarith [this]
  have hN1 : 1 ≤ N := by rw [hN]; exact_mod_cast (by omega : 1 ≤ 2 * mP p + 1)
  have hN2 : (p : ℝ) - 4 ≤ 2 * N := by
    have hm : mP p = (p - 3) / 4 := rfl
    have : p ≤ 2 * (2 * mP p + 1) + 4 := by omega
    rw [hN]
    have : (p : ℝ) ≤ 2 * ((2 * mP p + 1 : ℕ) : ℝ) + 4 := by exact_mod_cast this
    linarith
  have ha12 : ((p : ℝ) - 4) ^ 3 ≤ 12 * a := by
    have h8 : ((p : ℝ) - 4) ^ 3 ≤ 8 * N ^ 3 := by
      rcases le_or_gt ((p : ℝ) - 4) 0 with h | h
      · have : ((p : ℝ) - 4) ^ 3 ≤ 0 := by
          have := pow_le_pow_left₀ (le_refl 0) (show (0:ℝ) ≤ 4 - p by linarith) 3
          nlinarith [sq_nonneg ((p : ℝ) - 4)]
        nlinarith [pow_pos (show (0:ℝ) < N by linarith) 3]
      · have := pow_le_pow_left₀ h.le hN2 3
        nlinarith [this]
    nlinarith [hAr, sq_nonneg N]
  have ha0 : 0 < a := by nlinarith [hAr, sq_nonneg N]
  -- divide the minorant by `a`
  have hdiv : a * E - 8 * s * (p : ℝ) ^ 3 + 8 * s * a ≤ (p : ℝ) ^ 3 * g := by
    have h' : a * (a * E - 8 * s * (p : ℝ) ^ 3 + 8 * s * a) ≤ a * ((p : ℝ) ^ 3 * g) := by
      nlinarith [hmin]
    exact le_of_mul_le_mul_left h' ha0
  have hEB : (p : ℝ) - 3 + 6 * s ≤ E + 8 * s := by unfold HasseH at hH; rw [hE]; linarith
  have hpos : 0 ≤ (p : ℝ) - 3 + 6 * s := by
    have : (3 : ℝ) ≤ p := by exact_mod_cast hp3
    linarith
  have h1 : a * ((p : ℝ) - 3 + 6 * s) ≤ a * (E + 8 * s) := mul_le_mul_of_nonneg_left hEB ha0.le
  have h2 : ((p : ℝ) - 4) ^ 3 * ((p : ℝ) - 3 + 6 * s) ≤ 12 * a * ((p : ℝ) - 3 + 6 * s) :=
    mul_le_mul_of_nonneg_right ha12 hpos
  have hp30 : (0 : ℝ) ≤ (p : ℝ) ^ 3 := by positivity
  have h3 : (p : ℝ) ^ 3 * g ≤ (p : ℝ) ^ 3 * (ThmH.QA p k₁ k₂ : ℝ) := mul_le_mul_of_nonneg_left hgQ hp30
  nlinarith

/-- `s⁴ - 90 s³ - 39 s² - 72 s + 36 > 0` for `s ≥ 98`. -/
lemma poly_pos {s : ℝ} (hs : 98 ≤ s) : 0 < s ^ 4 - 90 * s ^ 3 - 39 * s ^ 2 - 72 * s + 36 := by
  have h1 : 8 * s ^ 3 ≤ s ^ 3 * (s - 90) := by
    have : (0 : ℝ) ≤ s ^ 3 := by positivity
    nlinarith
  have h2 : 39 * s ^ 2 + 72 * s < 8 * s ^ 3 := by nlinarith [sq_nonneg s]
  nlinarith

/-- **Effective Theorem H (SCHOLAR T032 §C), from the two named hypotheses.** For every prime `p ≥ 9689`
and all `k₁ ≠ k₂` (both nonzero, so that the hypotheses are the true Weil/Hasse statements for `E*`):
`QA > 2`, hence the union of the two modular hyperbolas `H_{k₁} ∪ H_{k₂}` — a `2n`-candidate with exactly two
points in every row and column of the `(p-1) × (p-1)` grid — is NOT no-three-in-line. -/
theorem hyp_pair_not_noThree_effective {p : ℕ} [hp : Fact p.Prime] (hp0 : 9689 ≤ p) {k₁ k₂ : ZMod p}
    (hne : k₁ ≠ k₂) (hW : WeilH p k₁ k₂) (hH : HasseH p k₁ k₂) :
    2 < ThmH.QA p k₁ k₂ ∧ ¬ NoThreeInLine (hyp p k₁ ∪ hyp p k₂) := by
  have hp2 : p ≠ 2 := by omega
  have hQ := QA_effective hp2 hW hH
  set s := Real.sqrt p with hs
  have hss : s ^ 2 = (p : ℝ) := Real.sq_sqrt (by positivity)
  have hs98 : 98 ≤ s := by
    rw [hs, show (98 : ℝ) = Real.sqrt (98 ^ 2) by rw [Real.sqrt_sq (by norm_num)]]
    apply Real.sqrt_le_sqrt
    have : (9689 : ℝ) ≤ p := by exact_mod_cast hp0
    linarith
  have hpoly := poly_pos hs98
  set q : ℝ := (p : ℝ) with hq
  have hq0 : 9689 ≤ q := by rw [hq]; exact_mod_cast hp0
  -- `(q - 4)³ ≥ q² (q - 12)`
  have hcube : q ^ 2 * (q - 12) ≤ (q - 4) ^ 3 := by nlinarith
  have hpos : 0 ≤ q - 3 + 6 * s := by nlinarith
  have hstep : q ^ 2 * (q - 12) * (q - 3 + 6 * s) ≤ (q - 4) ^ 3 * (q - 3 + 6 * s) :=
    mul_le_mul_of_nonneg_right hcube hpos
  -- `(q - 12)(q - 3 + 6s) - 96 s q - 24 q = s⁴ - 90 s³ - 39 s² - 72 s + 36 > 0`
  have hkey : 0 < (q - 12) * (q - 3 + 6 * s) - 96 * s * q - 24 * q := by
    have : (q - 12) * (q - 3 + 6 * s) - 96 * s * q - 24 * q =
        s ^ 4 - 90 * s ^ 3 - 39 * s ^ 2 - 72 * s + 36 := by rw [← hss]; ring
    rw [this]; exact hpoly
  have hq2 : 0 < q ^ 2 := by positivity
  have hbig : 24 * q ^ 3 < (q - 4) ^ 3 * (q - 3 + 6 * s) - 96 * s * q ^ 3 := by
    have := mul_lt_mul_of_pos_left hkey hq2
    nlinarith
  have hQA : (2 : ℝ) < (ThmH.QA p k₁ k₂ : ℝ) := by
    have hq3 : 0 < q ^ 3 := by positivity
    by_contra hcon
    push Not at hcon
    have : 12 * q ^ 3 * (ThmH.QA p k₁ k₂ : ℝ) ≤ 12 * q ^ 3 * 2 := by
      apply mul_le_mul_of_nonneg_left hcon; positivity
    linarith
  have hQA' : 2 < ThmH.QA p k₁ k₂ := by exact_mod_cast hQA
  exact ⟨hQA', ThmH.not_noThree_of_QA hne (Or.inl hQA')⟩

/-- `s⁴ - 90 s³ - 15 s² - 72 s + 36 > 0` for `s ≥ 91`. -/
lemma poly_pos' {s : ℝ} (hs : 91 ≤ s) : 0 < s ^ 4 - 90 * s ^ 3 - 15 * s ^ 2 - 72 * s + 36 := by
  have h1 : s ^ 3 ≤ s ^ 3 * (s - 90) := by
    have : (0 : ℝ) ≤ s ^ 3 := by positivity
    nlinarith
  have h2 : 15 * s ^ 2 + 72 * s < s ^ 3 := by nlinarith [sq_nonneg s]
  nlinarith

/-- **Effective Theorem H, sharpened threshold** (with SKEPTIC T034's `Q > 0` observation,
`ThmH.not_noThree_of_QA_pos`): for every prime `p ≥ 8281 = 91²` and all `k₁ ≠ k₂`, under `WeilH ∧ HasseH`,
`QA > 0` and `H_{k₁} ∪ H_{k₂}` is NOT no-three-in-line. -/
theorem hyp_pair_not_noThree_sharp {p : ℕ} [hp : Fact p.Prime] (hp0 : 8281 ≤ p) {k₁ k₂ : ZMod p}
    (hne : k₁ ≠ k₂) (hW : WeilH p k₁ k₂) (hH : HasseH p k₁ k₂) :
    0 < ThmH.QA p k₁ k₂ ∧ ¬ NoThreeInLine (hyp p k₁ ∪ hyp p k₂) := by
  have hp2 : p ≠ 2 := by omega
  have hQ := QA_effective hp2 hW hH
  set s := Real.sqrt p with hs
  have hss : s ^ 2 = (p : ℝ) := Real.sq_sqrt (by positivity)
  have hs91 : 91 ≤ s := by
    rw [hs, show (91 : ℝ) = Real.sqrt (91 ^ 2) by rw [Real.sqrt_sq (by norm_num)]]
    apply Real.sqrt_le_sqrt
    have : (8281 : ℝ) ≤ p := by exact_mod_cast hp0
    linarith
  have hpoly := poly_pos' hs91
  set q : ℝ := (p : ℝ) with hq
  have hq0 : 8281 ≤ q := by rw [hq]; exact_mod_cast hp0
  have hcube : q ^ 2 * (q - 12) ≤ (q - 4) ^ 3 := by nlinarith
  have hpos : 0 ≤ q - 3 + 6 * s := by nlinarith
  have hstep : q ^ 2 * (q - 12) * (q - 3 + 6 * s) ≤ (q - 4) ^ 3 * (q - 3 + 6 * s) :=
    mul_le_mul_of_nonneg_right hcube hpos
  have hkey : 0 < (q - 12) * (q - 3 + 6 * s) - 96 * s * q := by
    have : (q - 12) * (q - 3 + 6 * s) - 96 * s * q =
        s ^ 4 - 90 * s ^ 3 - 15 * s ^ 2 - 72 * s + 36 := by rw [← hss]; ring
    rw [this]; exact hpoly
  have hq2 : 0 < q ^ 2 := by positivity
  have hbig : 0 < (q - 4) ^ 3 * (q - 3 + 6 * s) - 96 * s * q ^ 3 := by
    have := mul_lt_mul_of_pos_left hkey hq2
    nlinarith
  have hQA : (0 : ℝ) < (ThmH.QA p k₁ k₂ : ℝ) := by
    have hq3 : 0 < q ^ 3 := by positivity
    by_contra hcon
    push Not at hcon
    have : 12 * q ^ 3 * (ThmH.QA p k₁ k₂ : ℝ) ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos (by positivity) hcon
    linarith
  have hQA' : 0 < ThmH.QA p k₁ k₂ := by exact_mod_cast hQA
  exact ⟨hQA', ThmH.not_noThree_of_QA_pos hne hQA'⟩

/-- **Effective Theorem H, counting triples.** With the hypotheses for `(k₁, k₂)` and for `(-k₁, -k₂)` (the
diagonal family, `QD = QA(-k₁, -k₂)`), every hyperbola pair spans
`T(S) ≥ [(p-4)³ (p - 3 + 6√p) - 96 √p p³] / (24 p³) - 1 ≈ p/24 - 4√p` collinear triples. -/
theorem tripleCount_effective {p : ℕ} [hp : Fact p.Prime] (hp2 : p ≠ 2) {k₁ k₂ : ZMod p} (hne : k₁ ≠ k₂)
    (hW : WeilH p k₁ k₂) (hH : HasseH p k₁ k₂) (hW' : WeilH p (-k₁) (-k₂)) (hH' : HasseH p (-k₁) (-k₂)) :
    ((p : ℝ) - 4) ^ 3 * ((p : ℝ) - 3 + 6 * Real.sqrt p) - 96 * Real.sqrt p * (p : ℝ) ^ 3 ≤
      24 * (p : ℝ) ^ 3 * ((ThmH.tripleCount (hyp p k₁ ∪ hyp p k₂) : ℝ) + 1) := by
  have h1 := QA_effective hp2 hW hH
  have h2 := QA_effective hp2 hW' hH'
  rw [← ThmH.QD_eq_QA_neg] at h2
  have h3 := ThmH.QA_add_QD_le (p := p) hne
  have h3' : (ThmH.QA p k₁ k₂ : ℝ) + (ThmH.QD p k₁ k₂ : ℝ) ≤
      4 * (ThmH.tripleCount (hyp p k₁ ∪ hyp p k₂) : ℝ) + 4 := by exact_mod_cast h3
  have hp30 : (0 : ℝ) ≤ (p : ℝ) ^ 3 := by positivity
  nlinarith [mul_le_mul_of_nonneg_left h3' hp30]

end Minorant
end Ouroboros.NoThree
