import Ouroboros.NoThreeInLine.Basic

/-!
# No-three-in-line: two barriers (what no proof of `|S| < 2n` can be)

Session `20261210-no-three-in-line` (HERETIC, T011).

* **E2, LP saturation.** The uniform weight `2/n` on every grid point is a feasible fractional
  solution of value exactly `2n`: weight in `[0,1]`, exactly `2` on every row and column, and at most
  `2` on every line of every slope (`uniform_weight_feasible`). Consequently every LP-dual certificate
  (nonnegative multipliers on finitely many lines and on points, covering every grid point) certifies
  a bound `≥ 2n` (`lp_certificate_ge_two_mul`). No argument that adds up the inequalities
  `|S ∩ L| ≤ 2` with fixed weights can prove `|S| < 2n`.
* **E4, few directions.** (SKEPTIC T003, `work/skeptic_T_few_directions.lean`, ported verbatim into the
  namespace.) For a prime `p` and any set `D` of at most `p - 2` directions there are `2p` points of the
  `p × p` grid with no three on a line whose direction is in `D`.
-/

namespace Ouroboros.NoThree

open Finset

/-! ### Lines -/

/-- The grid point `p` lies on the line `a x + b y = c` (`l = (a, b, c)`). -/
def OnLine {n : ℕ} (l : ℤ × ℤ × ℤ) (p : Fin n × Fin n) : Prop :=
  l.1 * (toZ p).1 + l.2.1 * (toZ p).2 = l.2.2

instance {n : ℕ} (l : ℤ × ℤ × ℤ) (p : Fin n × Fin n) : Decidable (OnLine l p) := by
  unfold OnLine; infer_instance

/-- `l = (a, b, c)` is a genuine line: `(a, b) ≠ (0, 0)`. -/
def IsLine (l : ℤ × ℤ × ℤ) : Prop := l.1 ≠ 0 ∨ l.2.1 ≠ 0

/-- Every line meets the `n × n` grid in at most `n` points. -/
theorem line_card_le {n : ℕ} (l : ℤ × ℤ × ℤ) (hl : IsLine l) :
    (univ.filter (fun p : Fin n × Fin n => OnLine l p)).card ≤ n := by
  rcases hl with ha | hb
  · -- `a ≠ 0`: the second coordinate determines the point
    have : Set.InjOn (fun p : Fin n × Fin n => p.2)
        (univ.filter (fun p : Fin n × Fin n => OnLine l p) : Set (Fin n × Fin n)) := by
      intro p hp q hq hpq
      rw [Finset.mem_coe, Finset.mem_filter] at hp hq
      obtain ⟨-, hp⟩ := hp
      obtain ⟨-, hq⟩ := hq
      unfold OnLine toZ at hp hq
      simp only at hpq hp hq
      have h1 : l.1 * ((p.1 : ℕ) : ℤ) = l.1 * ((q.1 : ℕ) : ℤ) := by rw [hpq] at hp; linarith
      have h2 := mul_left_cancel₀ ha h1
      exact Prod.ext (Fin.ext (by exact_mod_cast h2)) hpq
    calc _ ≤ (univ : Finset (Fin n)).card :=
          card_le_card_of_injOn _ (fun _ _ => mem_univ _) this
      _ = n := by simp
  · have : Set.InjOn (fun p : Fin n × Fin n => p.1)
        (univ.filter (fun p : Fin n × Fin n => OnLine l p) : Set (Fin n × Fin n)) := by
      intro p hp q hq hpq
      rw [Finset.mem_coe, Finset.mem_filter] at hp hq
      obtain ⟨-, hp⟩ := hp
      obtain ⟨-, hq⟩ := hq
      unfold OnLine toZ at hp hq
      simp only at hpq hp hq
      have h1 : l.2.1 * ((p.2 : ℕ) : ℤ) = l.2.1 * ((q.2 : ℕ) : ℤ) := by rw [hpq] at hp; linarith
      have h2 := mul_left_cancel₀ hb h1
      exact Prod.ext hpq (Fin.ext (by exact_mod_cast h2))
    calc _ ≤ (univ : Finset (Fin n)).card :=
          card_le_card_of_injOn _ (fun _ _ => mem_univ _) this
      _ = n := by simp

/-! ### E2: the uniform fractional solution -/

/-- The uniform weight `2/n` on every grid point. -/
def uniformWeight (n : ℕ) (_p : Fin n × Fin n) : ℚ := 2 / n

/-- **E2 (LP saturation).** For `n ≥ 2` the uniform weight `2/n` lies in `[0,1]`, has total `2n`,
puts exactly `2` on every row and every column, and at most `2` on every line of every slope. -/
theorem uniform_weight_feasible {n : ℕ} (hn : 2 ≤ n) :
    (∀ p, 0 ≤ uniformWeight n p ∧ uniformWeight n p ≤ 1) ∧
    (∑ p, uniformWeight n p = 2 * n) ∧
    (∀ y : Fin n, ∑ p ∈ univ.filter (fun p : Fin n × Fin n => p.2 = y), uniformWeight n p = 2) ∧
    (∀ x : Fin n, ∑ p ∈ univ.filter (fun p : Fin n × Fin n => p.1 = x), uniformWeight n p = 2) ∧
    (∀ l : ℤ × ℤ × ℤ, IsLine l →
      ∑ p ∈ univ.filter (fun p : Fin n × Fin n => OnLine l p), uniformWeight n p ≤ 2) := by
  have hn0 : (0 : ℚ) < n := by exact_mod_cast (by omega : 0 < n)
  have hn2 : (2 : ℚ) ≤ n := by exact_mod_cast hn
  refine ⟨fun p => ⟨by unfold uniformWeight; positivity, ?_⟩, ?_, ?_, ?_, ?_⟩
  · unfold uniformWeight; rw [div_le_one hn0]; exact hn2
  · simp only [uniformWeight, sum_const, card_univ, Fintype.card_prod, Fintype.card_fin,
      nsmul_eq_mul]
    push_cast; field_simp
  · intro y
    have : (univ.filter (fun p : Fin n × Fin n => p.2 = y)).card = n := by
      have : univ.filter (fun p : Fin n × Fin n => p.2 = y) = (univ : Finset (Fin n)) ×ˢ {y} := by
        ext ⟨a, b⟩; simp [eq_comm]
      rw [this, card_product]; simp
    simp only [uniformWeight, sum_const, this, nsmul_eq_mul]
    field_simp
  · intro x
    have : (univ.filter (fun p : Fin n × Fin n => p.1 = x)).card = n := by
      have : univ.filter (fun p : Fin n × Fin n => p.1 = x) = {x} ×ˢ (univ : Finset (Fin n)) := by
        ext ⟨a, b⟩; simp [eq_comm]
      rw [this, card_product]; simp
    simp only [uniformWeight, sum_const, this, nsmul_eq_mul]
    field_simp
  · intro l hl
    simp only [uniformWeight, sum_const, nsmul_eq_mul]
    have hc : ((univ.filter (fun p : Fin n × Fin n => OnLine l p)).card : ℚ) ≤ n := by
      exact_mod_cast line_card_le l hl
    calc ((univ.filter (fun p : Fin n × Fin n => OnLine l p)).card : ℚ) * (2 / n)
        ≤ n * (2 / n) := by gcongr
      _ = 2 := by field_simp

/-- **E2, dual form: no fractional certificate beats `2n`.** Take finitely many lines `L`, with
nonnegative multipliers `lam`, and nonnegative point multipliers `mu`, such that every grid point is
covered: `1 ≤ ∑_{l ∈ L, p ∈ l} lam l + mu p`. For a no-three-in-line set `S` this certificate gives
`|S| ≤ 2 ∑ lam + ∑ mu`. The theorem says this bound is never below `2n`. -/
theorem lp_certificate_ge_two_mul {n : ℕ} (hn : 2 ≤ n) (L : Finset (ℤ × ℤ × ℤ))
    (hL : ∀ l ∈ L, IsLine l) (lam : ℤ × ℤ × ℤ → ℚ) (mu : Fin n × Fin n → ℚ)
    (hlam : ∀ l ∈ L, 0 ≤ lam l) (hmu : ∀ p, 0 ≤ mu p)
    (hcover : ∀ p, 1 ≤ (∑ l ∈ L, if OnLine l p then lam l else 0) + mu p) :
    (2 * n : ℚ) ≤ 2 * ∑ l ∈ L, lam l + ∑ p, mu p := by
  obtain ⟨hw01, hwsum, -, -, hwline⟩ := uniform_weight_feasible hn
  set w := uniformWeight n
  calc (2 * n : ℚ) = ∑ p, w p := hwsum.symm
    _ ≤ ∑ p, w p * ((∑ l ∈ L, if OnLine l p then lam l else 0) + mu p) := by
        apply sum_le_sum; intro p _
        have := hcover p
        have h0 := (hw01 p).1
        nlinarith
    _ = ∑ l ∈ L, lam l * ∑ p ∈ univ.filter (fun p : Fin n × Fin n => OnLine l p), w p
          + ∑ p, w p * mu p := by
        simp only [mul_add, sum_add_distrib, mul_sum]
        congr 1
        rw [sum_comm]
        apply sum_congr rfl; intro l _
        rw [sum_filter]
        apply sum_congr rfl; intro p _
        split_ifs <;> ring
    _ ≤ ∑ l ∈ L, lam l * 2 + ∑ p, 1 * mu p := by
        gcongr with l hl p _
        · exact hlam l hl
        · exact hwline l (hL l hl)
        · exact hmu p
        · exact (hw01 p).2
    _ = 2 * ∑ l ∈ L, lam l + ∑ p, mu p := by
        simp only [one_mul, ← sum_mul]; ring

/-! ### E4: few directions never suffice (SKEPTIC T003) -/

/-- `P` and `Q` lie on a common line of direction `d = (u,v)`, i.e. `v*(Qx-Px) = u*(Qy-Py)`. -/
def AlongDir (d : ℤ × ℤ) (P Q : ℕ × ℕ) : Prop :=
  d.2 * ((Q.1 : ℤ) - P.1) = d.1 * ((Q.2 : ℤ) - P.2)

lemma AlongDir.trans' {d : ℤ × ℤ} {P Q R : ℕ × ℕ} (h1 : AlongDir d P Q) (h2 : AlongDir d P R) :
    AlongDir d Q R := by
  unfold AlongDir at *; linear_combination h2 - h1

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

/-- **E4 (SKEPTIC).** For a prime `p` and any set `D` of at most `p - 2` directions (each nonzero
mod `p`) there are `2p` points in the `p × p` grid, no three on a line with direction in `D`. -/
theorem few_directions_do_not_suffice (p : ℕ) [hp : Fact p.Prime] (D : Finset (ℤ × ℤ))
    (hD : D.card + 1 < p) :
    ∃ S : Finset (ℕ × ℕ), S.card = 2 * p ∧ (∀ P ∈ S, P.1 < p ∧ P.2 < p) ∧
      ∀ d ∈ D, ((d.1 : ZMod p) ≠ 0 ∨ (d.2 : ZMod p) ≠ 0) →
        ∀ P ∈ S, ∀ Q ∈ S, ∀ R ∈ S, P ≠ Q → P ≠ R → Q ≠ R →
          ¬ (AlongDir d P Q ∧ AlongDir d P R) := by
  classical
  set B : Finset (ZMod p) := insert 0 (D.image fun d => (d.2 : ZMod p) / d.1) with hB
  have hBcard : B.card < Fintype.card (ZMod p) := by
    rw [ZMod.card]
    calc B.card ≤ (D.image fun d => (d.2 : ZMod p) / d.1).card + 1 := card_insert_le _ _
      _ ≤ D.card + 1 := by gcongr; exact card_image_le
      _ < p := hD
  obtain ⟨k, hkB⟩ : ∃ k, k ∉ B := by
    by_contra hcon
    push Not at hcon
    have : (Finset.univ : Finset (ZMod p)) ⊆ B := fun x _ => hcon x
    have := card_le_card this
    rw [card_univ] at this
    omega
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

end Ouroboros.NoThree
