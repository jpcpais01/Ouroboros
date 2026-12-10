import Mathlib
import Ouroboros.ThreeBody.Letters

/-!
# Three-body problem, Tier I: symmetries at the raw-crossing level (Skeptic's T029 repairs)

Session 20261210-three-body, VISIONARY (T031). Pure algebra and combinatorics; no dynamics.

The Skeptic (T029 §2) found a gap in step 3 of T2 (T020): stutter cancellation has no canonical
survivors, so a physical shift symmetry does not descend to a well-defined automorphism of the
*reduced* syzygy sequence (counterexample: the eight `012012` with `π = (+1)` and shift `1`). The
repair is to work with the **raw** crossing sequence, where the symmetry acts exactly, and to note
that the matrix class does not see stutters (`r_j² = 1`). This file formalizes that repair, and the
Skeptic's sharpening (C′) of the reversibility statement.

**Model.** The raw crossing sequence of a periodic shape curve is a function `c : ℕ → ZMod 3`
(arc crossed at the `i`-th crossing); one period is `seg c 0 N`. Crossing directions
(`N→S` = `+1`, `S→N` = `-1`, or any nonzero alternating integer) are `dir : ℕ → ℤ` with
`dir (i+1) = - dir i` (consecutive crossings alternate hemispheres). A symmetry `ĝ = (ρ, π)` acts on
labels by `π` (realized in `PGL(2,ℤ)` by `μ`, with `det μ = sgn π`) and on directions by the
orientation character `χ = det ρ · sgn π` (C6). These two physical inputs enter as hypotheses
(`hc`, `hdir`/`hχ`); everything else is proven.

**Results.**
* (a) Shift symmetries, raw level.
  - `symSeq π a d = a · π(a) ⋯ π^{d-1}(a)`; `seg_symSeq` : if `c (i+m) = π (c i)` then
    `seg c 0 (d·m) = symSeq π (seg c 0 m) d` (one period is the `d`-fold twisted repetition);
  - `power_of_symm` : `W(a · π(a) ⋯ π^{d-1}(a)) = ± (W(a) μ)^d` for any `d` (generalizes
    `Letters.cube_of_symm`, `square_of_symm`), with **no stutter-freeness hypothesis**;
  - `reflProd_stutter` : `W(u · j j · v) = W(u · v)`, so the raw and the reduced sequence have the same
    class, and (B) never needed the reduced-level automorphism;
  - `shift_parity` : directions force `(-1)^m = χ` (so `(-1)^{N/d} = χ`);
  - `raw_shift_root` (**(B), raw form**) : `W(c) = ± h^d`, `h = W(a) μ_π`, `(-1)^{N/d} = χ`,
    `det h = det ρ`, `h ≡ μ_π (mod 2)`;
  - `raw_choreography`, `raw_half_period_antiholomorphic`, `raw_half_period_holomorphic_transposition` :
    the three instantiations (3-cycle, `d = 3`; `π ∈ {id, (ij)}`, `d = 2`).
* (b) Reversing symmetries with a rotation.
  - `reflProd_rotate` : rotating a sequence conjugates its class by a reflection product;
  - `reversible_conj_rotate` : `s.reverse = (π s).rotate r` ⇒ `∃ P, det P = (-1)^r det μ_π`,
    `P W = ± W⁻¹ P` (upgrade of `Letters.reversible_conj`, which needed `r = 0`);
  - `reversal_parity` : directions force `(-1)^r = χ` in the list convention;
  - `reversor_split` (**(C′)**) : `det ρ = +1` ⇒ `W` is conjugate to `±W⁻¹` by an `SL(2,ℤ)` element
    (the class is **reciprocal**, fixed by Sarnak's `φ_R`); `det ρ = -1` ⇒ `W` is `SL(2,ℤ)`-conjugate
    to `± w W⁻¹ w` with `w = diag(1,-1)` (the class is fixed by Sarnak's `φ_A = φ_R φ_w`).

* (L6, Architect T031) Fibonacci: `fig8_eq_fib_sixth` (`τ W(012012) = F⁶ τ`, `det τ = 1`, `tr = 18`),
  `fibM_pow`, `trace_fibM_pow` (traces are Lucas numbers), `fibM_red_order` (`F mod 2` has order 3,
  `det F = -1`, so the eight's `ℤ₆` is `φ(F) = σm`), `fib_satellite_rule` (`tr F^{2k}` odd iff `3 ∤ k`).
* (L2, Architect T031) `mobius_T_complex`, `lam_T_isometry` : the 3-cycle `T ζ = (ζ+3)/(1-ζ)` has
  `Im T ζ = 4 Im ζ/|1-ζ|²` and `λ(Tζ)|T'(ζ)|² = λ(ζ)`: an isometry of the pants metric preserving the
  upper half-plane (the line that completes the floor C2 for all three pairs of arcs, Skeptic T029 §4b).

**Not formalized** (as in `Letters.lean`): that the physical symmetry maps crossings to crossings with
the stated label permutation and direction factor (the hypotheses `hc`, `hdir`); the λ-lift.
-/

namespace Ouroboros.ThreeBody.Symmetry

open Matrix Ouroboros.ThreeBody.Letters

/-! ### (a) Shift symmetries at the raw level -/

/-- `symSeq π a d = a · π(a) · π²(a) ⋯ π^{d-1}(a)`. -/
def symSeq (π : ZMod 3 → ZMod 3) : List (ZMod 3) → ℕ → List (ZMod 3)
  | _, 0 => []
  | a, d + 1 => a ++ symSeq π (a.map π) d

lemma symSeq_map (π : ZMod 3 → ZMod 3) :
    ∀ (d : ℕ) (a : List (ZMod 3)), (symSeq π a d).map π = symSeq π (a.map π) d
  | 0, _ => rfl
  | d + 1, a => by
    simp only [symSeq, List.map_append]
    rw [symSeq_map π d (a.map π)]

lemma symSeq_length (π : ZMod 3 → ZMod 3) :
    ∀ (d : ℕ) (a : List (ZMod 3)), (symSeq π a d).length = d * a.length
  | 0, _ => by simp [symSeq]
  | d + 1, a => by
    simp only [symSeq, List.length_append, symSeq_length π d (a.map π), List.length_map]
    ring

/-- One stretch of the raw crossing sequence: crossings `s, s+1, …, s+len-1`. -/
def seg (c : ℕ → ZMod 3) (s len : ℕ) : List (ZMod 3) := (List.range len).map (fun i => c (s + i))

lemma seg_length (c : ℕ → ZMod 3) (s len : ℕ) : (seg c s len).length = len := by simp [seg]

lemma seg_add (c : ℕ → ZMod 3) (s m k : ℕ) : seg c s (m + k) = seg c s m ++ seg c (s + m) k := by
  simp only [seg, List.range_add, List.map_append, List.map_map]
  congr 1
  apply List.map_congr_left
  intro i _
  simp [Function.comp, add_assoc]

lemma seg_shift (c : ℕ → ZMod 3) (π : ZMod 3 → ZMod 3) (m : ℕ) (hc : ∀ i, c (i + m) = π (c i))
    (s k : ℕ) : seg c (s + m) k = (seg c s k).map π := by
  simp only [seg, List.map_map]
  apply List.map_congr_left
  intro i _
  simp only [Function.comp]
  rw [← hc]; congr 1; ring

/-- **A shift symmetry makes one period a twisted repetition.** If the raw crossing sequence satisfies
`c (i + m) = π (c i)`, then the `d·m` crossings from `0` are `a · π(a) ⋯ π^{d-1}(a)`, `a` the first `m`. -/
theorem seg_symSeq (c : ℕ → ZMod 3) (π : ZMod 3 → ZMod 3) (m : ℕ) (hc : ∀ i, c (i + m) = π (c i)) :
    ∀ d : ℕ, seg c 0 (d * m) = symSeq π (seg c 0 m) d
  | 0 => by simp [seg, symSeq]
  | d + 1 => by
    have hs := seg_shift c π m hc 0 (d * m)
    rw [zero_add] at hs
    rw [Nat.succ_mul, Nat.add_comm (d * m) m, seg_add, zero_add, hs, seg_symSeq c π m hc d, symSeq_map]
    rfl

lemma pow_succ_conj {M : Type*} [Monoid M] (x y : M) (n : ℕ) :
    (x * y) ^ (n + 1) = x * (y * x) ^ n * y := by
  induction n with
  | zero => simp
  | succ n ih => rw [pow_succ, ih, pow_succ]; simp only [mul_assoc]

lemma symSeq_power_aux (π : ZMod 3 → ZMod 3) (μ : M2)
    (hμ : ∀ j, PEq (μ * refl j) (refl (π j) * μ)) :
    ∀ (d : ℕ) (a : List (ZMod 3)), PEq (reflProd (symSeq π a d) * μ ^ d) ((reflProd a * μ) ^ d)
  | 0, a => by simp only [symSeq, pow_zero, mul_one]; exact PEq.rfl' _
  | d + 1, a => by
    have ih := symSeq_power_aux π μ hμ d (a.map π)
    have hA : PEq (μ * reflProd a) (reflProd (a.map π) * μ) := conj_reflProd π μ hμ a
    rw [symSeq, reflProd_append, pow_succ_conj (reflProd a) μ d, pow_succ μ d]
    have e : reflProd a * reflProd (symSeq π (a.map π) d) * (μ ^ d * μ) =
        reflProd a * (reflProd (symSeq π (a.map π) d) * μ ^ d) * μ := by simp only [mul_assoc]
    rw [e]
    exact ((PEq.rfl' _).mul (ih.trans (PEq.pow hA d).symm)).mul (PEq.rfl' _)

/-- **Order-`d` symmetry ⇒ `d`-th power (any `d`).** If `μ` realizes `π` on the reflections and
`μ^d = ±1`, then `W(a · π(a) ⋯ π^{d-1}(a)) = ± (W(a) μ)^d`. No stutter-freeness is assumed. -/
theorem power_of_symm (π : ZMod 3 → ZMod 3) (μ : M2) (hμ : ∀ j, PEq (μ * refl j) (refl (π j) * μ))
    (d : ℕ) (hd : PEq (μ ^ d) 1) (a : List (ZMod 3)) :
    PEq (reflProd (symSeq π a d)) ((reflProd a * μ) ^ d) := by
  have h1 : PEq (reflProd (symSeq π a d) * 1) (reflProd (symSeq π a d) * μ ^ d) :=
    (PEq.rfl' _).mul hd.symm
  rw [mul_one] at h1
  exact h1.trans (symSeq_power_aux π μ hμ d a)

/-- **Stutters are invisible to the class**: `W(u · j j · v) = W(u · v)` (since `r_j² = 1`). So the raw
crossing sequence and its stutter-reduction have the same matrix. -/
lemma reflProd_stutter (u v : List (ZMod 3)) (j : ZMod 3) :
    reflProd (u ++ j :: j :: v) = reflProd (u ++ v) := by
  rw [reflProd_append, reflProd_append]
  simp only [reflProd, List.map_cons, List.prod_cons]
  rw [← mul_assoc (refl j), refl_sq, one_mul]

/-- Alternating directions: `dir i = (-1)^i dir 0`. -/
lemma dir_eq (dir : ℕ → ℤ) (halt : ∀ i, dir (i + 1) = - dir i) (i : ℕ) :
    dir i = (-1) ^ i * dir 0 := by
  induction i with
  | zero => simp
  | succ i ih => rw [halt, ih, pow_succ]; ring

/-- **Parity of the shift.** Crossings alternate direction; the symmetry sends crossing `0` to crossing
`m` and multiplies directions by `χ`. Then `χ = (-1)^m`. -/
theorem shift_parity (dir : ℕ → ℤ) (halt : ∀ i, dir (i + 1) = - dir i) (h0 : dir 0 ≠ 0)
    (m : ℕ) (χ : ℤ) (hdir : dir m = χ * dir 0) : (-1) ^ m = χ := by
  rw [dir_eq dir halt m] at hdir
  exact mul_right_cancel₀ h0 hdir

/-- **(B), raw form (Skeptic's repair of T2, T029 §2 (i)–(ii)).** Let a shift symmetry `ĝ = (ρ, π)` act on
the raw crossing sequence by `c (i + m) = π (c i)`, multiplying directions by `χ`, where `μ` realizes
`π` with `μ^d = ±1` and `χ = ε · det μ` (`ε = det ρ`, `det μ = sgn π`). Then for one period
`c = a · π(a) ⋯ π^{d-1}(a)` of `N = d·m` crossings, with `h = W(a) μ`:
`W(c) = ± h^d`, `(-1)^{N/d} = χ`, `det h = det ρ`, and `h ≡ μ (mod 2)`. -/
theorem raw_shift_root (π : ZMod 3 → ZMod 3) (μ : M2) (hμ : ∀ j, PEq (μ * refl j) (refl (π j) * μ))
    (d m : ℕ) (hd : PEq (μ ^ d) 1) (c : ℕ → ZMod 3) (hc : ∀ i, c (i + m) = π (c i))
    (dir : ℕ → ℤ) (halt : ∀ i, dir (i + 1) = - dir i) (h0 : dir 0 ≠ 0)
    (χ ε : ℤ) (hdir : dir m = χ * dir 0) (hμdet : μ.det = 1 ∨ μ.det = -1) (hχ : χ = ε * μ.det) :
    seg c 0 (d * m) = symSeq π (seg c 0 m) d ∧
      PEq (reflProd (seg c 0 (d * m))) ((reflProd (seg c 0 m) * μ) ^ d) ∧
      (-1) ^ m = χ ∧ (reflProd (seg c 0 m) * μ).det = ε ∧
      Modular.red (reflProd (seg c 0 m) * μ) = Modular.red μ := by
  have hseq := seg_symSeq c π m hc d
  have hpar := shift_parity dir halt h0 m χ hdir
  refine ⟨hseq, hseq ▸ power_of_symm π μ hμ d hd _, hpar, ?_, ?_⟩
  · rw [det_mul, reflProd_det, seg_length, hpar, hχ, mul_assoc]
    rcases hμdet with h | h <;> rw [h] <;> ring
  · rw [Modular.red, map_mul, ← Modular.red, ← Modular.red, red_reflProd, one_mul]

/-- The relabelling `j ↦ j + c` (`c ≠ 0`) is realized by `tau` or `tau2`: an element of `SL(2,ℤ)`,
cube `±1`, odd trace. -/
lemma cycle_realizer (c : ZMod 3) (hc : c ≠ 0) :
    ∃ μ : M2, (∀ j, PEq (μ * refl j) (refl (j + c) * μ)) ∧ PEq (μ ^ 3) 1 ∧ μ.det = 1 ∧
      Odd μ.trace := by
  fin_cases c
  · exact absurd rfl hc
  · exact ⟨tau, tau_conj, tau_cube, tau_det, by decide⟩
  · exact ⟨tau2, tau2_conj, tau2_cube, tau2_det, by decide⟩

/-- **Choreographies, raw level.** A shift symmetry by `m` crossings composed with a 3-cycle of labels
and a rotation (`det ρ = 1`, so `χ = +1`) forces `m` even (`N ≡ 0 mod 6`) and `W(c) = ± g³` with
`det g = 1`, `tr g` odd. Stutters allowed; no reduced-level automorphism needed. -/
theorem raw_choreography (k : ZMod 3) (hk : k ≠ 0) (m : ℕ) (c : ℕ → ZMod 3)
    (hc : ∀ i, c (i + m) = c i + k) (dir : ℕ → ℤ) (halt : ∀ i, dir (i + 1) = - dir i)
    (h0 : dir 0 ≠ 0) (hdir : dir m = dir 0) :
    Even m ∧ ∃ g : M2, g.det = 1 ∧ Odd g.trace ∧ PEq (reflProd (seg c 0 (3 * m))) (g ^ 3) := by
  obtain ⟨μ, hμ, h3, hdet, hodd⟩ := cycle_realizer k hk
  obtain ⟨-, hW, hpar, hdeth, hred⟩ := raw_shift_root (· + k) μ hμ 3 m h3 c hc dir halt h0 1 1
    (by rw [hdir, one_mul]) (Or.inl hdet) (by rw [hdet]; ring)
  refine ⟨?_, _, hdeth, ?_, hW⟩
  · by_contra hne
    rw [Nat.not_even_iff_odd] at hne
    rw [hne.neg_one_pow] at hpar
    exact absurd hpar (by decide)
  · rw [← ZMod.intCast_eq_one_iff_odd] at hodd ⊢
    rw [← Modular.red_trace, hred, Modular.red_trace, hodd]

/-- **Antiholomorphic half-period symmetries, raw level** (`det ρ = -1`): class A (`π = id`, so
`χ = -1`) and class B (`π : j ↦ 2t - j` a transposition, so `χ = +1`). In both, `W(c) = ± h²` with
`det h = -1` (hence, by reduction theory, odd primitive CF period). -/
theorem raw_half_period_antiholomorphic (m : ℕ) (c : ℕ → ZMod 3)
    (dir : ℕ → ℤ) (halt : ∀ i, dir (i + 1) = - dir i) (h0 : dir 0 ≠ 0)
    (hcase : ((∀ i, c (i + m) = c i) ∧ dir m = - dir 0) ∨
      (∃ t : ZMod 3, (∀ i, c (i + m) = 2 * t - c i) ∧ dir m = dir 0)) :
    ∃ h : M2, h.det = -1 ∧ PEq (reflProd (seg c 0 (2 * m))) (h ^ 2) := by
  rcases hcase with ⟨hc, hdir⟩ | ⟨t, hc, hdir⟩
  · have hμ : ∀ j, PEq ((1 : M2) * refl j) (refl (id j) * 1) := fun j => by
      rw [one_mul, mul_one]; exact PEq.rfl' _
    obtain ⟨-, hW, -, hdeth, -⟩ := raw_shift_root id 1 hμ 2 m (by rw [one_pow]; exact PEq.rfl' _)
      c hc dir halt h0 (-1) (-1) (by rw [hdir]; ring) (Or.inl det_one) (by rw [det_one]; ring)
    exact ⟨_, hdeth, hW⟩
  · obtain ⟨-, hW, -, hdeth, -⟩ := raw_shift_root (fun j => 2 * t - j) (mu t) (mu_conj t) 2 m
      (mu_sq t) c hc dir halt h0 1 (-1) (by rw [hdir, one_mul]) (Or.inr (mu_det t))
      (by rw [mu_det]; ring)
    exact ⟨_, hdeth, hW⟩

/-- **Holomorphic half-period transposition, raw level** (`det ρ = +1`, `π : j ↦ 2t - j`):
`W(c) = ± h²` with `det h = 1` and `tr h` even (`h mod 2` is a transposition). -/
theorem raw_half_period_holomorphic_transposition (t : ZMod 3) (m : ℕ) (c : ℕ → ZMod 3)
    (hc : ∀ i, c (i + m) = 2 * t - c i)
    (dir : ℕ → ℤ) (halt : ∀ i, dir (i + 1) = - dir i) (h0 : dir 0 ≠ 0)
    (hdir : dir m = - dir 0) :
    Odd m ∧ ∃ h : M2, h.det = 1 ∧ Even h.trace ∧ PEq (reflProd (seg c 0 (2 * m))) (h ^ 2) := by
  have hpar := shift_parity dir halt h0 m (-1) (by rw [hdir]; ring)
  have hodd : Odd m := by
    rcases Nat.even_or_odd m with h | h
    · rw [h.neg_one_pow] at hpar; exact absurd hpar (by decide)
    · exact h
  have hu : Odd (seg c 0 m).length := by rw [seg_length]; exact hodd
  obtain ⟨h, hdet, hev, hsq⟩ := holomorphic_half_period (seg c 0 m) t hu
  refine ⟨hodd, h, hdet, hev, ?_⟩
  have hseq := seg_symSeq c (fun j => 2 * t - j) m hc 2
  rw [hseq]
  simpa [symSeq] using hsq

/-! ### (b) Reversing symmetries with a rotation: reciprocal vs `φ_A` -/

/-- Rotating a sequence by `k` conjugates its class by the reflection product of the first `k` letters. -/
lemma reflProd_rotate (l : List (ZMod 3)) (k : ℕ) (hk : k ≤ l.length) :
    reflProd (l.take k) * reflProd (l.rotate k) = reflProd l * reflProd (l.take k) := by
  have hl : reflProd l = reflProd (l.take k) * reflProd (l.drop k) := by
    rw [← reflProd_append, List.take_append_drop]
  rw [List.rotate_eq_drop_append_take hk, reflProd_append, hl]
  simp only [mul_assoc]

/-- **Reversibility with a rotation (Skeptic's upgrade of `Letters.reversible_conj`).** If
`s.reverse = (π s).rotate r` (time reversal composed with a relabeling `π`, realized by `μ`, read from a
shifted start), then there is `P` with `det P = (-1)^r · det μ` and `P W = ± W⁻¹ P`, where
`W⁻¹ = W(s.reverse)` (`Letters.reflProd_reverse`). -/
theorem reversible_conj_rotate (π : ZMod 3 → ZMod 3) (μ : M2)
    (hμ : ∀ j, PEq (μ * refl j) (refl (π j) * μ)) (s : List (ZMod 3)) (hs : Even s.length)
    (hne : s ≠ []) (r : ℕ) (hrev : s.reverse = (s.map π).rotate r) :
    ∃ P : M2, P.det = (-1) ^ r * μ.det ∧ PEq (P * reflProd s) (reflProd s.reverse * P) := by
  set L := s.map π with hL
  have hlen : L.length = s.length := by simp [hL]
  have hpos : 0 < L.length := by rw [hlen]; exact List.length_pos_iff.mpr hne
  set k := r % L.length with hk
  have hkle : k ≤ L.length := (Nat.mod_lt _ hpos).le
  have hrot : L.rotate r = L.rotate k := by rw [hk, List.rotate_mod]
  set T := L.take k
  set X := reflProd T
  set X' := reflProd T.reverse
  have hX'X : X' * X = 1 := reflProd_reverse T
  have hconj := reflProd_rotate L k hkle
  refine ⟨X' * μ, ?_, ?_⟩
  · rw [det_mul, reflProd_det, List.length_reverse, List.length_take, min_eq_left hkle]
    congr 1
    have hev : Even L.length := hlen ▸ hs
    conv_rhs => rw [← Nat.mod_add_div r L.length]
    rw [pow_add, pow_mul, hev.neg_one_pow, one_pow, mul_one]
  · -- P W = X' μ W ≈ X' (W(L)) μ = X' X W(rot) μ ... and W(s.reverse) P = W(rot) X' μ
    have hW : PEq (μ * reflProd s) (reflProd L * μ) := conj_reflProd π μ hμ s
    have hrevW : reflProd s.reverse = reflProd (L.rotate k) := by rw [hrev, hrot]
    -- reflProd L = X * W(rot) * X'  (from X * W(rot) = W(L) * X and X X' = 1)
    have hXX' : X * X' = 1 := by
      have := reflProd_reverse T.reverse
      rwa [List.reverse_reverse] at this
    have hL' : reflProd L = X * reflProd (L.rotate k) * X' := by
      rw [hconj, mul_assoc, hXX', mul_one]
    rw [hrevW]
    have e1 : X' * μ * reflProd s = X' * (μ * reflProd s) := by rw [mul_assoc]
    rw [e1]
    refine ((PEq.rfl' X').mul hW).trans ?_
    rw [hL']
    have e2 : X' * (X * reflProd (L.rotate k) * X' * μ) = (X' * X) * reflProd (L.rotate k) * (X' * μ) := by
      simp only [mul_assoc]
    rw [e2, hX'X, one_mul]
    exact PEq.rfl' _

/-- **Parity of the reversal (list convention).** Directions alternate along one period of `N` (even)
crossings. Time reversal flips each direction, the symmetry multiplies by `χ`, and the reversed
crossing `0` (original crossing `N-1`) is the relabelled crossing `r mod N`. Then `χ = (-1)^r`. -/
theorem reversal_parity (dir : ℕ → ℤ) (halt : ∀ i, dir (i + 1) = - dir i) (h0 : dir 0 ≠ 0)
    (N : ℕ) (hN : Even N) (hNpos : 0 < N) (r : ℕ) (χ : ℤ)
    (hdir : - dir (N - 1) = χ * dir (r % N)) : χ = (-1) ^ r := by
  rw [dir_eq dir halt (N - 1), dir_eq dir halt (r % N)] at hdir
  have h1 : -((-1 : ℤ) ^ (N - 1)) = 1 := by
    obtain ⟨n, rfl⟩ : ∃ n, N = n + 1 := ⟨N - 1, by omega⟩
    have : Odd n := by
      rcases Nat.even_or_odd n with h | h
      · exact absurd hN (by rw [Nat.not_even_iff_odd]; exact h.add_one)
      · exact h
    simp [this.neg_one_pow]
  have h2 : ((-1 : ℤ)) ^ (r % N) = (-1) ^ r := by
    conv_rhs => rw [← Nat.mod_add_div r N]
    rw [pow_add, pow_mul, hN.neg_one_pow, one_pow, mul_one]
  rw [← neg_mul, h1, one_mul, h2, ← mul_assoc] at hdir
  have h3 : χ * (-1) ^ r = 1 := by
    have := mul_right_cancel₀ h0 (hdir.symm.trans (one_mul _).symm)
    exact this
  calc χ = χ * ((-1) ^ r * (-1) ^ r) := by rw [← pow_add, ← two_mul, pow_mul]; simp
    _ = (χ * (-1) ^ r) * (-1) ^ r := by ring
    _ = (-1) ^ r := by rw [h3, one_mul]

/-- Sarnak's `w = diag(1, -1)`, the generator of `PGL(2,ℤ)/PSL(2,ℤ)`. -/
def wd : M2 := !![1, 0; 0, -1]

lemma wd_sq : wd * wd = 1 := by decide
lemma wd_det : wd.det = -1 := by decide

/-- **(C′) The reversor split (Skeptic T029 §3).** A reversing symmetry `ĝ = (ρ, π)` with
`s.reverse = (π s).rotate r`, `χ = (-1)^r` (from `reversal_parity`) and `χ = det ρ · sgn π`
(`sgn π = det μ`) gives:
* `det ρ = +1` : `W` is conjugate to `±W⁻¹` by an element of `SL(2,ℤ)`: the `PSL(2,ℤ)` class is
  **reciprocal** (fixed by Sarnak's `φ_R : γ ↦ γ⁻¹`);
* `det ρ = -1` : `W` is `SL(2,ℤ)`-conjugate to `± w W⁻¹ w`: the class is fixed by
  **`φ_A = φ_R ∘ φ_w`**, `φ_w(γ) = w⁻¹ γ w`. -/
theorem reversor_split (π : ZMod 3 → ZMod 3) (μ : M2)
    (hμ : ∀ j, PEq (μ * refl j) (refl (π j) * μ)) (s : List (ZMod 3)) (hs : Even s.length)
    (hne : s ≠ []) (r : ℕ) (hrev : s.reverse = (s.map π).rotate r)
    (χ ε : ℤ) (hχr : χ = (-1) ^ r) (hμdet : μ.det = 1 ∨ μ.det = -1) (hχ : χ = ε * μ.det) :
    (ε = 1 → ∃ P : M2, P.det = 1 ∧ PEq (P * reflProd s) (reflProd s.reverse * P)) ∧
    (ε = -1 → ∃ Q : M2, Q.det = 1 ∧ PEq (Q * reflProd s) (wd * reflProd s.reverse * wd * Q)) := by
  obtain ⟨P, hPdet, hP⟩ := reversible_conj_rotate π μ hμ s hs hne r hrev
  have hPε : P.det = ε := by
    rw [hPdet, ← hχr, hχ, mul_assoc]
    rcases hμdet with h | h <;> rw [h] <;> ring
  refine ⟨fun hε => ⟨P, hPε.trans hε, hP⟩, fun hε => ⟨wd * P, ?_, ?_⟩⟩
  · rw [det_mul, wd_det, hPε, hε]; ring
  · have e1 : wd * P * reflProd s = wd * (P * reflProd s) := by rw [mul_assoc]
    have e2 : wd * reflProd s.reverse * wd * (wd * P) = wd * (reflProd s.reverse * P) := by
      calc wd * reflProd s.reverse * wd * (wd * P)
          = wd * reflProd s.reverse * (wd * wd) * P := by simp only [mul_assoc]
        _ = wd * (reflProd s.reverse * P) := by rw [wd_sq, mul_one, mul_assoc]
    rw [e1, e2]
    exact (PEq.rfl' wd).mul hP

/-! ### L6 (Architect T031): the eight is the Fibonacci matrix to the sixth -/

/-- The Fibonacci matrix `F` (the golden geodesic, `det F = -1`). -/
def fibM : M2 := !![1, 1; 1, 0]

/-- `F^(n+1) = [[fib(n+2), fib(n+1)], [fib(n+1), fib n]]`. -/
lemma fibM_pow (n : ℕ) :
    fibM ^ (n + 1) = !![(Nat.fib (n + 2) : ℤ), Nat.fib (n + 1); Nat.fib (n + 1), Nat.fib n] := by
  induction n with
  | zero => simp [fibM]
  | succ n ih =>
    rw [pow_succ, ih]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [fibM, Matrix.mul_apply, Fin.sum_univ_two, Nat.fib_add_two] <;> ring

/-- `tr F^(n+1) = fib(n+2) + fib n`, the Lucas number `L_{n+1}`. -/
lemma trace_fibM_pow (n : ℕ) : (fibM ^ (n + 1)).trace = Nat.fib (n + 2) + Nat.fib n := by
  rw [fibM_pow]; simp [Matrix.trace_fin_two]

/-- **The figure-eight class is `F⁶`, exactly, up to `SL(2,ℤ)` conjugation:** `τ · W(012012) = F⁶ · τ`
with `τ = [[1,-1],[1,0]]` (`det τ = 1`). Hence `tr W₈ = L₆ = 18`. -/
theorem fig8_eq_fib_sixth : tau * reflProd [0, 1, 2, 0, 1, 2] = fibM ^ 6 * tau ∧ tau.det = 1 ∧
    (fibM ^ 6).trace = 18 := by
  refine ⟨by decide, tau_det, by decide⟩

/-- `F mod 2` has order 3 (a 3-cycle in `S₃ = GL(2,𝔽₂)`), `det F = -1`: so `φ(F) = σ m` has order 6. -/
theorem fibM_red_order : orderOf (Modular.red fibM) = 3 ∧ fibM.det = -1 := by
  refine ⟨?_, by decide⟩
  rw [orderOf_eq_prime_iff]
  exact ⟨by decide, by decide⟩

/-- **Šuvakov's rule via Fibonacci.** The cube root `F^{2k}` of the satellite class `F^{6k}` is a 3-cycle
mod 2 (odd trace) iff `3 ∤ k`. -/
theorem fib_satellite_rule (k : ℕ) : Odd (fibM ^ (2 * k)).trace ↔ ¬ 3 ∣ k := by
  have h := Modular.odd_trace_pow_iff (fibM ^ 2) (by decide) k
  rw [← pow_mul] at h
  rw [h]
  have : Odd (fibM ^ 2).trace := by decide
  simp [this]

/-! ### L2 (Architect T031): the 3-cycle `T ζ = (ζ+3)/(1-ζ)` is an isometry of the pants metric

In real coordinates `ζ = a + i b`, with `q = |1-ζ|²`: `T ζ = A + i B`, `A = ((a+3)(1-a) - b²)/q`,
`B = 4b/q` (so `Im T ζ = 4 Im ζ / |1-ζ|²` and `T` preserves the upper half-plane), `|T'|² = 16/q²`, and
`λ(T ζ) |T'(ζ)|² = λ(ζ)` for the Intuitionist's conformal factor
`λ(ζ) = (1 + 4/|ζ-1|² + 4/|ζ+1|²)/(|ζ|² + 3)`. -/

/-- The conformal factor of the equal-mass strong-force pants metric (Intuitionist T021). -/
noncomputable def lam (a b : ℝ) : ℝ := (1 + 4 / ((a - 1) ^ 2 + b ^ 2) + 4 / ((a + 1) ^ 2 + b ^ 2)) / (a ^ 2 + b ^ 2 + 3)

lemma mobius_T_complex (z : ℂ) (hz : z ≠ 1) :
    (z + 3) / (1 - z) = ⟨((z.re + 3) * (1 - z.re) - z.im ^ 2) / ((1 - z.re) ^ 2 + z.im ^ 2),
      4 * z.im / ((1 - z.re) ^ 2 + z.im ^ 2)⟩ := by
  have hq : (1 - z.re) ^ 2 + z.im ^ 2 ≠ 0 := by
    intro h
    have h1 : 1 - z.re = 0 := by nlinarith [sq_nonneg (1 - z.re), sq_nonneg z.im]
    have h2 : z.im = 0 := by nlinarith [sq_nonneg (1 - z.re), sq_nonneg z.im]
    exact hz (Complex.ext (by simp; linarith) (by simp [h2]))
  have hz' : (1 - z) ≠ 0 := sub_ne_zero.mpr (Ne.symm hz)
  rw [div_eq_iff hz']
  apply Complex.ext <;> simp [Complex.mul_re, Complex.mul_im] <;> field_simp <;> ring

theorem lam_T_isometry (a b : ℝ) (h1 : (1 - a) ^ 2 + b ^ 2 ≠ 0) (h2 : (a + 1) ^ 2 + b ^ 2 ≠ 0) :
    let q := (1 - a) ^ 2 + b ^ 2
    lam (((a + 3) * (1 - a) - b ^ 2) / q) (4 * b / q) * (16 / q ^ 2) = lam a b := by
  intro q
  have hq : q ≠ 0 := h1
  have e1 : (((a + 3) * (1 - a) - b ^ 2) / q - 1) ^ 2 + (4 * b / q) ^ 2 = 4 * ((a + 1) ^ 2 + b ^ 2) / q := by
    field_simp; ring
  have e2 : (((a + 3) * (1 - a) - b ^ 2) / q + 1) ^ 2 + (4 * b / q) ^ 2 = 16 / q := by
    field_simp; ring
  have e3 : (((a + 3) * (1 - a) - b ^ 2) / q) ^ 2 + (4 * b / q) ^ 2 + 3 = 4 * (a ^ 2 + b ^ 2 + 3) / q := by
    field_simp; ring
  have h3 : a ^ 2 + b ^ 2 + 3 ≠ 0 := by positivity
  have h4 : (a - 1) ^ 2 + b ^ 2 = q := by simp only [q]; ring
  unfold lam
  rw [e1, e2, e3, h4]
  field_simp
  ring

/-! ### Sanity checks -/

/-- The figure-eight `0 1 2 0 1 2`: the raw shift by `2` with `j ↦ j + 2` (not the shift by `1`!) is the
choreographic one, and one period is `symSeq (·+2) [0,1] 3`. -/
example : seg (fun i => (i : ZMod 3)) 0 (3 * 2) = symSeq (· + 2) [0, 1] 3 := by decide

/-- The eight `0 1 2 0 1 2` has two kinds of reversors. With `π = (0 2)` (fixing `1`) the rotation is
`r = 0`, so `χ = +1`, `det ρ = -1` (mirror type): `φ_A`. With `π = (1 2)` (fixing `0`) the rotation
is `r = 1`, so `χ = -1`, `det ρ = +1` (holomorphic): reciprocal. The eight's class is both. -/
example : ([0, 1, 2, 0, 1, 2] : List (ZMod 3)).reverse =
    (([0, 1, 2, 0, 1, 2] : List (ZMod 3)).map (fun j => 2 * 1 - j)).rotate 0 ∧
    ([0, 1, 2, 0, 1, 2] : List (ZMod 3)).reverse =
    (([0, 1, 2, 0, 1, 2] : List (ZMod 3)).map (fun j => 2 * 0 - j)).rotate 1 := by
  decide

end Ouroboros.ThreeBody.Symmetry
