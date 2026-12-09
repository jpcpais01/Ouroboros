import Mathlib

/-! SKEPTIC T016: the steps of SCHOLAR's Theorem S (T014), formalized.
  step1 : pigeonhole + periodicity (any alphabet).
  step2 : c_W ≤ 2^(P-m)(3^m-2^m) from k_l ≤ P-m+l (stated as c + 2^P ≤ 2^(P-m) 3^m).
  step3 : real orbit bound |y_j| ≤ (3/2)^j (|y_0|+1) - 1 for any sequence with 2y_{j+1} ∈ {y_j, 3y_j+1}.
  step4 : the exponent bookkeeping: n > (log₂3-1)(i+P) + log₂(b(X+2)) ⇒ b·3^P·(3/2)^i·(X+2) < 2^(n+P). -/

/-- Step 1. If the length-n factors starting at positions 0..p all lie in a set of ≤ p words, two of them
coincide at positions i < i' ≤ p, and then v has period i'-i on [i, i'+n). -/
theorem step1 {α : Type*} [DecidableEq α] (v : ℕ → α) (n p : ℕ) (S : Finset (Fin n → α))
    (hS : S.card ≤ p) (hmem : ∀ k ≤ p, (fun t : Fin n => v (k + t)) ∈ S) :
    ∃ i i', i < i' ∧ i' ≤ p ∧ ∀ k, i ≤ k → k < i + n → v k = v (k + (i' - i)) := by
  have hmaps : ∀ k ∈ Finset.range (p+1), (fun t : Fin n => v (k + t)) ∈ S :=
    fun k hk => hmem k (Nat.lt_succ_iff.mp (Finset.mem_range.mp hk))
  have hcard : S.card < (Finset.range (p+1)).card := by simp; omega
  obtain ⟨a, ha, b, hb, hab, heq⟩ := Finset.exists_ne_map_eq_of_card_lt_of_maps_to hcard hmaps
  simp only [Finset.mem_range] at ha hb
  rcases lt_or_gt_of_ne hab with h | h
  · refine ⟨a, b, h, by omega, fun k hk1 hk2 => ?_⟩
    have := congrFun heq ⟨k - a, by omega⟩
    simp only at this
    rw [show a + (k - a) = k by omega, show b + (k - a) = k + (b - a) by omega] at this
    exact this
  · refine ⟨b, a, h, by omega, fun k hk1 hk2 => ?_⟩
    have := congrFun heq ⟨k - b, by omega⟩
    simp only at this
    rw [show b + (k - b) = k by omega, show a + (k - b) = k + (a - b) by omega] at this
    exact this.symm

/-- geometric identity Σ_{l<m} 3^(m-1-l) 2^l + 2^m = 3^m. -/
theorem geo32 (m : ℕ) : (∑ l ∈ Finset.range m, 3^(m-1-l) * 2^l) + 2^m = 3^m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.sum_range_succ]
    have h1 : ∑ l ∈ Finset.range m, 3^(m+1-1-l) * 2^l = 3 * ∑ l ∈ Finset.range m, 3^(m-1-l) * 2^l := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro l hl
      have hl' := Finset.mem_range.mp hl
      rw [show m+1-1-l = (m-1-l)+1 by omega, pow_succ]; ring
    rw [h1, show m+1-1-m = 0 by omega, pow_succ, pow_succ, ← ih]; ring

/-- Step 2: c_W ≤ 2^(P-m)(3^m-2^m) whenever the one-positions satisfy k_l ≤ P-m+l. -/
theorem step2 (P m : ℕ) (hmP : m ≤ P) (k : ℕ → ℕ) (hk : ∀ l < m, k l ≤ P - m + l) :
    (∑ l ∈ Finset.range m, 3^(m-1-l) * 2^(k l)) + 2^P ≤ 2^(P-m) * 3^m := by
  have hterm : ∀ l ∈ Finset.range m, 3^(m-1-l) * 2^(k l) ≤ 2^(P-m) * (3^(m-1-l) * 2^l) := by
    intro l hl
    have hl' := Finset.mem_range.mp hl
    have : 2^(k l) ≤ 2^(P-m+l) := Nat.pow_le_pow_right (by norm_num) (hk l hl')
    rw [pow_add] at this
    calc 3^(m-1-l) * 2^(k l) ≤ 3^(m-1-l) * (2^(P-m) * 2^l) := Nat.mul_le_mul_left _ this
      _ = 2^(P-m) * (3^(m-1-l) * 2^l) := by ring
  have hs := Finset.sum_le_sum hterm
  rw [← Finset.mul_sum] at hs
  have hP : 2^P = 2^(P-m) * 2^m := by rw [← pow_add]; congr 1; omega
  calc (∑ l ∈ Finset.range m, 3^(m-1-l) * 2^(k l)) + 2^P
      ≤ 2^(P-m) * (∑ l ∈ Finset.range m, 3^(m-1-l) * 2^l) + 2^(P-m) * 2^m := by rw [hP]; omega
    _ = 2^(P-m) * 3^m := by rw [← mul_add, geo32]

/-- Step 3: real orbit bound, by induction (no affine identity needed). -/
theorem step3 (y : ℕ → ℝ) (hy : ∀ j, 2 * y (j+1) = y j ∨ 2 * y (j+1) = 3 * y j + 1) (j : ℕ) :
    |y j| ≤ (3/2:ℝ)^j * (|y 0| + 1) - 1 := by
  induction j with
  | zero => simp
  | succ j ih =>
    have hpos : (0:ℝ) ≤ (3/2:ℝ)^j * (|y 0| + 1) - 1 := le_trans (abs_nonneg _) ih
    have key : |y (j+1)| ≤ (3 * |y j| + 1) / 2 := by
      rcases hy j with h | h
      · have : y (j+1) = y j / 2 := by linarith
        rw [this, abs_div]; norm_num; linarith [abs_nonneg (y j)]
      · have : y (j+1) = (3 * y j + 1) / 2 := by linarith
        rw [this, abs_div]; norm_num
        have := abs_add_le (3 * y j) 1
        rw [abs_mul] at this; norm_num at this; linarith
    rw [pow_succ]; nlinarith

/-- Step 4: the exponent bookkeeping of Theorem S. -/
theorem step4 (b X : ℝ) (hb : 1 ≤ b) (hX : 0 ≤ X) (i P n : ℕ)
    (h : (n:ℝ) > (Real.logb 2 3 - 1) * ((i:ℝ) + P) + Real.logb 2 (b * (X + 2))) :
    b * 3^P * (3/2:ℝ)^i * (X + 2) < 2^(n+P) := by
  have hB : 0 < b * (X + 2) := by positivity
  have e3 : (3:ℝ) = 2 ^ (Real.logb 2 3) := (Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)).symm
  have eB : b * (X + 2) = 2 ^ (Real.logb 2 (b * (X + 2))) := (Real.rpow_logb (by norm_num) (by norm_num) hB).symm
  have lhs : b * 3^P * (3/2:ℝ)^i * (X + 2)
      = (2:ℝ) ^ (Real.logb 2 (b * (X + 2)) + Real.logb 2 3 * ((i:ℝ) + P) - i) := by
    rw [Real.rpow_sub (by norm_num), Real.rpow_add (by norm_num), ← eB, Real.rpow_mul (by norm_num), ← e3,
      Real.rpow_natCast, Real.rpow_add_natCast (by norm_num : (3:ℝ) ≠ 0)]
    · rw [div_pow]; field_simp; rw [Real.rpow_natCast]
  rw [lhs, show (2:ℝ)^(n+P) = (2:ℝ)^(((n+P : ℕ)):ℝ) by rw [Real.rpow_natCast]]
  apply Real.rpow_lt_rpow_of_exponent_lt (by norm_num)
  push_cast; linarith
