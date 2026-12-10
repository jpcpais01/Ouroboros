import Mathlib

/-!
SKEPTIC, opening idea round: the "few directions" obstruction.

For a prime p and ANY set D of at most p-2 directions, there is a set of 2p points of the
p x p grid (two translates of a linear permutation mod p) such that no line whose direction
lies in D contains three of the points.  Hence no argument that only uses lines in fewer than
p-1 directions (for instance: rows, columns, and all slopes u/v with |u|,|v| <= c*sqrt p) can
prove that 2n points fail, not even for infinitely many n.
-/

open Finset

/-- `P` and `Q` lie on a common line of direction `d = (u,v)`, i.e. `v*(Qx-Px) = u*(Qy-Py)`. -/
def AlongDir (d : ℤ × ℤ) (P Q : ℕ × ℕ) : Prop :=
  d.2 * ((Q.1 : ℤ) - P.1) = d.1 * ((Q.2 : ℤ) - P.2)

lemma AlongDir.trans' {d : ℤ × ℤ} {P Q R : ℕ × ℕ} (h1 : AlongDir d P Q) (h2 : AlongDir d P R) :
    AlongDir d Q R := by
  unfold AlongDir at *; linear_combination h2 - h1

lemma AlongDir.symm' {d : ℤ × ℤ} {P Q : ℕ × ℕ} (h : AlongDir d P Q) : AlongDir d Q P := by
  unfold AlongDir at *; linear_combination -h

/-- Two points of the same translate `y = k x + c (mod p)` never share a line of a good direction. -/
lemma same_half (p : ℕ) [Fact p.Prime] (k c : ZMod p) (d : ℤ × ℤ)
    (hk : (d.2 : ZMod p) - d.1 * k ≠ 0) (x1 x2 : ℕ) (h1 : x1 < p) (h2 : x2 < p)
    (h : AlongDir d (x1, (k * x1 + c).val) (x2, (k * x2 + c).val)) : x1 = x2 := by
  unfold AlongDir at h
  have h' := congrArg (Int.cast : ℤ → ZMod p) h
  push_cast at h'
  simp only [ZMod.natCast_val, ZMod.cast_id', id] at h'
  have hm : ((d.2 : ZMod p) - d.1 * k) * ((x2 : ZMod p) - x1) = 0 := by linear_combination h'
  rcases mul_eq_zero.1 hm with h0 | h0
  · exact absurd h0 hk
  · have h3 : (x2 : ZMod p) = x1 := sub_eq_zero.1 h0
    rw [ZMod.natCast_eq_natCast_iff', Nat.mod_eq_of_lt h1, Nat.mod_eq_of_lt h2] at h3
    exact h3.symm

theorem few_directions_do_not_suffice (p : ℕ) [hp : Fact p.Prime] (D : Finset (ℤ × ℤ))
    (hD : D.card + 1 < p) :
    ∃ S : Finset (ℕ × ℕ), S.card = 2 * p ∧ (∀ P ∈ S, P.1 < p ∧ P.2 < p) ∧
      ∀ d ∈ D, ((d.1 : ZMod p) ≠ 0 ∨ (d.2 : ZMod p) ≠ 0) →
        ∀ P ∈ S, ∀ Q ∈ S, ∀ R ∈ S, P ≠ Q → P ≠ R → Q ≠ R →
          ¬ (AlongDir d P Q ∧ AlongDir d P R) := by
  classical
  -- choose a good slope k: not 0 and not v/u for any (u,v) ∈ D
  set B : Finset (ZMod p) := insert 0 (D.image fun d => (d.2 : ZMod p) / d.1) with hB
  have hBcard : B.card < Fintype.card (ZMod p) := by
    rw [ZMod.card]
    calc B.card ≤ (D.image fun d => (d.2 : ZMod p) / d.1).card + 1 := card_insert_le _ _
      _ ≤ D.card + 1 := by gcongr; exact card_image_le
      _ < p := hD
  obtain ⟨k, hkB⟩ : ∃ k, k ∉ B := by
    by_contra hcon
    push_neg at hcon
    have : (Finset.univ : Finset (ZMod p)) ⊆ B := fun x _ => hcon x
    have := card_le_card this
    rw [card_univ] at this
    omega
  have hk0 : k ≠ 0 := fun h => hkB (by rw [hB, h]; exact mem_insert_self _ _)
  have hgood : ∀ d ∈ D, ((d.1 : ZMod p) ≠ 0 ∨ (d.2 : ZMod p) ≠ 0) →
      (d.2 : ZMod p) - d.1 * k ≠ 0 := by
    intro d hd hnd heq
    by_cases hu : (d.1 : ZMod p) = 0
    · rw [hu, zero_mul, sub_zero] at heq
      rcases hnd with h | h <;> contradiction
    · apply hkB
      rw [hB]
      apply mem_insert_of_mem
      rw [mem_image]
      refine ⟨d, hd, ?_⟩
      rw [div_eq_iff hu]
      linear_combination heq
  -- the configuration
  let f : ℕ × ZMod p → ℕ × ℕ := fun xc => (xc.1, (k * xc.1 + xc.2).val)
  let T : Finset (ℕ × ZMod p) := range p ×ˢ ({0, 1} : Finset (ZMod p))
  have hinj : Set.InjOn f T := by
    intro a _ b _ hab
    simp only [f, Prod.mk.injEq] at hab
    obtain ⟨h1, h2⟩ := hab
    have h2' := ZMod.val_injective p h2
    rw [h1] at h2'
    exact Prod.ext h1 (add_left_cancel h2')
  refine ⟨T.image f, ?_, ?_, ?_⟩
  · rw [card_image_of_injOn hinj, card_product, card_range]
    have h01 : (0 : ZMod p) ≠ 1 := zero_ne_one
    rw [card_pair h01]; ring
  · intro P hP
    obtain ⟨⟨x, c⟩, hxc, rfl⟩ := mem_image.1 hP
    simp only [T, mem_product, mem_range] at hxc
    exact ⟨hxc.1, ZMod.val_lt _⟩
  · intro d hd hnd P hP Q hQ R hR hPQ hPR hQR ⟨h1, h2⟩
    have hk := hgood d hd hnd
    obtain ⟨⟨x1, c1⟩, hx1, rfl⟩ := mem_image.1 hP
    obtain ⟨⟨x2, c2⟩, hx2, rfl⟩ := mem_image.1 hQ
    obtain ⟨⟨x3, c3⟩, hx3, rfl⟩ := mem_image.1 hR
    simp only [T, mem_product, mem_range, mem_insert, mem_singleton] at hx1 hx2 hx3
    simp only [f] at *
    -- two of the three points lie in the same translate
    have key : ∀ (a b : ℕ) (c : ZMod p), a < p → b < p →
        AlongDir d (a, (k * a + c).val) (b, (k * b + c).val) →
        ((a, (k * (a : ZMod p) + c).val) : ℕ × ℕ) = (b, (k * (b : ZMod p) + c).val) := by
      intro a b c ha hb hab
      have := same_half p k c d hk a b ha hb hab
      subst this; rfl
    have h3 := AlongDir.trans' h1 h2
    rcases hx1.2 with rfl | rfl <;> rcases hx2.2 with rfl | rfl <;> rcases hx3.2 with rfl | rfl
    all_goals first
      | exact hPQ (key _ _ _ hx1.1 hx2.1 h1)
      | exact hPR (key _ _ _ hx1.1 hx3.1 h2)
      | exact hQR (key _ _ _ hx2.1 hx3.1 h3)
