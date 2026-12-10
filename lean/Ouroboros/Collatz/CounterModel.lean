import Mathlib
import Ouroboros.Collatz.FatPoints

/-!
# A counter-model: order axioms + positivity do not exclude a fat ray

CRAFTSMAN, session 20261209-collatz-ii.

`N_iff`, `fat_trichotomy` and the gates theorem use only that `δ` is monotone, `[0,1]`-valued and
superadditive on disjoint sets. Here is such a `δ` which is moreover POSITIVE ON EVERY BASIN
(`δ (basin a) > 0` for all `a ≥ 1`, a stronger form of (P), unconditionally), and which has a
`1/2`-fat backward ray (`2^i`). So (N), RP and the gate hypothesis are NOT consequences of these
axioms plus (P): any proof must use a further property of natural density. The property `δ`
violates is dilation covariance `d(2S) = d(S)/2` (here `δ(2S) = δ(S)` on chain tails).

`δ S = ½·[S ⊇ a tail of {2^j}] + Σ_n (½)^(n+2)·[S ⊇ a tail of {2^j (2n+1)}]`.
-/

namespace Ouroboros.Collatz.CounterModel
open Filter Set Function Ouroboros.Collatz

/-- `S` contains a tail of the doubling chain `{2^j b}`. -/
def Tail (b : ℕ) (S : Set ℕ) : Prop := ∃ J, ∀ j, J ≤ j → 2 ^ j * b ∈ S

open Classical in
noncomputable def chi (b : ℕ) (S : Set ℕ) : ℝ := if Tail b S then 1 else 0

noncomputable def w (n : ℕ) : ℝ := (1 / 2 : ℝ) ^ (n + 2)

noncomputable def δ (S : Set ℕ) : ℝ := (1 / 2) * chi 1 S + ∑' n, w n * chi (2 * n + 1) S

lemma chi_nonneg (b : ℕ) (S : Set ℕ) : 0 ≤ chi b S := by unfold chi; split_ifs <;> norm_num
lemma chi_le_one (b : ℕ) (S : Set ℕ) : chi b S ≤ 1 := by unfold chi; split_ifs <;> norm_num

lemma chi_mono (b : ℕ) {S S' : Set ℕ} (h : S ⊆ S') : chi b S ≤ chi b S' := by
  unfold chi
  by_cases hS : Tail b S
  · obtain ⟨J, hJ⟩ := hS
    have : Tail b S' := ⟨J, fun j hj => h (hJ j hj)⟩
    rw [if_pos this]; split_ifs <;> norm_num
  · rw [if_neg hS]; split_ifs <;> norm_num

lemma chi_superadd (b : ℕ) {S S' : Set ℕ} (hd : Disjoint S S') :
    chi b S + chi b S' ≤ chi b (S ∪ S') := by
  by_cases hS : Tail b S
  · by_cases hS' : Tail b S'
    · exfalso
      obtain ⟨J, hJ⟩ := hS; obtain ⟨J', hJ'⟩ := hS'
      exact Set.disjoint_left.1 hd (hJ (max J J') (le_max_left _ _)) (hJ' (max J J') (le_max_right _ _))
    · have h1 : chi b S' = 0 := by unfold chi; rw [if_neg hS']
      rw [h1, add_zero]; exact chi_mono b subset_union_left
  · have h1 : chi b S = 0 := by unfold chi; rw [if_neg hS]
    rw [h1, zero_add]; exact chi_mono b subset_union_right

lemma w_nonneg (n : ℕ) : 0 ≤ w n := by unfold w; positivity

lemma w_summable : Summable w := by
  have h := (summable_geometric_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num : (1/2:ℝ) < 1))
  have : w = fun n => (1/2:ℝ)^2 * (1/2:ℝ)^n := by
    funext n; unfold w; ring
  rw [this]; exact h.mul_left _

lemma w_tsum : ∑' n, w n = 1 / 2 := by
  have : w = fun n => (1/2:ℝ)^2 * (1/2:ℝ)^n := by
    funext n; unfold w; ring
  rw [this, tsum_mul_left, tsum_geometric_of_lt_one (by norm_num) (by norm_num)]; norm_num

lemma term_summable (S : Set ℕ) : Summable (fun n => w n * chi (2 * n + 1) S) :=
  Summable.of_nonneg_of_le (fun n => mul_nonneg (w_nonneg n) (chi_nonneg _ _))
    (fun n => by have := chi_le_one (2*n+1) S; have := w_nonneg n; nlinarith) w_summable

lemma δ_nonneg (S : Set ℕ) : 0 ≤ δ S := by
  unfold δ
  have := chi_nonneg 1 S
  have : 0 ≤ ∑' n, w n * chi (2 * n + 1) S :=
    tsum_nonneg (fun n => mul_nonneg (w_nonneg n) (chi_nonneg _ _))
  positivity

lemma δ_le_one (S : Set ℕ) : δ S ≤ 1 := by
  unfold δ
  have h1 := chi_le_one 1 S
  have h2 : ∑' n, w n * chi (2 * n + 1) S ≤ ∑' n, w n :=
    Summable.tsum_le_tsum (fun n => by have := chi_le_one (2*n+1) S; have := w_nonneg n; nlinarith)
      (term_summable S) w_summable
  rw [w_tsum] at h2
  linarith

lemma δ_mono : Monotone δ := by
  intro S S' h
  unfold δ
  have h1 := chi_mono 1 h
  have h2 : ∑' n, w n * chi (2 * n + 1) S ≤ ∑' n, w n * chi (2 * n + 1) S' :=
    Summable.tsum_le_tsum (fun n => mul_le_mul_of_nonneg_left (chi_mono _ h) (w_nonneg n))
      (term_summable S) (term_summable S')
  linarith

lemma δ_superadd (S S' : Set ℕ) (hd : Disjoint S S') : δ S + δ S' ≤ δ (S ∪ S') := by
  unfold δ
  have h1 := chi_superadd 1 hd
  have h2 : ∑' n, w n * chi (2 * n + 1) S + ∑' n, w n * chi (2 * n + 1) S'
      ≤ ∑' n, w n * chi (2 * n + 1) (S ∪ S') := by
    rw [← Summable.tsum_add (term_summable S) (term_summable S')]
    exact Summable.tsum_le_tsum
      (fun n => by rw [← mul_add]; exact mul_le_mul_of_nonneg_left (chi_superadd _ hd) (w_nonneg n))
      ((term_summable S).add (term_summable S')) (term_summable _)
  linarith

lemma T_two_pow_mul (k a : ℕ) : T^[k] (2 ^ k * a) = a := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply]
    have e : 2 ^ (k + 1) * a = 2 * (2 ^ k * a) := by ring
    have : T (2 ^ (k + 1) * a) = 2 ^ k * a := by
      rw [e, T_even (by omega)]; omega
    rw [this, ih]

lemma two_pow_mul_mem_basin (k a : ℕ) : 2 ^ k * a ∈ basin a := ⟨k, T_two_pow_mul k a⟩

lemma tail_basin {e b : ℕ} : Tail b (basin (2 ^ e * b)) := by
  refine ⟨e, fun j hj => ?_⟩
  have : 2 ^ j * b = 2 ^ (j - e) * (2 ^ e * b) := by
    rw [← mul_assoc, ← pow_add, Nat.sub_add_cancel hj]
  rw [this]; exact two_pow_mul_mem_basin _ _

/-- (P) in its strongest form: `δ` is positive on the basin of every `a ≥ 1`. -/
theorem δ_basin_pos (a : ℕ) (ha : 1 ≤ a) : 0 < δ (basin a) := by
  obtain ⟨e, m, hm, rfl⟩ := Nat.exists_eq_two_pow_mul_odd (n := a) (by omega)
  obtain ⟨n, rfl⟩ := hm
  have hc : chi (2 * n + 1) (basin (2 ^ e * (2 * n + 1))) = 1 := by
    unfold chi; rw [if_pos tail_basin]
  have hle : w n * chi (2 * n + 1) (basin (2 ^ e * (2 * n + 1)))
      ≤ ∑' k, w k * chi (2 * k + 1) (basin (2 ^ e * (2 * n + 1))) :=
    (term_summable _).le_tsum n (fun k _ => mul_nonneg (w_nonneg k) (chi_nonneg _ _))
  rw [hc, mul_one] at hle
  have : 0 < w n := by unfold w; positivity
  have := chi_nonneg 1 (basin (2 ^ e * (2 * n + 1)))
  unfold δ; linarith

lemma fat_pow (i : ℕ) : 1 / 2 ≤ δ (basin (2 ^ i)) := by
  have hc : chi 1 (basin (2 ^ i)) = 1 := by
    unfold chi; rw [if_pos (by simpa using (tail_basin (e := i) (b := 1)))]
  have : 0 ≤ ∑' n, w n * chi (2 * n + 1) (basin (2 ^ i)) :=
    tsum_nonneg (fun n => mul_nonneg (w_nonneg n) (chi_nonneg _ _))
  unfold δ; rw [hc]; linarith

/-- The doubling ray `2^i` is `1/2`-fat. -/
theorem fat_ray : ∃ x : ℕ → ℕ, Injective x ∧ ∀ i, T (x (i + 1)) = x i ∧ 1 / 2 ≤ δ (basin (x i)) := by
  refine ⟨fun i => 2 ^ i, Nat.pow_right_injective (le_refl 2), fun i => ⟨?_, ?_⟩⟩
  · show T (2 ^ (i + 1)) = 2 ^ i
    have := T_two_pow_mul 1 (2 ^ i); simp only [Function.iterate_one] at this
    rw [← this]; ring_nf
  · exact fat_pow i

/-- **Counter-model.** There is a monotone, `[0,1]`-valued, superadditive set function, positive on
every basin of every `a ≥ 1`, with a `1/2`-fat injective backward ray; in particular `(N)` fails for it. -/
theorem countermodel : ∃ δ : Set ℕ → ℝ, Monotone δ ∧ (∀ S, 0 ≤ δ S) ∧ (∀ S, δ S ≤ 1) ∧
    (∀ S S' : Set ℕ, Disjoint S S' → δ S + δ S' ≤ δ (S ∪ S')) ∧
    (∀ a, 1 ≤ a → 0 < δ (basin a)) ∧
    (∃ x : ℕ → ℕ, Injective x ∧ ∀ i, T (x (i + 1)) = x i ∧ 1 / 2 ≤ δ (basin (x i))) ∧
    ¬ Tendsto (fun a => δ (basin a)) atTop (nhds 0) := by
  refine ⟨δ, δ_mono, δ_nonneg, δ_le_one, δ_superadd, δ_basin_pos, fat_ray, ?_⟩
  intro hT
  have hev := (tendsto_order.1 hT).2 (1/2) (by norm_num)
  obtain ⟨M, hM⟩ := Filter.eventually_atTop.1 hev
  have : (2:ℕ) ^ M ≥ M := Nat.lt_two_pow_self.le
  have h1 := hM (2 ^ M) this
  have h2 := fat_pow M
  linarith

end Ouroboros.Collatz.CounterModel
