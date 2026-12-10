import Mathlib
import Ouroboros.Collatz.Basins

/-!
# Dilation covariance does not give RP: a covariant model with a fat ray

HERETIC, session 20261209-collatz-ii, turn T030.

Part 1 (abstract). If `δ₀` is a covariant density (monotone, additive, null on points,
`δ(2S) = δ(S)/2`, `δ(φ(S_odd)) = (2/3) δ(S_odd)` for the odd branch `φ m = (3m+1)/2`) which is
positive on basins of the doubling ray `2^k`, then there is another covariant density `δ`,
positive wherever `δ₀` is, with `δ (basin (2^i)) ≥ 1/2` for all `i`: a fat ray.

Mechanism: every basin `B` is backward-invariant, `B ∩ 2ℕ = 2B` and `B ∩ φ(odd) = φ(B ∩ odd)`
up to one point, so `S ↦ δ₀(S ∩ B)/δ₀(B)` is again covariant. An ultralimit along the ray of
these relative densities is a covariant functional supported at the end of the ray.
-/

namespace Ouroboros.Collatz.CovModel
open Filter Set Function Ouroboros.Collatz Topology

def oddPart (S : Set ℕ) : Set ℕ := {m | m ∈ S ∧ m % 2 = 1}
def dbl (S : Set ℕ) : Set ℕ := (fun m => 2 * m) '' S
def phi (S : Set ℕ) : Set ℕ := (fun m => (3 * m + 1) / 2) '' oddPart S

/-- Axioms of a dilation-covariant density. -/
structure Cov (δ : Set ℕ → ℝ) : Prop where
  mono : Monotone δ
  nonneg : ∀ S, 0 ≤ δ S
  univ_le : δ univ ≤ 1
  add : ∀ S S', Disjoint S S' → δ (S ∪ S') = δ S + δ S'
  single : ∀ x, δ {x} = 0
  dil2 : ∀ S, δ (dbl S) = δ S / 2
  dil3 : ∀ S, δ (phi S) = 2 / 3 * δ (oddPart S)

lemma Cov.le_one {δ} (h : Cov δ) (S : Set ℕ) : δ S ≤ 1 :=
  (h.mono (subset_univ S)).trans h.univ_le

lemma Cov.union_single {δ} (h : Cov δ) (S : Set ℕ) (x : ℕ) : δ (S ∪ {x}) = δ S := by
  by_cases hx : x ∈ S
  · rw [union_eq_left.mpr (singleton_subset_iff.mpr hx)]
  · rw [h.add _ _ (disjoint_singleton_right.mpr hx), h.single, add_zero]

lemma Cov.eq_of_sandwich {δ} (h : Cov δ) {A C : Set ℕ} (x : ℕ) (h1 : A ⊆ C) (h2 : C ⊆ A ∪ {x}) :
    δ A = δ C :=
  le_antisymm (h.mono h1) ((h.mono h2).trans (h.union_single A x).le)

/-! ### Basin facts -/

lemma T_dbl (m : ℕ) : T (2 * m) = m := by
  rw [T_even (by omega)]; omega

lemma T_odd' {m : ℕ} (h : m % 2 = 1) : T m = (3 * m + 1) / 2 := T_odd h

lemma mem_basin_of_T {m y : ℕ} (h : T m ∈ basin y) : m ∈ basin y :=
  basin_trans ⟨1, rfl⟩ h

lemma T_mem_basin {m y : ℕ} (h : m ∈ basin y) (hne : m ≠ y) : T m ∈ basin y := by
  obtain ⟨k, hk⟩ := h
  cases k with
  | zero => exact absurd hk hne
  | succ k => exact ⟨k, by rw [← iterate_succ_apply]; exact hk⟩

lemma dbl_inter (S : Set ℕ) (y : ℕ) :
    dbl (S ∩ basin y) ⊆ dbl S ∩ basin y ∧ dbl S ∩ basin y ⊆ dbl (S ∩ basin y) ∪ {y} := by
  constructor
  · rintro _ ⟨m, ⟨hS, hB⟩, rfl⟩
    exact ⟨⟨m, hS, rfl⟩, mem_basin_of_T (by rw [T_dbl]; exact hB)⟩
  · rintro _ ⟨⟨m, hS, rfl⟩, hB⟩
    by_cases hy : 2 * m = y
    · exact Or.inr hy
    · left
      have := T_mem_basin hB hy
      rw [T_dbl] at this
      exact ⟨m, ⟨hS, this⟩, rfl⟩

lemma oddPart_inter (S B : Set ℕ) : oddPart (S ∩ B) = oddPart S ∩ B := by
  ext m; simp [oddPart]; tauto

lemma phi_inter (S : Set ℕ) (y : ℕ) :
    phi S ∩ basin y ⊆ phi (S ∩ basin y) ∧ phi (S ∩ basin y) ⊆ (phi S ∩ basin y) ∪ {T y} := by
  constructor
  · rintro _ ⟨⟨m, ⟨hS, hodd⟩, rfl⟩, hB⟩
    refine ⟨m, ⟨⟨hS, ?_⟩, hodd⟩, rfl⟩
    exact mem_basin_of_T (by rw [T_odd' hodd]; exact hB)
  · rintro _ ⟨m, ⟨⟨hS, hB⟩, hodd⟩, rfl⟩
    by_cases hy : m = y
    · right; subst hy; rw [T_odd' hodd]; rfl
    · left
      refine ⟨⟨m, ⟨hS, hodd⟩, rfl⟩, ?_⟩
      have := T_mem_basin hB hy
      rwa [T_odd' hodd] at this

/-! ### Relative density inside a basin is covariant -/

noncomputable def rel (δ : Set ℕ → ℝ) (y : ℕ) (S : Set ℕ) : ℝ := δ (S ∩ basin y) / δ (basin y)

theorem rel_cov {δ} (h : Cov δ) (y : ℕ) : Cov (rel δ y) := by
  have hpos := h.nonneg (basin y)
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro S S' hS
    exact div_le_div_of_nonneg_right (h.mono (inter_subset_inter_left _ hS)) hpos
  · intro S; exact div_nonneg (h.nonneg _) hpos
  · unfold rel; rw [univ_inter]; exact div_self_le_one _
  · intro S S' hd
    unfold rel
    rw [union_inter_distrib_right, h.add _ _ (hd.mono inter_subset_left inter_subset_left), add_div]
  · intro x; unfold rel
    have : δ ({x} ∩ basin y) = 0 :=
      le_antisymm ((h.mono inter_subset_left).trans (h.single x).le) (h.nonneg _)
    rw [this, zero_div]
  · intro S; unfold rel
    obtain ⟨h1, h2⟩ := dbl_inter S y
    rw [← h.eq_of_sandwich y h1 h2, h.dil2, div_div, div_div, mul_comm]
  · intro S; unfold rel
    obtain ⟨h1, h2⟩ := phi_inter S y
    rw [h.eq_of_sandwich (T y) h1 h2, h.dil3, oddPart_inter, mul_div_assoc]

/-! ### The doubling ray -/

lemma pow_mem_basin (k n : ℕ) : 2 ^ (k + n) ∈ basin (2 ^ k) := by
  induction n with
  | zero => exact self_mem_basin _
  | succ n ih =>
    refine mem_basin_of_T ?_
    have : T (2 ^ (k + (n + 1))) = 2 ^ (k + n) := by
      rw [show k + (n + 1) = (k + n) + 1 by ring, pow_succ, mul_comm, T_dbl]
    rw [this]; exact ih

lemma basin_pow_anti {j k : ℕ} (h : j ≤ k) : basin (2 ^ k) ⊆ basin (2 ^ j) := by
  obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le h
  intro m hm; exact basin_trans hm (pow_mem_basin j n)

lemma pow_two_mod_three (k : ℕ) : 2 ^ k % 3 ≠ 0 := by
  intro h
  have : 3 ∣ 2 ^ k := Nat.dvd_of_mod_eq_zero h
  have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three this
  omega

/-! ### Ultralimit -/

noncomputable abbrev U : Filter ℕ := (hyperfilter ℕ : Filter ℕ)

lemma tendsto_lim (u : ℕ → ℝ) (h0 : ∀ k, 0 ≤ u k) (h1 : ∀ k, u k ≤ 1) :
    Tendsto u U (𝓝 (limUnder U u)) := by
  apply tendsto_nhds_limUnder
  obtain ⟨x, -, hx⟩ := isCompact_Icc.ultrafilter_le_nhds (Ultrafilter.map u (hyperfilter ℕ))
    (by
      rw [Ultrafilter.coe_map, le_principal_iff, mem_map]
      exact univ_mem' (fun k => ⟨h0 k, h1 k⟩))
  exact ⟨x, by rw [Ultrafilter.coe_map] at hx; exact hx⟩

/-- End functional of the doubling ray. -/
noncomputable def δend (δ : Set ℕ → ℝ) (S : Set ℕ) : ℝ :=
  limUnder U (fun k => rel δ (2 ^ k) S)

theorem δend_cov {δ} (h : Cov δ) : Cov (δend δ) := by
  have hc := fun k => rel_cov h (2 ^ k)
  have tl : ∀ S, Tendsto (fun k => rel δ (2 ^ k) S) U (𝓝 (δend δ S)) := fun S =>
    tendsto_lim _ (fun k => (hc k).nonneg S) (fun k => (hc k).le_one S)
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro S S' hS
    exact le_of_tendsto_of_tendsto' (tl S) (tl S') (fun k => (hc k).mono hS)
  · intro S; exact ge_of_tendsto' (tl S) (fun k => (hc k).nonneg S)
  · exact le_of_tendsto' (tl univ) (fun k => (hc k).univ_le)
  · intro S S' hd
    refine tendsto_nhds_unique (tl (S ∪ S')) ?_
    have := (tl S).add (tl S')
    refine this.congr (fun k => ?_)
    exact ((hc k).add S S' hd).symm
  · intro x
    refine tendsto_nhds_unique (tl {x}) ?_
    exact tendsto_const_nhds.congr (fun k => ((hc k).single x).symm)
  · intro S
    refine tendsto_nhds_unique (tl (dbl S)) ?_
    exact ((tl S).div_const 2).congr (fun k => ((hc k).dil2 S).symm)
  · intro S
    refine tendsto_nhds_unique (tl (phi S)) ?_
    exact ((tl (oddPart S)).const_mul (2 / 3)).congr (fun k => ((hc k).dil3 S).symm)

theorem δend_ray {δ} (h : Cov δ) (hP : ∀ k, 0 < δ (basin (2 ^ k))) (j : ℕ) :
    δend δ (basin (2 ^ j)) = 1 := by
  have hc := fun k => rel_cov h (2 ^ k)
  have tl := tendsto_lim (fun k => rel δ (2 ^ k) (basin (2 ^ j)))
    (fun k => (hc k).nonneg _) (fun k => (hc k).le_one _)
  refine tendsto_nhds_unique tl ?_
  refine tendsto_const_nhds.congr' ?_
  have : ∀ᶠ k in U, j ≤ k :=
    hyperfilter_le_cofinite (Nat.cofinite_eq_atTop ▸ eventually_ge_atTop j)
  filter_upwards [this] with k hk
  unfold rel
  rw [inter_eq_right.mpr (basin_pow_anti hk), div_self (hP k).ne']

/-- **Main abstract theorem.** -/
theorem cov_fat_ray (δ₀ : Set ℕ → ℝ) (h : Cov δ₀)
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < δ₀ (basin a)) :
    ∃ δ : Set ℕ → ℝ, Cov δ ∧ (∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < δ (basin a)) ∧
      (∀ i, T (2 ^ (i + 1)) = 2 ^ i ∧ 1 / 2 ≤ δ (basin (2 ^ i))) ∧
      (∀ S, δ₀ S / 2 ≤ δ S) := by
  have hPk : ∀ k, 0 < δ₀ (basin (2 ^ k)) := fun k =>
    hP _ (Nat.one_le_two_pow) (pow_two_mod_three k)
  have he := δend_cov h
  refine ⟨fun S => (δ₀ S + δend δ₀ S) / 2, ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩, ?_, ?_, ?_⟩
  · intro S S' hS; have := h.mono hS; have := he.mono hS; linarith
  · intro S; have := h.nonneg S; have := he.nonneg S; linarith
  · have := h.univ_le; have := he.univ_le; linarith
  · intro S S' hd; rw [h.add _ _ hd, he.add _ _ hd]; ring
  · intro x; rw [h.single, he.single]; ring
  · intro S; rw [h.dil2, he.dil2]; ring
  · intro S; rw [h.dil3, he.dil3]; ring
  · intro a ha h3; have := hP a ha h3; have := he.nonneg (basin a); linarith
  · intro i
    refine ⟨by rw [pow_succ, mul_comm, T_dbl], ?_⟩
    have := h.nonneg (basin (2 ^ i))
    show 1 / 2 ≤ (δ₀ (basin (2 ^ i)) + δend δ₀ (basin (2 ^ i))) / 2
    rw [δend_ray h hPk i]; linarith
  · intro S; have := he.nonneg S; show _ ≤ (δ₀ S + δend δ₀ S) / 2; linarith


/-! ## Part 2: a concrete covariant base density (Banach density on the grid of scales `2^a 3^b`)

`Lb S = ultralimit over k of the average of cnt S (2^a 3^b) over the box a, b ∈ [k+1, 2k+2)`.
It is covariant (exactly, up to Følner boundary terms that vanish), and `Lb S ≥ lowerDensity S`.
So Mazur's (P) in lower density transfers to `Lb`, and Part 1 applies. -/

section Base
open Classical

noncomputable def c (S : Set ℕ) (N : ℕ) : ℕ := ((Finset.range N).filter (· ∈ S)).card

lemma cnt_eq (S : Set ℕ) (N : ℕ) : cnt S N = (c S N : ℝ) / N := by
  unfold cnt c; congr

lemma c_union {S S' : Set ℕ} (hd : Disjoint S S') (N : ℕ) : c (S ∪ S') N = c S N + c S' N := by
  unfold c
  rw [← Finset.card_union_of_disjoint]
  · congr 1; ext x; simp only [Finset.mem_filter, Finset.mem_union, Set.mem_union]; tauto
  · exact Finset.disjoint_filter.mpr fun x _ h1 h2 => Set.disjoint_left.mp hd h1 h2

lemma c_dbl (S : Set ℕ) (N : ℕ) : c (dbl S) (2 * N) = c S N := by
  unfold c
  rw [← Finset.card_image_of_injective ((Finset.range N).filter (· ∈ S)) (fun a b (h : 2 * a = 2 * b) => by omega)]
  congr 1; ext x
  simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_image, dbl, Set.mem_image]
  constructor
  · rintro ⟨hx, m, hm, rfl⟩; exact ⟨m, ⟨by omega, hm⟩, rfl⟩
  · rintro ⟨m, ⟨hm, hS⟩, rfl⟩; exact ⟨by omega, m, hS, rfl⟩

lemma c_phi (S : Set ℕ) (M : ℕ) : c (phi S) (3 * M) = c (oddPart S) (2 * M) := by
  unfold c
  rw [← Finset.card_image_of_injOn (f := fun m => (3 * m + 1) / 2)
    (s := (Finset.range (2 * M)).filter (· ∈ oddPart S))]
  · congr 1; ext x
    simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_image, phi, Set.mem_image]
    constructor
    · rintro ⟨hx, m, hm, rfl⟩
      have hodd : m % 2 = 1 := hm.2
      exact ⟨m, ⟨by omega, hm⟩, rfl⟩
    · rintro ⟨m, ⟨hm, hS⟩, rfl⟩
      have hodd : m % 2 = 1 := hS.2
      exact ⟨by omega, m, hS, rfl⟩
  · intro a ha b hb h
    have ha' : a % 2 = 1 := (Finset.mem_filter.mp ha).2.2
    have hb' : b % 2 = 1 := (Finset.mem_filter.mp hb).2.2
    simp only at h
    omega

lemma cnt_dbl (S : Set ℕ) (N : ℕ) : cnt (dbl S) (2 * N) = cnt S N / 2 := by
  rw [cnt_eq, cnt_eq, c_dbl]; push_cast
  rw [div_div, mul_comm]

lemma cnt_phi (S : Set ℕ) (M : ℕ) : cnt (phi S) (3 * M) = 2 / 3 * cnt (oddPart S) (2 * M) := by
  rw [cnt_eq, cnt_eq, c_phi]; push_cast
  rcases Nat.eq_zero_or_pos M with rfl | hM
  · simp
  · have : (M : ℝ) ≠ 0 := by exact_mod_cast hM.ne'
    field_simp

lemma cnt_union {S S' : Set ℕ} (hd : Disjoint S S') (N : ℕ) :
    cnt (S ∪ S') N = cnt S N + cnt S' N := by
  rw [cnt_eq, cnt_eq, cnt_eq, c_union hd]; push_cast; ring

lemma cnt_single (x N : ℕ) : cnt {x} N ≤ 1 / N := by
  rw [cnt_eq]
  apply div_le_div_of_nonneg_right _ (by positivity)
  have : c {x} N ≤ 1 := by
    unfold c; apply Finset.card_le_one.mpr
    intro a ha b hb
    simp only [Finset.mem_filter, Set.mem_singleton_iff] at ha hb; omega
  exact_mod_cast this

/-- the grid function -/
noncomputable def g (S : Set ℕ) (a b : ℕ) : ℝ := cnt S (2 ^ a * 3 ^ b)

noncomputable def box (f : ℕ → ℕ → ℝ) (c1 c2 m : ℕ) : ℝ :=
  (∑ i ∈ Finset.range m, ∑ j ∈ Finset.range m, f (c1 + i) (c2 + j)) / (m : ℝ) ^ 2

lemma box_le (f : ℕ → ℕ → ℝ) (c1 c2 m : ℕ) (C : ℝ) (hC : 0 ≤ C)
    (h : ∀ i j, f (c1 + i) (c2 + j) ≤ C) : box f c1 c2 m ≤ C := by
  unfold box
  rcases Nat.eq_zero_or_pos m with rfl | hm
  · simp [hC]
  · rw [div_le_iff₀ (by positivity)]
    calc _ ≤ ∑ i ∈ Finset.range m, ∑ j ∈ Finset.range m, C :=
          Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => h i j
      _ = C * (m : ℝ) ^ 2 := by simp; ring

lemma le_box (f : ℕ → ℕ → ℝ) (c1 c2 m : ℕ) (hm : 0 < m) (C : ℝ)
    (h : ∀ i j, C ≤ f (c1 + i) (c2 + j)) : C ≤ box f c1 c2 m := by
  unfold box
  rw [le_div_iff₀ (by positivity)]
  calc C * (m : ℝ) ^ 2 = ∑ i ∈ Finset.range m, ∑ j ∈ Finset.range m, C := by simp; ring
    _ ≤ _ := Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => h i j

lemma box_nonneg (S : Set ℕ) (c1 c2 m : ℕ) : 0 ≤ box (g S) c1 c2 m := by
  unfold box; exact div_nonneg (Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ =>
    cnt_nonneg _ _) (by positivity)

lemma box_le_one (S : Set ℕ) (c1 c2 m : ℕ) : box (g S) c1 c2 m ≤ 1 :=
  box_le _ _ _ _ 1 zero_le_one fun i j => cnt_le_one _ _

lemma abs_sub_le_one (S : Set ℕ) (a b a' b' : ℕ) : |g S a b - g S a' b'| ≤ 1 := by
  have := cnt_nonneg S (2 ^ a * 3 ^ b); have := cnt_le_one S (2 ^ a * 3 ^ b)
  have := cnt_nonneg S (2 ^ a' * 3 ^ b'); have := cnt_le_one S (2 ^ a' * 3 ^ b')
  unfold g; rw [abs_le]; constructor <;> linarith

lemma telescope (S : Set ℕ) (c1 c2 m : ℕ) :
    |(∑ i ∈ Finset.range m, ∑ j ∈ Finset.range m, g S (c1 + 1 + i) (c2 + j)) -
      ∑ i ∈ Finset.range m, ∑ j ∈ Finset.range m, g S (c1 + i) (c2 + j)| ≤ m := by
  rw [← Finset.sum_sub_distrib]
  have : ∀ i ∈ Finset.range m, (∑ j ∈ Finset.range m, g S (c1 + 1 + i) (c2 + j)) -
      ∑ j ∈ Finset.range m, g S (c1 + i) (c2 + j) =
      ∑ j ∈ Finset.range m, (g S (c1 + (i + 1)) (c2 + j) - g S (c1 + i) (c2 + j)) := by
    intro i _; rw [← Finset.sum_sub_distrib]; congr 1; ext j; congr 2; ring
  rw [Finset.sum_congr rfl this, Finset.sum_comm]
  rw [Finset.sum_congr rfl (fun j _ => Finset.sum_range_sub (fun i => g S (c1 + i) (c2 + j)) m)]
  calc _ ≤ ∑ j ∈ Finset.range m, |g S (c1 + m) (c2 + j) - g S (c1 + 0) (c2 + j)| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ j ∈ Finset.range m, (1:ℝ) := Finset.sum_le_sum fun j _ => abs_sub_le_one _ _ _ _ _
    _ = (m:ℝ) := by simp

lemma telescope2 (S : Set ℕ) (c1 c2 m : ℕ) :
    |(∑ i ∈ Finset.range m, ∑ j ∈ Finset.range m, g S (c1 + i) (c2 + 1 + j)) -
      ∑ i ∈ Finset.range m, ∑ j ∈ Finset.range m, g S (c1 + i) (c2 + j)| ≤ m := by
  rw [← Finset.sum_sub_distrib]
  have : ∀ i ∈ Finset.range m, (∑ j ∈ Finset.range m, g S (c1 + i) (c2 + 1 + j)) -
      ∑ j ∈ Finset.range m, g S (c1 + i) (c2 + j) =
      ∑ j ∈ Finset.range m, (g S (c1 + i) (c2 + (j + 1)) - g S (c1 + i) (c2 + j)) := by
    intro i _; rw [← Finset.sum_sub_distrib]; congr 1; ext j; congr 2; ring
  rw [Finset.sum_congr rfl this]
  rw [Finset.sum_congr rfl (fun i _ => Finset.sum_range_sub (fun j => g S (c1 + i) (c2 + j)) m)]
  calc _ ≤ ∑ i ∈ Finset.range m, |g S (c1 + i) (c2 + m) - g S (c1 + i) (c2 + 0)| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ Finset.range m, (1:ℝ) := Finset.sum_le_sum fun j _ => abs_sub_le_one _ _ _ _ _
    _ = (m:ℝ) := by simp

lemma box_diff (S : Set ℕ) (c1 c2 m : ℕ) (hm : 0 < m) {A B : ℝ} (hAB : |A - B| ≤ m) :
    |A / (m:ℝ) ^ 2 - B / (m:ℝ) ^ 2| ≤ 1 / m := by
  have hm' : (0:ℝ) < m := by exact_mod_cast hm
  rw [← sub_div, abs_div, abs_of_pos (by positivity : (0:ℝ) < (m:ℝ)^2),
    div_le_div_iff₀ (by positivity) hm']
  nlinarith

lemma box_shift1 (S : Set ℕ) (c1 c2 m : ℕ) (hm : 0 < m) :
    |box (g S) (c1 + 1) c2 m - box (g S) c1 c2 m| ≤ 1 / m :=
  box_diff S c1 c2 m hm (telescope S c1 c2 m)

lemma box_shift2 (S : Set ℕ) (c1 c2 m : ℕ) (hm : 0 < m) :
    |box (g S) c1 (c2 + 1) m - box (g S) c1 c2 m| ≤ 1 / m :=
  box_diff S c1 c2 m hm (telescope2 S c1 c2 m)

lemma hU : U ≤ atTop := hyperfilter_le_cofinite.trans Nat.cofinite_eq_atTop.le

noncomputable def bx (S : Set ℕ) (k : ℕ) : ℝ := box (g S) (k + 1) (k + 1) (k + 1)

/-- The base density: a Banach density over the scales `2^a 3^b`. -/
noncomputable def Lb (S : Set ℕ) : ℝ := limUnder U (bx S)

lemma tl_bx (S : Set ℕ) : Tendsto (bx S) U (𝓝 (Lb S)) :=
  tendsto_lim _ (fun _ => box_nonneg _ _ _ _) (fun _ => box_le_one _ _ _ _)

lemma tend_close {u v : ℕ → ℝ} {L C : ℝ} (hv : Tendsto v U (𝓝 L))
    (h : ∀ k : ℕ, |u k - v k| ≤ C * (1 / ((k : ℝ) + 1))) : Tendsto u U (𝓝 L) := by
  have h0 : Tendsto (fun k => u k - v k) U (𝓝 0) := by
    refine squeeze_zero_norm (fun k => (Real.norm_eq_abs _).le.trans (h k)) ?_
    have := (tendsto_one_div_add_atTop_nhds_zero_nat.const_mul C).mono_left hU
    simpa using this
  simpa using h0.add hv

lemma box_congr_mul (f f' : ℕ → ℕ → ℝ) (c1 c2 c1' c2' m : ℕ) (r : ℝ)
    (h : ∀ i j, f (c1 + i) (c2 + j) = r * f' (c1' + i) (c2' + j)) :
    box f c1 c2 m = r * box f' c1' c2' m := by
  unfold box; rw [mul_div_assoc', Finset.mul_sum]; congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun j _ => h i j

lemma box_mono (f f' : ℕ → ℕ → ℝ) (c1 c2 m : ℕ) (h : ∀ i j, f (c1 + i) (c2 + j) ≤ f' (c1 + i) (c2 + j)) :
    box f c1 c2 m ≤ box f' c1 c2 m := by
  unfold box
  exact div_le_div_of_nonneg_right (Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => h i j)
    (by positivity)

lemma g_dbl (S : Set ℕ) (a b : ℕ) : g (dbl S) (a + 1) b = 1 / 2 * g S a b := by
  unfold g; rw [show 2 ^ (a + 1) * 3 ^ b = 2 * (2 ^ a * 3 ^ b) by ring, cnt_dbl]; ring

lemma g_phi (S : Set ℕ) (a b : ℕ) : g (phi S) a (b + 1) = 2 / 3 * g (oddPart S) (a + 1) b := by
  unfold g
  rw [show 2 ^ a * 3 ^ (b + 1) = 3 * (2 ^ a * 3 ^ b) by ring, cnt_phi,
    show 2 * (2 ^ a * 3 ^ b) = 2 ^ (a + 1) * 3 ^ b by ring]

lemma big (k i j : ℕ) : ((k : ℝ) + 1) ≤ ((2 ^ (k + 1 + i) * 3 ^ (k + 1 + j) : ℕ) : ℝ) := by
  have h1 : k + 1 + i < 2 ^ (k + 1 + i) := Nat.lt_two_pow_self
  have h2 : 1 ≤ 3 ^ (k + 1 + j) := Nat.one_le_pow _ _ (by norm_num)
  have : k + 1 ≤ 2 ^ (k + 1 + i) * 3 ^ (k + 1 + j) := by nlinarith
  exact_mod_cast this

theorem Lb_cov : Cov Lb := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro S S' hS
    exact le_of_tendsto_of_tendsto' (tl_bx S) (tl_bx S')
      (fun k => box_mono _ _ _ _ _ fun i j => cnt_mono hS _)
  · intro S; exact ge_of_tendsto' (tl_bx S) (fun _ => box_nonneg _ _ _ _)
  · exact le_of_tendsto' (tl_bx univ) (fun _ => box_le_one _ _ _ _)
  · intro S S' hd
    refine tendsto_nhds_unique (tl_bx (S ∪ S')) ?_
    refine ((tl_bx S).add (tl_bx S')).congr (fun k => ?_)
    unfold bx box; rw [← add_div, ← Finset.sum_add_distrib]; congr 1
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun j _ => (cnt_union hd _).symm
  · intro x
    refine tendsto_nhds_unique (tl_bx {x}) ?_
    refine tend_close (v := fun _ => 0) (C := 1) tendsto_const_nhds (fun k => ?_)
    have h0 : 0 ≤ bx {x} k := box_nonneg {x} (k + 1) (k + 1) (k + 1)
    have h1 : bx {x} k ≤ 1 / ((k : ℝ) + 1) := by
      refine box_le _ _ _ _ _ (by positivity) fun i j => ?_
      refine (cnt_single x _).trans ?_
      exact one_div_le_one_div_of_le (by positivity) (big k i j)
    simp only [sub_zero, one_mul]; rw [abs_of_nonneg h0]; exact h1
  · intro S
    have hb : ∀ k, bx (dbl S) k = 1 / 2 * box (g S) k (k + 1) (k + 1) := fun k =>
      box_congr_mul _ _ _ _ _ _ _ _ fun i j => by
        rw [show k + 1 + i = (k + i) + 1 by ring, g_dbl]
    have hc : Tendsto (fun k => box (g S) k (k + 1) (k + 1)) U (𝓝 (Lb S)) :=
      tend_close (C := 1) (tl_bx S) fun k => by
        rw [abs_sub_comm, one_mul]; exact_mod_cast box_shift1 S k (k + 1) (k + 1) (by omega)
    refine tendsto_nhds_unique (tl_bx (dbl S)) ?_
    have := hc.const_mul (1 / 2)
    rw [show Lb S / 2 = 1 / 2 * Lb S by ring]
    exact this.congr fun k => (hb k).symm
  · intro S
    have hb : ∀ k, bx (phi S) k = 2 / 3 * box (g (oddPart S)) (k + 2) k (k + 1) := fun k =>
      box_congr_mul _ _ _ _ _ _ _ _ fun i j => by
        rw [show k + 1 + j = (k + j) + 1 by ring, g_phi, show k + 1 + i + 1 = k + 2 + i by ring]
    have hc : Tendsto (fun k => box (g (oddPart S)) (k + 2) k (k + 1)) U (𝓝 (Lb (oddPart S))) :=
      tend_close (C := 2) (tl_bx (oddPart S)) fun k => by
        have e1 := box_shift1 (oddPart S) (k + 1) k (k + 1) (by omega)
        have e2 := box_shift2 (oddPart S) (k + 1) k (k + 1) (by omega)
        have e3 := abs_sub_le (box (g (oddPart S)) (k + 1 + 1) k (k + 1))
          (box (g (oddPart S)) (k + 1) k (k + 1)) (box (g (oddPart S)) (k + 1) (k + 1) (k + 1))
        rw [abs_sub_comm (box (g (oddPart S)) (k + 1) k (k + 1))] at e3
        unfold bx
        push_cast at e1 e2
        have : (2:ℝ) * (1 / ((k:ℝ) + 1)) = 1 / ((k:ℝ) + 1) + 1 / ((k:ℝ) + 1) := by ring
        rw [this, show k + 2 = k + 1 + 1 by ring]
        linarith
    refine tendsto_nhds_unique (tl_bx (phi S)) ?_
    exact (hc.const_mul (2 / 3)).congr fun k => (hb k).symm

theorem lowerDensity_le_Lb (S : Set ℕ) : lowerDensity S ≤ Lb S := by
  refine le_of_forall_pos_le_add fun ε hε => ?_
  have hlt : lowerDensity S - ε < liminf (cnt S) atTop := by unfold lowerDensity; linarith
  obtain ⟨N0, hN0⟩ := eventually_atTop.mp (eventually_lt_of_lt_liminf hlt (bdd_below S))
  have hev : ∀ᶠ k in U, lowerDensity S - ε ≤ bx S k := by
    refine hU (eventually_atTop.mpr ⟨N0, fun k hk => ?_⟩)
    refine le_box _ _ _ _ (by omega) _ fun i j => (hN0 _ ?_).le
    have := big k i j
    have : (N0 : ℝ) ≤ ((2 ^ (k + 1 + i) * 3 ^ (k + 1 + j) : ℕ) : ℝ) := by
      have : (N0 : ℝ) ≤ k := by exact_mod_cast hk
      linarith
    exact_mod_cast this
  have := ge_of_tendsto (tl_bx S) hev
  linarith

/-- **Main theorem.** Assuming Mazur's (P) in natural lower density, there is a density `δ` with
all the axioms used so far (monotone, additive, null on points, `[0,1]`-valued) AND exact dilation
covariance for both inverse branches, positive on every basin, dominating half the lower density,
and with a `1/2`-fat injective backward ray `2^i`. -/
theorem covariant_countermodel
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a)) :
    ∃ δ : Set ℕ → ℝ, Cov δ ∧ (∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < δ (basin a)) ∧
      (∀ i, T (2 ^ (i + 1)) = 2 ^ i ∧ 1 / 2 ≤ δ (basin (2 ^ i))) ∧
      (∀ S, lowerDensity S / 2 ≤ δ S) := by
  obtain ⟨δ, h1, h2, h3, h4⟩ := cov_fat_ray Lb Lb_cov
    (fun a ha h3 => (hP a ha h3).trans_le (lowerDensity_le_Lb _))
  exact ⟨δ, h1, h2, h3, fun S => (div_le_div_of_nonneg_right (lowerDensity_le_Lb S)
    (by norm_num)).trans (h4 S)⟩

/-! ## Part 3: basins are clumpy (against "decorrelation")

For every covariant density, a basin meets its own shift by one in at least 1/8 of its mass:
`n = 4m` with `m` odd in `B(y)` gives `n + 1 ∈ B(y)`, since `T³(4m) = T³(4m+1) = T m`. -/

lemma T3_four (m : ℕ) (hm : m % 2 = 1) : T^[3] (4 * m + 1) = T m := by
  simp only [iterate_succ, iterate_zero, comp_apply, id]
  rw [T_odd' hm, T_odd' (by omega : (4 * m + 1) % 2 = 1)]
  rw [show (3 * (4 * m + 1) + 1) / 2 = 6 * m + 2 by omega,
      T_even (by omega : (6 * m + 2) % 2 = 0), show (6 * m + 2) / 2 = 3 * m + 1 by omega,
      T_even (by omega : (3 * m + 1) % 2 = 0)]

theorem clumpy {δ : Set ℕ → ℝ} (h : Cov δ) (y : ℕ) :
    δ (basin y) / 8 ≤ δ {n | n ∈ basin y ∧ n + 1 ∈ basin y} := by
  set B := basin y
  -- δ(B ∩ even) = δ(B)/2, hence δ(oddPart B) = δ(B)/2
  have hev : δ (dbl B) = δ {n | n ∈ B ∧ n % 2 = 0} := by
    refine h.eq_of_sandwich y ?_ ?_
    · rintro _ ⟨m, hm, rfl⟩; exact ⟨mem_basin_of_T (by rw [T_dbl]; exact hm), show (2 * m) % 2 = 0 by omega⟩
    · rintro n ⟨hn, he⟩
      by_cases hy : n = y
      · exact Or.inr hy
      · left; refine ⟨n / 2, ?_, show 2 * (n / 2) = n by omega⟩
        have := T_mem_basin hn hy; rwa [T_even he] at this
  have hsplit : δ B = δ (oddPart B) + δ {n | n ∈ B ∧ n % 2 = 0} := by
    rw [← h.add]
    · congr 1; ext n
      show n ∈ B ↔ (n ∈ B ∧ n % 2 = 1) ∨ (n ∈ B ∧ n % 2 = 0)
      constructor
      · intro hn; rcases Nat.mod_two_eq_zero_or_one n with h0 | h1
        · exact Or.inr ⟨hn, h0⟩
        · exact Or.inl ⟨hn, h1⟩
      · rintro (⟨hn, _⟩ | ⟨hn, _⟩) <;> exact hn
    · rw [Set.disjoint_left]; rintro n ⟨_, h1⟩ ⟨_, h2⟩; omega
  have hodd : δ (oddPart B) = δ B / 2 := by rw [← hev, h.dil2] at hsplit; linarith
  have h4 : δ (dbl (dbl (oddPart B))) = δ B / 8 := by rw [h.dil2, h.dil2, hodd]; ring
  have hsub : dbl (dbl (oddPart B)) ⊆ {n | n ∈ B ∧ n + 1 ∈ B} ∪ {4 * y} := by
    rintro _ ⟨_, ⟨m, ⟨hmB, hmo⟩, rfl⟩, rfl⟩
    by_cases hy : m = y
    · right; subst hy; simp only [Set.mem_singleton_iff]; ring
    · left
      have h2 : 2 * m ∈ B := mem_basin_of_T (by rw [T_dbl]; exact hmB)
      have h4m : 2 * (2 * m) ∈ B := mem_basin_of_T (by rw [T_dbl]; exact h2)
      refine ⟨h4m, ?_⟩
      have hT : T m ∈ B := T_mem_basin hmB hy
      rw [show 2 * (2 * m) + 1 = 4 * m + 1 by ring]
      exact basin_trans ⟨3, by rw [T3_four m hmo]⟩ hT
  rw [← h4]
  exact (h.mono hsub).trans (h.union_single _ _).le

end Base
end Ouroboros.Collatz.CovModel
