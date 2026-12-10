import Mathlib
import Ouroboros.Collatz.Surgery

-- Library copy (ARCHITECT, session 20261210-collatz-iii) of council/sessions/20261210-collatz-iii/work/heretic_T027_fakes.lean

/-!
# HERETIC T027: three sparse fakes that test PFI (C-033).

* Generic exit gates for ANY map `f` with the pointwise growth bound `2 f v ≤ 3 v + 1`
  (`exit_gate_gen`, `fat_exit_gate_gen`): the Craftsman's V-057 needs nothing else about `T`.
* SLOW fake `slow = surg T tS 4`, trunk `6, 9, 12, 18, 24, 36, …` (`6·2^j`, `9·2^j`):
  satisfies the growth bound (`slow_growth`) and, at EVERY level `X ≥ 6`, has an exit gate whose
  basin contains the whole basin of `4` (`slow_fat_gate_every_scale`).  So PFI fails at every scale.
* COMB fake `comb = surg T (tS ∘ succ) 6`: growth bound holds, the orbit of 6 diverges, but its
  whole basin lies in the sparse set `S = {3·2^i, 9·2^i}` (`comb_basin_sparse`), and `comb = T`
  along every orbit starting outside `S` (`comb_iter_eq_T`).  A divergent orbit that (P) cannot see.
* HURDLER fake `hurd = surg T tH 4`, `tH k ∈ (3·2^(k+3), 2^(k+5))`: diverges, and its trunk avoids
  every dyadic window `[2^M, 3·2^M/2]` (`tH_avoids_windows`).  The growth bound fails.
-/

namespace Ouroboros.Collatz.Fakes
open Ouroboros.Collatz Ouroboros.Collatz.Surgery Function

/-! ## Generic exit gates -/

def gateF (f : ℕ → ℕ) (X : ℕ) : Set ℕ := {u | X ≤ u ∧ 2 * u ≤ 3 * X ∧ ∀ j, X ≤ f^[j] u}
def basinF (f : ℕ → ℕ) (a : ℕ) : Set ℕ := {m | ∃ k, f^[k] m = a}

theorem basinF_trans (f : ℕ → ℕ) {a b : ℕ} (h : a ∈ basinF f b) : basinF f a ⊆ basinF f b := by
  rintro m ⟨i, hi⟩
  obtain ⟨j, hj⟩ := h
  exact ⟨j + i, by rw [Function.iterate_add_apply, hi, hj]⟩

/-- **Generic exit gate.** Only the growth bound `2 f v ≤ 3 v + 1` is used. -/
theorem exit_gate_gen (f : ℕ → ℕ) (hf : ∀ v, 2 * f v ≤ 3 * v + 1) {n X : ℕ} (hn : n < X)
    (hev : ∃ k0, ∀ k ≥ k0, X ≤ f^[k] n) : ∃ k, f^[k] n ∈ gateF f X := by
  classical
  let k0 := Nat.find hev
  have hk0 : ∀ k ≥ k0, X ≤ f^[k] n := Nat.find_spec hev
  have hk0ne : k0 ≠ 0 := by
    intro h; have := hk0 0 (by omega); simp at this; omega
  obtain ⟨j, hj⟩ : ∃ j, k0 = j + 1 := ⟨k0 - 1, by omega⟩
  have hjlt : f^[j] n < X := by
    by_contra hge
    push Not at hge
    have hmin := Nat.find_min hev (show j < k0 by omega)
    apply hmin
    intro k hk
    rcases Nat.eq_or_lt_of_le hk with h | h
    · rw [← h]; exact hge
    · exact hk0 k (by omega)
  refine ⟨k0, hk0 k0 le_rfl, ?_, ?_⟩
  · have hT : f^[k0] n = f (f^[j] n) := by rw [hj, Function.iterate_succ_apply']
    rw [hT]; have := hf (f^[j] n); omega
  · intro i
    rw [← Function.iterate_add_apply]
    exact hk0 _ (by omega)

/-- **Generic fat exit gate**: an orbit that is eventually `≥ X` from `n < X` puts the whole basin
of `n` inside the basin of one exit gate at level `X`. -/
theorem fat_exit_gate_gen (f : ℕ → ℕ) (hf : ∀ v, 2 * f v ≤ 3 * v + 1) {n X : ℕ} (hn : n < X)
    (hev : ∃ k0, ∀ k ≥ k0, X ≤ f^[k] n) : ∃ u ∈ gateF f X, basinF f n ⊆ basinF f u := by
  obtain ⟨k, hk⟩ := exit_gate_gen f hf hn hev
  exact ⟨_, hk, basinF_trans f ⟨k, rfl⟩⟩

lemma T_growth (v : ℕ) : 2 * T v ≤ 3 * v + 1 := by
  rcases Nat.mod_two_eq_zero_or_one v with h | h
  · rw [T_even h]; omega
  · rw [T_odd h]; omega

/-! ## The slow trunk `6, 9, 12, 18, 24, 36, …` -/

def tS (k : ℕ) : ℕ := if k % 2 = 0 then 6 * 2 ^ (k / 2) else 9 * 2 ^ (k / 2)

lemma tS_step (k : ℕ) : tS k < tS (k + 1) ∧ 2 * tS (k + 1) ≤ 3 * tS k + 1 := by
  obtain ⟨j, rfl | rfl⟩ := Nat.even_or_odd' k
  · have h1 : (2 * j) % 2 = 0 := by omega
    have h2 : (2 * j + 1) % 2 = 1 := by omega
    have h3 : (2 * j) / 2 = j := by omega
    have h4 : (2 * j + 1) / 2 = j := by omega
    simp only [tS, h1, h2, h3, h4]; simp
    have := Nat.one_le_two_pow (n := j); omega
  · have h1 : (2 * j + 1) % 2 = 1 := by omega
    have h2 : (2 * j + 1 + 1) % 2 = 0 := by omega
    have h3 : (2 * j + 1) / 2 = j := by omega
    have h4 : (2 * j + 1 + 1) / 2 = j + 1 := by omega
    simp only [tS, h1, h2, h3, h4]; simp [pow_succ]
    have := Nat.one_le_two_pow (n := j); omega

lemma tS_mono : StrictMono tS := strictMono_nat_of_lt_succ fun k => (tS_step k).1

lemma tS_zero : tS 0 = 6 := by simp [tS]

lemma tS_ge (k : ℕ) : 6 ≤ tS k := by
  have := tS_mono.monotone (Nat.zero_le k); rw [tS_zero] at this; exact this

lemma tS_mul3 (k : ℕ) : 3 ∣ tS k := by
  unfold tS; split_ifs
  · exact Dvd.dvd.mul_right (by norm_num) _
  · exact Dvd.dvd.mul_right (by norm_num) _

/-- The sparse set `S = {3·2^i, 9·2^i}`. -/
def S : Set ℕ := {n | ∃ i, n = 3 * 2 ^ i ∨ n = 9 * 2 ^ i}

lemma tS_mem_S (k : ℕ) : tS k ∈ S := by
  unfold tS; split_ifs
  · exact ⟨k / 2 + 1, Or.inl (by rw [pow_succ]; ring)⟩
  · exact ⟨k / 2, Or.inr rfl⟩

/-- Generic growth bound for a trunk surgery whose root and trunk steps obey it. -/
lemma surg_growth (t : ℕ → ℕ) (a : ℕ) (hinj : Injective t) (hta : ∀ k, t k ≠ a)
    (hroot : 2 * t 0 ≤ 3 * a + 1) (hstep : ∀ k, 2 * t (k + 1) ≤ 3 * t k + 1) (v : ℕ) :
    2 * surg T t a v ≤ 3 * v + 1 := by
  by_cases hva : v = a
  · subst hva; rw [surg_root]; exact hroot
  by_cases hv : ∃ k, t k = v
  · obtain ⟨k, rfl⟩ := hv; rw [surg_trunk T t a hinj hta]; exact hstep k
  · push Not at hv
    rw [surg_off T t a v hva hv]; exact T_growth v

/-! ## The SLOW fake -/

noncomputable def slow : ℕ → ℕ := surg T tS 4

lemma tS_ne4 (k : ℕ) : tS k ≠ 4 := by have := tS_ge k; omega

theorem slow_growth (v : ℕ) : 2 * slow v ≤ 3 * v + 1 :=
  surg_growth tS 4 tS_mono.injective tS_ne4 (by rw [tS_zero]; norm_num) (fun k => (tS_step k).2) v

lemma slow_trunk_iter (k j : ℕ) : slow^[j] (tS k) = tS (k + j) := by
  induction j with
  | zero => rfl
  | succ j ih =>
    rw [Function.iterate_succ_apply', ih, slow, surg_trunk T tS 4 tS_mono.injective tS_ne4]; rfl

theorem slow_diverges (M : ℕ) : ∃ s, M < slow^[s] 4 :=
  surg_unbounded T tS 4 tS_mono tS_ne4 M

/-- Every dyadic-or-not level `X ≥ 6` has a trunk point in its window `[X, 3X/2]`. -/
theorem tS_in_window {X : ℕ} (hX : 6 ≤ X) : ∃ k, X ≤ tS k ∧ 2 * tS k ≤ 3 * X := by
  classical
  have hex : ∃ k, X ≤ tS k := ⟨X, tS_mono.id_le X⟩
  refine ⟨Nat.find hex, Nat.find_spec hex, ?_⟩
  rcases Nat.eq_zero_or_pos (Nat.find hex) with h0 | hpos
  · have := Nat.find_spec hex; rw [h0, tS_zero] at this ⊢; omega
  · obtain ⟨k, hk⟩ : ∃ k, Nat.find hex = k + 1 := ⟨Nat.find hex - 1, by omega⟩
    have hlt : tS k < X := by
      have := Nat.find_min hex (show k < Nat.find hex by omega); omega
    rw [hk]; have := (tS_step k).2; omega

/-- **The slow fake violates PFI at every scale.** For every `X ≥ 6` some exit gate of `slow` at
level `X` has a basin containing the whole `slow`-basin of `4` (which contains every `n ∉ S'`
whose `T`-orbit reaches 1, by `surg_follow`). -/
theorem slow_fat_gate_every_scale {X : ℕ} (hX : 6 ≤ X) :
    ∃ u ∈ gateF slow X, basinF slow 4 ⊆ basinF slow u := by
  obtain ⟨k, hk1, hk2⟩ := tS_in_window hX
  refine ⟨tS k, ⟨hk1, hk2, fun j => ?_⟩, basinF_trans slow ⟨k + 1, ?_⟩⟩
  · rw [slow_trunk_iter]; exact le_trans hk1 (tS_mono.monotone (Nat.le_add_right k j))
  · exact surg_iter_root T tS 4 tS_mono.injective tS_ne4 k

/-! ## The COMB fake: root 6, trunk `9, 12, 18, 24, …`; divergent and invisible to (P) -/

def tC (k : ℕ) : ℕ := tS (k + 1)

lemma tC_mono : StrictMono tC := fun _ _ h => tS_mono (by omega)
lemma tC_ne6 (k : ℕ) : tC k ≠ 6 := by
  have := tS_mono (show 0 < k + 1 by omega); rw [tS_zero] at this; unfold tC; omega

noncomputable def comb : ℕ → ℕ := surg T tC 6

theorem comb_growth (v : ℕ) : 2 * comb v ≤ 3 * v + 1 :=
  surg_growth tC 6 tC_mono.injective tC_ne6 (by have := (tS_step 0).2; rw [tS_zero] at this; exact this)
    (fun k => (tS_step (k + 1)).2) v

theorem comb_diverges (M : ℕ) : ∃ s, M < comb^[s] 6 :=
  surg_unbounded T tC 6 tC_mono tC_ne6 M

lemma S_double {m : ℕ} (h : m ∈ S) : 2 * m ∈ S := by
  obtain ⟨i, rfl | rfl⟩ := h
  · exact ⟨i + 1, Or.inl (by rw [pow_succ]; ring)⟩
  · exact ⟨i + 1, Or.inr (by rw [pow_succ]; ring)⟩

lemma S_mul3 {m : ℕ} (h : m ∈ S) : 3 ∣ m := by
  obtain ⟨i, rfl | rfl⟩ := h
  · exact Dvd.dvd.mul_right (by norm_num) _
  · exact Dvd.dvd.mul_right (by norm_num) _

/-- `S` is backward-closed under `T`. -/
lemma T_back_S {m : ℕ} (h : T m ∈ S) : m ∈ S := by
  have := T_pre_of_mult3 m (S_mul3 h); rw [this]; exact S_double h

lemma six_mem_S : (6 : ℕ) ∈ S := ⟨1, Or.inl (by norm_num)⟩

/-- `S` is backward-closed under `comb`. -/
lemma comb_back_S {m : ℕ} (h : comb m ∈ S) : m ∈ S := by
  by_cases h6 : m = 6
  · rw [h6]; exact six_mem_S
  by_cases ht : ∃ k, tC k = m
  · obtain ⟨k, rfl⟩ := ht; exact tS_mem_S _
  · push Not at ht
    rw [comb, surg_off T tC 6 m h6 ht] at h; exact T_back_S h

/-- **The comb's divergent orbit is thin**: the whole basin of 6 lies in `S = {3·2^i, 9·2^i}`
(at most `2 log₂ Y + 2` points below `Y`), so no tree of positive density (no (P)) reaches it. -/
theorem comb_basin_sparse : basinF comb 6 ⊆ S := by
  rintro m ⟨k, hk⟩
  induction k generalizing m with
  | zero => simp at hk; rw [hk]; exact six_mem_S
  | succ k ih =>
    rw [Function.iterate_succ_apply] at hk
    exact comb_back_S (ih hk)

/-- Off `S`, the comb IS `T`, along whole orbits: every `T`-fact about orbits from `ℕ \ S`
(Tao, (P) for `3 ∤ z`, verification, …) holds verbatim for the comb. -/
theorem comb_iter_eq_T {n : ℕ} (hn : n ∉ S) (k : ℕ) : comb^[k] n = T^[k] n ∧ T^[k] n ∉ S := by
  induction k with
  | zero => exact ⟨rfl, hn⟩
  | succ k ih =>
    obtain ⟨h1, h2⟩ := ih
    have h6 : T^[k] n ≠ 6 := fun h => h2 (h ▸ six_mem_S)
    have ht : ∀ j, tC j ≠ T^[k] n := fun j h => h2 (h ▸ tS_mem_S _)
    refine ⟨?_, ?_⟩
    · rw [Function.iterate_succ_apply', Function.iterate_succ_apply', h1, comb,
        surg_off T tC 6 _ h6 ht]
    · rw [Function.iterate_succ_apply']; exact fun h => h2 (T_back_S h)


/-- **What the comb breaks.** Every `T`-orbit from `n ≥ 1` leaves `3ℕ` (within `n` steps), so a
divergent `T`-orbit contains points `z` with `3 ∤ z`, to which (P) applies.  The comb's divergent
orbit never leaves `3ℕ`. -/
theorem T_orbit_leaves_mult3 {n : ℕ} (hn : 1 ≤ n) : ∃ k, ¬ 3 ∣ T^[k] n := by
  by_contra h
  push Not at h
  have e := T_orbit_mult3 (T^[n] n) (h n) n n rfl
  have hp := iterate_pos hn n
  have hlt : n < 2 ^ n := Nat.lt_two_pow_self
  have : 2 ^ n ≤ 2 ^ n * T^[n] n := Nat.le_mul_of_pos_right _ hp
  omega

theorem comb_orbit_mult3 (k : ℕ) : 3 ∣ comb^[k] 6 := by
  rcases k with _ | k
  · norm_num
  · rw [comb, surg_iter_root T tC 6 tC_mono.injective tC_ne6]; exact tS_mul3 _

/-! ## The HURDLER fake: trunk jumps over every dyadic window -/

def tH (k : ℕ) : ℕ := 3 * (7 * 2 ^ (k + 4) / 12 + 1)

lemma tH_bounds (k : ℕ) : 3 * 2 ^ (k + 3) < tH k ∧ tH k < 2 ^ (k + 5) := by
  have hP : 16 ≤ 2 ^ (k + 4) := by
    calc (16 : ℕ) = 2 ^ 4 := by norm_num
      _ ≤ 2 ^ (k + 4) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have e1 : 2 ^ (k + 4) = 2 * 2 ^ (k + 3) := by rw [pow_succ]; ring
  have e2 : 2 ^ (k + 5) = 2 * 2 ^ (k + 4) := by rw [pow_succ]; ring
  unfold tH; rw [e2]; constructor <;> omega

lemma tH_mono : StrictMono tH := by
  refine strictMono_nat_of_lt_succ fun k => ?_
  have h1 := (tH_bounds k).2; have h2 := (tH_bounds (k + 1)).1
  have : 2 ^ (k + 5) = 2 ^ (k + 1 + 4) := by ring_nf
  have e : 3 * 2 ^ (k + 1 + 3) = 3 * 2 ^ (k + 4) := by ring_nf
  have e2 : 2 ^ (k + 5) = 2 * 2 ^ (k + 4) := by rw [pow_succ]; ring
  omega

/-- **The hurdler's trunk is in no dyadic window** `[2^M, 3·2^M/2]`. -/
theorem tH_avoids_windows (k M : ℕ) : ¬ (2 ^ M ≤ tH k ∧ 2 * tH k ≤ 3 * 2 ^ M) := by
  rintro ⟨h1, h2⟩
  obtain ⟨b1, b2⟩ := tH_bounds k
  have e1 : 2 ^ (k + 4) = 2 * 2 ^ (k + 3) := by rw [pow_succ]; ring
  have hM1 : M < k + 5 := (Nat.pow_lt_pow_iff_right (by norm_num)).1 (lt_of_le_of_lt h1 b2)
  have hM2 : k + 4 < M := by
    by_contra hc; push Not at hc
    have := Nat.pow_le_pow_right (show 0 < 2 by norm_num) hc
    omega
  omega

lemma tH_ne4 (k : ℕ) : tH k ≠ 4 := by
  have h1 := (tH_bounds k).1
  have h2 : 2 ^ 1 ≤ 2 ^ (k + 3) := Nat.pow_le_pow_right (by norm_num) (by omega)
  rw [pow_one] at h2
  intro h; rw [h] at h1; omega

noncomputable def hurd : ℕ → ℕ := surg T tH 4

theorem hurd_diverges (M : ℕ) : ∃ s, M < hurd^[s] 4 :=
  surg_unbounded T tH 4 tH_mono tH_ne4 M

/-- Every point of the hurdler's orbit of 4 after the root is a trunk point, hence outside every
dyadic window: the divergent orbit never sits in a window `[2^M, 3·2^M/2]`. -/
theorem hurd_orbit_avoids (s M : ℕ) : ¬ (2 ^ M ≤ hurd^[s + 1] 4 ∧ 2 * hurd^[s + 1] 4 ≤ 3 * 2 ^ M) := by
  rw [hurd, surg_iter_root T tH 4 tH_mono.injective tH_ne4]; exact tH_avoids_windows s M

end Ouroboros.Collatz.Fakes
