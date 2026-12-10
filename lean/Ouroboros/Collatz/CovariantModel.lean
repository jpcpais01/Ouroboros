import Mathlib
import Ouroboros.Collatz.Basins

/-!
# Dilation covariance does not exclude a fat ray either (conditioning on a ray)

SKEPTIC, session 20261209-collatz-ii, turn T029. Answer to the Craftsman's T028 §2 question.

Axioms `Ax δ` on `δ : Set ℕ → ℝ`: monotone, `[0,1]`-valued, finitely ADDITIVE on disjoint sets,
kills singletons, and AFFINELY COVARIANT under both inverse branches of `T`:
  `δ (2·S) = δ S / 2`,   `δ (φ '' (S ∩ odd)) = 2/3 · δ (S ∩ odd)`,  `φ m = (3m+1)/2`.
(These are exactly the relations natural density satisfies whenever it exists; every
dilation-invariant Banach limit of `#(S ∩ [1,X])/X`, e.g. an ultralimit of its log-Cesàro
means, satisfies all of `Ax` on ALL sets.)

`covariant_countermodel`: from ANY `δ₀` with `Ax δ₀` and (P) one builds `δ` with `Ax δ`, (P),
and `δ (basin (2^i)) ≥ 1/2` for every `i` (a 1/2-fat injective ray).

Construction: `δ = δ₀/2 + L/2`, `L S = U-lim_k δ₀(S ∩ B(2^k)) / δ₀(B(2^k))` (U a free
ultrafilter): "δ₀ conditioned on the far end of the ray". Covariance survives conditioning
because a basin is invariant under both inverse branches up to ONE point.
-/

namespace Ouroboros.Collatz.CovariantModel
open Filter Set Topology Ouroboros.Collatz

def odd : Set ℕ := {m | m % 2 = 1}
def phi (m : ℕ) : ℕ := (3 * m + 1) / 2

structure Ax (δ : Set ℕ → ℝ) : Prop where
  mono : Monotone δ
  nonneg : ∀ S, 0 ≤ δ S
  le_one : ∀ S, δ S ≤ 1
  add : ∀ S S', Disjoint S S' → δ (S ∪ S') = δ S + δ S'
  single : ∀ n, δ {n} = 0
  dil2 : ∀ S, δ ((fun n => 2 * n) '' S) = δ S / 2
  dilphi : ∀ S, δ (phi '' (S ∩ odd)) = 2 / 3 * δ (S ∩ odd)

/-! ### ultralimits of [0,1]-valued sequences -/

noncomputable def U : Ultrafilter ℕ := hyperfilter ℕ

lemma exists_lim (f : ℕ → ℝ) (hf : ∀ k, f k ∈ Icc (0:ℝ) 1) :
    ∃ y, Tendsto f (U : Filter ℕ) (𝓝 y) := by
  obtain ⟨y, -, hy⟩ := isCompact_Icc.ultrafilter_le_nhds (Ultrafilter.map f U) (by
    rw [Ultrafilter.coe_map]; exact tendsto_principal.2 (Eventually.of_forall hf))
  exact ⟨y, by rw [Ultrafilter.coe_map] at hy; exact hy⟩

open Classical in
noncomputable def ulim (f : ℕ → ℝ) : ℝ :=
  if h : ∃ y, Tendsto f (U : Filter ℕ) (𝓝 y) then h.choose else 0

lemma ulim_spec {f : ℕ → ℝ} {y : ℝ} (h : Tendsto f (U : Filter ℕ) (𝓝 y)) : ulim f = y := by
  have hex : ∃ y, Tendsto f (U : Filter ℕ) (𝓝 y) := ⟨y, h⟩
  unfold ulim; rw [dif_pos hex]; exact tendsto_nhds_unique hex.choose_spec h

lemma tendsto_ulim {f : ℕ → ℝ} (hf : ∀ k, f k ∈ Icc (0:ℝ) 1) :
    Tendsto f (U : Filter ℕ) (𝓝 (ulim f)) := by
  obtain ⟨y, hy⟩ := exists_lim f hf; rw [ulim_spec hy]; exact hy

/-! ### basin facts -/

lemma T_two_mul (n : ℕ) : T (2 * n) = n := by rw [T_even (by omega)]; omega

lemma T_two_pow_mul (k a : ℕ) : T^[k] (2 ^ k * a) = a := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply]
    have e : 2 ^ (k + 1) * a = 2 * (2 ^ k * a) := by ring
    rw [e, T_two_mul, ih]

lemma two_mul_mem {n x : ℕ} (h : n ∈ basin x) : 2 * n ∈ basin x := by
  obtain ⟨k, hk⟩ := h
  exact ⟨k + 1, by rw [Function.iterate_succ_apply, T_two_mul, hk]⟩

lemma mem_of_two_mul {n x : ℕ} (h : 2 * n ∈ basin x) : n ∈ basin x ∨ 2 * n = x := by
  obtain ⟨k, hk⟩ := h
  cases k with
  | zero => right; simpa using hk
  | succ k => left; exact ⟨k, by rwa [Function.iterate_succ_apply, T_two_mul] at hk⟩

lemma T_odd' {m : ℕ} (hm : m ∈ odd) : T m = phi m := T_odd hm

lemma mem_of_phi {m x : ℕ} (hm : m ∈ odd) (h : phi m ∈ basin x) : m ∈ basin x := by
  obtain ⟨k, hk⟩ := h
  exact ⟨k + 1, by rw [Function.iterate_succ_apply, T_odd' hm, hk]⟩

lemma phi_mem {m x : ℕ} (hm : m ∈ odd) (h : m ∈ basin x) : m = x ∨ phi m ∈ basin x := by
  obtain ⟨k, hk⟩ := h
  cases k with
  | zero => left; simpa using hk
  | succ k => right; exact ⟨k, by rwa [Function.iterate_succ_apply, T_odd' hm] at hk⟩

lemma pow_basin_anti {i k : ℕ} (h : i ≤ k) : basin (2 ^ k) ⊆ basin (2 ^ i) := by
  have e : 2 ^ k = 2 ^ (k - i) * 2 ^ i := by rw [← pow_add, Nat.sub_add_cancel h]
  have := basin_subset_iterate (2 ^ k) (k - i)
  rwa [e, T_two_pow_mul, ← e] at this

lemma pow_not_dvd (k : ℕ) : 2 ^ k % 3 ≠ 0 := by
  intro h
  have h3 : 3 ∣ 2 ^ k := Nat.dvd_of_mod_eq_zero h
  have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h3
  omega

/-! ### the construction -/

section
variable {δ₀ : Set ℕ → ℝ} (h : Ax δ₀)
include h

lemma sandwich {A C : Set ℕ} {x : ℕ} (h1 : A ⊆ C) (h2 : C ⊆ A ∪ {x}) : δ₀ C = δ₀ A := by
  apply le_antisymm _ (h.mono h1)
  refine (h.mono h2).trans ?_
  by_cases hx : x ∈ A
  · rw [union_eq_left.2 (singleton_subset_iff.2 hx)]
  · rw [h.add _ _ (disjoint_singleton_right.2 hx), h.single, add_zero]

variable (hB : ∀ k, 0 < δ₀ (basin (2 ^ k)))
include hB

noncomputable def r (δ₀ : Set ℕ → ℝ) (S : Set ℕ) (k : ℕ) : ℝ :=
  δ₀ (S ∩ basin (2 ^ k)) / δ₀ (basin (2 ^ k))

noncomputable def L (δ₀ : Set ℕ → ℝ) (S : Set ℕ) : ℝ := ulim (r δ₀ S)

lemma r_mem (S : Set ℕ) (k : ℕ) : r δ₀ S k ∈ Icc (0:ℝ) 1 :=
  ⟨div_nonneg (h.nonneg _) (hB k).le,
   div_le_one_of_le₀ (h.mono inter_subset_right) (hB k).le⟩

lemma L_tendsto (S : Set ℕ) : Tendsto (r δ₀ S) (U : Filter ℕ) (𝓝 (L δ₀ S)) :=
  tendsto_ulim (r_mem h hB S)

lemma L_mem (S : Set ℕ) : L δ₀ S ∈ Icc (0:ℝ) 1 :=
  isClosed_Icc.mem_of_tendsto (L_tendsto h hB S) (Eventually.of_forall (r_mem h hB S))

lemma L_mono : Monotone (L δ₀) := fun S S' hS =>
  le_of_tendsto_of_tendsto' (L_tendsto h hB S) (L_tendsto h hB S')
    (fun k => div_le_div_of_nonneg_right (h.mono (inter_subset_inter_left _ hS)) (hB k).le)

lemma L_add (S S' : Set ℕ) (hd : Disjoint S S') : L δ₀ (S ∪ S') = L δ₀ S + L δ₀ S' := by
  apply ulim_spec
  have : r δ₀ (S ∪ S') = fun k => r δ₀ S k + r δ₀ S' k := by
    funext k; unfold r
    rw [union_inter_distrib_right, h.add _ _ (hd.mono inter_subset_left inter_subset_left),
      add_div]
  rw [this]; exact (L_tendsto h hB S).add (L_tendsto h hB S')

lemma L_scale {S S' : Set ℕ} {c : ℝ} (hc : ∀ k, r δ₀ S' k = c * r δ₀ S k) :
    L δ₀ S' = c * L δ₀ S := by
  apply ulim_spec
  have : r δ₀ S' = fun k => c * r δ₀ S k := funext hc
  rw [this]; exact (L_tendsto h hB S).const_mul c

lemma L_single (n : ℕ) : L δ₀ {n} = 0 := by
  apply ulim_spec
  have : r δ₀ {n} = fun _ => 0 := by
    funext k; unfold r
    have h1 := h.mono (inter_subset_left : {n} ∩ basin (2 ^ k) ⊆ {n})
    have h2 := h.nonneg ({n} ∩ basin (2 ^ k))
    rw [h.single] at h1
    rw [le_antisymm h1 h2, zero_div]
  rw [this]; exact tendsto_const_nhds

lemma L_dil2 (S : Set ℕ) : L δ₀ ((fun n => 2 * n) '' S) = L δ₀ S / 2 := by
  rw [div_eq_inv_mul]
  apply L_scale h hB
  intro k; unfold r
  have : δ₀ ((fun n => 2 * n) '' S ∩ basin (2 ^ k)) = δ₀ ((fun n => 2 * n) '' (S ∩ basin (2 ^ k))) := by
    apply sandwich h (x := 2 ^ k)
    · rintro _ ⟨n, ⟨hS, hb⟩, rfl⟩; exact ⟨⟨n, hS, rfl⟩, two_mul_mem hb⟩
    · rintro _ ⟨⟨n, hS, rfl⟩, hb⟩
      rcases mem_of_two_mul hb with h' | h'
      · left; exact ⟨n, ⟨hS, h'⟩, rfl⟩
      · right; exact h'
  rw [this, h.dil2]; ring

lemma L_dilphi (S : Set ℕ) : L δ₀ (phi '' (S ∩ odd)) = 2 / 3 * L δ₀ (S ∩ odd) := by
  apply L_scale h hB
  intro k; unfold r
  have e : S ∩ odd ∩ basin (2 ^ k) = (S ∩ basin (2 ^ k)) ∩ odd := by
    ext m; simp only [mem_inter_iff]; tauto
  have : δ₀ (phi '' (S ∩ odd) ∩ basin (2 ^ k)) = δ₀ (phi '' ((S ∩ basin (2 ^ k)) ∩ odd)) := by
    symm
    apply sandwich h (x := phi (2 ^ k))
    · rintro _ ⟨⟨m, ⟨hS, hm⟩, rfl⟩, hb⟩; exact ⟨m, ⟨⟨hS, mem_of_phi hm hb⟩, hm⟩, rfl⟩
    · rintro _ ⟨m, ⟨⟨hS, hb⟩, hm⟩, rfl⟩
      rcases phi_mem hm hb with h' | h'
      · right; rw [h']; rfl
      · left; exact ⟨⟨m, ⟨hS, hm⟩, rfl⟩, h'⟩
  rw [this, h.dilphi, e]; ring

lemma L_ray (i : ℕ) : L δ₀ (basin (2 ^ i)) = 1 := by
  apply ulim_spec
  have hev : ∀ᶠ k in (U : Filter ℕ), r δ₀ (basin (2 ^ i)) k = 1 := by
    have : ∀ᶠ k in (cofinite : Filter ℕ), i ≤ k := by
      rw [Nat.cofinite_eq_atTop]; exact eventually_ge_atTop i
    filter_upwards [hyperfilter_le_cofinite this] with k hk
    unfold r
    rw [inter_eq_right.2 (pow_basin_anti hk), div_self (hB k).ne']
  exact tendsto_const_nhds.congr' (hev.mono fun k hk => hk.symm)

end

/-- **Covariant counter-model.** Any covariant additive `δ₀` with (P) can be modified into a
covariant additive `δ` with (P) that has a `1/2`-fat injective backward ray. -/
theorem covariant_countermodel (δ₀ : Set ℕ → ℝ) (h : Ax δ₀)
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < δ₀ (basin a)) :
    ∃ δ : Set ℕ → ℝ, Ax δ ∧ (∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < δ (basin a)) ∧
      ∃ x : ℕ → ℕ, Function.Injective x ∧ ∀ i, T (x (i + 1)) = x i ∧ 1 / 2 ≤ δ (basin (x i)) := by
  have hB : ∀ k, 0 < δ₀ (basin (2 ^ k)) := fun k => hP _ (Nat.one_le_two_pow) (pow_not_dvd k)
  refine ⟨fun S => δ₀ S / 2 + L δ₀ S / 2, ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩, ?_, ?_⟩
  · intro S S' hS
    have := h.mono hS; have := L_mono h hB hS
    simp only; linarith
  · intro S; have := h.nonneg S; have := (L_mem h hB S).1; linarith
  · intro S; have := h.le_one S; have := (L_mem h hB S).2; linarith
  · intro S S' hd; rw [h.add _ _ hd, L_add h hB _ _ hd]; ring
  · intro n; rw [h.single, L_single h hB]; ring
  · intro S; rw [h.dil2, L_dil2 h hB]; ring
  · intro S; rw [h.dilphi, L_dilphi h hB]; ring
  · intro a ha h3
    have := hP a ha h3; have := (L_mem h hB (basin a)).1; simp only; linarith
  · refine ⟨fun i => 2 ^ i, Nat.pow_right_injective le_rfl, fun i => ⟨?_, ?_⟩⟩
    · simp only; rw [pow_succ, mul_comm, T_two_mul]
    · simp only; rw [L_ray h hB i]; have := h.nonneg (basin (2 ^ i)); linarith

end Ouroboros.Collatz.CovariantModel
