import Mathlib

/-!
# Kelly growth = KL, the no-trade band, and "calibration is not profit"
(session 20261212-prediction-markets, ARCHITECT T009)

A binary contract costs `c ∈ (0,1)` (ALL-IN: ask plus fee plus slippage, per contract) and pays `1` with
true probability `f ∈ (0,1)`.  Staking the fraction `x` of wealth multiplies wealth by
`1 + x (1-c)/c` on a win and by `1 - x` on a loss.  `growth f c x` is the expected log-wealth increment.

Main results (all fully proven below, no `sorry`):
* `growth_le_klBern`      : `growth f c x ≤ KL(f‖c)` for every admissible stake x;
* `growth_kelly`          : equality at the Kelly stake `x* = (f-c)/(1-c)`;
* `growth_nonpos_of_le`   : if `f ≤ c` no non-negative stake has positive growth (no-trade band);
* `no_trade_band`         : if the YES all-in ask is `a ≥ f` and the NO all-in cost is `1-b ≥ 1-f` then no
                            stake on either side has positive growth, whatever `KL(f‖mid)` is;
* `klBern_pos`            : `KL(f‖p) > 0` when `f ≠ p`;
* `klBern_le_chi2`        : `KL(f‖c) ≤ (f-c)²/(c(1-c))`;
* `calibration_not_profit`: a mispriced mid whose error is smaller than the half-spread has positive
                            log-score gain for the corrected forecast and zero attainable growth.
-/

open Real

namespace Ouroboros.PredictionMarkets

/-- Bernoulli KL divergence `KL(Ber f ‖ Ber c)` in nats. -/
noncomputable def klBern (f c : ℝ) : ℝ := f * log (f / c) + (1 - f) * log ((1 - f) / (1 - c))

/-- Expected log-wealth growth per bet: stake fraction `x`, all-in cost `c`, true win probability `f`. -/
noncomputable def growth (f c x : ℝ) : ℝ := f * log (1 + x * (1 - c) / c) + (1 - f) * log (1 - x)

/-- The Kelly stake. -/
noncomputable def kellyStake (f c : ℝ) : ℝ := (f - c) / (1 - c)

section
variable {f c x : ℝ}

/-- **Kelly growth is at most the KL divergence**, for every admissible stake. -/
theorem growth_le_klBern (hf0 : 0 < f) (hf1 : f < 1) (hc0 : 0 < c) (hc1 : c < 1)
    (hw1 : 0 < 1 + x * (1 - c) / c) (hw0 : 0 < 1 - x) : growth f c x ≤ klBern f c := by
  have h1c : 0 < 1 - c := by linarith
  have h1f : 0 < 1 - f := by linarith
  set w1 := 1 + x * (1 - c) / c with hw1def
  set w0 := 1 - x with hw0def
  -- log (c w1 / f) ≤ c w1 / f - 1 and log ((1-c) w0 / (1-f)) ≤ (1-c) w0/(1-f) - 1
  have e1 : log (c * w1 / f) ≤ c * w1 / f - 1 := Real.log_le_sub_one_of_pos (by positivity)
  have e2 : log ((1 - c) * w0 / (1 - f)) ≤ (1 - c) * w0 / (1 - f) - 1 :=
    Real.log_le_sub_one_of_pos (by positivity)
  have l1 : log (c * w1 / f) = log c + log w1 - log f := by
    rw [Real.log_div (by positivity) hf0.ne', Real.log_mul hc0.ne' hw1.ne']
  have l2 : log ((1 - c) * w0 / (1 - f)) = log (1 - c) + log w0 - log (1 - f) := by
    rw [Real.log_div (by positivity) h1f.ne', Real.log_mul h1c.ne' hw0.ne']
  have k1 : log (f / c) = log f - log c := Real.log_div hf0.ne' hc0.ne'
  have k2 : log ((1 - f) / (1 - c)) = log (1 - f) - log (1 - c) := Real.log_div h1f.ne' h1c.ne'
  have key : f * (c * w1 / f - 1) + (1 - f) * ((1 - c) * w0 / (1 - f) - 1) = 0 := by
    have : c * w1 + (1 - c) * w0 = 1 := by
      simp only [hw1def, hw0def]; field_simp; ring
    field_simp
    nlinarith [this]
  have s1 := mul_le_mul_of_nonneg_left e1 hf0.le
  have s2 := mul_le_mul_of_nonneg_left e2 h1f.le
  unfold growth klBern
  rw [k1, k2]
  rw [l1] at s1
  rw [l2] at s2
  nlinarith [s1, s2, key]

/-- Equality at the Kelly stake: the growth rate of the optimal bet is exactly `KL(f‖c)`. -/
theorem growth_kelly (hf0 : 0 < f) (hf1 : f < 1) (hc0 : 0 < c) (hc1 : c < 1) :
    growth f c (kellyStake f c) = klBern f c := by
  have h1c : 0 < 1 - c := by linarith
  have e1 : 1 + kellyStake f c * (1 - c) / c = f / c := by
    unfold kellyStake; field_simp; ring
  have e0 : 1 - kellyStake f c = (1 - f) / (1 - c) := by
    unfold kellyStake; field_simp; ring
  unfold growth klBern
  rw [e1, e0]

/-- **Kelly = KL, packaged**: the Kelly stake is admissible and attains the upper bound. -/
theorem kelly_optimal (hf0 : 0 < f) (hf1 : f < 1) (hc0 : 0 < c) (hc1 : c < 1) :
    (0 < 1 + kellyStake f c * (1 - c) / c ∧ 0 < 1 - kellyStake f c) ∧
    growth f c (kellyStake f c) = klBern f c ∧
    ∀ y, 0 < 1 + y * (1 - c) / c → 0 < 1 - y → growth f c y ≤ growth f c (kellyStake f c) := by
  have h1c : 0 < 1 - c := by linarith
  have e1 : 1 + kellyStake f c * (1 - c) / c = f / c := by
    unfold kellyStake; field_simp; ring
  have e0 : 1 - kellyStake f c = (1 - f) / (1 - c) := by
    unfold kellyStake; field_simp; ring
  refine ⟨⟨by rw [e1]; positivity, by rw [e0]; have : 0 < 1 - f := by linarith
                                      positivity⟩, growth_kelly hf0 hf1 hc0 hc1, ?_⟩
  intro y hy1 hy0
  rw [growth_kelly hf0 hf1 hc0 hc1]
  exact growth_le_klBern hf0 hf1 hc0 hc1 hy1 hy0

/-- **No-trade band, one side**: if the true win probability does not exceed the all-in cost, no
non-negative stake has positive growth. -/
theorem growth_nonpos_of_le (hf0 : 0 < f) (hf1 : f < 1) (hc0 : 0 < c) (hc1 : c < 1)
    (hfc : f ≤ c) (hx0 : 0 ≤ x) (hx1 : x < 1) : growth f c x ≤ 0 := by
  have h1c : 0 < 1 - c := by linarith
  have h1f : 0 < 1 - f := by linarith
  have hw1 : 0 < 1 + x * (1 - c) / c := by positivity
  have hw0 : 0 < 1 - x := by linarith
  have e1 : log (1 + x * (1 - c) / c) ≤ x * (1 - c) / c := by
    have := Real.log_le_sub_one_of_pos hw1; linarith
  have e0 : log (1 - x) ≤ -x := by
    have := Real.log_le_sub_one_of_pos hw0; linarith
  have s1 := mul_le_mul_of_nonneg_left e1 hf0.le
  have s0 := mul_le_mul_of_nonneg_left e0 h1f.le
  unfold growth
  have : f * (x * (1 - c) / c) + (1 - f) * (-x) = x * (f - c) / c := by field_simp; ring
  have h3 : x * (f - c) / c ≤ 0 :=
    div_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonneg_of_nonpos hx0 (by linarith)) hc0.le
  linarith

/-- **The no-trade band.** The YES side costs `a` all-in; the NO side costs `n` all-in (so selling YES at the
bid `b` with fee `φ` is `n = 1 - b + φ`).  If the truth lies in `[1 - n, a]` then NEITHER side has a
positive-growth stake.  -/
theorem no_trade_band {a n : ℝ} (hf0 : 0 < f) (hf1 : f < 1) (ha0 : 0 < a) (ha1 : a < 1)
    (hn0 : 0 < n) (hn1 : n < 1) (hfa : f ≤ a) (hfn : 1 - n ≤ f) {x : ℝ} (hx0 : 0 ≤ x) (hx1 : x < 1) :
    growth f a x ≤ 0 ∧ growth (1 - f) n x ≤ 0 :=
  ⟨growth_nonpos_of_le hf0 hf1 ha0 ha1 hfa hx0 hx1,
   growth_nonpos_of_le (by linarith) (by linarith) hn0 hn1 (by linarith) hx0 hx1⟩

/-- Gibbs: `KL(f‖p) > 0` unless `f = p`. -/
theorem klBern_pos (hf0 : 0 < f) (hf1 : f < 1) (hp0 : 0 < c) (hp1 : c < 1) (hne : f ≠ c) :
    0 < klBern f c := by
  have h1c : 0 < 1 - c := by linarith
  have h1f : 0 < 1 - f := by linarith
  have u1 : c / f ≠ 1 := by
    intro h; apply hne; field_simp at h; linarith
  have u2 : (1 - c) / (1 - f) ≠ 1 := by
    intro h; apply hne; field_simp at h; linarith
  have e1 : log (c / f) < c / f - 1 := Real.log_lt_sub_one_of_pos (by positivity) u1
  have e2 : log ((1 - c) / (1 - f)) ≤ (1 - c) / (1 - f) - 1 :=
    Real.log_le_sub_one_of_pos (by positivity)
  have l1 : log (c / f) = log c - log f := Real.log_div hp0.ne' hf0.ne'
  have l2 : log ((1 - c) / (1 - f)) = log (1 - c) - log (1 - f) := Real.log_div h1c.ne' h1f.ne'
  have s1 := mul_lt_mul_of_pos_left e1 hf0
  have s2 := mul_le_mul_of_nonneg_left e2 h1f.le
  have key : f * (c / f - 1) + (1 - f) * ((1 - c) / (1 - f) - 1) = 0 := by field_simp; ring
  unfold klBern
  rw [Real.log_div hf0.ne' hp0.ne', Real.log_div h1f.ne' h1c.ne']
  rw [l1] at s1; rw [l2] at s2
  nlinarith [s1, s2, key]

/-- **Chi-square bound**: `KL(f‖c) ≤ (f-c)² / (c (1-c))`. -/
theorem klBern_le_chi2 (hf0 : 0 < f) (hf1 : f < 1) (hc0 : 0 < c) (hc1 : c < 1) :
    klBern f c ≤ (f - c) ^ 2 / (c * (1 - c)) := by
  have h1c : 0 < 1 - c := by linarith
  have h1f : 0 < 1 - f := by linarith
  have e1 : log (f / c) ≤ f / c - 1 := Real.log_le_sub_one_of_pos (by positivity)
  have e2 : log ((1 - f) / (1 - c)) ≤ (1 - f) / (1 - c) - 1 :=
    Real.log_le_sub_one_of_pos (by positivity)
  have s1 := mul_le_mul_of_nonneg_left e1 hf0.le
  have s2 := mul_le_mul_of_nonneg_left e2 h1f.le
  have key : f * (f / c - 1) + (1 - f) * ((1 - f) / (1 - c) - 1) = (f - c) ^ 2 / (c * (1 - c)) := by
    field_simp; ring
  unfold klBern; linarith

/-- **Calibration is not profit.**  A price `p` whose true frequency is `f ≠ p`, with `|f - p| ≤ s` where `s`
is the all-in half-spread: the recalibrated forecast has strictly positive expected log-score gain over the
price (`KL(f‖p) > 0`), yet neither side has a positive-growth stake, so the attainable growth is `0`. -/
theorem calibration_not_profit {p s : ℝ} (hf0 : 0 < f) (hf1 : f < 1) (hp0 : 0 < p) (hp1 : p < 1)
    (hne : f ≠ p) (hs : |f - p| ≤ s) (hsp : p + s < 1) (hsp' : 0 < p - s) {x : ℝ} (hx0 : 0 ≤ x) (hx1 : x < 1) :
    0 < klBern f p ∧ growth f (p + s) x ≤ 0 ∧ growth (1 - f) (1 - (p - s)) x ≤ 0 := by
  have hs' := abs_le.mp hs
  have hs0 : 0 ≤ s := le_trans (abs_nonneg _) hs
  refine ⟨klBern_pos hf0 hf1 hp0 hp1 hne, ?_⟩
  have := no_trade_band (f := f) (a := p + s) (n := 1 - (p - s)) hf0 hf1 (by linarith) hsp
    (by linarith) (by linarith) (by linarith) (by linarith) hx0 hx1
  exact this

end

end Ouroboros.PredictionMarkets
