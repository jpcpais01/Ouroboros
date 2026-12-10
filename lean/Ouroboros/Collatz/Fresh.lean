import Ouroboros.Collatz.Pipe

/-!
# Fresh residues at first passage (INTUITIONIST, session 20261209-collatz-ii, T029)

* `block_one`     : among `q` consecutive integers exactly one `b` has `(c + u b) % q = r` when `u ⊥ q`.
* `ap_count`      : among `q t` consecutive integers exactly `t` such `b`.
* `prefix_strictMono` : for fixed low bits `a` and `i ≤ j`, `b ↦ T^i (a + 2^j b)` is strictly increasing,
  so any first-passage event cuts the high part `b` into an interval.
* `fresh_residue` : the point `T^j (a + 2^j b)` is exactly equidistributed modulo every `q` prime to `3`
  on every run of `q t` consecutive `b`, whatever the low bits `a` (i.e. whatever the parity word).
-/

namespace Ouroboros.Collatz.Pipe

open Finset

lemma inj_block (u c q B : ℤ) (hq : 0 < q) (hu : IsCoprime u q) :
    Set.InjOn (fun b => (c + u * b) % q) (Ico B (B + q) : Set ℤ) := by
  intro b hb b' hb' h
  simp only [coe_Ico, Set.mem_Ico] at hb hb'
  have h1 : q ∣ u * (b - b') := by
    have := Int.emod_emod_of_dvd (c + u * b) (dvd_refl q)
    have h2 : (c + u * b - (c + u * b')) % q = 0 := by
      rw [Int.sub_emod]; simp only at h; rw [h]; simp
    have : u * (b - b') = c + u * b - (c + u * b') := by ring
    rw [this]; exact Int.dvd_of_emod_eq_zero h2
  have h3 : q ∣ b - b' := hu.symm.dvd_of_dvd_mul_left h1
  obtain ⟨k, hk⟩ := h3
  have : k = 0 := by
    by_contra hk0
    rcases lt_or_gt_of_ne hk0 with hl | hl
    · have : q * k ≤ -q := by nlinarith
      linarith
    · have : q ≤ q * k := by nlinarith
      linarith
  subst this; linarith

lemma block_one (u c q r B : ℤ) (hq : 0 < q) (hr0 : 0 ≤ r) (hrq : r < q) (hu : IsCoprime u q) :
    ((Ico B (B + q)).filter (fun b => (c + u * b) % q = r)).card = 1 := by
  have hinj := inj_block u c q B hq hu
  have himg : (Ico B (B + q)).image (fun b => (c + u * b) % q) = Ico 0 q := by
    apply Finset.eq_of_subset_of_card_le
    · intro x hx
      simp only [mem_image, mem_Ico] at hx ⊢
      obtain ⟨b, -, rfl⟩ := hx
      exact ⟨Int.emod_nonneg _ hq.ne', Int.emod_lt_of_pos _ hq⟩
    · rw [Finset.card_image_of_injOn hinj]; simp
  have hr : r ∈ (Ico B (B + q)).image (fun b => (c + u * b) % q) := by
    rw [himg]; simp [hr0, hrq]
  obtain ⟨b, hb, hbr⟩ := mem_image.1 hr
  rw [Finset.card_eq_one]
  refine ⟨b, ?_⟩
  ext b'
  simp only [mem_filter, mem_singleton]
  constructor
  · rintro ⟨hb', h'⟩
    exact hinj (by simpa using hb') (by simpa using hb) (by simp only; rw [h', hbr])
  · rintro rfl; exact ⟨hb, hbr⟩

theorem ap_count (u c q r B : ℤ) (t : ℕ) (hq : 0 < q) (hr0 : 0 ≤ r) (hrq : r < q)
    (hu : IsCoprime u q) :
    ((Ico B (B + q * t)).filter (fun b => (c + u * b) % q = r)).card = t := by
  induction t with
  | zero => simp
  | succ t ih =>
    have hsplit : Ico B (B + q * ((t + 1 : ℕ) : ℤ)) = Ico B (B + q * t) ∪ Ico (B + q * t) (B + q * t + q) := by
      have e : B + q * ((t + 1 : ℕ) : ℤ) = B + q * t + q := by push_cast; ring
      rw [e, Finset.Ico_union_Ico_eq_Ico] <;> nlinarith
    rw [hsplit, filter_union, card_union_of_disjoint]
    · rw [ih, block_one u c q r (B + q * t) hq hr0 hrq hu]
    · apply disjoint_filter_filter
      exact Finset.Ico_disjoint_Ico_consecutive _ _ _

/-- For fixed low bits `a` and `i ≤ j`, the prefix values are strictly increasing in the high part. -/
theorem prefix_strictMono (a : ℤ) {i j : ℕ} (hij : i ≤ j) :
    StrictMono (fun b : ℤ => T^[i] (a + 2 ^ j * b)) := by
  intro b b' hbb'
  have e : ∀ b : ℤ, a + 2 ^ j * b = a + 2 ^ i * (2 ^ (j - i) * b) := by
    intro b; rw [← mul_assoc, ← pow_add, Nat.add_sub_cancel' hij]
  simp only
  rw [e b, e b', (pipe i a _).2, (pipe i a _).2]
  have h3 : (0 : ℤ) < 3 ^ odds i a := by positivity
  have h2 : (0 : ℤ) < 2 ^ (j - i) := by positivity
  have : 2 ^ (j - i) * b < 2 ^ (j - i) * b' := by nlinarith
  nlinarith

/-- **Fresh residue.** Whatever the low bits `a` (hence the parity word), the point `T^j (a + 2^j b)` is exactly
equidistributed modulo any `q` prime to `3` along every run of `q t` consecutive high parts `b`. -/
theorem fresh_residue (a q r B : ℤ) (j t : ℕ) (hq : 0 < q) (hr0 : 0 ≤ r) (hrq : r < q)
    (h3 : IsCoprime (3 : ℤ) q) :
    ((Ico B (B + q * t)).filter (fun b => (T^[j] (a + 2 ^ j * b)) % q = r)).card = t := by
  have h := ap_count (3 ^ odds j a) (T^[j] a) q r B t hq hr0 hrq (IsCoprime.pow_left h3)
  convert h using 3 with b
  rw [(pipe j a b).2]

end Ouroboros.Collatz.Pipe
