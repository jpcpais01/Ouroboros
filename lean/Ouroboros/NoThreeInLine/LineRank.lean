import Mathlib

/-!
HERETIC T025: the slice-rank method has a built-in gap already on ONE line.

A "Lemma-H tensor on a line" is `τ : X → X → X → F` with nonzero diagonal and `τ = 0` on every triple with
exactly two equal entries (all triples of distinct points of a line are collinear, so they are unconstrained).
Lemma H would give `|S| ≤ slicerank τ`; the truth on a line is 2.  We prove `slicerank τ ≥ 3` whenever `X` has
three distinct points: `τ` is not a sum of two slices of any shapes (`not_two_slices`), and the bound 3 is attained
in characteristic ≠ 2 by `δ_ab + δ_bc + δ_ca - 1` (`lineTensor`, a sum of three slices).
-/
namespace Ouroboros.NoThree.LineRank

variable {F : Type*} [Field F] {X : Type*}

/-- Lemma-H conditions on a line. -/
structure LineH (τ : X → X → X → F) : Prop where
  diag : ∀ a, τ a a a ≠ 0
  aac : ∀ a c, a ≠ c → τ a a c = 0
  aba : ∀ a b, a ≠ b → τ a b a = 0
  abb : ∀ a b, a ≠ b → τ a b b = 0

/-- The conditions are invariant under permutations of the coordinates (three transpositions). -/
lemma LineH.swap12 {τ : X → X → X → F} (h : LineH τ) : LineH (fun a b c => τ b a c) :=
  ⟨fun a => h.diag a, fun a c hac => h.aac a c hac, fun a b hab => h.abb b a (Ne.symm hab),
    fun a b hab => h.aba b a (Ne.symm hab)⟩

lemma LineH.swap13 {τ : X → X → X → F} (h : LineH τ) : LineH (fun a b c => τ c b a) :=
  ⟨fun a => h.diag a, fun a c hac => h.abb c a (Ne.symm hac), fun a b hab => h.aba a b hab,
    fun a b hab => h.aac b a (Ne.symm hab)⟩

lemma LineH.swap23 {τ : X → X → X → F} (h : LineH τ) : LineH (fun a b c => τ a c b) :=
  ⟨fun a => h.diag a, fun a c hac => h.aba a c hac, fun a b hab => h.aac a b hab,
    fun a b hab => h.abb a b hab⟩

/-- Mixed shape: an x-slice plus a y-slice is impossible on three points. -/
theorem not_xy (τ : X → X → X → F) (h : LineH τ) {x y z : X} (hxy : x ≠ y) (hxz : x ≠ z) (hyz : y ≠ z)
    (f g : X → F) (G H : X → X → F) (hτ : ∀ a b c, τ a b c = f a * G b c + g b * H a c) : False := by
  -- step 1: no point a₁ ≠ a₀ has f a₁ ≠ 0 and g a₁ ≠ 0
  have step1 : ∀ a₀ a₁, a₀ ≠ a₁ → f a₁ = 0 ∨ g a₁ = 0 := by
    intro a₀ a₁ h01
    by_contra hc
    push Not at hc
    have E3 := h.abb a₁ a₀ (Ne.symm h01); rw [hτ] at E3
    have E1 := h.aac a₁ a₀ (Ne.symm h01); rw [hτ] at E1
    have E2 := h.aba a₀ a₁ h01; rw [hτ] at E2
    have D := h.diag a₀; rw [hτ] at D
    apply D
    have : f a₁ * g a₁ * (f a₀ * G a₀ a₀ + g a₀ * H a₀ a₀) = 0 := by
      linear_combination (f a₁ * g a₀) * E2 - (f a₀ * g a₀) * E1 + (f a₀ * g a₁) * E3
    rcases mul_eq_zero.mp this with h' | h'
    · exact absurd h' (mul_ne_zero hc.1 hc.2)
    · exact h'
  have every : ∀ a, (a = x ∨ a = y ∨ a = z) → f a = 0 ∨ g a = 0 := by
    intro a ha
    rcases ha with rfl | rfl | rfl
    · exact step1 y a (Ne.symm hxy)
    · exact step1 x a hxy
    · exact step1 x a hxz
  -- f a = 0 forces g = 0 off a ; g b = 0 forces f = 0 off b
  have fz : ∀ a, f a = 0 → ∀ b, b ≠ a → g b = 0 := by
    intro a hfa b hba
    have D := h.diag a; rw [hτ, hfa, zero_mul, zero_add] at D
    have E2 := h.aba a b (Ne.symm hba); rw [hτ, hfa, zero_mul, zero_add] at E2
    rcases mul_eq_zero.mp E2 with h' | h'
    · exact h'
    · exact absurd (by rw [h', mul_zero]) D
  have gz : ∀ b, g b = 0 → ∀ a, a ≠ b → f a = 0 := by
    intro b hgb a hab
    have D := h.diag b; rw [hτ, hgb, zero_mul, add_zero] at D
    have E3 := h.abb a b hab; rw [hτ, hgb, zero_mul, add_zero] at E3
    rcases mul_eq_zero.mp E3 with h' | h'
    · exact h'
    · exact absurd (by rw [h', mul_zero]) D
  have dz : ∀ a, f a = 0 → g a = 0 → False := by
    intro a hf hg
    have D := h.diag a; rw [hτ, hf, hg] at D; simp at D
  rcases every x (Or.inl rfl) with hfx | hgx
  · have gy := fz x hfx y (Ne.symm hxy)
    have gzz := fz x hfx z (Ne.symm hxz)
    exact dz z (gz y gy z (Ne.symm hyz)) gzz
  · have fy := gz x hgx y (Ne.symm hxy)
    rcases every y (Or.inr (Or.inl rfl)) with _ | hgy
    · have gzz := fz y fy z hyz.symm
      exact dz z (gz x hgx z (Ne.symm hxz)) gzz
    · exact dz y fy hgy

/-- Same shape twice: two x-slices are impossible on three points (a rank argument on `τ a b b`). -/
theorem not_xx (τ : X → X → X → F) (h : LineH τ) {x y z : X} (hxy : x ≠ y) (hxz : x ≠ z) (hyz : y ≠ z)
    (f g : X → F) (G H : X → X → F) (hτ : ∀ a b c, τ a b c = f a * G b c + g a * H b c) : False := by
  set m : X → X → F := fun a b => τ a b b with hm
  have hm' : ∀ a b, m a b = f a * G b b + g a * H b b := fun a b => hτ a b b
  have det : m x x * (m y y * m z z - m y z * m z y) - m x y * (m y x * m z z - m y z * m z x)
      + m x z * (m y x * m z y - m y y * m z x) = 0 := by
    simp only [hm']; ring
  have o1 : m x y = 0 := h.abb x y hxy
  have o2 : m x z = 0 := h.abb x z hxz
  have o3 : m y x = 0 := h.abb y x (Ne.symm hxy)
  have o4 : m y z = 0 := h.abb y z hyz
  have o5 : m z x = 0 := h.abb z x (Ne.symm hxz)
  have o6 : m z y = 0 := h.abb z y (Ne.symm hyz)
  rw [o1, o2, o3, o4, o5, o6] at det
  have : m x x * m y y * m z z = 0 := by linear_combination det
  have dx : m x x ≠ 0 := h.diag x
  have dy : m y y ≠ 0 := h.diag y
  have dz : m z z ≠ 0 := h.diag z
  exact mul_ne_zero (mul_ne_zero dx dy) dz this

/-- A slice of shape `i` : `0` an x-slice `f a * G b c`, `1` a y-slice `f b * G a c`,
`2` a z-slice `f c * G a b`. -/
def slice : Fin 3 → (X → F) → (X → X → F) → X → X → X → F
  | 0, f, G, a, b, c => f a * G b c
  | 1, f, G, a, b, c => f b * G a c
  | 2, f, G, a, b, c => f c * G a b

/-- **Slice rank ≥ 3 on a line.** On three distinct points, a Lemma-H tensor is never a sum of two slices
of any shapes (one slice, or none, is the special case `g = 0`). -/
theorem not_two_slices (τ : X → X → X → F) (h : LineH τ) {x y z : X} (hxy : x ≠ y) (hxz : x ≠ z)
    (hyz : y ≠ z) (i j : Fin 3) (f g : X → F) (G H : X → X → F)
    (hτ : ∀ a b c, τ a b c = slice i f G a b c + slice j g H a b c) : False := by
  match i, j with
  | 0, 0 => exact not_xx τ h hxy hxz hyz f g G H (by simpa [slice] using hτ)
  | 0, 1 => exact not_xy τ h hxy hxz hyz f g G H (by simpa [slice] using hτ)
  | 1, 0 => exact not_xy τ h hxy hxz hyz g f H G (fun a b c => by rw [hτ]; simp only [slice]; ring)
  | 1, 1 => exact not_xx _ h.swap12 hxy hxz hyz f g G H (fun a b c => by rw [hτ]; simp only [slice])
  | 2, 2 => exact not_xx _ h.swap13 hxy hxz hyz f g (fun b c => G c b) (fun b c => H c b)
              (fun a b c => by rw [hτ]; simp only [slice])
  | 0, 2 => exact not_xy _ h.swap23 hxy hxz hyz f g (fun b c => G c b) H
              (fun a b c => by rw [hτ]; simp only [slice])
  | 2, 0 => exact not_xy _ h.swap23 hxy hxz hyz g f (fun b c => H c b) G
              (fun a b c => by rw [hτ]; simp only [slice]; ring)
  | 1, 2 => exact not_xy _ h.swap13 hxy hxz hyz g f (fun b c => H c b) (fun a c => G c a)
              (fun a b c => by rw [hτ]; simp only [slice]; ring)
  | 2, 1 => exact not_xy _ h.swap13 hxy hxz hyz f g (fun b c => G c b) (fun a c => H c a)
              (fun a b c => by rw [hτ]; simp only [slice])

/-- The optimal line tensor `δ_ab + δ_bc + δ_ca - 1`: three slices, Lemma-H valid when `2 ≠ 0`. -/
def lineTensor [DecidableEq X] (a b c : X) : F :=
  (if a = b then 1 else 0) + (if b = c then 1 else 0) + (if c = a then 1 else 0) - 1

theorem lineTensor_lineH [DecidableEq X] (h2 : (2 : F) ≠ 0) : LineH (lineTensor (F := F) (X := X)) := by
  refine ⟨fun a => ?_, fun a c hac => ?_, fun a b hab => ?_, fun a b hab => ?_⟩
  · simp only [lineTensor, ite_true]; intro h; apply h2; linear_combination h
  · simp [lineTensor, hac, Ne.symm hac]
  · simp [lineTensor, hab, Ne.symm hab]
  · simp [lineTensor, hab, Ne.symm hab]

theorem lineTensor_three_slices [DecidableEq X] (a b c : X) :
    lineTensor (F := F) a b c = slice (0 : Fin 3) (fun _ => (1 : F)) (fun b c => (if b = c then 1 else 0) - 1) a b c
      + slice (1 : Fin 3) (fun _ => (1 : F)) (fun a c => if c = a then 1 else 0) a b c
      + slice (2 : Fin 3) (fun _ => (1 : F)) (fun a b => if a = b then 1 else 0) a b c := by
  simp only [slice, one_mul, lineTensor]
  ring

end Ouroboros.NoThree.LineRank
