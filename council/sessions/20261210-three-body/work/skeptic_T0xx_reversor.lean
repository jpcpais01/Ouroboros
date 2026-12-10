import Mathlib

/-! SKEPTIC, opening idea round. Abstract reversibility lemma behind the catalogs' absolute periodicity.
A flow `φ` (additive action of ℝ on X) with a reversor `R` (R ∘ φ t = φ (-t) ∘ R).
If x ∈ Fix R and φ τ x ∈ Fix R, then φ (2τ) x = x: the orbit is periodic with period 2τ, with NO rotation
to tune. Conversely, if x ∈ Fix R and φ T x = x then φ (T/2) x ∈ Fix R. -/

theorem reversor_half_period {X : Type*} (φ : ℝ → X → X)
    (hadd : ∀ s t x, φ (s + t) x = φ s (φ t x)) (hzero : ∀ x, φ 0 x = x)
    (R : X → X) (hR : ∀ t x, R (φ t x) = φ (-t) (R x))
    (x : X) (τ : ℝ) (hx : R x = x) (hτ : R (φ τ x) = φ τ x) :
    φ (2 * τ) x = x := by
  have h1 : φ (2 * τ) x = φ τ (φ τ x) := by rw [← hadd]; ring_nf
  rw [h1, ← hτ, hR, hx, ← hadd]
  simp [hzero]

theorem reversor_periodic_hits_fix {X : Type*} (φ : ℝ → X → X)
    (hadd : ∀ s t x, φ (s + t) x = φ s (φ t x))
    (R : X → X) (hR : ∀ t x, R (φ t x) = φ (-t) (R x))
    (x : X) (T : ℝ) (hx : R x = x) (hT : φ T x = x) :
    R (φ (T / 2) x) = φ (T / 2) x := by
  rw [hR, hx]
  conv_lhs => rw [← hT, ← hadd]
  ring_nf
