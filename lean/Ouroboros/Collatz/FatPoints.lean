import Mathlib
import Ouroboros.Collatz.Basins

/-!
# Fat points: the anatomy of a failure of (N)

Session 20261209-collatz-ii, HERETIC (T024; scripts named heretic_T023_*).

`(N)` is the statement `δ(B(a)) → 0` as `a → ∞` (visit densities of single points vanish).
For `ε > 0` let `A_ε = {a | ε ≤ δ(B(a))}` (the `ε`-fat points). For any density `δ` which is
monotone, `≥ 0`, `≤ 1` and superadditive on disjoint pairs (e.g. the natural LOWER density):

* `basin_disjoint_of_incomparable` : orbit-incomparable points have disjoint backward trees.
* `antichain_card_mul_le`          : an antichain of `ε`-fat points has at most `1/ε` elements.
* `fat_ray_of_infinite`            : (König) a non-periodic `p` whose tree meets a
  forward-closed `S` in an infinite set starts an injective backward ray inside `S`.
* `fat_trichotomy`                 : if `A_ε` is infinite, then either an `ε`-fat point has an
  infinite (= divergent) orbit, or there is an injective backward ray of `ε`-fat points.
* `N_iff`                          : `(N) ⟺ ∀ ε>0, no divergent ε-fat orbit and no ε-fat ray`.
* `N_iff_of_P_lowerDensity`        : with the natural lower density and Mazur's (P),
  `(N) ⟺ (every orbit is finite) ∧ (no fat backward ray)`.

So (N) is not an "anti-concentration half" separate from divergence: under (P) it IS the
no-divergence statement, plus the purely backward statement "no fat ray".
-/

namespace Ouroboros.Collatz

open Filter Set Function

/-! ### Incomparable points have disjoint trees -/

theorem basin_disjoint_of_incomparable {a b : ℕ} (hab : a ∉ basin b) (hba : b ∉ basin a) :
    Disjoint (basin a) (basin b) := by
  rw [Set.disjoint_left]
  rintro m ⟨i, hi⟩ ⟨j, hj⟩
  rcases le_total i j with h | h
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
    rw [Nat.add_comm, Function.iterate_add_apply, hi] at hj
    exact hab ⟨d, hj⟩
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
    rw [Nat.add_comm, Function.iterate_add_apply, hj] at hi
    exact hba ⟨d, hi⟩

/-- Superadditivity over a finite antichain. -/
theorem sum_le_biUnion (δ : Set ℕ → ℝ) (h0 : 0 ≤ δ ∅)
    (hsup : ∀ S S' : Set ℕ, Disjoint S S' → δ S + δ S' ≤ δ (S ∪ S')) :
    ∀ F : Finset ℕ, (∀ a ∈ F, ∀ b ∈ F, a ≠ b → a ∉ basin b) →
      ∑ a ∈ F, δ (basin a) ≤ δ (⋃ a ∈ F, basin a) := by
  classical
  intro F
  induction F using Finset.induction_on with
  | empty => intro _; simpa using h0
  | insert c F hc ih =>
    intro hF
    rw [Finset.sum_insert hc, Finset.set_biUnion_insert]
    have hF' : ∀ a ∈ F, ∀ b ∈ F, a ≠ b → a ∉ basin b := fun a ha b hb hne =>
      hF a (Finset.mem_insert_of_mem ha) b (Finset.mem_insert_of_mem hb) hne
    have hdisj : Disjoint (basin c) (⋃ a ∈ F, basin a) := by
      rw [Set.disjoint_iUnion₂_right]
      intro a ha
      have hne : c ≠ a := fun h => hc (h ▸ ha)
      exact basin_disjoint_of_incomparable
        (hF c (Finset.mem_insert_self c F) a (Finset.mem_insert_of_mem ha) hne)
        (hF a (Finset.mem_insert_of_mem ha) c (Finset.mem_insert_self c F) hne.symm)
    have := hsup _ _ hdisj
    linarith [ih hF']

/-- **Width bound.** An antichain of `ε`-fat points has at most `1/ε` elements. -/
theorem antichain_card_mul_le (δ : Set ℕ → ℝ) (h0 : 0 ≤ δ ∅) (hle : ∀ S, δ S ≤ 1)
    (hsup : ∀ S S' : Set ℕ, Disjoint S S' → δ S + δ S' ≤ δ (S ∪ S')) {ε : ℝ}
    (F : Finset ℕ) (hF : ∀ a ∈ F, ∀ b ∈ F, a ≠ b → a ∉ basin b)
    (hfat : ∀ a ∈ F, ε ≤ δ (basin a)) : (F.card : ℝ) * ε ≤ 1 := by
  have h1 := sum_le_biUnion δ h0 hsup F hF
  have h2 : ∑ _a ∈ F, ε ≤ ∑ a ∈ F, δ (basin a) := Finset.sum_le_sum hfat
  simp only [Finset.sum_const, nsmul_eq_mul] at h2
  linarith [hle (⋃ a ∈ F, basin a)]

/-! ### Forward-closed sets and König's lemma on the backward tree -/

/-- A set closed under the forward map. -/
def FwdClosed (S : Set ℕ) : Prop := ∀ a ∈ S, T a ∈ S

lemma FwdClosed.iterate {S : Set ℕ} (hS : FwdClosed S) {m : ℕ} (hm : m ∈ S) :
    ∀ k, T^[k] m ∈ S := by
  intro k
  induction k with
  | zero => simpa using hm
  | succ k ih => rw [Function.iterate_succ_apply']; exact hS _ ih

lemma FwdClosed.mem_of_basin {S : Set ℕ} (hS : FwdClosed S) {m n : ℕ} (hm : m ∈ S)
    (hmn : m ∈ basin n) : n ∈ S := by
  obtain ⟨k, rfl⟩ := hmn
  exact hS.iterate hm k

/-- The `ε`-fat points are forward-closed, for any monotone `δ` (Craftsman's (M)). -/
lemma fwdClosed_fat (δ : Set ℕ → ℝ) (hmono : Monotone δ) (ε : ℝ) :
    FwdClosed {a | ε ≤ δ (basin a)} := fun a ha =>
  le_trans ha (hmono (basin_subset_T a))

/-- One König step: an infinite piece of a tree passes to some preimage. -/
lemma exists_pre_infinite {S : Set ℕ} {y : ℕ} (hy : (S ∩ basin y).Infinite) :
    ∃ n, T n = y ∧ (S ∩ basin n).Infinite := by
  by_contra h
  push Not at h
  apply hy
  have hfin : ((({2 * y, (2 * y - 1) / 3} : Set ℕ) ∩ {n | T n = y})).Finite :=
    (Set.toFinite _).inter_of_left _
  have hU : (({y} : Set ℕ) ∪ ⋃ n ∈ (({2 * y, (2 * y - 1) / 3} : Set ℕ) ∩ {n | T n = y}),
      S ∩ basin n).Finite :=
    (Set.finite_singleton y).union (hfin.biUnion fun n hn => h n hn.2)
  refine hU.subset ?_
  rintro m ⟨hmS, hm⟩
  rcases (mem_basin_iff m y).1 hm with rfl | ⟨n, hn, hmn⟩
  · exact Or.inl rfl
  · right
    have hn' : n = 2 * y ∨ n = (2 * y - 1) / 3 := by
      rcases (T_eq_iff n y).1 hn with h1 | h1 <;> omega
    simp only [Set.mem_iUnion]
    refine ⟨n, ⟨?_, hn⟩, hmS, hmn⟩
    rcases hn' with rfl | rfl
    · exact Or.inl rfl
    · exact Or.inr rfl

lemma periodic_T {y : ℕ} (h : Periodic y) : Periodic (T y) := by
  obtain ⟨k, hk, hky⟩ := h
  refine ⟨k, hk, ?_⟩
  rw [← Function.iterate_succ_apply, Function.iterate_succ_apply', hky]

lemma periodic_iterate {y : ℕ} (h : Periodic y) : ∀ j, Periodic (T^[j] y) := by
  intro j
  induction j with
  | zero => simpa using h
  | succ j ih => rw [Function.iterate_succ_apply']; exact periodic_T ih

/-- **König's lemma for fat sets.** If `p` is not periodic and `S` is forward-closed with
`S ∩ B(p)` infinite, there is an injective backward ray `p = x 0 ← x 1 ← x 2 ← ⋯` in `S`. -/
theorem fat_ray_of_infinite {S : Set ℕ} (hS : FwdClosed S) {p : ℕ} (hp : ¬ Periodic p)
    (hinf : (S ∩ basin p).Infinite) :
    ∃ x : ℕ → ℕ, x 0 = p ∧ Injective x ∧ ∀ i, T (x (i + 1)) = x i ∧ x i ∈ S := by
  have step : ∀ y : {y : ℕ // (S ∩ basin y).Infinite},
      ∃ n : {n : ℕ // (S ∩ basin n).Infinite}, T n.1 = y.1 := by
    rintro ⟨y, hy⟩
    obtain ⟨n, hn, hninf⟩ := exists_pre_infinite hy
    exact ⟨⟨n, hninf⟩, hn⟩
  choose f hf using step
  let x : ℕ → ℕ := fun i => (f^[i] ⟨p, hinf⟩).1
  have hx0 : x 0 = p := rfl
  have hxT : ∀ i, T (x (i + 1)) = x i := by
    intro i
    show T (f^[i + 1] ⟨p, hinf⟩).1 = (f^[i] ⟨p, hinf⟩).1
    rw [Function.iterate_succ_apply']
    exact hf _
  have hxS : ∀ i, x i ∈ S := by
    intro i
    obtain ⟨m, hmS, hm⟩ := (f^[i] ⟨p, hinf⟩).2.nonempty
    exact hS.mem_of_basin hmS hm
  -- `T^[d] (x (i+d)) = x i`
  have hback : ∀ d i, T^[d] (x (i + d)) = x i := by
    intro d
    induction d with
    | zero => intro i; rfl
    | succ d ih =>
      intro i
      rw [Function.iterate_succ_apply, show i + (d + 1) = (i + d) + 1 by omega, hxT]
      exact ih i
  have hnp : ∀ i, ¬ Periodic (x i) := by
    intro i hper
    have := periodic_iterate hper i
    rw [show x i = x (0 + i) by simp, hback i 0, hx0] at this
    exact hp this
  refine ⟨x, hx0, ?_, fun i => ⟨hxT i, hxS i⟩⟩
  intro i j hij
  by_contra hne
  rcases Nat.lt_or_gt_of_ne hne with h | h
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_lt h
    apply hnp (i + d + 1)
    refine ⟨d + 1, by omega, ?_⟩
    rw [show i + d + 1 = i + (d + 1) by omega, hback (d + 1) i]
    exact hij
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_lt h
    apply hnp (j + d + 1)
    refine ⟨d + 1, by omega, ?_⟩
    rw [show j + d + 1 = j + (d + 1) by omega, hback (d + 1) j]
    exact hij.symm

/-! ### The trichotomy -/

/-- The orbit of `n` (as a set). -/
def orbit (n : ℕ) : Set ℕ := Set.range fun k => T^[k] n

lemma mem_orbit_self (n : ℕ) : n ∈ orbit n := ⟨0, rfl⟩

/-- On a cycle, comparability is symmetric. -/
lemma periodic_mem_basin_symm {c f : ℕ} (hc : Periodic c) (hcf : c ∈ basin f) :
    f ∈ basin c := by
  obtain ⟨q, hq, hqc⟩ := hc
  obtain ⟨k, hk⟩ := hcf
  have hper : Function.IsPeriodicPt T (q * (k + 1)) c :=
    (show Function.IsPeriodicPt T q c from hqc).mul_const (k + 1)
  refine ⟨q * (k + 1) - k, ?_⟩
  rw [← hk, ← Function.iterate_add_apply,
    show q * (k + 1) - k + k = q * (k + 1) by
      have : k + 1 ≤ q * (k + 1) := Nat.le_mul_of_pos_left _ hq
      omega]
  exact hper

/-- **Trichotomy.** If infinitely many points are `ε`-fat (`ε > 0`), then either some
`ε`-fat point has an infinite orbit (a divergent orbit, all of whose points are `ε`-fat), or
there is an injective backward ray of `ε`-fat points. -/
theorem fat_trichotomy (δ : Set ℕ → ℝ) (hmono : Monotone δ) (h0 : 0 ≤ δ ∅)
    (hle : ∀ S, δ S ≤ 1) (hsup : ∀ S S' : Set ℕ, Disjoint S S' → δ S + δ S' ≤ δ (S ∪ S'))
    {ε : ℝ} (hε : 0 < ε) (hA : {a | ε ≤ δ (basin a)}.Infinite) :
    (∃ n, ε ≤ δ (basin n) ∧ (orbit n).Infinite) ∨
      (∃ x : ℕ → ℕ, Injective x ∧ ∀ i, T (x (i + 1)) = x i ∧ ε ≤ δ (basin (x i))) := by
  classical
  set A := {a | ε ≤ δ (basin a)} with hAdef
  have hAc : FwdClosed A := fwdClosed_fat δ hmono ε
  by_cases hdiv : ∃ n, ε ≤ δ (basin n) ∧ (orbit n).Infinite
  · exact Or.inl hdiv
  right
  push Not at hdiv
  have hfinorb : ∀ a ∈ A, (orbit a).Finite := fun a ha => hdiv a ha
  -- the periodic fat points form a finite set (width bound)
  set C := {c | c ∈ A ∧ Periodic c} with hCdef
  have hCfin : C.Finite := by
    by_contra hCinf
    have hCinf' : C.Infinite := hCinf
    -- antichains of every size inside `C`
    have key : ∀ N : ℕ, ∃ F : Finset ℕ, F.card = N ∧ (↑F ⊆ C) ∧
        (∀ a ∈ F, ∀ b ∈ F, a ≠ b → a ∉ basin b) := by
      intro N
      induction N with
      | zero => exact ⟨∅, by simp, by simp, by simp⟩
      | succ N ih =>
        obtain ⟨F, hFc, hFC, hFa⟩ := ih
        have hOF : (⋃ f ∈ F, orbit f).Finite :=
          (Finset.finite_toSet F).biUnion fun f hf => hfinorb f (hFC hf).1
        obtain ⟨c, hcC, hcO⟩ := (hCinf'.sdiff hOF).nonempty
        have hcF : c ∉ F := fun h => hcO (Set.mem_biUnion h (mem_orbit_self c))
        refine ⟨insert c F, by rw [Finset.card_insert_of_notMem hcF, hFc], ?_, ?_⟩
        · intro z hz
          rcases Finset.mem_insert.1 hz with rfl | hz
          · exact hcC
          · exact hFC hz
        · -- `f ∈ B(c)` would put `c` in the orbit of `f`
          have h1 : ∀ f ∈ F, f ∉ basin c := by
            rintro f hf ⟨k, hk⟩
            exact hcO (Set.mem_biUnion hf ⟨k, hk⟩)
          have h2 : ∀ f ∈ F, c ∉ basin f := fun f hf hcf =>
            h1 f hf (periodic_mem_basin_symm hcC.2 hcf)
          intro a ha b hb hab
          rcases Finset.mem_insert.1 ha with rfl | ha'
          · rcases Finset.mem_insert.1 hb with rfl | hb'
            · exact absurd rfl hab
            · exact h2 b hb'
          · rcases Finset.mem_insert.1 hb with rfl | hb'
            · exact h1 a ha'
            · exact hFa a ha' b hb' hab
    obtain ⟨N, hN⟩ := exists_nat_gt (1 / ε)
    obtain ⟨F, hFc, hFC, hFa⟩ := key N
    have := antichain_card_mul_le δ h0 hle hsup F hFa (fun a ha => (hFC ha).1)
    rw [hFc] at this
    have : (N : ℝ) ≤ 1 / ε := by rw [le_div_iff₀ hε]; exact this
    linarith
  -- entry points into the periodic part
  set P := {p | p ∈ A ∧ ¬ Periodic p ∧ T p ∈ C} with hPdef
  have hPfin : P.Finite := by
    have : P ⊆ ⋃ c ∈ C, ({2 * c, (2 * c - 1) / 3} : Set ℕ) := by
      rintro p ⟨_, _, hpC⟩
      refine Set.mem_biUnion hpC ?_
      rcases (T_eq_iff p (T p)).1 rfl with h | h
      · exact Or.inl h
      · exact Or.inr (by simp only [Set.mem_singleton_iff]; omega)
    exact (hCfin.biUnion fun c _ => Set.toFinite _).subset this
  -- every fat point is periodic or lies in the tree of an entry point
  have hcover : A ⊆ C ∪ ⋃ p ∈ P, A ∩ basin p := by
    intro a ha
    have hex : ∃ i, Periodic (T^[i] a) := by
      have hnotinj : ¬ Injective (fun k => T^[k] a) := fun hinj =>
        (Set.infinite_range_of_injective hinj) (hfinorb a ha)
      simp only [Injective, not_forall] at hnotinj
      obtain ⟨i, j, hij, hne⟩ := hnotinj
      rcases Nat.lt_or_gt_of_ne hne with h | h
      · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_lt h
        refine ⟨i, d + 1, by omega, ?_⟩
        rw [← Function.iterate_add_apply, show d + 1 + i = i + d + 1 by omega]
        exact hij.symm
      · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_lt h
        refine ⟨j, d + 1, by omega, ?_⟩
        rw [← Function.iterate_add_apply, show d + 1 + j = j + d + 1 by omega]
        exact hij
    let i₀ := Nat.find hex
    have hi₀ : Periodic (T^[i₀] a) := Nat.find_spec hex
    rcases Nat.eq_zero_or_pos i₀ with h | h
    · left
      refine ⟨ha, ?_⟩
      have := hi₀; rw [h] at this; simpa using this
    · right
      obtain ⟨j, hj⟩ : ∃ j, i₀ = j + 1 := ⟨i₀ - 1, by omega⟩
      have hjnp : ¬ Periodic (T^[j] a) := Nat.find_min hex (by omega)
      refine Set.mem_biUnion (x := T^[j] a) ⟨hAc.iterate ha j, hjnp, ?_⟩ ⟨ha, ⟨j, rfl⟩⟩
      refine ⟨hAc.iterate ha (j + 1) |> fun h => by
        rw [Function.iterate_succ_apply'] at h; exact h, ?_⟩
      have := hi₀; rw [hj, Function.iterate_succ_apply'] at this; exact this
  -- hence some entry point has infinitely many fat points in its tree
  have : ∃ p ∈ P, (A ∩ basin p).Infinite := by
    by_contra hno
    push Not at hno
    apply hA
    exact (hCfin.union (hPfin.biUnion fun p hp => hno p hp)).subset hcover
  obtain ⟨p, ⟨_, hpnp, _⟩, hpinf⟩ := this
  obtain ⟨x, -, hinj, hx⟩ := fat_ray_of_infinite hAc hpnp hpinf
  exact ⟨x, hinj, hx⟩

/-! ### (N) is equivalent to: no fat divergent orbit and no fat ray -/

/-- **(N) ⟺ no fat divergent orbit and no fat backward ray.** -/
theorem N_iff (δ : Set ℕ → ℝ) (hmono : Monotone δ) (hnn : ∀ S, 0 ≤ δ S)
    (hle : ∀ S, δ S ≤ 1) (hsup : ∀ S S' : Set ℕ, Disjoint S S' → δ S + δ S' ≤ δ (S ∪ S')) :
    Tendsto (fun a => δ (basin a)) atTop (nhds 0) ↔
      ∀ ε > 0, (¬ ∃ n, ε ≤ δ (basin n) ∧ (orbit n).Infinite) ∧
        (¬ ∃ x : ℕ → ℕ, Injective x ∧ ∀ i, T (x (i + 1)) = x i ∧ ε ≤ δ (basin (x i))) := by
  constructor
  · intro hT ε hε
    have hev : ∀ᶠ a in atTop, δ (basin a) < ε := (tendsto_order.1 hT).2 ε hε
    obtain ⟨M, hM⟩ := Filter.eventually_atTop.1 hev
    refine ⟨?_, ?_⟩
    · rintro ⟨n, hn, hinf⟩
      obtain ⟨z, ⟨k, rfl⟩, hz⟩ := hinf.exists_gt M
      have := hmono (basin_subset_iterate n k)
      linarith [hM _ hz.le]
    · rintro ⟨x, hinj, hx⟩
      obtain ⟨i, hi⟩ := Filter.eventually_atTop.1 (hinj.nat_tendsto_atTop.eventually_ge_atTop M)
      linarith [hM _ (hi i le_rfl), (hx i).2]
  · intro h
    refine tendsto_order.2 ⟨fun a ha => Eventually.of_forall fun b => lt_of_lt_of_le ha (hnn _),
      fun b hb => ?_⟩
    have hfin : {a | b ≤ δ (basin a)}.Finite := by
      by_contra hinf
      rcases fat_trichotomy δ hmono (hnn ∅) hle hsup hb hinf with h1 | h1
      · exact (h b hb).1 h1
      · exact (h b hb).2 h1
    obtain ⟨M, hM⟩ := hfin.bddAbove
    refine Filter.eventually_atTop.2 ⟨M + 1, fun a ha => ?_⟩
    by_contra hab
    have := hM (show a ∈ {a | b ≤ δ (basin a)} from le_of_not_gt hab)
    omega

/-! ### Instantiation: natural lower density -/

lemma cnt_union {S S' : Set ℕ} (h : Disjoint S S') (N : ℕ) :
    cnt (S ∪ S') N = cnt S N + cnt S' N := by
  classical
  unfold cnt
  rw [← add_div]
  congr 1
  rw [← Nat.cast_add]
  congr 1
  rw [← Finset.card_union_of_disjoint]
  · congr 1; ext x; simp only [Finset.mem_filter, Finset.mem_union, Set.mem_union]; tauto
  · rw [Finset.disjoint_filter]; intro x _ hx hx'; exact Set.disjoint_left.1 h hx hx'

theorem lowerDensity_mono : Monotone lowerDensity := by
  intro S S' h
  exact liminf_le_liminf (Eventually.of_forall (cnt_mono h)) (bdd_below S)
    (bdd_above S').isCoboundedUnder_ge

lemma lowerDensity_nonneg (S : Set ℕ) : 0 ≤ lowerDensity S :=
  le_liminf_of_le (bdd_above S).isCoboundedUnder_ge (Eventually.of_forall fun N => cnt_nonneg S N)

lemma lowerDensity_le_one (S : Set ℕ) : lowerDensity S ≤ 1 :=
  (lower_le_upper S).trans
    (limsup_le_of_le (bdd_below S).isCoboundedUnder_le (Eventually.of_forall fun N => cnt_le_one S N))

theorem lowerDensity_superadd (S S' : Set ℕ) (h : Disjoint S S') :
    lowerDensity S + lowerDensity S' ≤ lowerDensity (S ∪ S') := by
  unfold lowerDensity
  have : cnt (S ∪ S') = cnt S + cnt S' := funext fun N => cnt_union h N
  rw [this]
  exact le_liminf_add (bdd_below S) (bdd_above S) (bdd_below S') (bdd_above S').isCoboundedUnder_ge

/-- `(N)` in lower density ⟺ no fat divergent orbit and no fat backward ray. -/
theorem N_iff_lowerDensity :
    Tendsto (fun a => lowerDensity (basin a)) atTop (nhds 0) ↔
      ∀ ε > 0, (¬ ∃ n, ε ≤ lowerDensity (basin n) ∧ (orbit n).Infinite) ∧
        (¬ ∃ x : ℕ → ℕ, Injective x ∧ ∀ i, T (x (i + 1)) = x i ∧
          ε ≤ lowerDensity (basin (x i))) :=
  N_iff lowerDensity lowerDensity_mono lowerDensity_nonneg lowerDensity_le_one
    lowerDensity_superadd

lemma orbit_subset_shift (n k : ℕ) :
    orbit n ⊆ ((Finset.range k).image fun j => T^[j] n : Set ℕ) ∪ orbit (T^[k] n) := by
  rintro z ⟨j, rfl⟩
  rcases lt_or_ge j k with h | h
  · left; simp only [Finset.coe_image, Finset.coe_range, Set.mem_image, Set.mem_Iio]
    exact ⟨j, h, rfl⟩
  · right
    obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
    exact ⟨d, by show T^[d] (T^[k] n) = T^[k + d] n; rw [← Function.iterate_add_apply, Nat.add_comm]⟩

lemma orbit_zero : orbit 0 = {0} := by
  ext z
  constructor
  · rintro ⟨k, rfl⟩
    have : ∀ k, T^[k] 0 = 0 := by
      intro k; induction k with
      | zero => rfl
      | succ k ih => rw [Function.iterate_succ_apply', ih]; decide
    simp [this k]
  · rintro rfl; exact mem_orbit_self 0

/-- **With Mazur's (P)** (lower-density form, unverified preprint):
`(N) ⟺ (every orbit is finite, i.e. no orbit diverges) ∧ (no fat backward ray)`. -/
theorem N_iff_of_P_lowerDensity
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a)) :
    Tendsto (fun a => lowerDensity (basin a)) atTop (nhds 0) ↔
      (∀ n, (orbit n).Finite) ∧
        ∀ ε > 0, ¬ ∃ x : ℕ → ℕ, Injective x ∧ ∀ i, T (x (i + 1)) = x i ∧
          ε ≤ lowerDensity (basin (x i)) := by
  rw [N_iff_lowerDensity]
  constructor
  · intro h
    refine ⟨fun n => ?_, fun ε hε => (h ε hε).2⟩
    by_contra hinf
    have hinf' : (orbit n).Infinite := hinf
    have hn : 1 ≤ n := by
      rcases Nat.eq_zero_or_pos n with rfl | h
      · rw [orbit_zero] at hinf'; exact absurd (Set.finite_singleton 0) hinf'
      · exact h
    obtain ⟨k, hk⟩ := exists_iterate_mod3 n hn
    have ha1 : 1 ≤ T^[k] n := iterate_pos hn k
    have hε := hP _ ha1 (by omega)
    have hinfk : (orbit (T^[k] n)).Infinite := by
      intro hfin
      exact hinf' (((Finset.finite_toSet _).union hfin).subset (orbit_subset_shift n k))
    exact (h _ hε).1 ⟨_, le_rfl, hinfk⟩
  · rintro ⟨hfin, hray⟩ ε hε
    exact ⟨fun ⟨n, _, hn⟩ => hn (hfin n), hray ε hε⟩

end Ouroboros.Collatz
