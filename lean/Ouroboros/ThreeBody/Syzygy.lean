import Mathlib

/-!
# Three-body problem, Tier I: combinatorics of cyclic syzygy sequences

Session 20261210-three-body, breakout B4 (SKEPTIC). Pure combinatorics; no dynamics.

**Model.** A reduced cyclic syzygy sequence of length `n` is a map `s : ZMod n → ZMod 3`
(position ↦ which body is in the middle, bodies labelled `0,1,2`), with `s (i+1) ≠ s i` for all `i`
(no stutter, cyclically). Indexing by `ZMod n` builds the cyclic adjacency in: a rotation of the cyclic
word is precomposition with `i ↦ i + c`, the reversal is precomposition with `i ↦ -i`, and a relabeling
of the bodies is postcomposition with a permutation of `ZMod 3`. For the free-group word and the cutting
letters we also need `n` even (crossings of the equator alternate hemispheres): hypothesis `2 ∣ n`.

**Definitions.** `turns s` = #{i : s(i-1) = s(i+1)}, `passes s` = #{i : s(i-1) ≠ s(i+1)} (Heretic T008),
`mult s k` = #{i : s i = k} (= `m_k`), `wordLength s k` = #{i : s i ≠ k} (= length of the word `w_k`
obtained by collapsing the edge `e_k` of the theta graph, Heretic T008).

**Results.**
* `passes_add_turns`  : `P + R = n`.
* `wordLength_add_mult`, `wordLength_eq` : `|w_k| + m_k = n`, i.e. `|w_k| = n_s - m_k`.
* `sum_wordLength`    : `|w_0| + |w_1| + |w_2| = 2n` (so the label-average of `|w_k|` is `2n/3`).
* `word_cyclically_reduced` : the word `w_k` has no cancellation, cyclically (this is what makes
  `|w_k| = n_s - m_k` the length of the *reduced* word).
* `wordLength_not_invariant` : an explicit sequence with `|w_0| ≠ |w_1|` (Heretic's point: `L_f` depends on
  the labels).
* `turns_relabel`, `turns_reverse`, `turns_rotate` (and the same for passes): `(P,R)` is invariant under
  `S₃` relabelings, reversal and rotation; `mult_relabel` : `m_{π k}(π ∘ s) = m_k(s)`.
* **Lemma D** (Architect T009): `isTurn_iff_delta` (turn at `i` ⟺ `δ_i = -δ_{i-1}`, `δ_i = s(i+1) - s(i)`),
  `isTurn_iff_cut` (turn at `i` ⟺ the cutting letter `ε_i` equals `ε_{i-1}`), and `passes_even`
  (`P` is even: the CF necklace has an even number `2m` of digits). `passes_odd_example` shows that
  `2 ∣ n` cannot be dropped.
* `passes_eq_zero_iff` : `P = 0` iff `s` is 2-periodic (a peripheral loop round one binary collision;
  there is no CF necklace then).
-/

namespace Ouroboros.ThreeBody.Syzygy

variable {n : ℕ} [NeZero n]

/-- No stutter: consecutive syzygies (cyclically) are of different types. -/
def Reduced (s : ZMod n → ZMod 3) : Prop := ∀ i, s (i + 1) ≠ s i

/-- Position `i` is a turn (Heretic) / return (Scholar) if `s (i-1) = s (i+1)`. -/
def IsTurn (s : ZMod n → ZMod 3) (i : ZMod n) : Prop := s (i - 1) = s (i + 1)

def turns (s : ZMod n → ZMod 3) : ℕ := (Finset.univ.filter fun i => s (i - 1) = s (i + 1)).card
def passes (s : ZMod n → ZMod 3) : ℕ := (Finset.univ.filter fun i => s (i - 1) ≠ s (i + 1)).card
/-- `m_k`: number of syzygies of type `k`. -/
def mult (s : ZMod n → ZMod 3) (k : ZMod 3) : ℕ := (Finset.univ.filter fun i => s i = k).card
/-- `|w_k|`: one letter per syzygy not of type `k`. -/
def wordLength (s : ZMod n → ZMod 3) (k : ZMod 3) : ℕ :=
  (Finset.univ.filter fun i => s i ≠ k).card

/-! ### Counting identities -/

theorem passes_add_turns (s : ZMod n → ZMod 3) : passes s + turns s = n := by
  unfold passes turns
  rw [add_comm, Finset.card_filter_add_card_filter_not, Finset.card_univ, ZMod.card]

theorem wordLength_add_mult (s : ZMod n → ZMod 3) (k : ZMod 3) : wordLength s k + mult s k = n := by
  unfold wordLength mult
  rw [add_comm, Finset.card_filter_add_card_filter_not, Finset.card_univ, ZMod.card]

/-- **`|w_k| = n_s - m_k`** (natural subtraction is harmless here since `m_k ≤ n`). -/
theorem wordLength_eq (s : ZMod n → ZMod 3) (k : ZMod 3) : wordLength s k = n - mult s k := by
  have := wordLength_add_mult s k; omega

/-- The three labellings together: `|w_0| + |w_1| + |w_2| = 2 n_s`. -/
theorem sum_wordLength (s : ZMod n → ZMod 3) : ∑ k : ZMod 3, wordLength s k = 2 * n := by
  unfold wordLength
  simp_rw [Finset.card_filter]
  rw [Finset.sum_comm]
  have h2 : ∀ a : ZMod 3, (∑ k : ZMod 3, if a ≠ k then 1 else 0) = 2 := by decide
  simp_rw [h2]
  rw [Finset.sum_const, Finset.card_univ, ZMod.card, smul_eq_mul, mul_comm]

/-- The cyclic sequence `0 1 0 2`. -/
def ex0102 : ZMod 4 → ZMod 3 := fun i => if i = 1 then 1 else if i = 3 then 2 else 0

/-- **`L_f` is label-dependent** (Heretic T008): for the cyclic sequence `0 1 0 2`, `|w_0| = 2` but `|w_1| = 3`. -/
theorem wordLength_not_invariant :
    Reduced ex0102 ∧ wordLength ex0102 0 = 2 ∧ wordLength ex0102 1 = 3 := by
  unfold Reduced wordLength ex0102; decide

/-! ### Symmetries: rotation, reversal, relabeling -/

lemma card_filter_comp_equiv (e : ZMod n ≃ ZMod n) (p : ZMod n → Prop) [DecidablePred p] :
    (Finset.univ.filter fun i => p (e i)).card = (Finset.univ.filter p).card := by
  simp_rw [Finset.card_filter]
  exact Equiv.sum_comp e (fun i => if p i then 1 else 0)

theorem turns_rotate (s : ZMod n → ZMod 3) (c : ZMod n) : turns (fun i => s (i + c)) = turns s := by
  unfold turns
  rw [← card_filter_comp_equiv (Equiv.addRight c) (fun i => s (i - 1) = s (i + 1))]
  congr 1; apply Finset.filter_congr; intro i _
  simp only [Equiv.coe_addRight]; ring_nf

theorem turns_reverse (s : ZMod n → ZMod 3) : turns (fun i => s (-i)) = turns s := by
  unfold turns
  rw [← card_filter_comp_equiv (Equiv.neg _) (fun i => s (i - 1) = s (i + 1))]
  congr 1; apply Finset.filter_congr; intro i _
  simp only [Equiv.neg_apply]
  rw [eq_comm]; ring_nf

theorem turns_relabel (s : ZMod n → ZMod 3) (π : Equiv.Perm (ZMod 3)) :
    turns (fun i => π (s i)) = turns s := by
  unfold turns; simp [π.injective.eq_iff]

theorem passes_rotate (s : ZMod n → ZMod 3) (c : ZMod n) : passes (fun i => s (i + c)) = passes s := by
  have h1 := passes_add_turns (fun i => s (i + c)); have h2 := passes_add_turns s
  rw [turns_rotate] at h1; omega

theorem passes_reverse (s : ZMod n → ZMod 3) : passes (fun i => s (-i)) = passes s := by
  have h1 := passes_add_turns (fun i => s (-i)); have h2 := passes_add_turns s
  rw [turns_reverse] at h1; omega

theorem passes_relabel (s : ZMod n → ZMod 3) (π : Equiv.Perm (ZMod 3)) :
    passes (fun i => π (s i)) = passes s := by
  have h1 := passes_add_turns (fun i => π (s i)); have h2 := passes_add_turns s
  rw [turns_relabel] at h1; omega

theorem mult_relabel (s : ZMod n → ZMod 3) (π : Equiv.Perm (ZMod 3)) (k : ZMod 3) :
    mult (fun i => π (s i)) (π k) = mult s k := by
  unfold mult; simp [π.injective.eq_iff]

omit [NeZero n] in
theorem reduced_reverse (s : ZMod n → ZMod 3) (h : Reduced s) : Reduced (fun i => s (-i)) := by
  intro i
  have := h (-i - 1)
  simp only [sub_add_cancel] at this
  show s (-(i + 1)) ≠ s (-i)
  rw [neg_add', ne_comm]; exact this

omit [NeZero n] in
theorem reduced_relabel (s : ZMod n → ZMod 3) (h : Reduced s) (π : Equiv.Perm (ZMod 3)) :
    Reduced (fun i => π (s i)) := fun i => by simpa [π.injective.eq_iff] using h i

/-! ### Lemma D: turns, passes and the cutting (continued-fraction) letters -/

/-- `δ_i = s(i+1) - s(i) ∈ {±1} ⊂ ZMod 3`. -/
def delta (s : ZMod n → ZMod 3) (i : ZMod n) : ZMod 3 := s (i + 1) - s i

omit [NeZero n] in
lemma delta_ne_zero (s : ZMod n → ZMod 3) (h : Reduced s) (i : ZMod n) : delta s i ≠ 0 :=
  sub_ne_zero.mpr (h i)

omit [NeZero n] in
/-- **Lemma D, first form:** turn at `i` ⟺ `δ_i = -δ_{i-1}`. -/
theorem isTurn_iff_delta (s : ZMod n → ZMod 3) (i : ZMod n) :
    IsTurn s i ↔ delta s i = -delta s (i - 1) := by
  unfold IsTurn delta
  rw [sub_add_cancel]
  constructor <;> intro h <;> linear_combination -h

/-- Parity of a position (needs `n` even). -/
def par (h2 : 2 ∣ n) : ZMod n →+* ZMod 2 := ZMod.castHom h2 (ZMod 2)

/-- `δ = -1` ↦ `1`, `δ = +1` ↦ `0`. -/
def bit (d : ZMod 3) : ZMod 2 := if d = 2 then 1 else 0

/-- The cutting letter (`L ↦ 0`, `R ↦ 1`): `ε_i = (-1)^i δ_i`, written additively in `ZMod 2`. -/
def cut (h2 : 2 ∣ n) (s : ZMod n → ZMod 3) (i : ZMod n) : ZMod 2 := bit (delta s i) + par h2 i

omit [NeZero n] in
/-- **Lemma D, second form:** turn at `i` ⟺ the cutting letter does not change at `i`. -/
theorem isTurn_iff_cut (h2 : 2 ∣ n) (s : ZMod n → ZMod 3) (h : Reduced s) (i : ZMod n) :
    IsTurn s i ↔ cut h2 s i = cut h2 s (i - 1) := by
  rw [isTurn_iff_delta]
  unfold cut
  have hp : par h2 i = par h2 (i - 1) + 1 := by rw [map_sub, map_one, sub_add_cancel]
  rw [hp]
  have key : ∀ d d' : ZMod 3, d ≠ 0 → d' ≠ 0 → ∀ p : ZMod 2,
      (d = -d' ↔ bit d + (p + 1) = bit d' + p) := by decide
  exact key _ _ (delta_ne_zero s h i) (delta_ne_zero s h (i - 1)) _

/-- **The number of passes is even** (= number of CF digits `2m`), for `n` even. -/
theorem passes_even (h2 : 2 ∣ n) (s : ZMod n → ZMod 3) (h : Reduced s) : Even (passes s) := by
  rw [← ZMod.natCast_eq_zero_iff_even]
  set c := cut h2 s
  have hdiff : ∀ a b : ZMod 2, a - b = if a ≠ b then 1 else 0 := by decide
  have htel : ∑ i : ZMod n, (c i - c (i - 1)) = 0 := by
    rw [Finset.sum_sub_distrib, sub_eq_zero]
    exact (Equiv.sum_comp (Equiv.subRight (1 : ZMod n)) c).symm
  have hpass : passes s = (Finset.univ.filter fun i => c i ≠ c (i - 1)).card := by
    unfold passes; congr 1; apply Finset.filter_congr; intro i _
    exact not_congr (isTurn_iff_cut h2 s h i)
  rw [hpass, ← htel]
  simp_rw [hdiff]
  rw [Finset.sum_boole]

/-- `2 ∣ n` is needed: the 3-cycle `0 1 2` is stutter-free with 3 passes. -/
theorem passes_odd_example :
    Reduced (fun i : ZMod 3 => i) ∧ passes (fun i : ZMod 3 => i) = 3 := by
  unfold Reduced passes; decide

/-- `P = 0` iff the sequence is 2-periodic, `x y x y …`: a loop round a single binary collision. -/
theorem passes_eq_zero_iff (s : ZMod n → ZMod 3) : passes s = 0 ↔ ∀ i, s (i + 2) = s i := by
  unfold passes
  rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
  constructor
  · intro hP i
    have := hP (Finset.mem_univ (i + 1))
    simp only [ne_eq, not_not, add_sub_cancel_right] at this
    rw [this]; ring_nf
  · intro hP i _
    simp only [ne_eq, not_not]
    have := hP (i - 1)
    rw [← this]; ring_nf

/-! ### The free-group word `w_k` is cyclically reduced -/

/-- The letter of position `i` in `w_k`: generator `x_{s i}` with orientation `par i`
(crossing north→south or south→north). Two letters are mutually inverse iff same generator,
opposite orientation. -/
def Inverse (p q : ZMod 3 × ZMod 2) : Prop := p.1 = q.1 ∧ p.2 ≠ q.2

omit [NeZero n] in
/-- **No cancellation in `w_k`.** If position `i` contributes a letter (`s i ≠ k`), the next letter of
the cyclic word `w_k` sits at `i+1` or (if `s (i+1) = k`) at `i+2`, and it is not the inverse of the
letter at `i`. -/
theorem word_cyclically_reduced (h2 : 2 ∣ n) (s : ZMod n → ZMod 3) (h : Reduced s) (k : ZMod 3)
    (i : ZMod n) (_hi : s i ≠ k) :
    (s (i + 1) ≠ k ∧ ¬ Inverse (s i, par h2 i) (s (i + 1), par h2 (i + 1))) ∨
    (s (i + 1) = k ∧ s (i + 2) ≠ k ∧ ¬ Inverse (s i, par h2 i) (s (i + 2), par h2 (i + 2))) := by
  by_cases hk : s (i + 1) = k
  · right
    refine ⟨hk, ?_, ?_⟩
    · have := h (i + 1)
      rw [add_assoc, one_add_one_eq_two, hk] at this; exact this
    · rintro ⟨-, hne⟩
      apply hne
      simp only [map_add, map_ofNat]
      have : (2 : ZMod 2) = 0 := rfl
      rw [this, add_zero]
  · left
    exact ⟨hk, fun hinv => h i hinv.1.symm⟩

end Ouroboros.ThreeBody.Syzygy
