import Mathlib

/-!
ARCHITECT T009 (session 20261211-three-body-ii): SKELETON for `lean/Ouroboros/ThreeBody/Newton.lean` and
`Clock.lean`.  The definitions and the STATEMENTS are what this file is for; the two main statements carry
`sorry` on purpose (they are the breakout targets).  The two triangle inequalities at the end are proven.

Conventions: the plane is `ℂ`; a state is `q v : Fin 3 → ℂ`; `G = 1`.  Nothing assumes the centre of mass at
the origin: the hypotheses are total momentum `0` and angular momentum `0`, and the moment of inertia is
written through the mutual distances.
-/

open Real Set

namespace Ouroboros.ThreeBody.Newton

/-- `u ∧ v = Im (conj u * v)`, the signed area of the parallelogram on `u, v`. -/
def wedge (u v : ℂ) : ℝ := ((starRingEnd ℂ) u * v).im

/-- Newtonian acceleration of body `i` (`G = 1`). -/
noncomputable def accel (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) (i : Fin 3) : ℂ :=
  ∑ j ∈ Finset.univ.erase i, ((m j / ‖q j - q i‖ ^ 3 : ℝ) : ℂ) * (q j - q i)

/-- `q, v` solve Newton's equations at every time of `J`, with no collision there. -/
structure IsNewton (m : Fin 3 → ℝ) (q v : ℝ → Fin 3 → ℂ) (J : Set ℝ) : Prop where
  dq : ∀ t ∈ J, ∀ i, HasDerivAt (fun s => q s i) (v t i) t
  dv : ∀ t ∈ J, ∀ i, HasDerivAt (fun s => v s i) (accel m (q t) i) t
  noColl : ∀ t ∈ J, ∀ i j, i ≠ j → q t i ≠ q t j

noncomputable def kinetic (m : Fin 3 → ℝ) (v : Fin 3 → ℂ) : ℝ := ∑ i, m i * ‖v i‖ ^ 2 / 2

/-- `U = Σ_{i<j} m_i m_j / r_ij > 0`. -/
noncomputable def potential (m : Fin 3 → ℝ) (q : Fin 3 → ℂ) : ℝ :=
  m 0 * m 1 / ‖q 0 - q 1‖ + m 0 * m 2 / ‖q 0 - q 2‖ + m 1 * m 2 / ‖q 1 - q 2‖

noncomputable def energy (m : Fin 3 → ℝ) (q v : Fin 3 → ℂ) : ℝ := kinetic m v - potential m q

noncomputable def linMom (m : Fin 3 → ℝ) (v : Fin 3 → ℂ) : ℂ := ∑ i, (m i : ℂ) * v i

def angMom (m : Fin 3 → ℝ) (q v : Fin 3 → ℂ) : ℝ := ∑ i, m i * wedge (q i) (v i)

/-- Twice the signed area of the triangle; `area q = 0` iff the three bodies are collinear (a syzygy). -/
def area (q : Fin 3 → ℂ) : ℝ := wedge (q 1 - q 0) (q 2 - q 0)

/-- **Syzygy clock, equal unit masses, potential form** (SKEPTIC T007 (S4), SCHOLAR T006 Theorem B).
If `U ≥ h > 0` on a closed window of length `π/ω` with `9 ω² ≤ h³`, and the solution has zero momentum and zero
angular momentum there, then the bodies are collinear at some time of the window. -/
theorem syzygy_clock_potential {q v : ℝ → Fin 3 → ℂ} {a ω h : ℝ} (hω : 0 < ω) (hh : 0 < h)
    (hωh : 9 * ω ^ 2 ≤ h ^ 3)
    (hN : IsNewton (fun _ => 1) q v (Icc a (a + π / ω)))
    (hP : ∀ t ∈ Icc a (a + π / ω), linMom (fun _ => 1) (v t) = 0)
    (hL : ∀ t ∈ Icc a (a + π / ω), angMom (fun _ => 1) (q t) (v t) = 0)
    (hU : ∀ t ∈ Icc a (a + π / ω), h ≤ potential (fun _ => 1) (q t)) :
    ∃ t ∈ Icc a (a + π / ω), area (q t) = 0 := by
  sorry

/-- **Syzygy clock, energy form**: every closed window of length `3π |E|^{-3/2}` (written `π/ω`, `9 ω² = |E|³`)
of a collision-free solution with `E < 0`, `P = 0`, `L = 0` contains a syzygy.  Immediate from the potential
form, because `U = K + |E| ≥ |E|`. -/
theorem syzygy_clock_energy {q v : ℝ → Fin 3 → ℂ} {a ω E : ℝ} (hω : 0 < ω) (hE : E < 0)
    (hωE : 9 * ω ^ 2 = (-E) ^ 3)
    (hN : IsNewton (fun _ => 1) q v (Icc a (a + π / ω)))
    (hP : ∀ t ∈ Icc a (a + π / ω), linMom (fun _ => 1) (v t) = 0)
    (hL : ∀ t ∈ Icc a (a + π / ω), angMom (fun _ => 1) (q t) (v t) = 0)
    (hEn : ∀ t ∈ Icc a (a + π / ω), energy (fun _ => 1) (q t) (v t) = E) :
    ∃ t ∈ Icc a (a + π / ω), area (q t) = 0 := by
  refine syzygy_clock_potential hω (neg_pos.mpr hE) hωE.le hN hP hL (fun t ht => ?_)
  have h1 := hEn t ht
  have hK : 0 ≤ kinetic (fun _ => 1) (v t) := by
    unfold kinetic
    exact Finset.sum_nonneg (fun i _ => by positivity)
  unfold energy at h1
  linarith

/-! ### The two triangle inequalities of (S3), in the variables `x = 1/r` -/

/-- Power mean: `Σ r⁻³ ≥ (Σ r⁻¹)³ / 9`. -/
theorem power_mean_cubes {x y z : ℝ} (hx : 0 < x) (hy : 0 < y) (hz : 0 < z) :
    (x + y + z) ^ 3 ≤ 9 * (x ^ 3 + y ^ 3 + z ^ 3) := by
  nlinarith [mul_nonneg (add_pos hx hy).le (sq_nonneg (x - y)),
    mul_nonneg (add_pos hy hz).le (sq_nonneg (y - z)),
    mul_nonneg (add_pos hx hz).le (sq_nonneg (x - z)),
    mul_pos hx hy, mul_pos hy hz, mul_pos hx hz, mul_pos (mul_pos hx hy) hz,
    mul_nonneg hx.le (sq_nonneg (y - z)), mul_nonneg hy.le (sq_nonneg (x - z)),
    mul_nonneg hz.le (sq_nonneg (x - y))]

/-- Chebyshev's sum inequality for `r²` and `r⁻³`: `(Σ r²)(Σ r⁻³) ≥ 3 Σ r⁻¹`. -/
theorem chebyshev_sq_invcube {a b c : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    3 * (1 / a + 1 / b + 1 / c) ≤ (a ^ 2 + b ^ 2 + c ^ 2) * (1 / a ^ 3 + 1 / b ^ 3 + 1 / c ^ 3) := by
  have key : ∀ {s t : ℝ}, 0 < s → 0 < t → 1 / s + 1 / t ≤ s ^ 2 / t ^ 3 + t ^ 2 / s ^ 3 := by
    intro s t hs ht
    rw [← sub_nonneg]
    have : s ^ 2 / t ^ 3 + t ^ 2 / s ^ 3 - (1 / s + 1 / t)
        = (s - t) ^ 2 * (s + t) * (s ^ 2 + s * t + t ^ 2) / (s ^ 3 * t ^ 3) := by
      field_simp
      ring
    rw [this]
    positivity
  have h1 := key ha hb
  have h2 := key hb hc
  have h3 := key ha hc
  have e : (a ^ 2 + b ^ 2 + c ^ 2) * (1 / a ^ 3 + 1 / b ^ 3 + 1 / c ^ 3)
      = (1 / a + 1 / b + 1 / c) + (a ^ 2 / b ^ 3 + b ^ 2 / a ^ 3) + (b ^ 2 / c ^ 3 + c ^ 2 / b ^ 3)
        + (a ^ 2 / c ^ 3 + c ^ 2 / a ^ 3) := by
    field_simp
    ring
  rw [e]
  linarith

end Ouroboros.ThreeBody.Newton
