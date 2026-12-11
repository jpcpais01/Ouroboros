import Ouroboros.TSP.LemmaU

/-!
# The two-parity lemma (HERETIC T031): the `s`–`t` form of Wolsey's lemma

Session 20261211-tsp.  Multigraph `s t : E → V` as in `LemmaU.lean`; the two terminals are `a b : V` (`a = b` is
allowed and gives Wolsey's lemma itself).

* `IsJoin s t W J` : the edge set `J` has odd degree exactly at the vertices of `W` (a `W`-join).
* `InJoinDominant s t W y` : `y` dominates a convex combination of `W`-joins.
* `EdmondsJohnsonAt s t W y` : the statement of the Edmonds–Johnson theorem for one graph, one `W`, one `y`:
  if `y ≥ 0` and `y(δ(S)) ≥ 1` for every `W`-odd `S`, then `y` dominates a convex combination of `W`-joins.
  It is used as a **named hypothesis** (not proved here; not in Mathlib), for the graph `G⁺` only.
* `G⁺ = (Option V, E ⊕ Bool)` : one new vertex `none`, joined to `a` by `inr false` and to `b` by `inr true`
  (`extS`, `extT`), with `extY z = z/2` on old edges and `1/2` on the two new edges.

`ext_cut_ge` : if `z` is `a`–`b` feasible (cuts separating `a` from `b` have `z ≥ 1`, all other cuts `z ≥ 2`) and
`|W|` is even, then `extY z` satisfies every `W⁺`-odd cut condition of `G⁺`, `W⁺ = (W ∆ {b}) ∪ {none}`.
`two_parity` : **Theorem 1 (only-if direction)**: then `z ≥ y₁ + y₂` with `y₁` a convex combination of `W`-joins
and `y₂` a convex combination of `(W ∆ {b}) ∆ {a}`-joins (`= W ∆ {a,b}` when `a ≠ b`, `= W` when `a = b`).
`path_plus_tour_le` : **Theorem 2 (accounting)**: for a cost `c ≥ 0`, a tree `T` with `c(T) ≤ c·z`, a cheapest
`W`-join `J_C` and a cheapest `W ∆ {a,b}`-join `J_P`: `(c(T) + c(J_P)) + (c(T) + c(J_C)) ≤ 3 c·z`.
NOT formalized: Edmonds–Johnson; that `z` dominates the spanning tree polytope; that `T + J_C`, `T + J_P` are a
closed tour and an `a`–`b` path tour (connected, right parities) and shortcutting; the converse direction.
-/

open Finset

universe u v

namespace Ouroboros.TSP

section TwoParity

variable {V : Type v} {E : Type u} [Fintype V] [Fintype E] [DecidableEq V] [DecidableEq E]

/-- `J` is a `W`-join of the multigraph: the degree of `v` in `J` is odd exactly when `v ∈ W`. -/
def IsJoin (s t : E → V) (W : Finset V) (J : Finset E) : Prop :=
  ∀ v, (∑ f ∈ J, inc s t f v = 1) ↔ v ∈ W

/-- `y` dominates a convex combination of `W`-joins. -/
def InJoinDominant (s t : E → V) (W : Finset V) (y : E → ℚ) : Prop :=
  ∃ (ι : Type u) (_ : Fintype ι) (lam : ι → ℚ) (J : ι → Finset E),
    (∀ i, 0 ≤ lam i) ∧ ∑ i, lam i = 1 ∧ (∀ i, lam i ≠ 0 → IsJoin s t W (J i)) ∧
    ∀ e, ∑ i, (if e ∈ J i then lam i else 0) ≤ y e

/-- The Edmonds–Johnson theorem for the graph `(s, t)`, the set `W` and the vector `y` (a named hypothesis):
`y ≥ 0` and `y(δ(S)) ≥ 1` on every `W`-odd set `S` imply that `y` dominates a convex combination of `W`-joins. -/
def EdmondsJohnsonAt (s t : E → V) (W : Finset V) (y : E → ℚ) : Prop :=
  (∀ e, 0 ≤ y e) → (∀ S : Finset V, Odd #(S ∩ W) → 1 ≤ ∑ f with Crosses s t S f, y f) →
    InJoinDominant s t W y

/-- Ends of the edges of `G⁺`: old edges keep their ends; the two new edges start at the new vertex `none`. -/
def extS (s : E → V) : E ⊕ Bool → Option V := Sum.elim (fun e => some (s e)) (fun _ => none)

/-- `inr false` goes to the terminal `a`, `inr true` to the terminal `b`. -/
def extT (t : E → V) (a b : V) : E ⊕ Bool → Option V :=
  Sum.elim (fun e => some (t e)) (fun i => some (if i then b else a))

/-- `z/2` on old edges, `1/2` on the two new edges. -/
def extY (z : E → ℚ) : E ⊕ Bool → ℚ := Sum.elim (fun e => z e / 2) (fun _ => 1 / 2)

theorem card_symmDiff_singleton_odd (W : Finset V) (b : V) (hW : Even #W) : Odd #(symmDiff W {b}) := by
  obtain ⟨k, hk⟩ := hW
  by_cases hb : b ∈ W
  · have h : symmDiff W {b} = W.erase b := by
      ext v; simp only [mem_symmDiff, mem_singleton, mem_erase]
      constructor
      · rintro (⟨h1, h2⟩ | ⟨h1, h2⟩)
        · exact ⟨h2, h1⟩
        · exact absurd (h1 ▸ hb) h2
      · rintro ⟨h1, h2⟩; exact Or.inl ⟨h2, h1⟩
    have hpos : 0 < #W := Finset.card_pos.mpr ⟨b, hb⟩
    rw [h, Finset.card_erase_of_mem hb]
    exact ⟨k - 1, by omega⟩
  · have h : symmDiff W {b} = insert b W := by
      ext v; simp only [mem_symmDiff, mem_singleton, mem_insert]
      constructor
      · rintro (⟨h1, _⟩ | ⟨h1, _⟩)
        · exact Or.inr h1
        · exact Or.inl h1
      · rintro (h1 | h1)
        · exact Or.inr ⟨h1, h1 ▸ hb⟩
        · exact Or.inl ⟨h1, fun h2 => hb (h2 ▸ h1)⟩
    rw [h, Finset.card_insert_of_notMem hb]
    exact ⟨k, by omega⟩

/-- The weight of a cut of `G⁺`. -/
theorem ext_cut_sum (s t : E → V) (a b : V) (z : E → ℚ) (S : Finset (Option V)) :
    ∑ f with Crosses (extS s) (extT t a b) S f, extY z f
      = (∑ e with Crosses s t (eraseNone S) e, z e) / 2
        + (if (none ∈ S ↔ some b ∈ S) then 0 else 1 / 2)
        + (if (none ∈ S ↔ some a ∈ S) then 0 else 1 / 2) := by
  rw [Finset.sum_filter, Fintype.sum_sum_type, Fintype.sum_bool, Finset.sum_div, Finset.sum_filter, add_assoc]
  congr 1
  · refine Finset.sum_congr rfl fun e _ => ?_
    by_cases h : Crosses s t (eraseNone S) e
    · have h' : Crosses (extS s) (extT t a b) S (Sum.inl e) := by
        simpa [Crosses, extS, extT, mem_eraseNone] using h
      simp [h, h', extY]
    · have h' : ¬ Crosses (extS s) (extT t a b) S (Sum.inl e) := by
        simpa [Crosses, extS, extT, mem_eraseNone] using h
      simp [h, h']
  · congr 1
    · by_cases h : (none ∈ S ↔ some b ∈ S) <;> simp [Crosses, extS, extT, extY, h]
    · by_cases h : (none ∈ S ↔ some a ∈ S) <;> simp [Crosses, extS, extT, extY, h]

/-- **The cut conditions of `G⁺`.** If `z ≥ 0` is `a`–`b` feasible and `|W|` is even, then `extY z` has weight at
least 1 on every cut of `G⁺` that is odd for `W⁺ = (W ∆ {b}) ∪ {none}`. -/
theorem ext_cut_ge (s t : E → V) (a b : V) (z : E → ℚ) (hz : ∀ e, 0 ≤ z e)
    (h1 : ∀ S : Finset V, (a ∈ S ↔ b ∉ S) → 1 ≤ ∑ f with Crosses s t S f, z f)
    (h2 : ∀ S : Finset V, S.Nonempty → S ≠ univ → (a ∈ S ↔ b ∈ S) → 2 ≤ ∑ f with Crosses s t S f, z f)
    (W : Finset V) (hW : Even #W) (S : Finset (Option V))
    (hS : Odd #(S ∩ insertNone (symmDiff W {b}))) :
    1 ≤ ∑ f with Crosses (extS s) (extT t a b) S f, extY z f := by
  rw [ext_cut_sum]
  have hnn : 0 ≤ ∑ e with Crosses s t (eraseNone S) e, z e := Finset.sum_nonneg fun e _ => hz e
  by_cases hn : none ∈ S <;> by_cases ha : some a ∈ S <;> by_cases hb : some b ∈ S
  · -- none, a, b all in S: the old cut must have weight 2, unless S is everything (excluded by parity)
    have hne : eraseNone S ≠ univ := by
      intro hu
      have hSu : S = univ := by
        ext o
        simp only [mem_univ, iff_true]
        cases o with
        | none => exact hn
        | some v => exact mem_eraseNone.mp (hu ▸ mem_univ v)
      rw [hSu, Finset.univ_inter, card_insertNone] at hS
      have := card_symmDiff_singleton_odd W b hW
      rw [Nat.odd_add_one] at hS
      exact hS this
    have := h2 (eraseNone S) ⟨a, mem_eraseNone.mpr ha⟩ hne (by simp [mem_eraseNone, ha, hb])
    simp only [hn, ha, hb, iff_self, if_true]; linarith
  · have := h1 (eraseNone S) (by simp [mem_eraseNone, ha, hb])
    simp only [hn, ha, hb, iff_self, if_true, true_iff, iff_false, not_true, if_false]; linarith
  · have := h1 (eraseNone S) (by simp [mem_eraseNone, ha, hb])
    simp only [hn, ha, hb, iff_self, if_true, true_iff, iff_false, not_true, if_false]; linarith
  · simp only [hn, ha, hb, iff_false, not_true, if_false]; linarith
  · simp only [hn, ha, hb, iff_true, false_iff, not_true, if_false]; linarith
  · have := h1 (eraseNone S) (by simp [mem_eraseNone, ha, hb])
    simp only [hn, ha, hb, iff_self, if_true, false_iff, not_true, not_false_eq_true, if_false]; linarith
  · have := h1 (eraseNone S) (by simp [mem_eraseNone, ha, hb])
    simp only [hn, ha, hb, iff_self, if_true, false_iff, not_true, not_false_eq_true, if_false]; linarith
  · -- none, a, b all outside S: the old cut is a nonempty proper set not separating a and b
    have hne : (eraseNone S).Nonempty := by
      have hpos : 0 < #(S ∩ insertNone (symmDiff W {b})) := hS.pos
      obtain ⟨o, ho⟩ := Finset.card_pos.mp hpos
      have hoS := (Finset.mem_inter.mp ho).1
      cases o with
      | none => exact absurd hoS hn
      | some v => exact ⟨v, mem_eraseNone.mpr hoS⟩
    have hu : eraseNone S ≠ univ := fun hu => ha (mem_eraseNone.mp (hu ▸ mem_univ a))
    have := h2 (eraseNone S) hne hu (by simp [mem_eraseNone, ha, hb])
    simp only [hn, ha, hb, iff_self, if_true]; linarith

theorem sum_mem_eq {α : Type*} [Fintype α] [DecidableEq α] (J : Finset α) (g : α → ZMod 2) :
    ∑ f ∈ J, g f = ∑ f, if f ∈ J then g f else 0 := by
  rw [← Finset.sum_filter]; congr 1; ext; simp

/-- Degree in `G⁺` at the new vertex: only the two new edges count. -/
theorem ext_deg_none (s t : E → V) (a b : V) (J : Finset (E ⊕ Bool)) :
    ∑ f ∈ J, inc (extS s) (extT t a b) f none
      = (if Sum.inr true ∈ J then 1 else 0) + (if Sum.inr false ∈ J then 1 else 0) := by
  rw [sum_mem_eq, Fintype.sum_sum_type, Fintype.sum_bool]
  simp [inc, extS, extT]

/-- Degree in `G⁺` at an old vertex. -/
theorem ext_deg_some (s t : E → V) (a b : V) (J : Finset (E ⊕ Bool)) (v : V) :
    ∑ f ∈ J, inc (extS s) (extT t a b) f (some v)
      = ∑ e ∈ J.toLeft, inc s t e v + ((if Sum.inr true ∈ J then (if b = v then 1 else 0) else 0)
          + (if Sum.inr false ∈ J then (if a = v then 1 else 0) else 0)) := by
  have hL : ∑ e ∈ J.toLeft, inc s t e v = ∑ e, if Sum.inl e ∈ J then inc s t e v else 0 := by
    rw [sum_mem_eq]
    exact Finset.sum_congr rfl fun e _ => by simp [mem_toLeft]
  rw [hL, sum_mem_eq, Fintype.sum_sum_type, Fintype.sum_bool]
  congr 1
  · refine Finset.sum_congr rfl fun e _ => ?_
    simp [inc, extS, extT]
  · simp [inc, extS, extT]

theorem toggle_iff (A : ZMod 2) (X : Finset V) (c v : V)
    (h : (A + (if c = v then 1 else 0) = 1) ↔ v ∈ symmDiff X {c}) : A = 1 ↔ v ∈ X := by
  have e1 : (1 : ZMod 2) + 1 ≠ 1 := by decide
  have e0 : (0 : ZMod 2) ≠ 1 := by decide
  have e01 : (0 : ZMod 2) + 1 = 1 := by decide
  by_cases hc : c = v
  · have hmem : v ∈ symmDiff X {c} ↔ v ∉ X := by
      rw [← hc]; simp [mem_symmDiff]
    rw [hmem, if_pos hc] at h
    rcases zmod2_eq_zero_or_one A with hA | hA
    · rw [hA] at h ⊢
      have hX : v ∉ X := h.mp e01
      exact ⟨fun h' => absurd h' e0, fun h' => absurd h' hX⟩
    · rw [hA] at h ⊢
      have hX : v ∈ X := by by_contra hX; exact e1 (h.mpr hX)
      exact ⟨fun _ => hX, fun _ => rfl⟩
  · have hc' : ¬ v = c := fun h' => hc h'.symm
    have hmem : v ∈ symmDiff X {c} ↔ v ∈ X := by simp [mem_symmDiff, hc']
    rw [hmem, if_neg hc, add_zero] at h
    exact h

theorem toggle_iff' (A : ZMod 2) (X : Finset V) (c v : V)
    (h : (A + (if c = v then 1 else 0) = 1) ↔ v ∈ X) : A = 1 ↔ v ∈ symmDiff X {c} := by
  have e1 : (1 : ZMod 2) + 1 ≠ 1 := by decide
  have e0 : (0 : ZMod 2) ≠ 1 := by decide
  have e01 : (0 : ZMod 2) + 1 = 1 := by decide
  by_cases hc : c = v
  · have hmem : v ∈ symmDiff X {c} ↔ v ∉ X := by
      rw [← hc]; simp [mem_symmDiff]
    rw [hmem]
    rw [if_pos hc] at h
    rcases zmod2_eq_zero_or_one A with hA | hA
    · rw [hA] at h ⊢
      have hX : v ∈ X := h.mp e01
      exact ⟨fun h' => absurd h' e0, fun h' => absurd hX h'⟩
    · rw [hA] at h ⊢
      have hX : v ∉ X := fun hX => e1 (h.mpr hX)
      exact ⟨fun _ => hX, fun _ => rfl⟩
  · have hc' : ¬ v = c := fun h' => hc h'.symm
    have hmem : v ∈ symmDiff X {c} ↔ v ∈ X := by simp [mem_symmDiff, hc']
    rw [hmem]
    rw [if_neg hc, add_zero] at h
    exact h

/-- A `W⁺`-join of `G⁺` contains exactly one of the two new edges. -/
theorem ext_join_one (s t : E → V) (a b : V) (X : Finset V) (J : Finset (E ⊕ Bool))
    (hJ : IsJoin (extS s) (extT t a b) (insertNone X) J) :
    (Sum.inr true ∈ J ∧ Sum.inr false ∉ J) ∨ (Sum.inr true ∉ J ∧ Sum.inr false ∈ J) := by
  have h := (hJ none).mpr (by simp)
  rw [ext_deg_none] at h
  by_cases h1 : Sum.inr true ∈ J <;> by_cases h2 : Sum.inr false ∈ J
  · simp only [h1, h2, if_true] at h; exact absurd h (by decide)
  · exact Or.inl ⟨h1, h2⟩
  · exact Or.inr ⟨h1, h2⟩
  · simp only [h1, h2, if_false] at h; exact absurd h (by decide)

/-- Deleting the new edge to `b` from a `W⁺`-join leaves a `W`-join of the old graph. -/
theorem ext_join_left_true (s t : E → V) (a b : V) (W : Finset V) (J : Finset (E ⊕ Bool))
    (hJ : IsJoin (extS s) (extT t a b) (insertNone (symmDiff W {b})) J)
    (h1 : Sum.inr true ∈ J) (h2 : Sum.inr false ∉ J) : IsJoin s t W J.toLeft := by
  intro v
  have h := hJ (some v)
  rw [ext_deg_some, some_mem_insertNone] at h
  simp only [h1, h2, if_true, if_false, add_zero] at h
  exact toggle_iff _ W b v h

/-- Deleting the new edge to `a` leaves a `(W ∆ {b}) ∆ {a}`-join of the old graph. -/
theorem ext_join_left_false (s t : E → V) (a b : V) (W : Finset V) (J : Finset (E ⊕ Bool))
    (hJ : IsJoin (extS s) (extT t a b) (insertNone (symmDiff W {b})) J)
    (h1 : Sum.inr true ∉ J) (h2 : Sum.inr false ∈ J) :
    IsJoin s t (symmDiff (symmDiff W {b}) {a}) J.toLeft := by
  intro v
  have h := hJ (some v)
  rw [ext_deg_some, some_mem_insertNone] at h
  simp only [h1, h2, if_true, if_false, zero_add] at h
  exact toggle_iff' _ (symmDiff W {b}) a v h

/-- **Two-parity lemma (HERETIC T031, Theorem 1, "only if"), with Edmonds–Johnson for `G⁺` as a hypothesis.**
Let `z ≥ 0` be `a`–`b` feasible: `z(δ(S)) ≥ 1` if `S` separates `a` from `b`, and `z(δ(S)) ≥ 2` for every other
nonempty proper `S`.  Then for every `W` of even size, `z ≥ y₁ + y₂` where `y₁` dominates a convex combination of
`W`-joins and `y₂` dominates a convex combination of `(W ∆ {b}) ∆ {a}`-joins.  (For `a = b` this is Wolsey's lemma:
`z/2` is in the dominant of the `W`-joins.) -/
theorem two_parity (s t : E → V) (a b : V) (z : E → ℚ) (hz : ∀ e, 0 ≤ z e)
    (h1 : ∀ S : Finset V, (a ∈ S ↔ b ∉ S) → 1 ≤ ∑ f with Crosses s t S f, z f)
    (h2 : ∀ S : Finset V, S.Nonempty → S ≠ univ → (a ∈ S ↔ b ∈ S) → 2 ≤ ∑ f with Crosses s t S f, z f)
    (W : Finset V) (hW : Even #W)
    (EJ : EdmondsJohnsonAt (extS s) (extT t a b) (insertNone (symmDiff W {b})) (extY z)) :
    ∃ y₁ y₂ : E → ℚ, InJoinDominant s t W y₁ ∧
      InJoinDominant s t (symmDiff (symmDiff W {b}) {a}) y₂ ∧ ∀ e, y₁ e + y₂ e ≤ z e := by
  have hy0 : ∀ f, 0 ≤ extY z f := by
    rintro (e | i)
    · simp only [extY, Sum.elim_inl]; have := hz e; linarith
    · simp [extY]
  obtain ⟨ι, _, lam, J, hlam, hsum, hjoin, hdom⟩ :=
    EJ hy0 (fun S hS => ext_cut_ge s t a b z hz h1 h2 W hW S hS)
  have hone : ∀ i, lam i ≠ 0 →
      (Sum.inr true ∈ J i ∧ Sum.inr false ∉ J i) ∨ (Sum.inr true ∉ J i ∧ Sum.inr false ∈ J i) :=
    fun i hi => ext_join_one s t a b _ (J i) (hjoin i hi)
  -- the two classes have weight exactly 1/2 each
  have hT : ∑ i, (if Sum.inr true ∈ J i then lam i else 0) ≤ 1 / 2 := by
    simpa [extY] using hdom (Sum.inr true)
  have hF : ∑ i, (if Sum.inr false ∈ J i then lam i else 0) ≤ 1 / 2 := by
    simpa [extY] using hdom (Sum.inr false)
  have hTF : ∑ i, (if Sum.inr true ∈ J i then lam i else 0)
      + ∑ i, (if Sum.inr false ∈ J i then lam i else 0) = 1 := by
    rw [← Finset.sum_add_distrib, ← hsum]
    refine Finset.sum_congr rfl fun i _ => ?_
    by_cases hi : lam i = 0
    · simp [hi]
    · rcases hone i hi with ⟨h, h'⟩ | ⟨h, h'⟩ <;> simp [h, h']
  have hT' : ∑ i, (if Sum.inr true ∈ J i then lam i else 0) = 1 / 2 := by linarith
  have hF' : ∑ i, (if Sum.inr false ∈ J i then lam i else 0) = 1 / 2 := by linarith
  refine ⟨fun e => ∑ i, (if e ∈ (J i).toLeft then (if Sum.inr true ∈ J i then 2 * lam i else 0) else 0),
    fun e => ∑ i, (if e ∈ (J i).toLeft then (if Sum.inr false ∈ J i then 2 * lam i else 0) else 0),
    ⟨ι, inferInstance, fun i => if Sum.inr true ∈ J i then 2 * lam i else 0, fun i => (J i).toLeft,
      ?_, ?_, ?_, fun e => le_refl _⟩,
    ⟨ι, inferInstance, fun i => if Sum.inr false ∈ J i then 2 * lam i else 0, fun i => (J i).toLeft,
      ?_, ?_, ?_, fun e => le_refl _⟩, ?_⟩
  · intro i; have := hlam i
    show 0 ≤ (if Sum.inr true ∈ J i then 2 * lam i else 0)
    split_ifs <;> linarith
  · have : ∀ i, (if Sum.inr true ∈ J i then 2 * lam i else 0)
        = 2 * (if Sum.inr true ∈ J i then lam i else 0) := fun i => by split_ifs <;> simp
    simp_rw [this]; rw [← Finset.mul_sum, hT']; norm_num
  · intro i hi
    replace hi : (if Sum.inr true ∈ J i then 2 * lam i else 0) ≠ 0 := hi
    have hi' : lam i ≠ 0 := fun h0 => hi (by simp [h0])
    have hin : Sum.inr true ∈ J i := by by_contra hcon; exact hi (by simp [hcon])
    rcases hone i hi' with ⟨_, h'⟩ | ⟨h, _⟩
    · exact ext_join_left_true s t a b W (J i) (hjoin i hi') hin h'
    · exact absurd hin h
  · intro i; have := hlam i
    show 0 ≤ (if Sum.inr false ∈ J i then 2 * lam i else 0)
    split_ifs <;> linarith
  · have : ∀ i, (if Sum.inr false ∈ J i then 2 * lam i else 0)
        = 2 * (if Sum.inr false ∈ J i then lam i else 0) := fun i => by split_ifs <;> simp
    simp_rw [this]; rw [← Finset.mul_sum, hF']; norm_num
  · intro i hi
    replace hi : (if Sum.inr false ∈ J i then 2 * lam i else 0) ≠ 0 := hi
    have hi' : lam i ≠ 0 := fun h0 => hi (by simp [h0])
    have hin : Sum.inr false ∈ J i := by by_contra hcon; exact hi (by simp [hcon])
    rcases hone i hi' with ⟨h, h'⟩ | ⟨h, _⟩
    · exact absurd hin h'
    · exact ext_join_left_false s t a b W (J i) (hjoin i hi') h hin
  · intro e
    have hd := hdom (Sum.inl e)
    simp only [extY, Sum.elim_inl] at hd
    have key : (∑ i, (if e ∈ (J i).toLeft then (if Sum.inr true ∈ J i then 2 * lam i else 0) else 0))
        + (∑ i, (if e ∈ (J i).toLeft then (if Sum.inr false ∈ J i then 2 * lam i else 0) else 0))
        = 2 * ∑ i, (if Sum.inl e ∈ J i then lam i else 0) := by
      rw [← Finset.sum_add_distrib, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      by_cases he : Sum.inl e ∈ J i
      · by_cases hi : lam i = 0
        · simp [hi]
        · rcases hone i hi with ⟨h, h'⟩ | ⟨h, h'⟩ <;> simp [mem_toLeft, he, h, h']
      · simp [mem_toLeft, he]
    show _ + _ ≤ z e
    rw [key]; linarith

/-- A cheapest `W`-join costs at most `c·y` for every `y` that dominates a convex combination of `W`-joins. -/
theorem min_join_le (s t : E → V) (W : Finset V) (y c : E → ℚ) (hc : ∀ e, 0 ≤ c e)
    (hy : InJoinDominant s t W y) (J₀ : Finset E)
    (hmin : ∀ J, IsJoin s t W J → ∑ e ∈ J₀, c e ≤ ∑ e ∈ J, c e) :
    ∑ e ∈ J₀, c e ≤ ∑ e, c e * y e := by
  obtain ⟨ι, _, lam, J, hlam, hsum, hjoin, hdom⟩ := hy
  calc ∑ e ∈ J₀, c e = ∑ i, lam i * ∑ e ∈ J₀, c e := by rw [← Finset.sum_mul, hsum, one_mul]
    _ ≤ ∑ i, lam i * ∑ e ∈ J i, c e := by
        refine Finset.sum_le_sum fun i _ => ?_
        by_cases hi : lam i = 0
        · simp [hi]
        · exact mul_le_mul_of_nonneg_left (hmin (J i) (hjoin i hi)) (hlam i)
    _ = ∑ e, c e * ∑ i, (if e ∈ J i then lam i else 0) := by
        simp_rw [Finset.mul_sum]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun i _ => ?_
        have hx : ∀ x, c x * (if x ∈ J i then lam i else 0) = if x ∈ J i then lam i * c x else 0 :=
          fun x => by split_ifs <;> ring
        simp_rw [hx]
        rw [← Finset.sum_filter]
        congr 1
        ext; simp
    _ ≤ ∑ e, c e * y e := Finset.sum_le_sum fun e _ => mul_le_mul_of_nonneg_left (hdom e) (hc e)

/-- **Hoogeveen path + Christofides tour on one tree (HERETIC T031, Theorem 2, accounting), with Edmonds–Johnson
for `G⁺` as a hypothesis.**  `z ≥ 0` is `a`–`b` feasible, `c ≥ 0`, `T` an edge set with `c(T) ≤ c·z` (a minimum
spanning tree), `W` a vertex set of even size (the odd-degree vertices of `T`), `J_C` at most as expensive as
every `W`-join and `J_P` at most as expensive as every `(W ∆ {b}) ∆ {a}`-join.  Then
`(c(T) + c(J_P)) + (c(T) + c(J_C)) ≤ 3 · c·z`. -/
theorem path_plus_tour_le (s t : E → V) (a b : V) (z c : E → ℚ) (hz : ∀ e, 0 ≤ z e) (hc : ∀ e, 0 ≤ c e)
    (h1 : ∀ S : Finset V, (a ∈ S ↔ b ∉ S) → 1 ≤ ∑ f with Crosses s t S f, z f)
    (h2 : ∀ S : Finset V, S.Nonempty → S ≠ univ → (a ∈ S ↔ b ∈ S) → 2 ≤ ∑ f with Crosses s t S f, z f)
    (W : Finset V) (hW : Even #W)
    (EJ : EdmondsJohnsonAt (extS s) (extT t a b) (insertNone (symmDiff W {b})) (extY z))
    (T JC JP : Finset E) (hT : ∑ e ∈ T, c e ≤ ∑ e, c e * z e)
    (hJC : ∀ J, IsJoin s t W J → ∑ e ∈ JC, c e ≤ ∑ e ∈ J, c e)
    (hJP : ∀ J, IsJoin s t (symmDiff (symmDiff W {b}) {a}) J → ∑ e ∈ JP, c e ≤ ∑ e ∈ J, c e) :
    (∑ e ∈ T, c e + ∑ e ∈ JP, c e) + (∑ e ∈ T, c e + ∑ e ∈ JC, c e) ≤ 3 * ∑ e, c e * z e := by
  obtain ⟨y₁, y₂, hy1, hy2, hle⟩ := two_parity s t a b z hz h1 h2 W hW EJ
  have hC := min_join_le s t W y₁ c hc hy1 JC hJC
  have hP := min_join_le s t _ y₂ c hc hy2 JP hJP
  have hsum : ∑ e, c e * y₁ e + ∑ e, c e * y₂ e ≤ ∑ e, c e * z e := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_le_sum fun e _ => ?_
    rw [← mul_add]; exact mul_le_mul_of_nonneg_left (hle e) (hc e)
  linarith

end TwoParity

end Ouroboros.TSP
