import Mathlib

/-!
# No-three-in-line: the basic definitions and the pinned target

Session `20261210-no-three-in-line` (HERETIC, T011; definitions from ARCHITECT T005,
`work/architect_T_idea_target.lean`).

* `Collinear3 p q r` : the cross product of `q - p` and `r - p` vanishes (points of `ℤ²`).
* `collinear3_iff_collinear` : `Collinear3` agrees with Mathlib's `Collinear k {p, q, r}` after casting
  into `k × k`, for every field `k` of characteristic zero (`ℚ`, `ℝ`, ...).
  The field version `cross_eq_zero_iff_collinear` holds for every field.
* `NoThreeInLine S` for `S : Finset (Fin n × Fin n)`, and `Target` (the open statement).
* `card_le_two_mul` (`|S| ≤ 2n`), and rigidity: if `|S| = 2n` then every row and every column
  has exactly two points (`row_card_eq_two`, `col_card_eq_two`).
-/

namespace Ouroboros.NoThree

/-- Three points of `ℤ²` are collinear: the cross product of `q - p` and `r - p` vanishes. -/
def Collinear3 (p q r : ℤ × ℤ) : Prop :=
  (q.1 - p.1) * (r.2 - p.2) = (q.2 - p.2) * (r.1 - p.1)

instance (p q r : ℤ × ℤ) : Decidable (Collinear3 p q r) := by
  unfold Collinear3; infer_instance

/-! ### Agreement with Mathlib's `Collinear` -/

section Field

variable {k : Type*} [Field k]

/-- In the plane `k × k` over any field, three points are collinear (Mathlib's `Collinear`) iff the
cross product of `q - p` and `r - p` vanishes. -/
theorem cross_eq_zero_iff_collinear (p q r : k × k) :
    (q.1 - p.1) * (r.2 - p.2) = (q.2 - p.2) * (r.1 - p.1) ↔
      Collinear k ({p, q, r} : Set (k × k)) := by
  rw [collinear_iff_of_mem (p₀ := p) (by simp)]
  constructor
  · intro h
    by_cases hqp : q = p
    · refine ⟨r - p, ?_⟩
      intro x hx
      simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx
      rcases hx with rfl | rfl | rfl
      · exact ⟨0, by simp⟩
      · exact ⟨0, by simp [hqp]⟩
      · exact ⟨1, by ext <;> simp⟩
    · refine ⟨q - p, ?_⟩
      intro x hx
      simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx
      rcases hx with rfl | rfl | rfl
      · exact ⟨0, by simp⟩
      · exact ⟨1, by ext <;> simp⟩
      · by_cases h1 : q.1 - p.1 = 0
        · have h2 : q.2 - p.2 ≠ 0 := by
            intro h2; apply hqp; ext
            · exact sub_eq_zero.mp h1
            · exact sub_eq_zero.mp h2
          refine ⟨(x.2 - p.2) / (q.2 - p.2), ?_⟩
          ext
          · simp only [Prod.fst_add, Prod.smul_fst, Prod.fst_sub, smul_eq_mul, vadd_eq_add]
            rw [h1, zero_mul] at h
            have : x.1 - p.1 = 0 := by
              rcases mul_eq_zero.mp h.symm with h' | h'
              · exact absurd h' h2
              · exact h'
            rw [h1]; linear_combination this
          · simp only [Prod.snd_add, Prod.smul_snd, Prod.snd_sub, smul_eq_mul, vadd_eq_add]
            field_simp
            ring
        · refine ⟨(x.1 - p.1) / (q.1 - p.1), ?_⟩
          ext
          · simp only [Prod.fst_add, Prod.smul_fst, Prod.fst_sub, smul_eq_mul, vadd_eq_add]
            field_simp
            ring
          · simp only [Prod.snd_add, Prod.smul_snd, Prod.snd_sub, smul_eq_mul, vadd_eq_add]
            field_simp
            linear_combination h
  · rintro ⟨v, hv⟩
    obtain ⟨a, ha⟩ := hv q (by simp)
    obtain ⟨b, hb⟩ := hv r (by simp)
    rw [ha, hb]
    simp only [vadd_eq_add, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
    ring

end Field

/-- Cast a point of `ℤ²` into `k × k`. -/
def castPt (k : Type*) [Field k] (p : ℤ × ℤ) : k × k := ((p.1 : k), (p.2 : k))

/-- **The agreed definition is the right one.** For every field `k` of characteristic zero
(e.g. `ℚ` or `ℝ`), `Collinear3 p q r` holds iff the three points, viewed in the plane `k × k`, are
collinear in the sense of Mathlib. -/
theorem collinear3_iff_collinear (k : Type*) [Field k] [CharZero k] (p q r : ℤ × ℤ) :
    Collinear3 p q r ↔
      Collinear k ({castPt k p, castPt k q, castPt k r} : Set (k × k)) := by
  rw [← cross_eq_zero_iff_collinear]
  simp only [Collinear3, castPt]
  constructor
  · intro h; exact_mod_cast congrArg (Int.cast : ℤ → k) h
  · intro h; exact_mod_cast h

theorem collinear3_iff_collinear_real (p q r : ℤ × ℤ) :
    Collinear3 p q r ↔ Collinear ℝ ({castPt ℝ p, castPt ℝ q, castPt ℝ r} : Set (ℝ × ℝ)) :=
  collinear3_iff_collinear ℝ p q r

/-! ### The grid, the property, the target -/

/-- A grid point of `{0,…,n-1}²` viewed in `ℤ²`. -/
def toZ {n : ℕ} (p : Fin n × Fin n) : ℤ × ℤ := (((p.1 : ℕ) : ℤ), ((p.2 : ℕ) : ℤ))

/-- No three distinct points of `S` are collinear (any slope). -/
def NoThreeInLine {n : ℕ} (S : Finset (Fin n × Fin n)) : Prop :=
  ∀ p ∈ S, ∀ q ∈ S, ∀ r ∈ S, p ≠ q → p ≠ r → q ≠ r → ¬ Collinear3 (toZ p) (toZ q) (toZ r)

/-- **The target** (open): for all large `n`, every no-three-in-line set in the `n × n` grid has
fewer than `2n` points. -/
def Target : Prop :=
  ∃ N : ℕ, ∀ n ≥ N, ∀ S : Finset (Fin n × Fin n), NoThreeInLine S → S.card < 2 * n

/-- The points of `S` in row `y` (second coordinate `y`). -/
def row {n : ℕ} (S : Finset (Fin n × Fin n)) (y : Fin n) : Finset (Fin n × Fin n) :=
  S.filter (fun p => p.2 = y)

/-- The points of `S` in column `x` (first coordinate `x`). -/
def col {n : ℕ} (S : Finset (Fin n × Fin n)) (x : Fin n) : Finset (Fin n × Fin n) :=
  S.filter (fun p => p.1 = x)

lemma row_card_le_two {n : ℕ} (S : Finset (Fin n × Fin n)) (h : NoThreeInLine S) (y : Fin n) :
    (row S y).card ≤ 2 := by
  by_contra hc
  rw [not_le] at hc
  obtain ⟨p, hp, q, hq, r, hr, hpq, hpr, hqr⟩ := Finset.two_lt_card.mp hc
  simp only [row, Finset.mem_filter] at hp hq hr
  apply h p hp.1 q hq.1 r hr.1 hpq hpr hqr
  simp [Collinear3, toZ, hp.2, hq.2, hr.2]

lemma col_card_le_two {n : ℕ} (S : Finset (Fin n × Fin n)) (h : NoThreeInLine S) (x : Fin n) :
    (col S x).card ≤ 2 := by
  by_contra hc
  rw [not_le] at hc
  obtain ⟨p, hp, q, hq, r, hr, hpq, hpr, hqr⟩ := Finset.two_lt_card.mp hc
  simp only [col, Finset.mem_filter] at hp hq hr
  apply h p hp.1 q hq.1 r hr.1 hpq hpr hqr
  simp [Collinear3, toZ, hp.2, hq.2, hr.2]

lemma card_eq_sum_rows {n : ℕ} (S : Finset (Fin n × Fin n)) :
    S.card = ∑ y : Fin n, (row S y).card := by
  simpa [row] using Finset.card_eq_sum_card_fiberwise (f := fun p : Fin n × Fin n => p.2)
    (t := Finset.univ) (fun p _ => Finset.mem_univ _)

lemma card_eq_sum_cols {n : ℕ} (S : Finset (Fin n × Fin n)) :
    S.card = ∑ x : Fin n, (col S x).card := by
  simpa [col] using Finset.card_eq_sum_card_fiberwise (f := fun p : Fin n × Fin n => p.1)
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
  exact (Finset.sum_eq_sum_iff_of_le (fun y _ => row_card_le_two S h y)).mp hsum y
    (Finset.mem_univ _)

/-- Rigidity: a `2n`-configuration has exactly two points in every column. -/
theorem col_card_eq_two {n : ℕ} (S : Finset (Fin n × Fin n)) (h : NoThreeInLine S)
    (hc : S.card = 2 * n) (x : Fin n) : (col S x).card = 2 := by
  have hsum : ∑ x : Fin n, (col S x).card = ∑ _x : Fin n, 2 := by
    rw [← card_eq_sum_cols, hc]; simp [mul_comm]
  exact (Finset.sum_eq_sum_iff_of_le (fun x _ => col_card_le_two S h x)).mp hsum x
    (Finset.mem_univ _)

end Ouroboros.NoThree
