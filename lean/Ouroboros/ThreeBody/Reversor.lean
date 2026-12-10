import Mathlib

/-!
# Three-body problem, Tier I: reversibility (abstract flow) and the half-word form

Session 20261210-three-body, breakout B4. Collected from two verified work files:
`council/sessions/20261210-three-body/work/skeptic_T0xx_reversor.lean` (SKEPTIC, T003) and
`council/sessions/20261210-three-body/work/architect_Tidea_halfword.lean` (ARCHITECT, T006).

* `reversor_half_period` : for a flow `φ` with reversor `R` (`R ∘ φ t = φ (-t) ∘ R`), if `x` and `φ τ x`
  are both fixed by `R` then `φ (2τ) x = x` (absolute periodicity, no rotation to tune).
* `reversor_periodic_hits_fix` : conversely, if `R x = x` and `φ T x = x` then `φ (T/2) x` is `R`-fixed.
* `half_word`, `exp_eq` : a word fixed by `bar w = ρ(w⁻¹)` (ρ : a ↦ B, b ↦ A) of length `2n` is
  `u ++ bar u` with `u` its first half, and it has equal `a`- and `b`-exponent sums.

Not formalized: that the Šuvakov–Dmitrašinović/Li–Liao reversor acts on the free-group word exactly by
`bar` (this is the covering-space/convention step, checked on 695/695 catalogue words by the Architect).
-/

namespace Ouroboros.ThreeBody.Reversor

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

/-- Letters `a, A = a⁻¹, b, B = b⁻¹` (Šuvakov–Dmitrašinović convention, as in the Li–Liao catalogue). -/
inductive Ltr | a | A | b | B
  deriving DecidableEq, Repr

namespace Ltr
def inv : Ltr → Ltr
  | a => A | A => a | b => B | B => b
def rho : Ltr → Ltr
  | a => B | B => a | b => A | A => b
/-- exponent of `a` carried by one letter -/
def ea : Ltr → ℤ
  | a => 1 | A => -1 | _ => 0
/-- exponent of `b` carried by one letter -/
def eb : Ltr → ℤ
  | b => 1 | B => -1 | _ => 0
end Ltr

open Ltr

/-- `bar w = ρ(w⁻¹)`: read the loop backwards and apply the rotation σ₁₂. -/
def bar (w : List Ltr) : List Ltr := (w.reverse.map inv).map rho

lemma bar_append (u v : List Ltr) : bar (u ++ v) = bar v ++ bar u := by
  simp [bar, List.reverse_append, List.map_append]

lemma length_bar (u : List Ltr) : (bar u).length = u.length := by simp [bar]

/-- Half-word theorem: a `bar`-symmetric word of length `2n` is `u ++ bar u`, `u` = first half. -/
theorem half_word (w : List Ltr) (n : ℕ) (hn : w.length = 2 * n) (h : bar w = w) :
    w = w.take n ++ bar (w.take n) := by
  set u := w.take n with hu
  set v := w.drop n with hv
  have hw : u ++ v = w := List.take_append_drop n w
  have hlt : u.length = n := by rw [hu, List.length_take]; omega
  have hld : v.length = n := by rw [hv, List.length_drop]; omega
  have key : bar v ++ bar u = u ++ v := by rw [← bar_append, hw]; exact h
  have hl : (bar v).length = u.length := by rw [length_bar, hld, hlt]
  obtain ⟨_, h2⟩ := List.append_inj key hl
  rw [← hw, h2]

/-- Selection rule on homology: a `bar`-symmetric word has equal a- and b-exponent sums. -/
theorem exp_eq (w : List Ltr) (h : bar w = w) :
    (w.map ea).sum = (w.map eb).sum := by
  have hfun : ∀ x : Ltr, ea (rho (inv x)) = eb x := by intro x; cases x <;> rfl
  have : ((bar w).map ea).sum = (w.map eb).sum := by
    simp only [bar, List.map_map, List.map_reverse, List.sum_reverse]
    congr 1
    apply List.map_congr_left
    intro x _; exact hfun x
  rw [h] at this; exact this

end Ouroboros.ThreeBody.Reversor
