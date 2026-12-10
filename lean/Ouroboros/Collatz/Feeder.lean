import Mathlib
import Ouroboros.Collatz.Basins
import Ouroboros.Collatz.FatPoints
import Ouroboros.Collatz.LogDensity

/-!
# Feeders, rays and the entrance–trace identity

Session 20261210-collatz-iii, ARCHITECT (T011; Lean breakout planned in T009 §5).

* `basin_ray_eventually_above` : along an injective backward ray `T (x (i+1)) = x i`, the least
  element of the tree tends to infinity: for every `M`, eventually every `n ∈ B(x i)` is `> M`.
  (Pure, no hypotheses.)
* `noFatRay_of_feeder` : the skeleton of Theorem M ⇒ Theorem R. For ANY nonnegative set
  function `δ`, if trees all of whose elements exceed `M` have `δ ≤ ε M` with `ε M → 0`
  (the "feeder/atom bound", Theorem M as repaired by the Skeptic in T010: no rate), then
  `δ(B(x i)) → 0` along every injective backward ray.
* `N_iff_finite_of_P_feeder` : instantiated with the natural lower density and combined with
  `N_iff_of_P_lowerDensity`: under (P) and the feeder bound, `(N) ⟺ every orbit is finite`.
* `entrance_trace` : the Visionary's identity (T008 §1, audited V-040): for `x < 2Y`,
  `#(B(x) ∩ [2Y,N)) = ∑_{x' ∈ B(x) ∩ [Y,2Y)} E_{Y,N}(x')`, where `E_{Y,N}(x')` counts the
  `n ∈ [2Y,N)` whose first orbit value below `2Y` is `x'`.
* `ceiling_nat` : the Skeptic's ceiling (T010 §3, V-041): `a < 2^k ⇒ T^k a < 3^(m)`, `m` the
  number of odd steps among the first `k`.
-/

namespace Ouroboros.Collatz

open Filter Function

/-! ### The ray lemma -/

/-- A point lies in the trees of only finitely many points of an injective backward ray. -/
theorem basin_ray_not_mem_eventually (x : ℕ → ℕ) (hinj : Injective x)
    (hray : ∀ i, T (x (i + 1)) = x i) (n : ℕ) : ∃ I, ∀ i, I ≤ i → n ∉ basin (x i) := by
  -- `x i` maps to `x j` for `j ≤ i`
  have hdown : ∀ i d, T^[d] (x (i + d)) = x i := by
    intro i d
    induction d generalizing i with
    | zero => rfl
    | succ d ih =>
      rw [show i + (d + 1) = (i + 1) + d by omega, Function.iterate_succ_apply', ih (i + 1), hray]
  -- membership is downward closed along the ray
  have hmono : ∀ i j, j ≤ i → n ∈ basin (x i) → n ∈ basin (x j) := by
    intro i j hji hn
    obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hji
    exact basin_trans hn ⟨d, hdown j d⟩
  by_contra hcon
  push Not at hcon
  have hall : ∀ i, n ∈ basin (x i) := by
    intro i
    obtain ⟨j, hij, hj⟩ := hcon (i)
    exact hmono j i hij hj
  -- hit times
  choose k hk using hall
  -- `x 0` is hit at times `k 0` and `k i + i`; pick `i = k 0 + 1` so these differ
  set i := k 0 + 1
  have h0 : T^[k 0] n = x 0 := hk 0
  have h1 : T^[k i + i] n = x 0 := by
    rw [Nat.add_comm, Function.iterate_add_apply, hk i]
    simpa using hdown 0 i
  obtain ⟨p, hp⟩ : ∃ p, p = k i + i - k 0 := ⟨_, rfl⟩
  have hp1 : 0 < p := by omega
  have hper : Function.IsPeriodicPt T p (T^[k 0] n) := by
    show T^[p] (T^[k 0] n) = T^[k 0] n
    rw [← Function.iterate_add_apply, show p + k 0 = k i + i by omega, h1, h0]
  -- every orbit value lies in a finite set
  have hfin : ∀ j, T^[j] n ∈ Finset.image (fun t => T^[t] n) (Finset.range (k 0 + p)) := by
    intro j
    rw [Finset.mem_image]
    rcases lt_or_ge j (k 0) with hj | hj
    · exact ⟨j, Finset.mem_range.2 (by omega), rfl⟩
    · refine ⟨k 0 + (j - k 0) % p, Finset.mem_range.2 ?_, ?_⟩
      · have := Nat.mod_lt (j - k 0) hp1; omega
      · rw [Nat.add_comm, Function.iterate_add_apply, hper.iterate_mod_apply,
          ← Function.iterate_add_apply, show j - k 0 + k 0 = j by omega]
  have hsub : Set.range x ⊆ ↑(Finset.image (fun t => T^[t] n) (Finset.range (k 0 + p))) := by
    rintro _ ⟨j, rfl⟩
    rw [← hk j]; exact hfin _
  exact (Set.infinite_range_of_injective hinj) ((Finset.finite_toSet _).subset hsub)

/-- **Ray lemma.** Along an injective backward ray, `min B(x i) → ∞`. -/
theorem basin_ray_eventually_above (x : ℕ → ℕ) (hinj : Injective x)
    (hray : ∀ i, T (x (i + 1)) = x i) (M : ℕ) :
    ∀ᶠ i in atTop, ∀ n ∈ basin (x i), M < n := by
  choose I hI using basin_ray_not_mem_eventually x hinj hray
  rw [eventually_atTop]
  refine ⟨(Finset.range (M + 1)).sup I, fun i hi n hn => ?_⟩
  by_contra hle
  push Not at hle
  have : I n ≤ (Finset.range (M + 1)).sup I := Finset.le_sup (Finset.mem_range.2 (by omega))
  exact hI n i (by omega) hn

/-! ### Theorem M ⇒ Theorem R (skeleton) -/

/-- **No fat ray from a feeder bound.** For any nonnegative set function `δ`: if every tree all of
whose elements exceed `M` has `δ ≤ ε M`, with `ε M → 0`, then `δ (B (x i)) → 0` along every
injective backward ray. (Theorem M, in the rate-free form of the Skeptic's repair T010 §1,
is exactly the hypothesis `hfeed` with `δ` = upper log density.) -/
theorem noFatRay_of_feeder (δ : Set ℕ → ℝ) (hnn : ∀ S, 0 ≤ δ S) (ε : ℕ → ℝ)
    (hε : Tendsto ε atTop (nhds 0))
    (hfeed : ∀ M z, (∀ n ∈ basin z, M < n) → δ (basin z) ≤ ε M) :
    ∀ x : ℕ → ℕ, Injective x → (∀ i, T (x (i + 1)) = x i) →
      Tendsto (fun i => δ (basin (x i))) atTop (nhds 0) := by
  intro x hinj hray
  rw [Metric.tendsto_atTop]
  intro η hη
  obtain ⟨M, hM⟩ := eventually_atTop.1 (hε.eventually (gt_mem_nhds hη))
  obtain ⟨I, hI⟩ := eventually_atTop.1 (basin_ray_eventually_above x hinj hray M)
  refine ⟨I, fun i hi => ?_⟩
  have h1 := hfeed M (x i) (hI i hi)
  have h2 := hM M le_rfl
  rw [Real.dist_eq, sub_zero, abs_of_nonneg (hnn _)]
  linarith

/-- The fat-ray half of `N_iff_of_P_lowerDensity`, from a feeder bound for ANY set function
dominating the natural lower density (e.g. the upper log density, see `LogDensity.lean`). -/
theorem noFatRay_lowerDensity_of_feeder (δ : Set ℕ → ℝ) (hle : ∀ S, lowerDensity S ≤ δ S)
    (ε : ℕ → ℝ) (hε : Tendsto ε atTop (nhds 0))
    (hfeed : ∀ M z, (∀ n ∈ basin z, M < n) → δ (basin z) ≤ ε M) :
    ∀ η > 0, ¬ ∃ x : ℕ → ℕ, Injective x ∧ ∀ i, T (x (i + 1)) = x i ∧
      η ≤ lowerDensity (basin (x i)) := by
  rintro η hη ⟨x, hinj, hx⟩
  have hfeed' : ∀ M z, (∀ n ∈ basin z, M < n) → lowerDensity (basin z) ≤ ε M :=
    fun M z h => (hle _).trans (hfeed M z h)
  have ht := noFatRay_of_feeder lowerDensity lowerDensity_nonneg ε hε hfeed' x hinj
    (fun i => (hx i).1)
  obtain ⟨I, hI⟩ := eventually_atTop.1 (ht.eventually (gt_mem_nhds hη))
  exact absurd (hx I).2 (not_le.2 (hI I le_rfl))

/-- **Theorem M + (P) ⇒ ((N) ⟺ no divergent orbit).** With Mazur's (P) (lower-density form) and a
feeder bound for any `δ ≥ lowerDensity`, the lower-density (N) is equivalent to: every orbit is
finite. -/
theorem N_iff_finite_of_P_feeder
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a))
    (δ : Set ℕ → ℝ) (hle : ∀ S, lowerDensity S ≤ δ S)
    (ε : ℕ → ℝ) (hε : Tendsto ε atTop (nhds 0))
    (hfeed : ∀ M z, (∀ n ∈ basin z, M < n) → δ (basin z) ≤ ε M) :
    Tendsto (fun a => lowerDensity (basin a)) atTop (nhds 0) ↔ ∀ n, (orbit n).Finite := by
  rw [N_iff_of_P_lowerDensity hP]
  exact ⟨fun h => h.1, fun h => ⟨h, noFatRay_lowerDensity_of_feeder δ hle ε hε hfeed⟩⟩

/-- **Theorem R from Theorem M, in log density.** If the (rate-free) Theorem M holds,
`d̄_log(B(z)) ≤ ε(M)` whenever `min B(z) > M`, with `ε → 0`, then `d̄_log(B(x i)) → 0` along every
injective backward ray. -/
theorem noFatRay_upperLog_of_feeder (ε : ℕ → ℝ) (hε : Tendsto ε atTop (nhds 0))
    (hfeed : ∀ M z, (∀ n ∈ basin z, M < n) → upperLogDensity (basin z) ≤ ε M) :
    ∀ x : ℕ → ℕ, Injective x → (∀ i, T (x (i + 1)) = x i) →
      Tendsto (fun i => upperLogDensity (basin (x i))) atTop (nhds 0) :=
  noFatRay_of_feeder upperLogDensity upperLogDensity_nonneg ε hε hfeed

/-- **(P) + Theorem M (log form) ⇒ ((N) in lower density ⟺ no divergent orbit).** -/
theorem N_iff_finite_of_P_logFeeder
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a))
    (ε : ℕ → ℝ) (hε : Tendsto ε atTop (nhds 0))
    (hfeed : ∀ M z, (∀ n ∈ basin z, M < n) → upperLogDensity (basin z) ≤ ε M) :
    Tendsto (fun a => lowerDensity (basin a)) atTop (nhds 0) ↔ ∀ n, (orbit n).Finite :=
  N_iff_finite_of_P_feeder hP upperLogDensity lowerDensity_le_upperLogDensity ε hε hfeed

/-! ### The entrance–trace identity (Visionary T008 §1) -/

/-- `n` enters the region `[0, 2Y)` for the first time at the value `x'`. -/
def Enters (Y n x' : ℕ) : Prop :=
  ∃ k, T^[k] n = x' ∧ x' < 2 * Y ∧ ∀ j < k, 2 * Y ≤ T^[j] n

/-- The first entry point is unique. -/
theorem Enters.unique {Y n a b : ℕ} (ha : Enters Y n a) (hb : Enters Y n b) : a = b := by
  obtain ⟨k, hk, ha2, hka⟩ := ha
  obtain ⟨l, hl, hb2, hlb⟩ := hb
  rcases lt_trichotomy k l with h | rfl | h
  · have := hlb k h; omega
  · rw [← hk, ← hl]
  · have := hka l h; omega

/-- A first entry from `n ≥ 2Y` lands in the window `[Y, 2Y)` (it is a halving step). -/
theorem Enters.ge {Y n x' : ℕ} (hn : 2 * Y ≤ n) (h : Enters Y n x') : Y ≤ x' := by
  obtain ⟨k, hk, hx2, hpre⟩ := h
  rcases k with _ | k
  · simp at hk; omega
  · have hprev := hpre k (Nat.lt_succ_self k)
    rw [Function.iterate_succ_apply'] at hk
    set m := T^[k] n
    rcases Nat.mod_two_eq_zero_or_one m with h | h
    · rw [T_even h] at hk; omega
    · rw [T_odd h] at hk; omega

/-- Entrance counts `E_{Y,N}(x') = #{n ∈ [2Y, N) : n first enters [0,2Y) at x'}`. -/
noncomputable def entr (Y N x' : ℕ) : ℕ := by
  classical exact ((Finset.Ico (2 * Y) N).filter (fun n => Enters Y n x')).card

/-- The trace of the tree `B(x)` in the window `W_Y = [Y, 2Y)`. -/
noncomputable def trace (Y x : ℕ) : Finset ℕ := by
  classical exact (Finset.Ico Y (2 * Y)).filter (· ∈ basin x)

/-- `#(B(x) ∩ [2Y, N))`. -/
noncomputable def basinCount (x Y N : ℕ) : ℕ := by
  classical exact ((Finset.Ico (2 * Y) N).filter (· ∈ basin x)).card

/-- **Entrance–trace identity** (Visionary T008 §1; audited by the Skeptic, V-040).
For `x < 2Y`: `#(B(x) ∩ [2Y,N)) = ∑_{x' ∈ B(x) ∩ [Y,2Y)} E_{Y,N}(x')`. No hypothesis. -/
theorem entrance_trace (Y N x : ℕ) (hx : x < 2 * Y) :
    basinCount x Y N = ∑ x' ∈ trace Y x, entr Y N x' := by
  classical
  unfold basinCount trace entr
  rw [← Finset.card_biUnion]
  · congr 1
    ext n
    simp only [Finset.mem_filter, Finset.mem_Ico, Finset.mem_biUnion]
    constructor
    · rintro ⟨⟨h2Y, hN⟩, ⟨t, ht⟩⟩
      -- first time below 2Y
      have hex : ∃ k, T^[k] n < 2 * Y := ⟨t, by omega⟩
      set k := Nat.find hex
      have hk : T^[k] n < 2 * Y := Nat.find_spec hex
      have hpre : ∀ j < k, 2 * Y ≤ T^[j] n := fun j hj => not_lt.1 (Nat.find_min hex hj)
      have hent : Enters Y n (T^[k] n) := ⟨k, rfl, hk, hpre⟩
      have hkt : k ≤ t := Nat.find_min' hex (by omega)
      refine ⟨T^[k] n, ⟨⟨hent.ge h2Y, hk⟩, ⟨t - k, ?_⟩⟩, ⟨h2Y, hN⟩, hent⟩
      rw [← Function.iterate_add_apply, show t - k + k = t by omega, ht]
    · rintro ⟨x', ⟨_, hx'⟩, ⟨h2Y, hN⟩, hent⟩
      obtain ⟨k, hk, _, _⟩ := hent
      exact ⟨⟨h2Y, hN⟩, basin_trans ⟨k, hk⟩ hx'⟩
  · intro a _ b _ hab
    simp only [Function.onFun]
    rw [Finset.disjoint_left]
    intro n hna hnb
    simp only [Finset.mem_filter] at hna hnb
    exact hab (hna.2.unique hnb.2)

/-! ### The ternary ceiling on ℕ (Skeptic T010 §3) -/

/-- Number of odd steps among the first `k` steps of the orbit of `a`. -/
def oddSteps : ℕ → ℕ → ℕ
  | 0, _ => 0
  | k + 1, a => a % 2 + oddSteps k (T a)

theorem ceiling_gen (k : ℕ) : ∀ a c : ℕ, a < 3 ^ c * 2 ^ k →
    T^[k] a < 3 ^ (c + oddSteps k a) := by
  induction k with
  | zero => intro a c h; simpa [oddSteps] using h
  | succ k ih =>
    intro a c h
    rw [Function.iterate_succ_apply]
    simp only [oddSteps]
    set P := 3 ^ c * 2 ^ k with hP
    have h2 : a < 2 * P := by rw [hP, pow_succ] at *; linarith
    rcases Nat.mod_two_eq_zero_or_one a with ha | ha
    · rw [ha, Nat.zero_add]
      exact ih _ c (by rw [T_even ha]; omega)
    · rw [ha, show c + (1 + oddSteps k (T a)) = (c + 1) + oddSteps k (T a) by ring]
      apply ih _ (c + 1)
      rw [T_odd ha, pow_succ, show 3 ^ c * 3 * 2 ^ k = 3 * P by rw [hP]; ring]
      omega

/-- **Ternary ceiling** (Skeptic, T010 §3, V-041): if `a < 2^k` then `T^k a < 3^m`, where `m` is
the number of odd steps among the first `k`. -/
theorem ceiling_nat {k a : ℕ} (h : a < 2 ^ k) : T^[k] a < 3 ^ oddSteps k a := by
  simpa using ceiling_gen k a 0 (by simpa using h)

end Ouroboros.Collatz
