import Ouroboros.NoThreeInLine.Basic

/-!
# No-three-in-line, E8: affine permutation graphs always contain three collinear points

Session `20261210-no-three-in-line` (HERETIC, T011; statement and paper proof by ARCHITECT T009).

For `n ≥ 5`, `gcd(a, n) = 1` and any `b`, the graph `{(x, (a x + b) mod n) : 0 ≤ x < n}` contains three
collinear points; in fact an arithmetic progression `x, x + t, x + 2t` whose heights are also in
arithmetic progression (`affine_graph_has_ap`). Hence no no-three-in-line set contains a whole affine
permutation graph (`not_contains_affine_graph`); in particular no `2n`-configuration has an affine half.

Proof. For `n ≥ 17`: Dirichlet approximation (Mathlib `Real.exists_int_int_abs_mul_sub_le`) gives
`1 ≤ t ≤ T = ⌊√n⌋` and `s ≡ a t (mod n)` with `|s| (T + 1) ≤ n`, so `2t + 2|s| < n`. The `n - 2t` values
`y = (a x + b) mod n`, `x < n - 2t`, are distinct, and at most `2|s|` of them fall outside the window
`{y : 0 ≤ y + 2s < n}`; a value inside gives the progression `(x, y), (x+t, y+s), (x+2t, y+2s)`.
For `5 ≤ n ≤ 16`: a kernel computation (`decide +kernel`, no `native_decide`, so no extra axiom)
checks every `a, b < n` (coprime or not).
-/

namespace Ouroboros.NoThree

open Finset

/-- The affine map `x ↦ (a x + b) mod n`. -/
def aff (n a b x : ℕ) : ℕ := (a * x + b) % n

/-- If the heights over `x, x + t, x + 2t` are in arithmetic progression, the three graph points are
collinear. -/
lemma collinear3_of_ap (x t : ℕ) (y₁ y₂ y₃ : ℕ) (h : y₁ + y₃ = 2 * y₂) :
    Collinear3 ((x : ℤ), (y₁ : ℤ)) (((x + t : ℕ) : ℤ), (y₂ : ℤ)) (((x + 2 * t : ℕ) : ℤ), (y₃ : ℤ)) := by
  have h' : (y₁ : ℤ) + y₃ = 2 * y₂ := by exact_mod_cast h
  unfold Collinear3
  push_cast
  linear_combination (t : ℤ) * h'

/-! ### Small `n`: a kernel computation -/

/-- Boolean search for a progression in the graph of every `x ↦ (a x + b) mod n`, `a, b < n`. -/
def apCheck (n : ℕ) : Bool :=
  (List.range n).all fun a => (List.range n).all fun b =>
    (List.range n).any fun x => (List.range n).any fun t =>
      decide (0 < t) && decide (x + 2 * t < n) &&
        (aff n a b x + aff n a b (x + 2 * t) == 2 * aff n a b (x + t))

lemma apCheck_sound {n : ℕ} (hn : 0 < n) (h : apCheck n = true) (a b : ℕ) :
    ∃ x t : ℕ, 0 < t ∧ x + 2 * t < n ∧
      aff n a b x + aff n a b (x + 2 * t) = 2 * aff n a b (x + t) := by
  have hred : ∀ x, aff n a b x = aff n (a % n) (b % n) x := by
    intro x
    have : a * x + b ≡ a % n * x + b % n [MOD n] :=
      ((Nat.mod_modEq a n).symm.mul_right x).add (Nat.mod_modEq b n).symm
    exact this
  simp only [apCheck, List.all_eq_true, List.any_eq_true, List.mem_range, Bool.and_eq_true,
    decide_eq_true_eq, beq_iff_eq] at h
  obtain ⟨x, hx, t, ht, ⟨ht0, hxt⟩, heq⟩ :=
    h (a % n) (Nat.mod_lt _ hn) (b % n) (Nat.mod_lt _ hn)
  exact ⟨x, t, ht0, hxt, by rw [hred, hred (x + 2 * t), hred (x + t)]; exact heq⟩

set_option maxRecDepth 100000 in
lemma apCheck_small : ∀ n, 5 ≤ n → n ≤ 16 → apCheck n = true := by
  intro n h5 h16
  interval_cases n <;> decide +kernel

/-! ### Large `n`: Dirichlet plus a window count -/

/-- Dirichlet: for `T ≥ 1` there are `1 ≤ t ≤ T` and `s ≡ a t (mod n)` with `|s| (T + 1) ≤ n`. -/
lemma dirichlet_step (n a T : ℕ) (hn : 0 < n) (hT : 0 < T) :
    ∃ t : ℕ, ∃ s : ℤ, 0 < t ∧ t ≤ T ∧ (n : ℤ) ∣ (a : ℤ) * t - s ∧ |s| * (T + 1) ≤ n := by
  obtain ⟨j, k, hk0, hkT, hk⟩ := Real.exists_int_int_abs_mul_sub_le ((a : ℝ) / n) hT
  refine ⟨k.toNat, k * a - j * n, by omega, by omega, ?_, ?_⟩
  · refine ⟨j, ?_⟩
    rw [Int.toNat_of_nonneg hk0.le]; ring
  · have hnR : (0 : ℝ) < n := by exact_mod_cast hn
    have hs : (((k * a - j * n : ℤ)) : ℝ) = n * (k * ((a : ℝ) / n) - j) := by
      push_cast; field_simp
    have habs : |(((k * a - j * n : ℤ)) : ℝ)| * (T + 1) ≤ n := by
      rw [hs, abs_mul, abs_of_pos hnR]
      have hT1 : (0 : ℝ) < T + 1 := by positivity
      calc (n : ℝ) * |k * ((a : ℝ) / n) - j| * (T + 1)
          ≤ n * (1 / (T + 1)) * (T + 1) := by gcongr
        _ = n := by field_simp
    have : ((|k * a - j * n| * (T + 1) : ℤ) : ℝ) ≤ ((n : ℤ) : ℝ) := by
      push_cast at habs ⊢; exact habs
    exact_mod_cast this

/-- Two integers in `[0, n)` that are congruent mod `n` are equal. -/
lemma eq_of_dvd_sub_of_lt {n u v : ℤ} (hd : n ∣ u - v) (hu0 : 0 ≤ u) (hun : u < n)
    (hv0 : 0 ≤ v) (hvn : v < n) : u = v := by
  have := Int.eq_zero_of_abs_lt_dvd hd (by rw [abs_lt]; constructor <;> linarith)
  linarith

/-- The window step: if `s ≡ a t (mod n)` and `2t + 2|s| < n` then the graph contains a progression. -/
lemma window_step {n a b t : ℕ} {s : ℤ} (ha : Nat.Coprime a n) (ht : 0 < t)
    (hd : (n : ℤ) ∣ (a : ℤ) * t - s) (hsmall : 2 * t + 2 * s.natAbs < n) :
    ∃ x : ℕ, x + 2 * t < n ∧
      aff n a b x + aff n a b (x + 2 * t) = 2 * aff n a b (x + t) := by
  have hn : 0 < n := by omega
  set u := s.natAbs with hu
  set c : ℕ := if 0 ≤ s then 0 else 2 * u with hc
  -- the values of the map on `[0, n - 2t)`
  set X := (range (n - 2 * t)).image (aff n a b) with hX
  -- the window
  set W := (range (n - 2 * u)).image (· + c) with hW
  have hinj : Set.InjOn (aff n a b) (range (n - 2 * t) : Set ℕ) := by
    intro x hx y hy hxy
    simp only [coe_range, Set.mem_Iio] at hx hy
    have h1 : a * x + b ≡ a * y + b [MOD n] := hxy
    have h2 := Nat.ModEq.cancel_left_of_coprime (by rw [Nat.gcd_comm]; exact ha)
      (Nat.ModEq.add_right_cancel' b h1)
    exact Nat.ModEq.eq_of_lt_of_lt h2 (by omega) (by omega)
  have hXcard : X.card = n - 2 * t := by rw [hX, card_image_of_injOn hinj, card_range]
  have hWcard : W.card = n - 2 * u := by
    rw [hW, card_image_of_injective _ (add_left_injective c), card_range]
  have hXsub : X ⊆ range n := by
    intro y hy; rw [hX, mem_image] at hy; obtain ⟨x, -, rfl⟩ := hy
    exact mem_range.mpr (Nat.mod_lt _ hn)
  have hWsub : W ⊆ range n := by
    intro y hy; rw [hW, mem_image] at hy; obtain ⟨i, hi, rfl⟩ := hy
    rw [mem_range] at hi ⊢
    rw [hc]; split_ifs <;> omega
  obtain ⟨y, hy⟩ := inter_nonempty_of_card_lt_card_add_card hXsub hWsub
    (by rw [hXcard, hWcard, card_range]; omega)
  rw [mem_inter] at hy
  obtain ⟨hyX, hyW⟩ := hy
  rw [hX, mem_image] at hyX
  obtain ⟨x, hx, rfl⟩ := hyX
  rw [mem_range] at hx
  rw [hW, mem_image] at hyW
  obtain ⟨i, hi, hiy⟩ := hyW
  rw [mem_range] at hi
  refine ⟨x, by omega, ?_⟩
  -- the window gives `0 ≤ y + s` and `y + 2 s < n`
  set y := aff n a b x with hy
  have hy_lt : (y : ℤ) < n := by exact_mod_cast Nat.mod_lt _ hn
  have hwin : 0 ≤ (y : ℤ) + 2 * s ∧ (y : ℤ) + 2 * s < n := by
    have hiy' : (i : ℤ) + c = y := by exact_mod_cast hiy
    have hu' : (u : ℤ) = |s| := by rw [hu]; exact Int.natCast_natAbs s
    by_cases hs : 0 ≤ s
    · have : c = 0 := by rw [hc]; simp [hs]
      rw [this] at hiy'
      have : (u : ℤ) = s := by rw [hu', abs_of_nonneg hs]
      have hi' : (i : ℤ) < n - 2 * u := by
        have : 2 * u ≤ n := by omega
        omega
      constructor <;> omega
    · have : c = 2 * u := by rw [hc]; simp [hs]
      rw [this] at hiy'
      have : (u : ℤ) = -s := by rw [hu', abs_of_neg (by omega)]
      have hi' : (i : ℤ) < n - 2 * u := by
        have : 2 * u ≤ n := by omega
        omega
      push_cast at hiy'
      constructor <;> omega
  -- the heights over `x + k t`
  have hy0 : (0 : ℤ) ≤ y := by positivity
  have hstep : ∀ k : ℕ, k ≤ 2 → (aff n a b (x + k * t) : ℤ) = y + k * s := by
    intro k hk
    have hrange : 0 ≤ (y : ℤ) + k * s ∧ (y : ℤ) + k * s < n := by
      interval_cases k <;> push_cast <;> constructor <;> omega
    apply eq_of_dvd_sub_of_lt (n := (n : ℤ)) _ (by positivity)
      (by exact_mod_cast Nat.mod_lt _ hn) hrange.1 hrange.2
    obtain ⟨m, hm⟩ := hd
    have e1 : ((aff n a b (x + k * t) : ℕ) : ℤ) = ((a : ℤ) * ((x + k * t : ℕ) : ℤ) + b) % n := by
      simp [aff]
    have e2 : (y : ℤ) = ((a : ℤ) * x + b) % n := by simp [hy, aff]
    rw [e1, e2, Int.emod_def, Int.emod_def]
    refine ⟨k * m - ((a : ℤ) * ((x + k * t : ℕ) : ℤ) + b) / n + ((a : ℤ) * x + b) / n, ?_⟩
    push_cast
    linear_combination (k : ℤ) * hm
  have h1 := hstep 1 (by norm_num)
  have h2 := hstep 2 (by norm_num)
  simp only [one_mul, Nat.cast_one] at h1
  have h2' : (aff n a b (x + 2 * t) : ℤ) = y + 2 * s := by exact_mod_cast h2
  have : (y : ℤ) + aff n a b (x + 2 * t) = 2 * aff n a b (x + t) := by
    rw [h1, h2']; ring
  exact_mod_cast this

/-- **E8, progression form.** For `n ≥ 5` and `gcd(a, n) = 1`, the graph of `x ↦ (a x + b) mod n`
contains `x, x + t, x + 2t` (`t ≥ 1`) whose heights are in arithmetic progression. -/
theorem affine_graph_has_ap {n a : ℕ} (b : ℕ) (hn : 5 ≤ n) (ha : Nat.Coprime a n) :
    ∃ x t : ℕ, 0 < t ∧ x + 2 * t < n ∧
      aff n a b x + aff n a b (x + 2 * t) = 2 * aff n a b (x + t) := by
  by_cases hsmall : n ≤ 16
  · exact apCheck_sound (by omega) (apCheck_small n hn hsmall) a b
  push Not at hsmall
  set T := Nat.sqrt n with hT
  have hT4 : 4 ≤ T := by rw [hT, Nat.le_sqrt]; omega
  have hTsq : T * T ≤ n := Nat.sqrt_le n
  have hTlt : n < (T + 1) * (T + 1) := Nat.lt_succ_sqrt n
  obtain ⟨t, s, ht0, htT, hd, hs⟩ := dirichlet_step n a T (by omega) (by omega)
  have hsT : s.natAbs ≤ T := by
    have h1 : (s.natAbs : ℤ) * (T + 1) ≤ n := by rw [Int.natCast_natAbs]; exact hs
    have h2 : s.natAbs * (T + 1) ≤ n := by exact_mod_cast h1
    by_contra hc
    push Not at hc
    have : (T + 1) * (T + 1) ≤ s.natAbs * (T + 1) := Nat.mul_le_mul_right _ hc
    omega
  have hsmall' : 2 * t + 2 * s.natAbs < n := by
    have : 4 * T < n := by
      rcases Nat.lt_or_ge T 5 with h | h
      · have : T = 4 := by omega
        omega
      · nlinarith
    omega
  obtain ⟨x, hx, heq⟩ := window_step (b := b) ha ht0 hd hsmall'
  exact ⟨x, t, ht0, hx, heq⟩

/-- **E8 (coprime case).** For `n ≥ 5` and `gcd(a, n) = 1`, three distinct points of the graph
`{(x, (a x + b) mod n)}` are collinear. The hypothesis `gcd(a, n) = 1` is removed in
`Ouroboros.NoThreeInLine.TorusLine` (`affine_graph_has_collinear_triple`). -/
theorem affine_graph_has_collinear_triple_of_coprime {n a : ℕ} (b : ℕ) (hn : 5 ≤ n)
    (ha : Nat.Coprime a n) :
    ∃ x₁ x₂ x₃ : ℕ, x₁ < x₂ ∧ x₂ < x₃ ∧ x₃ < n ∧
      Collinear3 ((x₁ : ℤ), (aff n a b x₁ : ℤ)) ((x₂ : ℤ), (aff n a b x₂ : ℤ))
        ((x₃ : ℤ), (aff n a b x₃ : ℤ)) := by
  obtain ⟨x, t, ht, hx, heq⟩ := affine_graph_has_ap b hn ha
  exact ⟨x, x + t, x + 2 * t, by omega, by omega, hx, collinear3_of_ap x t _ _ _ heq⟩

/-- A progression in the graph keeps the graph out of every no-three-in-line set. -/
lemma not_contains_of_ap {n a b x t : ℕ} (ht : 0 < t) (hx : x + 2 * t < n)
    (heq : aff n a b x + aff n a b (x + 2 * t) = 2 * aff n a b (x + t))
    (S : Finset (Fin n × Fin n)) (hS : NoThreeInLine S) :
    ∃ x : Fin n, ∀ p ∈ S, ¬ ((p.1 : ℕ) = x ∧ (p.2 : ℕ) = aff n a b x) := by
  by_contra hcon
  push Not at hcon
  have hpos : 0 < n := by omega
  have mem : ∀ (z : ℕ) (hz : z < n),
      ((⟨z, hz⟩ : Fin n), (⟨aff n a b z, Nat.mod_lt _ hpos⟩ : Fin n)) ∈ S := by
    intro z hz
    obtain ⟨p, hp, h1, h2⟩ := hcon ⟨z, hz⟩
    have : p = ((⟨z, hz⟩ : Fin n), (⟨aff n a b z, Nat.mod_lt _ hpos⟩ : Fin n)) := by
      ext <;> simp [h1, h2]
    rw [← this]; exact hp
  apply hS _ (mem x (by omega)) _ (mem (x + t) (by omega)) _ (mem (x + 2 * t) hx)
  · intro h; have := congrArg (fun p : Fin n × Fin n => (p.1 : ℕ)) h; simp at this; omega
  · intro h; have := congrArg (fun p : Fin n × Fin n => (p.1 : ℕ)) h; simp at this; omega
  · intro h; have := congrArg (fun p : Fin n × Fin n => (p.1 : ℕ)) h; simp at this; omega
  · exact collinear3_of_ap x t _ _ _ heq

/-- **E8, consequence (coprime case).** For `n ≥ 5`, a no-three-in-line set never contains a whole affine
permutation graph. The hypothesis `gcd(a, n) = 1` is removed in `Ouroboros.NoThreeInLine.TorusLine`
(`not_contains_affine_graph`). -/
theorem not_contains_affine_graph_of_coprime {n a : ℕ} (b : ℕ) (hn : 5 ≤ n) (ha : Nat.Coprime a n)
    (S : Finset (Fin n × Fin n)) (hS : NoThreeInLine S) :
    ∃ x : Fin n, ∀ p ∈ S, ¬ ((p.1 : ℕ) = x ∧ (p.2 : ℕ) = aff n a b x) := by
  obtain ⟨x, t, ht, hx, heq⟩ := affine_graph_has_ap b hn ha
  exact not_contains_of_ap ht hx heq S hS

end Ouroboros.NoThree
