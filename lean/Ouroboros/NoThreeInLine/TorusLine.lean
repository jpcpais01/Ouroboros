import Ouroboros.NoThreeInLine.Affine

/-!
# No-three-in-line, C-059: a no-three-in-line set meets every line of the torus in `O(√n)` points

Session `20261210-no-three-in-line` (statement and paper proof: SKEPTIC T015; Lean: HERETIC T017).

A *line of the torus* `(ℤ/n)²` is a set `{(x, y) : α x + β y ≡ c (mod n)}` with `gcd(α, β, n) = 1`
(every coset of a cyclic subgroup of order `n` has this form). Pulled back to the grid
`{0,…,n-1}²` it is `onTorusLine n α β c`.

* `exists_short_vector`: the lattice `L = {u ∈ ℤ² : α u₁ + β u₂ ≡ 0 (mod n)}` has a nonzero vector with
  `|u₁| + |u₂| ≤ ⌊√(2n)⌋`. Pigeonhole on the `⌈(k+1)²/2⌉ > n` lattice points of the rotated square
  `0 ≤ i + j ≤ k, 0 ≤ i - j ≤ k`, `k = ⌊√(2n)⌋`, whose differences lie in the diamond `|x| + |y| ≤ k`
  (this replaces Minkowski's theorem in SKEPTIC's proof; same constant).
* `dvd_det_of_mem`: for `u, v ∈ L`, `n ∣ det(u, v)` (needs `gcd(α, β, n) = 1`).
* `card_le_of_dvd_det`: if `u ≠ 0` and `n ∣ det(u, p - q)` for all `p, q` in a subset `A` of a
  no-three-in-line set, then `|A| ≤ 2 (|u₁| + |u₂|)`: the form `φ = u₂ x - u₁ y` is constant on lines of
  direction `u`, takes values in one residue class mod `n` inside an interval of length
  `(|u₁| + |u₂|)(n - 1)`, hence at most `|u₁| + |u₂|` values, and each line holds at most two points.
* **`torus_line_card_le_vec`**: `|S ∩ ℓ| ≤ 2 (|u₁| + |u₂|)` for every nonzero `u ∈ L`.
* **`torus_line_bound`** (C-059): `|S ∩ ℓ| ≤ 2 ⌊√(2n)⌋`.
* **E8 without coprimality**: `affine_graph_has_collinear_triple` and `not_contains_affine_graph`
  hold for every `a` (SKEPTIC T015 §4): for `n ≤ 16` by the kernel check `apCheck_small` (which ranges
  over all `a`), for `n ≥ 17` because the graph of `x ↦ (a x + b) mod n` is `n > 2⌊√(2n)⌋` points of one
  torus line.
-/

namespace Ouroboros.NoThree

open Finset

/-! ### Collinear3 is symmetric -/

lemma Collinear3.swap12 {p q r : ℤ × ℤ} (h : Collinear3 p q r) : Collinear3 q p r := by
  unfold Collinear3 at *; linear_combination -h

lemma Collinear3.swap23 {p q r : ℤ × ℤ} (h : Collinear3 p q r) : Collinear3 p r q := by
  unfold Collinear3 at *; linear_combination -h

/-! ### The torus line -/

/-- The grid point `p` lies on the torus line `α x + β y ≡ c (mod n)`. -/
def onTorusLine (n : ℕ) (α β c : ℤ) (p : Fin n × Fin n) : Prop :=
  (n : ℤ) ∣ α * (toZ p).1 + β * (toZ p).2 - c

instance (n : ℕ) (α β c : ℤ) (p : Fin n × Fin n) : Decidable (onTorusLine n α β c p) := by
  unfold onTorusLine; infer_instance

/-! ### A short vector in the lattice (pigeonhole on a rotated square) -/

/-- The lattice points of the rotated square `0 ≤ i + j ≤ k, 0 ≤ i - j ≤ k`:
`i + j = 2s, i - j = 2t` (left) and `i + j = 2s + 1, i - j = 2t + 1` (right). -/
def rotPt {A B : ℕ} : (Fin A × Fin A) ⊕ (Fin B × Fin B) → ℤ × ℤ
  | .inl st => (((st.1 : ℕ) : ℤ) + (st.2 : ℕ), ((st.1 : ℕ) : ℤ) - (st.2 : ℕ))
  | .inr st => (((st.1 : ℕ) : ℤ) + (st.2 : ℕ) + 1, ((st.1 : ℕ) : ℤ) - (st.2 : ℕ))

/-- `i + j` and `i - j` of a point of the rotated square lie in `[0, k]`. -/
lemma rotPt_bounds {k : ℕ} (e : (Fin (k / 2 + 1) × Fin (k / 2 + 1)) ⊕ (Fin ((k + 1) / 2) × Fin ((k + 1) / 2))) :
    0 ≤ (rotPt e).1 + (rotPt e).2 ∧ (rotPt e).1 + (rotPt e).2 ≤ k ∧
      0 ≤ (rotPt e).1 - (rotPt e).2 ∧ (rotPt e).1 - (rotPt e).2 ≤ k := by
  rcases e with ⟨s, t⟩ | ⟨s, t⟩
  · have hs := s.isLt; have ht := t.isLt
    simp only [rotPt]
    omega
  · have hs := s.isLt; have ht := t.isLt
    simp only [rotPt]
    omega

lemma rotPt_injective {A B : ℕ} : Function.Injective (rotPt (A := A) (B := B)) := by
  intro e e' h
  rcases e with ⟨s, t⟩ | ⟨s, t⟩ <;> rcases e' with ⟨s', t'⟩ | ⟨s', t'⟩ <;>
    simp only [rotPt, Prod.mk.injEq] at h <;> obtain ⟨h1, h2⟩ := h
  · have : (s : ℕ) = s' := by omega
    have : (t : ℕ) = t' := by omega
    congr 1; ext <;> simp [*]
  · omega
  · omega
  · have : (s : ℕ) = s' := by omega
    have : (t : ℕ) = t' := by omega
    congr 1; ext <;> simp [*]

/-- The rotated square has more than `n` lattice points when `k = ⌊√(2n)⌋`. -/
lemma rot_card_gt (n : ℕ) :
    n < (Nat.sqrt (2 * n) / 2 + 1) * (Nat.sqrt (2 * n) / 2 + 1) +
      (Nat.sqrt (2 * n) + 1) / 2 * ((Nat.sqrt (2 * n) + 1) / 2) := by
  have h := Nat.lt_succ_sqrt (2 * n)
  set k := Nat.sqrt (2 * n)
  obtain ⟨m, hm | hm⟩ := Nat.even_or_odd' k
  · rw [hm] at h ⊢
    have e1 : 2 * m / 2 = m := by omega
    have e2 : (2 * m + 1) / 2 = m := by omega
    rw [e1, e2]; nlinarith
  · rw [hm] at h ⊢
    have e1 : (2 * m + 1) / 2 = m := by omega
    have e2 : (2 * m + 1 + 1) / 2 = m + 1 := by omega
    rw [e1, e2]; nlinarith

/-- **Short vector.** For `n ≥ 1` and any `α, β`, some nonzero `u` with `n ∣ α u₁ + β u₂` has
`|u₁| + |u₂| ≤ ⌊√(2n)⌋`. -/
theorem exists_short_vector {n : ℕ} (hn : 0 < n) (α β : ℤ) :
    ∃ u : ℤ × ℤ, u ≠ 0 ∧ (n : ℤ) ∣ α * u.1 + β * u.2 ∧
      u.1.natAbs + u.2.natAbs ≤ Nat.sqrt (2 * n) := by
  have : NeZero n := ⟨by omega⟩
  set k := Nat.sqrt (2 * n)
  let f : (Fin (k / 2 + 1) × Fin (k / 2 + 1)) ⊕ (Fin ((k + 1) / 2) × Fin ((k + 1) / 2)) → ZMod n :=
    fun e => ((α * (rotPt e).1 + β * (rotPt e).2 : ℤ) : ZMod n)
  have hcard : Fintype.card (ZMod n) < Fintype.card
      ((Fin (k / 2 + 1) × Fin (k / 2 + 1)) ⊕ (Fin ((k + 1) / 2) × Fin ((k + 1) / 2))) := by
    simp only [ZMod.card, Fintype.card_sum, Fintype.card_prod, Fintype.card_fin]
    exact rot_card_gt n
  obtain ⟨e, e', hne, hf⟩ := Fintype.exists_ne_map_eq_of_card_lt f hcard
  refine ⟨rotPt e - rotPt e', ?_, ?_, ?_⟩
  · intro h; exact hne (rotPt_injective (sub_eq_zero.mp h))
  · have := (ZMod.intCast_eq_intCast_iff_dvd_sub _ _ n).mp hf.symm
    simp only [Prod.fst_sub, Prod.snd_sub]
    have e : α * (rotPt e).1 + β * (rotPt e).2 - (α * (rotPt e').1 + β * (rotPt e').2) =
        α * ((rotPt e).1 - (rotPt e').1) + β * ((rotPt e).2 - (rotPt e').2) := by ring
    rw [← e]; exact this
  · have b := rotPt_bounds e
    have b' := rotPt_bounds e'
    simp only [Prod.fst_sub, Prod.snd_sub]
    omega

/-! ### Every two vectors of the lattice have determinant divisible by `n` -/

theorem dvd_det_of_mem {n : ℕ} {α β : ℤ} (hcop : Int.gcd (Int.gcd α β) n = 1) {u v : ℤ × ℤ}
    (hu : (n : ℤ) ∣ α * u.1 + β * u.2) (hv : (n : ℤ) ∣ α * v.1 + β * v.2) :
    (n : ℤ) ∣ u.2 * v.1 - u.1 * v.2 := by
  set D := u.2 * v.1 - u.1 * v.2
  have hα : (n : ℤ) ∣ α * D := by
    have : α * D = u.2 * (α * v.1 + β * v.2) - v.2 * (α * u.1 + β * u.2) := by simp only [D]; ring
    rw [this]; exact dvd_sub (dvd_mul_of_dvd_right hv _) (dvd_mul_of_dvd_right hu _)
  have hβ : (n : ℤ) ∣ β * D := by
    have : β * D = v.1 * (α * u.1 + β * u.2) - u.1 * (α * v.1 + β * v.2) := by simp only [D]; ring
    rw [this]; exact dvd_sub (dvd_mul_of_dvd_right hu _) (dvd_mul_of_dvd_right hv _)
  have hg : (n : ℤ) ∣ D * (Int.gcd α β : ℤ) := by
    rw [Int.gcd_eq_gcd_ab α β]
    have : D * (α * Int.gcdA α β + β * Int.gcdB α β) =
        Int.gcdA α β * (α * D) + Int.gcdB α β * (β * D) := by ring
    rw [this]; exact dvd_add (dvd_mul_of_dvd_right hα _) (dvd_mul_of_dvd_right hβ _)
  have hc : IsCoprime (n : ℤ) (Int.gcd α β : ℤ) := by
    rw [Int.isCoprime_iff_gcd_eq_one, Int.gcd_comm]; exact_mod_cast hcop
  exact hc.dvd_of_dvd_mul_right hg

/-! ### The line count -/

/-- `c x - min 0 c · N` lies in `[0, |c| N]` for `0 ≤ x ≤ N`. -/
lemma shift_bounds (c x N : ℤ) (hx0 : 0 ≤ x) (hxN : x ≤ N) :
    0 ≤ c * x - min 0 c * N ∧ c * x - min 0 c * N ≤ (c.natAbs : ℤ) * N := by
  rcases le_or_gt 0 c with hc | hc
  · rw [min_eq_left hc, Int.natCast_natAbs, abs_of_nonneg hc]
    constructor <;> nlinarith
  · rw [min_eq_right hc.le, Int.natCast_natAbs, abs_of_neg hc]
    constructor <;> nlinarith

/-- Three points on which `φ = u₂ x - u₁ y` takes one value, with `u ≠ 0`, are collinear. -/
lemma collinear3_of_phi_eq {u p q r : ℤ × ℤ} (hu : u ≠ 0)
    (hq : u.2 * q.1 - u.1 * q.2 = u.2 * p.1 - u.1 * p.2)
    (hr : u.2 * r.1 - u.1 * r.2 = u.2 * p.1 - u.1 * p.2) : Collinear3 p q r := by
  unfold Collinear3
  have h2 : u.2 * ((q.1 - p.1) * (r.2 - p.2) - (q.2 - p.2) * (r.1 - p.1)) = 0 := by
    linear_combination (r.2 - p.2) * hq - (q.2 - p.2) * hr
  have h1 : u.1 * ((q.1 - p.1) * (r.2 - p.2) - (q.2 - p.2) * (r.1 - p.1)) = 0 := by
    linear_combination (r.1 - p.1) * hq - (q.1 - p.1) * hr
  by_cases hu2 : u.2 = 0
  · have hu1 : u.1 ≠ 0 := by
      intro hu1; exact hu (Prod.ext hu1 hu2)
    have := (mul_eq_zero.mp h1).resolve_left hu1
    linarith
  · have := (mul_eq_zero.mp h2).resolve_left hu2
    linarith

/-- **The line count.** If `u ≠ 0` and `n ∣ det(u, p - q)` for all `p, q ∈ A ⊆ S`, with `S` free of
three collinear points, then `|A| ≤ 2 (|u₁| + |u₂|)`. -/
theorem card_le_of_dvd_det {n : ℕ} (S A : Finset (Fin n × Fin n)) (hS : NoThreeInLine S) (hA : A ⊆ S)
    (u : ℤ × ℤ) (hu : u ≠ 0)
    (hdet : ∀ p ∈ A, ∀ q ∈ A,
      (n : ℤ) ∣ u.2 * ((toZ p).1 - (toZ q).1) - u.1 * ((toZ p).2 - (toZ q).2)) :
    A.card ≤ 2 * (u.1.natAbs + u.2.natAbs) := by
  rcases A.eq_empty_or_nonempty with hA0 | ⟨p₀, hp₀⟩
  · simp [hA0]
  have hn : 0 < n := Fin.pos p₀.1
  set m := u.1.natAbs + u.2.natAbs with hm
  let φ : Fin n × Fin n → ℤ := fun p => u.2 * (toZ p).1 - u.1 * (toZ p).2
  set N : ℤ := (n : ℤ) - 1 with hN
  set lo : ℤ := min 0 u.2 * N + min 0 (-u.1) * N with hlo
  -- `φ - lo ∈ [0, m N]` on the grid
  have hwin : ∀ p : Fin n × Fin n, 0 ≤ φ p - lo ∧ φ p - lo ≤ (m : ℤ) * N := by
    intro p
    have hx0 : (0 : ℤ) ≤ (toZ p).1 := by simp [toZ]
    have hxN : (toZ p).1 ≤ N := by simp only [toZ, hN]; have := p.1.isLt; omega
    have hy0 : (0 : ℤ) ≤ (toZ p).2 := by simp [toZ]
    have hyN : (toZ p).2 ≤ N := by simp only [toZ, hN]; have := p.2.isLt; omega
    have b1 := shift_bounds u.2 _ N hx0 hxN
    have b2 := shift_bounds (-u.1) _ N hy0 hyN
    rw [Int.natAbs_neg] at b2
    have e : φ p - lo = (u.2 * (toZ p).1 - min 0 u.2 * N) + (-u.1 * (toZ p).2 - min 0 (-u.1) * N) := by
      simp only [φ, hlo]; ring
    have em : (m : ℤ) * N = (u.2.natAbs : ℤ) * N + (u.1.natAbs : ℤ) * N := by
      simp only [hm]; push_cast; ring
    rw [e, em]; constructor <;> linarith [b1.1, b1.2, b2.1, b2.2]
  -- fibres of `φ` have at most two points
  have hfib : ∀ v ∈ A.image φ, (A.filter (fun p => φ p = v)).card ≤ 2 := by
    intro v _
    by_contra hc
    push Not at hc
    obtain ⟨p, hp, q, hq, r, hr, hpq, hpr, hqr⟩ := Finset.two_lt_card.mp hc
    simp only [Finset.mem_filter] at hp hq hr
    apply hS p (hA hp.1) q (hA hq.1) r (hA hr.1) hpq hpr hqr
    exact collinear3_of_phi_eq hu (hq.2.trans hp.2.symm) (hr.2.trans hp.2.symm)
  -- the image of `φ` has at most `m` values
  have himg : (A.image φ).card ≤ m := by
    have hmaps : ∀ v ∈ A.image φ, ((v - lo) / n).toNat ∈ Finset.range m := by
      intro v hv
      obtain ⟨p, -, rfl⟩ := Finset.mem_image.mp hv
      obtain ⟨h0, h1⟩ := hwin p
      rw [Finset.mem_range]
      have hlt : φ p - lo < (m : ℤ) * n := by
        have : (m : ℤ) * N < (m : ℤ) * n := by
          rcases Nat.eq_zero_or_pos m with hm0 | hm0
          · exfalso
            apply hu
            have h1' : u.1.natAbs = 0 := by omega
            have h2' : u.2.natAbs = 0 := by omega
            exact Prod.ext (Int.natAbs_eq_zero.mp h1') (Int.natAbs_eq_zero.mp h2')
          · have : (0 : ℤ) < m := by exact_mod_cast hm0
            nlinarith
        linarith
      have hq : (φ p - lo) / n < m := by
        apply Int.ediv_lt_of_lt_mul (by exact_mod_cast hn)
        linarith
      have hq0 : 0 ≤ (φ p - lo) / n := Int.ediv_nonneg h0 (by positivity)
      omega
    have hinj : Set.InjOn (fun v => ((v - lo) / n).toNat) (A.image φ : Set ℤ) := by
      intro v hv w hw hvw
      simp only [Finset.coe_image, Set.mem_image, Finset.mem_coe] at hv hw
      obtain ⟨p, hp, rfl⟩ := hv
      obtain ⟨q, hq, rfl⟩ := hw
      have hq0 : 0 ≤ (φ p - lo) / n := Int.ediv_nonneg (hwin p).1 (by positivity)
      have hq0' : 0 ≤ (φ q - lo) / n := Int.ediv_nonneg (hwin q).1 (by positivity)
      have hdiv : (φ p - lo) / n = (φ q - lo) / n := by
        simp only at hvw; omega
      have hmod : (φ p - lo) % n = (φ q - lo) % n := by
        apply Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
        apply Int.emod_eq_zero_of_dvd
        have e : φ p - lo - (φ q - lo) = u.2 * ((toZ p).1 - (toZ q).1) - u.1 * ((toZ p).2 - (toZ q).2) := by
          simp only [φ]; ring
        rw [e]; exact hdet p hp q hq
      have e1 := Int.emod_add_mul_ediv (φ p - lo) n
      have e2 := Int.emod_add_mul_ediv (φ q - lo) n
      rw [hdiv, hmod] at e1
      linarith
    calc (A.image φ).card ≤ (Finset.range m).card := Finset.card_le_card_of_injOn _ hmaps hinj
      _ = m := Finset.card_range m
  calc A.card ≤ 2 * (A.image φ).card := Finset.card_le_mul_card_image A 2 hfib
    _ ≤ 2 * m := by omega

/-! ### The torus-line bound (C-059) -/

/-- **Torus-line bound, lattice form.** Let `S` have no three in line and let `ℓ` be the torus line
`α x + β y ≡ c (mod n)`, `gcd(α, β, n) = 1`. For every nonzero `u` with `α u₁ + β u₂ ≡ 0 (mod n)`,
`|S ∩ ℓ| ≤ 2 (|u₁| + |u₂|)`. -/
theorem torus_line_card_le_vec {n : ℕ} (S : Finset (Fin n × Fin n)) (hS : NoThreeInLine S)
    {α β : ℤ} (c : ℤ) (hcop : Int.gcd (Int.gcd α β) n = 1) (u : ℤ × ℤ) (hu : u ≠ 0)
    (huL : (n : ℤ) ∣ α * u.1 + β * u.2) :
    (S.filter (onTorusLine n α β c)).card ≤ 2 * (u.1.natAbs + u.2.natAbs) := by
  apply card_le_of_dvd_det S _ hS (Finset.filter_subset _ _) u hu
  intro p hp q hq
  simp only [Finset.mem_filter, onTorusLine] at hp hq
  have hv : (n : ℤ) ∣ α * ((toZ p).1 - (toZ q).1) + β * ((toZ p).2 - (toZ q).2) := by
    have e : α * ((toZ p).1 - (toZ q).1) + β * ((toZ p).2 - (toZ q).2) =
        (α * (toZ p).1 + β * (toZ p).2 - c) - (α * (toZ q).1 + β * (toZ q).2 - c) := by ring
    rw [e]; exact dvd_sub hp.2 hq.2
  exact dvd_det_of_mem (v := ((toZ p).1 - (toZ q).1, (toZ p).2 - (toZ q).2)) hcop huL hv

/-- **C-059, the torus-line bound.** A no-three-in-line subset of the `n × n` grid meets every line
`α x + β y ≡ c (mod n)` of the torus `(ℤ/n)²` (`gcd(α, β, n) = 1`) in at most `2 ⌊√(2n)⌋` points. -/
theorem torus_line_bound {n : ℕ} (S : Finset (Fin n × Fin n)) (hS : NoThreeInLine S)
    {α β : ℤ} (c : ℤ) (hcop : Int.gcd (Int.gcd α β) n = 1) :
    (S.filter (onTorusLine n α β c)).card ≤ 2 * Nat.sqrt (2 * n) := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · have : S = ∅ := Finset.eq_empty_of_isEmpty S
    simp [this]
  obtain ⟨u, hu, huL, hshort⟩ := exists_short_vector hn α β
  exact (torus_line_card_le_vec S hS c hcop u hu huL).trans (by omega)

/-- `2 ⌊√(2n)⌋ < n` for `n ≥ 9`. -/
lemma two_sqrt_two_mul_lt {n : ℕ} (hn : 9 ≤ n) : 2 * Nat.sqrt (2 * n) < n := by
  have h := Nat.sqrt_le (2 * n)
  set k := Nat.sqrt (2 * n)
  by_contra hc
  push Not at hc
  nlinarith

/-! ### E8 without the coprimality hypothesis -/

/-- For `n ≥ 9`, no no-three-in-line set contains the whole graph of `x ↦ (a x + b) mod n`, for any `a`:
the graph is `n` points of the torus line `-a x + y ≡ b (mod n)`. -/
lemma not_contains_affine_graph_large {n a : ℕ} (b : ℕ) (hn : 9 ≤ n)
    (S : Finset (Fin n × Fin n)) (hS : NoThreeInLine S) :
    ∃ x : Fin n, ∀ p ∈ S, ¬ ((p.1 : ℕ) = x ∧ (p.2 : ℕ) = aff n a b x) := by
  by_contra hcon
  push Not at hcon
  set A := S.filter (onTorusLine n (-(a : ℤ)) 1 b) with hA
  have hcop : Int.gcd (Int.gcd (-(a : ℤ)) 1) n = 1 := by simp
  have hbound := torus_line_bound S hS (b : ℤ) hcop
  rw [← hA] at hbound
  have hsub : (Finset.univ : Finset (Fin n)) ⊆ A.image Prod.fst := by
    intro x _
    obtain ⟨p, hp, h1, h2⟩ := hcon x
    refine Finset.mem_image.mpr ⟨p, Finset.mem_filter.mpr ⟨hp, ?_⟩, Fin.ext h1⟩
    unfold onTorusLine toZ
    simp only
    rw [h2, h1]
    unfold aff
    refine ⟨-(((a * x + b : ℕ) : ℤ) / n), ?_⟩
    have := Int.emod_add_mul_ediv ((a * x + b : ℕ) : ℤ) n
    push_cast at this ⊢
    linarith
  have h1 : n ≤ A.card := by
    calc n = (Finset.univ : Finset (Fin n)).card := by simp
      _ ≤ (A.image Prod.fst).card := Finset.card_le_card hsub
      _ ≤ A.card := Finset.card_image_le
  have := two_sqrt_two_mul_lt hn
  omega

/-- **E8, consequence, every `a`.** For `n ≥ 5` and all `a, b`, a no-three-in-line set never contains a
whole affine graph `{(x, (a x + b) mod n)}`: some column `x` misses its point. -/
theorem not_contains_affine_graph {n a : ℕ} (b : ℕ) (hn : 5 ≤ n)
    (S : Finset (Fin n × Fin n)) (hS : NoThreeInLine S) :
    ∃ x : Fin n, ∀ p ∈ S, ¬ ((p.1 : ℕ) = x ∧ (p.2 : ℕ) = aff n a b x) := by
  by_cases hsmall : n ≤ 16
  · obtain ⟨x, t, ht, hx, heq⟩ := apCheck_sound (by omega) (apCheck_small n hn hsmall) a b
    exact not_contains_of_ap ht hx heq S hS
  · exact not_contains_affine_graph_large b (by omega) S hS

/-- Three collinear points with distinct first coordinates can be listed in increasing order. -/
lemma collinear3_sorted (P : ℕ → ℤ × ℤ) {x y z : ℕ} (hxy : x ≠ y) (hxz : x ≠ z) (hyz : y ≠ z)
    (h : Collinear3 (P x) (P y) (P z)) :
    ∃ x₁ x₂ x₃ : ℕ, x₁ < x₂ ∧ x₂ < x₃ ∧ (x₃ = x ∨ x₃ = y ∨ x₃ = z) ∧
      Collinear3 (P x₁) (P x₂) (P x₃) := by
  rcases Nat.lt_or_gt_of_ne hxy with h1 | h1 <;> rcases Nat.lt_or_gt_of_ne hxz with h2 | h2 <;>
    rcases Nat.lt_or_gt_of_ne hyz with h3 | h3
  · exact ⟨x, y, z, h1, h3, by simp, h⟩
  · exact ⟨x, z, y, h2, h3, by simp, h.swap23⟩
  · omega
  · exact ⟨z, x, y, h2, h1, by simp, h.swap23.swap12⟩
  · exact ⟨y, x, z, h1, h2, by simp, h.swap12⟩
  · omega
  · exact ⟨y, z, x, h3, h2, by simp, h.swap12.swap23⟩
  · exact ⟨z, y, x, h3, h1, by simp, h.swap12.swap23.swap12⟩

/-- **E8, every `a`.** For `n ≥ 5` and all `a, b`, three distinct points of the graph
`{(x, (a x + b) mod n)}` are collinear. -/
theorem affine_graph_has_collinear_triple {n a : ℕ} (b : ℕ) (hn : 5 ≤ n) :
    ∃ x₁ x₂ x₃ : ℕ, x₁ < x₂ ∧ x₂ < x₃ ∧ x₃ < n ∧
      Collinear3 ((x₁ : ℤ), (aff n a b x₁ : ℤ)) ((x₂ : ℤ), (aff n a b x₂ : ℤ))
        ((x₃ : ℤ), (aff n a b x₃ : ℤ)) := by
  have hpos : 0 < n := by omega
  let g : Fin n → Fin n × Fin n := fun x => (x, ⟨aff n a b x, Nat.mod_lt _ hpos⟩)
  set G := (Finset.univ : Finset (Fin n)).image g with hG
  by_contra hno
  have hG3 : NoThreeInLine G := by
    intro p hp q hq r hr hpq hpr hqr hcol
    obtain ⟨x, -, rfl⟩ := Finset.mem_image.mp hp
    obtain ⟨y, -, rfl⟩ := Finset.mem_image.mp hq
    obtain ⟨z, -, rfl⟩ := Finset.mem_image.mp hr
    have ne : ∀ {x y : Fin n}, g x ≠ g y → (x : ℕ) ≠ y := by
      intro x y h hxy; exact h (by rw [Fin.ext hxy])
    obtain ⟨x₁, x₂, x₃, h12, h23, h3, hc⟩ :=
      collinear3_sorted (fun w => ((w : ℤ), (aff n a b w : ℤ))) (ne hpq) (ne hpr) (ne hqr) hcol
    exact hno ⟨x₁, x₂, x₃, h12, h23, by rcases h3 with h | h | h <;> omega, hc⟩
  obtain ⟨x, hx⟩ := not_contains_affine_graph (a := a) b hn G hG3
  exact hx (g x) (Finset.mem_image_of_mem _ (Finset.mem_univ _)) ⟨rfl, rfl⟩

end Ouroboros.NoThree
