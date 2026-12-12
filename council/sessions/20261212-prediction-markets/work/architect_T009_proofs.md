# ARCHITECT T009: the proofs (paper form, with the Lean file that carries each one)

Conventions. A contract costs `c` ALL-IN (ask + slippage + fee, per contract) and pays 1 if it wins; `f` is its true win probability
given the trader's information. All statements below are exact; "Lean" means the file compiles with `tools/leancheck.py`
(Lean 4.36 + Mathlib), no `sorry`, axioms `propext, Classical.choice, Quot.sound` only. Statement-reading by the Skeptic is still due.

---------------------------------------------------------------------------------------------------------------------------------

## 1. Kelly growth = KL, the no-trade band, calibration is not profit   [Lean: `PredictionMarkets/Kelly.lean`]

Let `0<f<1`, `0<c<1`. Staking a fraction `x` of wealth multiplies wealth by `w1 = 1 + x(1-c)/c` on a win and `w0 = 1 - x` on a loss.
`g(x) = f ln w1 + (1-f) ln w0`, `KL(f||c) = f ln(f/c) + (1-f) ln((1-f)/(1-c))`.

**Theorem K1 (Kelly growth is at most KL, equality at the Kelly stake).** For every `x` with `w1>0, w0>0`: `g(x) <= KL(f||c)`,
with equality at `x* = (f-c)/(1-c)`.

*Proof.* Put `u1 = c w1 / f`, `u0 = (1-c) w0 / (1-f)`. Since `ln u <= u - 1`,
`KL - g = -[ f ln u1 + (1-f) ln u0 ] >= -[ f(u1-1) + (1-f)(u0-1) ] = -[ c w1 + (1-c) w0 - 1 ] = 0`,
because `c w1 + (1-c) w0 = c + x(1-c) + (1-c)(1-x) = 1`. At `x*`: `w1 = f/c`, `w0 = (1-f)/(1-c)`, so `u1 = u0 = 1` and `g(x*) = KL`. QED
(`growth_le_klBern`, `growth_kelly`, `kelly_optimal`.)

**Theorem K2 (no-trade band).** If `f <= c` then `g(x) <= 0` for every `x in [0,1)`.
*Proof.* `ln w1 <= w1-1 = x(1-c)/c`, `ln w0 <= -x`; hence `g <= f x(1-c)/c - (1-f)x = x(f-c)/c <= 0`. QED
For the NO side the same statement holds with `(1-f, n)` (n = all-in NO cost). So if the YES all-in ask is `a >= f` and the NO all-in
cost is `n >= 1-f` (i.e. the all-in bid `b = 1-n <= f`), NO stake on either side has positive growth: `no_trade_band`.

**Theorem K3 (Gibbs, strict).** `KL(f||c) > 0` iff `f != c` (strict `ln u < u-1` for `u != 1`). (`klBern_pos`)

**Theorem K4 (chi-square bound).** `KL(f||c) <= (f-c)^2 / (c(1-c))`.
*Proof.* `ln u <= u-1` termwise: `f(f/c - 1) + (1-f)((1-f)/(1-c) - 1) = (f-c)(f(1-c) - c(1-f))/(c(1-c)) = (f-c)^2/(c(1-c))`. QED
(The sharp local constant is 1/2; the Pinsker lower bound `KL >= 2(f-c)^2` is NOT in the Lean file.)

**Corollary K5 (calibration is not profit: both counterexamples).** Let `p` be the mid, `s >= 0` the all-in half-spread (spread + fee),
`f != p`, `|f-p| <= s`, `p-s>0`, `p+s<1`. Then (i) the corrected forecast has strictly positive expected log-score gain over the price,
`KL(f||p) > 0` (K3), yet (ii) `g_YES(x) <= 0` and `g_NO(x) <= 0` for all `x in [0,1)` (K2): the attainable growth is exactly 0.
(`calibration_not_profit`.) The first-order statement the council keeps using: profit per contract is `f - c` (first order in the miscalibration),
log-gain is `~ (f-c)^2/(2c(1-c))` (second order), so a table of per-dollar longshot returns can look spectacular while the score gain is nil.

**Remark K6 (time value).** With cash rate `r` and lead `T`, YES beats cash iff `f > c e^{rT}` and NO beats cash iff `1-f > (1-c)e^{rT}`:
the "neither side beats cash" interval is `[ (1-(1-c)e^{rT}), c e^{rT} ]` of width `~ rT` (T2 of the INTUITIONIST). Pure algebra; not in Lean.

---------------------------------------------------------------------------------------------------------------------------------

## 2. Hoeffding on clusters, and the effective sample size   [Lean: `PredictionMarkets/ClusterHoeffding.lean`]

Clusters `g in s` (events); `X_g` = net profit of cluster `g` (sum over its markets), `X_g in [a_g, b_g]`, `w_g = b_g - a_g <= n_g`
(each market's net profit lies in an interval of length 1). Hypothesis: the `X_g` are independent. Nothing is assumed inside a cluster.

**Theorem H1.** For `eps >= 0`: `P( sum_g (X_g - E X_g) >= eps ) <= exp( -2 eps^2 / sum_g w_g^2 )`.
*Proof.* Hoeffding's lemma: `X_g - E X_g` is sub-Gaussian with variance proxy `(w_g/2)^2`; independent sub-Gaussians add proxies; Chernoff. QED
(Lean: Mathlib's `hasSubgaussianMGF_of_mem_Icc` + `measure_sum_ge_le_of_iIndepFun`; `cluster_hoeffding`.)

**Theorem H2 (valid test of "no net edge").** If `sum_g E X_g <= 0` then `P( sum_g X_g >= t ) <= exp(-2 t^2 / sum w_g^2)`; reject at level `alpha`
when `sum_g X_g >= sqrt( (sum w_g^2) ln(1/alpha) / 2 )`. Valid at every sample size, for any dependence inside clusters. (`cluster_test_valid`.)

**Proposition H3 (effective sample size).** `N_eff^H := (sum w_g)^2 / sum w_g^2 <= #clusters` (Cauchy-Schwarz; equality iff all `w_g` equal), and
H2 reads: the test behaves like an i.i.d. sample of `N_eff^H` unit-range observations. (`neff_le_card`.)
**What this does NOT give** (honest): (a) it uses the range, not the variance, so for a longshot rule (variance `~p`) it is wasteful by a factor
`~ 1/(4 p(1-p))` in variance; the empirical-Bernstein / betting e-value is the sharp version (not in Lean); (b) independence of clusters is assumed:
clusters ending on the same day share shocks (discovery data: the end-day-clustered SE of the mid-band NO rule is 1.6x the event-clustered SE),
so the cluster must be the END-DAY (or end-week) block, and the effective count in the sealed window (about 45-60 end-days) is tiny;
(c) the profit-concentration ESS `(sum|X_g|)^2/sum X_g^2` is a descriptive report, not a bound.

**Open (hoped):** an Azuma/Freedman version over end-day blocks ordered in time (Mathlib has Azuma-Hoeffding for conditionally sub-Gaussian
increments, `measure_sum_ge_le_of_hasCondSubgaussianMGF`, but not the conditional Hoeffding lemma needed to feed it with bounded increments);
Ville's maximal inequality for the e-process of HERETIC/SCHOLAR is not in Mathlib (only Doob's maximal inequality for nonnegative submartingales).

---------------------------------------------------------------------------------------------------------------------------------

## 3. Winner's curse   [Lean: `PredictionMarkets/WinnersCurse.lean`]

**Theorem W1.** Let `K` rules have errors `eps_k = muhat_k - mu_k`, each sub-Gaussian with proxy `c` (e.g. `c = sigma^2 / n_eff`); NO independence assumed. Then
`E[ max_k eps_k ] <= sqrt( 2 c ln K )`, hence `E[ max_k muhat_k ] <= max_k mu_k + sqrt( 2 c ln K )`.
*Proof.* For `t>0`, Jensen then the union bound on the exponential: `exp(t E max) <= E exp(t max) <= sum_k E exp(t eps_k) <= K exp(c t^2/2)`;
so `E max <= ln K / t + c t / 2` for all `t>0`; minimise at `t = sqrt(2 ln K / c)` (edge cases `K=1` or `c=0` by letting `t -> 0` or `infty`). QED
(`winners_curse`, `winners_curse_estimates`, `le_sqrt_of_forall`.)
Numbers: per-dollar sd of a mid-price NO rule is `~0.5`, `n_eff = 400`, `K = 100`: `0.5 sqrt(2 ln 100 / 400) = 0.076`: a discovery maximum of 7.6 c per dollar
is what pure noise produces. For NESTED families (one threshold swept) the price is `~ sqrt(2 ln ln n)` (ARCHITECT T002 simulation 1.53 vs 2.74); NOT proven, not in Lean.

---------------------------------------------------------------------------------------------------------------------------------

## 4. Neg-risk Dutch book with fees: the exact condition   [Lean: `PredictionMarkets/DutchBook.lean`]

Event with legs `i in s`, `m = |s|`, exactly one winner. YES bids `y_i`, NO asks `n_i = 1 - y_i`, fee schedule `phi` (Kalshi/Polymarket: `phi(p) = r p (1-p)`, `r >= 0`).

**Theorem D1 (riskless).** Buying the NO of every leg pays exactly `m-1` whichever leg wins, so its profit `(m-1) - sum_i (n_i + phi(n_i))` is deterministic. (`noBasket_realised`)

**Theorem D2 (exact condition).** With `S = sum_i y_i`: profit `> 0  iff  S - 1 > sum_i phi(1 - y_i)`. For `phi(p) = r p (1-p)`: profit `= (S-1) - r (S - sum y_i^2)`.
(`noBasket_pos_iff`, `noBasket_profit_quad`.) Mirror for the YES basket with asks `a_i`: profit `= (1 - A) - r(A - sum a_i^2)`, `A = sum a_i`. (`yesBasket_*`)

**Theorem D3 (sandwich).** If `0 <= y_i <= y_max`: `(1-r) S - 1  <=  profit  <=  S (1 - r(1 - y_max)) - 1`. So: the basket is profitable whatever the legs if `S > 1/(1-r)`,
and unprofitable whatever the legs unless `S (1 - r(1-y_max)) > 1`; when all legs are small (`y_max -> 0`) the two coincide and **the exact break-even overround is `S - 1 = r/(1-r)`
(7.5% at r = 0.07; 4.2% at r = 0.04)**. (`noBasket_sufficient`, `noBasket_necessary`; YES version `yesBasket_necessary`.)
*Proof.* `0 <= sum y_i^2 <= y_max S`. QED

**Theorem D4 (rounding and cash).** A fee schedule that rounds UP (Kalshi) is `>=` the unrounded one on every leg, so it only lowers the profit (`fee_round_up`): the unrounded
condition of D2 is necessary. Beating cash at opportunity cost `g = e^{r tau} - 1` means payoff `> (1+g) * cost` (`beats_cash_iff`).

**Data caveat (new, from reading the README).** The discovery sample is a RANDOM SAMPLE of markets, so a neg-risk event is usually only partly present: `sum y_i` over the sampled legs is not the
overround, and the Dutch-book condition D2 cannot be tested on this sample at all (and there is no bid/ask). D2/D3 are theorems about what WOULD be needed; the data can only say whether complete
events exist in the sample.

---------------------------------------------------------------------------------------------------------------------------------

## 5. Two exact lemmas about the data pipeline (paper proofs; Lean not done)

**Lemma A (anticipating clocks; HERETIC H1, CRAFTSMAN B4).** Let `P_t = E[Y | F_t]`. (i) For a stopping time `sigma <= n` and `A in F_sigma`, `E[(Y - P_sigma) 1_A] = 0` (optional sampling): calibration
holds at every *adapted* sampling rule. (ii) For a non-stopping time it fails, exactly and by a lot. Explicit: at `t=0` the price is `h`; at `t=1` the event occurs (prob `h`, `Y=1`, market closes) or not
(then `Y=0`, price `0`, the market closes at the deadline `t=2`). "Price one period before the realised close" is `h` on every YES market and `0` on every NO market: it is perfectly separating,
`P(Y=1 | price = h) = 1` against price `h`. Hence `p_dN`, `p_fX`, `life_days`, `early_close` are look-ahead columns and only `p_sN`, `p_aN`, `life_sched_days` may drive a rule; **provided** `end_sched` is truly fixed before trading
(median `end_sched - t_end` in discovery is -0.34 days, 59% within 1.5 days, 12% of markets trade beyond `end_sched` by >1.5 days, 20% close earlier; whether the platform edits `endDate` after the fact cannot be seen in the table).

**Lemma F (the sampling frame is part of the information set; ARCHITECT, new).** Let `S` be the frame indicator (resolved binary, lifetime >= 3 days, lifetime volume >= $20k, >= 3 observations, listing ends 2026-04) and `p` the price at the signal time. Bayes:
`P(Y=1 | p, S=1) = p * P(S=1 | Y=1, p) / P(S=1 | p)`. So `P(Y=1|p,S=1) = p` for all `p` iff `S` is independent of `Y` given `p`. Lifetime volume is a function of the future (a surprise raises volume: Koroleva's "volume trap"), so the frame
tilts the odds by `ln[ P(S|Y=1,p) / P(S|Y=0,p) ]`. **Consequence:** the sealed holdout is drawn from the SAME frame, so a pattern that is a frame artefact will REPLICATE in the holdout and still not be tradable.
Replication in the sealed set proves nothing against Lemma F; only an ex-ante frame (all markets listed, regardless of later volume) would. Gate G8 below.
