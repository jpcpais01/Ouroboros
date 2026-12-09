import Mathlib

/-! SKEPTIC T013: formal checks of the small steps of HERETIC's LINE A proof (work/heretic_lineA_proof.md). -/

/-- Lemma 3 core: an integer divisible by 2^L with |N| < 2^L is zero. -/
theorem lemma3_core (N : ℤ) (L : ℕ) (hd : (2:ℤ)^L ∣ N) (hlt : |N| < 2^L) : N = 0 := by
  obtain ⟨c, rfl⟩ := hd
  have hp : (0:ℤ) < 2^L := by positivity
  rcases lt_trichotomy c 0 with h | h | h
  · exfalso
    have : |(2:ℤ)^L * c| = 2^L * |c| := by rw [abs_mul, abs_of_pos hp]
    have hc : (1:ℤ) ≤ |c| := by rw [abs_of_neg h]; omega
    nlinarith
  · simp [h]
  · exfalso
    have : |(2:ℤ)^L * c| = 2^L * |c| := by rw [abs_mul, abs_of_pos hp]
    have hc : (1:ℤ) ≤ |c| := by rw [abs_of_pos h]; omega
    nlinarith

/-- Lemma 4(a), floor case: number of ones in a window of a lower mechanical word. -/
theorem lemma4a_floor (y t : ℝ) : ((⌊y + t⌋ - ⌊y⌋ : ℤ) : ℝ) < t + 1 := by
  have h1 := Int.floor_le (y + t)
  have h2 := Int.lt_floor_add_one y
  push_cast; linarith

/-- Lemma 4(a), ceiling case. -/
theorem lemma4a_ceil (y t : ℝ) : ((⌈y + t⌉ - ⌈y⌉ : ℤ) : ℝ) < t + 1 := by
  have h1 := Int.ceil_lt_add_one (y + t)
  have h2 := Int.le_ceil y
  push_cast; linarith

/-- Lemma 8(a), floor case: u_{k+q} - u_k = e_{k+1} - e_k, where z_{k+q} = z_k + p + δ. -/
theorem lemma8a_floor (z α δ : ℝ) (p : ℤ) :
    ((⌊z + α + p + δ⌋ - ⌊z + p + δ⌋) - (⌊z + α⌋ - ⌊z⌋) : ℤ)
      = (⌊z + α + δ⌋ - ⌊z + α⌋) - (⌊z + δ⌋ - ⌊z⌋) := by
  have e1 : z + α + (p:ℝ) + δ = (z + α + δ) + p := by ring
  have e2 : z + (p:ℝ) + δ = (z + δ) + p := by ring
  rw [e1, e2, Int.floor_add_intCast, Int.floor_add_intCast]; ring

theorem lemma8a_ceil (z α δ : ℝ) (p : ℤ) :
    ((⌈z + α + p + δ⌉ - ⌈z + p + δ⌉) - (⌈z + α⌉ - ⌈z⌉) : ℤ)
      = (⌈z + α + δ⌉ - ⌈z + α⌉) - (⌈z + δ⌉ - ⌈z⌉) := by
  have e1 : z + α + (p:ℝ) + δ = (z + α + δ) + p := by ring
  have e2 : z + (p:ℝ) + δ = (z + δ) + p := by ring
  rw [e1, e2, Int.ceil_add_intCast, Int.ceil_add_intCast]; ring

/-- Lemma 8(b) core: two points of a half-open interval of length d are at distance < d. -/
theorem lemma8b_core (c d x y : ℝ) (hx : c ≤ x ∧ x < c + d) (hy : c ≤ y ∧ y < c + d) :
    |x - y| < d := by
  rw [abs_lt]; constructor <;> linarith [hx.1, hx.2, hy.1, hy.2]

/-- Proposition B, Case 1 (j = 0, window A): h ≥ Q/κ, L ≥ Q/κ - 1 + q. -/
theorem propB_case1 (κ Q q L Λ : ℝ) (hk1 : 1 ≤ κ) (hq : q < Q)
    (hstar : (1/κ - κ + 1) * Q - 3 ≥ Λ) (hL : L ≥ Q/κ - 1 + q) :
    L ≥ κ * q + (κ - 1) * 0 + Λ := by
  have : (κ - 1) * q ≤ (κ - 1) * Q := by nlinarith
  have hQk : Q / κ = (1/κ) * Q := by ring
  nlinarith

/-- Proposition B, Case 2 (window B): j = h+1 with h < Q/κ, L = Q + q - 2, κ < 2. -/
theorem propB_case2 (κ Q q h Λ : ℝ) (hk1 : 1 ≤ κ) (hk2 : κ < 2) (hq : q < Q)
    (hstar : (1/κ - κ + 1) * Q - 3 ≥ Λ) (hh : h < Q/κ) :
    Q + q - 2 ≥ κ * q + (κ - 1) * (h + 1) + Λ := by
  have hk0 : 0 < κ := by linarith
  have h1 : (κ - 1) * h ≤ (κ - 1) * (Q/κ) := by nlinarith
  have h2 : (κ - 1) * (Q/κ) = Q - Q/κ := by field_simp
  have h3 : (κ - 1) * q ≤ (κ - 1) * Q := by nlinarith
  have hQk : Q / κ = (1/κ) * Q := by ring
  nlinarith

/-- The constant: c_κ > 0 for 1 ≤ κ ≤ 1.6 (and log₂ 3 < 1.6 < φ). -/
theorem ckappa_pos (κ : ℝ) (hk1 : 1 ≤ κ) (hk2 : κ ≤ 1.6) : 0 < 1/κ - κ + 1 := by
  have hk0 : 0 < κ := by linarith
  rw [show 1/κ - κ + 1 = (1 - κ^2 + κ)/κ by field_simp]
  apply div_pos _ hk0; nlinarith

theorem log2_three_lt : Real.logb 2 3 < 1.6 := by
  rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
  -- 3 < 2^(8/5)  <=  3^5 = 243 < 256 = 2^8
  have h2 : ((2:ℝ)^(1.6:ℝ))^(5:ℕ) = 256 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]; norm_num
  by_contra hc
  have hc' : (2:ℝ)^(1.6:ℝ) ≤ 3 := le_of_not_gt hc
  have : ((2:ℝ)^(1.6:ℝ))^(5:ℕ) ≤ (3:ℝ)^(5:ℕ) := pow_le_pow_left₀ (by positivity) hc' 5
  rw [h2] at this; norm_num at this
