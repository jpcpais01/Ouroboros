import Mathlib
import Ouroboros.ThreeBody.Modular
import Ouroboros.ThreeBody.Letters

/-!
# Parity (SKEPTIC T040, `work/skeptic_T040_parity.lean`; moved into the module by ARCHITECT): the orientation character χ̂ = det · sgn(mod 2) on GL(2,ℤ)

`χ̂(h) := det h · sgn(h mod 2)`, where `sgn : GL(2,𝔽₂) ≅ S₃ → {±1}`. Through Lemma G (Architect T031),
`φ(h) = (h mod 2, det h)`, so `χ̂(h) = sgn π · det ρ = χ(ĝ)`: the orientation character of the symmetry.

* `chiHat_mul`, `chiHat_conj`, `chiHat_neg` : a homomorphism, a class function, blind to the sign `±`.
* `chiHat_reflProd` : `χ̂(W(s)) = (-1)^{|s|}`   (reflection words: syzygy count parity).
* `chiHat_cfProd`   : `χ̂(∏ [[a,1],[1,0]]) = (-1)^{Σ a}`   (CF words: digit-sum parity).
* `chiHat_realiser` : `χ̂(μ) = 1` for the four label realisers `1, tau, tau2, mu t`.
* `raw_root_chi`    : for the raw root `h = W(a) μ` of a shift symmetry, `χ̂(h) = (-1)^{|a|}`.
* `parity_transfer` : if `h` is (±, GL(2,ℤ)-)conjugate to a CF product over `α`, then `(-1)^{|a|} = (-1)^{Σα}`.

Consequence (with Corollary S, reduction theory R): the **reduced-level** clause `(-1)^{n_s/d} = χ(ĝ)` of
Theorem I.1 follows from the raw-level `shift_parity` without any twisted cyclic reduction: the raw shift
`m`, the reduced shift `n_s/d = Σ(root necklace)` and `χ(ĝ)` all equal `χ̂(h)`.
-/

namespace Ouroboros.ThreeBody.Parity

open Matrix Ouroboros.ThreeBody.Letters

/-- sign of an element of `GL(2,𝔽₂) ≅ S₃` (as a permutation of the three nonzero vectors):
`+1` on the identity and the 3-cycles (trace 1), `-1` on the transpositions. -/
def sgn2 (A : Modular.M2 (ZMod 2)) : ℤ := if A = 1 ∨ A.trace = 1 then 1 else -1

lemma sgn2_mul (A B : Modular.M2 (ZMod 2)) (hA : A.det = 1) (hB : B.det = 1) :
    sgn2 (A * B) = sgn2 A * sgn2 B := by
  unfold sgn2
  rw [det_fin_two] at hA hB
  rw [eta_fin_two A, eta_fin_two B]
  generalize A 0 0 = a, A 0 1 = b, A 1 0 = c, A 1 1 = d at hA ⊢
  generalize B 0 0 = e, B 0 1 = f, B 1 0 = g, B 1 1 = h at hB ⊢
  revert a b c d e f g h; decide

/-- the orientation character on integer matrices. -/
def chiHat (h : M2) : ℤ := h.det * sgn2 (Modular.red h)

lemma red_det_one (h : M2) (hh : h.det = 1 ∨ h.det = -1) : (Modular.red h).det = 1 := by
  rw [Modular.red_det]; rcases hh with e | e <;> rw [e] <;> decide

lemma chiHat_mul (g h : M2) (hg : g.det = 1 ∨ g.det = -1) (hh : h.det = 1 ∨ h.det = -1) :
    chiHat (g * h) = chiHat g * chiHat h := by
  unfold chiHat
  rw [det_mul, Modular.red, map_mul, ← Modular.red, ← Modular.red,
    sgn2_mul _ _ (red_det_one g hg) (red_det_one h hh)]
  ring

lemma chiHat_neg (h : M2) : chiHat (-h) = chiHat h := by
  unfold chiHat
  have e1 : (-h).det = h.det := by rw [det_neg]; simp
  have e2 : Modular.red (-h) = Modular.red h := by
    rw [Modular.red, map_neg, ← Modular.red]
    ext i j; simp [ZModModule.neg_eq_self]
  rw [e1, e2]

lemma chiHat_pm (h : M2) (hh : h.det = 1 ∨ h.det = -1) : chiHat h = 1 ∨ chiHat h = -1 := by
  unfold chiHat sgn2
  rcases hh with e | e <;> rw [e] <;> split_ifs <;> simp

lemma det_pm_mul (g h : M2) (hg : g.det = 1 ∨ g.det = -1) (hh : h.det = 1 ∨ h.det = -1) :
    (g * h).det = 1 ∨ (g * h).det = -1 := by
  rw [det_mul]; rcases hg with e | e <;> rcases hh with f | f <;> rw [e, f] <;> simp

/-- **χ̂ is a class function** (and blind to `±`): `P X = ± Y P`, `det P = ±1` ⇒ `χ̂ X = χ̂ Y`. -/
theorem chiHat_conj (P X Y : M2) (hP : P.det = 1 ∨ P.det = -1) (hX : X.det = 1 ∨ X.det = -1)
    (hY : Y.det = 1 ∨ Y.det = -1) (h : PEq (P * X) (Y * P)) : chiHat X = chiHat Y := by
  have key : chiHat (P * X) = chiHat (Y * P) := by
    rcases h with h | h
    · rw [h]
    · rw [h, chiHat_neg]
  rw [chiHat_mul _ _ hP hX, chiHat_mul _ _ hY hP] at key
  rcases chiHat_pm P hP with e | e <;> rw [e] at key <;> linarith

lemma refl_det_pm (j : ZMod 3) : (refl j).det = 1 ∨ (refl j).det = -1 := Or.inr (refl_det j)

lemma reflProd_det_pm (s : List (ZMod 3)) : (reflProd s).det = 1 ∨ (reflProd s).det = -1 := by
  rw [reflProd_det]; rcases neg_one_pow_eq_or ℤ s.length with e | e <;> simp [e]

lemma chiHat_refl (j : ZMod 3) : chiHat (refl j) = -1 := by
  unfold chiHat sgn2; rw [refl_det, red_refl]; simp

/-- **Reflection words:** `χ̂(W(s)) = (-1)^{|s|}` (parity of the syzygy count). -/
theorem chiHat_reflProd : ∀ s : List (ZMod 3), chiHat (reflProd s) = (-1) ^ s.length
  | [] => by simp [reflProd, chiHat, sgn2, Modular.red]
  | j :: s => by
    have e : reflProd (j :: s) = refl j * reflProd s := by simp [reflProd]
    rw [e, chiHat_mul _ _ (refl_det_pm j) (reflProd_det_pm s), chiHat_refl, chiHat_reflProd s,
      List.length_cons, pow_succ]; ring

/-- the continued-fraction matrix `[[a,1],[1,0]]` (`det = -1`). -/
def cf (a : ℕ) : M2 := !![(a : ℤ), 1; 1, 0]
def cfProd (l : List ℕ) : M2 := (l.map cf).prod

lemma cf_det (a : ℕ) : (cf a).det = -1 := by simp [cf, det_fin_two]

lemma cfProd_det_pm : ∀ l : List ℕ, (cfProd l).det = 1 ∨ (cfProd l).det = -1
  | [] => by simp [cfProd]
  | a :: l => by
    have e : cfProd (a :: l) = cf a * cfProd l := by simp [cfProd]
    rw [e]; exact det_pm_mul _ _ (Or.inr (cf_det a)) (cfProd_det_pm l)

lemma chiHat_cf (a : ℕ) : chiHat (cf a) = (-1) ^ a := by
  unfold chiHat
  rw [cf_det]
  have hr : Modular.red (cf a) = !![((a : ℤ) : ZMod 2), 1; 1, 0] := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [Modular.red, cf]
  rw [hr]
  rcases Nat.even_or_odd a with h | h
  · have h0 : ((a : ℤ) : ZMod 2) = 0 := by
      rw [Int.cast_natCast, ZMod.natCast_eq_zero_iff_even]; exact h
    rw [h0, h.neg_one_pow]; unfold sgn2; decide
  · have h1 : ((a : ℤ) : ZMod 2) = 1 := by
      rw [Int.cast_natCast, ZMod.natCast_eq_one_iff_odd]; exact h
    rw [h1, h.neg_one_pow]; unfold sgn2; decide

/-- **CF words:** `χ̂(∏ [[a,1],[1,0]]) = (-1)^{Σ a}` (parity of the digit sum = of the syzygy count). -/
theorem chiHat_cfProd : ∀ l : List ℕ, chiHat (cfProd l) = (-1) ^ l.sum
  | [] => by simp [cfProd, chiHat, sgn2, Modular.red]
  | a :: l => by
    have e : cfProd (a :: l) = cf a * cfProd l := by simp [cfProd]
    rw [e, chiHat_mul _ _ (Or.inr (cf_det a)) (cfProd_det_pm l), chiHat_cf, chiHat_cfProd l,
      List.sum_cons, pow_add]

/-- the label realisers have `χ̂ = +1` (`det μ = sgn π` for each). -/
theorem chiHat_realiser : chiHat 1 = 1 ∧ chiHat tau = 1 ∧ chiHat tau2 = 1 ∧ ∀ t, chiHat (mu t) = 1 := by
  refine ⟨by simp [chiHat, sgn2, Modular.red], by decide, by decide, ?_⟩
  intro t; fin_cases t <;> decide

/-- **raw roots:** for `h = W(a) μ` with `χ̂(μ) = 1`, `χ̂(h) = (-1)^{|a|}`. -/
theorem raw_root_chi (a : List (ZMod 3)) (μ : M2) (hμ : μ.det = 1 ∨ μ.det = -1) (h1 : chiHat μ = 1) :
    chiHat (reflProd a * μ) = (-1) ^ a.length := by
  rw [chiHat_mul _ _ (reflProd_det_pm a) hμ, h1, chiHat_reflProd, mul_one]

/-- **Parity transfer (replaces twisted cyclic reduction for the parity clause).** If the raw root
`h = W(a) μ` is `±`-conjugate in `GL(2,ℤ)` to the CF product over `α`, then `(-1)^{|a|} = (-1)^{Σα}`.
With `shift_parity` (`(-1)^{|a|} = χ`) this gives `(-1)^{Σα} = χ(ĝ)` at the reduced (CF) level. -/
theorem parity_transfer (a : List (ZMod 3)) (μ : M2) (hμ : μ.det = 1 ∨ μ.det = -1) (h1 : chiHat μ = 1)
    (α : List ℕ) (P : M2) (hP : P.det = 1 ∨ P.det = -1)
    (hconj : PEq (P * (reflProd a * μ)) (cfProd α * P)) :
    ((-1 : ℤ) ^ a.length) = (-1) ^ α.sum := by
  rw [← raw_root_chi a μ hμ h1, ← chiHat_cfProd]
  exact chiHat_conj P _ _ hP (det_pm_mul _ _ (reflProd_det_pm a) hμ) (cfProd_det_pm α) hconj

/-- Lemma D's parity, for free: a reflection word `±`-conjugate to a CF product has `|s| ≡ Σα (mod 2)`. -/
theorem syzygy_digit_parity (s : List (ZMod 3)) (α : List ℕ) (P : M2) (hP : P.det = 1 ∨ P.det = -1)
    (hconj : PEq (P * reflProd s) (cfProd α * P)) : ((-1 : ℤ) ^ s.length) = (-1) ^ α.sum := by
  rw [← chiHat_reflProd, ← chiHat_cfProd]
  exact chiHat_conj P _ _ hP (reflProd_det_pm s) (cfProd_det_pm α) hconj

/-- sanity: the eight. `F = cf 1`, `χ̂(F) = -1` (`φ(F) = σm`, `χ(σm) = -1`), and `W(012012)` has `χ̂ = +1`. -/
example : chiHat (cf 1) = -1 ∧ chiHat (reflProd [0, 1, 2, 0, 1, 2]) = 1 := by
  refine ⟨by rw [chiHat_cf]; norm_num, by rw [chiHat_reflProd]; norm_num⟩

end Ouroboros.ThreeBody.Parity
