import Ouroboros.NoThreeInLine.Hyperbola
import Ouroboros.NoThreeInLine.Extension
/-!
# The S-sandwich (C-063(a)) and Theorem H (C-062) with the Weil step as a named hypothesis

SKEPTIC, T028 (scripts named skeptic_T027_*).

## Part 1: collinear triples and the sandwich
* `colTriples A` : the 3-element subsets of `A` whose three points are collinear; `tripleCount A` its size.
* `tripleCount_eq_zero_iff` : `tripleCount A = 0 ↔ NoThreeInLine A`.
* `card_le_add_tripleCount` : if every no-three set has at most `m` points, then `|A| ≤ m + T(A)` for EVERY `A`
  (C-063(a): delete one point of a collinear triple, repeat).
* `card_le_maxNoThree_add` : the same with `m = maxNoThree n`, the true maximum.
* `linear_gap_implies_S` : a gap `M(n) + c ≤ 2n` forces every `2n`-point set to span at least `c` collinear triples.

## Part 2: Theorem H, everything except the Weil step
Grid `{0,…,p-2}²`, `H_k = hyp p k` (`(x+1)(y+1) ≡ k`), `S = H_{k₁} ∪ H_{k₂}`.
* `QA p k₁ k₂` : the number of pairs `(a, b) ∈ H_{k₁} × H_{k₂}` on a common anti-diagonal (`a.1 + a.2 = b.1 + b.2`
  in `ℤ`); `QD` : the same for diagonals (`a.1 - a.2 = b.1 - b.2`). These are SKEPTIC T018's `Q`, defined
  combinatorially; Weil + Erdős–Turán–Koksma is claimed to give `QA = (2/3) p + O(p^{5/6} log³ p)`.
* `QA_le` : `QA ≤ 4 · #(anti-diagonals with ≥ 3 points of S) + 2` (steps 1–2 of Theorem H: x ↔ y symmetry
  puts each `H_k` on anti-diagonals in pairs, a conic meets a line in ≤ 2 points, only 2 anti-diagonals carry
  a fixed point of the symmetry).  `QD_le` : the same for diagonals, with the symmetry `(x,y) ↦ (-y,-x)`.
* `QA_add_QD_le` : `QA + QD ≤ 4 · T(S) + 4`.
* `QD_eq_QA_neg` : `QD p k₁ k₂ = QA p (-k₁) (-k₂)` (the reflection `y ↦ p-2-y`), so ONE hypothesis suffices.
* `QEquidist ε p₀` : the named hypothesis (the Weil step, NOT proved here): for every prime `p ≥ p₀` and all
  nonzero `k₁ ≠ k₂`, `(2/3 - ε) p ≤ QA p k₁ k₂`.
* `theoremH_of_QEquidist` : under `QEquidist ε p₀`, every hyperbola pair with `p ≥ p₀` has
  `(1/3 - ε/2) p ≤ T(S) + 1`.
* `theoremH` : if `QEquidist ε p₀(ε)` holds for every `ε > 0`, then for every `ε > 0` and all large `p`,
  `T(S) ≥ (1/3 - ε) p`; in particular no hyperbola pair is a `2n`-configuration (`hyp_pair_not_noThree`).
-/
namespace Ouroboros.NoThree

namespace ThmH

open Finset

/-! ## Part 1 -/

section Sandwich

variable {n : ℕ}

/-- A 3-set of grid points whose points are collinear. -/
def IsColTriple (t : Finset (Fin n × Fin n)) : Prop :=
  ∃ a b c, t = {a, b, c} ∧ a ≠ b ∧ a ≠ c ∧ b ≠ c ∧ Collinear3 (toZ a) (toZ b) (toZ c)

/-- The collinear triples of `A`, as 3-element subsets. -/
noncomputable def colTriples (A : Finset (Fin n × Fin n)) : Finset (Finset (Fin n × Fin n)) := by
  classical
  exact (A.powersetCard 3).filter IsColTriple

/-- `T(A)`, the number of collinear triples of `A`. -/
noncomputable def tripleCount (A : Finset (Fin n × Fin n)) : ℕ := (colTriples A).card

theorem mem_colTriples {A : Finset (Fin n × Fin n)} {t : Finset (Fin n × Fin n)} :
    t ∈ colTriples A ↔ t ⊆ A ∧ t.card = 3 ∧ IsColTriple t := by
  classical
  unfold colTriples
  rw [mem_filter, mem_powersetCard, and_assoc]

theorem triple_mem_colTriples {A : Finset (Fin n × Fin n)} {a b c : Fin n × Fin n}
    (ha : a ∈ A) (hb : b ∈ A) (hc : c ∈ A) (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c)
    (hcol : Collinear3 (toZ a) (toZ b) (toZ c)) : ({a, b, c} : Finset _) ∈ colTriples A := by
  classical
  rw [mem_colTriples]
  refine ⟨?_, ?_, ⟨a, b, c, rfl, hab, hac, hbc, hcol⟩⟩
  · intro x hx
    simp only [mem_insert, mem_singleton] at hx
    rcases hx with rfl | rfl | rfl <;> assumption
  · rw [card_insert_of_notMem (by simp [hab, hac]), card_insert_of_notMem (by simp [hbc]), card_singleton]

theorem colTriples_mono {A B : Finset (Fin n × Fin n)} (h : A ⊆ B) : colTriples A ⊆ colTriples B := by
  intro t ht
  rw [mem_colTriples] at ht ⊢
  exact ⟨ht.1.trans h, ht.2⟩

theorem exists_triple_of_not_noThree {A : Finset (Fin n × Fin n)} (h : ¬ NoThreeInLine A) :
    ∃ a ∈ A, ∃ b ∈ A, ∃ c ∈ A, a ≠ b ∧ a ≠ c ∧ b ≠ c ∧ Collinear3 (toZ a) (toZ b) (toZ c) := by
  unfold NoThreeInLine at h
  push Not at h
  obtain ⟨a, ha, b, hb, c, hc, h1, h2, h3, h4⟩ := h
  exact ⟨a, ha, b, hb, c, hc, h1, h2, h3, h4⟩

/-- `T(A) = 0` exactly when `A` is no-three-in-line. -/
theorem tripleCount_eq_zero_iff (A : Finset (Fin n × Fin n)) :
    tripleCount A = 0 ↔ NoThreeInLine A := by
  classical
  constructor
  · intro h0
    by_contra h
    obtain ⟨a, ha, b, hb, c, hc, hab, hac, hbc, hcol⟩ := exists_triple_of_not_noThree h
    have hm := triple_mem_colTriples ha hb hc hab hac hbc hcol
    unfold tripleCount at h0
    rw [card_eq_zero] at h0
    rw [h0] at hm
    exact absurd hm (notMem_empty _)
  · intro hA
    unfold tripleCount
    rw [card_eq_zero, eq_empty_iff_forall_notMem]
    intro t ht
    rw [mem_colTriples] at ht
    obtain ⟨hsub, -, a, b, c, rfl, hab, hac, hbc, hcol⟩ := ht
    exact hA a (hsub (by simp)) b (hsub (by simp)) c (hsub (by simp)) hab hac hbc hcol

/-- **C-063(a).** If every no-three-in-line set in the `n × n` grid has at most `m` points, then every
`A` satisfies `|A| ≤ m + T(A)`: delete one point of some collinear triple and repeat. -/
theorem card_le_add_tripleCount (m : ℕ)
    (hM : ∀ B : Finset (Fin n × Fin n), NoThreeInLine B → B.card ≤ m) :
    ∀ A : Finset (Fin n × Fin n), A.card ≤ m + tripleCount A := by
  classical
  intro A
  induction A using Finset.strongInduction with
  | H A ih =>
    by_cases hA : NoThreeInLine A
    · exact (hM A hA).trans (Nat.le_add_right _ _)
    · obtain ⟨a, ha, b, hb, c, hc, hab, hac, hbc, hcol⟩ := exists_triple_of_not_noThree hA
      have hlt : A.erase a ⊂ A := erase_ssubset ha
      have ih' := ih _ hlt
      have hmem : ({a, b, c} : Finset _) ∈ colTriples A := triple_mem_colTriples ha hb hc hab hac hbc hcol
      have hnot : ({a, b, c} : Finset _) ∉ colTriples (A.erase a) := by
        intro h
        rw [mem_colTriples] at h
        have := h.1 (by simp : a ∈ ({a, b, c} : Finset _))
        exact (notMem_erase a A) this
      have hss : colTriples (A.erase a) ⊂ colTriples A :=
        Finset.ssubset_iff_subset_ne.mpr ⟨colTriples_mono (erase_subset a A),
          fun h => hnot (h ▸ hmem)⟩
      have h1 := card_lt_card hss
      have h2 := card_erase_of_mem ha
      unfold tripleCount at ih' ⊢
      have h3 : 0 < A.card := card_pos.mpr ⟨a, ha⟩
      omega

/-- `M(n)`, the largest no-three-in-line set in the `n × n` grid. -/
noncomputable def maxNoThree (n : ℕ) : ℕ := by
  classical
  exact ((Finset.univ : Finset (Finset (Fin n × Fin n))).filter NoThreeInLine).sup Finset.card

theorem card_le_maxNoThree {B : Finset (Fin n × Fin n)} (hB : NoThreeInLine B) : B.card ≤ maxNoThree n := by
  classical
  unfold maxNoThree
  exact le_sup (f := Finset.card) (mem_filter.mpr ⟨mem_univ _, hB⟩)

/-- **C-063(a), with the true maximum.** `T(A) ≥ |A| - M(n)` for every `A`. -/
theorem card_le_maxNoThree_add (A : Finset (Fin n × Fin n)) : A.card ≤ maxNoThree n + tripleCount A :=
  card_le_add_tripleCount (maxNoThree n) (fun _ hB => card_le_maxNoThree hB) A

/-- **Linear gap ⇒ S.** If `M(n) + c ≤ 2n`, every `2n`-point set spans at least `c` collinear triples. -/
theorem linear_gap_implies_S {c : ℕ} (hgap : maxNoThree n + c ≤ 2 * n)
    (A : Finset (Fin n × Fin n)) (hA : A.card = 2 * n) : c ≤ tripleCount A := by
  have := card_le_maxNoThree_add A
  omega

/-- Linear gap stated with an explicit bound `m`, for use without `maxNoThree`. -/
theorem linear_gap_implies_S' {m c : ℕ} (hM : ∀ B : Finset (Fin n × Fin n), NoThreeInLine B → B.card ≤ m)
    (hgap : m + c ≤ 2 * n) (A : Finset (Fin n × Fin n)) (hA : A.card = 2 * n) : c ≤ tripleCount A := by
  have := card_le_add_tripleCount m hM A
  omega

end Sandwich

/-! ## Part 2: Theorem H -/

section TheoremH

variable {p : ℕ}

/-- The residue `x + 1` attached to a coordinate. -/
def res (p : ℕ) (x : Fin (p - 1)) : ZMod p := (((x : ℕ) + 1 : ℕ) : ZMod p)

theorem res_inj {x y : Fin (p - 1)} (h : res p x = res p y) : x = y := by
  unfold res at h
  rw [ZMod.natCast_eq_natCast_iff'] at h
  have hx : (x : ℕ) + 1 < p := by omega
  have hy : (y : ℕ) + 1 < p := by omega
  rw [Nat.mod_eq_of_lt hx, Nat.mod_eq_of_lt hy] at h
  exact Fin.ext (by omega)

theorem mem_hyp {k : ZMod p} {a : Fin (p - 1) × Fin (p - 1)} :
    a ∈ hyp p k ↔ res p a.1 * res p a.2 = k := by
  unfold hyp res
  simp

/-- Anti-diagonal label `x + y` and diagonal label `x - y`, in `ℤ`. -/
def alab (a : Fin (p - 1) × Fin (p - 1)) : ℤ := ((a.1 : ℕ) : ℤ) + ((a.2 : ℕ) : ℤ)
def dlab (a : Fin (p - 1) × Fin (p - 1)) : ℤ := ((a.1 : ℕ) : ℤ) - ((a.2 : ℕ) : ℤ)

/-- `Q` for anti-diagonals: pairs `(a, b) ∈ H_{k₁} × H_{k₂}` with `a.1 + a.2 = b.1 + b.2`. -/
noncomputable def QA (p : ℕ) (k₁ k₂ : ZMod p) : ℕ := by
  classical
  exact ((hyp p k₁ ×ˢ hyp p k₂).filter (fun ab => alab ab.1 = alab ab.2)).card

/-- `Q` for diagonals: pairs `(a, b) ∈ H_{k₁} × H_{k₂}` with `a.1 - a.2 = b.1 - b.2`. -/
noncomputable def QD (p : ℕ) (k₁ k₂ : ZMod p) : ℕ := by
  classical
  exact ((hyp p k₁ ×ˢ hyp p k₂).filter (fun ab => dlab ab.1 = dlab ab.2)).card

/-- Anti-diagonals `x + y = s` meeting `S` in at least 3 points. -/
noncomputable def badA (p : ℕ) (S : Finset (Fin (p - 1) × Fin (p - 1))) : Finset ℤ := by
  classical
  exact (Finset.Icc (0 : ℤ) (2 * p)).filter (fun s => 3 ≤ (S.filter (fun a => alab a = s)).card)

/-- Diagonals `x - y = d` meeting `S` in at least 3 points. -/
noncomputable def badD (p : ℕ) (S : Finset (Fin (p - 1) × Fin (p - 1))) : Finset ℤ := by
  classical
  exact (Finset.Icc (-(p : ℤ)) p).filter (fun s => 3 ≤ (S.filter (fun a => dlab a = s)).card)

/-! ### A generic counting lemma -/

/-- If any two distinct elements of `P` have `φ`-values summing to `c`, and `φ` is injective on `P`,
then `|P| ≤ 2`. -/
theorem card_le_two_of_pair_sum {α R : Type*} [DecidableEq α] [AddCommGroup R] (P : Finset α) (φ : α → R)
    (c : R) (hinj : ∀ a ∈ P, ∀ b ∈ P, φ a = φ b → a = b)
    (hsum : ∀ a ∈ P, ∀ b ∈ P, a ≠ b → φ a + φ b = c) : P.card ≤ 2 := by
  by_contra h
  push Not at h
  obtain ⟨a, b, d, ha, hb, hd, hab, had, hbd⟩ := two_lt_card_iff.mp h
  have h1 := hsum a ha b hb hab
  have h2 := hsum a ha d hd had
  have : φ b = φ d := by
    have := h1.trans h2.symm
    exact add_left_cancel this
  exact hbd (hinj b hb d hd this)

/-- **The counting step.** For two finsets `F, G` with a common label `L` taking values in `R`:
if every fibre has at most 2 points and at most 2 labels have a one-point `F`-fibre, then the number of
label-coincident pairs is at most `4 · #{labels with ≥ 3 points of F ∪ G} + 2`. -/
theorem pair_count_le {α β : Type*} [DecidableEq α] [DecidableEq β] (F G : Finset α) (L : α → β)
    (R : Finset β) (hR : ∀ a ∈ F, L a ∈ R)
    (hF2 : ∀ s, (F.filter (fun a => L a = s)).card ≤ 2)
    (hG2 : ∀ s, (G.filter (fun a => L a = s)).card ≤ 2)
    (hF1 : (R.filter (fun s => (F.filter (fun a => L a = s)).card = 1)).card ≤ 2) :
    ((F ×ˢ G).filter (fun ab => L ab.1 = L ab.2)).card ≤
      4 * (R.filter (fun s => 3 ≤ (F.filter (fun a => L a = s)).card +
        (G.filter (fun a => L a = s)).card)).card + 2 := by
  set A : β → ℕ := fun s => (F.filter (fun a => L a = s)).card with hAdef
  set B : β → ℕ := fun s => (G.filter (fun a => L a = s)).card with hBdef
  -- Q = Σ_s A s * B s
  have hQ : ((F ×ˢ G).filter (fun ab => L ab.1 = L ab.2)).card = ∑ s ∈ R, A s * B s := by
    have hmaps : ((((F ×ˢ G).filter (fun ab => L ab.1 = L ab.2)) : Finset (α × α)) : Set (α × α)).MapsTo
        (fun ab : α × α => L ab.1) R := by
      intro ab hab
      simp only [coe_filter, mem_product, Set.mem_ofPred_eq] at hab
      exact hR _ hab.1.1
    rw [card_eq_sum_card_fiberwise hmaps]
    · apply sum_congr rfl
      intro s _
      rw [hAdef, hBdef]
      simp only
      rw [← card_product]
      congr 1
      ext ⟨a, b⟩
      simp only [mem_filter, mem_product]
      constructor
      · rintro ⟨⟨⟨ha, hb⟩, hl⟩, hs⟩
        exact ⟨⟨ha, hs⟩, hb, hl ▸ hs⟩
      · rintro ⟨⟨ha, hs⟩, hb, hs'⟩
        exact ⟨⟨⟨ha, hb⟩, hs.trans hs'.symm⟩, hs⟩
  rw [hQ]
  have hpt : ∀ s ∈ R, A s * B s ≤ 4 * (if 3 ≤ A s + B s then 1 else 0) + (if A s = 1 then 1 else 0) := by
    intro s _
    have ha := hF2 s
    have hb := hG2 s
    change A s ≤ 2 at ha
    change B s ≤ 2 at hb
    split_ifs with h1 h2 h2
    · nlinarith
    · nlinarith
    · interval_cases (A s) <;> interval_cases (B s) <;> omega
    · interval_cases (A s) <;> interval_cases (B s) <;> omega
  calc ∑ s ∈ R, A s * B s
      ≤ ∑ s ∈ R, (4 * (if 3 ≤ A s + B s then 1 else 0) + (if A s = 1 then 1 else 0)) := sum_le_sum hpt
    _ = 4 * (R.filter (fun s => 3 ≤ A s + B s)).card + (R.filter (fun s => A s = 1)).card := by
        rw [sum_add_distrib, ← mul_sum, sum_boole, sum_boole]
        simp
    _ ≤ _ := by
        have h1 : (R.filter (fun s => A s = 1)).card ≤ 2 := hF1
        have h2 : (R.filter (fun s => 3 ≤ A s + B s)).card = (R.filter (fun s => 3 ≤
            (F.filter (fun a => L a = s)).card + (G.filter (fun a => L a = s)).card)).card := rfl
        omega

/-! ### Anti-diagonals -/

variable [hp : Fact p.Prime]

theorem res_add_res_alab (a : Fin (p - 1) × Fin (p - 1)) :
    res p a.1 + res p a.2 = ((alab a : ℤ) : ZMod p) + 2 := by
  unfold res alab
  push_cast
  ring

theorem res_sub_res_dlab (a : Fin (p - 1) × Fin (p - 1)) :
    res p a.1 - res p a.2 = ((dlab a : ℤ) : ZMod p) := by
  unfold res dlab
  push_cast
  ring

/-- A line `x + y = s` meets `H_k` in at most 2 points (a conic is an arc). -/
theorem fiberA_le_two (k : ZMod p) (s : ℤ) :
    ((hyp p k).filter (fun a => alab a = s)).card ≤ 2 := by
  classical
  apply card_le_two_of_pair_sum _ (fun a => res p a.1) ((s : ZMod p) + 2)
  · intro a ha b hb h
    simp only [mem_filter] at ha hb
    have h1 : a.1 = b.1 := res_inj h
    have : (a.2 : ℕ) = b.2 := by
      have e1 := ha.2; have e2 := hb.2
      unfold alab at e1 e2
      rw [h1] at e1
      omega
    exact Prod.ext h1 (Fin.ext this)
  · intro a ha b hb hab
    simp only [mem_filter, mem_hyp] at ha hb
    have hne : res p a.1 ≠ res p b.1 := by
      intro h
      have h1 : a.1 = b.1 := res_inj h
      apply hab
      have e1 := ha.2; have e2 := hb.2
      unfold alab at e1 e2
      rw [h1] at e1
      exact Prod.ext h1 (Fin.ext (by omega))
    have sa := res_add_res_alab a
    have sb := res_add_res_alab b
    rw [ha.2] at sa
    rw [hb.2] at sb
    -- X_a (σ - X_a) = k = X_b (σ - X_b)
    have key : (res p a.1 - res p b.1) * ((s : ZMod p) + 2 - res p a.1 - res p b.1) = 0 := by
      have ea : res p a.2 = (s : ZMod p) + 2 - res p a.1 := by rw [← sa]; ring
      have eb : res p b.2 = (s : ZMod p) + 2 - res p b.1 := by rw [← sb]; ring
      have h1 := ha.1; have h2 := hb.1
      rw [ea] at h1; rw [eb] at h2
      linear_combination h1 - h2
    rcases mul_eq_zero.mp key with h | h
    · exact absurd (sub_eq_zero.mp h) hne
    · show res p a.1 + res p b.1 = (s : ZMod p) + 2
      linear_combination -h

/-- Fixed points of the symmetry `(x, y) ↦ (y, x)` on `H_k`: at most 2 of them. -/
theorem fixA_le_two (k : ZMod p) : ((hyp p k).filter (fun a => a.1 = a.2)).card ≤ 2 := by
  classical
  apply card_le_two_of_pair_sum _ (fun a => res p a.1) 0
  · intro a ha b hb h
    simp only [mem_filter] at ha hb
    have h1 : a.1 = b.1 := res_inj h
    exact Prod.ext h1 (by rw [← ha.2, ← hb.2, h1])
  · intro a ha b hb hab
    simp only [mem_filter, mem_hyp] at ha hb
    have hne : res p a.1 ≠ res p b.1 := by
      intro h
      have h1 : a.1 = b.1 := res_inj h
      exact hab (Prod.ext h1 (by rw [← ha.2, ← hb.2, h1]))
    have h1 := ha.1; have h2 := hb.1
    rw [← ha.2] at h1; rw [← hb.2] at h2
    have key : (res p a.1 - res p b.1) * (res p a.1 + res p b.1) = 0 := by
      linear_combination h1 - h2
    rcases mul_eq_zero.mp key with h | h
    · exact absurd (sub_eq_zero.mp h) hne
    · exact h

/-- A one-point anti-diagonal fibre of `H_k` consists of a fixed point of `x ↔ y`, so at most two
labels have one-point fibres. -/
theorem oneA_le_two (k : ZMod p) (R : Finset ℤ) :
    (R.filter (fun s => ((hyp p k).filter (fun a => alab a = s)).card = 1)).card ≤ 2 := by
  classical
  refine le_trans ?_ (fixA_le_two k)
  refine le_trans (card_le_card ?_) (card_image_le (f := alab))
  intro s hs
  simp only [mem_filter] at hs
  obtain ⟨a, ha⟩ := card_eq_one.mp hs.2
  have haF : a ∈ (hyp p k).filter (fun a => alab a = s) := by rw [ha]; exact mem_singleton_self a
  simp only [mem_filter, mem_hyp] at haF
  have hsw : a.swap ∈ (hyp p k).filter (fun a => alab a = s) := by
    simp only [mem_filter, mem_hyp, Prod.fst_swap, Prod.snd_swap]
    refine ⟨by rw [mul_comm]; exact haF.1, ?_⟩
    rw [← haF.2]; unfold alab; simp only [Prod.fst_swap, Prod.snd_swap]; ring
  rw [ha, mem_singleton] at hsw
  rw [mem_image]
  refine ⟨a, ?_, haF.2⟩
  simp only [mem_filter, mem_hyp]
  refine ⟨haF.1, ?_⟩
  have := congrArg Prod.fst hsw
  simpa using this.symm

/-! ### Diagonals -/

/-- The reflection of a coordinate, `x ↦ p - 2 - x`; on residues it is `X ↦ -X`. -/
theorem res_rev (x : Fin (p - 1)) : res p (Fin.rev x) = - res p x := by
  have h2 := hp.out.two_le
  have hx : (x : ℕ) < p - 1 := x.2
  unfold res
  rw [Fin.val_rev]
  have : p - 1 - ((x : ℕ) + 1) + 1 = p - ((x : ℕ) + 1) := by omega
  rw [this, Nat.cast_sub (by omega)]
  simp

theorem fiberD_le_two (k : ZMod p) (d : ℤ) :
    ((hyp p k).filter (fun a => dlab a = d)).card ≤ 2 := by
  classical
  apply card_le_two_of_pair_sum _ (fun a => res p a.1) (d : ZMod p)
  · intro a ha b hb h
    simp only [mem_filter] at ha hb
    have h1 : a.1 = b.1 := res_inj h
    have : (a.2 : ℕ) = b.2 := by
      have e1 := ha.2; have e2 := hb.2
      unfold dlab at e1 e2
      rw [h1] at e1
      omega
    exact Prod.ext h1 (Fin.ext this)
  · intro a ha b hb hab
    simp only [mem_filter, mem_hyp] at ha hb
    have hne : res p a.1 ≠ res p b.1 := by
      intro h
      have h1 : a.1 = b.1 := res_inj h
      apply hab
      have e1 := ha.2; have e2 := hb.2
      unfold dlab at e1 e2
      rw [h1] at e1
      exact Prod.ext h1 (Fin.ext (by omega))
    have sa := res_sub_res_dlab a
    have sb := res_sub_res_dlab b
    rw [ha.2] at sa
    rw [hb.2] at sb
    have key : (res p a.1 - res p b.1) * (res p a.1 + res p b.1 - (d : ZMod p)) = 0 := by
      have ea : res p a.2 = res p a.1 - (d : ZMod p) := by rw [← sa]; ring
      have eb : res p b.2 = res p b.1 - (d : ZMod p) := by rw [← sb]; ring
      have h1 := ha.1; have h2 := hb.1
      rw [ea] at h1; rw [eb] at h2
      linear_combination h1 - h2
    rcases mul_eq_zero.mp key with h | h
    · exact absurd (sub_eq_zero.mp h) hne
    · show res p a.1 + res p b.1 = (d : ZMod p)
      linear_combination h

/-- The symmetry `(x, y) ↦ (p-2-y, p-2-x)` of `H_k` (on residues `(X, Y) ↦ (-Y, -X)`). -/
def refl (a : Fin (p - 1) × Fin (p - 1)) : Fin (p - 1) × Fin (p - 1) := (Fin.rev a.2, Fin.rev a.1)

theorem fixD_le_two (k : ZMod p) : ((hyp p k).filter (fun a => refl a = a)).card ≤ 2 := by
  classical
  apply card_le_two_of_pair_sum _ (fun a => res p a.1) 0
  · intro a ha b hb h
    simp only [mem_filter] at ha hb
    have h1 : a.1 = b.1 := res_inj h
    have e1 := congrArg Prod.fst ha.2
    have e2 := congrArg Prod.fst hb.2
    simp only [refl] at e1 e2
    refine Prod.ext h1 ?_
    have : Fin.rev a.2 = Fin.rev b.2 := by rw [e1, e2, h1]
    exact Fin.rev_injective this
  · intro a ha b hb hab
    simp only [mem_filter, mem_hyp] at ha hb
    have fa : res p a.2 = - res p a.1 := by
      have e := congrArg Prod.fst ha.2
      simp only [refl] at e
      rw [← e, res_rev, neg_neg]
    have fb : res p b.2 = - res p b.1 := by
      have e := congrArg Prod.fst hb.2
      simp only [refl] at e
      rw [← e, res_rev, neg_neg]
    have hne : res p a.1 ≠ res p b.1 := by
      intro h
      have h1 : a.1 = b.1 := res_inj h
      apply hab
      refine Prod.ext h1 (res_inj ?_)
      rw [fa, fb, h1]
    have h1 := ha.1; have h2 := hb.1
    rw [fa] at h1; rw [fb] at h2
    have key : (res p a.1 - res p b.1) * (res p a.1 + res p b.1) = 0 := by
      linear_combination -(h1 - h2)
    rcases mul_eq_zero.mp key with h | h
    · exact absurd (sub_eq_zero.mp h) hne
    · exact h

theorem oneD_le_two (k : ZMod p) (R : Finset ℤ) :
    (R.filter (fun s => ((hyp p k).filter (fun a => dlab a = s)).card = 1)).card ≤ 2 := by
  classical
  refine le_trans ?_ (fixD_le_two k)
  refine le_trans (card_le_card ?_) (card_image_le (f := dlab))
  intro s hs
  simp only [mem_filter] at hs
  obtain ⟨a, ha⟩ := card_eq_one.mp hs.2
  have haF : a ∈ (hyp p k).filter (fun a => dlab a = s) := by rw [ha]; exact mem_singleton_self a
  simp only [mem_filter, mem_hyp] at haF
  have hr : refl a ∈ (hyp p k).filter (fun a => dlab a = s) := by
    simp only [mem_filter, mem_hyp, refl, res_rev]
    refine ⟨by rw [← haF.1]; ring, ?_⟩
    rw [← haF.2]; unfold dlab
    simp only [Fin.val_rev]
    have h1 : (a.1 : ℕ) < p - 1 := a.1.2
    have h2 : (a.2 : ℕ) < p - 1 := a.2.2
    push_cast [Nat.cast_sub (show (a.2 : ℕ) + 1 ≤ p - 1 by omega),
      Nat.cast_sub (show (a.1 : ℕ) + 1 ≤ p - 1 by omega)]
    ring
  rw [ha, mem_singleton] at hr
  rw [mem_image]
  exact ⟨a, by simp only [mem_filter, mem_hyp]; exact ⟨haF.1, hr⟩, haF.2⟩

/-! ### Steps 1–2 of Theorem H -/

omit hp in
theorem hyp_disjoint {k₁ k₂ : ZMod p} (hne : k₁ ≠ k₂) : Disjoint (hyp p k₁) (hyp p k₂) := by
  rw [disjoint_left]
  intro a h1 h2
  rw [mem_hyp] at h1 h2
  exact hne (h1.symm.trans h2)

omit hp in
theorem alab_mem (a : Fin (p - 1) × Fin (p - 1)) : alab a ∈ Finset.Icc (0 : ℤ) (2 * p) := by
  have h1 : (a.1 : ℕ) < p - 1 := a.1.2
  have h2 : (a.2 : ℕ) < p - 1 := a.2.2
  unfold alab
  rw [mem_Icc]
  constructor <;> omega

omit hp in
theorem dlab_mem (a : Fin (p - 1) × Fin (p - 1)) : dlab a ∈ Finset.Icc (-(p : ℤ)) p := by
  have h1 : (a.1 : ℕ) < p - 1 := a.1.2
  have h2 : (a.2 : ℕ) < p - 1 := a.2.2
  unfold dlab
  rw [mem_Icc]
  constructor <;> omega

/-- **Theorem H, steps 1–2 (anti-diagonals).** `QA ≤ 4 · #(anti-diagonals with ≥ 3 points of S) + 2`. -/
theorem QA_le {k₁ k₂ : ZMod p} (hne : k₁ ≠ k₂) :
    QA p k₁ k₂ ≤ 4 * (badA p (hyp p k₁ ∪ hyp p k₂)).card + 2 := by
  classical
  have h := pair_count_le (hyp p k₁) (hyp p k₂) alab (Finset.Icc (0 : ℤ) (2 * p))
    (fun a _ => alab_mem a) (fiberA_le_two k₁) (fiberA_le_two k₂) (oneA_le_two k₁ _)
  unfold QA badA
  convert h using 4
  ext s
  simp only [mem_filter]
  rw [filter_union, card_union_of_disjoint (disjoint_filter_filter (hyp_disjoint hne))]

/-- **Theorem H, steps 1–2 (diagonals).** -/
theorem QD_le {k₁ k₂ : ZMod p} (hne : k₁ ≠ k₂) :
    QD p k₁ k₂ ≤ 4 * (badD p (hyp p k₁ ∪ hyp p k₂)).card + 2 := by
  classical
  have h := pair_count_le (hyp p k₁) (hyp p k₂) dlab (Finset.Icc (-(p : ℤ)) p)
    (fun a _ => dlab_mem a) (fiberD_le_two k₁) (fiberD_le_two k₂) (oneD_le_two k₁ _)
  unfold QD badD
  convert h using 4
  ext s
  simp only [mem_filter]
  rw [filter_union, card_union_of_disjoint (disjoint_filter_filter (hyp_disjoint hne))]

/-! ### From lines to triples -/

omit hp in
theorem exists_triple_in {n : ℕ} {S U : Finset (Fin n × Fin n)} (hUS : U ⊆ S) (hU : 3 ≤ U.card)
    (hcol : ∀ a ∈ U, ∀ b ∈ U, ∀ c ∈ U, Collinear3 (toZ a) (toZ b) (toZ c)) :
    ∃ t ∈ colTriples S, t ⊆ U := by
  classical
  obtain ⟨t, htU, htc⟩ := exists_subset_card_eq hU
  obtain ⟨a, b, c, hab, hac, hbc, rfl⟩ := card_eq_three.mp htc
  refine ⟨{a, b, c}, triple_mem_colTriples (hUS (htU (by simp))) (hUS (htU (by simp)))
    (hUS (htU (by simp))) hab hac hbc (hcol a (htU (by simp)) b (htU (by simp)) c (htU (by simp))), htU⟩

omit hp in
theorem col_of_alab {n : ℕ} {a b c : Fin n × Fin n} {s : ℤ}
    (ha : ((a.1 : ℕ) : ℤ) + ((a.2 : ℕ) : ℤ) = s) (hb : ((b.1 : ℕ) : ℤ) + ((b.2 : ℕ) : ℤ) = s)
    (hc : ((c.1 : ℕ) : ℤ) + ((c.2 : ℕ) : ℤ) = s) : Collinear3 (toZ a) (toZ b) (toZ c) := by
  unfold Collinear3 toZ
  simp only
  linear_combination (((b.1 : ℕ) : ℤ) - ((a.1 : ℕ) : ℤ)) * (hc - ha) -
    (((c.1 : ℕ) : ℤ) - ((a.1 : ℕ) : ℤ)) * (hb - ha)

omit hp in
theorem col_of_dlab {n : ℕ} {a b c : Fin n × Fin n} {s : ℤ}
    (ha : ((a.1 : ℕ) : ℤ) - ((a.2 : ℕ) : ℤ) = s) (hb : ((b.1 : ℕ) : ℤ) - ((b.2 : ℕ) : ℤ) = s)
    (hc : ((c.1 : ℕ) : ℤ) - ((c.2 : ℕ) : ℤ) = s) : Collinear3 (toZ a) (toZ b) (toZ c) := by
  unfold Collinear3 toZ
  simp only
  linear_combination (((b.1 : ℕ) : ℤ) - ((a.1 : ℕ) : ℤ)) * (ha - hc) -
    (((c.1 : ℕ) : ℤ) - ((a.1 : ℕ) : ℤ)) * (ha - hb)

omit hp in
/-- Lines to triples: distinct bad anti-diagonals and bad diagonals carry distinct collinear triples. -/
theorem bad_le_tripleCount (S : Finset (Fin (p - 1) × Fin (p - 1))) :
    (badA p S).card + (badD p S).card ≤ tripleCount S := by
  classical
  have hA : ∀ s ∈ badA p S, ∃ t ∈ colTriples S, t ⊆ S.filter (fun a => alab a = s) := by
    intro s hs
    unfold badA at hs
    rw [mem_filter] at hs
    refine exists_triple_in (filter_subset _ _) hs.2 ?_
    intro a ha b hb c hc
    rw [mem_filter] at ha hb hc
    exact col_of_alab ha.2 hb.2 hc.2
  have hD : ∀ s ∈ badD p S, ∃ t ∈ colTriples S, t ⊆ S.filter (fun a => dlab a = s) := by
    intro s hs
    unfold badD at hs
    rw [mem_filter] at hs
    refine exists_triple_in (filter_subset _ _) hs.2 ?_
    intro a ha b hb c hc
    rw [mem_filter] at ha hb hc
    exact col_of_dlab ha.2 hb.2 hc.2
  choose! f hf1 hf2 using hA
  choose! g hg1 hg2 using hD
  -- every triple is nonempty
  have hne : ∀ t ∈ colTriples S, t.Nonempty := by
    intro t ht
    rw [mem_colTriples] at ht
    exact card_pos.mp (by omega)
  have finj : Set.InjOn f (badA p S) := by
    intro s hs s' hs' h
    obtain ⟨a, ha⟩ := hne _ (hf1 s hs)
    have h1 := hf2 s hs ha
    rw [h] at ha
    have h2 := hf2 s' hs' ha
    rw [mem_filter] at h1 h2
    exact h1.2.symm.trans h2.2
  have ginj : Set.InjOn g (badD p S) := by
    intro s hs s' hs' h
    obtain ⟨a, ha⟩ := hne _ (hg1 s hs)
    have h1 := hg2 s hs ha
    rw [h] at ha
    have h2 := hg2 s' hs' ha
    rw [mem_filter] at h1 h2
    exact h1.2.symm.trans h2.2
  have hdisj : Disjoint ((badA p S).image f) ((badD p S).image g) := by
    rw [disjoint_left]
    intro t ht ht'
    rw [mem_image] at ht ht'
    obtain ⟨s, hs, rfl⟩ := ht
    obtain ⟨s', hs', heq⟩ := ht'
    have hc : (f s).card = 3 := ((mem_colTriples.mp (hf1 s hs)).2.1)
    obtain ⟨a, b, c, hab, -, -, habc⟩ := card_eq_three.mp hc
    have ha : a ∈ f s := by rw [habc]; simp
    have hb : b ∈ f s := by rw [habc]; simp
    have a1 := hf2 s hs ha; have b1 := hf2 s hs hb
    rw [← heq] at ha hb
    have a2 := hg2 s' hs' ha; have b2 := hg2 s' hs' hb
    rw [mem_filter] at a1 b1 a2 b2
    apply hab
    unfold alab at a1 b1
    unfold dlab at a2 b2
    have e1 : ((a.1 : ℕ) : ℤ) = ((b.1 : ℕ) : ℤ) := by linarith [a1.2, b1.2, a2.2, b2.2]
    have e2 : ((a.2 : ℕ) : ℤ) = ((b.2 : ℕ) : ℤ) := by linarith [a1.2, b1.2, a2.2, b2.2]
    exact Prod.ext (Fin.ext (by exact_mod_cast e1)) (Fin.ext (by exact_mod_cast e2))
  have hsub : (badA p S).image f ∪ (badD p S).image g ⊆ colTriples S := by
    intro t ht
    rcases mem_union.mp ht with ht | ht
    · obtain ⟨s, hs, rfl⟩ := mem_image.mp ht; exact hf1 s hs
    · obtain ⟨s, hs, rfl⟩ := mem_image.mp ht; exact hg1 s hs
  have := card_le_card hsub
  rw [card_union_of_disjoint hdisj, card_image_of_injOn finj, card_image_of_injOn ginj] at this
  exact this

/-- **Theorem H, the unconditional part.** `QA + QD ≤ 4 T(S) + 4` for every hyperbola pair. -/
theorem QA_add_QD_le {k₁ k₂ : ZMod p} (hne : k₁ ≠ k₂) :
    QA p k₁ k₂ + QD p k₁ k₂ ≤ 4 * tripleCount (hyp p k₁ ∪ hyp p k₂) + 4 := by
  have h1 := QA_le (p := p) hne
  have h2 := QD_le (p := p) hne
  have h3 := bad_le_tripleCount (p := p) (hyp p k₁ ∪ hyp p k₂)
  omega

/-! ### The reflection `y ↦ p - 2 - y` turns diagonals into anti-diagonals -/

/-- The vertical reflection. -/
def vrefl (a : Fin (p - 1) × Fin (p - 1)) : Fin (p - 1) × Fin (p - 1) := (a.1, Fin.rev a.2)

omit hp in
theorem vrefl_vrefl (a : Fin (p - 1) × Fin (p - 1)) : vrefl (vrefl a) = a := by
  simp [vrefl]

theorem vrefl_mem {k : ZMod p} {a : Fin (p - 1) × Fin (p - 1)} : vrefl a ∈ hyp p (-k) ↔ a ∈ hyp p k := by
  rw [mem_hyp, mem_hyp]
  simp only [vrefl, res_rev]
  constructor
  · intro h; linear_combination -h
  · intro h; linear_combination -h

theorem alab_vrefl (a : Fin (p - 1) × Fin (p - 1)) : alab (vrefl a) = dlab a + ((p : ℤ) - 2) := by
  have h2 := hp.out.two_le
  have h : (a.2 : ℕ) < p - 1 := a.2.2
  unfold alab dlab vrefl
  simp only [Fin.val_rev]
  push_cast [Nat.cast_sub (show (a.2 : ℕ) + 1 ≤ p - 1 by omega), Nat.cast_sub (show 1 ≤ p by omega)]
  ring

/-- `QD p k₁ k₂ = QA p (-k₁) (-k₂)`: one equidistribution hypothesis (for anti-diagonals) covers both. -/
theorem QD_eq_QA_neg (k₁ k₂ : ZMod p) : QD p k₁ k₂ = QA p (-k₁) (-k₂) := by
  classical
  unfold QD QA
  refine card_nbij' (fun ab => (vrefl ab.1, vrefl ab.2)) (fun ab => (vrefl ab.1, vrefl ab.2)) ?_ ?_ ?_ ?_
  · intro ab h
    simp only [coe_filter, mem_product, Set.mem_ofPred_eq] at h ⊢
    refine ⟨⟨vrefl_mem.mpr h.1.1, vrefl_mem.mpr h.1.2⟩, ?_⟩
    rw [alab_vrefl, alab_vrefl, h.2]
  · intro ab h
    simp only [coe_filter, mem_product, Set.mem_ofPred_eq] at h ⊢
    have m1 : vrefl ab.1 ∈ hyp p k₁ := by
      have := (vrefl_mem (k := -k₁) (a := ab.1)).mpr h.1.1
      rwa [neg_neg] at this
    have m2 : vrefl ab.2 ∈ hyp p k₂ := by
      have := (vrefl_mem (k := -k₂) (a := ab.2)).mpr h.1.2
      rwa [neg_neg] at this
    refine ⟨⟨m1, m2⟩, ?_⟩
    have e := h.2
    rw [← vrefl_vrefl ab.1, ← vrefl_vrefl ab.2, alab_vrefl, alab_vrefl] at e
    linarith
  · intro ab _; simp [vrefl_vrefl]
  · intro ab _; simp [vrefl_vrefl]

end TheoremH

/-- **`Q > 2` kills the pair.** If more than two pairs of `H_{k₁} × H_{k₂}` share an anti-diagonal (or a
diagonal), some anti-diagonal (diagonal) carries three points of `S`, so `S` is not no-three-in-line.
(This replaces HERETIC's T027 `hyp_pair_of_Q`, merged here at T035.) -/
theorem not_noThree_of_QA {p : ℕ} [Fact p.Prime] {k₁ k₂ : ZMod p} (hne : k₁ ≠ k₂)
    (hQ : 2 < QA p k₁ k₂ ∨ 2 < QD p k₁ k₂) : ¬ NoThreeInLine (hyp p k₁ ∪ hyp p k₂) := by
  intro hS
  have h0 := (tripleCount_eq_zero_iff _).mpr hS
  have h1 := QA_le (p := p) hne
  have h2 := QD_le (p := p) hne
  have h3 := bad_le_tripleCount (p := p) (hyp p k₁ ∪ hyp p k₂)
  omega

/-- **`Q > 0` already kills the pair** (SKEPTIC T034). A one-point anti-diagonal fibre of `H_k` is a fixed point
of `x ↔ y`, i.e. the diagonal cell of that anti-diagonal; two disjoint hyperbolas cannot both have it. So an
anti-diagonal meeting both `H_{k₁}` and `H_{k₂}` carries at least `2 + 1 = 3` points. -/
theorem not_noThree_of_QA_pos {p : ℕ} {k₁ k₂ : ZMod p} (hne : k₁ ≠ k₂) (hQ : 0 < QA p k₁ k₂) :
    ¬ NoThreeInLine (hyp p k₁ ∪ hyp p k₂) := by
  classical
  intro hS
  unfold QA at hQ
  obtain ⟨⟨a, b⟩, hab⟩ := Finset.card_pos.mp hQ
  simp only [mem_filter, mem_product] at hab
  obtain ⟨⟨ha, hb⟩, hs⟩ := hab
  set s := alab a with hsdef
  have hswap : ∀ {k : ZMod p} {x : Fin (p - 1) × Fin (p - 1)}, x ∈ hyp p k → x.swap ∈ hyp p k ∧
      alab x.swap = alab x := by
    intro k x hx
    rw [mem_hyp] at hx ⊢
    refine ⟨by simp only [Prod.fst_swap, Prod.snd_swap]; rw [mul_comm]; exact hx, ?_⟩
    unfold alab; simp only [Prod.fst_swap, Prod.snd_swap]; ring
  set F₁ := (hyp p k₁).filter (fun x => alab x = s) with hF₁
  set F₂ := (hyp p k₂).filter (fun x => alab x = s) with hF₂
  have haF : a ∈ F₁ := mem_filter.mpr ⟨ha, rfl⟩
  have hbF : b ∈ F₂ := mem_filter.mpr ⟨hb, hs.symm⟩
  -- a one-point fibre is a diagonal cell
  have hdiag : ∀ {F : Finset (Fin (p - 1) × Fin (p - 1))} {k : ZMod p} {x : Fin (p - 1) × Fin (p - 1)},
      F = (hyp p k).filter (fun y => alab y = s) → x ∈ F → F.card = 1 → x.1 = x.2 := by
    intro F k x hF hx h1
    obtain ⟨y, hy⟩ := card_eq_one.mp h1
    have hxF := hx
    rw [hy, mem_singleton] at hx
    subst hx
    rw [hF, mem_filter] at hxF
    have hsw : x.swap ∈ F := by
      rw [hF, mem_filter]; exact ⟨(hswap hxF.1).1, (hswap hxF.1).2.trans hxF.2⟩
    rw [hy, mem_singleton] at hsw
    have := congrArg Prod.fst hsw
    simpa using this.symm
  have h3 : 3 ≤ F₁.card + F₂.card := by
    have c1 : 1 ≤ F₁.card := card_pos.mpr ⟨a, haF⟩
    have c2 : 1 ≤ F₂.card := card_pos.mpr ⟨b, hbF⟩
    by_contra hlt
    have e1 : F₁.card = 1 := by omega
    have e2 : F₂.card = 1 := by omega
    have da := hdiag hF₁ haF e1
    have db := hdiag hF₂ hbF e2
    have hab' : a = b := by
      have hs' : alab a = alab b := hsdef.symm.trans hs
      unfold alab at hs'
      rw [← da, ← db] at hs'
      have : (a.1 : ℕ) = b.1 := by omega
      have h1 : a.1 = b.1 := Fin.ext this
      exact Prod.ext h1 (by rw [← da, ← db, h1])
    rw [hab'] at ha
    exact (Finset.disjoint_left.mp (hyp_disjoint hne)) ha hb
  set U := (hyp p k₁ ∪ hyp p k₂).filter (fun x => alab x = s) with hU
  have hUc : U.card = F₁.card + F₂.card := by
    rw [hU, filter_union, card_union_of_disjoint (disjoint_filter_filter (hyp_disjoint hne))]
  obtain ⟨t, ht, -⟩ := exists_triple_in (S := hyp p k₁ ∪ hyp p k₂) (U := U) (filter_subset _ _) (by omega)
    (by
      intro x hx y hy z hz
      rw [hU, mem_filter] at hx hy hz
      exact col_of_alab hx.2 hy.2 hz.2)
  have h0 := (tripleCount_eq_zero_iff _).mpr hS
  unfold tripleCount at h0
  rw [card_eq_zero] at h0
  rw [h0] at ht
  exact notMem_empty _ ht

/-! ### The named hypothesis and the conditional theorem -/

/-- **The Weil step, as a named hypothesis (NOT proved here).** For every prime `p ≥ p₀` and all nonzero
`k₁ ≠ k₂` mod `p`, at least `(2/3 - ε) p` pairs `(a, b) ∈ H_{k₁} × H_{k₂}` share an anti-diagonal.
SKEPTIC T018 (second reader HERETIC T025) derives `QA = (2/3) p + O(p^{5/6} log³ p)` from Bombieri's bound on
the irreducible curve `x₁²x₂ - x₁x₂² - k₂x₁ + k₁x₂ = 0` and Erdős–Turán–Koksma; Mathlib has neither. -/
def QEquidist (ε : ℝ) (p₀ : ℕ) : Prop :=
  ∀ p : ℕ, p₀ ≤ p → p.Prime → ∀ k₁ k₂ : ZMod p, k₁ ≠ 0 → k₂ ≠ 0 → k₁ ≠ k₂ →
    (2 / 3 - ε) * (p : ℝ) ≤ (QA p k₁ k₂ : ℝ)

/-- **Theorem H, conditional on the Weil step.** Under `QEquidist ε p₀`, every hyperbola pair with
`p ≥ p₀` spans `T(S) ≥ (1/3 - ε/2) p - 1` collinear triples. -/
theorem theoremH_of_QEquidist {ε : ℝ} {p₀ : ℕ} (hQ : QEquidist ε p₀) {p : ℕ} [hp : Fact p.Prime]
    (hpp : p₀ ≤ p) {k₁ k₂ : ZMod p} (h₁ : k₁ ≠ 0) (h₂ : k₂ ≠ 0) (hne : k₁ ≠ k₂) :
    (1 / 3 - ε / 2) * (p : ℝ) ≤ (tripleCount (hyp p k₁ ∪ hyp p k₂) : ℝ) + 1 := by
  have hA := hQ p hpp hp.out k₁ k₂ h₁ h₂ hne
  have hD := hQ p hpp hp.out (-k₁) (-k₂) (neg_ne_zero.mpr h₁) (neg_ne_zero.mpr h₂)
    (fun h => hne (neg_inj.mp h))
  rw [← QD_eq_QA_neg] at hD
  have hsum := QA_add_QD_le (p := p) hne
  have hsum' : ((QA p k₁ k₂ : ℕ) : ℝ) + (QD p k₁ k₂ : ℝ) ≤
      4 * (tripleCount (hyp p k₁ ∪ hyp p k₂) : ℝ) + 4 := by exact_mod_cast hsum
  linarith

/-- **Theorem H (C-062), with the Weil step as the only hypothesis.** If for every `ε > 0` the
equidistribution `QEquidist ε p₀` holds from some `p₀` on, then for every `ε > 0` and every large prime `p`,
every pair of distinct modular hyperbolas spans at least `(1/3 - ε) p` collinear triples. -/
theorem theoremH (hW : ∀ ε > 0, ∃ p₀, QEquidist ε p₀) :
    ∀ ε > 0, ∃ P : ℕ, ∀ p : ℕ, P ≤ p → p.Prime → ∀ k₁ k₂ : ZMod p, k₁ ≠ 0 → k₂ ≠ 0 → k₁ ≠ k₂ →
      (1 / 3 - ε) * (p : ℝ) ≤ (tripleCount (hyp p k₁ ∪ hyp p k₂) : ℝ) := by
  intro ε hε
  obtain ⟨p₀, hp₀⟩ := hW ε hε
  obtain ⟨N, hN⟩ := exists_nat_gt (2 / ε)
  refine ⟨max p₀ N, fun p hpP hp k₁ k₂ h₁ h₂ hne => ?_⟩
  have : Fact p.Prime := ⟨hp⟩
  have h := theoremH_of_QEquidist hp₀ (le_of_max_le_left hpP) h₁ h₂ hne
  have hN' : (N : ℝ) ≤ p := by exact_mod_cast le_of_max_le_right hpP
  have hεp : 2 ≤ ε * p := by
    have := (div_lt_iff₀ hε).mp hN
    nlinarith
  nlinarith

/-- **Corollary.** Under the same hypothesis, no pair of distinct modular hyperbolas is a no-three-in-line
set (a `2n`-configuration on the `(p-1) × (p-1)` grid) once `p` is large. -/
theorem hyp_pair_not_noThree (hW : ∀ ε > 0, ∃ p₀, QEquidist ε p₀) :
    ∃ P : ℕ, ∀ p : ℕ, P ≤ p → p.Prime → ∀ k₁ k₂ : ZMod p, k₁ ≠ 0 → k₂ ≠ 0 → k₁ ≠ k₂ →
      ¬ NoThreeInLine (hyp p k₁ ∪ hyp p k₂) := by
  obtain ⟨P, hP⟩ := theoremH hW (1 / 6) (by norm_num)
  refine ⟨max P 7, fun p hpP hp k₁ k₂ h₁ h₂ hne hS => ?_⟩
  have h := hP p (le_of_max_le_left hpP) hp k₁ k₂ h₁ h₂ hne
  rw [(tripleCount_eq_zero_iff _).mpr hS] at h
  have h7 : (7 : ℝ) ≤ p := by exact_mod_cast le_of_max_le_right hpP
  norm_num at h
  linarith

end ThmH

end Ouroboros.NoThree
