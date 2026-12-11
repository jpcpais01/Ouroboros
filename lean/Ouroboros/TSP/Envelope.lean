import Mathlib

/-!
# The marginal identity of Zhong's Lemma 6.2: the explicit tour law on the envelope family

**What this file is (label fixed after the SKEPTIC's audit T029):** the Lean check of the *marginal identity* of
Zhong's Lemma 6.2 (the council's "Theorem E (a)").  It is NOT "Theorem E in Lean": there is no vertex type, no
connectivity, and parts (b), (c) (the lower bound and the dual) are on paper only.

Session 20261211-tsp.  **Attribution** (SCHOLAR T020): this is a formalization of a published lemma, X. Zhong,
*Lower bounds on the integrality ratio of the subtour LP for the traveling salesman problem*, arXiv 2102.04765,
Lemma 6.2 (same tours, same weights `ε / l_k`; tightness is credited there to Benoit–Boyd 2008).  It was re-derived
in the council as Theorem E (ARCHITECT T017) before the reference was found.

The envelope point `E(l 0, l 1, l 2)`: two triangles `A`, `B` (corners `(A,k)`, `(B,k)`,
`k : Fin 3`), joined by three paths; path `k` has `l k ≥ 1` edges and runs from corner `(A,k)` to corner `(B,k)`.
`x = 1` on path edges, `x = 1/2` on the six triangle edges.

Encoding (everything below is about these explicit objects):
* `Edge l` : `Sum.inl ⟨k, m⟩` = the `m`-th edge of path `k`; `Sum.inr (b, j)` = the edge of triangle `b`
  **opposite** corner `j` (`b = false` for `A`, `true` for `B`).
* `Tour l` : `Sum.inl ⟨k, m⟩` = the tour `A_k^m` (paths `≠ k` once, path `k` doubled except edge `m` omitted, both
  triangles use the two edges at corner `k`); `Sum.inr (k, b)` = the tour `B_k^b` (paths `≠ k` once, path `k`
  doubled, triangle `b` uses the two edges at corner `k`, the other triangle only the edge opposite corner `k`).
* `mult l τ e : ℕ` = multiplicity of edge `e` in tour `τ`;  `prob l τ = ε / l k` for both kinds of tour of type `k`,
  with `H = ∑ 1/l k`, `ε = 1/(3 + 2H)`.

Proven here: `prob` is a probability law (`prob_nonneg`, `sum_prob`); its edge marginals are **exactly**
`(1 + ε) · x` (`marginal`); no tour uses an edge more than `2x` times, in particular no `1/2`-edge is doubled
(`mult_le_two_mul_x`); `1 + ε = (4+2H)/(3+2H) < 4/3` (`one_add_eps`, `one_add_eps_lt`); and every `mult l τ` has even
degree at every vertex (`even_inner`, `even_corner`).

NOT proven in Lean: that each `mult l τ` is *connected and spanning* (immediate on paper: the support contains two
whole paths and, at each end, triangle edges reaching all three corners, and the broken path hangs from its two
corners; checked by `work/architect_T016_envelope_law.py`), and parts (b), (c) of Theorem E (the matching lower bound
`4 + 2H` on every tour's cost and the dual solution).  So the Lean content is: *the explicit law has marginals
`(1+ε)x`*, i.e. the upper bound `ρ_CV(E(l)) ≤ 1 + 1/(3+2H)` modulo connectivity of the listed multigraphs.
-/

open Finset

namespace Ouroboros.TSP.Envelope

variable (l : Fin 3 → ℕ)

/-- Edges of `E(l)`: path edges `⟨k, m⟩` and triangle edges `(b, j)` (triangle `b`, opposite corner `j`). -/
abbrev Edge := (Σ k : Fin 3, Fin (l k)) ⊕ (Bool × Fin 3)

/-- The tours of the law: `A_k^m` (`Sum.inl ⟨k, m⟩`) and `B_k^b` (`Sum.inr (k, b)`). -/
abbrev Tour := (Σ k : Fin 3, Fin (l k)) ⊕ (Fin 3 × Bool)

/-- The envelope point: `1` on path edges, `1/2` on triangle edges. -/
noncomputable def x : Edge l → ℝ
  | Sum.inl _ => 1
  | Sum.inr _ => 1 / 2

/-- `H = ∑_k 1/l_k`. -/
noncomputable def H : ℝ := ∑ k, 1 / (l k : ℝ)

/-- `ε = 1/(3 + 2H)`. -/
noncomputable def eps : ℝ := 1 / (3 + 2 * H l)

/-- Edge multiplicities of the tours. -/
def mult : Tour l → Edge l → ℕ
  | Sum.inl ⟨k, m⟩, Sum.inl ⟨k', m'⟩ => if k' = k then (if m'.val = m.val then 0 else 2) else 1
  | Sum.inl ⟨k, _⟩, Sum.inr (_, j) => if j = k then 0 else 1
  | Sum.inr (k, _), Sum.inl ⟨k', _⟩ => if k' = k then 2 else 1
  | Sum.inr (k, b), Sum.inr (b', j) =>
      if b' = b then (if j = k then 0 else 1) else (if j = k then 1 else 0)

/-- The law: every tour of type `k` has probability `ε / l_k`. -/
noncomputable def prob : Tour l → ℝ
  | Sum.inl ⟨k, _⟩ => eps l / l k
  | Sum.inr (k, _) => eps l / l k

theorem H_nonneg : 0 ≤ H l := Finset.sum_nonneg fun k _ => by positivity

theorem eps_pos : 0 < eps l := by
  have := H_nonneg l
  unfold eps; positivity

theorem eps_mul : eps l * (3 + 2 * H l) = 1 := by
  have := H_nonneg l
  unfold eps; field_simp

theorem sum_eps_div : ∑ k, eps l / (l k : ℝ) = eps l * H l := by
  unfold H
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun k _ => by ring

theorem prob_nonneg (τ : Tour l) : 0 ≤ prob l τ := by
  have := eps_pos l
  rcases τ with ⟨k, m⟩ | ⟨k, b⟩ <;> simp only [prob] <;> positivity

private lemma sum_ite_fin3 (k0 : Fin 3) (a b : Fin 3 → ℝ) :
    ∑ k, (if k0 = k then a k else b k) = ∑ k, b k + (a k0 - b k0) := by
  fin_cases k0 <;> simp [Fin.sum_univ_three] <;> ring

private lemma sum_fin_ite_val (n : ℕ) (m0 : Fin n) (c : ℝ) :
    ∑ m : Fin n, c * ((if m0.val = m.val then 0 else 2 : ℕ) : ℝ) = c * (2 * n - 2) := by
  have h : ∀ m : Fin n, c * ((if m0.val = m.val then 0 else 2 : ℕ) : ℝ)
      = 2 * c - (if m0 = m then 2 * c else 0) := by
    intro m
    by_cases hm : m0 = m
    · subst hm; simp
    · have : ¬ m0.val = m.val := fun h => hm (Fin.ext h)
      simp [hm, this]; ring
  simp_rw [h]
  rw [Finset.sum_sub_distrib, Finset.sum_ite_eq]
  simp
  ring

/-- The law has total mass 1. -/
theorem sum_prob (hl : ∀ k, 0 < l k) : ∑ τ : Tour l, prob l τ = 1 := by
  have hl' : ∀ k, (l k : ℝ) ≠ 0 := fun k => by exact_mod_cast (hl k).ne'
  rw [Fintype.sum_sum_type, Fintype.sum_sigma, Fintype.sum_prod_type]
  have hA : ∀ k, ∑ m : Fin (l k), prob l (Sum.inl ⟨k, m⟩) = eps l := by
    intro k
    simp only [prob, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    field_simp [hl' k]
  have hB : ∀ k, ∑ b : Bool, prob l (Sum.inr (k, b)) = 2 * (eps l / l k) := by
    intro k
    simp only [prob, Fintype.sum_bool]; ring
  rw [Finset.sum_congr rfl fun k _ => hA k, Finset.sum_congr rfl fun k _ => hB k, ← Finset.mul_sum,
    sum_eps_div]
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  push_cast
  linear_combination eps_mul l

/-- Marginal of a path edge: exactly `1 + ε`. -/
theorem marginal_path (hl : ∀ k, 0 < l k) (k0 : Fin 3) (m0 : Fin (l k0)) :
    ∑ τ : Tour l, prob l τ * (mult l τ (Sum.inl ⟨k0, m0⟩) : ℝ) = 1 + eps l := by
  have hl' : ∀ k, (l k : ℝ) ≠ 0 := fun k => by exact_mod_cast (hl k).ne'
  have hA : ∀ k, ∑ m : Fin (l k),
      prob l (Sum.inl ⟨k, m⟩) * (mult l (Sum.inl ⟨k, m⟩) (Sum.inl ⟨k0, m0⟩) : ℝ)
      = if k0 = k then (2 * eps l - 2 * (eps l / l k)) else eps l := by
    intro k
    by_cases hk : k0 = k
    · subst hk
      simp only [prob, mult, ↓reduceIte]
      rw [sum_fin_ite_val]
      field_simp [hl' k0]
    · simp only [prob, mult, hk, ↓reduceIte, Nat.cast_one, mul_one, Finset.sum_const, Finset.card_univ,
        Fintype.card_fin, nsmul_eq_mul]
      field_simp [hl' k]
  have hB : ∀ k, ∑ b : Bool,
      prob l (Sum.inr (k, b)) * (mult l (Sum.inr (k, b)) (Sum.inl ⟨k0, m0⟩) : ℝ)
      = if k0 = k then 4 * (eps l / l k) else 2 * (eps l / l k) := by
    intro k
    by_cases hk : k0 = k
    · simp only [prob, mult, hk, ↓reduceIte, Fintype.sum_bool]; push_cast; ring
    · simp only [prob, mult, hk, ↓reduceIte, Fintype.sum_bool]; push_cast; ring
  rw [Fintype.sum_sum_type, Fintype.sum_sigma, Fintype.sum_prod_type,
    Finset.sum_congr rfl fun k _ => hA k, Finset.sum_congr rfl fun k _ => hB k,
    sum_ite_fin3, sum_ite_fin3, ← Finset.mul_sum, sum_eps_div]
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  push_cast
  linear_combination eps_mul l

/-- Marginal of a triangle edge: exactly `(1 + ε)/2`. -/
theorem marginal_tri (hl : ∀ k, 0 < l k) (b0 : Bool) (j0 : Fin 3) :
    ∑ τ : Tour l, prob l τ * (mult l τ (Sum.inr (b0, j0)) : ℝ) = (1 + eps l) / 2 := by
  have hl' : ∀ k, (l k : ℝ) ≠ 0 := fun k => by exact_mod_cast (hl k).ne'
  have hA : ∀ k, ∑ m : Fin (l k),
      prob l (Sum.inl ⟨k, m⟩) * (mult l (Sum.inl ⟨k, m⟩) (Sum.inr (b0, j0)) : ℝ)
      = if j0 = k then 0 else eps l := by
    intro k
    by_cases hk : j0 = k
    · simp [prob, mult, hk]
    · simp only [prob, mult, hk, ↓reduceIte, Nat.cast_one, mul_one, Finset.sum_const, Finset.card_univ,
        Fintype.card_fin, nsmul_eq_mul]
      field_simp [hl' k]
  have hB : ∀ k, ∑ b : Bool,
      prob l (Sum.inr (k, b)) * (mult l (Sum.inr (k, b)) (Sum.inr (b0, j0)) : ℝ)
      = eps l / l k := by
    intro k
    by_cases hk : j0 = k <;> cases b0 <;> simp [prob, mult, hk]
  rw [Fintype.sum_sum_type, Fintype.sum_sigma, Fintype.sum_prod_type,
    Finset.sum_congr rfl fun k _ => hA k, Finset.sum_congr rfl fun k _ => hB k,
    sum_ite_fin3, sum_eps_div]
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  push_cast
  linear_combination (1 / 2 : ℝ) * eps_mul l

/-- **Marginal identity of Zhong's Lemma 6.2 (the council's Theorem E (a)).** The explicit law on tours of `E(l)` has edge marginals exactly `(1 + ε) · x`,
`ε = 1/(3 + 2H)`, `H = ∑ 1/l_k`. -/
theorem marginal (hl : ∀ k, 0 < l k) (e : Edge l) :
    ∑ τ : Tour l, prob l τ * (mult l τ e : ℝ) = (1 + eps l) * x l e := by
  rcases e with ⟨k0, m0⟩ | ⟨b0, j0⟩
  · rw [marginal_path l hl k0 m0]; simp [x]
  · rw [marginal_tri l hl b0 j0]; simp only [x]; ring

/-- Every tour of the law lies inside `2x`: path edges at most twice, triangle (`1/2`-) edges at most once. -/
theorem mult_le_two_mul_x (τ : Tour l) (e : Edge l) : (mult l τ e : ℝ) ≤ 2 * x l e := by
  rcases τ with ⟨k, m⟩ | ⟨k, b⟩ <;> rcases e with ⟨k0, m0⟩ | ⟨b0, j0⟩ <;>
    simp only [mult, x] <;> split_ifs <;> norm_num

/-- The value: `1 + ε = (4 + 2H)/(3 + 2H)`. -/
theorem one_add_eps : 1 + eps l = (4 + 2 * H l) / (3 + 2 * H l) := by
  have := H_nonneg l
  unfold eps; field_simp; ring

/-- The value is strictly below `4/3` (all `l k ≥ 1`). -/
theorem one_add_eps_lt (hl : ∀ k, 0 < l k) : 1 + eps l < 4 / 3 := by
  have hH : 0 < H l := by
    unfold H
    refine Finset.sum_pos (fun k _ => ?_) Finset.univ_nonempty
    have : (0 : ℝ) < l k := by exact_mod_cast hl k
    positivity
  have h := eps_mul l
  have := eps_pos l
  nlinarith

private lemma sum_erase_ne (k k1 : Fin 3) :
    ∑ j ∈ (univ : Finset (Fin 3)).erase k, (if j = k1 then 0 else 1) = if k = k1 then 2 else 1 := by
  revert k k1; decide

private lemma sum_erase_eq (k k1 : Fin 3) :
    ∑ j ∈ (univ : Finset (Fin 3)).erase k, (if j = k1 then 1 else 0) = if k = k1 then 0 else 1 := by
  revert k k1; decide

/-- Even degree at the inner vertices of the paths: any two edges of the same path have multiplicities of the same
parity (in particular two consecutive ones, which are the two edges at an inner vertex). -/
theorem even_inner (τ : Tour l) (k : Fin 3) (m m' : Fin (l k)) :
    Even (mult l τ (Sum.inl ⟨k, m⟩) + mult l τ (Sum.inl ⟨k, m'⟩)) := by
  rcases τ with ⟨k1, m1⟩ | ⟨k1, b1⟩ <;> simp only [mult] <;> split_ifs <;> decide

/-- Even degree at the corner `(b, k)`: its edges are an end edge of path `k` (any edge `m` of path `k` has the same
parity) and the two edges of triangle `b` opposite the other two corners. -/
theorem even_corner (τ : Tour l) (b : Bool) (k : Fin 3) (m : Fin (l k)) :
    Even (mult l τ (Sum.inl ⟨k, m⟩) + ∑ j ∈ (univ : Finset (Fin 3)).erase k, mult l τ (Sum.inr (b, j))) := by
  rcases τ with ⟨k1, m1⟩ | ⟨k1, b1⟩
  · simp only [mult, sum_erase_ne]
    split_ifs <;> decide
  · by_cases hb : b = b1
    · simp only [mult, hb, ↓reduceIte, sum_erase_ne]
      split_ifs <;> decide
    · simp only [mult, hb, ↓reduceIte, sum_erase_eq]
      split_ifs <;> decide

end Ouroboros.TSP.Envelope
