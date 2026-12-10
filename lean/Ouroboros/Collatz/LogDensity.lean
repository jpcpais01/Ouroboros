import Mathlib
import Ouroboros.Collatz.Basins
import Ouroboros.Collatz.FatPoints

/-!
# Logarithmic density, and `d̲ ≤ d̲_log ≤ d̄_log ≤ d̄`

Session 20261210-collatz-iii, ARCHITECT (T011).

We use the weights `w n = 1/(n+1)` on `n ∈ [0, N)`:
`logCnt S N = (∑_{n<N, n∈S} 1/(n+1)) / H_N`, `H_N = ∑_{n<N} 1/(n+1)`.
This shift by one changes `∑_{1≤n<N, n∈S} 1/n` by a bounded amount (`∑ 1/(n(n+1)) < ∞`, plus the
term `n = 0`), and `H_N → ∞`, so `limsup`/`liminf` are the usual upper/lower log densities.

Main results (no `sorry`):
* `logSum_eq` (exact Abel summation): `L_S(N) = cnt S N + ∑_{n<N} cnt S n / (n+1)`, i.e. the log
  average is an explicit average of the Cesàro averages `cnt S n = #(S∩[0,n))/n`.
* `lowerDensity_le_lowerLogDensity`, `lowerLogDensity_le_upperLogDensity`,
  `upperLogDensity_le_upperDensity`: `d̲ ≤ d̲_log ≤ d̄_log ≤ d̄`.
* `upperLogDensity_mono`, nonnegativity: the facts used by the fat-point library.
-/

namespace Ouroboros.Collatz

open Filter Finset

section LogDensity

/-- Harmonic weight `1/(n+1)`. -/
noncomputable def hw (n : ℕ) : ℝ := 1 / ((n : ℝ) + 1)

/-- `H_N = ∑_{n<N} 1/(n+1)`. -/
noncomputable def harm (N : ℕ) : ℝ := ∑ n ∈ range N, hw n

/-- `L_S(N) = ∑_{n<N, n∈S} 1/(n+1)`. -/
noncomputable def logSum (S : Set ℕ) (N : ℕ) : ℝ := by
  classical exact ∑ n ∈ (range N).filter (· ∈ S), hw n

/-- The log-weighted counting function `L_S(N)/H_N`. -/
noncomputable def logCnt (S : Set ℕ) (N : ℕ) : ℝ := logSum S N / harm N

noncomputable def upperLogDensity (S : Set ℕ) : ℝ := limsup (logCnt S) atTop
noncomputable def lowerLogDensity (S : Set ℕ) : ℝ := liminf (logCnt S) atTop

lemma hw_pos (n : ℕ) : 0 < hw n := by unfold hw; positivity
lemma hw_le_one (n : ℕ) : hw n ≤ 1 := by
  unfold hw; rw [div_le_one (by positivity)]; have : (0 : ℝ) ≤ n := n.cast_nonneg; linarith

lemma harm_nonneg (N : ℕ) : 0 ≤ harm N := sum_nonneg fun n _ => (hw_pos n).le

lemma harm_tendsto : Tendsto harm atTop atTop := by
  have := Real.tendsto_sum_range_one_div_nat_succ_atTop
  unfold harm hw; exact this

lemma logSum_nonneg (S : Set ℕ) (N : ℕ) : 0 ≤ logSum S N := by
  classical
  unfold logSum; exact sum_nonneg fun n _ => (hw_pos n).le

lemma logSum_le_harm (S : Set ℕ) (N : ℕ) : logSum S N ≤ harm N := by
  classical
  unfold logSum harm
  exact sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun n _ _ => (hw_pos n).le

lemma logCnt_nonneg (S : Set ℕ) (N : ℕ) : 0 ≤ logCnt S N :=
  div_nonneg (logSum_nonneg S N) (harm_nonneg N)

lemma logCnt_le_one (S : Set ℕ) (N : ℕ) : logCnt S N ≤ 1 := by
  unfold logCnt
  rcases (harm_nonneg N).eq_or_lt with h | h
  · rw [← h, div_zero]; norm_num
  · rw [div_le_one h]; exact logSum_le_harm S N

/-- Counting function `A(N) = #(S ∩ [0,N))` as a real. -/
noncomputable def acnt (S : Set ℕ) (N : ℕ) : ℝ := by
  classical exact (((range N).filter (· ∈ S)).card : ℝ)

lemma cnt_eq (S : Set ℕ) (N : ℕ) : cnt S N = acnt S N / N := by
  classical
  unfold cnt acnt; congr

lemma acnt_succ (S : Set ℕ) (N : ℕ) :
    acnt S (N + 1) = acnt S N + (by classical exact if N ∈ S then 1 else 0) := by
  classical
  unfold acnt
  rw [card_filter, card_filter, sum_range_succ]
  push_cast
  split_ifs <;> simp

lemma logSum_succ (S : Set ℕ) (N : ℕ) :
    logSum S (N + 1) = logSum S N + (by classical exact if N ∈ S then hw N else 0) := by
  classical
  unfold logSum
  rw [sum_filter, sum_filter, sum_range_succ]

/-- **Abel summation, exact.** `L_S(N) = cnt S N + ∑_{n<N} cnt S n · 1/(n+1)`. -/
theorem logSum_eq (S : Set ℕ) (N : ℕ) :
    logSum S N = cnt S N + ∑ n ∈ range N, cnt S n * hw n := by
  classical
  induction N with
  | zero => simp [logSum, cnt]
  | succ N ih =>
    rw [logSum_succ, ih, sum_range_succ, cnt_eq, cnt_eq, acnt_succ]
    have hN : (0 : ℝ) < (N : ℝ) + 1 := by positivity
    rcases Nat.eq_zero_or_pos N with rfl | hpos
    · simp [acnt, hw]
    · have hNr : (0 : ℝ) < N := by exact_mod_cast hpos
      simp only [hw]
      push_cast
      split_ifs <;> field_simp <;> ring

lemma bddA (S : Set ℕ) : IsBoundedUnder (· ≤ ·) atTop (logCnt S) :=
  isBoundedUnder_of ⟨1, fun N => logCnt_le_one S N⟩
lemma bddB (S : Set ℕ) : IsBoundedUnder (· ≥ ·) atTop (logCnt S) :=
  isBoundedUnder_of ⟨0, fun N => logCnt_nonneg S N⟩

theorem lowerLogDensity_le_upperLogDensity (S : Set ℕ) :
    lowerLogDensity S ≤ upperLogDensity S :=
  liminf_le_limsup (bddA S) (bddB S)

lemma upperDensity_nonneg (S : Set ℕ) : 0 ≤ upperDensity S :=
  (lowerDensity_nonneg S).trans (lower_le_upper S)

/-- **`d̄_log ≤ d̄`.** -/
theorem upperLogDensity_le_upperDensity (S : Set ℕ) : upperLogDensity S ≤ upperDensity S := by
  set u := upperDensity S
  have hu0 : 0 ≤ u := upperDensity_nonneg S
  apply le_of_forall_pos_lt_add
  intro ε hε
  -- eventually cnt ≤ u + ε/2
  have hev : ∀ᶠ n in atTop, cnt S n < u + ε / 2 :=
    eventually_lt_of_limsup_lt (show upperDensity S < u + ε / 2 by linarith) (bdd_above S)
  obtain ⟨n0, hn0⟩ := eventually_atTop.1 hev
  -- eventually (n0 + 1) / H_N < ε/4
  have hH : ∀ᶠ N in atTop, 0 < harm N ∧ (n0 + 1 : ℝ) / harm N < ε / 4 := by
    have h := harm_tendsto.eventually_gt_atTop (4 * (n0 + 1) / ε)
    filter_upwards [h] with N hN
    have hpos : 0 < harm N := lt_of_le_of_lt (by positivity) hN
    refine ⟨hpos, ?_⟩
    rw [div_lt_iff₀ hpos]
    rw [div_lt_iff₀ hε] at hN
    nlinarith
  have hbound : ∀ᶠ N in atTop, logCnt S N ≤ u + 3 * ε / 4 := by
    filter_upwards [hH] with N hN
    obtain ⟨hpos, hN⟩ := hN
    unfold logCnt
    rw [div_le_iff₀ hpos, logSum_eq]
    -- termwise: cnt n * hw n ≤ (u + ε/2) * hw n + (if n < n0 then 1 else 0)
    have hterm : ∀ n ∈ range N, cnt S n * hw n ≤
        (u + ε / 2) * hw n + (if n < n0 then 1 else 0) := by
      intro n _
      split_ifs with h
      · have h1 : cnt S n * hw n ≤ 1 := by
          have := cnt_le_one S n; have := cnt_nonneg S n; have := hw_pos n
          have := hw_le_one n; nlinarith
        have : 0 ≤ (u + ε / 2) * hw n := by have := hw_pos n; positivity
        linarith
      · have := hn0 n (by omega)
        have := hw_pos n
        nlinarith
    have hsum := sum_le_sum hterm
    rw [sum_add_distrib, ← mul_sum] at hsum
    have hind : ∑ n ∈ range N, (if n < n0 then (1 : ℝ) else 0) ≤ n0 := by
      rw [sum_boole]
      have : ((range N).filter (· < n0)) ⊆ range n0 := by
        intro n; simp only [mem_filter, mem_range]; omega
      have := card_le_card this
      simp only [card_range] at this
      exact_mod_cast this
    have hc := cnt_le_one S N
    have hfrac : (n0 + 1 : ℝ) < ε / 4 * harm N := by rwa [div_lt_iff₀ hpos] at hN
    change cnt S N + ∑ n ∈ range N, cnt S n * hw n ≤ (u + 3 * ε / 4) * harm N
    unfold harm at hfrac ⊢
    nlinarith
  have := limsup_le_of_le (bddB S).isCoboundedUnder_le hbound
  show upperLogDensity S < u + ε
  unfold upperLogDensity; linarith

/-- **`d̲ ≤ d̲_log`.** -/
theorem lowerDensity_le_lowerLogDensity (S : Set ℕ) : lowerDensity S ≤ lowerLogDensity S := by
  set l := lowerDensity S
  have hl1 : l ≤ 1 := lowerDensity_le_one S
  apply le_of_forall_pos_lt_add
  intro ε hε
  have hev : ∀ᶠ n in atTop, l - ε / 2 < cnt S n :=
    eventually_lt_of_lt_liminf (show l - ε / 2 < lowerDensity S by linarith) (bdd_below S)
  obtain ⟨n0, hn0⟩ := eventually_atTop.1 hev
  have hH : ∀ᶠ N in atTop, 0 < harm N ∧ (n0 : ℝ) / harm N < ε / 4 := by
    have h := harm_tendsto.eventually_gt_atTop (4 * (n0 + 1) / ε)
    filter_upwards [h] with N hN
    have hpos : 0 < harm N := lt_of_le_of_lt (by positivity) hN
    refine ⟨hpos, ?_⟩
    rw [div_lt_iff₀ hpos]
    rw [div_lt_iff₀ hε] at hN
    nlinarith
  have hbound : ∀ᶠ N in atTop, l - 3 * ε / 4 ≤ logCnt S N := by
    filter_upwards [hH] with N hN
    obtain ⟨hpos, hN⟩ := hN
    unfold logCnt
    rw [le_div_iff₀ hpos, logSum_eq]
    have hterm : ∀ n ∈ range N,
        (l - ε / 2) * hw n - (if n < n0 then 1 else 0) ≤ cnt S n * hw n := by
      intro n _
      split_ifs with h
      · have : (l - ε / 2) * hw n ≤ 1 := by
          have := hw_pos n; have := hw_le_one n
          nlinarith
        have : 0 ≤ cnt S n * hw n := mul_nonneg (cnt_nonneg S n) (hw_pos n).le
        linarith
      · have := hn0 n (by omega)
        have := hw_pos n
        nlinarith
    have hsum := sum_le_sum hterm
    rw [sum_sub_distrib, ← mul_sum] at hsum
    have hind : ∑ n ∈ range N, (if n < n0 then (1 : ℝ) else 0) ≤ n0 := by
      rw [sum_boole]
      have : ((range N).filter (· < n0)) ⊆ range n0 := by
        intro n; simp only [mem_filter, mem_range]; omega
      have := card_le_card this
      simp only [card_range] at this
      exact_mod_cast this
    have hc := cnt_nonneg S N
    have hfrac : (n0 : ℝ) < ε / 4 * harm N := by rwa [div_lt_iff₀ hpos] at hN
    change (l - 3 * ε / 4) * harm N ≤ cnt S N + ∑ n ∈ range N, cnt S n * hw n
    unfold harm at hfrac ⊢
    nlinarith
  have := le_liminf_of_le (bddA S).isCoboundedUnder_ge hbound
  show l < lowerLogDensity S + ε
  unfold lowerLogDensity; linarith

/-- The chain `d̲ ≤ d̲_log ≤ d̄_log ≤ d̄`. -/
theorem density_chain (S : Set ℕ) :
    lowerDensity S ≤ lowerLogDensity S ∧ lowerLogDensity S ≤ upperLogDensity S ∧
      upperLogDensity S ≤ upperDensity S :=
  ⟨lowerDensity_le_lowerLogDensity S, lowerLogDensity_le_upperLogDensity S,
    upperLogDensity_le_upperDensity S⟩

lemma logSum_mono {S S' : Set ℕ} (h : S ⊆ S') (N : ℕ) : logSum S N ≤ logSum S' N := by
  classical
  unfold logSum
  exact sum_le_sum_of_subset_of_nonneg (fun n hn => by
    simp only [mem_filter] at hn ⊢; exact ⟨hn.1, h hn.2⟩) fun n _ _ => (hw_pos n).le

theorem upperLogDensity_mono : Monotone upperLogDensity := by
  intro S S' h
  exact limsup_le_limsup (Eventually.of_forall fun N =>
    div_le_div_of_nonneg_right (logSum_mono h N) (harm_nonneg N))
    (bddB S).isCoboundedUnder_le (bddA S')

lemma upperLogDensity_nonneg (S : Set ℕ) : 0 ≤ upperLogDensity S :=
  (lowerDensity_nonneg S).trans
    ((lowerDensity_le_lowerLogDensity S).trans (lowerLogDensity_le_upperLogDensity S))

lemma lowerDensity_le_upperLogDensity (S : Set ℕ) : lowerDensity S ≤ upperLogDensity S :=
  (lowerDensity_le_lowerLogDensity S).trans (lowerLogDensity_le_upperLogDensity S)

end LogDensity

end Ouroboros.Collatz
