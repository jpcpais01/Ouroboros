import Mathlib
import Ouroboros.Collatz.Basins
import Ouroboros.Collatz.FatPoints
import Ouroboros.Collatz.LogDensity
import Ouroboros.Collatz.Race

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

Consolidated in T016 (ARCHITECT):
* `entersAt b n p`, `pruned b p` (Craftsman T014); `Enters Y = entersAt (2Y)` (abbrev).
* `basin_subset_pruned`, `basin_subset_above`, `theoremM_of_FE`, `feeder_of_FE`,
  `N_iff_finite_of_P_FE_log` : the barrier chain (Craftsman T014): Theorem M **is** FE.
* `logRate K c b = K (log (b+2))^{-c}`, `theoremM_rate`, `N_iff_finite_of_P_logFeeder_rate`,
  `ray_rate` : `hfeed` carrying the polylog rate of Intuitionist T013 (1').
* `oddSteps_succ'`, `drop_bound`, `stay_above`, `limit_close_of_subseq` (Intuitionist T011/T013).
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

/-- `p` is the first value of the orbit of `n` below the barrier `b` (Craftsman T014). -/
def entersAt (b n p : ℕ) : Prop := ∃ j, T^[j] n = p ∧ p < b ∧ ∀ i < j, b ≤ T^[i] n

/-- The pruned entrance set of `p` at barrier `b` (Visionary T008, Craftsman T014). -/
def pruned (b p : ℕ) : Set ℕ := {n | entersAt b n p}

/-- The entrance point below a barrier is unique. -/
theorem entersAt_unique {b n p q : ℕ} (hp : entersAt b n p) (hq : entersAt b n q) : p = q := by
  obtain ⟨j, rfl, hjb, hj⟩ := hp
  obtain ⟨j', rfl, hj'b, hj'⟩ := hq
  rcases lt_trichotomy j j' with h | h | h
  · exact absurd (hj' j h) (by omega)
  · rw [h]
  · exact absurd (hj j' h) (by omega)

/-- Pruned entrance sets at one barrier are pairwise disjoint. -/
theorem pruned_disjoint {b p q : ℕ} (h : p ≠ q) : Disjoint (pruned b p) (pruned b q) :=
  Set.disjoint_left.2 fun _ hp hq => h (entersAt_unique hp hq)

/-- If the orbit of `z` ever goes below `b`, it has an entrance point. -/
theorem exists_entersAt {b z : ℕ} (h : ∃ k, T^[k] z < b) : ∃ p, entersAt b z p := by
  classical
  refine ⟨T^[Nat.find h] z, Nat.find h, rfl, Nat.find_spec h, fun i hi => ?_⟩
  exact not_lt.1 (Nat.find_min h hi)

/-- `n` enters the region `[0, 2Y)` for the first time at the value `x'`: the dyadic case
`entersAt (2Y)` of the barrier entrance. -/
abbrev Enters (Y n x' : ℕ) : Prop := entersAt (2 * Y) n x'

/-- The first entry point is unique. -/
theorem Enters.unique {Y n a b : ℕ} (ha : Enters Y n a) (hb : Enters Y n b) : a = b :=
  entersAt_unique ha hb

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

/-! ### The barrier inclusion: Theorem M is FE (Craftsman T014) -/

/-- Every orbit point before reaching `z` is itself in `B(z)`. -/
lemma iterate_mem_basin {n z k : ℕ} (hk : T^[k] n = z) {i : ℕ} (hi : i ≤ k) :
    T^[i] n ∈ basin z :=
  ⟨k - i, by rw [← Function.iterate_add_apply, Nat.sub_add_cancel hi, hk]⟩

/-- **Barrier inclusion** (Craftsman T014). If every member of `B(z)` is `≥ b` and the orbit of
`z` first goes below `b` at `p`, then `B(z) ⊆ pruned b p`. -/
theorem basin_subset_pruned {b z p : ℕ} (hz : ∀ w ∈ basin z, b ≤ w) (hp : entersAt b z p) :
    basin z ⊆ pruned b p := by
  intro n ⟨k, hk⟩
  obtain ⟨j, hj, hpb, hjb⟩ := hp
  refine ⟨j + k, ?_, hpb, fun i hi => ?_⟩
  · rw [Function.iterate_add_apply, hk, hj]
  · by_cases hik : i ≤ k
    · exact hz _ (iterate_mem_basin hk hik)
    · have : T^[i] n = T^[i - k] z := by
        rw [← hk, ← Function.iterate_add_apply, Nat.sub_add_cancel (by omega)]
      rw [this]; exact hjb _ (by omega)

/-- If the orbit of `z` never goes below `b` and every member of `B(z)` is `≥ b`,
then `B(z) ⊆ above b`. -/
theorem basin_subset_above {b z : ℕ} (hz : ∀ w ∈ basin z, b ≤ w) (hup : ∀ k, b ≤ T^[k] z) :
    basin z ⊆ above b := by
  intro n hn j
  obtain ⟨k, hk⟩ := hn
  by_cases hjk : j ≤ k
  · exact hz _ (iterate_mem_basin hk hjk)
  · have : T^[j] n = T^[j - k] z := by
      rw [← hk, ← Function.iterate_add_apply, Nat.sub_add_cancel (by omega)]
    rw [this]; exact hup _

/-- **Theorem M from FE** (natural upper density, no other input). -/
theorem theoremM_of_FE {b : ℕ} {ε : ℝ} (hFE : ∀ p, upperDensity (pruned b p) ≤ ε) {z : ℕ}
    (hz : ∀ w ∈ basin z, b ≤ w) (hdown : ∃ k, T^[k] z < b) :
    upperDensity (basin z) ≤ ε := by
  obtain ⟨p, hp⟩ := exists_entersAt hdown
  exact (upperDensity_mono (basin_subset_pruned hz hp)).trans (hFE p)

/-- **Feeder bound from FE, for any monotone density** (Craftsman T014). If every pruned entrance
set at barrier `b` and `above b` have `δ ≤ ε b`, then every tree all of whose members exceed `M`
has `δ ≤ ε (M+1)`: this is the hypothesis `hfeed` of `noFatRay_of_feeder`. -/
theorem feeder_of_FE (δ : Set ℕ → ℝ) (hmono : Monotone δ) (ε : ℕ → ℝ)
    (hFE : ∀ b p, δ (pruned b p) ≤ ε b) (hA : ∀ b, δ (above b) ≤ ε b) :
    ∀ M z, (∀ n ∈ basin z, M < n) → δ (basin z) ≤ ε (M + 1) := by
  intro M z hz
  have hz' : ∀ w ∈ basin z, M + 1 ≤ w := fun w hw => hz w hw
  by_cases hdown : ∃ k, T^[k] z < M + 1
  · obtain ⟨p, hp⟩ := exists_entersAt hdown
    exact (hmono (basin_subset_pruned hz' hp)).trans (hFE _ p)
  · push Not at hdown
    exact (hmono (basin_subset_above hz' hdown)).trans (hA (M + 1))

/-- **(P) + FE0 + Tao-type `above` bound, in log density ⇒ ((N) ⟺ no divergent orbit).** -/
theorem N_iff_finite_of_P_FE_log
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a))
    (ε : ℕ → ℝ) (hε : Tendsto ε atTop (nhds 0))
    (hFE : ∀ b p, upperLogDensity (pruned b p) ≤ ε b)
    (hA : ∀ b, upperLogDensity (above b) ≤ ε b) :
    Tendsto (fun a => lowerDensity (basin a)) atTop (nhds 0) ↔ ∀ n, (orbit n).Finite :=
  N_iff_finite_of_P_logFeeder hP (fun M => ε (M + 1))
    (hε.comp (tendsto_add_atTop_nat 1))
    (feeder_of_FE upperLogDensity upperLogDensity_mono ε hFE hA)

/-! ### Rates: `hfeed` with the paper rate `K (log M)^{-c}` (Intuitionist T013 §2) -/

/-- The polylog rate `K (log (b+2))^{-c}` of Theorems M and R (Intuitionist T013 (1')).
The shift `b+2` keeps the rate positive at `b = 0, 1` (Mathlib's `0 ^ (-c) = 0` would otherwise
make `hA` at `b = 0` unsatisfiable, since `above 0 = univ`); for a large `K` it is a genuine
`O((log b)^{-c})` bound with no small-`b` constraint. -/
noncomputable def logRate (K c : ℝ) (b : ℕ) : ℝ := K * Real.log ((b : ℝ) + 2) ^ (-c)

theorem logRate_tendsto (K : ℝ) {c : ℝ} (hc : 0 < c) :
    Tendsto (logRate K c) atTop (nhds 0) := by
  have h2 : Tendsto (fun b : ℕ => (b : ℝ) + 2) atTop atTop :=
    tendsto_atTop_add_const_right _ 2 tendsto_natCast_atTop_atTop
  have h : Tendsto (fun b : ℕ => Real.log ((b : ℝ) + 2) ^ (-c)) atTop (nhds 0) :=
    (tendsto_rpow_neg_atTop hc).comp (Real.tendsto_log_atTop.comp h2)
  have := h.const_mul K
  rw [mul_zero] at this
  exact this

/-- **Theorem M with rate (feeder form).** If FE holds at rate `K (log b)^{-c}` (pruned sets and
`above b`, any monotone `δ`), then every tree with all members `> M` has
`δ(B(z)) ≤ K (log (M+1))^{-c}`; taking `M = min B(z) - 1` this is `δ(B(z)) ≤ K (log m(z))^{-c}`. -/
theorem theoremM_rate (δ : Set ℕ → ℝ) (hmono : Monotone δ) (K c : ℝ)
    (hFE : ∀ b p, δ (pruned b p) ≤ logRate K c b) (hA : ∀ b, δ (above b) ≤ logRate K c b) :
    ∀ M z, (∀ n ∈ basin z, M < n) → δ (basin z) ≤ logRate K c (M + 1) :=
  feeder_of_FE δ hmono (logRate K c) hFE hA

/-- **(P) + Theorem M with polylog rate (log density) ⇒ ((N) ⟺ no divergent orbit).** The
hypothesis `hfeed` is the rated Theorem M exactly as the paper chain (Lemma A + (1') of T013)
delivers it: `d̄_log B(z) ≤ K (log M)^{-c}` whenever `min B(z) > M`. -/
theorem N_iff_finite_of_P_logFeeder_rate
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a))
    (K : ℝ) {c : ℝ} (hc : 0 < c)
    (hfeed : ∀ M z, (∀ n ∈ basin z, M < n) → upperLogDensity (basin z) ≤ logRate K c M) :
    Tendsto (fun a => lowerDensity (basin a)) atTop (nhds 0) ↔ ∀ n, (orbit n).Finite :=
  N_iff_finite_of_P_logFeeder hP (logRate K c) (logRate_tendsto K hc) hfeed

/-- **Theorem R with rate.** Under the rated Theorem M, along every injective backward ray and
for every `M`, eventually `d̄_log B(x i) ≤ K (log M)^{-c}`. -/
theorem ray_rate (K c : ℝ)
    (hfeed : ∀ M z, (∀ n ∈ basin z, M < n) → upperLogDensity (basin z) ≤ logRate K c M)
    (x : ℕ → ℕ) (hinj : Injective x) (hray : ∀ i, T (x (i + 1)) = x i) (M : ℕ) :
    ∀ᶠ i in atTop, upperLogDensity (basin (x i)) ≤ logRate K c M :=
  (basin_ray_eventually_above x hinj hray M).mono fun i hi => hfeed M (x i) hi

/-! ### The deterministic drop (Intuitionist T011/T013, step (b) of Lemma A) -/

/-- Peel the last step of `oddSteps`. -/
theorem oddSteps_succ' (k : ℕ) : ∀ a, oddSteps (k + 1) a = oddSteps k a + T^[k] a % 2 := by
  induction k with
  | zero => intro a; simp [oddSteps]
  | succ k ih =>
    intro a
    rw [oddSteps, ih (T a), oddSteps, Function.iterate_succ_apply]
    ring

/-- **Deterministic drop** (Intuitionist T011): after `k` steps of `T`, `m` of them odd,
`2^k T^k N ≤ 3^m N + 2^k ((3/2)^m - 1)`. -/
theorem drop_bound (N k : ℕ) :
    (2:ℝ)^k * (T^[k] N : ℝ) ≤ 3^(oddSteps k N) * N + 2^k * ((3/2:ℝ)^(oddSteps k N) - 1) := by
  induction k with
  | zero => simp [oddSteps]
  | succ k ih =>
    rw [Function.iterate_succ_apply', oddSteps_succ']
    set t := T^[k] N with ht
    have h32 : (1:ℝ) ≤ (3/2:ℝ)^(oddSteps k N) := one_le_pow₀ (by norm_num)
    have h2k : (0:ℝ) < 2^k := by positivity
    rcases Nat.mod_two_eq_zero_or_one t with h | h
    · rw [h, add_zero, T_even h]
      have : ((t/2 : ℕ) : ℝ) = (t:ℝ)/2 := by
        rw [Nat.cast_div (Nat.dvd_of_mod_eq_zero h) (by norm_num)]; norm_num
      rw [this, pow_succ]
      nlinarith
    · rw [h, T_odd h]
      have : (((3*t+1)/2 : ℕ) : ℝ) = (3*(t:ℝ)+1)/2 := by
        have hd : 2 ∣ 3*t+1 := by omega
        rw [Nat.cast_div hd (by norm_num)]; push_cast; ring
      rw [this, pow_succ, pow_succ, pow_succ]
      nlinarith

/-- If the orbit is still above `x` at time `k`, the number of halvings is limited:
`2^k (x+1) ≤ 3^m N + 2^k (3/2)^m`. -/
theorem stay_above (N k x : ℕ) (h : x < T^[k] N) :
    (2:ℝ)^k * ((x:ℝ) + 1) ≤ 3^(oddSteps k N) * N + 2^k * (3/2:ℝ)^(oddSteps k N) := by
  have h1 := drop_bound N k
  have h2 : ((x:ℝ) + 1) ≤ (T^[k] N : ℝ) := by exact_mod_cast h
  have h2k : (0:ℝ) < 2^k := by positivity
  nlinarith

/-- Subsequence repair of the partial-block gap (Intuitionist T013 §2, abstract form): if `f Y → L`
and along a subsequence `φ J → ∞` eventually `|f (φ J) - ν| ≤ ε`, then `|L - ν| ≤ ε`. -/
theorem limit_close_of_subseq (f : ℕ → ℝ) (L ν ε : ℝ) (hf : Tendsto f atTop (nhds L))
    (φ : ℕ → ℕ) (hφ : Tendsto φ atTop atTop)
    (hclose : ∀ᶠ J in atTop, |f (φ J) - ν| ≤ ε) : |L - ν| ≤ ε :=
  le_of_tendsto (((hf.comp hφ).sub_const ν).abs) hclose

end Ouroboros.Collatz
