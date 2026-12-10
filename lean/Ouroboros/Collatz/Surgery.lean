import Ouroboros.Collatz.Basins

-- Library copy (ARCHITECT, session 20261210-collatz-iii) of council/sessions/20261210-collatz-iii/work/heretic_T019_surgery.lean

/-!
# HERETIC T019: the surgery fake.

Redirect the Collatz map `T` on the sparse set `{1} ∪ {3^(k+1)}`:
`1 ↦ 3`, `3^(k+1) ↦ 3^(k+2)`, and `f = T` everywhere else.
* `surg_off`        : `f n = T n` off the surgery set (general `g`, `t`, `a`).
* `surg_iter_root`  : `f^[k+1] a = t k` (the trunk).
* `surg_unbounded`  : the `f`-orbit of `a` is unbounded when `t` is strictly monotone.
* `surg_follow`     : every `n` whose `g`-orbit reaches `a` before touching the trunk lies in the
                      `f`-basin of EVERY trunk point.
* `T_orbit_mult3`   : for Collatz, `T^[i] n = m` with `3 ∣ m` forces `n = 2^i * m`.
* `collatz_fake`    : for the Collatz surgery, every `n` reaching 1 under `T` and not of the
                      form `2^i * 3^(k+1)` reaches every `3^(k+1)` under `f`.
-/

namespace Ouroboros.Collatz.Surgery
open Ouroboros.Collatz

/-- Trunk surgery of `g`: `a ↦ t 0`, `t k ↦ t (k+1)`, otherwise `g`. -/
noncomputable def surg (g t : ℕ → ℕ) (a n : ℕ) : ℕ := by
  classical
  exact if n = a then t 0 else if h : ∃ k, t k = n then t (Nat.find h + 1) else g n

theorem surg_off (g t : ℕ → ℕ) (a n : ℕ) (ha : n ≠ a) (ht : ∀ k, t k ≠ n) :
    surg g t a n = g n := by
  classical
  unfold surg
  have h : ¬ ∃ k, t k = n := fun ⟨k, hk⟩ => ht k hk
  simp [ha, h]

theorem surg_root (g t : ℕ → ℕ) (a : ℕ) : surg g t a a = t 0 := by
  classical
  unfold surg; simp

theorem surg_trunk (g t : ℕ → ℕ) (a : ℕ) (hinj : Function.Injective t) (hta : ∀ k, t k ≠ a)
    (k : ℕ) : surg g t a (t k) = t (k + 1) := by
  classical
  unfold surg
  have hex : ∃ j, t j = t k := ⟨k, rfl⟩
  have hf : Nat.find hex = k := hinj (Nat.find_spec hex)
  simp only [hta k, ite_false, dif_pos hex]
  rw [hf]

theorem surg_iter_root (g t : ℕ → ℕ) (a : ℕ) (hinj : Function.Injective t)
    (hta : ∀ k, t k ≠ a) : ∀ k, (surg g t a)^[k + 1] a = t k := by
  intro k
  induction k with
  | zero => simp [surg_root]
  | succ k ih =>
    rw [Function.iterate_succ_apply', ih, surg_trunk g t a hinj hta]

theorem surg_unbounded (g t : ℕ → ℕ) (a : ℕ) (hmono : StrictMono t) (hta : ∀ k, t k ≠ a)
    (M : ℕ) : ∃ s, M < (surg g t a)^[s] a := by
  refine ⟨M + 2, ?_⟩
  rw [show M + 2 = (M + 1) + 1 from rfl, surg_iter_root g t a hmono.injective hta]
  have := hmono.id_le (M + 1)
  simp at this; omega

/-- Before touching `a` or the trunk, `f` and `g` agree; afterwards `f` climbs the trunk. -/
theorem surg_follow (g t : ℕ → ℕ) (a n j : ℕ) (hinj : Function.Injective t)
    (hta : ∀ k, t k ≠ a) (hj : g^[j] n = a)
    (hbefore : ∀ i < j, g^[i] n ≠ a ∧ ∀ k, t k ≠ g^[i] n) :
    ∀ k, (surg g t a)^[j + 1 + k] n = t k := by
  have agree : ∀ i ≤ j, (surg g t a)^[i] n = g^[i] n := by
    intro i
    induction i with
    | zero => intro _; rfl
    | succ i ih =>
      intro hi
      have hi' : i < j := by omega
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih (by omega)]
      exact surg_off g t a _ (hbefore i hi').1 (hbefore i hi').2
  intro k
  rw [show j + 1 + k = (k + 1) + j by omega, Function.iterate_add_apply, agree j le_rfl, hj,
    surg_iter_root g t a hinj hta]

/-- Collatz: a multiple of 3 has only the even preimage. -/
theorem T_pre_of_mult3 (n : ℕ) (h : 3 ∣ T n) : n = 2 * T n := by
  unfold T at *
  split_ifs at * with hn <;> omega

theorem T_orbit_mult3 (m : ℕ) (hm : 3 ∣ m) : ∀ i n, T^[i] n = m → n = 2 ^ i * m := by
  intro i
  induction i with
  | zero => intro n h; simpa using h
  | succ i ih =>
    intro n h
    rw [Function.iterate_succ_apply] at h
    have h1 := ih (T n) h
    have h3 : 3 ∣ T n := by rw [h1]; exact Dvd.dvd.mul_left hm _
    rw [T_pre_of_mult3 n h3, h1, pow_succ]; ring

/-- The Collatz trunk surgery. -/
noncomputable def fake : ℕ → ℕ := surg T (fun k => 3 ^ (k + 1)) 1

theorem fake_eq_T (n : ℕ) (h1 : n ≠ 1) (h3 : ∀ k, 3 ^ (k + 1) ≠ n) : fake n = T n :=
  surg_off _ _ _ _ h1 h3

theorem trunk_mono : StrictMono (fun k : ℕ => 3 ^ (k + 1)) := by
  intro a b hab
  exact Nat.pow_lt_pow_right (by norm_num) (by omega)

theorem trunk_ne_one (k : ℕ) : 3 ^ (k + 1) ≠ 1 := by
  have : 3 ≤ 3 ^ (k + 1) := by
    calc 3 = 3 ^ 1 := by norm_num
      _ ≤ 3 ^ (k + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
  omega

/-- The `fake`-orbit of 1 is unbounded (a divergent orbit). -/
theorem fake_diverges (M : ℕ) : ∃ s, M < fake^[s] 1 :=
  surg_unbounded _ _ _ trunk_mono trunk_ne_one M

/-- Every `n` that reaches 1 under `T`, outside the sparse set `{2^i 3^(k+1)}`, reaches EVERY
trunk point `3^(k+1)` under `fake`: the basin of 1 is swallowed by the divergent class. -/
theorem collatz_fake (n : ℕ) (hn : ∃ j, T^[j] n = 1)
    (hnot : ∀ i k, n ≠ 2 ^ i * 3 ^ (k + 1)) :
    ∀ k, ∃ s, fake^[s] n = 3 ^ (k + 1) := by
  classical
  let j := Nat.find hn
  have hj : T^[j] n = 1 := Nat.find_spec hn
  have hbefore : ∀ i < j, T^[i] n ≠ 1 ∧ ∀ k, 3 ^ (k + 1) ≠ T^[i] n := by
    intro i hi
    refine ⟨Nat.find_min hn hi, ?_⟩
    intro k hk
    exact hnot i k (T_orbit_mult3 _ (dvd_pow_self 3 (by omega)) i n hk.symm)
  intro k
  exact ⟨j + 1 + k, surg_follow T _ 1 n j trunk_mono.injective trunk_ne_one hj hbefore k⟩

end Ouroboros.Collatz.Surgery
