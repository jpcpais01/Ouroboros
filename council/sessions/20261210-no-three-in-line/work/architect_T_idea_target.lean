import Mathlib

/-!
ARCHITECT, idea round, session 20261210-no-three-in-line.
Pinned statement of the target, plus the first rigidity lemma (2 per row when |S| = 2n).
-/

namespace NoThree

/-- Three points of ℤ² are collinear: the cross product of `q - p` and `r - p` vanishes. -/
def Collinear3 (p q r : ℤ × ℤ) : Prop :=
  (q.1 - p.1) * (r.2 - p.2) = (q.2 - p.2) * (r.1 - p.1)

/-- A grid point of `{0,…,n-1}²` viewed in ℤ². -/
def toZ {n : ℕ} (p : Fin n × Fin n) : ℤ × ℤ := (((p.1 : ℕ) : ℤ), ((p.2 : ℕ) : ℤ))

/-- No three distinct points of `S` are collinear (any slope). -/
def NoThreeInLine {n : ℕ} (S : Finset (Fin n × Fin n)) : Prop :=
  ∀ p ∈ S, ∀ q ∈ S, ∀ r ∈ S, p ≠ q → p ≠ r → q ≠ r → ¬ Collinear3 (toZ p) (toZ q) (toZ r)

/-- **The target** (open): for all large `n`, every no-three-in-line set has fewer than `2n` points. -/
def Target : Prop :=
  ∃ N : ℕ, ∀ n ≥ N, ∀ S : Finset (Fin n × Fin n), NoThreeInLine S → S.card < 2 * n

/-- The points of `S` in row `y`. -/
def row {n : ℕ} (S : Finset (Fin n × Fin n)) (y : Fin n) : Finset (Fin n × Fin n) :=
  S.filter (fun p => p.2 = y)

lemma row_card_le_two {n : ℕ} (S : Finset (Fin n × Fin n)) (h : NoThreeInLine S) (y : Fin n) :
    (row S y).card ≤ 2 := by
  by_contra hc
  rw [not_le] at hc
  obtain ⟨p, hp, q, hq, r, hr, hpq, hpr, hqr⟩ := Finset.two_lt_card.mp hc
  simp only [row, Finset.mem_filter] at hp hq hr
  apply h p hp.1 q hq.1 r hr.1 hpq hpr hqr
  simp [Collinear3, toZ, hp.2, hq.2, hr.2]

lemma card_eq_sum_rows {n : ℕ} (S : Finset (Fin n × Fin n)) :
    S.card = ∑ y : Fin n, (row S y).card := by
  simpa [row] using Finset.card_eq_sum_card_fiberwise (f := fun p : Fin n × Fin n => p.2)
    (t := Finset.univ) (fun p _ => Finset.mem_univ _)

/-- The trivial bound `|S| ≤ 2n`. -/
theorem card_le_two_mul {n : ℕ} (S : Finset (Fin n × Fin n)) (h : NoThreeInLine S) :
    S.card ≤ 2 * n := by
  rw [card_eq_sum_rows]
  calc ∑ y : Fin n, (row S y).card ≤ ∑ _y : Fin n, 2 :=
        Finset.sum_le_sum (fun y _ => row_card_le_two S h y)
    _ = 2 * n := by simp [mul_comm]

/-- Rigidity: a `2n`-configuration has exactly two points in every row. -/
theorem row_card_eq_two {n : ℕ} (S : Finset (Fin n × Fin n)) (h : NoThreeInLine S)
    (hc : S.card = 2 * n) (y : Fin n) : (row S y).card = 2 := by
  have hsum : ∑ y : Fin n, (row S y).card = ∑ _y : Fin n, 2 := by
    rw [← card_eq_sum_rows, hc]; simp [mul_comm]
  have := (Finset.sum_eq_sum_iff_of_le (fun y _ => row_card_le_two S h y)).mp hsum y
    (Finset.mem_univ _)
  exact this

end NoThree
