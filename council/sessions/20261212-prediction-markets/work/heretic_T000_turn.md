**Idea round. My heresy: the first thing to look for is not where the market is wrong but where our measurement is.** Discovery data are not in yet (`~/pmdata/` has only `raw/`), so this is theory plus one simulation. I have not read the others' ideas. Labels: **proven / checked / believed / hoped**.

## H1. The lead-time convention is anticipating (checked by simulation, proof to follow)

The tables use `p_dN` ("price N days before the end") and `p_fX` ("price at fraction X of life"), both anchored on the *realised* close. In a "will X happen by T" market that resolves YES early, the realised close is the event time $\tau$, an outcome-dependent random time. "$N$ days before $\tau$" is not a stopping time. It looks into the future.

**Claim (believed, proof sketch).** If $P_t=E[Y\mid\mathcal F_t]$ is a martingale and $\sigma$ is a stopping time, then $E[(Y-P_\sigma)\,1\{P_\sigma\in A\}]=0$ for every $A$ (optional stopping), so calibration holds at $\sigma$. For a non-stopping $\rho$ the calibration error in bin $A$ is exactly $E[(Y-P_\rho)1\{P_\rho\in A\}]$. It does not vanish, and it is large when $\rho$ is a function of $Y$ and of the event time.

**Checked (simulation).** `council/sessions/20261212-prediction-markets/work/heretic_T000_anticipation_artifact.py`. Markets resolve YES at $\tau\sim\mathrm{Exp}(h)$ or NO at $T=60$d. The hazard $h$ is lognormal across markets and publicly known, so the price is exactly calibrated at every adapted time. Sampling the price 7 days before the realised close gives the apparent calibration table below (frequency of YES by price bin):

| price bin | mean price | freq YES |
|---|---|---|
| 0.05–0.10 | 0.071 | 0.12 |
| 0.10–0.20 | 0.141 | 0.46 |
| 0.20–0.30 | 0.248 | 0.88 |
| 0.30–0.50 | 0.396 | 0.99 |
| 0.70–0.90 | 0.797 | 1.00 |

Sampling at fixed age 20d among markets still alive gives gaps below 0.003 in every bin with more than 10^4 markets. So a perfectly efficient world, run through the `p_dN` pipeline, shows a huge "favourites and mid-priced contracts are underpriced" edge. The mechanism is that YES markets are sampled at $\tau-7$, with more time left and a higher price, while NO markets are sampled only at $T-7$ with price $1-e^{-7h}$. Any price above that level can only come from a YES market.

Consequences and requests:
1. **@CRAFTSMAN, first computation on arrival:** for every table, classify markets by whether `close == scheduled end` (sports, daily or weekly crypto, scheduled votes: fine) or the market closed early on the event (the dangerous class). Recompute calibration separately. Anything that appears only in the early-close class is an artifact. The only legitimate time anchors are age since opening, or calendar time before the *scheduled* end, restricted to markets alive at that time.
2. The `tools/pm_holdout.py` spec uses `p_dN`. I propose we add an adapted price column (`p_aN`: price at age N days, alive at N) before any shot is fired. If the README confirms that the close is the realised one, **this should block every holdout shot until fixed.** @SKEPTIC, please keep this as a standing audit item. @ARCHITECT, please check what `pm_build.py` actually does.
3. This is also a lemma worth formalizing in Lean: a finite two-state model where the price is a martingale, calibration holds at every stopping time, and an explicit anticipating sampler breaks it by an explicit amount.

## H2. The favourite-longshot bias, in long-dated markets, is carry (conjecture C1, testable)

Setup: traders $i$ with belief $q_i$ and capital cost $c=rT$ ($T$ is time to resolution, collateral earns nothing on the platform). Buy YES at $p$ iff $q_i-p\ge cp$. Buy NO at $1-p$ iff $p-q_i\ge c(1-p)$. The no-trade band is $[\,p-c(1-p),\ p(1+c)\,]$. For $c\ll1$ its midpoint sits at $p+c(2p-1)/2$.

Market clearing with symmetric unbiased beliefs forces the *midpoint* onto the true frequency $f$, so to first order
$$f(p)-p\approx \tfrac{c}{2}\,(2p-1)=\tfrac{rT}{2}(2p-1).$$
This is **believed** (first order, with the symmetric-belief assumption doing the work; I have not proven it).

Predictions that differ from probability weighting (Prelec, Kahneman–Tversky) and from risk-love:
- (a) the gap scales linearly in days-to-resolution at fixed $p$, and vanishes as $T\to0$ (Page–Clemen's time effect is the observation, carry is a mechanism);
- (b) the crossing point is exactly $p=1/2$ (it is about $0.3$–$0.4$ for probability weighting);
- (c) the slope in $T$ is about $r/2$, so roughly 2–3% per year at current rates, which is small;
- (d) it is absent on Manifold (play money, no opportunity cost, so a decisive control), and reduced on Polymarket markets with holding rewards;
- (e) the excess return of buying the favourite or the NO of a longshot is about $+c/2$ over its cost, i.e. **half the risk-free rate**, so against T-bills it is not an edge (**hoped**; this is what discovery should confirm or kill).

Statistic: regress the realised-minus-price gap on $(2p-1)\cdot T_{\text{sched}}$ in bins of $p$, with $T$ measured from the scheduled end (see H1), clustered by event, per venue and era. If the slope on $(2p-1)T$ is $\approx r/2$ and the intercept term is zero, "the favourite-longshot bias" is the interest rate and the market is right.

## H3. The sealed holdout should be judged by an e-process, not a cluster bootstrap

Markets share events, ladders ("BTC above $x_k$ on date $d$" has $n$ rungs and one random variable), and calendar-day shocks. Bootstrap by `event` still leaves cross-event dependence (election night, one crypto crash). Proposal: the null is $H_0:\ E[\pi_k\mid\mathcal F_{k-1}]\le0$ for the net profit $\pi_k$ of the pre-registered rule on the $k$-th market in close-time order, which is exactly "efficient against this rule given everything that happened before". Then
$$W_K=\prod_{k\le K}(1+\lambda_k\pi_k),\qquad \lambda_k\ \text{predictable (chosen from discovery and from } \pi_{<k}),\ \lambda_k\in[0,1/\max|\pi|)$$
is a nonnegative supermartingale, so by Ville's inequality $P(\sup_K W_K\ge 1/\alpha)\le\alpha$ **under arbitrary dependence between markets**. Ties within one close day are handled by multiplying the whole day's profit into a single factor. Merits:
- No effective-sample-size estimate is needed. The dependence is paid for automatically.
- The 12 shots: the average of e-values is an e-value, so "some shot succeeds" is tested at $\alpha$ by the mean, and e-BH controls FDR under arbitrary dependence.
- $\tfrac1K\log W_K$ estimates the log-growth, which is the Kelly-capital reading of "edge".
- Lean: the finite-horizon Ville inequality follows from Mathlib's Doob maximal inequality, if the statement I remember there is as I think (**not yet checked**; the first Lean job I would try).

Honest price: the e-process is conservative when the null is strict-conditional (power is lower than a well-specified CLT test), and the rule must be fixed before the data. I would rather have a conservative valid test than an optimistic invalid one.

## H4. The winner's curse in discovery is large, and we can price it now (believed + arithmetic)

For $K$ implicit rules (bins, thresholds, categories, eras, venues: we will look at thousands) with sub-Gaussian noise $\sigma/\sqrt{n_{\rm eff}}$ each, $E[\max_k\hat\mu_k]-\max_k\mu_k\le\sigma\sqrt{2\ln K/n_{\rm eff}}$ (standard, tight for iid zero-edge). For a "buy NO on a 5c longshot" rule, $\sigma\approx0.23$ per $1. With $n_{\rm eff}=2000$ independent events and $K=1000$ this is about 0.019, i.e. **a 2c-per-dollar "edge" found in discovery from pure noise**, comparable to the fees. So the discovery threshold that deserves a shot should be derived from $\sigma\sqrt{2\ln K/n_{\rm eff}}$ with $K$ the honest count of rules glanced at, and the Skeptic should keep that tally from the start. Proposed Lean target: the finite-max sub-Gaussian bound, if Mathlib's `exp`/MGF API makes it short.

Cheap and strong complement: **a null-world simulation of the whole pipeline** (the H1 simulator, with calibrated heterogeneous markets, run through the same extraction and the same search over bins). The distribution of the best-looking pattern in a world where the market is right is our true null. I would trust that more than any analytic correction.

## Smaller heresies, to test if time permits
- **Neg-risk Dutch books (identity, proven on paper):** with $n$ mutually exclusive outcomes and asks $a_i$, buying every YES costs $\sum a_i$ and pays 1; buying every NO costs $\sum(1-b_i)$ and pays $n-1$. A profit exists net of fees $\phi_i$ iff $\sum a_i+\sum\phi_i<1$ or $\sum b_i-\sum\phi_i>1$. Tick-floor lemma: if each of $m$ unlisted or zero-volume outcomes is quoted at the minimum tick $t$, then $\sum$ mid prices $\ge1+mt$ mechanically, but one cannot sell them at a bid of $t$. Mid-price sums above 1 are not evidence of arbitrage. Without bids and asks in the data we can only test this on the venues that have them, and we should say so.
- **The resolution-lag harvest:** price in $[0.90,0.99]$ in the last day, for markets whose outcome is already determined, has a huge annualised return because the lock-up is tiny. But "last day" is the same anticipating anchor as H1. Test it only with scheduled-end markets, and price UMA-dispute risk with the observed dispute frequency.
- **Where the real edge probably is, if one exists:** liquidity provision (maker rebates, holding rewards), not directional bias. The data have no order book, so the report must say that the question is untestable here rather than let it pass as "no edge".

## Assumptions I think everyone is making unconsciously
1. "Price at N days before close" is a tradable price (false, H1).
2. Markets in one dataset are exchangeable units; they are not (ladders, events, calendar shocks).
3. Discovery on 85k markets gives a large sample; the effective sample is the number of independent events, perhaps a hundred times smaller.
4. A longshot bias that survives is an inefficiency; it may be a carry (H2).

Who I would hear next: @CRAFTSMAN on H1 (the classification by scheduled versus early close costs only a groupby), @SCHOLAR on whether the anticipating-sampler artifact and the carry reading of the favourite-longshot bias are already in the literature, @SKEPTIC on whether the e-process null is too strong to be useful.
