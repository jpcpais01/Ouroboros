import Ouroboros.NoThreeInLine.Basic
/-!
ARCHITECT T024: the elementary core H0 of SKEPTIC's Theorem H (C-062), first half.

Grid `{0,…,p-2}²` (`n = p - 1`); the modular hyperbola `H_k = {(x,y) : (x+1)(y+1) ≡ k (mod p)}`
(this is HJSW's `xy ≡ k` on `{1,…,p-1}²`, shifted by one).

* `hyp_pair_of_squares` : if `k₁ ≠ k₂` are nonzero squares mod an odd prime `p`, then `H_{k₁} ∪ H_{k₂}`
  is NOT no-three-in-line (three of its points lie on the main diagonal `y = x`).

HERETIC T027 (ARCHITECT's "Lean 1"): steps 1–2 of Theorem H, fully combinatorial.
* Step 1: `H_k` meets every anti-diagonal `x + y = s` (label `lineAnti`) and every diagonal
  (label `lineDiag = x + (p - 2 - y)`) in at most two points (`hyp_anti_card_le_two`,
  `hyp_diag_card_le_two`), and in exactly one only through a point with `s = 2x`, `(x+1)² = ±k`
  (`hyp_anti_card_one`, `hyp_diag_card_one`; parity form `hyp_anti_even`, `hyp_diag_even`);
  at most two such lines per `k` (`card_anti_odd_le_two`, `card_diag_odd_le_two`).
* Step 2: a shared line (not 1+1) kills the pair (`hyp_pair_common_anti`, `hyp_pair_common_diag`);
  with `Q = hypQAnti p k₁ k₂ = #{(P₁,P₂) ∈ H_{k₁} × H_{k₂} : x₁ + y₁ = x₂ + y₂}`,
  `Q ≤ 4 · #(anti-diagonals with ≥ 3 points) + 2` (`hypQAnti_le`), same for diagonals (`hypQDiag_le`),
  `hypQDiag p k₁ k₂ = hypQAnti p (-k₁) (-k₂)` (step 4, `hypQDiag_eq_hypQAnti_neg`), and
  `hyp_pair_of_Q` : `Q > 2` on either family ⇒ not no-three-in-line.
  The abstract double count is `pair_count_le`. Only Theorem H's step 3 (`Q ≈ 2p/3`, Weil) is missing.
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

/-! ### Theorem H, steps 1–2 (HERETIC T027) -/

section Counting

/-- **Abstract double count.** `A`, `B` disjoint, `L` a line label with values `< N`; every label class
of `A` and of `B` has at most two elements. Then the number of pairs `(a, b) ∈ A × B` on a common
label is at most `4 · #{labels carrying ≥ 3 points of A ∪ B} + #{labels where A and B have exactly one
point each}`. -/
theorem pair_count_le {α : Type*} [DecidableEq α] (A B : Finset α) (L : α → ℕ) (N : ℕ)
    (hLA : ∀ a ∈ A, L a < N) (hdisj : Disjoint A B)
    (hA : ∀ s, (A.filter (fun a => L a = s)).card ≤ 2)
    (hB : ∀ s, (B.filter (fun a => L a = s)).card ≤ 2) :
    ((A ×ˢ B).filter (fun ab => L ab.1 = L ab.2)).card ≤
      4 * ((Finset.range N).filter
          (fun s => 3 ≤ ((A ∪ B).filter (fun a => L a = s)).card)).card +
        ((Finset.range N).filter (fun s => (A.filter (fun a => L a = s)).card = 1 ∧
          (B.filter (fun a => L a = s)).card = 1)).card := by
  classical
  -- fibre decomposition of the pair count over the common label
  have hfib : ((A ×ˢ B).filter (fun ab => L ab.1 = L ab.2)).card =
      ∑ s ∈ Finset.range N, (A.filter (fun a => L a = s)).card *
        (B.filter (fun a => L a = s)).card := by
    rw [Finset.card_eq_sum_card_fiberwise (f := fun ab : α × α => L ab.1) (t := Finset.range N)]
    · refine Finset.sum_congr rfl (fun s _ => ?_)
      rw [← Finset.card_product]
      congr 1
      ext ⟨a, b⟩
      simp only [Finset.mem_filter, Finset.mem_product]
      constructor
      · rintro ⟨⟨⟨ha, hb⟩, h⟩, hs⟩
        exact ⟨⟨ha, hs⟩, ⟨hb, h ▸ hs⟩⟩
      · rintro ⟨⟨ha, hs⟩, ⟨hb, hs'⟩⟩
        exact ⟨⟨⟨ha, hb⟩, hs.trans hs'.symm⟩, hs⟩
    · intro ab hab
      exact Finset.mem_range.mpr (hLA _ (Finset.mem_product.mp (Finset.mem_filter.mp hab).1).1)
  rw [hfib, Finset.card_filter, Finset.card_filter, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum (fun s _ => ?_)
  have hu : ((A ∪ B).filter (fun a => L a = s)).card =
      (A.filter (fun a => L a = s)).card + (B.filter (fun a => L a = s)).card := by
    rw [Finset.filter_union]
    exact Finset.card_union_of_disjoint (Finset.disjoint_filter_filter hdisj)
  rw [hu]
  have h1 := hA s
  have h2 := hB s
  generalize (A.filter (fun a => L a = s)).card = a at h1 ⊢
  generalize (B.filter (fun a => L a = s)).card = b at h2 ⊢
  interval_cases a <;> interval_cases b <;> simp

/-- If a label class of `S` has three points and every label class is collinear, `S` is not
no-three-in-line. -/
theorem not_noThree_of_label {n : ℕ} (S : Finset (Fin n × Fin n)) (L : Fin n × Fin n → ℕ) (s : ℕ)
    (hcol : ∀ a b c : Fin n × Fin n, L a = s → L b = s → L c = s → Collinear3 (toZ a) (toZ b) (toZ c))
    (h3 : 3 ≤ (S.filter (fun a => L a = s)).card) : ¬ NoThreeInLine S := by
  obtain ⟨a, ha, b, hb, c, hc, hab, hac, hbc⟩ :=
    Finset.two_lt_card.mp (by omega : 2 < (S.filter (fun a => L a = s)).card)
  simp only [Finset.mem_filter] at ha hb hc
  intro hS
  exact hS a ha.1 b hb.1 c hc.1 hab hac hbc (hcol a b c ha.2 hb.2 hc.2)

end Counting

section Lines

variable {p : ℕ}

/-- The anti-diagonal label `x + y`. -/
def lineAnti (q : Fin (p - 1) × Fin (p - 1)) : ℕ := (q.1 : ℕ) + (q.2 : ℕ)

/-- The diagonal label `x + (p - 2 - y)` (constant exactly on the lines `x - y = const`). -/
def lineDiag (q : Fin (p - 1) × Fin (p - 1)) : ℕ := (q.1 : ℕ) + (p - 2 - (q.2 : ℕ))

lemma lineAnti_lt (q : Fin (p - 1) × Fin (p - 1)) : lineAnti q < 2 * p := by
  unfold lineAnti; have := q.1.2; have := q.2.2; omega

lemma lineDiag_lt (q : Fin (p - 1) × Fin (p - 1)) : lineDiag q < 2 * p := by
  unfold lineDiag; have := q.1.2; have := q.2.2; omega

lemma collinear_lineAnti (a b c : Fin (p - 1) × Fin (p - 1)) (s : ℕ) (ha : lineAnti a = s) (hb : lineAnti b = s)
    (hc : lineAnti c = s) : Collinear3 (toZ a) (toZ b) (toZ c) := by
  unfold lineAnti at ha hb hc
  unfold Collinear3 toZ
  simp only
  have ha' : ((a.1 : ℕ) : ℤ) + ((a.2 : ℕ) : ℤ) = (s : ℤ) := by exact_mod_cast ha
  have hb' : ((b.1 : ℕ) : ℤ) + ((b.2 : ℕ) : ℤ) = (s : ℤ) := by exact_mod_cast hb
  have hc' : ((c.1 : ℕ) : ℤ) + ((c.2 : ℕ) : ℤ) = (s : ℤ) := by exact_mod_cast hc
  linear_combination (((b.1 : ℕ) : ℤ) - ((a.1 : ℕ) : ℤ)) * (hc' - ha') -
    (((c.1 : ℕ) : ℤ) - ((a.1 : ℕ) : ℤ)) * (hb' - ha')

lemma collinear_lineDiag (a b c : Fin (p - 1) × Fin (p - 1)) (s : ℕ) (ha : lineDiag a = s) (hb : lineDiag b = s)
    (hc : lineDiag c = s) : Collinear3 (toZ a) (toZ b) (toZ c) := by
  unfold lineDiag at ha hb hc
  have := a.2.2; have := b.2.2; have := c.2.2
  have ha' : ((a.1 : ℕ) : ℤ) - ((a.2 : ℕ) : ℤ) = (s : ℤ) - (p : ℤ) + 2 := by omega
  have hb' : ((b.1 : ℕ) : ℤ) - ((b.2 : ℕ) : ℤ) = (s : ℤ) - (p : ℤ) + 2 := by omega
  have hc' : ((c.1 : ℕ) : ℤ) - ((c.2 : ℕ) : ℤ) = (s : ℤ) - (p : ℤ) + 2 := by omega
  unfold Collinear3 toZ
  simp only
  linear_combination -(((b.1 : ℕ) : ℤ) - ((a.1 : ℕ) : ℤ)) * (hc' - ha') +
    (((c.1 : ℕ) : ℤ) - ((a.1 : ℕ) : ℤ)) * (hb' - ha')

end Lines

section Quadratic

variable {p : ℕ} [hp : Fact p.Prime]

/-- The shifted coordinate `x + 1` as a residue. -/
abbrev hypX (x : Fin (p - 1)) : ZMod p := (((x : ℕ) + 1 : ℕ) : ZMod p)

lemma hypX_inj {x y : Fin (p - 1)} (h : hypX x = hypX y) : x = y := by
  have h1 := x.2
  have h2 := y.2
  have hp1 := hp.out.one_lt
  unfold hypX at h
  rw [ZMod.natCast_eq_natCast_iff'] at h
  rw [Nat.mod_eq_of_lt (by omega), Nat.mod_eq_of_lt (by omega)] at h
  exact Fin.ext (by omega)

/-- A quadratic `X (c - X) = k` has at most two roots among the residues `x + 1`, `x < p - 1`. -/
lemma card_quad_le_two (c k : ZMod p) :
    (Finset.univ.filter (fun x : Fin (p - 1) => hypX x * (c - hypX x) = k)).card ≤ 2 := by
  by_contra hcon
  obtain ⟨x, hx, y, hy, z, hz, hxy, hxz, hyz⟩ := Finset.two_lt_card.mp
    (by omega : 2 < (Finset.univ.filter (fun x : Fin (p - 1) => hypX x * (c - hypX x) = k)).card)
  simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hx hy hz
  have key : ∀ u v : Fin (p - 1), u ≠ v → hypX u * (c - hypX u) = k → hypX v * (c - hypX v) = k →
      c = hypX u + hypX v := by
    intro u v huv hu hv
    have : (hypX u - hypX v) * (c - hypX u - hypX v) = 0 := by linear_combination hu - hv
    rcases mul_eq_zero.mp this with h | h
    · exact absurd (hypX_inj (sub_eq_zero.mp h)) huv
    · linear_combination h
  have e1 := key x y hxy hx hy
  have e2 := key x z hxz hx hz
  exact hyz (hypX_inj (by linear_combination e2 - e1))

end Quadratic

section Hyp

variable {p : ℕ} [hp : Fact p.Prime]

lemma mem_hyp {k : ZMod p} {q : Fin (p - 1) × Fin (p - 1)} : q ∈ hyp p k ↔ hypX q.1 * hypX q.2 = k := by
  simp [hyp, hypX]

lemma hyp_disjoint {k₁ k₂ : ZMod p} (h : k₁ ≠ k₂) : Disjoint (hyp p k₁) (hyp p k₂) := by
  rw [Finset.disjoint_left]
  intro q h1 h2
  rw [mem_hyp] at h1 h2
  exact h (h1.symm.trans h2)

/-- The reflection `y ↦ p - 2 - y` of `{0, …, p - 2}`. -/
def revFin (y : Fin (p - 1)) : Fin (p - 1) := ⟨p - 2 - (y : ℕ), by have := y.2; omega⟩

omit hp in
lemma revFin_val (y : Fin (p - 1)) : ((revFin y : Fin (p - 1)) : ℕ) = p - 2 - (y : ℕ) := rfl

omit hp in
lemma revFin_revFin (y : Fin (p - 1)) : revFin (revFin y) = y := by
  apply Fin.ext; rw [revFin_val, revFin_val]; have := y.2; omega

lemma hypX_revFin (y : Fin (p - 1)) : hypX (revFin y) = - hypX y := by
  have hy := y.2
  have e : (p - 2 - (y : ℕ) + 1) + ((y : ℕ) + 1) = p := by omega
  have e' : hypX (revFin y) + hypX y = 0 := by
    unfold hypX
    rw [revFin_val, ← Nat.cast_add, e, ZMod.natCast_self]
  linear_combination e'

/-- On the anti-diagonal `x + y = s` one has `Y = (s + 2) - X` (with `X = x + 1`, `Y = y + 1`). -/
lemma hypX_anti {q : Fin (p - 1) × Fin (p - 1)} {s : ℕ} (h : lineAnti q = s) :
    hypX q.2 = ((s + 2 : ℕ) : ZMod p) - hypX q.1 := by
  unfold lineAnti at h
  unfold hypX
  subst h
  push_cast
  ring

/-- On the diagonal class `lineDiag = s` one has `Y = X - (s + 2)`. -/
lemma hypX_diag {q : Fin (p - 1) × Fin (p - 1)} {s : ℕ} (h : lineDiag q = s) :
    hypX q.2 = hypX q.1 - ((s + 2 : ℕ) : ZMod p) := by
  unfold lineDiag at h
  have hq := q.2.2
  have e : ((q.2 : ℕ) + 1) + (s + 2) = ((q.1 : ℕ) + 1) + p := by omega
  have e' : hypX q.2 + ((s + 2 : ℕ) : ZMod p) = hypX q.1 := by
    unfold hypX
    rw [← Nat.cast_add, e, Nat.cast_add, ZMod.natCast_self, add_zero]
  linear_combination e'

/-- A family of grid points, injective in the first coordinate, whose `X` all solve one quadratic
`X (c - X) = k`, has at most two members. -/
lemma card_le_two_of_quad (S : Finset (Fin (p - 1) × Fin (p - 1))) (c k : ZMod p)
    (h : ∀ q ∈ S, hypX q.1 * (c - hypX q.1) = k) (hinj : ∀ q ∈ S, ∀ r ∈ S, q.1 = r.1 → q = r) :
    S.card ≤ 2 := by
  calc S.card ≤ (Finset.univ.filter (fun x : Fin (p - 1) => hypX x * (c - hypX x) = k)).card := by
        apply Finset.card_le_card_of_injOn (fun q => q.1)
        · intro q hq
          simp only [Finset.coe_filter, Finset.mem_univ, true_and, Set.mem_ofPred_eq]
          exact h q hq
        · intro q hq r hr e
          exact hinj q hq r hr e
    _ ≤ 2 := card_quad_le_two c k

/-- **Step 1a.** A modular hyperbola meets every anti-diagonal in at most two points. -/
theorem hyp_anti_card_le_two (k : ZMod p) (s : ℕ) :
    ((hyp p k).filter (fun q => lineAnti q = s)).card ≤ 2 := by
  apply card_le_two_of_quad _ ((s + 2 : ℕ) : ZMod p) k
  · intro q hq
    rw [Finset.mem_filter, mem_hyp] at hq
    rw [← hq.1, hypX_anti hq.2]
  · intro q hq r hr e
    rw [Finset.mem_filter] at hq hr
    have h1 := hq.2
    have h2 := hr.2
    unfold lineAnti at h1 h2
    have e1 : (q.1 : ℕ) = r.1 := congrArg Fin.val e
    exact Prod.ext e (Fin.ext (by omega))

/-- **Step 1a, diagonals.** A modular hyperbola meets every diagonal in at most two points. -/
theorem hyp_diag_card_le_two (k : ZMod p) (s : ℕ) :
    ((hyp p k).filter (fun q => lineDiag q = s)).card ≤ 2 := by
  apply card_le_two_of_quad _ ((s + 2 : ℕ) : ZMod p) (-k)
  · intro q hq
    rw [Finset.mem_filter, mem_hyp] at hq
    rw [← hq.1, hypX_diag hq.2]
    ring
  · intro q hq r hr e
    rw [Finset.mem_filter] at hq hr
    have h1 := hq.2
    have h2 := hr.2
    unfold lineDiag at h1 h2
    have e1 : (q.1 : ℕ) = r.1 := congrArg Fin.val e
    have := q.2.2
    have := r.2.2
    exact Prod.ext e (Fin.ext (by omega))

/-- **Step 1b (symmetry).** If an anti-diagonal meets `H_k` in exactly one point, that point is on the
main diagonal: `s = 2x` with `X² = k`. -/
theorem hyp_anti_card_one {k : ZMod p} {s : ℕ}
    (h : ((hyp p k).filter (fun q => lineAnti q = s)).card = 1) :
    ∃ x : Fin (p - 1), 2 * (x : ℕ) = s ∧ hypX x * hypX x = k := by
  obtain ⟨q, hq⟩ := Finset.card_eq_one.mp h
  have hmem : q ∈ (hyp p k).filter (fun q => lineAnti q = s) := by
    rw [hq]; exact Finset.mem_singleton_self q
  rw [Finset.mem_filter, mem_hyp] at hmem
  have hsw : (q.2, q.1) ∈ (hyp p k).filter (fun q => lineAnti q = s) := by
    rw [Finset.mem_filter, mem_hyp]
    refine ⟨by rw [mul_comm]; exact hmem.1, ?_⟩
    have := hmem.2
    unfold lineAnti at this ⊢
    simp only
    omega
  rw [hq, Finset.mem_singleton] at hsw
  have e : q.2 = q.1 := congrArg Prod.fst hsw
  refine ⟨q.1, ?_, ?_⟩
  · have := hmem.2
    unfold lineAnti at this
    rw [e] at this
    omega
  · have := hmem.1
    rw [e] at this
    exact this

/-- **Step 1b, diagonals.** If a diagonal meets `H_k` in exactly one point, then `s = 2x` with
`X² = -k` (the point lies on the anti-diagonal `x + y = p - 2`). -/
theorem hyp_diag_card_one {k : ZMod p} {s : ℕ}
    (h : ((hyp p k).filter (fun q => lineDiag q = s)).card = 1) :
    ∃ x : Fin (p - 1), 2 * (x : ℕ) = s ∧ hypX x * hypX x = -k := by
  obtain ⟨q, hq⟩ := Finset.card_eq_one.mp h
  have hmem : q ∈ (hyp p k).filter (fun q => lineDiag q = s) := by
    rw [hq]; exact Finset.mem_singleton_self q
  rw [Finset.mem_filter, mem_hyp] at hmem
  have hsw : (revFin q.2, revFin q.1) ∈ (hyp p k).filter (fun q => lineDiag q = s) := by
    rw [Finset.mem_filter, mem_hyp]
    refine ⟨by rw [hypX_revFin, hypX_revFin, ← hmem.1]; ring, ?_⟩
    have hs := hmem.2
    have hq1 := q.1.2
    have hq2 := q.2.2
    unfold lineDiag at hs ⊢
    simp only [revFin_val]
    omega
  rw [hq, Finset.mem_singleton] at hsw
  have e : revFin q.2 = q.1 := congrArg Prod.fst hsw
  have e1 : hypX q.2 = - hypX q.1 := by rw [← e, hypX_revFin, neg_neg]
  refine ⟨q.1, ?_, ?_⟩
  · have := hmem.2
    have h2 : (q.1 : ℕ) = p - 2 - (q.2 : ℕ) := by rw [← e, revFin_val]
    unfold lineDiag at this
    omega
  · have := hmem.1
    rw [e1] at this
    linear_combination -this

/-- **Step 1 (as stated in T024).** Each `H_k` meets each anti-diagonal in an even number of points,
except anti-diagonals `x + y = 2x₀` through a diagonal point `(x₀, x₀)` of `H_k`. -/
theorem hyp_anti_even (k : ZMod p) (s : ℕ) :
    Even ((hyp p k).filter (fun q => lineAnti q = s)).card ∨
      ∃ x : Fin (p - 1), 2 * (x : ℕ) = s ∧ hypX x * hypX x = k := by
  have h2 := hyp_anti_card_le_two k s
  interval_cases hc : ((hyp p k).filter (fun q => lineAnti q = s)).card
  · left; exact ⟨0, rfl⟩
  · right; exact hyp_anti_card_one hc
  · left; exact ⟨1, rfl⟩

/-- **Step 1, diagonals.** -/
theorem hyp_diag_even (k : ZMod p) (s : ℕ) :
    Even ((hyp p k).filter (fun q => lineDiag q = s)).card ∨
      ∃ x : Fin (p - 1), 2 * (x : ℕ) = s ∧ hypX x * hypX x = -k := by
  have h2 := hyp_diag_card_le_two k s
  interval_cases hc : ((hyp p k).filter (fun q => lineDiag q = s)).card
  · left; exact ⟨0, rfl⟩
  · right; exact hyp_diag_card_one hc
  · left; exact ⟨1, rfl⟩

/-- At most two anti-diagonals meet `H_k` in exactly one point. -/
lemma card_anti_odd_le_two (k : ZMod p) (N : ℕ) :
    ((Finset.range N).filter (fun s => ((hyp p k).filter (fun q => lineAnti q = s)).card = 1)).card ≤ 2 := by
  calc _ ≤ ((Finset.univ.filter (fun x : Fin (p - 1) => hypX x * (0 - hypX x) = -k)).image
            (fun x : Fin (p - 1) => 2 * (x : ℕ))).card := by
        apply Finset.card_le_card
        intro s hs
        rw [Finset.mem_filter] at hs
        obtain ⟨x, hx, hxk⟩ := hyp_anti_card_one hs.2
        rw [Finset.mem_image]
        refine ⟨x, ?_, hx⟩
        simp only [Finset.mem_filter, Finset.mem_univ, true_and]
        linear_combination -hxk
    _ ≤ _ := Finset.card_image_le
    _ ≤ 2 := card_quad_le_two 0 (-k)

/-- At most two diagonals meet `H_k` in exactly one point. -/
lemma card_diag_odd_le_two (k : ZMod p) (N : ℕ) :
    ((Finset.range N).filter (fun s => ((hyp p k).filter (fun q => lineDiag q = s)).card = 1)).card ≤ 2 := by
  calc _ ≤ ((Finset.univ.filter (fun x : Fin (p - 1) => hypX x * (0 - hypX x) = k)).image
            (fun x : Fin (p - 1) => 2 * (x : ℕ))).card := by
        apply Finset.card_le_card
        intro s hs
        rw [Finset.mem_filter] at hs
        obtain ⟨x, hx, hxk⟩ := hyp_diag_card_one hs.2
        rw [Finset.mem_image]
        refine ⟨x, ?_, hx⟩
        simp only [Finset.mem_filter, Finset.mem_univ, true_and]
        linear_combination -hxk
    _ ≤ _ := Finset.card_image_le
    _ ≤ 2 := card_quad_le_two 0 k

/-- **Step 2 (a shared anti-diagonal).** `k₁ ≠ k₂`: if the anti-diagonal `x + y = s` meets both
`H_{k₁}` and `H_{k₂}`, and not in exactly one point each, then `H_{k₁} ∪ H_{k₂}` is not
no-three-in-line. -/
theorem hyp_pair_common_anti {k₁ k₂ : ZMod p} (hne : k₁ ≠ k₂) (s : ℕ)
    (h₁ : 1 ≤ ((hyp p k₁).filter (fun q => lineAnti q = s)).card)
    (h₂ : 1 ≤ ((hyp p k₂).filter (fun q => lineAnti q = s)).card)
    (hodd : ¬ (((hyp p k₁).filter (fun q => lineAnti q = s)).card = 1 ∧
      ((hyp p k₂).filter (fun q => lineAnti q = s)).card = 1)) :
    ¬ NoThreeInLine (hyp p k₁ ∪ hyp p k₂) := by
  apply not_noThree_of_label _ lineAnti s (fun a b c ha hb hc => collinear_lineAnti a b c s ha hb hc)
  rw [Finset.filter_union, Finset.card_union_of_disjoint
    (Finset.disjoint_filter_filter (hyp_disjoint hne))]
  omega

/-- **Step 2, diagonals.** -/
theorem hyp_pair_common_diag {k₁ k₂ : ZMod p} (hne : k₁ ≠ k₂) (s : ℕ)
    (h₁ : 1 ≤ ((hyp p k₁).filter (fun q => lineDiag q = s)).card)
    (h₂ : 1 ≤ ((hyp p k₂).filter (fun q => lineDiag q = s)).card)
    (hodd : ¬ (((hyp p k₁).filter (fun q => lineDiag q = s)).card = 1 ∧
      ((hyp p k₂).filter (fun q => lineDiag q = s)).card = 1)) :
    ¬ NoThreeInLine (hyp p k₁ ∪ hyp p k₂) := by
  apply not_noThree_of_label _ lineDiag s (fun a b c ha hb hc => collinear_lineDiag a b c s ha hb hc)
  rw [Finset.filter_union, Finset.card_union_of_disjoint
    (Finset.disjoint_filter_filter (hyp_disjoint hne))]
  omega

end Hyp

section Count

variable (p : ℕ)

/-- `Q` (anti-diagonal form): the number of pairs `(P₁, P₂) ∈ H_{k₁} × H_{k₂}` with
`x₁ + y₁ = x₂ + y₂` (as integers). -/
def hypQAnti (k₁ k₂ : ZMod p) : ℕ :=
  ((hyp p k₁ ×ˢ hyp p k₂).filter (fun ab => lineAnti ab.1 = lineAnti ab.2)).card

/-- `Q` (diagonal form): pairs with `x₁ - y₁ = x₂ - y₂`. -/
def hypQDiag (k₁ k₂ : ZMod p) : ℕ :=
  ((hyp p k₁ ×ˢ hyp p k₂).filter (fun ab => lineDiag ab.1 = lineDiag ab.2)).card

/-- The anti-diagonals `x + y = s` carrying at least three points of `S`. -/
def badAnti (S : Finset (Fin (p - 1) × Fin (p - 1))) : Finset ℕ :=
  (Finset.range (2 * p)).filter (fun s => 3 ≤ (S.filter (fun q => lineAnti q = s)).card)

/-- The diagonals (labelled by `x + (p - 2 - y)`) carrying at least three points of `S`. -/
def badDiag (S : Finset (Fin (p - 1) × Fin (p - 1))) : Finset ℕ :=
  (Finset.range (2 * p)).filter (fun s => 3 ≤ (S.filter (fun q => lineDiag q = s)).card)

variable {p}

lemma hypQDiag_eq_hypQAnti_neg [Fact p.Prime] (k₁ k₂ : ZMod p) : hypQDiag p k₁ k₂ = hypQAnti p (-k₁) (-k₂) := by
  unfold hypQDiag hypQAnti
  let ρ : (Fin (p - 1) × Fin (p - 1)) → (Fin (p - 1) × Fin (p - 1)) := fun q => (q.1, revFin q.2)
  have hρρ : ∀ q, ρ (ρ q) = q := fun q => by simp [ρ, revFin_revFin]
  have hρL : ∀ q, lineAnti (ρ q) = lineDiag q := fun q => by simp [ρ, lineAnti, lineDiag, revFin_val]
  have hρmem : ∀ k q, ρ q ∈ hyp p (-k) ↔ q ∈ hyp p k := by
    intro k q
    simp only [mem_hyp, ρ, hypX_revFin]
    constructor
    · intro h; linear_combination -h
    · intro h; linear_combination -h
  apply Finset.card_nbij' (fun ab => (ρ ab.1, ρ ab.2)) (fun ab => (ρ ab.1, ρ ab.2))
  · intro ab hab
    simp only [Finset.coe_filter, Finset.mem_product, Set.mem_ofPred_eq] at hab ⊢
    exact ⟨⟨(hρmem k₁ _).mpr hab.1.1, (hρmem k₂ _).mpr hab.1.2⟩, by rw [hρL, hρL]; exact hab.2⟩
  · intro ab hab
    simp only [Finset.coe_filter, Finset.mem_product, Set.mem_ofPred_eq] at hab ⊢
    refine ⟨⟨(hρmem k₁ _).mp (by rw [hρρ]; exact hab.1.1), (hρmem k₂ _).mp (by rw [hρρ]; exact hab.1.2)⟩, ?_⟩
    rw [← hρL, ← hρL, hρρ, hρρ]; exact hab.2
  · intro ab _; simp [hρρ]
  · intro ab _; simp [hρρ]

/-- Lines with three points of `S` (anti-diagonal or diagonal) contradict no-three-in-line. -/
lemma badAnti_eq_empty {S : Finset (Fin (p - 1) × Fin (p - 1))} (h : NoThreeInLine S) :
    badAnti p S = ∅ := by
  rw [Finset.eq_empty_iff_forall_notMem]
  intro s hs
  rw [badAnti, Finset.mem_filter] at hs
  exact not_noThree_of_label S lineAnti s (fun a b c ha hb hc => collinear_lineAnti a b c s ha hb hc) hs.2 h

lemma badDiag_eq_empty {S : Finset (Fin (p - 1) × Fin (p - 1))} (h : NoThreeInLine S) :
    badDiag p S = ∅ := by
  rw [Finset.eq_empty_iff_forall_notMem]
  intro s hs
  rw [badDiag, Finset.mem_filter] at hs
  exact not_noThree_of_label S lineDiag s (fun a b c ha hb hc => collinear_lineDiag a b c s ha hb hc) hs.2 h

variable [Fact p.Prime]

/-- **Step 2 (counting, anti-diagonals).** For `k₁ ≠ k₂`: `Q ≤ 4 · #(bad anti-diagonals) + 2`,
i.e. at least `(Q - 2)/4` anti-diagonals carry three points of `H_{k₁} ∪ H_{k₂}`. -/
theorem hypQAnti_le {k₁ k₂ : ZMod p} (hne : k₁ ≠ k₂) :
    hypQAnti p k₁ k₂ ≤ 4 * (badAnti p (hyp p k₁ ∪ hyp p k₂)).card + 2 := by
  have h := pair_count_le (hyp p k₁) (hyp p k₂) lineAnti (2 * p) (fun a _ => lineAnti_lt a)
    (hyp_disjoint hne) (hyp_anti_card_le_two k₁) (hyp_anti_card_le_two k₂)
  have hD : ((Finset.range (2 * p)).filter (fun s => ((hyp p k₁).filter (fun a => lineAnti a = s)).card = 1 ∧
      ((hyp p k₂).filter (fun a => lineAnti a = s)).card = 1)).card ≤ 2 :=
    le_trans (Finset.card_le_card (fun s hs => by
      simp only [Finset.mem_filter] at hs ⊢; exact ⟨hs.1, hs.2.1⟩)) (card_anti_odd_le_two k₁ (2 * p))
  unfold hypQAnti badAnti
  omega

/-- **Step 2 (counting, diagonals).** -/
theorem hypQDiag_le {k₁ k₂ : ZMod p} (hne : k₁ ≠ k₂) :
    hypQDiag p k₁ k₂ ≤ 4 * (badDiag p (hyp p k₁ ∪ hyp p k₂)).card + 2 := by
  have h := pair_count_le (hyp p k₁) (hyp p k₂) lineDiag (2 * p) (fun a _ => lineDiag_lt a)
    (hyp_disjoint hne) (hyp_diag_card_le_two k₁) (hyp_diag_card_le_two k₂)
  have hD : ((Finset.range (2 * p)).filter (fun s => ((hyp p k₁).filter (fun a => lineDiag a = s)).card = 1 ∧
      ((hyp p k₂).filter (fun a => lineDiag a = s)).card = 1)).card ≤ 2 :=
    le_trans (Finset.card_le_card (fun s hs => by
      simp only [Finset.mem_filter] at hs ⊢; exact ⟨hs.1, hs.2.1⟩)) (card_diag_odd_le_two k₁ (2 * p))
  unfold hypQDiag badDiag
  omega

/-- **Theorem H, combinatorial half.** For `k₁ ≠ k₂`, the number of collinear-on-a-(anti)diagonal lines of
`H_{k₁} ∪ H_{k₂}` satisfies `Q_anti + Q_diag ≤ 4 · (#bad anti-diagonals + #bad diagonals) + 4`. -/
theorem hyp_pair_bad_lines {k₁ k₂ : ZMod p} (hne : k₁ ≠ k₂) :
    hypQAnti p k₁ k₂ + hypQDiag p k₁ k₂ ≤
      4 * ((badAnti p (hyp p k₁ ∪ hyp p k₂)).card + (badDiag p (hyp p k₁ ∪ hyp p k₂)).card) + 4 := by
  have := hypQAnti_le (p := p) hne
  have := hypQDiag_le (p := p) hne
  omega

/-- **Theorem H, conditional form.** For `k₁ ≠ k₂`, if `Q > 2` (on anti-diagonals or on diagonals),
`H_{k₁} ∪ H_{k₂}` is not no-three-in-line.  (Theorem H supplies `Q ~ 2p/3` from Weil.) -/
theorem hyp_pair_of_Q {k₁ k₂ : ZMod p} (hne : k₁ ≠ k₂) (hQ : 2 < hypQAnti p k₁ k₂ ∨ 2 < hypQDiag p k₁ k₂) :
    ¬ NoThreeInLine (hyp p k₁ ∪ hyp p k₂) := by
  intro hS
  have h1 := hypQAnti_le (p := p) hne
  have h2 := hypQDiag_le (p := p) hne
  rw [badAnti_eq_empty hS] at h1
  rw [badDiag_eq_empty hS] at h2
  simp only [Finset.card_empty, mul_zero, zero_add] at h1 h2
  omega

end Count

end Ouroboros.NoThree
