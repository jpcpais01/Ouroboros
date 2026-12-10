import Mathlib

/-!
# Three-body problem, Tier I: the modular (PSL(2,ℤ)) core of the choreography selection rule

Session 20261210-three-body, breakout B4 (SKEPTIC). Pure 2×2 integer-matrix algebra; no dynamics.

Setting (not formalized here, see the transcript): for equal masses the shape sphere minus the three
collisions is `ℍ/Γ(2)`, relabelings act through `PSL(2,ℤ)/Γ̄(2) ≅ PSL(2,𝔽₂) ≅ S₃`, and the shape loop of
a periodic orbit is a conjugacy class in `Γ̄(2)`. A choreography gives `w = g³` with `g` mapping to a
3-cycle (Visionary, T005, Theorem C). Elements of `PSL(2,ℤ)` are represented here by integer matrices
of determinant 1 (so every statement about traces must allow the sign `±`, which we do explicitly).

Contents
* `orderOf_red_eq_three_iff` : for `det g = 1`, `g mod 2` has order 3 iff `tr g` is odd.
* `orderOf_red_eq_two_iff`   : for `det g = 1`, `g mod 2` has order 2 iff `tr g` is even and `g ≢ I (mod 2)`.
* `odd_trace_pow_iff`        : `tr (g^k)` is odd iff `tr g` is odd and `3 ∤ k`.
* `trace_cube`               : `tr (g³) = t³ - 3t` (Architect T009, reproved here).
* `trace_eq_of_cube_eq`, `trace_eq_neg_of_cube_eq_neg` : cube roots are pinned by the trace (hyperbolic case).
* `satellite_rule`           : the algebraic form of the `3 ∤ k` rule for satellites `w = g^{3k}`.
* `fig8_eq`, `fig8_cube_root_trace` : the figure-eight class `x y⁻¹ x⁻¹ y` equals `[[3,-1],[1,0]]³`.
* `cf_prod_det`, `odd_length_of_cf_det_neg` : the det-(-1) half of the odd-CF-period rule (Architect T009).
-/

namespace Ouroboros.ThreeBody.Modular

open Matrix

/-- 2×2 matrices. -/
abbrev M2 (R : Type) := Matrix (Fin 2) (Fin 2) R

/-- Reduction mod 2 of an integer matrix. -/
def red (g : M2 ℤ) : M2 (ZMod 2) := (Int.castRingHom (ZMod 2)).mapMatrix g

lemma red_pow (g : M2 ℤ) (k : ℕ) : red (g ^ k) = red g ^ k := map_pow _ _ _

lemma red_trace (g : M2 ℤ) : (red g).trace = (g.trace : ZMod 2) := by
  simp [red, trace_fin_two]

lemma red_det (g : M2 ℤ) : (red g).det = (g.det : ZMod 2) := by
  simp [red, det_fin_two]

/-! ### `SL(2, 𝔽₂) ≅ S₃`: finite checks by `decide` -/

lemma sl2f2_pow_six (M : M2 (ZMod 2)) (h : M.det = 1) : M ^ 6 = 1 := by
  rw [det_fin_two] at h
  rw [eta_fin_two M]
  generalize M 0 0 = a, M 0 1 = b, M 1 0 = c, M 1 1 = d at h ⊢
  revert a b c d; decide

lemma sl2f2_order_three (M : M2 (ZMod 2)) (h : M.det = 1) :
    (M ^ 3 = 1 ∧ M ≠ 1) ↔ M.trace = 1 := by
  rw [det_fin_two] at h
  rw [eta_fin_two M, trace_fin_two]
  generalize M 0 0 = a, M 0 1 = b, M 1 0 = c, M 1 1 = d at h ⊢
  revert a b c d; decide

lemma sl2f2_order_two (M : M2 (ZMod 2)) (h : M.det = 1) :
    (M ^ 2 = 1 ∧ M ≠ 1) ↔ (M.trace = 0 ∧ M ≠ 1) := by
  rw [det_fin_two] at h
  rw [eta_fin_two M, trace_fin_two]
  generalize M 0 0 = a, M 0 1 = b, M 1 0 = c, M 1 1 = d at h ⊢
  revert a b c d; decide

lemma sl2f2_trace_pow (M : M2 (ZMod 2)) (h : M.det = 1) (r : ℕ) (hr : r < 6) :
    (M ^ r).trace = 1 ↔ (M.trace = 1 ∧ r % 3 ≠ 0) := by
  rw [det_fin_two] at h
  rw [eta_fin_two M]
  generalize M 0 0 = a, M 0 1 = b, M 1 0 = c, M 1 1 = d at h ⊢
  have key : ∀ a b c d : ZMod 2, a * d - b * c = 1 → ∀ r : Fin 6,
      ((!![a, b; c, d] ^ (r : ℕ)).trace = 1 ↔ ((!![a, b; c, d]).trace = 1 ∧ (r : ℕ) % 3 ≠ 0)) := by
    decide
  exact key a b c d h ⟨r, hr⟩

/-! ### Theorem C, mod-2 part -/

/-- **`g mod 2` has order 3 in `SL(2,𝔽₂)` iff `tr g` is odd** (for `det g = 1`).
In `S₃ ≅ SL(2,𝔽₂)` the elements of order 3 are exactly the 3-cycles. -/
theorem orderOf_red_eq_three_iff (g : M2 ℤ) (hg : g.det = 1) :
    orderOf (red g) = 3 ↔ Odd g.trace := by
  have : Fact (Nat.Prime 3) := ⟨by norm_num⟩
  rw [orderOf_eq_prime_iff, sl2f2_order_three _ (by rw [red_det, hg]; simp), red_trace,
    ZMod.intCast_eq_one_iff_odd]

/-- **`g mod 2` has order 2 (a transposition of `S₃`) iff `tr g` is even and `g ≢ I mod 2`.** -/
theorem orderOf_red_eq_two_iff (g : M2 ℤ) (hg : g.det = 1) :
    orderOf (red g) = 2 ↔ (Even g.trace ∧ red g ≠ 1) := by
  have : Fact (Nat.Prime 2) := ⟨by norm_num⟩
  rw [orderOf_eq_prime_iff, sl2f2_order_two _ (by rw [red_det, hg]; simp), red_trace,
    ZMod.intCast_eq_zero_iff_even]

/-- **Parity of traces of powers.** For `det g = 1`: `tr (g^k)` is odd iff `tr g` is odd and `3 ∤ k`. -/
theorem odd_trace_pow_iff (g : M2 ℤ) (hg : g.det = 1) (k : ℕ) :
    Odd (g ^ k).trace ↔ (Odd g.trace ∧ ¬ 3 ∣ k) := by
  have hdet : (red g).det = 1 := by rw [red_det, hg]; simp
  rw [← ZMod.intCast_eq_one_iff_odd, ← ZMod.intCast_eq_one_iff_odd, ← red_trace, ← red_trace,
    red_pow, pow_eq_pow_mod k (sl2f2_pow_six _ hdet),
    sl2f2_trace_pow _ hdet _ (Nat.mod_lt _ (by norm_num))]
  have : k % 6 % 3 = k % 3 := Nat.mod_mod_of_dvd k (by norm_num)
  rw [this, Nat.dvd_iff_mod_eq_zero]

/-! ### Traces: Cayley–Hamilton, cubes, hyperbolic growth -/

/-- Cayley–Hamilton for `det g = 1`. -/
lemma sq_eq_trace_smul_sub_one (g : M2 ℤ) (hg : g.det = 1) : g ^ 2 = g.trace • g - 1 := by
  rw [det_fin_two] at hg
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp only [sq, Matrix.mul_apply, Fin.sum_univ_two, trace_fin_two, Matrix.sub_apply,
      Matrix.smul_apply, smul_eq_mul, Matrix.one_apply] <;>
    simp <;>
    first | linear_combination -hg | ring

/-- Chebyshev recursion for traces of powers. -/
lemma trace_pow_add_two (g : M2 ℤ) (hg : g.det = 1) (k : ℕ) :
    (g ^ (k + 2)).trace = g.trace * (g ^ (k + 1)).trace - (g ^ k).trace := by
  have h : g ^ (k + 2) = g.trace • g ^ (k + 1) - g ^ k := by
    rw [pow_add, sq_eq_trace_smul_sub_one g hg, mul_sub, mul_one, mul_smul_comm, ← pow_succ]
  rw [h, trace_sub, trace_smul, smul_eq_mul]

/-- `tr (g³) = t³ - 3t` for `det g = 1` (Visionary T005, Theorem C(a); first verified by the Architect, T009). -/
theorem trace_cube (g : M2 ℤ) (hg : g.det = 1) :
    (g ^ 3).trace = g.trace ^ 3 - 3 * g.trace := by
  rw [det_fin_two] at hg
  simp only [pow_succ, pow_zero, one_mul, Matrix.trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two]
  linear_combination (-3 * (g 0 0 + g 1 1)) * hg

/-- Hyperbolic growth: if `det g = 1` and `tr g ≥ 3` then `tr (g^k)` is strictly increasing from `2`. -/
lemma trace_pow_growth (g : M2 ℤ) (hg : g.det = 1) (ht : 3 ≤ g.trace) (k : ℕ) :
    2 ≤ (g ^ k).trace ∧ (g ^ k).trace + 1 ≤ (g ^ (k + 1)).trace := by
  induction k with
  | zero => simp [trace_one]; omega
  | succ k ih =>
    obtain ⟨h1, h2⟩ := ih
    refine ⟨by omega, ?_⟩
    rw [trace_pow_add_two g hg k]
    nlinarith

lemma three_le_trace_pow (g : M2 ℤ) (hg : g.det = 1) (ht : 3 ≤ g.trace) (k : ℕ) (hk : 1 ≤ k) :
    3 ≤ (g ^ k).trace := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  have := trace_pow_growth g hg ht j
  omega

/-- `t ↦ t³ - 3t` is injective on integers once one of the two values has `|s| ≥ 3`. -/
lemma cubic_inj (t s : ℤ) (hs : 3 ≤ |s|) (h : t ^ 3 - 3 * t = s ^ 3 - 3 * s) : t = s := by
  have hs2 : 9 ≤ s ^ 2 := by nlinarith [sq_abs s, abs_nonneg s]
  have hfac : (t - s) * (t ^ 2 + t * s + s ^ 2 - 3) = 0 := by linear_combination h
  have hpos : 0 < t ^ 2 + t * s + s ^ 2 - 3 := by nlinarith [sq_nonneg (2 * t + s)]
  rcases mul_eq_zero.mp hfac with h1 | h1
  · linarith
  · linarith

/-- A cube root is pinned by its trace: `h³ = s³` with `|tr s| ≥ 3` forces `tr h = tr s`. -/
theorem trace_eq_of_cube_eq (h s : M2 ℤ) (hh : h.det = 1) (hs : s.det = 1)
    (htr : 3 ≤ |s.trace|) (hc : h ^ 3 = s ^ 3) : h.trace = s.trace := by
  have := congrArg Matrix.trace hc
  rw [trace_cube h hh, trace_cube s hs] at this
  exact cubic_inj _ _ htr this

/-- The `PSL` sign: `h³ = -s³` with `|tr s| ≥ 3` forces `tr h = -tr s`. -/
theorem trace_eq_neg_of_cube_eq_neg (h s : M2 ℤ) (hh : h.det = 1) (hs : s.det = 1)
    (htr : 3 ≤ |s.trace|) (hc : h ^ 3 = -s ^ 3) : h.trace = -s.trace := by
  have hs' : (-s).det = 1 := by rw [det_fin_two] at hs ⊢; simp; linarith
  have hc' : h ^ 3 = (-s) ^ 3 := by rw [hc]; noncomm_ring
  have := trace_eq_of_cube_eq h (-s) hh hs' (by simpa [trace_neg, abs_neg] using htr) hc'
  simpa [trace_neg] using this

/-! ### The satellite rule (Theorem C(d), algebraic form) -/

/-- **Satellite rule.** Let `g` have `det g = 1` and `tr g ≥ 3` (hyperbolic; in `PSL(2,ℤ)` the sign of
`g` can always be chosen so). For `k ≥ 1`, the class `g^{3k}` (up to the `PSL` sign) has a cube root
`h ∈ SL(2,ℤ)` whose image mod 2 is a 3-cycle (`tr h` odd) **iff** `tr g` is odd and `3 ∤ k`.
With `g = [[3,-1],[1,0]]` (so `g³` is the figure-eight class) this is Šuvakov's `3 ∤ k` rule for
choreographic satellites `w₈^k`, as a statement about matrices. -/
theorem satellite_rule (g : M2 ℤ) (hg : g.det = 1) (ht : 3 ≤ g.trace) (k : ℕ) (hk : 1 ≤ k) :
    (∃ h : M2 ℤ, h.det = 1 ∧ Odd h.trace ∧ (h ^ 3 = g ^ (3 * k) ∨ h ^ 3 = -g ^ (3 * k))) ↔
      (Odd g.trace ∧ ¬ 3 ∣ k) := by
  have hdk : (g ^ k).det = 1 := by rw [det_pow, hg, one_pow]
  have h3k : g ^ (3 * k) = (g ^ k) ^ 3 := by rw [← pow_mul, mul_comm]
  have htr : 3 ≤ |(g ^ k).trace| := by
    have := three_le_trace_pow g hg ht k hk
    rw [abs_of_nonneg (by omega)]; exact this
  rw [← odd_trace_pow_iff g hg k]
  constructor
  · rintro ⟨h, hh, hodd, hc | hc⟩
    · rw [h3k] at hc
      rwa [← trace_eq_of_cube_eq h _ hh hdk htr hc]
    · rw [h3k] at hc
      have := trace_eq_neg_of_cube_eq_neg h _ hh hdk htr hc
      rw [this, odd_neg] at hodd; exact hodd
  · intro hodd
    exact ⟨g ^ k, hdk, hodd, Or.inl h3k.symm⟩

/-! ### The figure-eight class -/

/-- The free generators of `Γ̄(2)` (Visionary T005 convention: Šuvakov's `a ↦ x`, `b ↦ y⁻¹`). -/
def xM : M2 ℤ := !![1, 2; 0, 1]
def yM : M2 ℤ := !![1, 0; -2, 1]
def xInv : M2 ℤ := !![1, -2; 0, 1]
def yInv : M2 ℤ := !![1, 0; 2, 1]
/-- The golden (trace-3) element: the cube root of the figure-eight class. -/
def g8 : M2 ℤ := !![3, -1; 1, 0]

lemma xInv_spec : xM * xInv = 1 ∧ xInv * xM = 1 := by decide
lemma yInv_spec : yM * yInv = 1 ∧ yInv * yM = 1 := by decide

/-- `x`, `y` and `x y` are the three puncture loops: each is parabolic (`|tr| = 2`), and `x, y ∈ Γ(2)`. -/
lemma punctures : xM.trace = 2 ∧ yM.trace = 2 ∧ (xM * yM).trace = -2 ∧
    red xM = 1 ∧ red yM = 1 := by
  refine ⟨by decide, by decide, by decide, ?_, ?_⟩ <;>
    ext i j <;> fin_cases i <;> fin_cases j <;> simp [red, xM, yM] <;> decide

/-- **The figure-eight class is a cube:** `abAB ↦ x y⁻¹ x⁻¹ y = [[21,-8],[8,-3]] = g8³` (exact equality of
matrices, not only up to conjugacy or sign), with trace 18. -/
theorem fig8_eq : xM * yInv * xInv * yM = g8 ^ 3 ∧ g8 ^ 3 = !![21, -8; 8, -3] ∧
    (g8 ^ 3).trace = 18 := by
  decide

lemma g8_det : g8.det = 1 := by decide

/-- `g8 mod 2` is a 3-cycle (`tr g8 = 3`). -/
theorem g8_orderOf_red : orderOf (red g8) = 3 :=
  (orderOf_red_eq_three_iff g8 g8_det).2 (by decide)

/-- Every cube root of `±w₈` in `SL(2,ℤ)` has trace `±3`: the figure-eight's cube root is the systole
class (trace 3), whatever root is chosen. -/
theorem fig8_cube_root_trace (h : M2 ℤ) (hh : h.det = 1) :
    (h ^ 3 = xM * yInv * xInv * yM → h.trace = 3) ∧
    (h ^ 3 = -(xM * yInv * xInv * yM) → h.trace = -3) := by
  have htr : 3 ≤ |g8.trace| := by decide
  rw [fig8_eq.1]
  exact ⟨fun hc => by simpa [g8, trace_fin_two] using trace_eq_of_cube_eq h g8 hh g8_det htr hc,
    fun hc => by simpa [g8, trace_fin_two] using trace_eq_neg_of_cube_eq_neg h g8 hh g8_det htr hc⟩

/-- **Satellites of the eight.** For `k ≥ 1`, `w₈^k` (up to sign) is the cube of an element that is a
3-cycle mod 2 iff `3 ∤ k`. -/
theorem fig8_satellite_rule (k : ℕ) (hk : 1 ≤ k) :
    (∃ h : M2 ℤ, h.det = 1 ∧ Odd h.trace ∧
      (h ^ 3 = (xM * yInv * xInv * yM) ^ k ∨ h ^ 3 = -(xM * yInv * xInv * yM) ^ k)) ↔ ¬ 3 ∣ k := by
  have h := satellite_rule g8 g8_det (by decide) k hk
  rw [fig8_eq.1, ← pow_mul]
  rw [h]
  have : Odd g8.trace := by decide
  simp [this]

/-! ### Continued-fraction matrices: the det half of the odd-period rule (Architect T009) -/

/-- The continued-fraction matrix `[[a,1],[1,0]]`. -/
def cf (a : ℤ) : M2 ℤ := !![a, 1; 1, 0]

lemma cf_det (a : ℤ) : (cf a).det = -1 := by simp [cf, det_fin_two]

theorem cf_prod_det (l : List ℤ) : (l.map cf).prod.det = (-1) ^ l.length := by
  induction l with
  | nil => simp
  | cons a l ih => simp [List.prod_cons, det_mul, cf_det, ih, pow_succ, mul_comm]

/-- If a product of CF matrices (or its negative) has determinant `-1`, it has an odd number of digits. -/
theorem odd_length_of_cf_det_neg (l : List ℤ) (ε : ℤ) (hε : ε = 1 ∨ ε = -1)
    (h : (ε • (l.map cf).prod).det = -1) : Odd l.length := by
  have hε2 : ε ^ 2 = 1 := by rcases hε with rfl | rfl <;> norm_num
  rw [det_smul, cf_prod_det] at h
  simp only [Fintype.card_fin, hε2, one_mul] at h
  rcases Nat.even_or_odd l.length with he | ho
  · rw [he.neg_one_pow] at h; norm_num at h
  · exact ho

end Ouroboros.ThreeBody.Modular
