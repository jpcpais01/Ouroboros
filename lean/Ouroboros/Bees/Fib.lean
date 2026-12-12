import Mathlib

/-!
# Bees II, A0: the Fibonacci algebra of the haplodiploid pedigree

Session `20261212-bees-ii`, file A0 (HERETIC).  Everything here is exact algebra, no probability.

Setting (see `council/sessions/20261212-bees-ii/transcript.md`, T009).  In the haplodiploid pedigree
(females have a mother and a father, males a mother only; `N` females, `M = r N` males) the
descendant counts `(F_k, M_k)` of a single ancestor form an exact Markov chain whose mean-field
(first-moment) matrix is `A = [[1, r], [1/r, 0]]`, and whose uncovered fractions follow the
recursion `u_F' = u_F u_M`, `u_M' = u_F`.  This file proves, for every real `r ≠ 0`:

* `A ^ 2 = A + 1`, trace `1`, determinant `-1`                         (`mean_matrix_sq`, ...)
* `A ^ (k+1) = F_{k+1} • A + F_k • 1`                                  (`mean_matrix_pow`)
* the Perron eigenvalue `φ` (`φ^2 = φ+1`) with LEFT eigenvector `h = (1, r/φ)`
  (`h A = φ h`) and RIGHT eigenvector `v = (1, 1/(r φ))` (`A v = φ v`); `r` only rescales
  the second coordinate, `A = D⁻¹ B D` with `B = [[1,1],[1,0]]`, `D = diag(1, r)`
                                                                       (`left_eigenvector`, ...)
* the closed forms `u_F(k) = u_F(0)^{F_{k+1}} u_M(0)^{F_k}` and
  `u_M(k) = u_F(0)^{F_k} u_M(0)^{F_{k-1}}` (`k ≥ 1`)                    (`uF_closed`, `uM_closed`)
* the same in logarithmic (`ℓ = -ln u`) form: `ℓ_F(k) = F_{k+1} ℓ_F(0) + F_k ℓ_M(0)`
  (`ellF_closed`), which is linear;
* the deterministic cover time: the first `k` with `ℓ_F(k) ≥ L` satisfies
  `log_φ (L/(a+b)) ≤ k < 2 + log_φ (L/a)` for `a = ℓ_F(0) < L`, `b = ℓ_M(0) ≥ 0`
  (`coverTime_bounds`); for a single seed of density `1/N` and `L = ln N` this reads
  `N ln N ≤ φ^k < φ² N ln N` (`coverTime_seed`).  So the u-recursion by itself proves exactly
  `log_φ(N ln N) + O(1)` for a typical seed, nothing more.
-/

open Matrix Real
open scoped goldenRatio

namespace Ouroboros.Bees

/-- The Fibonacci recursion in the shape used below: `F_{n+3} = F_{n+1} + F_{n+2}`
(defeq-friendly form of `Nat.fib_add_two` at `n+1`). -/
theorem fib_rec3 (n : ℕ) : Nat.fib (n + 2 + 1) = Nat.fib (n + 1) + Nat.fib (n + 2) :=
  Nat.fib_add_two (n := n + 1)

/-! ## The mean matrix -/

/-- The first-moment (mean) matrix of the two-sex descendant chain,
`A = [[1, r], [1/r, 0]]`; rows and columns are indexed by (female, male). -/
noncomputable def A (r : ℝ) : Matrix (Fin 2) (Fin 2) ℝ := !![1, r; r⁻¹, 0]

/-- Cayley-Hamilton for `A`: `A² = A + I`, for every `r ≠ 0`. -/
theorem mean_matrix_sq {r : ℝ} (hr : r ≠ 0) : A r * A r = A r + 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [A, Matrix.mul_apply, Fin.sum_univ_two, hr]

/-- `tr A = 1`. -/
theorem mean_matrix_trace (r : ℝ) : (A r).trace = 1 := by
  simp [A, Matrix.trace, Fin.sum_univ_two]

/-- `det A = -1`, for every `r ≠ 0`. -/
theorem mean_matrix_det {r : ℝ} (hr : r ≠ 0) : (A r).det = -1 := by
  simp [A, Matrix.det_fin_two, hr]

/-- Powers of `A`: `A^(k+1) = F_{k+1} A + F_k I` for every `k` and every `r ≠ 0`
(`F` = `Nat.fib`; the case `k = 0` is `A = 1·A + 0·I`). -/
theorem mean_matrix_pow {r : ℝ} (hr : r ≠ 0) (k : ℕ) :
    A r ^ (k + 1) = (Nat.fib (k + 1) : ℝ) • A r + (Nat.fib k : ℝ) • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
  induction k with
  | zero => simp
  | succ n ih =>
    have h2 := mean_matrix_sq hr
    calc A r ^ (n + 1 + 1) = A r ^ (n + 1) * A r := pow_succ _ _
      _ = ((Nat.fib (n + 1) : ℝ) • A r + (Nat.fib n : ℝ) • (1 : Matrix (Fin 2) (Fin 2) ℝ)) * A r := by rw [ih]
      _ = (Nat.fib (n + 1) : ℝ) • (A r * A r) + (Nat.fib n : ℝ) • A r := by
          rw [add_mul, smul_mul_assoc, smul_mul_assoc, one_mul]
      _ = (Nat.fib (n + 1 + 1) : ℝ) • A r + (Nat.fib (n + 1) : ℝ) • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
          rw [h2, smul_add, Nat.fib_add_two (n := n)]
          push_cast
          module

/-! ## The Perron eigenvalue and its eigenvectors -/

/-- The golden ratio satisfies `φ² = φ + 1` (Mathlib's `Real.goldenRatio_sq`, restated). -/
theorem phi_sq : φ ^ 2 = φ + 1 := Real.goldenRatio_sq

/-- Left Perron eigenvector `h = (1, r/φ)`: `h^T A = φ h^T`, for every `r ≠ 0`. -/
noncomputable def hL (r : ℝ) : Fin 2 → ℝ := ![1, r / φ]

/-- Right Perron eigenvector `v = (1, 1/(r φ))`: `A v = φ v`. -/
noncomputable def vR (r : ℝ) : Fin 2 → ℝ := ![1, 1 / (r * φ)]

/-- `h^T A = φ h^T` for the left eigenvector `h = (1, r/φ)`, every `r ≠ 0`. -/
theorem left_eigenvector {r : ℝ} (hr : r ≠ 0) : hL r ᵥ* A r = φ • hL r := by
  have key : ∀ p : ℝ, p ≠ 0 → p ^ 2 = p + 1 → ![(1 : ℝ), r / p] ᵥ* A r = p • ![(1 : ℝ), r / p] := by
    intro p hp h2
    ext j
    fin_cases j <;> simp [A, Matrix.vecMul, dotProduct, Fin.sum_univ_two, hr, hp]
    all_goals (try field_simp)
    all_goals (try nlinarith [h2])
  exact key φ Real.goldenRatio_ne_zero phi_sq

/-- `A v = φ v` for the right eigenvector `v = (1, 1/(r φ))`, every `r ≠ 0`. -/
theorem right_eigenvector {r : ℝ} (hr : r ≠ 0) : A r *ᵥ vR r = φ • vR r := by
  have key : ∀ p : ℝ, p ≠ 0 → p ^ 2 = p + 1 →
      A r *ᵥ ![(1 : ℝ), 1 / (r * p)] = p • ![(1 : ℝ), 1 / (r * p)] := by
    intro p hp h2
    ext i
    fin_cases i <;> simp [A, Matrix.mulVec, dotProduct, Fin.sum_univ_two, hr, hp]
    all_goals (try field_simp)
    all_goals (try nlinarith [h2])
  exact key φ Real.goldenRatio_ne_zero phi_sq

/-- The two roots `φ, ψ` of `x² - x - 1` (the characteristic polynomial of `A`, since
`tr A = 1`, `det A = -1`) satisfy `φ + ψ = tr A` and `φ ψ = det A`.  Together with
`left_eigenvector` this identifies `φ` as the Perron eigenvalue and `ψ = -1/φ` as the other. -/
theorem charpoly_roots : φ + ψ = 1 ∧ φ * ψ = -1 :=
  ⟨Real.goldenRatio_add_goldenConj, Real.goldenRatio_mul_goldenConj⟩

/-- `r` drops out by a diagonal similarity: `D A_r = B D` where `B = A 1 = [[1,1],[1,0]]`
is the `r = 1` matrix and `D = diag(1, r)`.  Hence `A_r^k = D⁻¹ B^k D`, and every spectral
statement for `r = 1` transfers to all `r ≠ 0`. -/
theorem mean_matrix_conj {r : ℝ} (hr : r ≠ 0) :
    !![1, 0; 0, r] * A r = A 1 * !![1, 0; 0, r] := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [A, Matrix.mul_apply, Fin.sum_univ_two, hr]

/-! ## The deterministic recursion for the uncovered fractions -/

/-- One step of the u-recursion `(u_F, u_M) ↦ (u_F u_M, u_F)`: `u_F` (resp. `u_M`) is the fraction
of females (resp. males) not yet covered by the descendants of a fixed ancestor. -/
def uStep (p : ℝ × ℝ) : ℝ × ℝ := (p.1 * p.2, p.1)

/-- The orbit of the u-recursion from the initial pair `(uF0, uM0)`. -/
def uSeq (uF0 uM0 : ℝ) : ℕ → ℝ × ℝ
  | 0 => (uF0, uM0)
  | k + 1 => uStep (uSeq uF0 uM0 k)

/-- Closed form of the female component: `u_F(k) = u_F(0)^{F_{k+1}} u_M(0)^{F_k}`.
Valid for all real `u_F(0), u_M(0)` (no positivity needed). -/
theorem uF_closed (uF0 uM0 : ℝ) (k : ℕ) :
    (uSeq uF0 uM0 k).1 = uF0 ^ Nat.fib (k + 1) * uM0 ^ Nat.fib k := by
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    match k with
    | 0 => simp [uSeq]
    | 1 => simp [uSeq, uStep]
    | n + 2 =>
      have e1 := ih (n + 1) (by omega)
      have e0 := ih n (by omega)
      have hrec : (uSeq uF0 uM0 (n + 2)).1 = (uSeq uF0 uM0 (n + 1)).1 * (uSeq uF0 uM0 n).1 := by
        simp [uSeq, uStep]
      rw [hrec, e1, e0]
      have a1 := fib_rec3 n
      have a2 : Nat.fib (n + 2) = Nat.fib n + Nat.fib (n + 1) := Nat.fib_add_two
      rw [a1, a2, pow_add, pow_add]
      ring

/-- Closed form of the male component for `k ≥ 1`:
`u_M(k) = u_F(0)^{F_k} u_M(0)^{F_{k-1}}`. -/
theorem uM_closed (uF0 uM0 : ℝ) (k : ℕ) (hk : 1 ≤ k) :
    (uSeq uF0 uM0 k).2 = uF0 ^ Nat.fib k * uM0 ^ Nat.fib (k - 1) := by
  obtain ⟨n, rfl⟩ : ∃ n, k = n + 1 := ⟨k - 1, by omega⟩
  have : (uSeq uF0 uM0 (n + 1)).2 = (uSeq uF0 uM0 n).1 := rfl
  rw [this, uF_closed]
  simp

/-- At `k = 0` the male closed form needs `F_{-1} = 1`: `u_M(0) = u_F(0)^0 u_M(0)^1`. -/
theorem uM_zero (uF0 uM0 : ℝ) : (uSeq uF0 uM0 0).2 = uF0 ^ Nat.fib 0 * uM0 ^ 1 := by
  simp [uSeq]

/-! ## Logarithmic form: the recursion is linear -/

/-- The log-uncovered fraction `ℓ = -ln u` (female and male), from the initial pair of
`ℓ`-values `(a, b)`: `ℓ_F' = ℓ_F + ℓ_M`, `ℓ_M' = ℓ_F`.  Closed form below. -/
def ellSeq (a b : ℝ) : ℕ → ℝ × ℝ
  | 0 => (a, b)
  | k + 1 => ((ellSeq a b k).1 + (ellSeq a b k).2, (ellSeq a b k).1)

/-- Linearisation: `ℓ_F(k) = F_{k+1} ℓ_F(0) + F_k ℓ_M(0)`. -/
theorem ellF_closed (a b : ℝ) (k : ℕ) :
    (ellSeq a b k).1 = (Nat.fib (k + 1) : ℝ) * a + (Nat.fib k : ℝ) * b := by
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    match k with
    | 0 => simp [ellSeq]
    | 1 => simp [ellSeq]
    | n + 2 =>
      have e1 := ih (n + 1) (by omega)
      have e0 := ih n (by omega)
      have hrec : (ellSeq a b (n + 2)).1 = (ellSeq a b (n + 1)).1 + (ellSeq a b n).1 := by
        simp [ellSeq]
      rw [hrec, e1, e0]
      have a1 := fib_rec3 n
      have a2 : Nat.fib (n + 2) = Nat.fib n + Nat.fib (n + 1) := Nat.fib_add_two
      rw [a1, a2]
      push_cast
      ring

/-- Link between the two forms: for positive `u_F(0), u_M(0)`, `-ln u_F(k) = ℓ_F(k)` where
`ℓ` starts at `(-ln u_F(0), -ln u_M(0))`. -/
theorem neg_log_uF {uF0 uM0 : ℝ} (hF : 0 < uF0) (hM : 0 < uM0) (k : ℕ) :
    -Real.log (uSeq uF0 uM0 k).1 = (ellSeq (-Real.log uF0) (-Real.log uM0) k).1 := by
  rw [uF_closed, ellF_closed, Real.log_mul (pow_ne_zero _ hF.ne') (pow_ne_zero _ hM.ne'),
    Real.log_pow, Real.log_pow]
  ring

/-! ## Fibonacci numbers versus powers of `φ` -/

/-- `F_{n+1} ≤ φ^n`. -/
theorem fib_succ_le_phi_pow (n : ℕ) : (Nat.fib (n + 1) : ℝ) ≤ φ ^ n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    match n with
    | 0 => simp
    | 1 => simp [Real.one_lt_goldenRatio.le]
    | m + 2 =>
      have e1 := ih (m + 1) (by omega)
      have e0 := ih m (by omega)
      have : Nat.fib (m + 2 + 1) = Nat.fib (m + 1) + Nat.fib (m + 2) := fib_rec3 m
      rw [this]
      push_cast
      have hp : φ ^ (m + 2) = φ ^ (m + 1) + φ ^ m := by
        have := phi_sq
        calc φ ^ (m + 2) = φ ^ m * φ ^ 2 := by ring
          _ = φ ^ m * (φ + 1) := by rw [this]
          _ = φ ^ (m + 1) + φ ^ m := by ring
      rw [hp]
      linarith

/-- `φ^n ≤ φ F_{n+1}`. -/
theorem phi_pow_le_phi_mul_fib (n : ℕ) : φ ^ n ≤ φ * (Nat.fib (n + 1) : ℝ) := by
  have hφ := Real.goldenRatio_pos
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    match n with
    | 0 => simp [Real.one_lt_goldenRatio.le]
    | 1 => simp
    | m + 2 =>
      have e1 := ih (m + 1) (by omega)
      have e0 := ih m (by omega)
      have : Nat.fib (m + 2 + 1) = Nat.fib (m + 1) + Nat.fib (m + 2) := fib_rec3 m
      rw [this]
      push_cast
      have hp : φ ^ (m + 2) = φ ^ (m + 1) + φ ^ m := by
        have := phi_sq
        calc φ ^ (m + 2) = φ ^ m * φ ^ 2 := by ring
          _ = φ ^ m * (φ + 1) := by rw [this]
          _ = φ ^ (m + 1) + φ ^ m := by ring
      rw [hp]
      nlinarith

/-! ## The deterministic cover time -/

/-- `n ≤ F_{n+1}`. -/
theorem le_fib_succ (n : ℕ) : n ≤ Nat.fib (n + 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h2 : Nat.fib (n + 1 + 1) = Nat.fib n + Nat.fib (n + 1) := Nat.fib_add_two
    have h1 : 1 ≤ Nat.fib (n + 1) := Nat.fib_pos.mpr (by omega)
    rcases Nat.eq_zero_or_pos n with h0 | h0
    · subst h0; simp
    · have : 1 ≤ Nat.fib n := Nat.fib_pos.mpr h0
      omega

/-- `ℓ_F(k)` is increasing in `k` (for `a, b ≥ 0`), since `ℓ_F(k+1) = ℓ_F(k) + ℓ_F(k-1)`.
Used only to know that the first crossing index is well defined; stated for the closed form. -/
theorem exists_cover {a b L : ℝ} (ha : 0 < a) (hb : 0 ≤ b) :
    ∃ k : ℕ, L ≤ (Nat.fib (k + 1) : ℝ) * a + (Nat.fib k : ℝ) * b := by
  -- F_{k+1} ≥ k for all k, hence F_{k+1} a ≥ k a
  obtain ⟨k, hk⟩ := exists_nat_ge (L / a)
  refine ⟨k, ?_⟩
  have hfib : (k : ℝ) ≤ Nat.fib (k + 1) := by exact_mod_cast le_fib_succ k
  have h3 : 0 ≤ (Nat.fib k : ℝ) * b := mul_nonneg (Nat.cast_nonneg _) hb
  have h4 : L ≤ (k : ℝ) * a := by
    have := (div_le_iff₀ ha).mp hk
    linarith
  nlinarith [mul_le_mul_of_nonneg_right hfib ha.le]

/-- **Deterministic cover time.**  Let `a = ℓ_F(0) > 0`, `b = ℓ_M(0) ≥ 0`, `L > a`
(the threshold, `L = ln N` for `N` individuals) and let
`k` be the FIRST index with `ℓ_F(k) = F_{k+1} a + F_k b ≥ L`.  Then
`φ^k (a+b) ≥ L` and `φ^k a < φ² L`; i.e.
`log_φ (L/(a+b)) ≤ k < 2 + log_φ (L/a)`.
All constants are explicit and `r`-free. -/
theorem coverTime_bounds {a b L : ℝ} (ha : 0 < a) (hb : 0 ≤ b) (haL : a < L) :
    ∃ k : ℕ, L ≤ (Nat.fib (k + 1) : ℝ) * a + (Nat.fib k : ℝ) * b ∧
      (∀ j < k, (Nat.fib (j + 1) : ℝ) * a + (Nat.fib j : ℝ) * b < L) ∧
      L ≤ φ ^ k * (a + b) ∧ φ ^ k * a < φ ^ 2 * L := by
  classical
  have hex := exists_cover (L := L) ha hb
  refine ⟨Nat.find hex, Nat.find_spec hex, fun j hj => lt_of_not_ge (Nat.find_min hex hj), ?_, ?_⟩
  · have hφ := Real.goldenRatio_pos
    have hspec := Nat.find_spec hex
    set k := Nat.find hex
    have f1 := fib_succ_le_phi_pow k
    have f0 : (Nat.fib k : ℝ) ≤ φ ^ k := by
      have : (Nat.fib k : ℝ) ≤ Nat.fib (k + 1) := by exact_mod_cast Nat.fib_le_fib_succ
      exact this.trans f1
    nlinarith [mul_le_mul_of_nonneg_right f1 ha.le, mul_le_mul_of_nonneg_right f0 hb]
  · have hφ := Real.goldenRatio_pos
    set k := Nat.find hex with hk
    have hk0 : k ≠ 0 := by
      intro h0
      have := Nat.find_spec hex
      rw [← hk, h0] at this
      simp at this
      linarith
    obtain ⟨m, hm⟩ : ∃ m, k = m + 1 := ⟨k - 1, by omega⟩
    have hmin : (Nat.fib (m + 1) : ℝ) * a + (Nat.fib m : ℝ) * b < L :=
      lt_of_not_ge (Nat.find_min hex (by omega : m < k))
    have h1 : (Nat.fib (m + 1) : ℝ) * a < L := by
      have : 0 ≤ (Nat.fib m : ℝ) * b := mul_nonneg (Nat.cast_nonneg _) hb
      linarith
    have h2 := phi_pow_le_phi_mul_fib m
    rw [hm]
    have h3 : φ ^ m * a ≤ φ * ((Nat.fib (m + 1) : ℝ) * a) := by
      nlinarith [mul_le_mul_of_nonneg_right h2 ha.le]
    have h4 : φ ^ m * a < φ * L := by nlinarith
    have : φ ^ (m + 1) * a < φ ^ 2 * L := by
      calc φ ^ (m + 1) * a = φ * (φ ^ m * a) := by ring
        _ < φ * (φ * L) := by exact mul_lt_mul_of_pos_left h4 hφ
        _ = φ ^ 2 * L := by ring
    exact this

/-- Logarithmic form of `coverTime_bounds`: the first crossing time `k` satisfies
`log_φ (L/(a+b)) ≤ k < 2 + log_φ (L/a)`. -/
theorem coverTime_logb {a b L : ℝ} (ha : 0 < a) (hb : 0 ≤ b) (haL : a < L) :
    ∃ k : ℕ, L ≤ (Nat.fib (k + 1) : ℝ) * a + (Nat.fib k : ℝ) * b ∧
      (∀ j < k, (Nat.fib (j + 1) : ℝ) * a + (Nat.fib j : ℝ) * b < L) ∧
      Real.logb φ (L / (a + b)) ≤ k ∧ (k : ℝ) < 2 + Real.logb φ (L / a) := by
  obtain ⟨k, h1, h2, h3, h4⟩ := coverTime_bounds ha hb haL
  have hφ := Real.goldenRatio_pos
  have hφ1 := Real.one_lt_goldenRatio
  have hL : 0 < L := ha.trans haL
  refine ⟨k, h1, h2, ?_, ?_⟩
  · have hab : 0 < a + b := by linarith
    rw [Real.logb_le_iff_le_rpow hφ1 (div_pos hL hab)]
    rw [Real.rpow_natCast, div_le_iff₀ hab]
    exact h3
  · have : Real.logb φ (φ ^ k * a / (φ ^ 2 * L)) < 0 := by
      apply Real.logb_neg hφ1 (by positivity)
      rw [div_lt_one (by positivity)]
      exact h4
    rw [Real.logb_div (by positivity) (by positivity), Real.logb_mul (by positivity) ha.ne',
      Real.logb_mul (by positivity) hL.ne', Real.logb_pow, Real.logb_pow,
      Real.logb_self_eq_one hφ1] at this
    rw [Real.logb_div hL.ne' ha.ne']
    simp at this
    linarith

/-- **Cover time of a single seed of density `1/N`** (`ℓ_F(0) = 1/N`, `ℓ_M(0) = 0`, threshold
`L = ln N`, `N ≥ 2`): the first `k` with `ℓ_F(k) ≥ ln N` satisfies
`N ln N ≤ φ^k < φ² N ln N`, i.e. `k = log_φ (N ln N) + O(1)` (within `[0, 2)`).
So the u-recursion alone gives the typical-founder time `log_φ N + log_φ ln N`; the extra
`log_φ ln N` is exactly the offset that the lottery over `N` founders must beat. -/
theorem coverTime_seed {N : ℕ} (hN : 2 ≤ N) :
    ∃ k : ℕ, Real.log N ≤ (Nat.fib (k + 1) : ℝ) * (1 / N) ∧
      (∀ j < k, (Nat.fib (j + 1) : ℝ) * (1 / N) < Real.log N) ∧
      (N : ℝ) * Real.log N ≤ φ ^ k ∧ φ ^ k < φ ^ 2 * ((N : ℝ) * Real.log N) := by
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (by omega : 0 < N)
  have hN2 : (2 : ℝ) ≤ N := by exact_mod_cast hN
  have hlog : 1 / 2 < Real.log N := by
    have := Real.log_two_gt_d9
    have : Real.log 2 ≤ Real.log N := Real.log_le_log (by norm_num) hN2
    linarith
  have ha : (0 : ℝ) < 1 / N := by positivity
  have haL : 1 / (N : ℝ) < Real.log N := by
    have : 1 / (N : ℝ) ≤ 1 / 2 := by
      apply one_div_le_one_div_of_le (by norm_num) hN2
    linarith
  obtain ⟨k, h1, h2, h3, h4⟩ := coverTime_bounds (b := 0) ha le_rfl haL
  refine ⟨k, by simpa using h1, fun j hj => by simpa using h2 j hj, ?_, ?_⟩
  · have : Real.log N ≤ φ ^ k * (1 / N) := by simpa using h3
    rw [mul_one_div, le_div_iff₀ hNpos] at this
    linarith
  · have : φ ^ k * (1 / N) < φ ^ 2 * Real.log N := h4
    rw [mul_one_div, div_lt_iff₀ hNpos] at this
    linarith

end Ouroboros.Bees
