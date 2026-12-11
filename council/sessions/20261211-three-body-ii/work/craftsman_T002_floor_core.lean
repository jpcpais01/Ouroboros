import Mathlib

/-!
CRAFTSMAN T002 (idea round): the scalar core of the floor law.

Paper chain (for a T-periodic Newtonian solution with energy -E < 0, a pair with reduced mass κ = m₁m₂/(m₁+m₂)
and μ = m₁+m₂ whose relative vector takes two antiparallel directions):
  virial        : action = 3 E T
  Jacobi split  : action ≥ κ ∫ (|ṙ|²/2 + μ/|r|) dt
  Levi-Civita   : ∫ (|ṙ|²/2 + μ/|r|) dt = 2 ∫|z'|² ds + μ S,   T = ∫|z|² ds
  Wirtinger     : ∫|z'|² ds ≥ (π/S)² ∫|z|² ds
so  κ (2 π² T / S² + μ S) ≤ 3 E T  for some S > 0.  This file: that inequality forces
  (T E^{3/2})² ≥ π² κ³ μ² / 2 = π² (m₁m₂)³ / (2 (m₁+m₂)),   whatever S is.
-/

/-- AM–GM in the form used: `(a+2b)³ - 27ab² = (a-b)²(a+8b)`. -/
theorem amgm_cubic (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) : 27 * a * b ^ 2 ≤ (a + 2 * b) ^ 3 := by
  nlinarith [mul_nonneg (sq_nonneg (a - b)) (add_nonneg ha (mul_nonneg (by norm_num : (0:ℝ) ≤ 8) hb))]

/-- Scalar core of the floor law: `T*² = E³T² ≥ π² κ³ μ² / 2`, independent of the Levi-Civita time `S`. -/
theorem floor_core (T E S κ μ : ℝ) (hT : 0 < T) (hS : 0 < S) (hκ : 0 < κ) (hμ : 0 < μ) (hE : 0 < E)
    (h : κ * (2 * Real.pi ^ 2 * T / S ^ 2 + μ * S) ≤ 3 * E * T) :
    Real.pi ^ 2 * κ ^ 3 * μ ^ 2 / 2 ≤ E ^ 3 * T ^ 2 := by
  have hπ : 0 < Real.pi := Real.pi_pos
  set a := 2 * Real.pi ^ 2 * T / S ^ 2 with ha
  set b := μ * S / 2 with hb
  have ha0 : 0 ≤ a := by positivity
  have hb0 : 0 ≤ b := by positivity
  have hab : a * b ^ 2 = Real.pi ^ 2 * μ ^ 2 * T / 2 := by
    rw [ha, hb]; field_simp
  have h1 : κ * (a + 2 * b) ≤ 3 * E * T := by
    have : a + 2 * b = 2 * Real.pi ^ 2 * T / S ^ 2 + μ * S := by rw [ha, hb]; ring
    rw [this]; exact h
  have h2 : 0 ≤ κ * (a + 2 * b) := by positivity
  have h3 : (κ * (a + 2 * b)) ^ 3 ≤ (3 * E * T) ^ 3 := pow_le_pow_left₀ h2 h1 3
  have h4 : 27 * a * b ^ 2 ≤ (a + 2 * b) ^ 3 := amgm_cubic a b ha0 hb0
  have h5 : κ ^ 3 * (27 * a * b ^ 2) ≤ κ ^ 3 * (a + 2 * b) ^ 3 :=
    mul_le_mul_of_nonneg_left h4 (by positivity)
  have h6 : κ ^ 3 * (27 * (Real.pi ^ 2 * μ ^ 2 * T / 2)) ≤ 27 * E ^ 3 * T ^ 3 := by
    have : κ ^ 3 * (27 * a * b ^ 2) = κ ^ 3 * (27 * (Real.pi ^ 2 * μ ^ 2 * T / 2)) := by
      rw [← hab]; ring
    rw [← this]
    calc κ ^ 3 * (27 * a * b ^ 2) ≤ κ ^ 3 * (a + 2 * b) ^ 3 := h5
      _ = (κ * (a + 2 * b)) ^ 3 := by ring
      _ ≤ (3 * E * T) ^ 3 := h3
      _ = 27 * E ^ 3 * T ^ 3 := by ring
  -- divide by 27 T > 0
  have h7 : (Real.pi ^ 2 * κ ^ 3 * μ ^ 2 / 2) * (27 * T) ≤ (E ^ 3 * T ^ 2) * (27 * T) := by
    nlinarith [h6]
  exact le_of_mul_le_mul_right h7 (by positivity)

/-- Specialisation to a pair of masses: `κ = m₁m₂/(m₁+m₂)`, `μ = m₁+m₂` gives
`T*² ≥ π² (m₁m₂)³ / (2 (m₁+m₂))`; for unit masses `T*² ≥ π²/4`, i.e. `T* ≥ π/2`. -/
theorem floor_pair (T E S m₁ m₂ : ℝ) (hT : 0 < T) (hS : 0 < S) (h1 : 0 < m₁) (h2 : 0 < m₂) (hE : 0 < E)
    (h : m₁ * m₂ / (m₁ + m₂) * (2 * Real.pi ^ 2 * T / S ^ 2 + (m₁ + m₂) * S) ≤ 3 * E * T) :
    Real.pi ^ 2 * (m₁ * m₂) ^ 3 / (2 * (m₁ + m₂)) ≤ E ^ 3 * T ^ 2 := by
  have hs : 0 < m₁ + m₂ := by positivity
  have := floor_core T E S (m₁ * m₂ / (m₁ + m₂)) (m₁ + m₂) hT hS (by positivity) hs hE h
  have e : Real.pi ^ 2 * (m₁ * m₂ / (m₁ + m₂)) ^ 3 * (m₁ + m₂) ^ 2 / 2
      = Real.pi ^ 2 * (m₁ * m₂) ^ 3 / (2 * (m₁ + m₂)) := by
    field_simp
  rw [e] at this; exact this
