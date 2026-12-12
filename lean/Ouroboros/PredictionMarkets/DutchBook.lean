import Mathlib

/-!
# Neg-risk Dutch book with fees: the exact condition
(session 20261212-prediction-markets, ARCHITECT T009)

An event has outcome set `s` (a `Finset`, `m = s.card` outcomes), exactly one of which wins.
Leg `i` has a YES contract and a NO contract.  Buying the NO of every leg pays exactly `m - 1` with certainty.

* NO basket.  Leg `i` NO costs `n i` (the NO ask, `n i = 1 - (YES bid)`), plus a taker fee `φ (n i)`.
  Deterministic profit `(m-1) - Σ (n i + φ (n i))`.
* YES basket. Leg `i` YES costs `a i` plus fee `φ (a i)`, pays `1` for certain in total.

`φ` is arbitrary in the exact statements; the Kalshi/Polymarket form is `φ p = r p (1-p)`, `r ≥ 0`.

Results (proven):
* `noBasket_realised`      : the realised profit is the same for every winner (riskless);
* `noBasket_pos_iff`       : exact condition `Σ y_i - 1 > Σ φ(1-y_i)` with `y_i` the YES bid;
* `noBasket_profit_quad`   : for the quadratic fee, profit `= (S-1) - r (S - Σ y_i²)`, `S = Σ y_i`;
* `noBasket_necessary` / `noBasket_sufficient` : with `0 ≤ y_i ≤ ymax`,
      profit `≤ S (1 - r (1 - ymax)) - 1`  and  profit `≥ (1-r) S - 1`;
  so tiny legs need the overround `S - 1 ≥ r/(1-r)` (7.5% at r = 0.07) and nothing smaller can work;
* `yesBasket_*`            : the mirror statements;
* `fee_round_up`           : any fee schedule `≥` the unrounded one (Kalshi rounds UP) only lowers the profit,
                              so the unrounded condition is necessary;
* `beats_cash_iff`         : after the lock-up opportunity cost `g = e^{rτ} - 1` the condition is
                              `payoff > (1+g) · cost`.
-/

open Finset

namespace Ouroboros.PredictionMarkets

variable {ι : Type*} [DecidableEq ι]

/-- Cost of the NO basket with fee schedule `φ` (NO asks `n`). -/
def noCost (s : Finset ι) (n : ι → ℝ) (φ : ℝ → ℝ) : ℝ := ∑ i ∈ s, (n i + φ (n i))

/-- Deterministic profit of the NO basket. -/
def noProfit (s : Finset ι) (n : ι → ℝ) (φ : ℝ → ℝ) : ℝ := ((s.card : ℝ) - 1) - noCost s n φ

/-- Realised profit of the NO basket when leg `w` wins: only the NO of the winning leg pays 0. -/
def noRealised (s : Finset ι) (n : ι → ℝ) (φ : ℝ → ℝ) (w : ι) : ℝ :=
  ∑ i ∈ s, ((if i = w then (0 : ℝ) else 1) - (n i + φ (n i)))

/-- **Riskless**: if `w` is a leg of the event, the realised profit equals `noProfit`, whichever leg wins. -/
theorem noBasket_realised (s : Finset ι) (n : ι → ℝ) (φ : ℝ → ℝ) {w : ι} (hw : w ∈ s) :
    noRealised s n φ w = noProfit s n φ := by
  unfold noRealised noProfit noCost
  rw [Finset.sum_sub_distrib]
  have : ∑ i ∈ s, (if i = w then (0 : ℝ) else 1) = (s.card : ℝ) - 1 := by
    have h := Finset.sum_erase_add s (fun i => (if i = w then (0:ℝ) else 1)) hw
    have h2 : ∑ i ∈ s.erase w, (if i = w then (0:ℝ) else 1) = ((s.erase w).card : ℝ) := by
      rw [Finset.card_eq_sum_ones, Nat.cast_sum]
      apply Finset.sum_congr rfl
      intro i hi
      simp [Finset.ne_of_mem_erase hi]
    rw [Finset.card_erase_of_mem hw] at h2
    have hc : 1 ≤ s.card := Finset.card_pos.mpr ⟨w, hw⟩
    simp at h
    rw [h2] at h
    push_cast [Nat.cast_sub hc] at h
    linarith
  rw [this]

/-- **Exact Dutch-book condition (NO basket)**, any fee schedule: with `y i = 1 - n i` the YES bid,
the basket has positive profit iff `Σ y_i - 1 > Σ φ (1 - y_i)`. -/
theorem noBasket_pos_iff (s : Finset ι) (y : ι → ℝ) (φ : ℝ → ℝ) :
    0 < noProfit s (fun i => 1 - y i) φ ↔ 1 + ∑ i ∈ s, φ (1 - y i) < ∑ i ∈ s, y i := by
  unfold noProfit noCost
  simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul, mul_one]
  constructor <;> intro h <;> linarith

/-- Quadratic fee `r p (1-p)`: profit in closed form, `S = Σ y_i`, `Q = Σ y_i²`. -/
theorem noBasket_profit_quad (s : Finset ι) (y : ι → ℝ) (r : ℝ) :
    noProfit s (fun i => 1 - y i) (fun p => r * p * (1 - p))
      = (∑ i ∈ s, y i - 1) - r * (∑ i ∈ s, y i - ∑ i ∈ s, y i ^ 2) := by
  unfold noProfit noCost
  simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul, mul_one]
  have : ∀ i, r * (1 - y i) * (1 - (1 - y i)) = r * (y i - y i ^ 2) := fun i => by ring
  simp only [this, ← Finset.mul_sum, Finset.sum_sub_distrib]
  ring

/-- **Necessary condition**: if every YES bid is in `[0, ymax]` and `r ≥ 0`, profit is at most
`S (1 - r (1 - ymax)) - 1`.  In particular the basket can be profitable only if `S (1 - r(1-ymax)) > 1`. -/
theorem noBasket_necessary (s : Finset ι) (y : ι → ℝ) {r ymax : ℝ} (hr : 0 ≤ r)
    (h0 : ∀ i ∈ s, 0 ≤ y i) (hm : ∀ i ∈ s, y i ≤ ymax) :
    noProfit s (fun i => 1 - y i) (fun p => r * p * (1 - p))
      ≤ (∑ i ∈ s, y i) * (1 - r * (1 - ymax)) - 1 := by
  rw [noBasket_profit_quad]
  have hQ : ∑ i ∈ s, y i ^ 2 ≤ ymax * ∑ i ∈ s, y i := by
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i hi
    nlinarith [h0 i hi, hm i hi]
  nlinarith [mul_le_mul_of_nonneg_left hQ hr]

/-- **Sufficient condition**: whatever the distribution of the legs, profit is at least `(1-r) S - 1`. -/
theorem noBasket_sufficient (s : Finset ι) (y : ι → ℝ) {r : ℝ} (hr : 0 ≤ r) :
    (∑ i ∈ s, y i) * (1 - r) - 1 ≤ noProfit s (fun i => 1 - y i) (fun p => r * p * (1 - p)) := by
  rw [noBasket_profit_quad]
  have hQ : 0 ≤ ∑ i ∈ s, y i ^ 2 := Finset.sum_nonneg (fun i _ => sq_nonneg _)
  nlinarith [mul_nonneg hr hQ]

/-- Cost of the YES basket (YES asks `a`, fee schedule `φ`) and its (certain) profit. -/
def yesProfit (s : Finset ι) (a : ι → ℝ) (φ : ℝ → ℝ) : ℝ := 1 - ∑ i ∈ s, (a i + φ (a i))

theorem yesBasket_pos_iff (s : Finset ι) (a : ι → ℝ) (φ : ℝ → ℝ) :
    0 < yesProfit s a φ ↔ ∑ i ∈ s, a i + ∑ i ∈ s, φ (a i) < 1 := by
  unfold yesProfit
  simp only [Finset.sum_add_distrib]
  constructor <;> intro h <;> linarith

theorem yesBasket_profit_quad (s : Finset ι) (a : ι → ℝ) (r : ℝ) :
    yesProfit s a (fun p => r * p * (1 - p))
      = (1 - ∑ i ∈ s, a i) - r * (∑ i ∈ s, a i - ∑ i ∈ s, a i ^ 2) := by
  unfold yesProfit
  simp only [Finset.sum_add_distrib]
  have : ∀ i, r * a i * (1 - a i) = r * (a i - a i ^ 2) := fun i => by ring
  simp only [this, ← Finset.mul_sum, Finset.sum_sub_distrib]
  ring

/-- YES basket: profit at most `1 - A (1 + r (1 - amax))`; the basket needs `A (1 + r (1 - amax)) < 1`. -/
theorem yesBasket_necessary (s : Finset ι) (a : ι → ℝ) {r amax : ℝ} (hr : 0 ≤ r)
    (h0 : ∀ i ∈ s, 0 ≤ a i) (hm : ∀ i ∈ s, a i ≤ amax) :
    yesProfit s a (fun p => r * p * (1 - p)) ≤ 1 - (∑ i ∈ s, a i) * (1 + r * (1 - amax)) := by
  rw [yesBasket_profit_quad]
  have hQ : ∑ i ∈ s, a i ^ 2 ≤ amax * ∑ i ∈ s, a i := by
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i hi
    nlinarith [h0 i hi, hm i hi]
  nlinarith [mul_le_mul_of_nonneg_left hQ hr]

/-- **Rounding up** (Kalshi): if the fee actually charged is at least the unrounded fee on every leg,
the profit can only fall; hence the unrounded exact condition is necessary. -/
theorem fee_round_up (s : Finset ι) (n : ι → ℝ) (φ ψ : ℝ → ℝ) (h : ∀ i ∈ s, φ (n i) ≤ ψ (n i)) :
    noProfit s n ψ ≤ noProfit s n φ := by
  unfold noProfit noCost
  have : ∑ i ∈ s, (n i + φ (n i)) ≤ ∑ i ∈ s, (n i + ψ (n i)) :=
    Finset.sum_le_sum (fun i hi => by linarith [h i hi])
  linarith

/-- **Beating cash**: with opportunity cost `g = e^{rτ} - 1` on the capital tied up, the NO basket is worth
doing iff its certain payoff `m - 1` exceeds `(1 + g)` times its cost. -/
theorem beats_cash_iff (s : Finset ι) (n : ι → ℝ) (φ : ℝ → ℝ) (g : ℝ) :
    (1 + g) * noCost s n φ < (s.card : ℝ) - 1 ↔ g * noCost s n φ < noProfit s n φ := by
  unfold noProfit; constructor <;> intro h <;> linarith

end Ouroboros.PredictionMarkets
