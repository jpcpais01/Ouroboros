import Mathlib

/-!
# Lemma U (INTUITIONIST T012): the unbiased cotree join, as linear algebra over `ZMod 2`

Session 20261211-tsp.  Two layers.

* **Abstract layer.**  `Z` an additive subgroup of `E → ZMod 2` (a family of edge sets closed under symmetric
  difference).  If some member of `Z` contains `e`, exactly half of the members of `Z` contain `e`
  (`two_mul_card_mem_eq_one`); hence the double count `two_mul_sum_card_eq_one`.

* **Graph layer.**  A finite multigraph is given by `s t : E → V` (the two ends of each edge; loops and parallel
  edges allowed).  For `K : Finset E`, `cycleSpace s t K` is the set of `z : E → ZMod 2` supported in `K` with even
  degree at every vertex (the even subgraphs of `(V, K)`).  `IsBridge s t K e` says `e ∈ K` and some vertex set `S`
  is crossed by `e` and by no other edge of `K` (i.e. `e` is a cut edge of `(V, K)`).
  `isBridge_iff_forall_cycleSpace` : `e` is a bridge of `K` iff no even subgraph of `K` contains `e`.
  `lemmaU_edge`, `lemmaU_removed`, `lemmaU_kept` : the formulas of Lemma U for an arbitrary edge set `D`.
  `lemmaU_hit` : for a 4-edge cut `D = δ(S)` with an edge outside `K`: `Pr[|F ∩ δ(S)| = 2] = 1 - (t_S + β_S)/4`.

Nothing here assumes that `E \ K` is a spanning tree or that the graph is 4-regular: the formula
`E|F ∩ D| = (|D| + t_D + β_D)/2` holds for every edge set `D` (`t_D = |D \ K|`, `β_D` = number of bridges of `K` in
`D`), and `lemmaU_hit` needs only `|δ(S)| = 4` and `δ(S) ⊄ K`.  What is NOT formalized: that `F = E \ R` is a
*tour* (connected spanning Eulerian) when `E \ K` is a spanning tree of a 4-regular graph; this is the one-line
remark "`F ⊇ T` and `R` is even" of T012 and is not needed for the identities.
-/

open Finset

namespace Ouroboros.TSP

open Classical in
/-- An element of `ZMod 2` is `0` or `1`. -/
theorem zmod2_eq_zero_or_one (a : ZMod 2) : a = 0 ∨ a = 1 := by
  revert a; decide

theorem zmod2_add_self (a : ZMod 2) : a + a = 0 := by
  revert a; decide

section Abstract

variable {E : Type*} [Fintype E] [DecidableEq E]

open Classical in
/-- Translation by a member `c ∋ e` of `Z` pairs the members of `Z` containing `e` with those avoiding `e`. -/
theorem card_mem_eq_one_eq_card_mem_eq_zero (Z : AddSubgroup (E → ZMod 2)) (e : E)
    {c : E → ZMod 2} (hc : c ∈ Z) (hce : c e = 1) :
    #{z : E → ZMod 2 | z ∈ Z ∧ z e = 1} = #{z : E → ZMod 2 | z ∈ Z ∧ z e = 0} := by
  have hcc : ∀ z : E → ZMod 2, z + c + c = z := by
    intro z; funext f; simp [add_assoc, zmod2_add_self]
  refine Finset.card_bij' (fun z _ => z + c) (fun z _ => z + c) ?_ ?_ ?_ ?_
  · intro z hz
    simp only [mem_filter, mem_univ, true_and] at hz ⊢
    refine ⟨Z.add_mem hz.1 hc, ?_⟩
    simp [hz.2, hce, zmod2_add_self]
  · intro z hz
    simp only [mem_filter, mem_univ, true_and] at hz ⊢
    refine ⟨Z.add_mem hz.1 hc, ?_⟩
    simp [hz.2, hce]
  · intro z _; exact hcc z
  · intro z _; exact hcc z

open Classical in
/-- **Half lemma.** If some member of the subgroup `Z ≤ (E → ZMod 2)` contains `e`, then exactly half of the members
of `Z` contain `e`. -/
theorem two_mul_card_mem_eq_one (Z : AddSubgroup (E → ZMod 2)) (e : E)
    {c : E → ZMod 2} (hc : c ∈ Z) (hce : c e = 1) :
    2 * #{z : E → ZMod 2 | z ∈ Z ∧ z e = 1} = #{z : E → ZMod 2 | z ∈ Z} := by
  have h := card_mem_eq_one_eq_card_mem_eq_zero Z e hc hce
  have hsplit : #{z : E → ZMod 2 | z ∈ Z}
      = #{z : E → ZMod 2 | z ∈ Z ∧ z e = 1} + #{z : E → ZMod 2 | z ∈ Z ∧ z e = 0} := by
    rw [← Finset.card_union_of_disjoint]
    · congr 1
      ext z
      simp only [mem_filter, mem_univ, true_and, mem_union]
      constructor
      · intro hz
        rcases zmod2_eq_zero_or_one (z e) with h0 | h1
        · exact Or.inr ⟨hz, h0⟩
        · exact Or.inl ⟨hz, h1⟩
      · rintro (h | h) <;> exact h.1
    · rw [Finset.disjoint_left]
      intro z hz1 hz0
      simp only [mem_filter, mem_univ, true_and] at hz1 hz0
      have : (1 : ZMod 2) = 0 := hz1.2.symm.trans hz0.2
      exact absurd this (by decide)
  omega

open Classical in
/-- If no member of `Z` contains `e`, the count is zero. -/
theorem card_mem_eq_one_eq_zero (Z : AddSubgroup (E → ZMod 2)) (e : E)
    (h : ¬ ∃ c ∈ Z, c e = 1) :
    #{z : E → ZMod 2 | z ∈ Z ∧ z e = 1} = 0 := by
  rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
  intro z _ hz
  exact h ⟨z, hz.1, hz.2⟩

open Classical in
/-- **Expectation form.** For `R` uniform on the subgroup `Z` and any edge set `D`:
`2 · ∑_{R ∈ Z} |R ∩ D| = |Z| · #{f ∈ D : some member of Z contains f}`,
i.e. `E|R ∩ D| = ½ · #{f ∈ D : f is not identically 0 on Z}`. -/
theorem two_mul_sum_card_eq_one (Z : AddSubgroup (E → ZMod 2)) (D : Finset E) :
    2 * ∑ z ∈ ({z : E → ZMod 2 | z ∈ Z} : Finset (E → ZMod 2)), #{f ∈ D | z f = 1}
      = #{z : E → ZMod 2 | z ∈ Z} * #{f ∈ D | ∃ c ∈ Z, c f = 1} := by
  have h1 : ∑ z ∈ ({z : E → ZMod 2 | z ∈ Z} : Finset (E → ZMod 2)), #{f ∈ D | z f = 1}
      = ∑ f ∈ D, #{z : E → ZMod 2 | z ∈ Z ∧ z f = 1} := by
    simp_rw [Finset.card_filter]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun f _ => ?_
    rw [Finset.sum_filter]
    refine Finset.sum_congr rfl fun z _ => ?_
    by_cases hz : z ∈ Z <;> simp [hz]
  have h2 : #{f ∈ D | ∃ c ∈ Z, c f = 1} = ∑ f ∈ D, if (∃ c ∈ Z, c f = 1) then 1 else 0 :=
    Finset.card_filter _ _
  rw [h1, h2, Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun f _ => ?_
  by_cases hf : ∃ c ∈ Z, c f = 1
  · obtain ⟨c, hc, hcf⟩ := hf
    have hex : ∃ c ∈ Z, c f = 1 := ⟨c, hc, hcf⟩
    simp only [two_mul_card_mem_eq_one Z f hc hcf, hex, ↓reduceIte, mul_one]
  · simp only [card_mem_eq_one_eq_zero Z f hf, hf, ↓reduceIte, mul_zero]

end Abstract

section Graph

variable {V E : Type*} [Fintype V] [Fintype E] [DecidableEq V] [DecidableEq E]

/-- Incidence number mod 2 of the edge `f` (with ends `s f`, `t f`) at the vertex `v`; a loop counts `1 + 1 = 0`. -/
def inc (s t : E → V) (f : E) (v : V) : ZMod 2 :=
  (if s f = v then 1 else 0) + (if t f = v then 1 else 0)

/-- The edge `f` crosses the vertex set `S`: exactly one of its two ends is in `S`. -/
def Crosses (s t : E → V) (S : Finset V) (f : E) : Prop := ¬ (s f ∈ S ↔ t f ∈ S)

instance (s t : E → V) (S : Finset V) (f : E) : Decidable (Crosses s t S f) := by
  unfold Crosses; infer_instance

/-- `e` is a bridge (cut edge) of the multigraph `(V, K)`: `e ∈ K` and some vertex set is crossed by `e` and by no
other edge of `K`. -/
def IsBridge (s t : E → V) (K : Finset E) (e : E) : Prop :=
  e ∈ K ∧ ∃ S : Finset V, ∀ f ∈ K, (Crosses s t S f ↔ f = e)

/-- The cycle space over `ZMod 2` of the multigraph `(V, K)`: edge vectors supported in `K` with even degree at
every vertex (indicator vectors of even subgraphs of `K`). -/
def cycleSpace (s t : E → V) (K : Finset E) : Submodule (ZMod 2) (E → ZMod 2) where
  carrier := {z | (∀ f, f ∉ K → z f = 0) ∧ ∀ v, ∑ f, z f * inc s t f v = 0}
  add_mem' := by
    rintro a b ⟨ha1, ha2⟩ ⟨hb1, hb2⟩
    refine ⟨fun f hf => by simp [ha1 f hf, hb1 f hf], fun v => ?_⟩
    simp only [Pi.add_apply, add_mul, Finset.sum_add_distrib, ha2 v, hb2 v, add_zero]
  zero_mem' := ⟨fun _ _ => rfl, fun v => by simp⟩
  smul_mem' := by
    rintro c a ⟨ha1, ha2⟩
    refine ⟨fun f hf => by simp [ha1 f hf], fun v => ?_⟩
    simp only [Pi.smul_apply, smul_eq_mul, mul_assoc, ← Finset.mul_sum, ha2 v, mul_zero]

theorem mem_cycleSpace (s t : E → V) (K : Finset E) (z : E → ZMod 2) :
    z ∈ cycleSpace s t K ↔ (∀ f, f ∉ K → z f = 0) ∧ ∀ v, ∑ f, z f * inc s t f v = 0 := Iff.rfl

/-- Summing incidences over a vertex set gives the crossing indicator (mod 2). -/
theorem sum_inc (s t : E → V) (S : Finset V) (f : E) :
    ∑ v ∈ S, inc s t f v = if Crosses s t S f then 1 else 0 := by
  unfold inc Crosses
  rw [Finset.sum_add_distrib, Finset.sum_ite_eq, Finset.sum_ite_eq]
  by_cases h1 : s f ∈ S <;> by_cases h2 : t f ∈ S <;> simp [h1, h2] <;> decide

/-- Parity of an even subgraph on a cut: `∑_{f crossing S} z f = 0` for `z` in the cycle space. -/
theorem sum_crossing_eq_zero (s t : E → V) (K : Finset E) {z : E → ZMod 2} (hz : z ∈ cycleSpace s t K)
    (S : Finset V) : ∑ f, z f * (if Crosses s t S f then 1 else 0) = 0 := by
  have h : ∑ v ∈ S, ∑ f, z f * inc s t f v = 0 := Finset.sum_eq_zero fun v _ => hz.2 v
  rw [Finset.sum_comm] at h
  refine Eq.trans (Finset.sum_congr rfl fun f _ => ?_) h
  rw [← Finset.mul_sum, sum_inc]

/-- A bridge of `K` lies in no even subgraph of `K`. -/
theorem IsBridge.forall_cycleSpace {s t : E → V} {K : Finset E} {e : E} (hb : IsBridge s t K e)
    {z : E → ZMod 2} (hz : z ∈ cycleSpace s t K) : z e = 0 := by
  obtain ⟨heK, S, hS⟩ := hb
  have h := sum_crossing_eq_zero s t K hz S
  rw [Finset.sum_eq_single e] at h
  · have hc : Crosses s t S e := (hS e heK).2 rfl
    simpa [hc] using h
  · intro f _ hfe
    by_cases hfK : f ∈ K
    · have : ¬ Crosses s t S f := fun hc => hfe ((hS f hfK).1 hc)
      simp [this]
    · simp [hz.1 f hfK]
  · intro h; exact absurd (Finset.mem_univ e) h

/-- The functional "degree of `z` at `v`, mod 2". -/
def degFunctional (s t : E → V) (v : V) : Module.Dual (ZMod 2) (E → ZMod 2) :=
  ∑ f, inc s t f v • (LinearMap.proj f : (E → ZMod 2) →ₗ[ZMod 2] ZMod 2)

theorem degFunctional_apply (s t : E → V) (v : V) (z : E → ZMod 2) :
    degFunctional s t v z = ∑ f, z f * inc s t f v := by
  simp [degFunctional, LinearMap.sum_apply, mul_comm]

/-- The span of the degree functionals and of the coordinates outside `K`. -/
def cutFunctionals (s t : E → V) (K : Finset E) : Submodule (ZMod 2) (Module.Dual (ZMod 2) (E → ZMod 2)) :=
  Submodule.span (ZMod 2) (Set.range (degFunctional s t)) ⊔
    Submodule.span (ZMod 2) ((fun f => (LinearMap.proj f : (E → ZMod 2) →ₗ[ZMod 2] ZMod 2)) '' {f | f ∉ K})

theorem cycleSpace_eq_dualCoannihilator (s t : E → V) (K : Finset E) :
    cycleSpace s t K = (cutFunctionals s t K).dualCoannihilator := by
  ext z
  rw [Submodule.mem_dualCoannihilator, mem_cycleSpace]
  constructor
  · rintro ⟨h1, h2⟩ φ hφ
    unfold cutFunctionals at hφ
    rw [Submodule.mem_sup] at hφ
    obtain ⟨a, ha, b, hb, rfl⟩ := hφ
    have ha0 : a z = 0 := by
      induction ha using Submodule.span_induction with
      | mem x hx => obtain ⟨v, rfl⟩ := hx; rw [degFunctional_apply]; exact h2 v
      | zero => rfl
      | add x y _ _ hx hy => simp [hx, hy]
      | smul c x _ hx => simp [hx]
    have hb0 : b z = 0 := by
      induction hb using Submodule.span_induction with
      | mem x hx => obtain ⟨f, hf, rfl⟩ := hx; exact h1 f hf
      | zero => rfl
      | add x y _ _ hx hy => simp [hx, hy]
      | smul c x _ hx => simp [hx]
    simp [ha0, hb0]
  · intro h
    refine ⟨fun f hf => ?_, fun v => ?_⟩
    · exact h _ (Submodule.mem_sup_right (Submodule.subset_span ⟨f, hf, rfl⟩))
    · rw [← degFunctional_apply]
      exact h _ (Submodule.mem_sup_left (Submodule.subset_span ⟨v, rfl⟩))

/-- **Bridges are exactly the edges in no even subgraph.** For `e ∈ K`: `e` is a bridge of `(V, K)` iff every
element of the cycle space of `K` vanishes at `e`.  (`←` is orthogonal duality over the field `ZMod 2`.) -/
theorem isBridge_iff_forall_cycleSpace (s t : E → V) (K : Finset E) {e : E} (he : e ∈ K) :
    IsBridge s t K e ↔ ∀ z ∈ cycleSpace s t K, z e = 0 := by
  constructor
  · intro hb z hz; exact hb.forall_cycleSpace hz
  · intro h
    refine ⟨he, ?_⟩
    have hmem : (LinearMap.proj e : (E → ZMod 2) →ₗ[ZMod 2] ZMod 2) ∈ cutFunctionals s t K := by
      rw [← Subspace.dualCoannihilator_dualAnnihilator_eq (W := cutFunctionals s t K),
        ← cycleSpace_eq_dualCoannihilator, Submodule.mem_dualAnnihilator]
      intro z hz; exact h z hz
    -- a functional in the span of the coordinates outside `K` vanishes on the basis vectors of edges in `K`
    have key : ∀ b ∈ Submodule.span (ZMod 2)
        ((fun f => (LinearMap.proj f : (E → ZMod 2) →ₗ[ZMod 2] ZMod 2)) '' {f | f ∉ K}),
        ∀ f ∈ K, b (Pi.single f 1) = 0 := by
      intro b hb f hf
      induction hb using Submodule.span_induction with
      | mem x hx =>
        obtain ⟨g, hg, rfl⟩ := hx
        have hgf : g ≠ f := fun hgf => hg (hgf ▸ hf)
        simp [hgf]
      | zero => rfl
      | add x y _ _ hx hy => simp [hx, hy]
      | smul c x _ hx => simp [hx]
    unfold cutFunctionals at hmem
    rw [Submodule.mem_sup] at hmem
    obtain ⟨a, ha, b, hb, hab⟩ := hmem
    rw [Submodule.mem_span_range_iff_exists_fun] at ha
    obtain ⟨c, rfl⟩ := ha
    have hb0 : ∀ f ∈ K, b (Pi.single f 1) = 0 := key b hb
    refine ⟨univ.filter fun v => c v = 1, fun f hf => ?_⟩
    have hval := congrArg (fun φ : Module.Dual (ZMod 2) (E → ZMod 2) => φ (Pi.single f 1)) hab
    simp only [LinearMap.add_apply, hb0 f hf, add_zero, LinearMap.sum_apply, LinearMap.smul_apply,
      degFunctional_apply, LinearMap.proj_apply, smul_eq_mul] at hval
    have hdeg : ∀ v, ∑ g, (Pi.single f (1 : ZMod 2) : E → ZMod 2) g * inc s t g v = inc s t f v := by
      intro v
      rw [Finset.sum_eq_single f]
      · simp
      · intro g _ hgf; simp [Pi.single_apply, hgf]
      · intro h; exact absurd (Finset.mem_univ f) h
    simp only [hdeg] at hval
    have hsum : ∑ v, c v * inc s t f v = ∑ v ∈ univ.filter (fun v => c v = 1), inc s t f v := by
      rw [Finset.sum_filter]
      refine Finset.sum_congr rfl fun v _ => ?_
      rcases zmod2_eq_zero_or_one (c v) with h0 | h1
      · simp [h0]
      · simp [h1]
    rw [hsum, sum_inc] at hval
    by_cases hc : Crosses s t (univ.filter fun v => c v = 1) f
    · simp only [hc, ↓reduceIte] at hval
      refine ⟨fun _ => ?_, fun _ => hc⟩
      by_contra hfe
      have hne : ¬ e = f := fun h => hfe h.symm
      simp only [Pi.single_apply, hne, ↓reduceIte] at hval
      exact absurd hval (by decide)
    · simp only [hc, ↓reduceIte] at hval
      refine ⟨fun h => absurd h hc, fun hfe => ?_⟩
      simp only [Pi.single_apply, hfe.symm, ↓reduceIte] at hval
      exact absurd hval.symm (by decide)

open Classical in
/-- **Lemma U, edge form.** If `e ∈ K` is not a bridge of `K`, exactly half of the even subgraphs of `K` contain `e`
(`Pr[e ∈ R] = 1/2` for `R` uniform on the cycle space of `K`). -/
theorem lemmaU_edge (s t : E → V) (K : Finset E) {e : E} (he : e ∈ K) (hnb : ¬ IsBridge s t K e) :
    2 * #{z : E → ZMod 2 | z ∈ cycleSpace s t K ∧ z e = 1} = #{z : E → ZMod 2 | z ∈ cycleSpace s t K} := by
  rw [isBridge_iff_forall_cycleSpace s t K he] at hnb
  push Not at hnb
  obtain ⟨c, hc, hce⟩ := hnb
  have hce1 : c e = 1 := (zmod2_eq_zero_or_one (c e)).resolve_left hce
  exact two_mul_card_mem_eq_one (cycleSpace s t K).toAddSubgroup e hc hce1

/-- For `f` any edge: some even subgraph of `K` contains `f` iff `f ∈ K` and `f` is not a bridge of `K`. -/
theorem exists_cycleSpace_eq_one_iff (s t : E → V) (K : Finset E) (f : E) :
    (∃ c ∈ cycleSpace s t K, c f = 1) ↔ f ∈ K ∧ ¬ IsBridge s t K f := by
  constructor
  · rintro ⟨c, hc, hcf⟩
    have hfK : f ∈ K := by
      by_contra hfK
      have := hc.1 f hfK
      rw [hcf] at this
      exact absurd this (by decide)
    refine ⟨hfK, fun hb => ?_⟩
    have := hb.forall_cycleSpace hc
    rw [hcf] at this
    exact absurd this (by decide)
  · rintro ⟨hfK, hnb⟩
    rw [isBridge_iff_forall_cycleSpace s t K hfK] at hnb
    push Not at hnb
    obtain ⟨c, hc, hcf⟩ := hnb
    exact ⟨c, hc, (zmod2_eq_zero_or_one (c f)).resolve_left hcf⟩

open Classical in
/-- **Lemma U, removed edges.** For `R` uniform on the cycle space of `K` and any edge set `D`:
`2 · ∑_R |R ∩ D| = |Z(K)| · #{f ∈ D ∩ K : f not a bridge of K}`, i.e.
`E|R ∩ D| = ½ · (number of non-bridge edges of K in D)`. -/
theorem lemmaU_removed (s t : E → V) (K D : Finset E) :
    2 * ∑ z ∈ ({z : E → ZMod 2 | z ∈ cycleSpace s t K} : Finset (E → ZMod 2)), #{f ∈ D | z f = 1}
      = #{z : E → ZMod 2 | z ∈ cycleSpace s t K} * #{f ∈ D | f ∈ K ∧ ¬ IsBridge s t K f} := by
  have h := two_mul_sum_card_eq_one (cycleSpace s t K).toAddSubgroup D
  simp only [Submodule.mem_toAddSubgroup] at h
  rw [h]
  congr 2
  ext f
  simp only [mem_filter, exists_cycleSpace_eq_one_iff]

open Classical in
/-- **Lemma U, kept edges (the tour side).** With `F = E \ R`, `R` uniform on the cycle space of `K`, and any edge
set `D`:  `2 · ∑_R |F ∩ D| = |Z(K)| · (|D| + |D \ K| + #{bridges of K in D})`, i.e.
`E|F ∩ D| = (|D| + t_D + β_D)/2`; for a 4-edge cut this is `2 + t_S/2 + β_S/2`. -/
theorem lemmaU_kept (s t : E → V) (K D : Finset E) :
    2 * ∑ z ∈ ({z : E → ZMod 2 | z ∈ cycleSpace s t K} : Finset (E → ZMod 2)), #{f ∈ D | z f = 0}
      = #{z : E → ZMod 2 | z ∈ cycleSpace s t K}
        * (#D + #{f ∈ D | f ∉ K} + #{f ∈ D | IsBridge s t K f}) := by
  have hrem := lemmaU_removed s t K D
  have hsplit : ∀ z : E → ZMod 2, #{f ∈ D | z f = 0} + #{f ∈ D | z f = 1} = #D := by
    intro z
    rw [← Finset.card_union_of_disjoint]
    · congr 1
      ext f
      simp only [mem_union, mem_filter]
      constructor
      · rintro (h | h) <;> exact h.1
      · intro hf
        rcases zmod2_eq_zero_or_one (z f) with h0 | h1
        · exact Or.inl ⟨hf, h0⟩
        · exact Or.inr ⟨hf, h1⟩
    · rw [Finset.disjoint_left]
      intro f h0 h1
      simp only [mem_filter] at h0 h1
      have : (0 : ZMod 2) = 1 := h0.2.symm.trans h1.2
      exact absurd this (by decide)
  have hsum : ∑ z ∈ ({z : E → ZMod 2 | z ∈ cycleSpace s t K} : Finset (E → ZMod 2)), #{f ∈ D | z f = 0}
      + ∑ z ∈ ({z : E → ZMod 2 | z ∈ cycleSpace s t K} : Finset (E → ZMod 2)), #{f ∈ D | z f = 1}
      = #{z : E → ZMod 2 | z ∈ cycleSpace s t K} * #D := by
    rw [← Finset.sum_add_distrib, Finset.sum_congr rfl fun z _ => hsplit z, Finset.sum_const, smul_eq_mul]
  have hD : #D = #{f ∈ D | f ∉ K} + #{f ∈ D | IsBridge s t K f} + #{f ∈ D | f ∈ K ∧ ¬ IsBridge s t K f} := by
    rw [← Finset.card_union_of_disjoint, ← Finset.card_union_of_disjoint]
    · congr 1
      ext f
      simp only [mem_union, mem_filter]
      constructor
      · intro hf
        by_cases hK : f ∈ K
        · by_cases hb : IsBridge s t K f
          · exact Or.inl (Or.inr ⟨hf, hb⟩)
          · exact Or.inr ⟨hf, hK, hb⟩
        · exact Or.inl (Or.inl ⟨hf, hK⟩)
      · rintro ((h | h) | h) <;> exact h.1
    · rw [Finset.disjoint_left]
      intro f h1 h2
      simp only [mem_union, mem_filter] at h1 h2
      rcases h1 with h1 | h1
      · exact h1.2 h2.2.1
      · exact h2.2.2 h1.2
    · rw [Finset.disjoint_left]
      intro f h1 h2
      simp only [mem_filter] at h1 h2
      exact h1.2 h2.2.1
  zify at hrem hsum hD ⊢
  rw [hD] at hsum ⊢
  linear_combination 2 * hsum - hrem

/-- Parity on a cut: an even subgraph of `K` uses an even number of the edges crossing `S`
(`D` = the set of edges crossing `S`). -/
theorem even_card_removed_cut (s t : E → V) (K : Finset E) {z : E → ZMod 2} (hz : z ∈ cycleSpace s t K)
    (S : Finset V) (D : Finset E) (hD : ∀ f, f ∈ D ↔ Crosses s t S f) : Even #{f ∈ D | z f = 1} := by
  have hpar := sum_crossing_eq_zero s t K hz S
  have h1 : ∑ f, z f * (if Crosses s t S f then 1 else 0) = ∑ f ∈ D, z f := by
    have hDf : D = univ.filter (fun f => Crosses s t S f) := by ext f; simp [hD]
    rw [hDf, Finset.sum_filter]
    exact Finset.sum_congr rfl fun f _ => by split_ifs <;> simp
  have h2 : ((#{f ∈ D | z f = 1} : ℕ) : ZMod 2) = ∑ f ∈ D, z f := by
    rw [Finset.card_filter, Nat.cast_sum]
    refine Finset.sum_congr rfl fun f _ => ?_
    rcases zmod2_eq_zero_or_one (z f) with h | h <;> simp [h]
  rw [← ZMod.natCast_eq_zero_iff_even, h2, ← h1, hpar]

open Classical in
/-- **Lemma U, hit probability (T012), for an actual multigraph.**  Let `D = δ(S)` be a cut with exactly four
edges, at least one of them outside `K` (true when `E \ K` contains a spanning tree and `S` is proper).  For `R`
uniform on the cycle space of `K` and `F = E \ R`, say `R` *hits* the cut when `|F ∩ δ(S)| = 2`.  Then
`4 · #{R hitting} + |Z(K)| · (t_S + β_S) = 4 · |Z(K)|`, i.e. `Pr[R hits δ(S)] = 1 - (t_S + β_S)/4`, where
`t_S = |δ(S) \ K|` and `β_S` = number of bridges of `K` in `δ(S)`. -/
theorem lemmaU_hit (s t : E → V) (K : Finset E) (S : Finset V) (D : Finset E)
    (hD : ∀ f, f ∈ D ↔ Crosses s t S f) (h4 : #D = 4) (hT : ∃ f ∈ D, f ∉ K) :
    4 * #{z : E → ZMod 2 | z ∈ cycleSpace s t K ∧ #{f ∈ D | z f = 0} = 2}
      + #{z : E → ZMod 2 | z ∈ cycleSpace s t K} * (#{f ∈ D | f ∉ K} + #{f ∈ D | IsBridge s t K f})
      = 4 * #{z : E → ZMod 2 | z ∈ cycleSpace s t K} := by
  have hkept := lemmaU_kept s t K D
  obtain ⟨f0, hf0D, hf0K⟩ := hT
  -- pointwise: for `z` in the cycle space, `kept z ∈ {2, 4}`
  have hpt : ∀ z ∈ ({z : E → ZMod 2 | z ∈ cycleSpace s t K} : Finset (E → ZMod 2)),
      #{f ∈ D | z f = 0} + 2 * (if #{f ∈ D | z f = 0} = 2 then 1 else 0) = 4 := by
    intro z hz
    simp only [mem_filter, mem_univ, true_and] at hz
    have hev := even_card_removed_cut s t K hz S D hD
    have hsplit : #{f ∈ D | z f = 0} + #{f ∈ D | z f = 1} = 4 := by
      rw [← h4, ← Finset.card_union_of_disjoint]
      · congr 1
        ext f
        simp only [mem_union, mem_filter]
        constructor
        · rintro (h | h) <;> exact h.1
        · intro hf
          rcases zmod2_eq_zero_or_one (z f) with h0 | h1
          · exact Or.inl ⟨hf, h0⟩
          · exact Or.inr ⟨hf, h1⟩
      · rw [Finset.disjoint_left]
        intro f h0 h1
        simp only [mem_filter] at h0 h1
        have : (0 : ZMod 2) = 1 := h0.2.symm.trans h1.2
        exact absurd this (by decide)
    have hpos : 0 < #{f ∈ D | z f = 0} :=
      Finset.card_pos.mpr ⟨f0, by simp only [mem_filter]; exact ⟨hf0D, hz.1 f0 hf0K⟩⟩
    obtain ⟨r, hr⟩ := hev
    split_ifs with h2 <;> omega
  have hsum : ∑ z ∈ ({z : E → ZMod 2 | z ∈ cycleSpace s t K} : Finset (E → ZMod 2)), #{f ∈ D | z f = 0}
      + 2 * #{z : E → ZMod 2 | z ∈ cycleSpace s t K ∧ #{f ∈ D | z f = 0} = 2}
      = 4 * #{z : E → ZMod 2 | z ∈ cycleSpace s t K} := by
    have hcard : #{z : E → ZMod 2 | z ∈ cycleSpace s t K ∧ #{f ∈ D | z f = 0} = 2}
        = ∑ z ∈ ({z : E → ZMod 2 | z ∈ cycleSpace s t K} : Finset (E → ZMod 2)),
            (if #{f ∈ D | z f = 0} = 2 then 1 else 0) := by
      rw [← Finset.card_filter, Finset.filter_filter]
    rw [hcard, Finset.mul_sum, ← Finset.sum_add_distrib, Finset.sum_congr rfl hpt, Finset.sum_const,
      smul_eq_mul, mul_comm]
  rw [h4] at hkept
  zify at hkept hsum ⊢
  linear_combination 2 * hsum - hkept

end Graph

end Ouroboros.TSP
