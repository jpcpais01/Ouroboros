import Mathlib
import Ouroboros.ThreeBody.Syzygy
import Ouroboros.ThreeBody.Parity

/-!
# Three-body problem, Tier I (B2a): odd CF period for classes A and B, without reduction theory

Session 20261210-three-body, ARCHITECT (item L5 of T031). Pure combinatorics; no dynamics.

**Statement.** An *antiholomorphic half period* (class A: `π = id` with the mirror, `n_s/2` odd; class B:
`π` a transposition, `n_s/2` even) forces the primitive period of the continued-fraction necklace of the
shape class to be **odd**, so the fundamental unit `h_α = ∏_{a∈α} [[a,1],[1,0]]` has `det h_α = -1`
(negative Pell). The proof needs no reduction theory and no cyclic reduction:

1. (`cut_antiperiodic_A`, `cut_antiperiodic_B`) the half-period symmetry makes the **cutting word**
   anti-periodic: `ε_{i+m} = -ε_i` (in `ZMod 2`: `cut (i+m) = cut i + 1`). The direction `δ` is unchanged
   by `π = id` and negated by a transposition; the parity of the position moves by `m`. In both
   antiholomorphic cases the two effects add up to a flip.
2. (`nxt`, `digits`) lift the cutting word to `C : ℕ → ZMod 2`; from a letter change `t₀` the successive
   letter changes are `x_j = nxt^[j] t₀`, and the **CF digits** (run lengths, Lemma D: a turn is a
   repeated cutting letter) are `d_j = x_{j+1} - x_j` (`digits_run`: `C` is constant on `(x_j, x_{j+1}]`
   and changes letter at `x_{j+1}`).
3. (`orbit_hits_shift`, `odd_shift_digits`) `nxt` commutes with the shift by `m`, and `t₀ + m` is a letter
   change, reached after `p` steps with `C(t₀+m+1) = C(t₀+1) + p`; anti-periodicity forces **`p` odd**.
   So `d_{j+p} = d_j` with `p` odd (`digits_periodic`).
4. (`odd_cf_period`) the **primitive period** of the digit sequence (`Function.minimalPeriod` of the
   shift) divides `p`, hence is odd. (`syzygy_odd_cf_period_A/B`: the same, from the syzygy sequence.)
5. (`negPell_of_odd_period`) `det ∏_{a∈α}[[a,1],[1,0]] = (-1)^{|α|} = -1`.

**Interpretation inputs (not formalized here).** That the CF necklace of the class is the run-length
necklace of the cutting word (Series coding: `Letters.series_loop`, `Syzygy.isTurn_iff_cut`), and that
`h_α` for the primitive period `α` is the fundamental unit (only used for the reading "negative Pell"; the
oddness of the primitive period itself is fully proven here).
-/

namespace Ouroboros.ThreeBody.OddPeriod

open Ouroboros.ThreeBody.Syzygy

/-! ### Part 1. Antiholomorphic half period ⇒ anti-periodic cutting word -/

section Cut

variable {n : ℕ}

lemma bit_neg (d : ZMod 3) (hd : d ≠ 0) : bit (-d) = bit d + 1 := by revert d; decide

lemma swap_sub (a b x y : ZMod 3) (hab : a ≠ b) :
    Equiv.swap a b y - Equiv.swap a b x = -(y - x) := by
  revert a b x y; decide

lemma par_add_nat (h2 : 2 ∣ n) (i : ZMod n) (m : ℕ) : par h2 (i + m) = par h2 i + m := by
  rw [map_add, map_natCast]

/-- **Class A** (`π = id`, mirror, `m = n_s/2` odd): the cutting word is anti-periodic. -/
theorem cut_antiperiodic_A (h2 : 2 ∣ n) (s : ZMod n → ZMod 3) (m : ℕ) (hm : Odd m)
    (hs : ∀ i, s (i + m) = s i) (i : ZMod n) : cut h2 s (i + m) = cut h2 s i + 1 := by
  unfold cut
  have hd : delta s (i + m) = delta s i := by
    unfold delta
    rw [show i + (m : ZMod n) + 1 = (i + 1) + m by ring, hs, hs]
  rw [hd, par_add_nat, (ZMod.natCast_eq_one_iff_odd).mpr hm]
  ring

/-- **Class B** (`π` a transposition, no mirror, `m = n_s/2` even): the cutting word is anti-periodic. -/
theorem cut_antiperiodic_B (h2 : 2 ∣ n) (s : ZMod n → ZMod 3) (hred : Reduced s) (m : ℕ)
    (hm : Even m) (a b : ZMod 3) (hab : a ≠ b) (hs : ∀ i, s (i + m) = Equiv.swap a b (s i))
    (i : ZMod n) : cut h2 s (i + m) = cut h2 s i + 1 := by
  unfold cut
  have hd : delta s (i + m) = -delta s i := by
    unfold delta
    rw [show i + (m : ZMod n) + 1 = (i + 1) + m by ring, hs, hs, swap_sub _ _ _ _ hab]
  rw [hd, bit_neg _ (delta_ne_zero s hred i), par_add_nat, (ZMod.natCast_eq_zero_iff_even).mpr hm]
  ring

/-- A shift that **preserves** orientation (`π = id` with `m` even, the holomorphic case) leaves the
cutting word periodic instead: there is no parity constraint then. -/
theorem cut_periodic_id_even (h2 : 2 ∣ n) (s : ZMod n → ZMod 3) (m : ℕ) (hm : Even m)
    (hs : ∀ i, s (i + m) = s i) (i : ZMod n) : cut h2 s (i + m) = cut h2 s i := by
  unfold cut
  have hd : delta s (i + m) = delta s i := by
    unfold delta
    rw [show i + (m : ZMod n) + 1 = (i + 1) + m by ring, hs, hs]
  rw [hd, par_add_nat, (ZMod.natCast_eq_zero_iff_even).mpr hm, add_zero]

end Cut

/-! ### Part 2. Run lengths of an anti-periodic binary word -/

section Runs

variable (C : ℕ → ZMod 2)

/-- a letter change right after position `t`: `C (t+1) ≠ C t`. -/
def Brk (t : ℕ) : Prop := C (t + 1) ≠ C t

instance (t : ℕ) : Decidable (Brk C t) := by unfold Brk; infer_instance

lemma zmod2_ne_iff (x y : ZMod 2) : x ≠ y ↔ x = y + 1 := by revert x y; decide

variable {C}

/-- An anti-periodic word changes letter after every position. -/
theorem exists_brk {m : ℕ} (hC : ∀ t, C (t + m) = C t + 1) (t : ℕ) : ∃ g, Brk C (t + 1 + g) := by
  by_contra hno
  push Not at hno
  have hconst : ∀ g, C (t + 1 + g) = C (t + 1) := by
    intro g
    induction g with
    | zero => rfl
    | succ g ih =>
      have := hno g
      unfold Brk at this
      push Not at this
      rw [← add_assoc, this, ih]
  have h1 := hC (t + 1)
  rw [hconst m] at h1
  have : ∀ x : ZMod 2, x ≠ x + 1 := by decide
  exact this _ h1

variable (hex : ∀ t, ∃ g, Brk C (t + 1 + g))

/-- the next letter change strictly after `t`. -/
def nxt (t : ℕ) : ℕ := t + 1 + Nat.find (hex t)

lemma nxt_brk (t : ℕ) : Brk C (nxt hex t) := Nat.find_spec (hex t)

lemma lt_nxt (t : ℕ) : t < nxt hex t := by unfold nxt; omega

lemma not_brk_of_lt_nxt (t u : ℕ) (h1 : t < u) (h2 : u < nxt hex t) : ¬ Brk C u := by
  intro hb
  have : Nat.find (hex t) ≤ u - (t + 1) :=
    Nat.find_min' (hex t) (by rwa [show t + 1 + (u - (t + 1)) = u by omega])
  unfold nxt at h2; omega

lemma nxt_le (t u : ℕ) (h1 : t < u) (hb : Brk C u) : nxt hex t ≤ u := by
  by_contra h; exact not_brk_of_lt_nxt hex t u h1 (by omega) hb

/-- `C` is constant on `(t, nxt t]`. -/
lemma const_until_nxt (t : ℕ) : ∀ g, t + 1 + g ≤ nxt hex t → C (t + 1 + g) = C (t + 1) := by
  intro g
  induction g with
  | zero => intro _; rfl
  | succ g ih =>
    intro hg
    have hb := not_brk_of_lt_nxt hex t (t + 1 + g) (by omega) (by omega)
    unfold Brk at hb; push Not at hb
    rw [← add_assoc, hb, ih (by omega)]

/-- the letter flips across each change: `C (nxt t + 1) = C (t + 1) + 1`. -/
lemma flip_at_nxt (t : ℕ) : C (nxt hex t + 1) = C (t + 1) + 1 := by
  have hb := nxt_brk hex t
  unfold Brk at hb
  have hc := const_until_nxt hex t (nxt hex t - (t + 1)) (by have := lt_nxt hex t; omega)
  rw [show t + 1 + (nxt hex t - (t + 1)) = nxt hex t by have := lt_nxt hex t; omega] at hc
  rw [(zmod2_ne_iff _ _).mp hb, hc]

/-- the `j`-th letter change after `t₀`. -/
def orb (t₀ j : ℕ) : ℕ := (nxt hex)^[j] t₀

lemma orb_succ (t₀ j : ℕ) : orb hex t₀ (j + 1) = nxt hex (orb hex t₀ j) := by
  unfold orb; rw [Function.iterate_succ_apply']

lemma orb_ge (t₀ j : ℕ) : t₀ + j ≤ orb hex t₀ j := by
  induction j with
  | zero => simp [orb]
  | succ j ih => rw [orb_succ]; have := lt_nxt hex (orb hex t₀ j); omega

/-- the intervals `[x_j, x_{j+1})` cover `[t₀, ∞)`. -/
lemma orb_cover (t₀ t : ℕ) (ht : t₀ ≤ t) : ∃ j, orb hex t₀ j ≤ t ∧ t < orb hex t₀ (j + 1) := by
  induction t, ht using Nat.le_induction with
  | base => exact ⟨0, le_refl _, by rw [orb_succ]; exact lt_nxt hex _⟩
  | succ t _ ih =>
    obtain ⟨j, h1, h2⟩ := ih
    by_cases h : t + 1 < orb hex t₀ (j + 1)
    · exact ⟨j, by omega, h⟩
    · refine ⟨j + 1, by omega, ?_⟩
      rw [orb_succ hex t₀ (j + 1)]
      have := lt_nxt hex (orb hex t₀ (j + 1)); omega

/-- every letter change at or after `t₀` (itself a letter change) is some `x_j`. -/
lemma brk_in_orb (t₀ t : ℕ) (ht : t₀ ≤ t) (hb : Brk C t) : ∃ j, orb hex t₀ j = t := by
  obtain ⟨j, h1, h2⟩ := orb_cover hex t₀ t ht
  refine ⟨j, ?_⟩
  by_contra hne
  rw [orb_succ] at h2
  exact not_brk_of_lt_nxt hex _ t (by omega) h2 hb

/-- letters alternate along the orbit: `C (x_j + 1) = C (t₀ + 1) + j`. -/
lemma orb_letter (t₀ j : ℕ) : C (orb hex t₀ j + 1) = C (t₀ + 1) + j := by
  induction j with
  | zero => simp [orb]
  | succ j ih => rw [orb_succ, flip_at_nxt hex, ih]; push_cast; ring

/-- the CF digits: run lengths `d_j = x_{j+1} - x_j`, read from the letter change `t₀`. -/
def digits (t₀ : ℕ) (j : ℕ) : ℕ := orb hex t₀ (j + 1) - orb hex t₀ j

/-- **The digits are the run lengths.** `d_j ≥ 1`, the word is constant on the `j`-th run
`(x_j, x_j + d_j]`, and the next run carries the other letter. -/
theorem digits_run (t₀ j : ℕ) :
    0 < digits hex t₀ j ∧
    (∀ g, 1 ≤ g → g ≤ digits hex t₀ j → C (orb hex t₀ j + g) = C (orb hex t₀ j + 1)) ∧
    C (orb hex t₀ j + digits hex t₀ j + 1) = C (orb hex t₀ j + 1) + 1 := by
  have hlt := lt_nxt hex (orb hex t₀ j)
  have he : orb hex t₀ j + digits hex t₀ j = nxt hex (orb hex t₀ j) := by
    unfold digits; rw [orb_succ]; omega
  refine ⟨by unfold digits; rw [orb_succ]; omega, ?_, ?_⟩
  · intro g hg1 hg2
    have := const_until_nxt hex (orb hex t₀ j) (g - 1) (by omega)
    rwa [show orb hex t₀ j + 1 + (g - 1) = orb hex t₀ j + g by omega] at this
  · rw [he, flip_at_nxt hex]

variable {m : ℕ} (hC : ∀ t, C (t + m) = C t + 1)
include hC

lemma brk_shift (t : ℕ) : Brk C (t + m) ↔ Brk C t := by
  unfold Brk
  rw [show t + m + 1 = t + 1 + m by ring, hC, hC]
  constructor <;> intro h h' <;> apply h
  · rw [h']
  · exact add_right_cancel h'

lemma m_pos : 0 < m := by
  rcases Nat.eq_zero_or_pos m with h | h
  · subst h; have := hC 0; simp at this
  · exact h

/-- `nxt` commutes with the half-period shift. -/
lemma nxt_shift (t : ℕ) : nxt hex (t + m) = nxt hex t + m := by
  have hpos := m_pos hC
  apply le_antisymm
  · apply nxt_le hex _ _ (by have := lt_nxt hex t; omega)
    exact (brk_shift hC _).mpr (nxt_brk hex t)
  · have hgt := lt_nxt hex (t + m)
    have hb : Brk C (nxt hex (t + m) - m) := by
      rw [← brk_shift hC, Nat.sub_add_cancel (by omega)]; exact nxt_brk hex _
    have := nxt_le hex t (nxt hex (t + m) - m) (by omega) hb
    omega

lemma orb_shift (t₀ j : ℕ) : (nxt hex)^[j] (t₀ + m) = (nxt hex)^[j] t₀ + m := by
  induction j with
  | zero => rfl
  | succ j ih => rw [Function.iterate_succ_apply', ih, nxt_shift hex hC, (Function.iterate_succ_apply' (nxt hex) j t₀).symm]

/-- **The key step.** From a letter change `t₀`, the shifted change `t₀ + m` is reached after an **odd**
number `p` of letter changes. -/
theorem orbit_hits_shift (t₀ : ℕ) (ht₀ : Brk C t₀) : ∃ p, Odd p ∧ orb hex t₀ p = t₀ + m := by
  obtain ⟨p, hp⟩ := brk_in_orb hex t₀ (t₀ + m) (by omega) ((brk_shift hC t₀).mpr ht₀)
  refine ⟨p, ?_, hp⟩
  have h1 := orb_letter hex t₀ p
  rw [hp, show t₀ + m + 1 = t₀ + 1 + m by ring, hC] at h1
  have h2 : (p : ZMod 2) = 1 := by
    have := add_left_cancel h1; exact this.symm
  exact (ZMod.natCast_eq_one_iff_odd).mp h2

/-- **The digit sequence has an odd period:** `d_{j+p} = d_j` with `p` odd. -/
theorem digits_periodic (t₀ : ℕ) (ht₀ : Brk C t₀) :
    ∃ p, Odd p ∧ ∀ j, digits hex t₀ (j + p) = digits hex t₀ j := by
  obtain ⟨p, hp, hx⟩ := orbit_hits_shift hex hC t₀ ht₀
  refine ⟨p, hp, fun j => ?_⟩
  have key : ∀ k, orb hex t₀ (k + p) = orb hex t₀ k + m := by
    intro k
    unfold orb at hx ⊢
    rw [Function.iterate_add_apply, hx, orb_shift hex hC]
  unfold digits
  rw [show j + p + 1 = (j + 1) + p by ring, key, key]
  omega

omit hC in
/-- the shift on digit sequences. -/
def shift (d : ℕ → ℕ) : ℕ → ℕ := fun j => d (j + 1)

omit hC in
lemma shift_iterate (d : ℕ → ℕ) (p : ℕ) : shift^[p] d = fun j => d (j + p) := by
  induction p generalizing d with
  | zero => rfl
  | succ p ih =>
    rw [Function.iterate_succ_apply, ih]
    funext j; simp only [shift]; ring_nf

/-- **L5 (B2a without reduction theory).** For an anti-periodic word, the CF digit sequence read from
any letter change has **odd primitive period** (and it is purely periodic). -/
theorem odd_cf_period (t₀ : ℕ) (ht₀ : Brk C t₀) :
    0 < Function.minimalPeriod shift (digits hex t₀) ∧
    Odd (Function.minimalPeriod shift (digits hex t₀)) := by
  obtain ⟨p, hp, hper⟩ := digits_periodic hex hC t₀ ht₀
  have hpt : Function.IsPeriodicPt shift p (digits hex t₀) := by
    unfold Function.IsPeriodicPt Function.IsFixedPt
    rw [shift_iterate]; funext j; exact hper j
  exact ⟨hpt.minimalPeriod_pos hp.pos, Odd.of_dvd_nat hp hpt.minimalPeriod_dvd⟩

end Runs

/-! ### Part 3. From the syzygy sequence -/

section Syzygy

variable {n : ℕ}

/-- the cutting word of a cyclic syzygy sequence, read on `ℕ`. -/
def cutN (h2 : 2 ∣ n) (s : ZMod n → ZMod 3) (t : ℕ) : ZMod 2 := cut h2 s (t : ZMod n)

lemma cutN_anti (h2 : 2 ∣ n) (s : ZMod n → ZMod 3) (m : ℕ)
    (h : ∀ i : ZMod n, cut h2 s (i + m) = cut h2 s i + 1) (t : ℕ) :
    cutN h2 s (t + m) = cutN h2 s t + 1 := by
  unfold cutN; rw [Nat.cast_add]; exact h _

/-- **Class A.** A half-period symmetry `s_{i+m} = s_i` with `m` odd (relabelling `id`, with the mirror):
the CF digit sequence of the cutting word, read from any letter change, has **odd** primitive period. -/
theorem syzygy_odd_cf_period_A (h2 : 2 ∣ n) (s : ZMod n → ZMod 3) (m : ℕ) (hm : Odd m)
    (hs : ∀ i, s (i + m) = s i) :
    ∃ hex : ∀ t, ∃ g, Brk (cutN h2 s) (t + 1 + g),
      (∃ t₀, Brk (cutN h2 s) t₀) ∧
      ∀ t₀, Brk (cutN h2 s) t₀ → Odd (Function.minimalPeriod shift (digits hex t₀)) := by
  have hC := cutN_anti h2 s m (cut_antiperiodic_A h2 s m hm hs)
  have hex := exists_brk hC
  refine ⟨hex, ⟨_, (hex 0).choose_spec⟩, fun t₀ ht₀ => (odd_cf_period hex hC t₀ ht₀).2⟩

/-- **Class B.** A half-period symmetry `s_{i+m} = (a b)(s_i)` (a transposition, no mirror) with `m` even:
the CF digit sequence has **odd** primitive period. -/
theorem syzygy_odd_cf_period_B (h2 : 2 ∣ n) (s : ZMod n → ZMod 3) (hred : Reduced s) (m : ℕ)
    (hm : Even m) (a b : ZMod 3) (hab : a ≠ b) (hs : ∀ i, s (i + m) = Equiv.swap a b (s i)) :
    ∃ hex : ∀ t, ∃ g, Brk (cutN h2 s) (t + 1 + g),
      (∃ t₀, Brk (cutN h2 s) t₀) ∧
      ∀ t₀, Brk (cutN h2 s) t₀ → Odd (Function.minimalPeriod shift (digits hex t₀)) := by
  have hC := cutN_anti h2 s m (cut_antiperiodic_B h2 s hred m hm a b hab hs)
  have hex := exists_brk hC
  refine ⟨hex, ⟨_, (hex 0).choose_spec⟩, fun t₀ ht₀ => (odd_cf_period hex hC t₀ ht₀).2⟩

/-- **Negative Pell.** If the primitive CF period `α` has odd length, its CF product has `det = -1`. -/
theorem negPell_of_odd_period (α : List ℕ) (hα : Odd α.length) :
    (Parity.cfProd α).det = -1 := by
  have : ∀ l : List ℕ, (Parity.cfProd l).det = (-1) ^ l.length := by
    intro l
    induction l with
    | nil => simp [Parity.cfProd]
    | cons a l ih =>
      have e : Parity.cfProd (a :: l) = Parity.cf a * Parity.cfProd l := by simp [Parity.cfProd]
      rw [e, Matrix.det_mul, Parity.cf_det, ih, List.length_cons, pow_succ]; ring
  rw [this, hα.neg_one_pow]

/-- Sanity: the figure-eight `012012` (`n = 6`, half period `m = 3` odd with `π = id`, class A) has an
anti-periodic cutting word (`ε = LRLRLR`, all digits `1`, primitive period `α = (1)`). -/
example : ∀ i : ZMod 6,
    cut (n := 6) ⟨3, rfl⟩ (fun i => (i.val : ZMod 3)) (i + 3) =
      cut (n := 6) ⟨3, rfl⟩ (fun i => (i.val : ZMod 3)) i + 1 := by
  decide

end Syzygy

end Ouroboros.ThreeBody.OddPeriod
