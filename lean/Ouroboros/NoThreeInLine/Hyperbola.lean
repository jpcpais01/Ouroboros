import Ouroboros.NoThreeInLine.Basic
/-!
ARCHITECT T024: the elementary core H0 of SKEPTIC's Theorem H (C-062), first half.

Grid `{0,…,p-2}²` (`n = p - 1`); the modular hyperbola `H_k = {(x,y) : (x+1)(y+1) ≡ k (mod p)}`
(this is HJSW's `xy ≡ k` on `{1,…,p-1}²`, shifted by one).

* `hyp_pair_of_squares` : if `k₁ ≠ k₂` are nonzero squares mod an odd prime `p`, then `H_{k₁} ∪ H_{k₂}`
  is NOT no-three-in-line (three of its points lie on the main diagonal `y = x`).

Steps 1–2 of Theorem H (a line meets `H_k` in 0 or 2 points except near the fixed points of the symmetry,
`Q ≤ 4 · #(bad lines) + 2`, distinct bad lines carry distinct triples) live in
`Ouroboros.NoThreeInLine.TheoremH` (namespace `ThmH`: `QA`, `QD`, `QA_le`, `QD_le`, `QA_add_QD_le`,
`not_noThree_of_QA`). HERETIC's parallel T027 copy (`hypQAnti`, …) was merged into it at T035 (one copy kept).
The effective Weil step is in `Ouroboros.NoThreeInLine.Minorant`.
-/
namespace Ouroboros.NoThree

/-- The modular hyperbola `(x+1)(y+1) ≡ k (mod p)` in the `(p-1) × (p-1)` grid. -/
def hyp (p : ℕ) (k : ZMod p) : Finset (Fin (p - 1) × Fin (p - 1)) :=
  Finset.univ.filter (fun q => (((q.1 : ℕ) + 1 : ℕ) : ZMod p) * (((q.2 : ℕ) + 1 : ℕ) : ZMod p) = k)

/-- The diagonal cell attached to a nonzero residue `z` : `(z.val - 1, z.val - 1)`. -/
def diagPt {p : ℕ} [NeZero p] (z : ZMod p) (hz : z ≠ 0) : Fin (p - 1) × Fin (p - 1) :=
  have h : z.val - 1 < p - 1 := by
    have h1 : z.val < p := ZMod.val_lt z
    have h2 : 0 < z.val := by
      rcases Nat.eq_zero_or_pos z.val with h | h
      · exact absurd ((ZMod.val_eq_zero z).mp h) hz
      · exact h
    omega
  (⟨z.val - 1, h⟩, ⟨z.val - 1, h⟩)

lemma diagPt_cast {p : ℕ} [NeZero p] (z : ZMod p) (hz : z ≠ 0) :
    ((((diagPt z hz).1 : ℕ) + 1 : ℕ) : ZMod p) = z ∧ ((((diagPt z hz).2 : ℕ) + 1 : ℕ) : ZMod p) = z := by
  have h2 : 0 < z.val := by
    rcases Nat.eq_zero_or_pos z.val with h | h
    · exact absurd ((ZMod.val_eq_zero z).mp h) hz
    · exact h
  have : z.val - 1 + 1 = z.val := by omega
  simp only [diagPt, this, ZMod.natCast_zmod_val, and_self]

lemma diagPt_mem {p : ℕ} [NeZero p] (z : ZMod p) (hz : z ≠ 0) : diagPt z hz ∈ hyp p (z * z) := by
  unfold hyp
  rw [Finset.mem_filter]
  refine ⟨Finset.mem_univ _, ?_⟩
  rw [(diagPt_cast z hz).1, (diagPt_cast z hz).2]

lemma diagPt_inj {p : ℕ} [NeZero p] {z w : ZMod p} (hz : z ≠ 0) (hw : w ≠ 0)
    (h : diagPt z hz = diagPt w hw) : z = w := by
  have := (diagPt_cast z hz).1
  rw [h, (diagPt_cast w hw).1] at this
  exact this.symm

lemma collinear3_diag {p : ℕ} [NeZero p] {a b c : ZMod p} (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) :
    Collinear3 (toZ (diagPt a ha)) (toZ (diagPt b hb)) (toZ (diagPt c hc)) := by
  unfold Collinear3 toZ diagPt
  simp only

/-- **H0, square case.** Two distinct nonzero squares `k₁ ≠ k₂` mod an odd prime: the union of the
two modular hyperbolas has three points on the diagonal, so it is not no-three-in-line. -/
theorem hyp_pair_of_squares {p : ℕ} [hp : Fact p.Prime] (hp2 : p ≠ 2) {k₁ k₂ : ZMod p}
    (h₁ : IsSquare k₁) (h₂ : IsSquare k₂) (h0₁ : k₁ ≠ 0) (h0₂ : k₂ ≠ 0) (hne : k₁ ≠ k₂) :
    ¬ NoThreeInLine (hyp p k₁ ∪ hyp p k₂) := by
  obtain ⟨r, rfl⟩ := h₁
  obtain ⟨s, rfl⟩ := h₂
  have hr : r ≠ 0 := by rintro rfl; simp at h0₁
  have hs : s ≠ 0 := by rintro rfl; simp at h0₂
  have hnr : -r ≠ 0 := neg_ne_zero.mpr hr
  have hrr : r ≠ -r := by
    intro h
    have h2 : (2 : ZMod p) * r = 0 := by rw [two_mul]; nth_rewrite 2 [h]; ring
    rcases mul_eq_zero.mp h2 with h3 | h3
    · have : ((2 : ℕ) : ZMod p) = 0 := by exact_mod_cast h3
      rw [ZMod.natCast_eq_zero_iff] at this
      have := (Nat.prime_dvd_prime_iff_eq hp.out Nat.prime_two).mp this
      exact hp2 this
    · exact hr h3
  have hsr : s ≠ r := by rintro rfl; exact hne rfl
  have hsnr : s ≠ -r := by rintro rfl; exact hne (by ring)
  intro hS
  refine hS (diagPt r hr) ?_ (diagPt (-r) hnr) ?_ (diagPt s hs) ?_ ?_ ?_ ?_ (collinear3_diag _ _ _)
  · exact Finset.mem_union_left _ (diagPt_mem r hr)
  · exact Finset.mem_union_left _ (by simpa using diagPt_mem (-r) hnr)
  · exact Finset.mem_union_right _ (diagPt_mem s hs)
  · exact fun h => hrr (diagPt_inj hr hnr h)
  · exact fun h => hsr (diagPt_inj hr hs h).symm
  · exact fun h => hsnr (diagPt_inj hnr hs h).symm

/-- The anti-diagonal cell attached to a nonzero residue `z` : `(z.val - 1, (-z).val - 1)`. -/
def antiPt {p : ℕ} [NeZero p] (z : ZMod p) (hz : z ≠ 0) : Fin (p - 1) × Fin (p - 1) :=
  ((diagPt z hz).1, (diagPt (-z) (neg_ne_zero.mpr hz)).1)

lemma antiPt_mem {p : ℕ} [NeZero p] (z : ZMod p) (hz : z ≠ 0) : antiPt z hz ∈ hyp p (-(z * z)) := by
  unfold hyp antiPt
  rw [Finset.mem_filter]
  refine ⟨Finset.mem_univ _, ?_⟩
  simp only
  rw [(diagPt_cast z hz).1, (diagPt_cast (-z) (neg_ne_zero.mpr hz)).1]
  ring

lemma antiPt_inj {p : ℕ} [NeZero p] {z w : ZMod p} (hz : z ≠ 0) (hw : w ≠ 0)
    (h : antiPt z hz = antiPt w hw) : z = w := by
  have := (diagPt_cast z hz).1
  have h1 : (antiPt z hz).1 = (antiPt w hw).1 := by rw [h]
  unfold antiPt at h1
  simp only at h1
  rw [h1, (diagPt_cast w hw).1] at this
  exact this.symm

/-- The coordinates of `antiPt z` add up to `p - 2` (as integers). -/
lemma antiPt_sum {p : ℕ} [NeZero p] (z : ZMod p) (hz : z ≠ 0) :
    (toZ (antiPt z hz)).1 + (toZ (antiPt z hz)).2 = (p : ℤ) - 2 := by
  have : NeZero z := ⟨hz⟩
  have hv := ZMod.val_neg_of_ne_zero z
  have h1 : z.val < p := ZMod.val_lt z
  have h2 : 0 < z.val := by
    rcases Nat.eq_zero_or_pos z.val with h | h
    · exact absurd ((ZMod.val_eq_zero z).mp h) hz
    · exact h
  unfold toZ antiPt diagPt
  simp only
  rw [hv]
  have h3 : p - z.val - 1 + 1 = p - z.val := by omega
  push_cast [Nat.sub_sub, Nat.cast_sub (by omega : 1 ≤ z.val), Nat.cast_sub (by omega : z.val + 1 ≤ p)]
  ring

lemma collinear3_anti {p : ℕ} [NeZero p] {a b c : ZMod p} (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) :
    Collinear3 (toZ (antiPt a ha)) (toZ (antiPt b hb)) (toZ (antiPt c hc)) := by
  have h1 := antiPt_sum a ha
  have h2 := antiPt_sum b hb
  have h3 := antiPt_sum c hc
  unfold Collinear3
  have e2 : (toZ (antiPt b hb)).2 = (p : ℤ) - 2 - (toZ (antiPt b hb)).1 := by linarith
  have e1 : (toZ (antiPt a ha)).2 = (p : ℤ) - 2 - (toZ (antiPt a ha)).1 := by linarith
  have e3 : (toZ (antiPt c hc)).2 = (p : ℤ) - 2 - (toZ (antiPt c hc)).1 := by linarith
  rw [e1, e2, e3]
  ring

/-- **H0, anti-diagonal case.** If `-k₁ ≠ -k₂` are nonzero squares mod an odd prime, three points of
`H_{k₁} ∪ H_{k₂}` lie on the anti-diagonal `x + y = p - 2`. -/
theorem hyp_pair_of_neg_squares {p : ℕ} [hp : Fact p.Prime] (hp2 : p ≠ 2) {k₁ k₂ : ZMod p}
    (h₁ : IsSquare (-k₁)) (h₂ : IsSquare (-k₂)) (h0₁ : k₁ ≠ 0) (h0₂ : k₂ ≠ 0) (hne : k₁ ≠ k₂) :
    ¬ NoThreeInLine (hyp p k₁ ∪ hyp p k₂) := by
  obtain ⟨r, hr'⟩ := h₁
  obtain ⟨s, hs'⟩ := h₂
  have ek₁ : k₁ = -(r * r) := by rw [← hr']; ring
  have ek₂ : k₂ = -(s * s) := by rw [← hs']; ring
  subst ek₁ ek₂
  have hr : r ≠ 0 := by rintro rfl; simp at h0₁
  have hs : s ≠ 0 := by rintro rfl; simp at h0₂
  have hnr : -r ≠ 0 := neg_ne_zero.mpr hr
  have hrr : r ≠ -r := by
    intro h
    have h2 : (2 : ZMod p) * r = 0 := by rw [two_mul]; nth_rewrite 2 [h]; ring
    rcases mul_eq_zero.mp h2 with h3 | h3
    · have : ((2 : ℕ) : ZMod p) = 0 := by exact_mod_cast h3
      rw [ZMod.natCast_eq_zero_iff] at this
      exact hp2 ((Nat.prime_dvd_prime_iff_eq hp.out Nat.prime_two).mp this)
    · exact hr h3
  have hsr : s ≠ r := by rintro rfl; exact hne rfl
  have hsnr : s ≠ -r := by rintro rfl; exact hne (by ring)
  intro hS
  refine hS (antiPt r hr) ?_ (antiPt (-r) hnr) ?_ (antiPt s hs) ?_ ?_ ?_ ?_ (collinear3_anti _ _ _)
  · exact Finset.mem_union_left _ (antiPt_mem r hr)
  · exact Finset.mem_union_left _ (by simpa using antiPt_mem (-r) hnr)
  · exact Finset.mem_union_right _ (antiPt_mem s hs)
  · exact fun h => hrr (antiPt_inj hr hnr h)
  · exact fun h => hsr (antiPt_inj hr hs h).symm
  · exact fun h => hsnr (antiPt_inj hnr hs h).symm

/-- **H0 for `p ≡ 3 (mod 4)`.** If `k₁ ≠ k₂` are nonzero and have the same quadratic character, the
union of the two modular hyperbolas is not no-three-in-line (diagonal if both are squares,
anti-diagonal if both are non-squares, since then `-k₁, -k₂` are squares). -/
theorem hyp_pair_same_char_three_mod_four {p : ℕ} [hp : Fact p.Prime] (h3 : p % 4 = 3) {k₁ k₂ : ZMod p}
    (h0₁ : k₁ ≠ 0) (h0₂ : k₂ ≠ 0) (hne : k₁ ≠ k₂) (hchar : (IsSquare k₁ ↔ IsSquare k₂)) :
    ¬ NoThreeInLine (hyp p k₁ ∪ hyp p k₂) := by
  have hp2 : p ≠ 2 := by rintro rfl; norm_num at h3
  by_cases hsq : IsSquare k₁
  · exact hyp_pair_of_squares hp2 hsq (hchar.mp hsq) h0₁ h0₂ hne
  · have hns1 : ¬ IsSquare (-1 : ZMod p) := by rw [ZMod.exists_sq_eq_neg_one_iff]; omega
    have key : ∀ k : ZMod p, k ≠ 0 → ¬ IsSquare k → IsSquare (-k) := by
      intro k hk hnk
      have hm1 : quadraticChar (ZMod p) (-1) = -1 := quadraticChar_neg_one_iff_not_isSquare.mpr hns1
      have hmk : quadraticChar (ZMod p) k = -1 := quadraticChar_neg_one_iff_not_isSquare.mpr hnk
      have : quadraticChar (ZMod p) (-k) = 1 := by
        rw [show -k = (-1) * k by ring, map_mul, hm1, hmk]; norm_num
      exact (quadraticChar_one_iff_isSquare (neg_ne_zero.mpr hk)).mp this
    exact hyp_pair_of_neg_squares hp2 (key k₁ h0₁ hsq) (key k₂ h0₂ (fun h => hsq (hchar.mpr h))) h0₁ h0₂ hne

end Ouroboros.NoThree
