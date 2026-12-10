import Mathlib

/-!
# The number is a pipe: AP-to-AP, the ternary ceiling and the register

Session 20261209-collatz-ii, INTUITIONIST (T006 statements, formalized at T017).

We work on `ℤ` (sign-blind by construction) with the accelerated map
`T x = x/2` (x even), `(3x+1)/2` (x odd).

* `odds k x` : number of odd steps among the first `k` steps of the orbit of `x` (the `m` of T006).
* `cc k x`   : the "carry" `c_w`, defined so that `2^k T^k x = 3^m x + c_w` (`affine`).

Main results (no `sorry`):
* `affine`        : `2^k * T^[k] x = 3^(odds k x) * x + cc k x`.
* `pipe`          : AP-to-AP, `T^[k] (x + 2^k b) = T^[k] x + 3^(odds k x) * b`;
  `odds_periodic`, `cc_periodic`: the word data `(m, c_w)` depend only on `x mod 2^k`.
* `cc_nonneg`, `cc_lower`, `cc_upper` : `3^m - 2^m ≤ c_w`, `2^m c_w ≤ 2^k (3^m - 2^m)`
  (so `c_w / 3^m < 2^(k-m)`).
* `ceiling`       : `0 ≤ x`, `2x < 2^k`, `m ≥ 1` ⇒ `0 ≤ T^k x < 3^m`  (ternary ceiling).
* `ceiling_neg`   : `-2^k < x < 0` ⇒ `-3^m < T^k x < 0`               (the negative side).
* `register`      : under the hypotheses of `ceiling`, `T^k x` is THE least residue `y ∈ [0,3^m)` of
  `c_w · 2^(-k)` mod `3^m`; `register_neg` : for negatives it is that residue minus `3^m`.
  Hence (with `cc_periodic`) once `2x < 2^k` the next parity bit is a function of the word alone.
* `doob_words`    : the forward `κ = 1` law (Doob's maximal inequality for the ledger `3^m/2^k`) on
  parity words: `#{w ∈ {0,1}^K : ∃ k ≤ K, λ·ℓ_k(w) ≥ t} · t ≤ 2^K · λ`.
-/

namespace Ouroboros.Collatz.Pipe

/-- The accelerated Collatz map on `ℤ`. -/
def T (x : ℤ) : ℤ := if x % 2 = 0 then x / 2 else (3 * x + 1) / 2

/-- Number of odd steps among the first `k` steps of the orbit of `x`. -/
def odds : ℕ → ℤ → ℕ
  | 0, _ => 0
  | k + 1, x => (if x % 2 = 0 then 0 else 1) + odds k (T x)

/-- The carry `c_w`: `2^k T^k x = 3^m x + c_w`. -/
def cc : ℕ → ℤ → ℤ
  | 0, _ => 0
  | k + 1, x => 2 * cc k (T x) + (if x % 2 = 0 then 0 else 3 ^ odds k (T x))

lemma T_even {x : ℤ} (h : x % 2 = 0) : 2 * T x = x := by
  simp only [T, h, ite_true]; omega

lemma T_odd {x : ℤ} (h : x % 2 ≠ 0) : 2 * T x = 3 * x + 1 := by
  simp only [T, h, ite_false]; omega

/-- The affine formula `2^k T^k x = 3^m x + c_w`. -/
theorem affine (k : ℕ) (x : ℤ) : 2 ^ k * T^[k] x = 3 ^ odds k x * x + cc k x := by
  induction k generalizing x with
  | zero => simp [odds, cc]
  | succ k ih =>
    rw [Function.iterate_succ_apply, pow_succ]
    have h := ih (T x)
    by_cases hx : x % 2 = 0
    · have h2 := T_even hx
      simp only [odds, cc, hx, ite_true, zero_add, add_zero]
      calc 2 ^ k * 2 * T^[k] (T x) = 2 * (2 ^ k * T^[k] (T x)) := by ring
        _ = _ := by rw [h]; linear_combination (3 ^ odds k (T x)) * h2
    · have h2 := T_odd hx
      simp only [odds, cc, hx, ite_false]
      rw [add_comm 1 (odds k (T x)), pow_succ]
      calc 2 ^ k * 2 * T^[k] (T x) = 2 * (2 ^ k * T^[k] (T x)) := by ring
        _ = 2 * (3 ^ odds k (T x) * T x + cc k (T x)) := by rw [h]
        _ = 3 ^ odds k (T x) * (2 * T x) + 2 * cc k (T x) := by ring
        _ = _ := by rw [h2]; ring

lemma mod_two_add_even (x b : ℤ) (k : ℕ) : (x + 2 ^ (k + 1) * b) % 2 = x % 2 := by
  have e : x + 2 ^ (k + 1) * b = x + 2 * (2 ^ k * b) := by ring
  rw [e]; omega

lemma T_add (x b : ℤ) (k : ℕ) :
    T (x + 2 ^ (k + 1) * b) = T x + (if x % 2 = 0 then 1 else 3) * (2 ^ k * b) := by
  have hp := mod_two_add_even x b k
  have e : x + 2 ^ (k + 1) * b = x + 2 * (2 ^ k * b) := by ring
  rw [e] at hp ⊢
  by_cases hx : x % 2 = 0
  · have h1 := T_even hx
    have h2 := T_even (hp.trans hx)
    simp only [hx, ite_true, one_mul]
    omega
  · have h1 := T_odd hx
    have h2 := T_odd (by rw [hp]; exact hx)
    simp only [hx, ite_false]
    omega

/-- AP-to-AP (Terras/Everett): the class `x mod 2^k` is carried affinely onto a class mod `3^m`,
and the parity word (hence `m`) is constant on the class. -/
theorem pipe (k : ℕ) (x b : ℤ) :
    odds k (x + 2 ^ k * b) = odds k x ∧ T^[k] (x + 2 ^ k * b) = T^[k] x + 3 ^ odds k x * b := by
  induction k generalizing x b with
  | zero => simp [odds]
  | succ k ih =>
    have hp := mod_two_add_even x b k
    have hT := T_add x b k
    by_cases hx : x % 2 = 0
    · simp only [hx, ite_true, one_mul] at hT
      obtain ⟨h1, h2⟩ := ih (T x) b
      refine ⟨?_, ?_⟩
      · simp only [odds, hp, hx, ite_true, hT, h1]
      · rw [Function.iterate_succ_apply, Function.iterate_succ_apply, hT, h2]
        simp [odds, hx]
    · simp only [hx, ite_false] at hT
      obtain ⟨h1, h2⟩ := ih (T x) (3 * b)
      have e : 3 * (2 ^ k * b) = 2 ^ k * (3 * b) := by ring
      refine ⟨?_, ?_⟩
      · simp only [odds, hp, hx, ite_false, hT, e, h1]
      · rw [Function.iterate_succ_apply, Function.iterate_succ_apply, hT, e, h2]
        simp only [odds, hx, ite_false]
        rw [add_comm 1 (odds k (T x)), pow_succ]; ring

theorem odds_periodic (k : ℕ) (x b : ℤ) : odds k (x + 2 ^ k * b) = odds k x := (pipe k x b).1

theorem cc_periodic (k : ℕ) (x b : ℤ) : cc k (x + 2 ^ k * b) = cc k x := by
  have h1 := affine k (x + 2 ^ k * b)
  have h2 := affine k x
  obtain ⟨ho, hT⟩ := pipe k x b
  rw [ho, hT] at h1
  have : 2 ^ k * (T^[k] x + 3 ^ odds k x * b) = 2 ^ k * T^[k] x + 3 ^ odds k x * (2 ^ k * b) := by
    ring
  rw [this, h2] at h1
  linarith

lemma odds_le (k : ℕ) (x : ℤ) : odds k x ≤ k := by
  induction k generalizing x with
  | zero => simp [odds]
  | succ k ih =>
    have := ih (T x)
    simp only [odds]; split_ifs <;> omega

/-- Lower bound for the carry: `3^m - 2^m ≤ c_w`. -/
theorem cc_lower (k : ℕ) (x : ℤ) : (3 : ℤ) ^ odds k x - 2 ^ odds k x ≤ cc k x := by
  induction k generalizing x with
  | zero => simp [odds, cc]
  | succ k ih =>
    have h := ih (T x)
    have h3 : (2 : ℤ) ^ odds k (T x) ≤ 3 ^ odds k (T x) :=
      pow_le_pow_left₀ (by norm_num) (by norm_num) _
    by_cases hx : x % 2 = 0
    · simp only [odds, cc, hx, ite_true, zero_add, add_zero]; linarith
    · simp only [odds, cc, hx, ite_false]
      rw [add_comm 1 (odds k (T x)), pow_succ, pow_succ]; linarith

theorem cc_nonneg (k : ℕ) (x : ℤ) : 0 ≤ cc k x := by
  have h := cc_lower k x
  have h3 : (2 : ℤ) ^ odds k x ≤ 3 ^ odds k x := pow_le_pow_left₀ (by norm_num) (by norm_num) _
  linarith

/-- Upper bound for the carry: `2^m c_w ≤ 2^k (3^m - 2^m)`, i.e. `c_w/3^m < 2^(k-m)`. -/
theorem cc_upper (k : ℕ) (x : ℤ) :
    2 ^ odds k x * cc k x ≤ 2 ^ k * ((3 : ℤ) ^ odds k x - 2 ^ odds k x) := by
  induction k generalizing x with
  | zero => simp [odds, cc]
  | succ k ih =>
    have h := ih (T x)
    have hle := odds_le k (T x)
    set m := odds k (T x)
    have hk : (2 : ℤ) ^ k = 2 ^ m * 2 ^ (k - m) := by rw [← pow_add]; congr 1; omega
    have hpos : (0 : ℤ) < 2 ^ m := by positivity
    have hge : (1 : ℤ) ≤ 2 ^ (k - m) := one_le_pow₀ (by norm_num)
    by_cases hx : x % 2 = 0
    · simp only [odds, cc, hx, ite_true, zero_add, add_zero]
      rw [pow_succ]; nlinarith
    · simp only [odds, cc, hx, ite_false]
      rw [add_comm 1 m, pow_succ, pow_succ, pow_succ]
      have h3 : (0 : ℤ) ≤ 3 ^ m := by positivity
      -- 2^(m+1) (2c + 3^m) ≤ 2^(k+1) (3^(m+1) - 2^(m+1))
      rw [hk] at h ⊢
      have hc : cc k (T x) ≤ 2 ^ (k - m) * (3 ^ m - 2 ^ m) := by
        have := h; rw [mul_assoc] at this
        exact le_of_mul_le_mul_left this hpos
      have : 2 * cc k (T x) + 3 ^ m ≤ 2 ^ (k - m) * (3 * 3 ^ m - 2 ^ m * 2) := by
        nlinarith
      calc 2 ^ m * 2 * (2 * cc k (T x) + 3 ^ m)
          = 2 ^ m * 2 * (2 * cc k (T x) + 3 ^ m) := rfl
        _ ≤ 2 ^ m * 2 * (2 ^ (k - m) * (3 * 3 ^ m - 2 ^ m * 2)) := by
          apply mul_le_mul_of_nonneg_left this; positivity
        _ = 2 ^ m * 2 ^ (k - m) * 2 * (3 ^ m * 3 - 2 ^ m * 2) := by ring

lemma T_neg {x : ℤ} (h : x < 0) : T x < 0 := by
  by_cases hx : x % 2 = 0
  · have := T_even hx; omega
  · have := T_odd hx; omega

lemma iterate_neg {x : ℤ} (h : x < 0) (k : ℕ) : T^[k] x < 0 := by
  induction k with
  | zero => simpa using h
  | succ k ih => rw [Function.iterate_succ_apply']; exact T_neg ih

/-- The ternary ceiling: once the orbit has eaten the bits of `x` (`2x < 2^k`) and made at least
one odd step, `T^k x` lies in `[0, 3^m)`. -/
theorem ceiling {k : ℕ} {x : ℤ} (hx : 0 ≤ x) (hk : 2 * x < 2 ^ k) (hm : 1 ≤ odds k x) :
    0 ≤ T^[k] x ∧ T^[k] x < 3 ^ odds k x := by
  have ha := affine k x
  have hu := cc_upper k x
  have hl := cc_nonneg k x
  set m := odds k x
  have hP : (2 : ℤ) ≤ 2 ^ m := by
    calc (2 : ℤ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ m := pow_le_pow_right₀ (by norm_num) hm
  have hPQ : (2 : ℤ) ^ m ≤ 3 ^ m := pow_le_pow_left₀ (by norm_num) (by norm_num) _
  have hK : (0 : ℤ) < 2 ^ k := by positivity
  set P := (2 : ℤ) ^ m
  set Q := (3 : ℤ) ^ m
  set K := (2 : ℤ) ^ k
  set y := T^[k] x
  refine ⟨?_, ?_⟩
  · by_contra hneg
    push_neg at hneg
    have : K * y < 0 := mul_neg_of_pos_of_neg hK hneg
    nlinarith
  · by_contra hge
    push_neg at hge
    -- P K y ≤ Q P x + K (Q - P),  2x + 1 ≤ K,  y ≥ Q  ⇒  contradiction
    have h1 : P * (K * y) = Q * P * x + P * cc k x := by rw [ha]; ring
    have h2 : P * (K * Q) ≤ P * (K * y) := by
      apply mul_le_mul_of_nonneg_left _ (by linarith)
      exact mul_le_mul_of_nonneg_left hge hK.le
    have h3 : 2 * x + 1 ≤ K := by omega
    nlinarith [mul_le_mul_of_nonneg_left h3 (by nlinarith : (0 : ℤ) ≤ Q * P)]

/-- The negative side: `-2^k < x < 0` ⇒ `-3^m < T^k x < 0`. -/
theorem ceiling_neg {k : ℕ} {x : ℤ} (hx : x < 0) (hk : -2 ^ k < x) :
    -3 ^ odds k x < T^[k] x ∧ T^[k] x < 0 := by
  refine ⟨?_, iterate_neg hx k⟩
  have ha := affine k x
  have hl := cc_nonneg k x
  have hK : (0 : ℤ) < 2 ^ k := by positivity
  have hQ : (0 : ℤ) < 3 ^ odds k x := by positivity
  by_contra hc
  push_neg at hc
  have : (2 : ℤ) ^ k * T^[k] x ≤ 2 ^ k * (-3 ^ odds k x) := mul_le_mul_of_nonneg_left hc hK.le
  nlinarith

lemma coprime_pows (k m : ℕ) : IsCoprime ((2 : ℤ) ^ k) ((3 : ℤ) ^ m) := by
  apply IsCoprime.pow
  exact ⟨-1, 1, by norm_num⟩

lemma eq_of_residue {k m : ℕ} {y z c : ℤ} (hy : 2 ^ k * y ≡ c [ZMOD 3 ^ m])
    (hz : 2 ^ k * z ≡ c [ZMOD 3 ^ m]) (h : |y - z| < 3 ^ m) : y = z := by
  have hd : (3 : ℤ) ^ m ∣ 2 ^ k * (y - z) := by
    have := (hy.trans hz.symm)
    rw [Int.modEq_iff_dvd] at this
    have e : 2 ^ k * z - 2 ^ k * y = -(2 ^ k * (y - z)) := by ring
    rw [e, dvd_neg] at this; exact this
  have hd' : (3 : ℤ) ^ m ∣ y - z := (coprime_pows k m).symm.dvd_of_dvd_mul_left hd
  have := Int.eq_zero_of_abs_lt_dvd hd' h
  linarith

/-- The register (positive side): once `2x < 2^k` and `m ≥ 1`, `T^k x` is the unique `y ∈ [0, 3^m)`
with `2^k y ≡ c_w (mod 3^m)`. Its parity is the next bit: the orbit is an autonomous machine. -/
theorem register {k : ℕ} {x : ℤ} (hx : 0 ≤ x) (hk : 2 * x < 2 ^ k) (hm : 1 ≤ odds k x)
    (y : ℤ) (hy0 : 0 ≤ y) (hy1 : y < 3 ^ odds k x)
    (hy : 2 ^ k * y ≡ cc k x [ZMOD 3 ^ odds k x]) : y = T^[k] x := by
  obtain ⟨h0, h1⟩ := ceiling hx hk hm
  have hT : 2 ^ k * T^[k] x ≡ cc k x [ZMOD 3 ^ odds k x] := by
    rw [affine]; exact (Int.modEq_iff_dvd.mpr ⟨-x, by ring⟩)
  apply eq_of_residue hy hT
  rw [abs_lt]; constructor <;> linarith

/-- The register (negative side): for `-2^k < x < 0`, `T^k x + 3^m` is that same least residue:
negatives run the register with the output bit flipped (`3^m` is odd). -/
theorem register_neg {k : ℕ} {x : ℤ} (hx : x < 0) (hk : -2 ^ k < x)
    (y : ℤ) (hy0 : 0 ≤ y) (hy1 : y < 3 ^ odds k x)
    (hy : 2 ^ k * y ≡ cc k x [ZMOD 3 ^ odds k x]) : y = T^[k] x + 3 ^ odds k x := by
  obtain ⟨h0, h1⟩ := ceiling_neg hx hk
  have hT : 2 ^ k * (T^[k] x + 3 ^ odds k x) ≡ cc k x [ZMOD 3 ^ odds k x] := by
    have e : 2 ^ k * (T^[k] x + 3 ^ odds k x) = 3 ^ odds k x * (x + 2 ^ k) + cc k x := by
      rw [mul_add, affine]; ring
    rw [e]; exact (Int.modEq_iff_dvd.mpr ⟨-(x + 2 ^ k), by ring⟩)
  apply eq_of_residue hy hT
  rw [abs_lt]; constructor <;> linarith

/-! ## The forward `κ = 1` law: Doob's maximal inequality on parity words

A word `w : List Bool` (true = odd step) multiplies the ledger `ℓ = 3^m / 2^k` by `3/2` or `1/2`
per letter: `E[ℓ_{k+1} | ℓ_k] = ℓ_k`. Starting from `λ`, the number of words of length `K` whose
ledger ever reaches `t` is at most `2^K λ / t`. (By `pipe`, the words of length `K` are exactly
the parity words of `N ∈ [0, 2^K)`, one each; the transfer to integers is Terras' bijection.) -/

/-- `hits λ t w` : the ledger started at `λ` reaches `t` at some prefix of `w` (including the empty one). -/
def hits (lam t : ℝ) : List Bool → Prop
  | [] => t ≤ lam
  | b :: w => t ≤ lam ∨ hits (lam * (if b then 3 / 2 else 1 / 2)) t w

noncomputable instance hitsDec (lam t : ℝ) (w : List Bool) : Decidable (hits lam t w) :=
  Classical.propDecidable _

/-- All words of length `K`. -/
def words : ℕ → List (List Bool)
  | 0 => [[]]
  | K + 1 => (words K).map (List.cons false) ++ (words K).map (List.cons true)

lemma words_length (K : ℕ) : (words K).length = 2 ^ K := by
  induction K with
  | zero => rfl
  | succ K ih => simp [words, ih, pow_succ]; ring

/-- Doob's maximal inequality for the Collatz ledger, exact and finite:
`t · #{w ∈ {0,1}^K : the ledger from λ reaches t} ≤ 2^K · λ`. -/
theorem doob_words (K : ℕ) (lam t : ℝ) (hlam : 0 ≤ lam) (ht : 0 < t) :
    t * ((words K).filter (fun w => decide (hits lam t w))).length ≤ 2 ^ K * lam := by
  induction K generalizing lam with
  | zero =>
    simp only [words, pow_zero, one_mul]
    by_cases h : t ≤ lam
    · simp [List.filter, hits, h]
    · simp [List.filter, hits, h, hlam]
  | succ K ih =>
    by_cases h : t ≤ lam
    · have : ∀ w ∈ words (K + 1), hits lam t w := by
        intro w hw
        cases w with
        | nil => simp [words] at hw
        | cons b w => exact Or.inl h
      rw [List.filter_eq_self.mpr (by simpa using this), words_length]
      push_cast
      calc t * 2 ^ (K + 1) ≤ lam * 2 ^ (K + 1) := by
            apply mul_le_mul_of_nonneg_right h; positivity
        _ = 2 ^ (K + 1) * lam := by ring
    · have h0 := ih (lam * (1 / 2)) (by positivity)
      have h1 := ih (lam * (3 / 2)) (by positivity)
      simp only [words, List.filter_append, List.length_append, List.filter_map,
        List.length_map]
      have e0 : (fun w => decide (hits lam t w)) ∘ List.cons false
          = fun w => decide (hits (lam * (1 / 2)) t w) := by
        funext w; simp [hits, h]
      have e1 : (fun w => decide (hits lam t w)) ∘ List.cons true
          = fun w => decide (hits (lam * (3 / 2)) t w) := by
        funext w; simp [hits, h]
      rw [e0, e1]
      push_cast
      calc t * (((words K).filter fun w => decide (hits (lam * (1 / 2)) t w)).length
              + ((words K).filter fun w => decide (hits (lam * (3 / 2)) t w)).length : ℝ)
          = t * ((words K).filter fun w => decide (hits (lam * (1 / 2)) t w)).length
            + t * ((words K).filter fun w => decide (hits (lam * (3 / 2)) t w)).length := by ring
        _ ≤ 2 ^ K * (lam * (1 / 2)) + 2 ^ K * (lam * (3 / 2)) := add_le_add h0 h1
        _ = 2 ^ (K + 1) * lam := by ring

end Ouroboros.Collatz.Pipe
