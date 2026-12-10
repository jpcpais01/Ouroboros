import Mathlib

/-!
# Collatz basins (backward trees): definitions and elementary lemmas

Session 20261209-collatz-ii, SKEPTIC (T011), file planned in the Architect's map T010.

* `T` : the accelerated Collatz map on ℕ, `T n = n/2` (n even), `(3n+1)/2` (n odd). (`T 0 = 0`.)
* `basin a = {m | ∃ k, T^[k] m = a}` : the backward tree `B(a)` = `Pred*(a)` of `a`.
* `bad = {n | ∀ k, T^[k] n ≠ 1}` : the set `B` of the Heretic (T004), orbits missing `1`.

Main results (all with no `sorry`):
* `T_eq_iff`           : `T n = y ↔ n = 2y ∨ 3n+1 = 2y` (the two preimages).
* `basin_subset_T`     : Craftsman's (M), `B(a) ⊆ B(T a)`;  `basin_subset_iterate`.
* `mem_basin_iff`      : tree identity `B(y) = {y} ∪ ⋃_{T n = y} B(n)` (always, as a union);
* `basin_disjoint_*`   : the union is disjoint when `y` is not periodic (off cycles only!).
* `mem_bad_iff_T`, `basin_subset_bad` : `B` is fully invariant; it contains whole backward trees.
* `heretic_lemma`      : Heretic T004 for ANY monotone set function `δ` (e.g. upper natural or
  upper logarithmic density): `δ B = 0` and `δ(B(y)) > 0` for all `y ≡ 2 (mod 3)` ⇒ every `n ≥ 1`
  reaches `1`.
* `heretic_rate`       : every orbit through `T b`, `b = min (B ∩ [1,∞))`, stays `≥ b`.
* `craftsman_PN`       : Craftsman T005 (P)+(N) ⇒ every orbit is bounded, for any pair
  `δlo ≤ δhi` with `δhi` monotone.
* `heretic_lemma_density`, `craftsman_PN_density` : the same with the natural upper/lower
  densities `limsup/liminf #(S ∩ [0,N))/N` (defined here; Mathlib has no upper density).
-/

namespace Ouroboros.Collatz

/-- The accelerated Collatz map. -/
def T (n : ℕ) : ℕ := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

/-- The backward tree (basin) of `a`: all `m` whose forward orbit contains `a`. -/
def basin (a : ℕ) : Set ℕ := {m | ∃ k, T^[k] m = a}

/-- The Heretic's set `B`: starting points whose orbit never hits `1`. -/
def bad : Set ℕ := {n | ∀ k, T^[k] n ≠ 1}

lemma T_even {n : ℕ} (h : n % 2 = 0) : T n = n / 2 := by simp [T, h]

lemma T_odd {n : ℕ} (h : n % 2 = 1) : T n = (3 * n + 1) / 2 := by
  simp [T, h]

/-- The preimages of `y` under `T` are exactly `2y` and `(2y-1)/3` (when integral). -/
theorem T_eq_iff (n y : ℕ) : T n = y ↔ n = 2 * y ∨ 3 * n + 1 = 2 * y := by
  rcases Nat.mod_two_eq_zero_or_one n with h | h
  · rw [T_even h]; omega
  · rw [T_odd h]; omega

lemma T_pos {n : ℕ} (hn : 1 ≤ n) : 1 ≤ T n := by
  rcases Nat.mod_two_eq_zero_or_one n with h | h
  · rw [T_even h]; omega
  · rw [T_odd h]; omega

lemma iterate_pos {n : ℕ} (hn : 1 ≤ n) (k : ℕ) : 1 ≤ T^[k] n := by
  induction k with
  | zero => simpa using hn
  | succ k ih => rw [Function.iterate_succ_apply']; exact T_pos ih

lemma T_one : T 1 = 2 := by decide
lemma T_two : T 2 = 1 := by decide

lemma self_mem_basin (a : ℕ) : a ∈ basin a := ⟨0, rfl⟩

/-- Craftsman's (M): `B(a) ⊆ B(T a)`. -/
theorem basin_subset_T (a : ℕ) : basin a ⊆ basin (T a) := by
  rintro m ⟨k, hk⟩
  exact ⟨k + 1, by rw [Function.iterate_succ_apply', hk]⟩

theorem basin_subset_iterate (a j : ℕ) : basin a ⊆ basin (T^[j] a) := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Function.iterate_succ_apply']
    exact ih.trans (basin_subset_T _)

lemma basin_trans {m n a : ℕ} (hm : m ∈ basin n) (hn : n ∈ basin a) : m ∈ basin a := by
  obtain ⟨k, hk⟩ := hm
  obtain ⟨j, hj⟩ := hn
  exact ⟨j + k, by rw [Function.iterate_add_apply, hk, hj]⟩

/-- Tree identity (as a union, valid for every `y`): `B(y) = {y} ∪ ⋃_{T n = y} B(n)`. -/
theorem mem_basin_iff (m y : ℕ) : m ∈ basin y ↔ m = y ∨ ∃ n, T n = y ∧ m ∈ basin n := by
  constructor
  · rintro ⟨k, hk⟩
    cases k with
    | zero => left; simpa using hk
    | succ k =>
      right
      refine ⟨T^[k] m, ?_, k, rfl⟩
      rw [← Function.iterate_succ_apply' T k m]; exact hk
  · rintro (rfl | ⟨n, hn, hm⟩)
    · exact self_mem_basin m
    · subst hn; exact basin_subset_T n hm

/-- The tree identity in the Heretic/Craftsman form:
`B(y) = {y} ∪ B(2y) ∪ [3n+1 = 2y] B(n)`. -/
theorem mem_basin_iff' (m y : ℕ) :
    m ∈ basin y ↔ m = y ∨ m ∈ basin (2 * y) ∨ ∃ n, 3 * n + 1 = 2 * y ∧ m ∈ basin n := by
  rw [mem_basin_iff]
  constructor
  · rintro (h | ⟨n, hn, hm⟩)
    · exact Or.inl h
    · rcases (T_eq_iff n y).1 hn with rfl | h
      · exact Or.inr (Or.inl hm)
      · exact Or.inr (Or.inr ⟨n, h, hm⟩)
  · rintro (h | h | ⟨n, hn, hm⟩)
    · exact Or.inl h
    · exact Or.inr ⟨2 * y, (T_eq_iff _ _).2 (Or.inl rfl), h⟩
    · exact Or.inr ⟨n, (T_eq_iff _ _).2 (Or.inr hn), hm⟩

/-- `y` is periodic (lies on a cycle). -/
def Periodic (y : ℕ) : Prop := ∃ k, 1 ≤ k ∧ T^[k] y = y

/-- Disjointness, part 1: off cycles, `y` is not in the tree of any of its preimages. -/
theorem not_mem_basin_pre {y n : ℕ} (hy : ¬ Periodic y) (hn : T n = y) : y ∉ basin n := by
  rintro ⟨k, hk⟩
  exact hy ⟨k + 1, by omega, by rw [Function.iterate_succ_apply', hk, hn]⟩

/-- Disjointness, part 2: off cycles, trees of distinct preimages are disjoint. -/
theorem basin_disjoint_pre {y n₁ n₂ : ℕ} (hy : ¬ Periodic y) (h₁ : T n₁ = y) (h₂ : T n₂ = y)
    (hne : n₁ ≠ n₂) : Disjoint (basin n₁) (basin n₂) := by
  rw [Set.disjoint_left]
  rintro m ⟨k₁, hk₁⟩ ⟨k₂, hk₂⟩
  -- WLOG-free: treat both orders
  have key : ∀ {a b : ℕ} {i j : ℕ}, T a = y → T b = y → a ≠ b → T^[i] m = a → T^[j] m = b →
      i ≤ j → False := by
    intro a b i j ha hb hab hi hj hij
    obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hij
    rw [Nat.add_comm, Function.iterate_add_apply, hi] at hj
    cases d with
    | zero => exact hab (by simpa using hj)
    | succ d =>
      rw [Function.iterate_succ_apply, ha] at hj
      exact hy ⟨d + 1, by omega, by rw [Function.iterate_succ_apply', hj, hb]⟩
  rcases le_total k₁ k₂ with h | h
  · exact key h₁ h₂ hne hk₁ hk₂ h
  · exact key h₂ h₁ (Ne.symm hne) hk₂ hk₁ h

/-- The disjointness genuinely needs "off cycles": `1 ∈ B(2) ∩ B(1)` and `T 1 = 2 = T 4`. -/
example : (1 : ℕ) ∈ basin 4 ∩ basin 1 → False := by
  rintro ⟨⟨k, hk⟩, -⟩
  -- the orbit of 1 is 1,2,1,2,...; it never hits 4
  have : ∀ k, T^[k] 1 = 1 ∨ T^[k] 1 = 2 := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [Function.iterate_succ_apply']
      rcases ih with h | h <;> rw [h] <;> decide
  rcases this k with h | h <;> omega

example : (2 : ℕ) ∈ basin 1 ∩ basin 2 := ⟨⟨1, by simp [T_two]⟩, self_mem_basin 2⟩

/-! ### The Heretic's set `B` is fully invariant -/

theorem mem_bad_iff_T (n : ℕ) : n ∈ bad ↔ T n ∈ bad := by
  constructor
  · intro h k hk
    exact h (k + 1) (by rw [Function.iterate_succ_apply]; exact hk)
  · intro h k hk
    cases k with
    | zero =>
      simp at hk; subst hk
      exact h 1 (by simp [T_one, T_two])
    | succ k => exact h k (by rwa [Function.iterate_succ_apply] at hk)

theorem iterate_mem_bad {n : ℕ} (h : n ∈ bad) (k : ℕ) : T^[k] n ∈ bad := by
  induction k with
  | zero => simpa using h
  | succ k ih => rw [Function.iterate_succ_apply']; exact (mem_bad_iff_T _).1 ih

theorem mem_bad_of_iterate {n k : ℕ} (h : T^[k] n ∈ bad) : n ∈ bad := by
  induction k generalizing n with
  | zero => simpa using h
  | succ k ih =>
    rw [Function.iterate_succ_apply] at h
    exact (mem_bad_iff_T n).2 (ih h)

/-- A counterexample drags in its whole backward tree: `y ∈ B ⇒ B(y) ⊆ B`. -/
theorem basin_subset_bad {y : ℕ} (hy : y ∈ bad) : basin y ⊆ bad := by
  rintro m ⟨k, hk⟩
  exact mem_bad_of_iterate (k := k) (hk ▸ hy)

/-- Every `n ≥ 1` has an orbit point `≡ 2 (mod 3)`. -/
theorem exists_iterate_mod3 : ∀ n : ℕ, 1 ≤ n → ∃ k, T^[k] n % 3 = 2 := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro hn
    rcases Nat.mod_two_eq_zero_or_one n with h | h
    · obtain ⟨k, hk⟩ := ih (n / 2) (by omega) (by omega)
      exact ⟨k + 1, by rw [Function.iterate_succ_apply, T_even h]; exact hk⟩
    · exact ⟨1, by simp only [Function.iterate_one]; rw [T_odd h]; omega⟩

/-- **Heretic's Lemma (T004)**, for any monotone set function `δ` (upper natural density,
upper log density, ...): if `δ B = 0` and every `y ≡ 2 (mod 3)` has `δ(B(y)) > 0`, then every
`n ≥ 1` reaches `1`. (Hypothesis (II) is only needed on the class `2 mod 3`.) -/
theorem heretic_lemma (δ : Set ℕ → ℝ) (hmono : Monotone δ) (hI : δ bad = 0)
    (hII : ∀ y, y % 3 = 2 → 0 < δ (basin y)) : ∀ n, 1 ≤ n → ∃ k, T^[k] n = 1 := by
  intro n hn
  by_contra hcon
  push Not at hcon
  have hnb : n ∈ bad := hcon
  obtain ⟨k, hk⟩ := exists_iterate_mod3 n hn
  have h1 := hmono (basin_subset_bad (iterate_mem_bad hnb k))
  have h2 := hII _ hk
  linarith

/-- Rate form (T004): let `b` be the least element `≥ 1` of `B`. Every orbit through `T b`
stays `≥ b` forever (so `B(T b) ⊆ {n : Col_min(n) ≥ b}`), and `T b ≡ 2 (mod 3)`. -/
theorem heretic_rate {b : ℕ} (hb : b ∈ bad) (hb1 : 1 ≤ b)
    (hmin : ∀ c, c ∈ bad → 1 ≤ c → b ≤ c) :
    T b % 3 = 2 ∧ ∀ m ∈ basin (T b), ∀ k, b ≤ T^[k] m := by
  have hodd : b % 2 = 1 := by
    by_contra h
    have h0 : b % 2 = 0 := by omega
    have hb' : T b ∈ bad := (mem_bad_iff_T b).1 hb
    rw [T_even h0] at hb'
    have := hmin _ hb' (by omega)
    have hb2 : b ≠ 1 := fun h => hb 0 (by simpa using h)
    omega
  refine ⟨by rw [T_odd hodd]; omega, ?_⟩
  intro m hm k
  have hmb : m ∈ bad := basin_subset_bad ((mem_bad_iff_T b).1 hb) hm
  have hm1 : 1 ≤ m := by
    by_contra h0
    have : m = 0 := by omega
    subst this
    obtain ⟨j, hj⟩ := hm
    have hz : ∀ j, T^[j] 0 = 0 := by
      intro j; induction j with
      | zero => rfl
      | succ j ih => rw [Function.iterate_succ_apply', ih]; decide
    have := T_pos hb1
    rw [hz] at hj; omega
  exact hmin _ (iterate_mem_bad hmb k) (iterate_pos hm1 k)

/-- **Craftsman's reduction (T005)**: (P) positive lower density of every backward tree of a
non-multiple of 3, and (N) upper density of `B(a)` tends to `0`, imply that every orbit is
bounded (no divergence). `δlo ≤ δhi` and `δhi` monotone are the only properties used. -/
theorem craftsman_PN (δlo δhi : Set ℕ → ℝ) (hle : ∀ S, δlo S ≤ δhi S) (hmono : Monotone δhi)
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < δlo (basin a))
    (hN : Filter.Tendsto (fun a => δhi (basin a)) Filter.atTop (nhds 0)) :
    ∀ n, BddAbove (Set.range fun k => T^[k] n) := by
  intro n
  by_cases hn : n = 0
  · subst hn
    refine ⟨0, ?_⟩
    rintro _ ⟨k, rfl⟩
    have hz : ∀ j, T^[j] 0 = 0 := by
      intro j; induction j with
      | zero => rfl
      | succ j ih => rw [Function.iterate_succ_apply', ih]; decide
    simp [hz]
  obtain ⟨j₀, hj₀⟩ := exists_iterate_mod3 n (by omega)
  set a₀ := T^[j₀] n with ha₀
  have hε : 0 < δlo (basin a₀) := hP a₀ (by omega) (by omega)
  obtain ⟨A, hA⟩ := Filter.eventually_atTop.1
    ((hN.eventually (gt_mem_nhds hε)))
  -- bound: everything up to time j₀, and A
  refine ⟨max A (Finset.sup (Finset.range (j₀ + 1)) fun i => T^[i] n), ?_⟩
  rintro _ ⟨j, rfl⟩
  by_contra hbig
  push Not at hbig
  have hjA : A ≤ T^[j] n := le_of_lt (lt_of_le_of_lt (le_max_left _ _) hbig)
  have hj : j₀ ≤ j := by
    by_contra hlt
    push Not at hlt
    have : T^[j] n ≤ Finset.sup (Finset.range (j₀ + 1)) fun i => T^[i] n :=
      Finset.le_sup (f := fun i => T^[i] n) (Finset.mem_range.2 (by omega))
    exact absurd (lt_of_le_of_lt (le_max_right _ _) hbig) (not_lt.2 this)
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hj
  have hsub : basin a₀ ⊆ basin (T^[j₀ + d] n) := by
    rw [Nat.add_comm, Function.iterate_add_apply]
    exact basin_subset_iterate a₀ d
  have := hA _ hjA
  have := hmono hsub
  have := hle (basin a₀)
  linarith

/-! ### Concrete instances: natural upper and lower density

`cnt S N = #(S ∩ [0,N)) / N`, `upperDensity = limsup`, `lowerDensity = liminf`. -/

section Density
open Filter
noncomputable def cnt (S : Set ℕ) (N : ℕ) : ℝ :=
  by classical exact (((Finset.range N).filter (· ∈ S)).card : ℝ) / N

lemma cnt_nonneg (S : Set ℕ) (N : ℕ) : 0 ≤ cnt S N := by
  unfold cnt; positivity

lemma cnt_le_one (S : Set ℕ) (N : ℕ) : cnt S N ≤ 1 := by
  classical
  unfold cnt
  rcases Nat.eq_zero_or_pos N with rfl | hN
  · simp
  · rw [div_le_one (by exact_mod_cast hN)]
    exact_mod_cast (Finset.card_filter_le _ _).trans (by simp)

lemma cnt_mono {S S' : Set ℕ} (h : S ⊆ S') (N : ℕ) : cnt S N ≤ cnt S' N := by
  classical
  unfold cnt
  apply div_le_div_of_nonneg_right _ (by positivity)
  exact_mod_cast Finset.card_le_card (fun x hx => by
    simp only [Finset.mem_filter] at hx ⊢; exact ⟨hx.1, h hx.2⟩)

noncomputable def upperDensity (S : Set ℕ) : ℝ := limsup (cnt S) atTop
noncomputable def lowerDensity (S : Set ℕ) : ℝ := liminf (cnt S) atTop

lemma bdd_above (S : Set ℕ) : IsBoundedUnder (· ≤ ·) atTop (cnt S) :=
  isBoundedUnder_of ⟨1, fun N => cnt_le_one S N⟩
lemma bdd_below (S : Set ℕ) : IsBoundedUnder (· ≥ ·) atTop (cnt S) :=
  isBoundedUnder_of ⟨0, fun N => cnt_nonneg S N⟩

theorem upperDensity_mono : Monotone upperDensity := by
  intro S S' h
  exact limsup_le_limsup (Eventually.of_forall (cnt_mono h)) (bdd_below S).isCoboundedUnder_le (bdd_above S')

theorem lower_le_upper (S : Set ℕ) : lowerDensity S ≤ upperDensity S :=
  liminf_le_limsup (bdd_above S) (bdd_below S)

/-- Heretic's Lemma with the natural upper density. -/
theorem heretic_lemma_density (hI : upperDensity bad = 0)
    (hII : ∀ y, y % 3 = 2 → 0 < upperDensity (basin y)) : ∀ n, 1 ≤ n → ∃ k, T^[k] n = 1 :=
  heretic_lemma upperDensity upperDensity_mono hI hII

/-- Craftsman's (P)+(N) with natural lower/upper densities. -/
theorem craftsman_PN_density
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a))
    (hN : Tendsto (fun a => upperDensity (basin a)) atTop (nhds 0)) :
    ∀ n, BddAbove (Set.range fun k => T^[k] n) :=
  craftsman_PN lowerDensity upperDensity lower_le_upper upperDensity_mono hP hN

end Density

end Ouroboros.Collatz
