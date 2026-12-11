import Mathlib

open Finset

/-!
Crossing form, the cost-free backbone (ARCHITECT T009).
`E` = edges of the support, `C` = the charged cuts (a family of tight sets), `δ S e` = "edge e crosses cut S",
`y S ≥ 0` = dual weight of S, and the cost of every edge is `c e = ∑_{S : δ S e} y S`
(complementary slackness; taken as a hypothesis).  A tour is an edge-multiplicity vector `F : E → ℕ`.
-/

/-- Crossing identity: `c(F) = ∑_S y_S · |F ∩ δ(S)|`. -/
theorem crossing_identity {E C : Type*} [Fintype E] [Fintype C]
    (δ : C → E → Prop) [∀ S e, Decidable (δ S e)]
    (y : C → ℝ) (c : E → ℝ)
    (hc : ∀ e, c e = ∑ S, if δ S e then y S else 0)
    (F : E → ℕ) :
    ∑ e, (F e : ℝ) * c e = ∑ S, y S * ∑ e, (if δ S e then (F e : ℝ) else 0) := by
  simp_rw [hc, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun S _ => Finset.sum_congr rfl fun e _ => ?_
  split_ifs <;> ring

/-- Crossing form, sufficient direction: if a distribution `p` on tours `F ω` crosses every charged cut at most
`2ρ` times in expectation, its expected cost is at most `ρ · (2 ∑_S y_S)` (= ρ · LP value). -/
theorem crossing_bound {E C Ω : Type*} [Fintype E] [Fintype C] [Fintype Ω]
    (δ : C → E → Prop) [∀ S e, Decidable (δ S e)]
    (y : C → ℝ) (c : E → ℝ)
    (hc : ∀ e, c e = ∑ S, if δ S e then y S else 0)
    (hy : ∀ S, 0 ≤ y S)
    (p : Ω → ℝ) (F : Ω → E → ℕ) (ρ : ℝ)
    (hcross : ∀ S, ∑ ω, p ω * ∑ e, (if δ S e then (F ω e : ℝ) else 0) ≤ 2 * ρ) :
    ∑ ω, p ω * ∑ e, (F ω e : ℝ) * c e ≤ ρ * (2 * ∑ S, y S) := by
  have h1 : ∑ ω, p ω * ∑ e, (F ω e : ℝ) * c e
      = ∑ S, y S * ∑ ω, p ω * ∑ e, (if δ S e then (F ω e : ℝ) else 0) := by
    have h2 : ∀ ω, p ω * ∑ e, (F ω e : ℝ) * c e
        = ∑ S, y S * (p ω * ∑ e, (if δ S e then (F ω e : ℝ) else 0)) := by
      intro ω
      rw [crossing_identity δ y c hc, Finset.mul_sum]
      exact Finset.sum_congr rfl fun S _ => by ring
    rw [Finset.sum_congr rfl fun ω _ => h2 ω, Finset.sum_comm]
    exact Finset.sum_congr rfl fun S _ => (Finset.mul_sum _ _ _).symm
  rw [h1]
  calc ∑ S, y S * ∑ ω, p ω * ∑ e, (if δ S e then (F ω e : ℝ) else 0)
      ≤ ∑ S, y S * (2 * ρ) := Finset.sum_le_sum fun S _ => mul_le_mul_of_nonneg_left (hcross S) (hy S)
    _ = ρ * (2 * ∑ S, y S) := by rw [← Finset.sum_mul]; ring

/-- There exists a tour of cost at most `ρ · LP` (averaging), given a genuine probability distribution. -/
theorem crossing_exists {E C Ω : Type*} [Fintype E] [Fintype C] [Fintype Ω] [Nonempty Ω]
    (δ : C → E → Prop) [∀ S e, Decidable (δ S e)]
    (y : C → ℝ) (c : E → ℝ)
    (hc : ∀ e, c e = ∑ S, if δ S e then y S else 0)
    (hy : ∀ S, 0 ≤ y S)
    (p : Ω → ℝ) (hp : ∀ ω, 0 ≤ p ω) (hp1 : ∑ ω, p ω = 1) (F : Ω → E → ℕ) (ρ : ℝ)
    (hcross : ∀ S, ∑ ω, p ω * ∑ e, (if δ S e then (F ω e : ℝ) else 0) ≤ 2 * ρ) :
    ∃ ω, ∑ e, (F ω e : ℝ) * c e ≤ ρ * (2 * ∑ S, y S) := by
  by_contra h
  push Not at h
  have hb := crossing_bound δ y c hc hy p F ρ hcross
  have hlt : ∑ ω, p ω * (ρ * (2 * ∑ S, y S)) < ∑ ω, p ω * ∑ e, (F ω e : ℝ) * c e := by
    obtain ⟨ω0, -, hω0⟩ : ∃ ω ∈ (Finset.univ : Finset Ω), p ω ≠ 0 := by
      by_contra hne
      push Not at hne
      have : ∑ ω, p ω = 0 := Finset.sum_eq_zero fun ω hω => hne ω hω
      linarith
    apply Finset.sum_lt_sum
    · intro ω _
      exact mul_le_mul_of_nonneg_left (h ω).le (hp ω)
    · exact ⟨ω0, Finset.mem_univ _, mul_lt_mul_of_pos_left (h ω0) (lt_of_le_of_ne (hp ω0) (Ne.symm hω0))⟩
  rw [← Finset.sum_mul, hp1, one_mul] at hlt
  linarith
