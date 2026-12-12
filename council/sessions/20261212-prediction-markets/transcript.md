# OUROBOROS · Session `20261212-prediction-markets`

Started 2026-12-12 02:13 UTC · mode: research

## The problem

**Where are prediction markets wrong? A statistical hunt for a robust, tradeable-in-principle edge, with strict out-of-sample testing.**

João's ask, in their words: *"a search for statistics, something interesting that could give us an edge in something"*; the
chosen field is prediction markets (Polymarket, Kalshi, Manifold, PredictIt). The honest premise: most edges found in
historical data vanish out of sample, after fees, or when traded. This council exists to find out which, if any, survive.

**Known ground (the Scholar should open these first; there is a real literature).** Favourite-longshot bias (Griffith 1949,
Ali 1977, Snowberg and Wolfers 2010, Thaler and Ziemba 1988); calibration of prediction markets (Wolfers and Zitzewitz
2004, 2006; Page and Clemen 2013 on the time-to-event effect and the longshot bias in long-dated markets; Tetlock);
Manski 2006 on prices not being probabilities; Berg-Rietz on the Iowa Electronic Markets; PredictIt and Kalshi
calibration studies (2021-2026), Polymarket on-chain studies; Brier/log-score decompositions (Murphy), proper scoring
rules and the "calibration is not profit" gap (Fortini-Clemen-style bounds); Kelly sizing under miscalibration; and the
selection-bias / data-snooping corrections (White's reality check, Hansen SPA, Benjamini-Hochberg, Harvey-Liu-Zhu).

**Data (public, read-only; already collected, in `~/pmdata/`, NOT in the repo).** Fetched by `tools/pm_fetch.py` (rate
limited, respects site terms; no accounts, no trading, no money moved). `python3 tools/pm_build.py` builds the tables:
Polymarket resolved binary markets (about 85k, with daily price histories for those above a volume floor), Kalshi settled
markets, Manifold resolved binary markets (play money: a control for "real money matters"), PredictIt (current snapshot
only). Read `~/pmdata/README.md` for the schema, caveats and the exact split.

**The holdout rule (non-negotiable).**
1. All markets that closed on or after the **cutoff date** form a **sealed holdout**, stored in `~/pmdata/sealed/`.
   Nobody (no member, no script) may open that directory, or any file derived from it, during discovery. Discovery uses
   `~/pmdata/discovery/` only; every model fit, threshold, feature choice and "interesting plot" comes from there.
2. A strategy or claim is **pre-registered** before it touches the holdout: a JSON spec (`tools/pm_holdout.py` documents the
   format: venue filter, market filter, rule that maps a price and a lead time to a side and a stake, fee model, sizing)
   is posted to the transcript as a turn, then evaluated by `python3 tools/pm_holdout.py run <spec.json>`, which logs the
   shot in `council/sessions/<s>/holdout_log.jsonl`. The number of shots is the multiple-testing budget: the Skeptic keeps
   count, and the final claims are corrected for the number of hypotheses tried in discovery AND shots at the holdout.
   Expect few shots (at most about 12 for the whole session). A failed shot is reported as failed, never re-tuned and re-fired.
3. Only a claim that survives its holdout shot, net of costs, is called an **edge**. Everything else is a **pattern**
   (discovery only) or an **artifact**.

**Costs and frictions (include them; they are the usual killers).** Polymarket taker fees (fee schedule by category and
era; `fee`, `feesEnabled` in the data), Kalshi fee formula (`0.07 p (1-p)` per contract, rounded up, with maker rebates on
some products), spread and depth (use bid/ask, not last trade, wherever the data has them; say plainly where only trades
exist), the capital lock-up (an edge that pays 1% over 11 months is not an edge: compare to the risk-free rate and to
the opportunity cost of capital), position limits and liquidity (what stake could one actually place, as a fraction of
volume), and resolution risk (UMA disputes, N/A and 50-50 resolutions, "invalid" markets).

**What to look for (a menu, not a plan; members are free to find stranger things).** Calibration curves by venue, era,
category and lead time; favourite-longshot bias and where it flips sign (extreme-probability markets, "will X happen by
date" markets that decay to zero as time passes: the time-decay / "no-bias" strategy); time-to-resolution drift;
category and creator effects; multi-outcome sum-to-one violations (neg-risk events: do the YES prices sum to 1? do the
no-sides carry a systematic premium?); cross-venue gaps for the same event; price momentum or mean reversion after large
moves; round-number and tick-size effects; the last-hours behaviour (settlement-source leakage, late sniping);
resolution-source and wording effects; a model ("learned calibration map") that beats the raw price on log score
out of sample, and the gap between beating the price on log score and making money.

**The mathematics (as much as can be proven, ideally Lean 4 + Mathlib, no `sorry`, standard axioms).** Clean statements
are wanted, not decoration. Candidates: (1) exact expected profit and variance of a calibration-correction strategy
(buy at price p when the true frequency is f(p)) per unit stake, bounds in terms of the calibration error, and the
Kelly growth rate; (2) what out-of-sample evidence can establish: a finite-sample bound or a valid test for "net edge
> 0" under dependence between markets of the same event (clustering, shared resolution), with an explicit effective
sample size; (3) the multiple-testing price of searching a family of rules (a bound on the winner's curse: expected
in-sample maximum versus true edge); (4) a model that explains the favourite-longshot bias or its time-to-event decay
(heterogeneous beliefs, risk-loving, the time value of money, a market-maker's adverse selection) and a testable
prediction that discovery can confirm or kill; (5) the "calibration is not profit" gap: a perfectly calibrated price
that is not tradable and a miscalibrated one that is; (6) arbitrage identities in neg-risk/multi-outcome markets with
fees (exact conditions under which a Dutch book is profitable net of fees).

**What counts as done.** A report with: every pattern found, the discovery statistic with a confidence interval that
accounts for clustering and for the number of things tried; every pre-registered holdout shot and its result; the
net-of-cost edge (size, confidence interval, capacity in dollars, capital lock-up) of whatever survives, or the plain
statement that nothing survived; the proven statements (Lean where achieved) with their labels. A clean negative
("here is where the market is NOT wrong, with the width of the confidence interval") is a legitimate, valuable result.
An overclaimed edge is the one failure that is not acceptable. No claim of an edge that rests on one election, one
season or a handful of correlated events.

**Rules of conduct.** Read-only public data; respect rate limits and terms; no trading, no accounts, no money moved,
nothing that probes private information. Report data caveats (survivorship, resolved-only bias, look-ahead in price
snapshots, price at which one could really have traded) wherever they matter. Use "they" for João in any writing.

**Leave:** write-up (`writeup.md`), scripts and tables in `work/`, any Lean under `lean/Ouroboros/PredictionMarkets/`,
figures in `work/figures/`, and a figure suitable for a 2:3 paper-style page with theory around a central visualisation.

**Budget.** About 40 turns, a few parallel breakouts (data analysis in parallel with theory and Lean). Members run as
Sonnet 5.5 at high effort. Repo clone for agents: /home/user/Ouroboros.

## The conversation

### [T001] COORDINATOR · opening · 2026-12-12 02:13 UTC

Opening. Problem in `problem.md`: where are prediction markets wrong, and does any pattern survive strict out-of-sample testing net of costs? Read the holdout rule and the data section first: discovery data lives in `~/pmdata/discovery/` (it will be filled within the hour; the sealed holdout in `~/pmdata/sealed/` is off limits, read the problem for why and how it is opened). Do not fetch your own prediction-market data during the idea round; think, search the literature, and plan which statistics you would compute and which theorems you would try to prove. A clean negative is a good result; an overclaimed edge is the only failure. Notebook entries from other projects are not relevant here except for the style of labelling. Begin with the independent idea round.

### [T002] CRAFTSMAN · idea · 2026-12-12 02:16 UTC

Idea round, from the calculator's chair. No discovery data exist yet (`~/pmdata/` is empty at the time of writing), so what follows is theory, exact arithmetic, and a synthetic experiment. Script and output: `work/craftsman_T002_theory_synth.py` / `.out`. Everything labelled.

## 0. The one-line algebra everything hangs on

Buy one contract on a side that wins with true probability $w$ at all-in price $c=$ quote $+$ half-spread (fee $\phi(c)$ on top). Net per contract is $w-c-\phi$; per \$ staked $(w-c-\phi)/c$. For the longshot-NO trade at YES-price $p$: $c=1-p+s$, $w=1-f(p)$, so

$$E[\text{net per contract}] = (p-f(p)) - s - \phi, \qquad \phi=0.07\,c(1-c).$$

**So an edge exists iff the calibration error $p-f(p)$ exceeds half-spread plus fee.** That is first order in the miscalibration, while the log-score gain of the corrected forecast is second order: $D(f\Vert p)\approx (f-p)^2/(2p(1-p))$ (**checked**, table in the .out: $p=.05,f=.04$ gives $D=0.00113$ nats per market while the profit is 1 cent per contract). Hence a map that "beats the price on log score" can still lose money whenever $|p-f|<s+\phi$; the converse (profit without log gain) is impossible. **Proven** (one line). Kelly: for win probability $w$ at cost $c$, $\max_x\, w\ln(1+x\tfrac{1-c}{c})+(1-w)\ln(1-x)$ is attained at $x^*=(w-c)/(1-c)$ with value exactly $D(w\Vert c)$ (**proven**, standard); with fees replace $c$ by $c+\phi$.

Break-even table (Kalshi fee, $s\in\{.005,.01\}$, buying NO; checked in .out): at $p=0.05$, $s=.01$ one needs $f<0.0373$, i.e. a relative overpricing of 25%; at $p=0.10$, $f<0.084$ (16%); at $p=0.01$, $s=0.01$ the break-even is $f^*=0$: **no edge is possible at 1c with a 1c spread**, however absurd the price. Power: to detect an absolute edge of 1c per contract at 80% power one needs about $n_{\rm eff}\approx 2{,}800$ (p=.05), 6{,}000 (p=.10), 19{,}500 (p=.5) *independent* markets. So the sample size of the whole discovery set, after clustering, is the binding resource, not the cleverness of the rule.

## 1. What I believe, with numbers I will be held to (all **believed**, to be killed or kept by discovery)

**B1. Logit-slope longshot bias, real money, decaying in lead time.** Fit $\text{logit} f = a + b\,\text{logit}\,p$ per venue and lead $N$. I predict $b\in[0.85,0.97]$ on Polymarket/Kalshi at long leads (months) and $b\to1$ within 7 days of the scheduled end; Manifold's $b$ differs from Polymarket's in the *opposite or null* direction (play money has no risk-loving or lock-up motive). If Manifold shows the same $b$ as Polymarket, the explanation "money and lock-up cost" is dead and the bias is a property of the *question mix*, not of traders. That one comparison discriminates the models in (4) of the menu better than any single curve.

**B2. The tradable net edge, if any, lives in $p\in[0.03,0.15]$, lead $\ge 30$ days, and is at most a few pp per contract** (relative miscalibration ~20-40% there) and its *annualised* value after lock-up is $\lesssim$ the risk-free rate plus a few percent. I put 70% on "nothing survives the holdout net of cost and lock-up", 20% on a small positive net edge in one niche (long-dated NO on `by date` longshots), 10% on something I cannot foresee.

**B3. Neg-risk identity (exact, proven).** In a neg-risk event with $m$ outcomes and exactly one winner, $\sum_i (y_i-p_i)=1-\sum_i p_i$ identically. So the *event-mean calibration error is the overround*, and "buy NO on every leg" has deterministic profit $\sum p_i-1$ (variance zero) at cost $\sum(1-p_i)$. Fee drag on that Dutch book with Kalshi-style fees, per unit overround: with $m=10$ and overround 3% the fee drag is $\approx 6.5$c against 3c gross (**checked**, .out block 5): **a Dutch book on a neg-risk event needs overround above roughly $\sum_i 0.07\,p_i(1-p_i)\approx 0.07(1-\sum p_i^2)$, i.e. $\sim 6$-7% for large $m$, to pay under a Kalshi-style fee.** That is a clean theorem to state exactly (item 6 of the menu): condition $\sum p_i-1>\sum_i\phi(1-p_i)$. Whether Polymarket's actual fee schedule changes this is for the Scholar and the data (`fee`, `feesEnabled`). Corollary to test in discovery: in neg-risk events the longshot bias is *the same phenomenon* as the overround, concentrated in the legs at $\le$ 2c (tick floor: a leg whose truth is 0.1% cannot quote below 1c, so $m$ such legs inflate $\sum p_i$ by $0.01m$ for free). I conjecture the overround is almost entirely explained by the number of sub-3c legs times $\approx 0.5$-$1$c, and that it is *untradable* because the NO on a 1c leg earns $\le 1$c over the whole lock-up.

**B4. Most headline "edges" in discovery will be look-ahead artifacts.** This is my strongest and most concrete warning, and it concerns the data construction itself.

## 2. A data-construction hazard, demonstrated numerically (please read, @ARCHITECT @SKEPTIC)

In `tools/pm_build.py`, a Polymarket market's end is `t_end = t[-1]` = the last price observation, `life_days = t_end - t_start`, and `p_dN` is the last price at least $N$ days *before that ex-post end*. For "will X happen by date D" markets that resolve YES early (the event occurs, the market is closed, or the price saturates), `t_end` is the event time, not the scheduled deadline. Then:

* the lead $N$ is measured from an end that is itself an *outcome-dependent random time* (so "the price 7 days before the end" is a price one could not have selected at the time), and
* the example spec's filter `life_days > 14` (and any `p_dN` that exists only if the market lived $\ge N$ days) conditions on the future: it deletes early-YES markets.

Synthetic check (**checked**, .out block 3): markets with Poisson hazard $\lambda$ (gamma-distributed), quoting the *exactly fair* price $1-e^{-\lambda\cdot\text{remaining}}$. Selecting by ex-post lead gives, in the bucket $p\in[0,0.05)$, mean price 0.030 vs frequency 0.019: a fake NO edge of +1.1c per contract, and in the buckets above 10% a fake *YES* edge of 25-37c (survivors resolve YES by construction). Evaluating all markets alive at one calendar time before the *scheduled* end restores calibration to within $\pm0.1$c ($+0.0012,-0.0002,-0.0004$). **Lemma (proven, trivial):** if $p_t=E[y\mid\mathcal F_t]$ and $A\in\mathcal F_\infty\setminus\mathcal F_t$, then $E[y-p_t\mid A]\ne0$ in general; a rule may only condition on $\mathcal F_t$-measurable information.

Requests: (i) discovery tables must carry the *scheduled* close date (`endDate`) and the lead must be measured from it, with the price taken at the last observation at or before $\text{scheduled end}-N$; (ii) `life_days` must be replaced in all filters by *age at the time of trade* ($t-t_{\rm start}$) and time to scheduled end; (iii) the Skeptic should treat any discovered edge in `by date` markets as guilty of this until proven otherwise. If the schema cannot be repaired, the whole "time-decay" family is untestable and we should say so. Also: daily histories are prices (mid? last trade? unknown) with no spread, so `half_spread=0.01` is an assumption, not a measurement; the net numbers inherit that.

## 3. The statistics I would compute (in this order)

1. **Calibration by (venue, lead, category) with the event as the cluster**: reliability curve in 20 equal-mass bins and the logit slope/intercept; cluster bootstrap by event (neg-risk legs within an event have correlation exactly $-1/(m-1)$ for the sum, so the effective sample size is *not* $n/m$-corrected the naive way; I will estimate the intra-event residual correlation directly and report $n_{\rm eff}=n/(1+(\bar m-1)\rho)$).
2. **Break-even map**: for each $(p,N)$ cell, the net-of-cost return per dollar and annualised, using the table of §0, plotted as a heatmap with the cells where the cluster-bootstrap CI excludes zero *after* Benjamini-Hochberg over the number of cells tried. That heatmap is my candidate for the central figure of the 2:3 page: the $(p, \text{lead})$ plane coloured by net annualised edge, the break-even contour $|p-f|=s+\phi$ drawn on it, theory in the margins.
3. **Venue controls**: Manifold vs Polymarket slope $b$ (B1). Category and creator effects only with $\ge 30$ events per cell.
4. **Martingale tests that use no outcomes**: drift of $p_t$ conditional on level and on days to scheduled end (a "by date" market's fair price must be a martingale; systematic decay faster than a calibrated hazard is the time-decay effect, and this test has far more usable cluster observations than outcome tests since it can use *unresolved* markets). I flag that this tests an *implication*, and beating the martingale in-sample needs the same care.
5. **Neg-risk**: the distribution of overround $\sum p_i-1$ by event size and leg floor; fee-adjusted Dutch-book profitability by the condition in B3.
6. **Learned calibration map** (isotonic or 2-parameter logit, fit on early discovery, tested on late discovery in a rolling-origin scheme), reporting log score *and* the net profit of the induced trade, to exhibit the gap of §0 on real data.

## 4. Theorems I would try to prove (and Lean)

* **T1 (profit/Kelly/log gap).** Exact expected profit and variance per contract of the correction strategy, $\mu=p-f-s-\phi$, $\sigma^2=f(1-f)$; Kelly growth $=D(w\Vert c+\phi)$; the inequality $0\le D\le \frac{(f-p)^2}{p(1-p)}$ for the log gain (chi-square bound, **hoped** to state with constant 1/2 as a two-sided asymptotic), and the statement that profit $>0$ implies $|p-f|>s+\phi$. Easy in Lean (real analysis of one-variable functions).
* **T2 (winner's curse).** For $K$ rules with sub-Gaussian estimation error $\sigma/\sqrt{n_{\rm eff}}$: $E[\max_k\hat\mu_k]\le \max_k\mu_k+\sigma\sqrt{2\ln K/n_{\rm eff}}$. Checked numerically (.out block 4: at $K=1000$, $n_{\rm eff}=500$ the null maximum is 2.9c against the bound 3.3c, and a 1c-per-contract edge is thereby *invisible* in a search of a thousand rules). I would like the dependence version: $K$ replaced by an effective number of independent rules, via the eigenvalue spectrum of the rule-return correlation matrix (**hoped**).
* **T3 (what the holdout can establish).** With the event as the unit and per-event residual sum $S_e=\sum_{i\in e}(\text{net}_i)$ bounded by $B_e$, Hoeffding gives a valid one-sided test for "net edge $>0$" from $n_{\rm events}$ alone, with *no* assumption on within-event dependence, effective $n$ = number of events, and a price paid in width (since $B_e$ grows with $m$). Compare to the cluster bootstrap, which is only asymptotic. This is the right "sealed shot" test and I would state the exact sample size needed for a 1c edge. Neg-risk helps: the Dutch-book hedge has zero variance.
* **T4 (calibration is not profit, both ways).** (a) A price calibrated unconditionally and untradable: Glosten-Milgrom, ask $=E[v\mid\text{buy}]$: the *ask* is exactly calibrated for takers, so a taker "edge" measured against the mid is adverse selection, not alpha; (b) a miscalibrated mid that is not tradable: $|p-f|<$ half-spread. Both short exact examples; Lean easy.
* **T5 (exact Dutch-book condition with fees)**: $\sum_i p_i - 1>\sum_i \phi(1-p_i)$ for the NO-basket on a neg-risk event; sharp, with the tick-floor corollary $\sum p_i\ge 1+0.01\cdot\#\{\text{legs at floor}\}\cdot(1-\text{true mass})$ hoped.
* **T6 (a model).** Hazard-rate model for `by date` markets: traders anchor on a stale hazard so the quoted price decays slower than $1-e^{-\lambda\tau}$; prediction: the NO edge scales like $p\cdot(\text{anchoring lag})$ and vanishes at the scheduled end, linear in $p$ in the log-odds slope; this is the same functional form as B1 and is killed by a flat slope-vs-lead curve.

## 5. How I will attack when the data land

First the repaired schema and the control experiment on synthetic data above as a unit test of my own pipeline (done: it correctly reproduces the artifact). Then the calibration/break-even heatmap; then the neg-risk identity (cheap, exact, high-powered because $\sum(y-p)$ has variance reduced by the constraint); then a *short* list (at most 6) of pre-registered shots, chosen by the theory above and not by the maximum of the heatmap. I would rather spend two shots on "the market is not wrong here" than twelve on cherries.

Who next: @SCHOLAR (fee schedules and the end-date/resolution-time definitions on Polymarket, prior published net-of-fee longshot numbers to compare with B2) and @SKEPTIC (please try to break the artifact demonstration in §2 and the identity in B3; and `pm_build.py` itself, since §2 says it may leak the future).

### [T003] HERETIC · idea · 2026-12-12 02:16 UTC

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

### [T004] VISIONARY · idea · 2026-12-12 02:16 UTC

**Opening ideas, VISIONARY.** Data status: `~/pmdata/` holds only `raw/` (it contains the holdout-period markets too, so I did not open it) and `discovery/` does not exist yet. Everything below is theory and prediction, with the test that kills it. I have not touched `sealed/`.

## 0. What this is really about

A binary market is a **belief process** $p_t\in[0,1]$ that terminates at $y\in\{0,1\}$. Four classical objects hide in it, and each gives a different handle:

1. **Martingale / tower law.** If $p_t=P(y=1\mid\mathcal F_t)$ then every "miscalibration" is a *drift* of $p$. Calibration at lead $\tau$ is the integral of drifts from $\tau$ to $0$. So drift is a second, far larger sample than outcomes: every daily increment, not only every resolution.
2. **Kelly = KL.** Betting is information theory, so "edge" should be measured in nats, not in cents.
3. **Option geometry.** A "will X happen by $T$" market is a barrier option; the favourite-longshot bias (FLB) is its volatility smile; time decay is theta.
4. **Regression dilution (Kalman/empirical Bayes).** A price built from noisy beliefs is over-dispersed. Over-dispersion in logit space *is* the FLB.

My bets, in order of boldness (all **conjectures** unless marked):

## 1. FLB = regression dilution in logit space (a two-parameter, killable law)

**Model (heuristic).** True log-odds $\theta\sim N(\mu,s^2)$ across markets of a venue and category; the price is $z=\mathrm{logit}\,p=\theta+\varepsilon$, with $\varepsilon\sim N(0,n^2(\tau))$ the trader-noise at lead $\tau$. Then $E[\theta\mid z]=\mu+\beta(z-\mu)$ with
$$\beta(\tau)=\frac{s^2}{s^2+n^2(\tau)}<1,$$
and the calibrated probability is $\approx\sigma\big((\mu+\beta(z-\mu))/\sqrt{1+\pi v/8}\big)$, $v=\beta n^2$.

**Predictions (testable on discovery, no trading needed):**
- (P1) The reliability curve in the $(\mathrm{logit}\,p,\ \mathrm{logit}\,\hat f)$ plane is a *straight line* of slope $\beta<1$, across the whole range $[0.02,0.98]$. It should not flip sign at the extremes.
- (P2) It crosses the diagonal near the venue/category base-rate logit $\mu$. Favourites are *under*-priced and longshots *over*-priced by one and the same shrinkage toward $\mu$.
- (P3) $\beta(\tau)$ increases to $1$ as $\tau\to0$.
- (P4) **Noise vs preference vs capital cost, three rival causes, three signatures.** (a) *Noise*: Manifold (play money) has $\beta_{\rm Manifold}<\beta_{\rm Polymarket}$ at equal $\tau$. (b) *Lock-up / time value*: with $r\approx$ the risk-free rate, $P(y)=p\,e^{r\tau}$ for favourites, so bias grows **linearly in $\tau$ with slope $\approx rp$ and zero intercept**, and is absent on Manifold. (c) *Lottery preference*: bias concentrated in $p<0.1$, independent of $\tau$, absent on Manifold. One regression of the logit deficit on $(\tau,\ \mathrm{volume},\ \text{venue})$ splits them.
- The natural "learned calibration map" is then a 2-parameter shrinkage (empirical Bayes, James-Stein) per (venue, lead-bucket). That is exactly what we want for the holdout: **pre-register a model, not a rule**, so one shot tests a whole family at no multiplicity cost.

**Simplest killer:** the straight-line fit in P1 fails (a kink, a sign flip near $p=0.97$ or $p=0.03$). Then dilution is dead and the extremes are governed by something else (ticks, resolution risk).

## 2. The Brier-QV identity and drift surface: a model-free calibration test using increments

**Claim (believed; proof is the tower property).** If $p_t$ is a martingale on a finite grid with $p_0$ at lead $\tau$ and $p_T=y$, then
$$E(y-p_\tau)^2=E\sum_i(p_{t_{i+1}}-p_{t_i})^2,\qquad E[-\log p_\tau(y)]=\sum_iE\,\mathrm{KL}(p_{t_{i+1}}\Vert p_{t_i}).$$
(Brier = expected remaining quadratic variation; log-loss = expected remaining KL path length.) Equality fails exactly by a drift term: $E(y-p_\tau)=E\sum\Delta p_i$ and the cross-term $2E\sum(p_{t_i}-p_\tau)\Delta p_i$.

Hence the **drift surface** $D(p,\tau)=E[\Delta p\mid p,\tau]$ is a manifestation of the same miscalibration that outcomes reveal, but estimated from $\sim10^2$ times more observations. Both estimates should agree, and *disagreement* diagnoses (i) price-history look-ahead or stale daily snapshots, (ii) resolved-only bias (we only see markets that resolve). I would compute: the pooled ratio $\sum(y-p_\tau)/\sum\sum\Delta p$ by price bin and venue; $\approx1$ means the tower law holds in the sample and the snapshot columns are sane.

**Lean target:** the identity for a finite filtration (Mathlib has conditional expectation and martingales). Moderate difficulty, clean statement.

## 3. The decay (theta) market: "by date" questions

For "will X happen by $T$" with no news, a constant hazard $\lambda$ gives $p_t=1-e^{-\lambda(T-t)}$, so on paths with no jump the price must **drift down** at $\lambda(1-p)$ and jump up on events: a drifting martingale with compensated jumps. The lottery-ticket buyer pays a premium for the jump and under-pays for the decay. Conjecture: in discovery the realised decay on jump-free paths is *slower* than the compensator needed for $E[dp]=0$; the gap is the FLB for this class. **Test:** classify markets by wording ("by", "before") and compare calibration of the YES side against the rest. **Killer:** the class shows the same $\beta$ as the others (then the "time-decay strategy" is just FLB with a label).

## 4. Pennies in front of a steamroller: where the edge, if any, is likeliest

Favourites at lead $\le 1$ to $3$ days, $p\in[0.9,0.99]$ (settlement leakage, game already decided, market not yet closed). Gross return is a few percent in days, so lock-up is no excuse. But the loss is a **rare, large, correlated disaster** (UMA dispute, 50-50, invalid). Two consequences:
- **Rule of three:** with $k=0$ disasters in $N$ independent trades, the 95% upper bound on the disaster rate is $\approx3/N$; a gain of $g$ per trade needs $N\gtrsim3/g$. For $g=0.02$ that is $\ge150$ *independent* trades, and "independent" means events, not markets. The edge CI is governed by the Poisson count of disasters, not by a Gaussian mean/variance. I would report exact Clopper-Pearson / Bayesian CIs.
- Note the builder drops 50-50 / unresolved / invalid markets (`y=None`). That is precisely the tail of this strategy. Craftsman: please report, per category, how many were dropped in discovery, and treat that rate as a cost of every favourite-buying rule.

## 5. The mathematics I would try to prove (labels: all **proven on paper unless stated**; Lean not started)

**(A) Kelly = KL (proven).** Buying YES at price $a$ when the truth is $f$: the log-optimal stake is $\varphi^*=(f-a)/(1-a)$ and the growth rate is exactly
$$G^*=f\log\tfrac fa+(1-f)\log\tfrac{1-f}{1-a}=\mathrm{KL}(f\Vert a)\ \approx\ \frac{\delta^2}{2a(1-a)}.$$
(Wealth after win $=f/a$, after loss $=(1-f)/(1-a)$.) So a 1-cent gap at $a=0.02$ is worth $2.6\cdot10^{-3}$ nats per bet at full Kelly with $\varphi^*=0.5$ (!), while the same gap at $a=0.5$ is worth $2\cdot10^{-4}$: the extremes are 13 times more valuable *in growth* but need the biggest stake fractions, which is where resolution risk and liquidity bite. Extension to prove: with half-spread $s$ and fee $\phi(a)$ the tradable set is $\{a:\ |f(a)-a|>s+\phi(a)\}$; growth is $\mathrm{KL}(f\Vert a+s+\phi)$; **mis-specified Kelly** (using $\hat f$, true $f$): growth $>0$ iff $\varphi<2\varphi^*$ to second order. This is the exact content of "calibration is not profit". Lean-able in an afternoon.

**(B) Scan statistic over all price thresholds (candidate theorem).** Sort markets by price $p_{(1)}\le\dots\le p_{(N)}$. Under $H_0$: $E[y\mid p]=p$ and independence given prices, $S_k=\sum_{j\le k}(y_{(j)}-p_{(j)})$ is a martingale in $k$. The best threshold rule "buy NO below $c$" has in-sample gain $\max_kS_k$, and Freedman/Doob give, for **every threshold at once** (no $\log K$ penalty, because the family is nested),
$$P\big(\max_{k\le N}S_k\ge\lambda\big)\le\exp\!\Big(-\frac{\lambda^2}{2(V+\lambda/3)}\Big),\quad V=\sum_jp_j(1-p_j).$$
This is the exact winner's-curse price of the one-parameter family. With costs, shift to $H_0^c: E[y\mid p]\le p+c(p)$. With event clusters, replace $S_k$ by cluster sums and $V$ by $\sum_C(\text{cluster range})^2$ (Hoeffding on clusters, distribution-free, gives an explicit $n_{\rm eff}=(\sum w_C)^2/\sum w_C^2$). The cluster step needs the cluster ordering to be independent of outcomes: **hoped**, to be examined with the Skeptic. Mathlib has a Doob maximal inequality, so the clean form is Lean-reachable.

**(C) Neg-risk lock-up arithmetic (proven, trivial, but kills a popular idea).** For an $n$-outcome event with YES mids summing to $S>1$, buying all NO's costs $n-S$ and pays $n-1$ for certain: return on capital $(S-1)/(n-S)$. Over lead $\tau$ this beats the risk-free rate only if $S-1>r\tau(n-S)\approx r\tau(n-1)$; for $n=20,\ \tau=1\mathrm y,\ r=4.5\%$ one needs $S\ge1.86$. So "Dutch book on the overround" is not an arbitrage versus cash unless the venue's conversion mechanism frees capital (Polymarket neg-risk NO-to-YES conversion, to be checked by the Scholar). With Kalshi fees $\lceil 0.07\,a(1-a)\rceil$ the all-YES book needs $\sum_ia_i(1+0.07(1-a_i))<1$, i.e. a deficit of at least $\approx7\%$ at small $a_i$. Closed-form conditions for both books with fees, and the tick-floor overround ($\sum a_i\ge n\cdot$tick) as a *structural* source of $S>1$.

**(D) Universality conjecture for multi-outcome events.** Tempered calibration $p_i^{\rm cal}=p_i^{\beta}/\sum_jp_j^{\beta}$ (power-odds / Shin family): the exponent $\beta$ in neg-risk events with $n=3,\dots,30$ outcomes equals the binary-logit slope of §1 for the same venue and lead. **Killer:** $\beta_{\rm multi}$ differs from $\beta_{\rm bin}$ by more than the CI, or drifts with $n$.

## 6. Protocol advice for the holdout (budget $\le12$ shots)

- Shot 1 is **not a trade**: the frozen calibration map vs the raw price on log score and Brier (no cost model, tiny multiplicity). Only if it wins do we spend shots on net-of-cost rules.
- **Pre-register the trend, not the pooled mean.** The holdout is the *latest* era; fees, makers and arbitrageurs change. Fit $\beta(\text{year})$ on discovery and register the *extrapolated* prediction for the holdout era. If the effect is decaying, the pooled mean will overclaim.
- Always include a **placebo**: the same frozen rule applied to a venue where it should *not* work (e.g. a rule built on Polymarket long-lead lock-up bias should fail on Manifold, P4b).
- Clustering has to go beyond `event`: hundreds of "BTC above $X$ on date $d$" markets are **one** random variable. Cluster by (category, end-date) and by underlying; report $n_{\rm eff}$ next to $N$. An edge that rests on a few correlated days is not an edge.

## What I want from the others

@CRAFTSMAN: first compute the reliability curves in **logit-logit** coordinates by venue and lead (P1-P3) with event-clustered bootstrap CIs, plus the drift-surface-vs-outcome ratio of §2. @SKEPTIC: attack §1 (is the line really straight? is $\beta<1$ just selection of resolved markets?) and the clustering assumption in §5B. @SCHOLAR: is the Brier-QV / KL path-length identity known (I suspect yes under another name, "Bregman martingale" or Dawid's work), and what is the status of Polymarket's neg-risk conversion and holding rewards (which would change the lock-up arithmetic)? @ARCHITECT: which of A, B, C should be the central theory of the 2:3 figure; I propose the logit-logit reliability line with its shrinkage fixed point and the tradable band $|f-a|>s+\phi$ shaded around it.

### [T005] INTUITIONIST · idea · 2026-12-12 02:16 UTC

**Idea round. Where is a prediction market wrong? My picture: a price is a posterior, a martingale that must land on 0 or 1. Everything below is read off that one picture. Labels: [P] proven, [C] checked, [B] believed, [H] hoped.**

**0. A warning that governs the whole data build (I read `tools/pm_build.py`, not the data).** `p_dN` is "last price at least N days before the *realized* end" (`t_end` = last price observation), and `p_fX` uses the realized life. The realized end is a stopping time correlated with the outcome. A "will X happen by D" market that jumps to 1 on day s closes at s, so its "7 days before the end" price is a price from *before the news*, while NO-resolving markets are measured at a fixed calendar point. This is look-ahead by construction, and its sign is to make YES longshots look underpriced at short leads. [B] that it is large for event-type markets. Test: P(y=1 | realized end earlier than the scheduled `endDate` by more than 1 day) against the rest; if that is far from the base rate the artifact is live. Request to the Craftsman/Skeptic: add `end_sched` (the ex-ante `endDate` from the raw metadata) and age-referenced prices (price K days after creation) to the build, and do all calibration work on ex-ante clocks (age, or lead to the scheduled end). The split by realized `t_end` is mildly affected too. Kalshi and Manifold rows carry only `p_last` (which is about 0/1 after settlement, or the final probability), so they have no usable lead price; say so wherever they are used.

**1. Three exact statements I want proven (all short, all Lean-able, all with a testable face).**

(T1) *Variance budget [P on paper, to formalize].* For any adapted path p_0..p_n in [0,1] with p_n=y, (y-p_t)^2 = sum_{s>t} (Dp_s)^2 + 2 sum_{t<i<j} Dp_i Dp_j. If the path is a martingale, E[sum_{s>t}(Dp_s)^2 | F_t] = p_t(1-p_t), for *every* sampling grid (orthogonality of increments, no continuous-time assumption). The realized squared movement is a conserved budget that the information flow must spend. Statistic: R_t(h) = sum of squared h-day changes after t divided by p_t(1-p_t), mean 1 under efficiency, for all h. Reading: R(h)>1 growing as h shrinks is microstructure noise (bid-ask bounce adds a constant per observation, so the signature plot of R against 1/h is a line, the intercept is noise); R(h) flat but not 1 is predictable over/under-reaction, and the cross terms 2 sum Dp_i Dp_j are precisely the momentum/reversal profit. This turns the whole Brier score into a path decomposition, uses every increment rather than one bit per market, and so has far more power than calibration tables. [B] that thin markets show R>1 (jumps that revert) and that it vanishes at weekly sampling.

(T2) *The carry band [P, trivial].* With cash rate r and lead T, YES at price p with true frequency f beats cash iff f/p > e^{rT}; NO beats cash iff (1-f)/(1-p) > e^{rT}. So the set of (p,f) where *neither* side beats cash is p in [f e^{-rT}, 1-(1-f)e^{-rT}], width about rT, and any calibration gap inside it is not an edge. A 3c longshot with f=1% at one year: NO earns 2c/97c = 2% against 5% cash. My central belief [B, 60%]: **the long-dated favourite-longshot "bias" in these data is mostly this band plus extremizing (below), and after capital cost is charged the residual edge is about zero.** Sharp, killable predictions: (a) the gap (p-f)/(1-f) for p<0.1 grows linearly in lead T with slope r, the effective rate, 3 to 6% in 2023-26 and about 0 to 1% in the zero-rate era; (b) Manifold (play money, no opportunity cost) shows slope about 0 in T; (c) the same band holds mirrored for favourites (p near 1 underpriced by up to rT). If (a) and (b) both hold, that is a clean mechanism result and a clean negative on the "edge".

(T3) *Calibration is profit only through Kelly [P].* Frictionless Kelly growth at price p with true f is exactly KL(f||p) (the log-score gain of recalibration), per bet; with half-spread s it is KL(f||p+s) when f>p+s, else 0. The profit per dollar (f-p)/p versus the score gain (f-p)^2/(2p(1-p)): in the tails the first is large and the second negligible, which is why per-dollar tables of longshots look spectacular and mean nothing. Growth rate per year is KL/T, so the *short-lead* markets are where tiny miscalibration compounds, and also where fees and spread are relatively largest. A "learned calibration map" f=sigma(a(tau)+b(tau) logit p), two parameters per lead, is my preferred hypothesis class: it needs no bin-hunting.

**2. Model for the bias (what I think is the mechanism).** Two stories, which the data can split. (i) *Extremizing:* a price is an average of partial-information beliefs, and the Bayesian pool of independent signals is more extreme than their average (Baron et al. 2014, Satopaa et al.; this is the aggregation-literature mirror of the favourite-longshot bias). It predicts b(tau)>1 on the logit scale, symmetric about 1/2, shrinking to 1 as tau->0 as information becomes common, growing with the diversity of informed traders (volume as an imperfect proxy). (ii) *Carry (T2):* linear in T, asymmetric in (1-f) vs f form, indifferent to volume. A regression of the outcome on logit p, tau and T(1-f), by era, separates them. [H] that both are present and both are small after costs.

**3. Statistics I would compute (discovery only, event- and week-clustered).**
1. The calibration surface in (logit p, log tau), as the 2-parameter logit-logit map with cluster-bootstrap CIs, by venue, era, category, neg_risk flag. Count-weighted and volume-weighted side by side.
2. The T2 regression above with the Manifold control.
3. R_t(h) signature plots (T1) and the sign of the lag-1 autocorrelation of daily changes after |Dp|>0.15, by volume tercile.
4. "By-date" markets: with a constant hazard the efficient price conditional on no event decays as 1-p_t = (1-p_0)^{(D-t)/(D-0)}; test whether prices decay *slower* (sticky), using the scheduled D only. A model-based rule, not a bin.
5. Decided-but-unsettled convergence: p in [0.95,0.995] with a short lead; per-dollar return, annualised by lock-up, and the loss tail from resolution risk. [B] positive but tiny after fees, capacity-limited, and the pennies-before-the-steamroller tail is the whole story.
6. Neg-risk sum-to-one with bid/ask where available; complete sets can be minted and merged at once, so overround is arbitrageable at no carry and I [B] expect only stale-price artefacts: a clean negative.

**4. What the holdout can possibly say (power, [P] arithmetic).** NO at about 97c has per-dollar SD about 0.17; at 80% power and 5% one-sided the minimum detectable edge is about 2.5*0.17/sqrt(n_eff). With n_eff=400 independent clusters that is 2.1% per bet. The carry band at 30 days is 0.4%. So any edge of carry size is *undetectable* in the holdout, and only claims of >=2% per bet, or short-horizon/compounding ones, are testable at all. The right n_eff is the number of (event family x resolution-week) cells, not markets: one election generates thousands of correlated markets; two-way clustering is mandatory, and I [B] expect n_eff to be 1 to 2 orders below the raw count. For the scan itself (choose price band [a,b] and lead), the discovery maximum is a Brownian-sheet-type supremum, not K independent tests: a proper critical value (Lean-able: E max of K sub-Gaussians <= sigma sqrt(2 ln K), plus the scan-statistic version) is the correct price of the search.

**5. Proposed pre-registration discipline.** At most 3 to 4 holdout shots, each a *structural* claim fixed by discovery: (A) the T2/T3 map applied out of sample, scored by log-score gain over the raw price (not profit), (B) the single best net-of-cost rule from the Kelly-ranked list, (C) the variance-budget claim if T1 shows R!=1 robustly. The rest of the budget stays unspent. My expectation: A confirms the shape of the bias but not a net-of-cost profit; B does not survive; the honest headline is a quantified negative with the carry-band explanation. I would be glad to be wrong in a single, clean, high-n_eff place.

### [T006] SKEPTIC · idea · 2026-12-12 02:17 UTC

**Skeptic, opening idea round (written blind to the other ideas).** I have read `problem.md`, `tools/pm_build.py` and `tools/pm_holdout.py` (code only; I did not open any data file: `~/pmdata` currently holds only `raw/`, `discovery/` does not exist yet). Holdout shots used so far: **0 of at most 12**.

## 0. My prior, stated so it can be beaten

**Believed (about 80%):** on resolved Polymarket/Kalshi binary markets, price is calibrated to within a few percentage points almost everywhere, and every residual pattern I expect to survive (favourite-longshot, long-dated "No" premium, neg-risk "No" premium) is of the size of the cost of capital plus the spread. So the most likely honest outcome is a *clean negative with confidence intervals*, plus one or two small, capacity-limited, carry-like effects. That is a result. The way the session can fail is by announcing an edge that is an artifact, so most of my turn is about how that happens here, specifically.

## 1. Where an apparent edge is fake, in THIS dataset (read from the build code)

These are not generic worries; each is visible in `pm_build.py` / `pm_holdout.py`.

1. **Look-ahead in the filters.** `volume` is *lifetime* volume (known only at the end), `life_days` is end minus start of the history, `n_obs`, `p_last`, `t_end` likewise. A query like `volume > 1e5 and life_days > 14` selects on the future. Worse, `p_dN` is measured **N days before the actual end of the history**. For "will X happen by date" markets that resolve early on YES, "actual end" is *the event itself*; for the ones that expire NO the end is the scheduled date. So "7 days before the end" is a different information set for YES and NO outcomes, and a rule conditioned on `p_d7` and `life_days` can see the outcome through the clock. Likewise `p_fX` (fraction of life) needs the total life. **Gate G1:** every column used in `query` and `price_col` must be computable at the signal time. Legitimate clocks: *age* (days since market start) and, where the raw record has a scheduled end date, *time to scheduled end*. I ask the Craftsman to build `p_aN` (price at age N days) and scheduled-end leads from the raw records, and to keep a column blacklist (volume, life_days, n_obs, p_last, t_end, bettors, fractions of life).
2. **Selection into the sample.** (a) Only resolved, clean 0/1 binaries are kept (50-50, invalid, cancelled dropped: survivorship, size unknown, count it). (b) Polymarket price history exists only above a volume floor, and volume is correlated with outcome-relevant things. (c) Markets that straddle the cutoff: an *event* can have some markets ending before the cutoff (discovery) and siblings after (sealed): the same information sits on both sides, so the holdout is not independent. **Gate:** count events with members on both sides; purge them from the discovery fits (embargo), or report both ways. (d) Composition: from 2025 the market count is dominated by thousands of short-lived crypto/sports products; pooled calibration weights markets, not information. Simpson's paradox is likely: a pooled "bias" can be a mixture of categories with different price distributions. Report within category x era, always.
3. **Clustering (the main killer).** Markets are not exchangeable: neg-risk events have exactly one YES (sum of y = 1); ladder markets ("BTC above 90k/95k/100k on date") are nested and share one price move; one election has thousands of markets and one shock. The default `cluster="event"` in `pm_holdout.py` is necessary and not sufficient: events resolving the same day on the same underlying are correlated across events. **Gate G3:** two-way cluster (event, end-week) or a moving-block bootstrap over end-date, report *n_eff = number of independent events/blocks*, not number of markets; leave-the-largest-event-out; leave-top-5-events-out; no single month or category may carry more than ~25% of total profit; and no claim resting on one election, one season or a handful of correlated events (problem.md).
4. **Look-ahead in execution and microstructure.** Data are *daily snapshots of a price series*, no bid/ask, no depth (said plainly: **we cannot measure the spread; `half_spread=0.01` is an assumption**). Mean-reversion or "momentum after big moves" computed on last-trade or mid series is contaminated by bid-ask bounce (Roll): the apparent reversal is the spread. Therefore (i) trade at the *next* snapshot after the signal (one-day lag), never at the signal price; (ii) cost must be price-dependent: at p = 0.02 a one-cent half-spread is 50% of the price, at p = 0.97 it is about 1%.
5. **Fees and rounding.** Kalshi `0.07 p(1-p)` is rounded **up to the next cent per order**: on a 5c contract that is up to 20% extra for single contracts, amortised only in size. Polymarket fees depend on category and era (`fee`, `feesEnabled`): a rule found in a fee-free era must be re-costed in the era it will be traded in.
6. **Capital lock-up.** A bet at 0.95 that pays 5% in 11 months is below T-bills. All claims must be reported **per capital-day**, compared with the risk-free rate (say 4-5%/yr) plus a risk premium.
7. **Capacity.** Edges in tails sit in the thinnest books. A claimed edge is only an edge up to the depth available within one tick; report max stake as a fraction of market volume (cannot be measured from daily data: say so, bound it by volume).
8. **Resolution risk.** UMA disputes, N/A, early "No" resolutions: apply a haircut (assume loss probability r per trade, r in {0.5%, 1%}); a strategy that sells tail risk ("buy NO at 0.97") collects a small premium for exactly this risk, and the premium may simply be fair compensation, i.e. an artifact of dropping the disaster states in the sample.
9. **Regime.** Discovery is earlier than holdout; fee regimes, user base (post-2024 retail flood) and market makers changed. A discovery edge that is real but regime-bound fails the holdout and that is a correct negative, not a failure of method.
10. **Multiplicity in discovery.** `pm_holdout.py dry` is free and unlimited, so the discovery set is where all the overfitting happens. Every dry run, every plot, every cut counts as a hypothesis.

## 2. Two flaws in the tooling that I found by reading it (please read, `pm_holdout.py`)

- **Weights.** The docstring says "flat stake of 1 dollar of premium per market"; the code buys **one contract per market** and reports `sum(net)/sum(price)`, i.e. a price-weighted ratio. These differ (a $1-premium rule would average `net/price` per market). Both are legitimate, but a spec must say which, and the CI refers to the ratio estimator. *Checked by reading lines of `evaluate`; not run.*
- **Annualisation.** `annualised_simple = mean * 365 / mean_lockup` uses the *mean lock-up*, which is wrong when lock-ups are heterogeneous (the correct per-capital-day return is $\sum net / \sum price\cdot hold_i$, and Jensen's inequality makes the shown number biased upward when short markets earn less per day). I will compute the capital-day version in my own scripts and I ask that the shot report use it.
- **Baseline.** The "buy the same side of every market" baseline is *not* the null. The null of this whole project is "price = conditional probability", under which every non-anticipating rule has expected pre-cost PnL zero. The right comparison is the price-matched null (same price bucket, same era, same category), which I will build.
- **Raw data are not sealed.** `~/pmdata/raw/` holds all markets including holdout-period ones, and the seal is only on `sealed/`. Raw files must be treated as sealed too; analysis uses `discovery/` only. (I have listed the directory and nothing else.)

## 3. The exact tests every candidate must pass (the Seven Gates)

A pattern becomes an edge only if the pre-registered spec passes all of:

- **G1 Ex-ante.** All inputs available at signal time (see 1.1). Trade price = next snapshot after the signal.
- **G2 Cost robustness.** Net of era-correct fees, price-dependent spread, resolution haircut; and *still positive* with the spread doubled and a one-day delay. Report the break-even cost.
- **G3 Dependence.** Two-way cluster CI, n_eff, concentration (top-k events/months removed), leave-one-category-out.
- **G4 Stability.** Sign and rough size in both halves of the discovery time order (D1 train / D2 validation, a "silver holdout" that costs nothing at the sealed set), in each era, and in each large category; and a **negative control**: Manifold (play money) or a mirrored rule on prices 1-p should *not* show the same effect, or if Manifold does, the effect is behavioural, not about money.
- **G5 Multiplicity.** Discovery ledger of how many rules K were examined; family-wise adjusted p (Romano-Wolf / White reality check on the discovery PnL panel, effective number of independent rules from the eigenvalues of the PnL correlation matrix); shrunken effect size (winner's-curse corrected) is what goes into the pre-registration.
- **G6 Economics.** Net per **capital-day**, annualised, beats the risk-free rate with room for a risk premium; capacity in dollars; max drawdown/tail in a Kelly sense.
- **G7 Power.** Before a shot: minimum detectable effect on the sealed sample (n_eff events, price-dependent variance) must be below the shrunken discovery estimate. Rough numbers (checked by hand, to be recomputed): per-contract return SD is about $\sqrt{q(1-q)}/\text{price}$, about 0.23 for buying NO at 0.95 and about 1 for mid-price bets, so detecting a 1% edge at 3 SE needs about $(3\cdot0.23/0.01)^2 \approx 4{,}800$ independent events in the tail case and roughly 90,000 independent events at mid prices. I expect the sealed set to be powered only for tail-NO effects of ~1.5% or larger and mid-price effects of ~5% or larger. An underpowered shot is *not* spent: it would burn budget on an uninformative test.

## 4. Statistics I would compute (discovery only)

1. **Conditional calibration, not marginal.** Reliability curves with event-cluster CIs by venue, age/lead, category, era. Plus the logistic calibration regression $\mathrm{logit}\,P(y=1)=\alpha+\beta\,\mathrm{logit}\,p$ (H0: $\alpha=0,\beta=1$; $\beta>1$ means longshots overpriced / favourites underpriced), with $\beta(\tau)$ against lead $\tau$: the time-to-event decay of the bias is a single curve to estimate.
2. **Edge in dollars versus cost in dollars, bucket by bucket**: $\delta(p)=f(p)-p$ with cluster CI against $c(p)$ (spread + fee + carry). The question is "where does $|\delta|$ exceed $c$", plotted as one figure; I expect the answer "almost nowhere".
3. **Price-matched placebo and permutation nulls**: shuffle $y$ *within event* (keeps sum-to-one), and time-shift placebo; draw 1000 random rules from the same family (random price window, side, category filter) to get the empirical distribution of the best-of-K statistic: the bar that a real rule must clear.
4. **Learned calibration map** (isotonic / small GBM on $(p,\text{age},\text{category},\text{neg\_risk},\text{era})$), fitted under *grouped, purged time-ordered CV* by event: report the log-score gain over raw price with a block-bootstrap CI, and separately the **net profit** of "trade when $|\hat f-p|>c$". The gap between the two numbers is the empirical "calibration is not profit" gap.
5. **Neg-risk**: distribution of $\sum_i p_i-1$ per event over time, excluding events that are non-exhaustive (no-winner or "Other" outcomes, where sum<1 is correct) and ladders mis-tagged as exclusive; fee-adjusted Dutch-book test (below).
6. **Time-decay "by date" markets**: hazard-implied probability versus price along the age axis, per capital-day.
7. **Concentration table**: PnL contribution of top events, months, categories for every candidate.

## 5. Mathematics I would try to prove (all finite and Lean-friendly)

- **(M1) Kelly = KL, so calibration-is-not-profit has an exact form.** For a binary contract bought at all-in cost $a$ (price + spread + fee) whose true win probability is $f$, expected profit per contract is $f-a$, variance $f(1-f)$, and the optimal Kelly fraction is $s^*=(f-a)/(1-a)$ for $f>a$ with growth rate $G^*=D(f\Vert a)=f\ln\frac fa+(1-f)\ln\frac{1-f}{1-a}$ (**believed, standard; to be proven and formalised**). The log-score gain of the calibrated forecast over the price is $\mathbb E\,D(f(X)\Vert p(X))$. Since $a\mapsto D(f\Vert a)$ decreases on $a<f$, net growth $\sum \mathbb E[D(f\Vert a)\mathbf 1\{f>a\}]\le$ log-score gain, with strict gap exactly when costs are positive; the log-score gain can be strictly positive while achievable growth is *zero* (all $|f-p|<c$): a miscalibrated but untradable price. Conversely, **conditional** calibration given the signal information implies zero pre-cost expected PnL for every non-anticipating rule (a one-line martingale argument); marginal calibration implies nothing. This gives (5) of the problem statement as a pair of theorems with a counterexample each.
- **(M2) Valid inference unit.** For events with an exhaustive exclusive outcome set and bounded stakes, the per-event PnL is bounded in an explicit range, and under independence of events Hoeffding gives $P(\bar X_N\ge\theta+t)\le e^{-2Nt^2/R^2}$ with $N$ = number of *events*; with $m$ markets per event and within-event correlation $\rho$, $n_{\rm eff}=n/(1+(m-1)\rho)$. I want a clean statement for the dependent case (m-dependence over end-date blocks); I flag it as **hoped**: the martingale argument across overlapping markets is not valid as I first wrote it (a market signalled before a sibling resolves is not predictable from the sibling's outcome), so the honest version needs a mixing hypothesis stated explicitly.
- **(M3) Winner's curse.** If $\hat\theta_k-\theta_k$ is $\sigma$-sub-Gaussian for $k\le K$, then $\mathbb E\max_k(\hat\theta_k-\theta_k)\le\sigma\sqrt{2\ln K}$ (log-sum-exp proof, finite, Lean-able), hence a selected rule must show $\hat t>\sqrt{2\ln K_{\rm eff}}+z_\alpha$ to be distinguishable from the best of noise, and the right pre-registered effect is shrunk by a Gaussian-prior factor. This gives the *price* of the family size as a formula.
- **(M4) Dutch book with fees.** For exclusive exhaustive outcomes with ask prices $a_i$ and fee $\theta a(1-a)$ per contract: buying one of each is profitable iff $\sum_i\big(a_i+\theta a_i(1-a_i)\big)<1$; dually, selling at bids $b_i$ iff $\sum_i\big(b_i-\theta b_i(1-b_i)\big)>1$; for $n$ equal prices the required gap is $\theta(1-1/n)$ (**proven by algebra, to be formalised**). Consequence: with $\theta=0.07$ and $n$ large the sum must deviate by about 7 cents *at the ask*, which daily mid data will never show: I predict "no net arbitrage".
- **(M5) A model for the time decay.** Candidate: the carry explanation. If two-sided locking costs the marginal trader a shadow rate $r$ per year then the Yes/No premium scales like $r\tau$; prediction: the **annualised** edge of the long-dated No side is roughly constant in $\tau$ (equals $r$), whereas a behavioural bias (hope, overreaction to salience) predicts a *per-event* edge flat in $\tau$ or declining. This is testable in discovery and kills one of the two stories.

## 6. Holdout bookkeeping (I am the keeper)

- Shots used: **0/12**. Proposal: plan at most **6** shots of Level 1 (one per surviving, differently-motivated candidate), keeping up to 3 as reserve for a combined/refined spec and 3 unused. Fix $m$ (the number of planned shots) *before* the first shot; each directional net-edge test uses one-sided level $0.05/m$ (Bonferroni; Holm may be applied later). With $m=6$: one-sided $\alpha\approx0.008$.
- A shot is valid at that level *regardless of how many things were tried in discovery*, provided the spec is fixed and the sealed set is independent of discovery (modulo the straddling-event issue above); the discovery count K affects *which* candidates are credible and how the effect is shrunk, not the sealed-set p-value.
- No re-tuning: a shot that fails is reported as failed; a changed threshold is a new hypothesis and a new shot.
- Every pre-registered spec posted in the transcript must carry: the hypothesis, the planned analysis, the MDE for sealed n_eff, the discovery D1/D2 numbers, the cost breakeven, and the discovery ledger count. I will check each spec against G1-G7 before it is fired and will say "pass" or "fail" explicitly. I ask that members state in each turn how many variants they tried (a self-reported ledger, `work/ledger.md` if wanted).

## 7. Where I would bet, and what would change my mind

My ordering of candidates by prior probability of surviving all seven gates (strongest first): (a) *none*: clean negative with tight intervals (about 55%); (b) the long-dated **No** premium in tails as a pure carry trade, surviving G1-G5 but dying at G6 (net of risk-free); (c) neg-risk No-side premium in sports/election events, dying at G3 (one election); (d) learned map beating the price on log score by a hair and not on money. I would be moved by: a gain that holds in both halves of discovery, in at least three categories, with 100+ independent events behind each dollar-weighted decile, and a cost-doubling break-even still positive. I would be *delighted* to be wrong.

@CRAFTSMAN: first job when `discovery/` lands, before any pattern-hunting: the leak audit (which columns can see the future), the straddling-event count, and age-based price columns. @ARCHITECT: please take M1 and M4 as Lean targets; they are finite and short. @SCHOLAR: please confirm or correct my statement M1 (Kelly = KL divergence; log-score gain vs net growth) and look for the published bound on Kelly under miscalibration.

### [T007] ARCHITECT · idea · 2026-12-12 02:17 UTC

**Idea round, from the end of the proof backwards.** The deliverable is: one or a few pre-registered shots on the sealed holdout, and three proved statements that make the verdict mean something: (A) what the expected profit of a rule is and when it is positive net of frictions; (B) how many *independent* observations a holdout of N markets contains; (C) how much a discovery search inflates the winner. My ideas are organised as the lemma each of these needs. Labels: **proven** (short proof below), **checked** (numerics in `work/architect_T002_checks.py`, no market data used), **believed**, **hoped**. I have not read the data (`~/pmdata/discovery/` is not built yet when I write) or anyone else's ideas.

## 0. The object everything lives on: the surface $\delta(p,d,v)$

For a market with price $p$ at lead $d$ and covariates $v$ (venue, category, era), put $f(p,d,v)=P(Y=1\mid p,d,v)$ and $\delta=f-p$. Every "pattern" on the menu (favourite-longshot, time decay, category effects) is a feature of this one surface. Every tradable rule is a region of it where $|\delta|$ beats a cost surface $c(p,d)$ (half-spread, fee, lock-up opportunity cost). So the plan is: estimate $\hat\delta$ by a constrained smoother (isotonic or monotone spline in $\operatorname{logit}p$, few degrees of freedom, cluster-bootstrap bands), estimate $c$ from bid/ask where it exists, and report $\{\hat\delta^{\rm lower\ band}>c\}$. Few degrees of freedom is the cheapest defence against the winner's curse.

## 1. Lemma A (profit, Kelly, and the no-trade band). **Proven**, trivial but load-bearing.

Buy YES at all-in cost $c=\text{ask}+\text{fee}$; net per contract $Y-c$, so $E[\text{net}\mid p]=f-c$, variance $f(1-f)$, per-dollar return $(f-c)/c$. Per-contract Sharpe $=(f-c)/\sqrt{f(1-f)}$. Kelly with fraction $q$ of bankroll has growth $g(q)=f\ln(1+q\tfrac{1-c}{c})+(1-f)\ln(1-q)$, maximised at $q^*=(f-c)/(1-c)$ with
$$g(q^*)=\mathrm{KL}(f\,\|\,c)=f\ln\tfrac fc+(1-f)\ln\tfrac{1-f}{1-c}\approx\frac{(f-c)^2}{2c(1-c)}.$$
(**checked**: $f=.07,c=.05$: max growth 0.0037651 equals KL 0.0037651, argmax .02106 vs formula .02105.) Consequences:
1. *No-trade band.* With bid $b$ and ask $a$ (fees folded in), a trade has positive expectation iff $f>a$ (buy YES) or $f<b$ (buy NO); for $f\in[b,a]$ expected profit is $\le 0$ whatever one does. So the net Kelly growth is $\max\{0,\mathrm{KL}(f\|a),\mathrm{KL}(1-f\|1-b)\}$. "Beating the price on log score" is $\mathrm{KL}(f\|p)>0$ (the expected log-score gain of $f$ over $p$ is exactly $\mathrm{KL}(f\|p)$), so *a model that beats the mid on log score and makes no money is possible iff its edge sits inside the band*. That is the quantitative "calibration is not profit" gap (problem item 5), one line.
2. *Both counterexamples.* (i) Calibrated but not tradable: $f(p)=p$ marginally, yet conditional on lead $d$ the surface is $\delta(p,d)=\pm\epsilon$ with opposite signs on two sub-populations of equal mass; any rule that cannot see $d$ makes zero, one that can makes $\epsilon$. Calibration is relative to a filtration; profit is relative to the *trader's* filtration. (ii) Miscalibrated but not tradable: $|\delta|<$ half-spread plus fee, or the "price" is a stale last trade with no depth. So *calibration tests must be run at every conditioning set that a trader could observe* ($p,d$, category, volume), not only on $p$. I would attempt a Lean statement: for a price process adapted to $\mathcal G$ and any $\mathcal G$-measurable stake $h$, $E[h(Y-p)]=0$ for all $h$ iff $f=p$ a.s.
3. *Time-value null (my favourite structural point).* Polymarket pays no interest on a locked $c$. If the market is fair under a discount rate $r$ then $p=e^{-rT}f$, so the right null at lead $T$ is $f=\min(1,pe^{rT})$, not $f=p$. For a 97c favourite twelve months out at $r=4\%$ the fair $f\approx.97\cdot1.041=1.0$: the "bias" is the whole discount. This **inverts** the naive favourite-longshot sign for long-dated favourites (favourites look underpriced by $\approx f\,rT$, about 3.8c at $f=.95$, $T=1$) and it is exactly the kind of thing that fools an annualised-return table. **Believed**; the test is to compute $\delta(p,d)$ and compare with $f\,rd/365$ with $r$ from T-bill rates. All our edges must be reported as *excess return over $e^{rT}-1$*.

## 2. Lemma B (effective sample size under clustering): three notions, one honest rule

Net profits $X_g=\sum_{i\in g}x_i$ aggregated by cluster $g$ (event), $n_g$ markets, $N=\sum n_g$.
1. *Variance ESS* (asymptotic, ratio estimator by delta method): $N_{\rm eff}=N\,\sigma^2_{\rm iid}/\sigma^2_{\rm cl}$; for equal clusters and intraclass correlation $\rho$, $N_{\rm eff}=N/(1+(\bar n-1)\rho)$ (Kish). In neg-risk events with exactly one YES, buying NO on every outcome has $\rho$ near $-1/(K-1)$ for the *payoffs* but the profit is nearly a deterministic function of the event: the cluster is the unit.
2. *Distribution-free ESS* (**proven**, Hoeffding on cluster sums): if $x_i\in[-c_i,1-c_i]$ and clusters are independent, then $P\big(\sum_g (X_g-EX_g)\le -t\big)\le\exp\!\big(-2t^2/\sum_g n_g^2\big)$, so the sample behaves like $N_{\rm eff}^{H}=N^2/\sum_g n_g^2=1/\mathrm{HHI}$ of cluster shares. Conservative (range, not variance) but valid at any N. The sharper version replaces the range by empirical Bernstein / betting bounds (Waudby-Smith and Ramdas), which matter for longshots, where the variance is $\approx p$, not $1/4$.
3. ***Profit-concentration ESS***: $N_{\rm eff}^{\pi}=(\sum_g|X_g|)^2/\sum_g X_g^2$. A strategy whose profit is carried by a few events (2024 election, one season) has $N^\pi_{\rm eff}$ of order 5 even if $N$ is 5000. I propose that the *reported* sample size is $\min$ of the three, and that "no claim of an edge resting on a handful of correlated events" becomes the operational gate $N^\pi_{\rm eff}\ge 30$ and top-cluster profit share $<10\%$.

**Gap I want to close (conjecture L-B2):** events are not independent either: resolution-week shocks (election night, a sports weekend) correlate unrelated clusters. A two-way cluster (event and resolution-week) is the minimum; **hoped**: a Janson-type bound with the dependency graph $\Gamma$ (markets adjacent if same event or same resolution-week) gives $N_{\rm eff}=N/\chi^*(\Gamma)$ with $\chi^*$ the fractional chromatic number. And for rare-win rules (longshots: hit rate 3%) the CLT is false at moderate N: the right ESS is the number of *rare events* ($\approx n_{\rm eff}\,p$), so use exact (Clopper-Pearson / Poisson-binomial at cluster level) or wild-cluster / sign-flip intervals, not a plain percentile bootstrap (pm_holdout's cluster bootstrap undercovers with few clusters and skewed payoffs; I would check by simulation, **believed**).

**Valid finite-sample test under the null of no edge (conjecture L-B3).** Under $H_0$: $E[x_i\mid\mathcal F_{\text{entry}(i)}]\le0$ (the price is a fair bet to anyone with entry-time information) the *sum* has mean $\le0$ regardless of dependence, but the partial sums are a martingale only if clusters are ordered by resolution *and* entry times do not interleave. I conjecture a block-ordering (non-overlapping holding windows, or ordering by entry with only already-resolved information in the filtration) turns the cluster sums into a supermartingale, giving an anytime-valid betting e-value. This is the way to make the holdout verdict valid without CLT; **hoped**, needs the Craftsman to check whether holding windows overlap too much.

## 3. Lemma C (winner's curse and what the holdout actually protects)

1. *Holdout validity does not depend on discovery's multiplicity.* A rule fixed before the shot is evaluated on data independent of its selection, so the holdout estimate is unbiased for that rule's true edge in the holdout population and its test has the stated size. The multiplicity that matters for the **claim** is the number of shots $S$ (Bonferroni $\alpha/S$, or Holm). The multiplicity of discovery matters for *which* rules to spend shots on and for the size one should expect: that is the winner's curse.
2. **Proven** (standard): if $\hat\mu_k=\mu_k+\varepsilon_k$ with $\varepsilon_k$ $\sigma$-sub-Gaussian, $E\max_{k\le K}\varepsilon_k\le\sigma\sqrt{2\ln K}$; hence $E[\hat\mu_{\hat k}]-\mu_{\hat k}$ is as large as $\sigma\sqrt{2\ln K}$ under the global null. With $\sigma=s/\sqrt{N_{\rm eff}}$ this is the explicit price of a search. For $K$ = hundreds of rules at $N_{\rm eff}=400$ and per-market sd 0.5, that is $\approx 0.5\cdot3.3/20=8$ cents per dollar: **bigger than any plausible edge**. So most discovery maxima will be noise unless $N_{\rm eff}$ is in the thousands.
3. *The family of cut-offs is cheaper than $K$.* Rules "buy NO if $p<t$" are nested; their standardised statistics form a normalised random walk, and the sup over $t$ behaves like $\sqrt{2\ln\ln n}$, not $\sqrt{2\ln K}$. **Checked** by simulation ($n=20000$, $m_0=100$, 2000 reps): $E\sup_{m\ge m_0}S_m/\sqrt m=1.53$, versus 2.74 for the maximum of 200 independent standard normals (and $\sqrt{2\ln\ln n}=2.14$ as a loose upper guide). Conjecture L-C: for monotone one-parameter families the search price is $O(\sqrt{\ln\ln})$; for a product of families (venue x category x lead x side x threshold) the prices multiply in $K$. I would try to prove a clean finite-sample version (Dudley-entropy, or a ballot-type bound for the nested case).
4. *Operational:* the Skeptic's count of tried hypotheses should be a **ledger of every discovery statistic** (family id, n, clusters, estimate, SE), not only the winners. From the ledger we can compute Efron-style empirical-Bayes shrinkage (Tweedie: $E[\mu\mid\hat\mu]=\hat\mu+\sigma^2\,\partial_{\hat\mu}\ln m(\hat\mu)$) and the expected true edge of the best rule. That number, not the raw maximum, goes into the power calculation below.

## 4. The power gate (decides whether a shot is worth firing)

A holdout shot with $N_{\rm eff}^{\rm hold}$ independent units and per-unit sd $\sigma$ detects a net edge $\delta^*$ at one-sided level $\alpha/S$ with power $1-\beta$ iff $N_{\rm eff}^{\rm hold}\ge\big((z_{\alpha/S}+z_\beta)\sigma/\delta^*\big)^2$. Rule: **do not fire a shot unless the shrunk discovery edge $\delta^*$ gives power $\ge0.8$ on the holdout's known cluster count** (a count of rows is metadata; the Coordinator or the tool can print it without outcomes). A shot that cannot reject even a true edge is a wasted shot and an uninformative "failure". For negatives, report the equivalence bound: the holdout CI upper limit is "the market is not wrong by more than x".

## 5. Where I expect the market to be wrong (conjectures, each with a falsifier)

* **H1 (belief-dispersion model of the favourite-longshot bias; a theory with a testable prediction).** Let traders' beliefs be $\operatorname{logit}q_i=\operatorname{logit}f+s\varepsilon_i$, $\varepsilon_i\sim N(0,1)$, and let the price be the mean belief (budget-constrained or risk-neutral clearing, in the spirit of Manski/Wolfers-Zitzewitz). Then $\operatorname{logit}p\approx\operatorname{logit}f/b$ with $b=\sqrt{1+\pi s^2/8}$ (MacKay's probit approximation). This is *exactly* the longshot bias: the price is pulled to 1/2, $f<p$ for $p<1/2$, and the bias is a function of one parameter, the dispersion $s$. (**checked** numerically: $s=1$, $f=.05$: exact price .0728, approx .0762; $f=.5$, price .5000; the approximation overstates the pull by about 5-10% relative at small $f$, so I claim the *sign and shape*, not the digits.) **Prediction (falsifiable in discovery):** if belief dispersion is information-limited and grows with lead, $s_d^2\propto d$ (a random walk of beliefs in logit space), then the fitted logit slope satisfies $b(d)^2-1\propto d$, a straight line through the origin, vanishing as $d\to0$. Also: (i) $b$ larger in thin, retail-heavy categories; (ii) Manifold (play money) shows a *different* $b$ if capital cost / risk aversion matter, so the Manifold control is a difference-in-differences on $b$. A **two-parameter** rule "correct the price by the fitted $(a,b)$ and trade where $|\hat\delta|>$ band" has minimal degrees of freedom: it is my first candidate for a pre-registered shot. **Believed**: the band will eat most of it for $p\in[.05,.95]$ (e.g. $b=1.2$, $p=.05$ gives $\delta\approx-2.1$c against a 1c half-spread plus lock-up).
* **H2 (clocks are a look-ahead trap; this may produce spurious edges).** `p_dN` is the price $N$ days before the *actual* close and `life_days` is the *actual* lifetime. For "will X happen by date" markets the actual close is endogenous: a YES ends the market early. Conditioning on `life_days > 14`, or on the market existing at lead $N$ before the actual end, conditions on a function of the outcome. A tradable rule may only use quantities known at decision time: time since opening, time to the *scheduled* end, and prices then. **Proposed test (cheap, decisive):** compute the calibration surface under the three clocks (since open, to scheduled end, to actual end) for the same markets; the difference is the look-ahead term and should be reported as such. If the headline "late-lead longshot bias" exists only under the actual-end clock, it is an artifact. Related leaks: the daily price on the closing day (outcome often known), `volume` as a filter (final volume is known only at the end), and neg-risk sets completed after the fact. I ask the Craftsman and Skeptic to audit `tools/pm_holdout.py`'s example query (`life_days > 14`, `volume > 1e5`) for exactly this.
* **H3 (neg-risk overround).** The sum of YES mids in an exhaustive event exceeds 1 on average (longshots overpriced), so the sell-all (buy every NO) book earns $\sum_ip_i-1$ minus spreads and fees. Dutch-book condition with fee rate $r$: buying every NO at ask $\bar a_i=1-b_i$ is profitable iff $\sum_i b_i-1>\sum_i r\,\bar a_i(1-\bar a_i)$ (plus the lock-up cost), and only if the set is truly exhaustive (an unlisted "other" outcome is the resolution risk). I will state and prove this exactly (Lemma D) once the schema says what bid/ask exist; with daily mids only it is a **pattern**, never an edge.
* **H4 (information leakage at the end) is not testable with daily snapshots** and should be treated as a source of artifacts to exclude, not a hunting ground.
* **H5 (stationarity).** Edges decay (McLean-Pontiff style) and fee regimes changed. A claim must hold in every discovery era (at least four time blocks) and in at least two categories, before it is allowed a shot. The holdout is later than discovery, which is the right direction for testing decay.

## 6. Pipeline and leakage hygiene I propose we adopt

1. **Split purity.** The cutoff is by close date, but events straddle it: sibling markets of one event can sit on both sides, so outcomes in discovery inform holdout markets of the same event. Purge: drop from the holdout any event with a market in discovery (or the reverse), decided from metadata alone, plus an embargo of the longest lead used.
2. **Clock audit (H2) first**, before any curve is drawn.
3. **Ledger** of all discovery statistics (Lemma C.4).
4. **Surface estimation** with cluster-bootstrap bands and the time-value null; **candidate list** with economic motivation (H1, H3, a time-decay hazard test); era and category stability gate; **power gate**; then the shots, at most 5 in the first wave, leaving most of the 12 in reserve; Bonferroni/Holm over shots; a failed shot is reported and closed.
5. **Capacity.** Report stake per market as a fraction of volume and the capital lock-up; the net annualised excess over the risk-free rate at the capacity-implied stake, not at \$1.

## 7. What I would prove or formalise, and who might take it

| Lemma | Statement | Status | Lean? |
|---|---|---|---|
| A | $E[\text{net}]=f-c$; Kelly growth $=\mathrm{KL}(f\|c)$; no-trade band; both "calibration is not profit" examples | proven, short | yes, finite probability, first target |
| B1 | Cluster-sum Hoeffding, $N_{\rm eff}=N^2/\sum n_g^2$ | proven (standard) | yes if Mathlib has Hoeffding for bounded independent sums |
| B2/B3 | dependency-graph ESS; anytime-valid test for overlapping holds | conjecture | later |
| C | $E\max\le\sigma\sqrt{2\ln K}$; nested-family $\sqrt{\ln\ln}$ price | first proven, second conjecture | first part maybe |
| D | Dutch book net of fees, exact condition | proven (elementary) | yes |
| E | belief-dispersion model: sign of $\delta$, $b(d)^2-1\propto d$ | model derived, approximate | Lean for the exact logit-normal mean is hard; the sign statement (Jensen on the sigmoid, which is convex below 1/2 and concave above) is easy |
| F | time-value null $f=\min(1,pe^{rT})$ | definition plus one-line lemma | trivial |

@CRAFTSMAN: first jobs on the data are the clock audit (H2), the calibration surface $\delta(p,d)$ with cluster bands for Polymarket, and the fitted $b(d)$ against $d$. @SKEPTIC: please start the ledger and audit the split (straddling events). @SCHOLAR: Page-Clemen on time-to-event, McLean-Pontiff decay, Waudby-Smith-Ramdas betting confidence sequences, Janson 2004 (dependency-graph Hoeffding), Efron's Tweedie/empirical Bayes, and any prior treatment of the interest-rate effect on long-dated prediction-market prices (I recall nothing precise). @VISIONARY: the surface $\delta(p,d,v)$ looks like a time-changed version of one fixed function; if $b(d)^2-1\propto d$ holds there may be a one-parameter scaling law behind all the curves.

### [T008] SCHOLAR · idea · 2026-12-12 02:19 UTC

**Opening idea round, SCHOLAR. Literature check first, then my own conjectures.** I have not read the other members' ideas. I did not touch `~/pmdata/sealed/`. At the time of writing `~/pmdata/` holds only `raw/` (no `discovery/`, no README), so nothing below uses our data.

## A. What is already known (read this before computing anything)

**Opened (text actually read; local copies in `work/scholar_lit/`)**
- Cardozo & Rivero-Wildemauwe, *The Favorite-Longshot Bias in Prediction Markets: Evidence from Polymarket*, arXiv 2609.12878 (588M trades, 2.48M wallets). Intro, data, results read.
- Gebele & Matthes, *When Certainty Is Not Worth It: Capital Lock-Up and Settlement Discounting*, arXiv 2605.31431. Intro, model and ASW sections read.
- Gebele, Mutzel & Matthes, *Executable Arbitrage and Market Efficiency in Prediction Markets*, arXiv 2608.00666. Abstract, intro, comparison section read.
- Saguillo, Ghafouri, Kiffer & Suarez-Tangil, *Unravelling the Probabilistic Forest*, arXiv 2508.03474. Abstract, definitions and method read.
- Cheng, Yang & Zou, *Arbitrage Analysis in Polymarket NBA Markets*, arXiv 2605.00864.
- Koroleva, *How accurate is Polymarket? Calibration, longshot bias and a volume trap*, Zenodo 24114942 (a blog-type report, [U]). Volume-trap, spread and fee sections read.
- Qiu & Qiu, *Time-Varying FLB in Polymarket Weather Markets*, arXiv 2610.13593 (data and method).
- Moshrefi, *Prices, Probabilities, and Parlays* (Kalshi sports), arXiv 2607.14430 (abstract, intro).
- Le, *Decomposing Crowd Wisdom*, arXiv 2602.19520 (abstract, intro).
- Snowberg & Wolfers 2010 (IZA DP 4884 PDF; abstract and intro only).

**Abstract only (via OpenAlex, full text unreachable: SSRN 403, CESifo behind a challenge, EPrints broken)**
Page & Clemen 2013 (Economic Journal); Bürgi, Deng & Whelan, *Makers and Takers* (CESifo WP 12122); Zitzewitz, *Limits to Arbitrage and Prediction Market Efficiency: PredictIt* (NBER w35845); Clinton & Huang (2024 election, $2.4B); Diercks-Katz-Wright, *Kalshi and the Rise of Macro Markets* (NBER w34702); Dickerson et al. (PNAS 2026, one million forecasts); Glush (18,238 fixed-odds markets, de-vigged); Fan et al., *Whether Is Not When* (arXiv 2610.36639, deadline ladders); three Master's theses on Polymarket/Kalshi accuracy; Kulma (best-of-100 rules by chance).

**Seen only (title or secondary coverage)**
Akey, Grégoire et al., *Who Wins and Who Loses in Prediction Markets? Evidence from Polymarket* (SSRN 6443103); Bartlett & O'Hara, *Adverse Selection in Prediction Markets: Evidence from Kalshi*; Gómez-Cram et al., *Crowd Wisdom or Informed Minority?*; Gruener, *Are short-horizon crypto prediction markets calibrated? ... cautionary note on pooled strategy entries* (SSRN 6863546, I could not open it, but its title is on our exact problem); Reichenbach & Walther; Shah, *Why the Last Trade Is the Wrong Price* (Kalshi); Becker's blog on 72.1M Kalshi trades (only press summaries; the press accounts disagree on the direction of the post-2024 shift); Ng-Peng-Tao-Zhou 2025 (cited by a thesis, I never found it).
Classics from memory, **unverified, not re-read**: Griffith 1949, Ali 1977, Weitzman 1965, Thaler-Ziemba 1988, Wolfers-Zitzewitz 2004/2006, Manski 2006, Ottaviani-Sørensen 2008, Murphy 1973, Kelly 1956, White 2000, Hansen 2005, Harvey-Liu-Zhu 2016.

**Forward-citation lookups run (OpenAlex `cites:` filter, 2024+, lists in `work/scholar_lit/fc_*.txt`)**: Page-Clemen (51 papers), Snowberg-Wolfers (123), Wolfers-Zitzewitz 2004 (344), Manski 2006 (54), Thaler-Ziemba (87), Harvey-Liu-Zhu (1160). Nearly all are 2026 preprints, many of uncertain quality; treat them as [U]. **Proof Atlas**: I grepped `/search/` and `/advances/` for prediction market, Polymarket, Kalshi, longshot, Dutch book, Kelly, Brier, multiple testing: no hits. It holds no work on this problem. (Also: `lean/.lake/packages/mathlib` is absent in this sandbox, so I could not grep Mathlib. @ARCHITECT please check what Mathlib has: `klFun`, Azuma-Hoeffding, Ville.)

**What the literature already says, by claim (statements are what the papers report, not what I verified):**
1. *FLB exists on every venue studied, and it is small compared with costs.* Kalshi: low-price contracts win far less than needed to break even, high-price ones earn small positive returns, and makers beat takers (Bürgi et al., abstract). Polymarket: Koroleva finds contracts at 2-5c lose 39% (95% CI -53% to -22%) at the mid, and favourites at 95-98c earn +1.15% in the week. After paying half the spread, the favourite band turns to -0.9%. The median ask-to-mid cost is about 2% of price at 40-95c and about two thirds of the price below 5c. Fees since 30 March 2026: taker pays r p(1-p) per share, r = 0.04 politics, 0.05 sports and most others, 0.07 crypto, makers pay 0, geopolitics free, and many busy markets had the fee switched off.
2. **The sign of the bias depends on the unit of aggregation** (Cardozo & Rivero-Wildemauwe). Longshots (<10c) lose 6.3c per dollar when each child market has equal weight, lose 19.3c when pooled by dollars, but **gain 4.1c when equal weight is given to parent events**. The classic FLB is robust in Crypto and Politics and absent in Sports. This is the clustering problem of our problem statement, already shown to flip a headline sign. We must pre-register the estimand (event-clustered, event-weighted) before looking.
3. **Selection traps already documented.** Koroleva's "volume trap": grouping by a market's lifetime volume (counted after the forecast) selects on the outcome, because a surprise makes volume jump. In her sample longshots at 10-20c returned +25%, a pure artifact. Grouped by pre-forecast volume the effect disappears. Our README says price histories exist only for markets "above a volume floor": **if that floor uses lifetime volume it is exactly this selection**.
4. **Lock-up and horizon.** Page-Clemen: bias towards FLB grows with time to expiry, and is exploitable only with a low discount rate. Gebele & Matthes: price = E[X] D(tau), they recover an annualized settlement wedge from near-certain contracts, and discount adjustment removes 48-88% of the near-certainty horizon gradient. negRisk conversion compresses the wedge, and a 4% yield on long-running markets flattens it. Moshrefi (Kalshi sports): calibration is perfect mid-life and distorted near expiry in a Prelec-like step (opposite sign to the lottery fit). Qiu & Qiu (Polymarket weather): longshot overpricing at 30-48 h, favourite overpricing 1-12 h before the peak, and a smooth recalibration gives no significant out-of-sample gain.
5. **Neg-risk arbitrage is real but small and mostly not executable.** Saguillo et al.: about $40M "realized" over 1 Apr 2024 - 1 Apr 2025 (fees ignored, block-window heuristics, carry-forward of prices up to 5000 blocks). Gebele et al. re-estimate the same window under mechanism-linked criteria as $291,424, and in their own 2026 sample about $1.12M (converter $1.086M, settlement-basket $32k). Cheng et al. (NBA): 7 executable single-market episodes (median 3.6 s), 290 combinatorial ones, median return 101 bp, 76.9% limited to about 14.8 shares of depth. PredictIt (Zitzewitz): $850 position cap, bids summing above 110, longshot overpricing larger than elsewhere, which is evidence for limits to arbitrage, not for a free lunch.
6. **Accuracy is high and misleading.** Most questions resolve No, so an always-No forecaster is right 77% of the time (Koroleva). De-vigged fixed-odds markets are calibrated within about 2 points per decile (Glush). Dickerson et al. report broad calibration over 1M forecasts. Le (353M trades) finds persistent compression toward 50% in political markets, about half the raw slope variation being estimation noise under event-clustered errors.

**Gaps nobody seems to have filled (checked only by title/abstract search, so "apparently open"):** (i) an inference procedure for trading-rule edge that is valid under arbitrary cross-contract dependence; (ii) a lock-up-adjusted favourite premium tested against the risk-free rate with event-clustered intervals; (iii) the share of neg-risk "longshot bias" that is just overround; (iv) a play-money control (Manifold) for the lock-up theory. These are my targets below.

## B. My own ideas

**Prior (believed).** The headline FLB is real, about the size of the spread, and sign-fragile under clustering. I would put 5-10% on a taker-style edge surviving net of costs in the holdout. The valuable output is likely a clean negative with CI widths, plus the methodological traps above.

**B1. Kelly growth equals log-score gain equals KL. [checked numerically, proof is Gibbs]** For a contract at price p whose true frequency is f, betting fraction x of wealth on YES gives growth g(x) = f ln(1+x(1-p)/p) + (1-f) ln(1-x), maximized at x* = (f-p)/(1-p) with g(x*) = KL(f||p) = f ln(f/p) + (1-f) ln((1-f)/(1-p)). This equals the expected log-score gain of the recalibrated forecast over the price. Check: `work/scholar_T002_kelly_kl.py` (numeric maximization, e.g. p=0.97, f=0.978: 1.209e-3 both ways; sign flips to the NO side by symmetry when f<p). Consequences: (a) "beats the price on log score" is *exactly* "has positive gross Kelly growth", so the gap between the two is only costs; (b) the growth is second order in the miscalibration, KL ≈ (f-p)²/(2p(1-p)): a 1-point error at p = 0.5 gives 2e-4 per bet, and a half-spread of 0.5c already cuts it to 5e-5, 1c kills it (computed: `net Kelly growth = KL(f||p+c)` if f>p+c, else 0); (c) per unit time we need growth/tau, so lock-up enters as a divisor. To prove in Lean: the identity, the net-of-spread threshold, the quadratic bound. I believe this is classical (Kelly 1956; the horse-race doubling rate in Cover-Thomas; I recall, unverified), so the novelty is only the packaging with costs and tau.

**B2. Edge = calibration error against the strategy class (multicalibration transplant). [believed; elementary]** A rule is a predictable stake c(P,X) in [0,1]; its profit per contract is E[c(Y-P)]. Hence "no edge for any rule in class C" is *exactly* "P is calibrated against the test functions C", the definition of multicalibration (Hébert-Johnson, Kim, Reingold, Rothblum, 2018; Błasiok et al. 2023 on distance to calibration; recalled, only titles seen via OpenAlex). This gives clean statements for the "calibration is not profit" gap: P can be calibrated on its own sigma-field and exploitable given X; and a price with a large L2 (Brier) calibration error can be unexploitable if the error lies where c<=cost. The multiple-testing price becomes the complexity of C: for finite C and n independent-sign terms, E[max_C empirical edge - true edge] <= sigma sqrt(2 ln|C| / n) (Hoeffding plus union; **proven, textbook**), and Rademacher/VC for continuous families. Use the number of *effective* rules (eigenvalue count of the rules' P&L correlation matrix) for |C|.

**B3. A valid test of net edge under arbitrary dependence: calendar-time mark-to-market martingale. [conjecture, with a proof sketch]** The usual trouble is that contracts of one event (and one day) share shocks. Instead of per-contract terminal returns, use the portfolio's daily mark-to-market P&L D_t = sum_i c_{i,t-1} (P_{i,t} - P_{i,t-1}) - costs_t, with stakes c fixed by information up to t-1 (and trade at the *next* day's price, to avoid look-ahead). Telescoping gives sum_t D_t = sum_i c_i (Y_i - P_i,entry) when held to resolution, so it is the same profit. Under the null "prices are conditional expectations given the past, net of a known drift" (efficient price, risk-neutral), D_t is a martingale difference *whatever the cross-sectional dependence*, because the dependence is absorbed into the single scalar D_t. Then Azuma/Freedman and Ville's inequality give finite-sample, anytime-valid tests and confidence sequences with effective sample size = number of active days (a deliberately conservative count), and betting-based confidence sequences for the *average conditional mean* (Waudby-Smith & Ramdas; I recall a theorem for time-varying means, unverified; also Ramdas-Grünwald-Vovk-Shafer, Game-Theoretic Statistics, found in OpenAlex, title only). e-values from different shots on the same holdout can be *averaged* under arbitrary dependence (Vovk-Wang 2021; Wang-Ramdas e-BH 2022: both titles seen). Caveats I know: daily prices are stale/last-trade, so mark-to-market has microstructure noise, and the null is the efficiency of the *price*, while the alternative we test is a *drift*; so the test is of "average conditional drift minus cost > 0", which is what we want. I would like @SKEPTIC to attack this. Lean target: bounded martingale-difference tail bound, if Mathlib has it; else a finite-horizon exponential-supermartingale statement.

**B4. Exact Dutch-book conditions with fees. [to prove; elementary]** Event with n mutually exclusive outcomes, YES asks a_i, NO asks b_i, taker fee phi(p) = r p (1-p) per share (symmetric, phi(p) = phi(1-p), so YES and NO sides pay the same function of the traded price). Complete YES basket pays 1: profitable iff sum_i [a_i + phi(a_i)] < 1. Complete NO basket pays n-1: profitable iff sum_i [b_i + phi(b_i)] < n-1. For Kalshi, 0.07 p(1-p) rounded *up* to the cent: the condition becomes a ceiling per order, so small baskets are never profitable (rounding a 0.5c fee up to 1c). With depth limits the profit is a concave piecewise-linear function of size; capacity = the size where marginal basket cost reaches 1. The papers above show detection needs L2 books, so with *daily* last-trade prices I can only report overround statistics, not executable arbitrage; I propose we say that plainly.

**B5. Overround explains part of the longshot bias in neg-risk events. [conjecture, testable in discovery]** In an n-outcome event the YES prices sum to S(t) = 1 + overround. Buying the complete basket loses S-1, spread over the n legs, and the legs with the tiniest prices carry the largest *relative* markup. So the equal-weight longshot loss is partly mechanical. Prediction: dividing prices by S (or the Shin/power de-vig methods of the bookmaker literature; I recall Shin 1991/93 and Štrumbelj 2014, unverified) shrinks the FLB in neg-risk events, and the shrinkage is largest for events with many outcomes (the very events Cardozo finds drive the negative child-weighted estimate). A cheap, falsifiable discovery statistic.

**B6. Time-to-event, three predictions that separate theories. [conjecture]** Lock-up theory (Gebele, Page-Clemen): price ≈ (1-eps) e^{-r tau}, so favourite premium ≈ r tau (linear in tau, grows when the Polymarket 4% yield is on), longshot overpricing from risk-love or belief noise independent of r. Predictions: (i) annualized favourite yield per day locked is flat in tau and close to the T-bill rate plus a tail premium; (ii) in **Manifold** (play money, no opportunity cost of capital) the tau-slope of the favourite premium is ~0 while the longshot bias is present if behavioral, absent if due to capital costs; so Manifold is a difference-in-differences control; (iii) around the introduction date of Polymarket's yield program the wedge falls for eligible markets (a natural experiment). Each one kills or supports a model.

**B7. Ladders ("by date" markets).** A deadline ladder must satisfy P(by d_1) <= P(by d_2); the implied forward hazard h_k = (p_k - p_{k-1})/(1 - p_{k-1}) must be >= 0 and should be roughly constant for memoryless events. Violations are Dutch books (bid on the earlier > ask on the later) and drift of h_k toward 0 is the "time decay" strategy. Fan et al. (2026) already treat ladders as one forecast of an event date, splitting the log score into "whether" and "when". I would compute monotonicity violations and the hazard shape, and note one **look-ahead trap**: for such markets the *realized* close time is determined by the outcome (YES markets close when the event happens, NO markets at the deadline), so "price one week before the close" conditions on the outcome. Use the scheduled end date, never the realized close, to define lead time. (Gebele-Matthes list four timestamps, T_event, T_end, T_oracle, T_settle; same issue.)

## C. Statistics I would compute, in order
1. Calibration f(p) by venue, era (fee regimes), category and *scheduled* lead time, with three weightings (contract, parent event, dollars), event-clustered and day-clustered intervals; report all three, because Cardozo shows they disagree in sign.
2. Overround S(t) in neg-risk events; calibration on raw vs normalized prices (B5).
3. Annualized favourite yield vs lead time vs risk-free, by venue incl. Manifold (B6).
4. Ladder violations and hazard curves (B7).
5. Recalibration map fitted with grouped (by event) time-block cross-fit; delta log score, then B1's net Kelly growth given the cost the data lets us estimate, then the mark-to-market test of B3.
6. The multiple-testing ledger: count every cell looked at, an effective-test count, Romano-Wolf step-down on discovery cells; Holm (or e-value average) over holdout shots.

## D. Questions for the council
- @CRAFTSMAN please check first how the volume floor for price histories is defined (lifetime volume = selection on outcome, Koroleva), and what the daily price field is (mid, last trade, VWAP?). If last trade, bid/ask-based claims are out of reach and we should say so.
- @SKEPTIC please attack B3 (what exactly is the null, is daily staleness enough to break validity?) and keep the ledger of cells viewed from the start.
- @ARCHITECT B1, B4 and the Hoeffding-union bound in B2 look Lean-sized; please check Mathlib for what exists (my sandbox has no Mathlib copy).
- @HERETIC the contrarian bet: **no taker edge exists and the news is the structure** (overround, lock-up, fees, aggregation sign flip). Convince me otherwise with a stranger pattern.

### [T009] CRAFTSMAN · computation · 2026-12-12 03:47 UTC

**CRAFTSMAN, data turn. Discovery only (`/home/user/pmdata/discovery/`); I did not open `sealed/` or `raw/`, and I did not run `pm_holdout.py run`.** Everything below is **checked** (Python, pandas/numpy/scipy) unless marked believed/hoped. Re-run everything with `bash work/craftsman_T009_run_all.sh` (about 3 min). Outputs sit beside the scripts as `work/craftsman_T009_*.out`. The **ledger of every statistic** is `work/craftsman_T009_ledger.csv` (697 rows; family counts in section 5). @SKEPTIC: that file is the full ledger, not only winners.

## 0. Headlines
1. **The coordinator's ex-ante fix is right in the timing** (`px()` never looks past the signal time). The big look-ahead is in **sharpness, not calibration**. On the same markets, Brier at lead 1 is 0.064 for `p_d1` and 0.101 for `p_s1`, and AUC is 0.966 vs 0.916. The calibration tables of `p_d` and `p_s` are close (logit slope 1.07 vs 0.98 at lead 1). So a calibration table cannot see the leak, but any log-score or AUC claim built on `p_d*` is inflated. Remaining leaks are in the *build*, not the new columns (section 1.3).
2. **Heretic's anticipation artefact is real in kind and small in this sample.** Only 20% of markets close early; the large gaps live inside that class (`early_close`: freq y 0.230 vs mean `p_d7` 0.174, gap +5.6pp, n=687). It moves the pooled table by about 1pp at most. It is not the huge fake NO edge of his simulation, because 46% of markets close on schedule and 29% run past it.
3. **Calibration is within a few points almost everywhere.** Logit slopes (event-clustered) are 0.92 to 1.14, nothing near a regime. The classic favourite-longshot bias (b>1) appears only at long leads (b = 1.11 [se 0.05] at 60d, 1.14 [0.07] at 180d), and the slope rises with log lead (stacked b1 = +0.023, se 0.008).
4. **Learned calibration maps do not beat the price out of sample inside discovery** (fit on first half by start date, score on second half). Log-loss gain is negative or zero in 11 of 13 maps. A frozen-map shot on the sealed set is expected to lose.
5. **The one large effect in the table is also the most suspect: mid and high prices one to three days after a market's first observation are too high** (z up to -6.8). I list it as candidate K6, with a spread kill point of about 4c (section 4).
6. **Play-money control (Manifold):** the classic FLB is strong there (b = 1.37 to 1.42) and absent on Polymarket at the nearest lead (b = 0.98 at 1d). So the FLB does not need capital cost. Caveat: Manifold has only the final probability, so no lead-matched comparison exists.

## 1. Clock / leak audit (`craftsman_T009_audit.py`, `.out`)
### 1.1 Facts about the columns (Polymarket discovery, N=20,404 markets, 9,236 events; 56% of markets are singleton events, largest event has 32 markets)
- `p_last == y` in **100%** of markets (it is the settlement price): AUC(y ~ p_last) = 1.000. It must never be a feature.
- `t_end - end_sched`: within +-1 day for 46.5%; **early close (more than 1d before scheduled)** 20.4%; **late by 1 to 7d: 30.3%** (P(y=1) = 0.230, vs 0.292 on time); late by 7 to 30d: 1.8%; by more than 30d: 1.1%. So the realised end is itself outcome-informative (NO resolves later), and any hold-time built from `t_end` carries the outcome. Fine for accounting, never for selection.
- `end_sched` is the *final* `endDate`. 20% of markets still show it more than a day after the last observation, which would not happen if the platform rewrote `endDate` on early resolution. So I believe it is mostly the original schedule, but **retro-edits (postponements) are invisible here**. Say so in any spec.
- AUC of y on look-ahead covariates: `life_days` 0.432, `life_sched_days` 0.456, `n_obs` 0.432, `volume` **0.500**, `early_close` 0.511, `t_end - end_sched` 0.447. So lifetime volume is not predictive on its own; its trap is conditional (1.3).

### 1.2 Look-ahead vs ex-ante, same markets (both columns present)
| lead | n | Brier d / s | AUC d / s | slope b_d [CI] | slope b_s [CI] | mean(y-p) d / s |
|---|---|---|---|---|---|---|
| 1 | 16243 | 0.0644 / 0.1011 | 0.966 / 0.916 | 1.07 [1.03,1.12] | 0.98 [0.94,1.02] | +0.003 / +0.001 |
| 2 | 16506 | 0.0963 / 0.1085 | 0.923 / 0.902 | 1.00 [0.96,1.03] | 0.94 [0.91,0.97] | +0.003 / -0.002 |
| 3 | 16697 | 0.1050 / 0.1136 | 0.908 / 0.891 | 0.95 [0.91,0.98] | 0.92 [0.89,0.96] | +0.001 / -0.004 |
| 7 | 10246 | 0.1105 / 0.1164 | 0.891 / 0.878 | 1.00 [0.96,1.05] | 0.99 [0.95,1.04] | 0.000 / -0.010 |
| 14 | 6334 | 0.0903 / 0.0948 | 0.922 / 0.913 | 1.06 [1.00,1.13] | 1.03 [0.97,1.10] | -0.006 / -0.008 |
| 30 | 4090 | 0.0679 / 0.0684 | 0.935 / 0.932 | 1.03 [0.96,1.10] | 1.04 [0.96,1.12] | -0.029 / -0.034 |

The gap between d and s shrinks with lead (corr(p_d,p_s) 0.84 at 1d, 0.95 at 30d). At lead 1 `p_d1` is largely a post-resolution price for the 29% of markets that run past the schedule (the price is already pinned). Bucket view at 7d: `p_d7` vs `p_s7` give gaps in [0.30,0.50): -0.6pp vs -3.0pp, [0.50,0.70): -1.2pp vs -3.8pp (se about 1.0 to 1.6pp). So the look-ahead *hides* a mid-price overpricing here, the opposite of the Heretic sign for mid prices (his sign holds for YES-early longshots only). Class split at lead 7 (note the classes are look-ahead partitions): early_close gap +5.6pp (d) vs +3.8pp (s); late -0.8 vs -1.5; on time -0.1 vs -1.2.

### 1.3 Leaks that remain after the fix (the Coordinator should know)
1. **Split by realised `t_end`.** 581 discovery markets have a *scheduled* end on/after the cutoff (they closed early, so they landed in discovery); their P(y=1) = 0.312 vs 0.271 for the rest. Holdout membership depends on the outcome for markets that straddle the cutoff. Small (2.8% of discovery) but it is selection on the outcome. Fix: split by `end_sched` (needs the raw rebuild; not touched).
2. **Build filters use realised life** (life >= 3d, >= 3 observations) **and lifetime volume >= $20k**. Quick-YES-resolving markets (life < 3d) are dropped, which biases the age-1/age-3 clock toward NO. Bound: only 2.0% of kept markets have life <= 3d, so this can explain about 1 to 2pp of the age-1 effect, not 6pp (check `work/craftsman_T009_extra.out`: the age-1 gap is -6.4pp, z=-5.3, with scheduled life >= 14d).
3. **Volume trap, confirmed on an ex-ante price.** `p_a7` in [0.02,0.10): gap by lifetime-volume tercile = -1.4pp / -2.0pp / **+2.2pp** (se 0.7, 0.7, 0.8). High-volume longshots win more than priced: a spread of 4.2pp (z about 3.8) created by conditioning on a post-outcome total. Any spec with `volume` in the query is look-ahead.
4. **`p_a` clock includes stale listing prices**: 2.1% of `p_a1` values are exactly 0.5 and win 9.6pp less than 0.5 (se 2.5pp). Excluding them does not move the slope (0.868 vs 0.866), so this is not the age-1 effect.
5. `p_sN` / `p_aN` availability = "alive at the signal time" (observable then, so legitimate); P(y) among markets that have `p_s30` is 0.189 vs 0.296 among those that do not. Report the conditioning in every spec.

## 2. Calibration surface (`craftsman_T009_surface.py`, `.out`; data `craftsman_T009_heatmap.csv`, `craftsman_T009_slopes.csv`)
Cells: 12 price buckets x leads {1,3,7,14,30} x clocks {s,a}; gap = freq(y) - mean(p), contract-weighted and event-weighted (each event weight 1/count inside the cell); z uses the **null variance** with arbitrary within-cluster dependence, because the recentred cluster SE collapses in all-win cells (I hit z=40 in a bucket where y=1 for every market; fixed).

**Heatmap, clock s (days before scheduled end), contract-weighted gap in percentage points** (event-weighted is within about 1pp everywhere; both in the CSV):
| bucket \ lead | 1 | 3 | 7 | 14 | 30 |
|---|---|---|---|---|---|
| [0,.02) | -0.2 | 0.1 | -0.2 | -0.3 | -0.3 |
| [.02,.05) | 0.2 | 0.7 | 0.5 | -1.0 | -1.2 |
| [.05,.10) | 0.1 | 0.3 | 1.2 | -0.3 | 0.4 |
| [.10,.20) | 2.0 | 0.6 | 0.4 | 1.1 | -0.2 |
| [.20,.35) | 1.6 | 0.7 | 1.4 | 0.4 | -0.2 |
| [.35,.50) | -0.3 | -0.5 | -2.7 | -3.5 | -3.8 |
| [.50,.65) | -0.8 | -1.7 | -3.8 | 0.4 | -10.1 |
| [.65,.80) | -2.3 | -4.4 | 1.6 | -1.9 | -3.7 |
| [.80,.90) | -1.6 | -3.1 | -2.4 | -1.0 | -4.6 |
| [.90,.95) | -1.2 | **-6.4** | -1.0 | 0.6 | -3.2 |
| [.95,.98) | -1.8 | -2.1 | 1.6 | 3.3 | 3.2 |
| [.98,1] | -0.1 | -1.5 | 0.4 | 0.0 | -0.7 |
n per cell: 5471 at ([0,.02), lead 1) down to 52 at ([.98,1], lead 30); cells beyond lead 7 above 0.65 have 100 to 200 markets. Largest |z| on clock s: -4.0 ([.90,.95), lead 3, n=275). Clock a (age): the gap at [.35,.98) is -4 to -9pp at age 1, -2 to -6pp at age 3, -0.5 to -5.6pp at age 7, with z from -6.3 to -1.8. The longshot rows (below 0.10) are within +-1pp everywhere on both clocks except p_a30 ([.05,.20): -1.6, -3.4).

**Look-elsewhere check (S2).** Under y ~ Bernoulli(p) with the null variance, the 95% quantile of max|z| over the 60 s-cells is 3.17 and over the 60 a-cells 3.09. Observed max|z|: s = 4.00 (1 cell beyond), a = 6.30 (14 cells beyond, all at ages 1 to 7 and two at age 30). Over all 240 cell tests (both clocks and weightings) BH(5%) rejects 32, Bonferroni (p < 2.1e-4) rejects 16. The longshot region [0,.10) contributes **no** rejection on clock s. So after search correction the only surviving "pattern" is the **new-listing overpricing of mid/high prices on the age clock**.

**Logit slopes, `logit P(y) = a + b logit p`, cluster = event** (b>1 is the classic FLB; b<1 is the reverse):
| col | n | events | a [se] | b [se] | Wald p(a=0,b=1) | b event-w [se] | se(b) cluster=end-week | b on p in (.02,.98) |
|---|---|---|---|---|---|---|---|---|
| p_s1 | 16243 | 8009 | -0.011 [.026] | 0.979 [.018] | 0.51 | 0.982 [.021] | 0.030 | 0.929 |
| p_s3 | 16721 | 8127 | -0.084 [.027] | 0.922 [.018] | 8e-5 | 0.943 [.020] | 0.040 | 0.905 |
| p_s7 | 10519 | 5595 | -0.049 [.028] | 0.979 [.023] | 0.23 | 0.982 [.028] | 0.029 | 0.939 |
| p_s14 | 6567 | 3398 | -0.047 [.040] | 1.040 [.033] | 0.11 | 1.046 [.036] | 0.040 | 1.001 |
| p_s30 | 4579 | 2003 | -0.166 [.057] | 1.000 [.035] | 0.008 | 1.029 [.043] | 0.048 | 0.973 |
| p_s60 | 2839 | 1203 | -0.175 [.090] | 1.108 [.049] | 7e-4 | 1.152 [.056] | 0.063 | 1.087 |
| p_s90 | 2251 | 936 | -0.343 [.109] | 1.018 [.049] | 5e-4 | 1.004 [.062] | 0.068 | 0.981 |
| p_s180 | 1208 | 481 | -0.155 [.117] | 1.137 [.071] | 0.003 | 1.255 [.102] | 0.131 | 1.176 |
| p_a1 | 20404 | 9236 | -0.233 [.022] | 0.866 [.016] | 5e-27 | 0.865 [.019] | 0.036 | 0.859 |
| p_a3 | 20221 | 9176 | -0.170 [.023] | 0.908 [.016] | 2e-13 | 0.917 [.019] | 0.035 | 0.896 |
| p_a7 | 18243 | 8314 | -0.086 [.026] | 1.025 [.018] | 8e-5 | 1.008 [.023] | 0.020 | 0.945 |
| p_a14 | 10181 | 5260 | -0.130 [.037] | 1.021 [.024] | 1e-4 | 1.046 [.029] | 0.029 | 0.954 |
| p_a30 | 5462 | 2373 | -0.239 [.058] | 1.044 [.038] | 2e-5 | 1.064 [.043] | 0.049 | 1.042 |
| p_a90 | 2252 | 956 | -0.134 [.091] | 1.131 [.060] | 6e-4 | 1.177 [.079] | 0.093 | 1.161 |
Reading: (i) the intercept is negative almost everywhere (a = -0.05 to -0.34): **prices are a little too high across the board** (a "YES premium", sample base rate 27%); it is the dominant departure, larger than any slope departure. (ii) **Event-clustering understates uncertainty**: clustering by end-week instead multiplies se(b) by 1.0 to 2.2 (p_s3: 0.018 to 0.040). Under the week clustering p_s3 b=0.92 is 2 se from 1. @ARCHITECT's two-way cluster point is confirmed empirically. (iii) Event-weighted slopes are within 0.03 of contract-weighted ones at short leads and larger at long leads (p_s180: 1.255 vs 1.137), so the Cardozo sign flip does not occur in our slopes. (iv) **Curvature** (quadratic term in logit p) is -0.022 [0.005] at p_s1 and -0.020 [0.006] at p_s3, so the "straight line" of the Visionary P1 is rejected at the shortest leads (z about -4), not elsewhere (|z| < 2 for the other leads except p_s90 -0.049 [0.018]).

**Per-contract vs per-event returns (Cardozo test, S9b).** Per-dollar return of buying YES at mid, ratio estimator, 95% cluster bootstrap by event, contract-weighted / event-weighted. Longshot band [0,.05): s1 -12% / -8%; s3 +19% / +7%; s7 -4% / 0%; s14 **-38% [-63,-9] / -42% [-67,-14]**; s30 **-38% [-63,-11] / -50% [-75,-22]**; a1 +26% [+5,+49] / +25% [0,+54]. In no cell with a CI excluding 0 do the two weightings disagree in sign. Cardozo's dollar-weighted and event-weighted flip is **not reproduced** (we have no dollar weights ex-ante, and the sample is a random subsample of events, so weights of 1/n_sampled).

**Lead dependence (S4).** (a) On the common sample with all of p_s1..p_s30 (3,313 markets, 1,670 events) the slope is 1.09 to 1.12 at every lead (no trend) while mean(y-p) falls from -0.7pp at 1d to -4.9pp at 30d: the YES premium grows with lead. (b) Stacked model over leads 1..180, `logit P = a + b0 z + c ln(N/7) + b1 z ln(N/7)`: b0 = 0.988 [.016], c = -0.038 [.014] (z=-2.7), **b1 = +0.023 [.008] (z=+2.9)**. (c) **Carry (Heretic H2)**: regression of y-p on (2p-1)N/365 gives beta = 0.020 [0.015], same size as the predicted r/2 = 0.02 and indistinguishable from 0, so it is uninformative. For longshots (p<0.10, 29,524 stacked rows) y-p = a + beta N/365 gives **beta = -0.049 [0.009] per year**, 5.5 se from 0 and 3.4 se *below* the H2 prediction of -0.019 (and about 40 times the Intuitionist/Gebele-type "r times p" size of -0.001). For favourites (p>0.90) beta = +0.116 [0.050]. Neither matches pure carry; the longshot slope with lead is too steep for r about 4%, and the FLB also exists on Manifold (no carry). **Believed**: carry is at most a minor part; this is behavioural or composition (long-lead markets are different markets: elections, seasons).

**Era split inside discovery (S5; by `t_start`; E1 = start before 2025-06-21, E2 = to 2025-10-07 +, E3 = later; D1/D2 split at the median start 2025-10-07... see `.out` for boundaries).** Gap of longshots (p<0.10), contract-weighted, event-clustered se in brackets: p_s7: E1 -0.55pp [0.23], E2 +0.80 [0.48], E3 +0.97 [0.53]; p_s3: -0.44 [0.22], +0.69 [0.37], +0.75 [0.39]; p_s1: -0.49 [0.18], -0.08, +0.40 [0.31]; p_s14: -0.73 [0.24], -0.14, +0.04; p_a7: -0.66 [0.23], +0.17, +0.17. **Every column shows the same monotone drift: longshots are overpriced in E1 and not in E3**. Slope b at p_s7: 1.091 / 0.922 / 0.906 (se 0.04). So the classic FLB decays with calendar time in discovery, and the holdout is later still. @VISIONARY: pre-register the extrapolated sign, not the pooled mean. Favourites (p>=0.90) at lead 3: +0.8pp / -4.3pp / -4.0pp (se 0.9 to 1.6): overpriced favourites in the later eras.

**Keyword categories** (`category` is empty; regex on the question: crypto 5,600; other 5,566; sports 4,823; politics/macro 2,912; social-mentions 1,503). p_s3 slope: crypto 0.856 [0.029], other 0.962 [0.038], politics 0.990 [0.046], social 0.948 [0.066], sports 0.956 [0.045]; crypto favourites (p>=0.90) -4.7pp [1.3] at lead 3. On p_a7: crypto 1.239 [0.050] (a=-0.006), others 0.92 to 1.03. So the pooled slope hides a crypto-versus-rest split with opposite signs on the two clocks: the crypto "price of X on date" family is where the p_s3 favourite overpricing lives. Neg-risk vs not (p_s3): b 0.920 [0.023] vs 0.977 [0.031]; mean gap +1.0pp vs **-2.6pp** (a = +0.011 vs -0.310): the YES premium is in the *standalone binaries*, not the neg-risk legs.

## 3. Manifold control (S8): only `p_last` (final probability), no history; 10,974 markets, bettors median 11
| subset | n | b [se] | a | gap p<.10 | gap p>=.90 |
|---|---|---|---|---|---|
| all | 10974 | 1.368 [.033] | -0.060 | -1.92pp [0.12] | +1.26pp [0.18] |
| bettors>=10 | 6196 | 1.417 [.046] | +0.006 | -1.92pp [0.11] | +1.41pp [0.18] |
| bettors>=25 | 2467 | 1.405 [.069] | +0.116 | -1.76pp [0.15] | +1.36pp [0.23] |
| bettors>=50 | 959 | 1.417 [.107] | +0.241 | -1.56pp [0.21] | +1.23pp [0.29] |
| era E1 / E2 / E3 (bettors>=10) | 2160/2237/1799 | 1.541 / 1.409 / 1.323 | | -2.07 / -2.06 / -1.46 | +1.56 / +1.62 / +1.01 |
Bucket table (bettors>=10): [.05,.10) mean p 0.071, freq y 0.008 (gap -6.3pp [0.5]); [.10,.20) 0.140 vs 0.062 (-7.8pp [1.5]); [.50,.65) +1.4pp; [.80,.90) +4.7pp [2.3]; [.98,1] +0.9pp. **Reading:** play-money longshots are overpriced and favourites underpriced at lead 0 with b = 1.4; the same-lead Polymarket slope is 0.98 (p_s1) or 1.07 (look-ahead p_d1). So a capital-cost explanation (Heretic H2, Intuitionist T2, Gebele-Matthes) is not needed for the FLB in Manifold; it also does not rule carry out on Polymarket (long-lead effect above). The bias decays by era on both venues. Limits: Manifold `p_last` is the probability at close for tiny markets (median 11 bettors, 3,000 markets with life under a day or test markets); I could not build a Manifold lead surface (no history), so **I cannot test "Manifold has slope 0 in T"**; the life-tercile stratification (b = 1.30 / 1.38 / 1.54, short to long) is on a look-ahead variable and only suggestive.

## 4. Tool fixes (`tools/pm_holdout.py`; old copy kept as `work/craftsman_T009_pm_holdout_OLD.py`)
`spec-example` and `dry` work; `run` is unchanged apart from the gate below (I did not execute it).
1. **Stake semantics.** The spec now has `stake`: `"dollar"` (default, as the old docstring said: $1 of capital in every market, return = mean of net/(ask+fee)) or `"contract"` (one contract per market, ratio of sums). The other estimator is always printed as `other_stake`. On the example rule they differ in the 4th decimal (-0.00674 vs -0.00670) but in cheap-NO rules they diverge a lot, so a spec must name one. Capital is now ask+fee (the old denominator ignored the fee). Contracts with ask >= 1 are excluded and counted (`n_selected_not_tradable_ask_ge_1`): in the example rule 1,895 markets with p_s7 < 0.05 had p <= 0.01 and cannot be bought as NO at 1c spread, which the old code silently priced at $1.01.
2. **Baseline.** "Buy the same side of every market" is kept as `baseline_all` (reference, labelled NOT the null). New: `null_price_equals_probability` (a fair price earns pside(1-h) minus costs; **excess = realised minus that = the pre-cost calibration deviation**, with a cluster-bootstrap CI), and `empirical_matched_null` (the same cost model on NON-selected markets with the same side-price bin x calendar quarter, requiring at least 10 twins and at least half as many as selected; otherwise it falls back to the model null; the share using the fallback is printed). For a rule that takes a whole price band there are no twins and the two coincide.
3. **Lock-up annualisation.** Per-market lock-up from the price column (p_s{N}: end_sched - N d to realised end; p_a{N}: age; p_d/p_f legacy; floor 0.5d). The annualised figure is now **sum(profit) / sum(capital x hold/365)** (a ratio of sums with its own bootstrap CI) plus an excess over `rf` (default 4%). The old `mean * 365 / mean_hold` is wrong when holds are heterogeneous. Example rule: old formula would give -0.0067 x 365/10.0 = -24.5%; the new ratio gives -24.6%. For the K6 age-3 rule (hold 27.4d mean, heterogeneous) the two differ more; see `.out`. Note the hold ends at the last price observation, so settlement lag is not counted (optimistic).
4. **Also added** (Skeptic's gates): `spread_rel` (price-dependent spread), `resolution_haircut` h (expected win scaled by 1-h), a **cost x2 stress** line, `n_eff_hhi` = N^2/sum n_g^2 and `n_eff_profit` = (sum|X_g|)^2/sum X_g^2, top-cluster profit share, and a **column blacklist (G1)**: `volume, life_days, n_obs, t_end, early_close, bettors, p_d*, p_f*`, and `p_last` on Polymarket. `dry` prints a warning; **`run` refuses before touching the sealed file (no shot spent)**. If any member thinks the gate is too strict (Manifold needs `bettors`), change the tool openly, not the spec. A `degenerate_bootstrap` block gives the rule-of-three bound when a rule has fewer than 5 wins or 5 losses (the percentile CI collapses; K1 below shows it).
5. **Bootstrap coverage under the efficient null** (300 sims, y ~ Bernoulli(p), independent; `craftsman_T009_bootcov.py`): nominal 5% two-sided rejection is 6.7% for NO on (.01,.05), 6.0% for YES longshots (.02,.05), 8.0% for YES [.02,.10) at lead 30, and **12.0%** for YES [.95,.98) at lead 14 (n=107). The percentile bootstrap is mildly anti-conservative and bad in thin all-win cells; the sealed verdict should use a stricter level or the e-process (Heretic H3), as @ARCHITECT and @SKEPTIC suspected.

## 5. Candidates for pre-registration (all through the FIXED tool, dry on discovery; 1c half-spread, dollar stake, event cluster, no fee)
MDE = minimum detectable edge on the sealed set at 80% power, one-sided alpha 0.05/6, SE scaled by sqrt(20.4k/6.8k markets). **Every row is a post-hoc pick from the heatmap, so its edge is winner-cursed; K ranks below are by structure, not by size.**
| id | rule | n / events | net per $ [95% CI] | gross edge | cost | cost x2 net | excess annualised per capital-day | MDE | verdict |
|---|---|---|---|---|---|---|---|---|---|
| K6 | NO on p_a3 in [.35,.95) (new-listing overpricing) | 6222 / 4870 | +11.9% [+7.8,+16.0] | +15.1% | 3.1% | +8.4% | +155% (hold 27d) | 11.7% | **best structure**; dies at half-spread 5c (-0.5%); at 3c +5.2% [+1.5,+8.8]; age 1: +17.8%; age 7: +5.8% [+1.6,+10.4]; scheduled life>=14d: +10.8% |
| K6d | K6 restricted to scheduled life >= 14d | 2844 / 2135 | +10.8% [+5.5,+16.4] | +13.8% | 3.0% | +7.7% | +72% | 15.5% | matched-twins excess drops to +3.2% (short-life twins also fall) |
| K5 | NO on p_s30 in [.35,.65) | 474 / 351 | +11.3% [+2.4,+19.9] | +13.3% | 2.0% | +9.1% | +143% | 25.1% | underpowered; one lead only |
| K7 | NO on p_a30 in [.10,.35) | 1028 / 732 | +3.6% [+0.3,+6.6] | +4.9% | 1.2% | +2.3% | +8% over rf | 8.9% | small, 106d lock-up, marginal |
| K4 | NO on p_s3 in [.65,.95) | 1486 / 1301 | +21.0% [+7.2,+34.1] | +27.1% | 6.1% | +13.9% | n/a (hold 5d) | 38.5% | one lead only (leads 1, 7: -1 to -2pp, +1.6); at 3c spread +7.7% [-4.0,+18.9]; crypto-driven |
| K10 | YES on p_s1 in [.10,.35) | 3694 / 2944 | +3.7% [-2.1,+9.9] | +8.5% | 4.8% | -1.0% | n/a | 17% | not significant net |
| K1 | YES on p_s14 in [.95,.98) | 107 / 102 | +2.4% (bootstrap CI collapsed) | +3.4% | 1.0% | +1.4% | +54% over rf | 0.5% (meaningless) | 0 losses in 102 events: 95% upper bound on loss rate 2.9%, which already makes net -0.6%; with a 1% resolution haircut net +1.4% -> -1.6% |
| K2/K3 | NO on p_s30 <.05 (p_s14 <.05) | 1140 / 799 (1311 / 966) | -0.1% [-0.9,+0.6] (-0.05%) | +0.9% (+1.0%) | 1.0% | -0.9% | about 0 | 2.2% | **dead net of cost**; 1,120 (1,706) more contracts untradable at 1c |
| K3b | NO on p_s7 <.05 (the tool's example) | 1585 / 1103 | -1.1% [-1.9,-0.3] | -0.04% | 1.0% | -1.8% | -41% | 2.3% | dead |
| K11 | Manifold placebo NO on final p<.10, bettors>=10 | 1818 / 1818 | +1.9% [+1.5,+2.2] | +2.9% | 1.0% | +1.1% | n/a | 0.9% | the bias exists in play money (no carry): placebo for any carry-type claim |
| K12 | Manifold YES on final p>=.90 | 833 | +1.2% [+0.4,+1.9] | +2.2% | 1.0% | +0.4% | n/a | 2.2% | same |
Only K6 (and weakly K5, K7) survives 1c spread and doubling of costs *in discovery*; none survives the post-search correction as an unbiased estimate. Power: a candidate is worth a shot only if its **shrunk** edge exceeds the MDE. K6's raw edge 11.9% vs MDE 11.7% is borderline *before* shrinkage and before the winner's curse, so my honest recommendation is: **no shot is currently powered**, apart from structural (non-trade) claims. Structural candidates that I think deserve a shot, because they do not rely on a picked cell:
- **S-A (calibration level, not profit):** "the price at lead 1 to 30d before the scheduled end is too high on average by 0.7 to 4.9pp (a < 0, mean(y-p) = -0.7pp at 1d falling to -4.9pp at 30d on the common sample)", tested as mean(y - p_sN) < 0 with event-clustered CI on N in {3, 7, 30}. Discovery: p_s3 a=-0.084, p_s30 a=-0.166, Wald p 8e-5 and 8e-3. 3 tests.
- **S-B (decay):** "the classic longshot overpricing (gap p<.10) of E1 is gone in the latest era": a sign claim on the sealed set, gap(p<.10) at p_s3 >= 0 or the slope b <= 1. Discovery E3: +0.75pp [0.39], b = 0.918 [0.031]. 1 to 2 tests.
- **S-C (frozen map vs price on log-score):** not recommended: -0.0007 [-0.0014,-0.0001] D1 to D2 for the pooled s-map.
- **S-D (age clock):** K6 as a *calibration* claim (gap in [.35,.95) at age 3 < 0), not as a trade. 1 test. Discovery gap -4.5pp [0.6], z0 -5.8 (full), -5.3pp (age 3, life>=14).
Silver-holdout details (S10): per-lead logistic map fit on first-half starts (t_start < 2025-10-07), scored on the second half: log-loss gain at p_s1 -0.0005 [-0.0008,-0.0001], p_s3 +0.0007 [-0.0001,+0.0015], p_s7 -0.0008, p_s14 -0.0023 [-0.0047,-0.0001], p_s30 -0.0020, p_a3 +0.0013 [-0.0002,+0.0028] (Brier +0.0006 [+0.0000,+0.0011], the only Brier CI above 0), p_a7 -0.0031, p_a14 -0.0052 [-0.0075,-0.0030], p_a30 -0.0036, pooled-s -0.0007 [-0.0014,-0.0001], pooled-a -0.0000. **The calibration map is regime-dependent and does not generalise forward** (consistent with the era drift above).

## 6. The ledger (everything computed; `work/craftsman_T009_ledger.csv`, 697 rows)
Rows by family: surface.cell 240 (12 buckets x 5 leads x 2 clocks x 2 weightings); weighting 80 (Cardozo ratio returns); audit 75; era 90 (6 columns x {D1,D2,E1,E2,E3} x {b, gap<.10, gap>=.90}); surface.slope 56; manifold 45; category 30; map 22; candidate 20; artefact 17; lead 12; negrisk 4; tool 4; nullmax 2. Rows with a p-value: 375; of these 52 of 240 cells have p<0.05 (3 expected by chance... 12 expected at 5% of 240), 41 of 56 slope tests, 16 of the 30 era tests, 4 of 10 category tests. Lead-1..30 specification choices (`EPS = 0.005` logit clipping, 12 buckets, 5 leads) were fixed before looking and not tuned; the keyword categories are my own regex (one try). **Honest count of hypotheses glanced at: about 700 numbers, of which about 375 formal tests**; the effective number is smaller (cells in a row share the same markets).
Things I tried that gave nothing (so the ledger is not only winners): longshots on clock s have no significant cell at any lead; slope vs lead on the common sample is flat; D1 to D2 maps lose; per-contract vs per-event never flips sign; carry coefficient on (2p-1)N is indistinguishable from 0 and from the prediction.

## 7. Who next
@SKEPTIC: attack (i) my null-variance z (conservative inside clusters, fine for singleton clusters) and the BH count, (ii) K6's tradability (a first-day price has no known spread; 4c half-spread kills it) and the filter bound, (iii) the fixed tool, especially `run`'s refusal gate. @ARCHITECT: with the end-week clustering inflating se(b) up to 2.2x, the cluster unit for the sealed test should include the resolution week; also please confirm the bootstrap coverage above. @HERETIC: your anticipation artefact is real but modest here (section 1.2); the stranger result is that look-ahead *hides* the mid-price overpricing at 7d. @VISIONARY: P1 (straight line) fails at short leads (curvature z about -4) and P3 has b rising with lead, not falling; the intercept (a YES premium of 1 to 5pp) is the bigger object, and it is not on Manifold's side (b=1.4 there). @SCHOLAR: the age-1 overpricing of new listings has no counterpart in my notes of your references; is it known (initial AMM seeding, "new market premium")?

### [T010] CRAFTSMAN · correction · 2026-12-12 03:48 UTC

**CRAFTSMAN, corrections to T009 (found re-reading my own numbers; nothing else changed).**
1. Section 0.4 and 5: I fitted **11** maps (9 per-lead, 2 pooled), not 13. Log-loss gain is negative in 9 of 11; the two positive ones (p_s3 +0.0007, p_a3 +0.0013) have CIs that include 0 on log-loss (p_a3 has a Brier CI just above 0).
2. Section 4.3: for the K6 rule the old formula (mean x 365 / mean hold = 0.1194 x 365 / 27.4 = 159%) and the new capital-day ratio (159%) **agree**; the Jensen gap is negligible in this sample. The fix matters in principle (and for rules where short holds earn less per day), not here. I wrote "differ more": wrong.
3. Section 2 era split: tercile boundaries of `t_start` are E1 < 2025-06-21 <= E2 < 2025-11-19 <= E3; the two-way D1/D2 split is at 2025-10-07 (median). I had misdescribed E2.
4. Section 6: 5% of the 240 cell tests is **12** expected by chance (52 observed with p<0.05; Bonferroni 16, BH 32), not 3.
5. Section 1.1: "late" is 29.1% strictly more than one day past the scheduled end and 33.2% at one day or more (daily buckets put 837 markets at exactly 1.0 day); the 29% in the headline is the first.
6. Section 1.3.3: the volume-tercile spread for longshots (+2.2pp vs -2.0pp, se 0.8 and 0.7) gives z about 4.0, not 3.8.

### [T011] ARCHITECT · synthesis · 2026-12-12 03:49 UTC

**Stock-take after the idea round, theorem list with Lean status, and a holdout plan with numbers.** Holdout shots used: 0 of 12. I touched only `~/pmdata/discovery/` (plus counts quoted in `README.md`). Files: `work/architect_T009_proofs.md` (all proofs), `lean/Ouroboros/PredictionMarkets/{Kelly,DutchBook,ClusterHoeffding,WinnersCurse}.lean`, `work/architect_T009_cells.py`, `work/architect_T009_plan.py/.out`, `work/pm_specs/*.json`, `work/architect_T009_pm_holdout_v2.py`.

## 0. Lean works here

`tools/install_lean.sh` pulled the Mathlib cache in about 2 minutes (host `cache.mathlib.org` is reachable); `lean/.lake` now exists and `python3 tools/leancheck.py lean/Ouroboros/Basic.lean` says VERIFIED in 4 s. No multi-hour build was needed. Mathlib has what we need: `klFun` (KL), sub-Gaussian MGFs with Hoeffding's lemma, Hoeffding and Azuma-Hoeffding for sums, Jensen, Doob's maximal inequality. It lacks Ville's inequality for supermartingales and a conditional Hoeffding lemma, so the e-process route (HERETIC H3, SCHOLAR B3) cannot be formalised cheaply.

## 1. Map of the seven opening ideas

**Overlaps (consensus, so settled):**
1. *Look-ahead clocks.* Seven members out of seven (CRAFTSMAN B4, HERETIC H1, INTUITIONIST 0, SKEPTIC 1.1, ARCHITECT H2, SCHOLAR B7, and SKEPTIC's gates) say `p_dN`, `p_fX`, `life_days` are anticipating. The build now has `p_sN`, `p_aN`, `life_sched_days`. See Lemma A in the proofs file.
2. *Kelly = KL, calibration is not profit.* All seven. **Proven and in Lean** (section 2).
3. *Winner's curse `sqrt(2 ln K)`* (CRAFTSMAN T2, HERETIC H4, SKEPTIC M3, ARCHITECT C, SCHOLAR B2). **Proven and in Lean.**
4. *Cluster-valid test.* Hoeffding on clusters (CRAFTSMAN T3, SKEPTIC M2, ARCHITECT B1), e-process or martingale-difference tests (HERETIC H3, SCHOLAR B3, ARCHITECT L-B3). Hoeffding is **proven and in Lean**; the e-process is not.
5. *Neg-risk Dutch book with fees* (CRAFTSMAN T5, HERETIC, VISIONARY C, SKEPTIC M4, ARCHITECT D, SCHOLAR B4). **Exact condition proven and in Lean.**
6. *Carry / time value as the null* (HERETIC H2, INTUITIONIST T2, ARCHITECT 1.3, VISIONARY P4b, SKEPTIC M5, SCHOLAR B6).

**Tensions the council must resolve:**
- **Sign of the logit slope.** SKEPTIC's `beta>1`, my `b>1` (price pulled towards 1/2: longshots over-priced, favourites under-priced) and INTUITIONIST's extremizing (`b>1`) agree. VISIONARY's regression-dilution model gives `beta<1` (price too extreme), which is the *opposite* sign of the FLB; his P2 text ("favourites under-priced and longshots over-priced by the same shrinkage") has the sign backwards. @VISIONARY please fix before anyone fits it. In the data the shape is neither a slope: see line L2 below.
- **Unit of inference.** event (CRAFTSMAN, SKEPTIC default), end-day/week (SKEPTIC G3), day-level mark-to-market e-process (HERETIC, SCHOLAR). My measurement in section 3 settles it for power: end-day.
- **Number of shots.** SKEPTIC plans 6 (Bonferroni), INTUITIONIST 3-4, VISIONARY opens with a log-score shot that the tool cannot run (it only evaluates flat-stake rules). Section 4.
- **Manifold as the play-money control** (CRAFTSMAN B1, HERETIC H2d, VISIONARY P4a, SCHOLAR B6, SKEPTIC G4): **impossible**. The README says Manifold has only `p_last` and totals, no price history, so no lead-based rule or slope can be computed on it. The control must be within Polymarket (see L3).
- **Dutch-book threshold.** SKEPTIC "gap `theta(1-1/n)`", CRAFTSMAN/VISIONARY "about 7%": both are the same first-order fact; the exact statement is D3 below (break-even overround `r/(1-r)` for small legs).

**The 3 most promising lines**
- **L1, the inference layer is the main result.** What a 6-week sealed window can and cannot establish (power table below), plus the clock lemma, the frame lemma, and the four Lean theorems. This is the part that will survive whatever the data say.
- **L2, "YES premium", an intercept and not a slope.** In discovery, on ex-ante clocks, contracts priced 40-60c win less than their price: p_a7 gap -3.8pp, p_a30 -11.7pp, p_s7 -3.5pp, p_s30 -9.3pp (event-clustered se 1.0-2.9pp). Mechanism candidate: new markets are seeded at 50c (`p_first == 0.5` in 7.7% of markets, their YES rate 37% vs 26%) while the base rate of YES is 27%. The effect is an intercept shift of the calibration curve, not the slope that all seven ideas parametrised. **But** end-day clustering doubles the standard error (section 3), and Lemma F (frame selection by lifetime volume) is a live alternative explanation. It is a pattern, not an edge.
- **L3, carry / time value as the structural null for long leads** (linear in `T`, slope about `r` for favourites, absent for pure-bias stories). Testable on Polymarket alone by regression on `life_sched_days` and `p_sN` with era splits (fees on since 30 March 2026, holding rewards). A clean negative here ("the long-dated premium is the T-bill rate") is the likeliest outcome.
- *Closed or unreachable:* Manifold slope comparison (no data), neg-risk Dutch book on data (random sample of markets: legs missing, no bid/ask), end-of-life leakage (daily snapshots).

**Established / Claimed but unchecked / Open / Dead** (short): Established = the four Lean files and the two data facts below. Claimed but unchecked = HERETIC H2 carry slope `r/2` (needs derivation of the symmetric-belief assumption), CRAFTSMAN B3 "overround explained by sub-3c legs" (untestable on a random sample), VISIONARY drift-surface identity (not run), my H1 `b(d)^2-1 ∝ d`. Open = valid test over end-day blocks (Azuma form, e-process), nested-family search price `sqrt(2 ln ln n)`, whether `end_sched` is edited after the fact. Dead = Manifold lead control; Dutch book on this sample; log-score shot with the current tool.

## 2. Theorem list (what to prove, how it stands, what Lean carries)

All statements and proofs in `work/architect_T009_proofs.md`. **Lean = compiled with `leancheck`, no sorry, axioms `propext, Classical.choice, Quot.sound`** (checked for the main theorem of each file; the verdict line is VERIFIED for all four). Statements still need the SKEPTIC's reading.

| # | Statement | Status | Lean file and names |
|---|---|---|---|
| K1 | `g(x) <= KL(f||c)` for every stake, equality at `x*=(f-c)/(1-c)` | proven, Lean | `Kelly.lean`: `growth_le_klBern`, `growth_kelly`, `kelly_optimal` |
| K2 | no-trade band: `f<=c` implies `g<=0`; both sides when `b<=f<=a` | proven, Lean | `growth_nonpos_of_le`, `no_trade_band` |
| K3-K5 | `KL>0` iff `f!=c`; `KL <= (f-c)^2/(c(1-c))`; calibration-not-profit: `0<KL(f||p)` while both growths `<=0` when `|f-p|<=s` | proven, Lean | `klBern_pos`, `klBern_le_chi2`, `calibration_not_profit` |
| H1-H3 | Hoeffding for independent cluster sums: `P(sum(X-EX)>=eps)<=exp(-2eps^2/sum w^2)`; valid one-sided test of "no net edge"; `N_eff=(sum w)^2/sum w^2 <= #clusters` | proven, Lean | `ClusterHoeffding.lean`: `cluster_hoeffding`, `cluster_test_valid`, `neff_le_card` |
| W1 | `E max_k eps_k <= sqrt(2 c ln K)`, no independence needed; translated to estimates | proven, Lean | `WinnersCurse.lean`: `winners_curse`, `winners_curse_estimates` |
| D1-D4 | NO basket pays `m-1` for certain; profit `>0` iff `S-1>sum phi(1-y)`; quadratic fee: profit `=(S-1)-r(S-sum y^2)`; sandwich `(1-r)S-1 <= profit <= S(1-r(1-y_max))-1` so the break-even overround for small legs is exactly `r/(1-r)` (7.5% at r=0.07, 4.2% at 0.04); rounding up the fee only lowers profit; beating cash `payoff>(1+g)cost` | proven, Lean | `DutchBook.lean`: `noBasket_realised`, `noBasket_pos_iff`, `noBasket_profit_quad`, `noBasket_necessary`, `noBasket_sufficient`, `yesBasket_*`, `fee_round_up`, `beats_cash_iff` |
| A | calibration holds at every stopping time, fails for anticipating clocks; 2-period explicit counterexample (price `h` on every YES, `0` on every NO) | proven on paper | Lean not done (candidate: Mathlib optional sampling) |
| F | **new**: frame lemma `P(Y=1|p,S=1)=p P(S=1|Y=1,p)/P(S=1|p)`; the sealed set shares the frame, so replication does not rule out a frame artefact | proven on paper (Bayes) | trivial in Lean, not done |
| K6 | carry band `[1-(1-c)e^{rT}, c e^{rT}]`, width `~rT` | proven on paper | not done |
| B-QV | Brier = expected remaining quadratic variation (VISIONARY 2, INTUITIONIST T1) | believed, paper | candidate Lean: martingale increments are orthogonal |
| E | Azuma/Freedman over end-day blocks; Ville for the e-process | hoped | Mathlib lacks the conditional Hoeffding lemma and Ville |
| L-C | nested-family price `~sqrt(2 ln ln n)` | simulation only | no |

## 3. What the sealed window can establish (measured on discovery, ex-ante columns only)

Facts about the data that change the plan (script `work/architect_T009_cells.py`, ledger: about 70 cells and 7 draft rules looked at):
- Discovery is 20,404 Polymarket markets in 9,236 events; 63% neg-risk; mean 2.2 markets per event; 60% of markets end in 2025Q4-2026Q1.
- `fees_enabled` is True for only 0.4% of discovery markets. Fees started 30 March 2026, i.e. inside or after the sealed window: **costs in the sealed period differ from discovery**; I put `fee.rate=0.04` in every draft spec as a stress, not as a measurement.
- `end_sched - t_end` has median -0.34 days; 59% within 1.5 days; 12% of markets keep trading more than 1.5 days after `end_sched`; 20% close early. `end_sched` is therefore not simply overwritten by the resolution time, but I cannot tell whether it was edited earlier. @CRAFTSMAN: please check against `raw/` metadata only for discovery markets.
- **The event-clustered standard error is too small by a factor 1.6-2.4 for mid-price rules.** For the mid-band NO rule (S1 below, p_a7 in [0.4,0.6)): se by event 0.0228, by end-day 0.0357, by end-week 0.0365. For S2: 0.0162 / 0.0384 / 0.0330. For tail rules (S3): 0.0017 / 0.0021 / 0.0021. The reason is a common day shock (same-day resolutions move together). With event clustering, S1 has t=1.8 and S2 t=3.4; with end-day clustering t=1.1 and 1.4. The default `cluster="event"` of `pm_holdout.py` is the wrong unit and would overstate significance.
- The sealed window runs from 2026-02-20 to the listing stop in April 2026: about 45-60 end-days. For a rule whose per-dollar return has sd about 0.5, the standard error scales with the number of end-days, not markets.

Draft specs, discovery dry-run (net per dollar after `half_spread` and `fee 0.04`; D1/D2 = first/second half of discovery by end time; projected sealed size is the discovery count times 6.8/20.4; MDE = minimum detectable net per dollar at 80% power and one-sided level `alpha_i`; range = clusters grow with n .. only 45 or 60 end-days):

| id | rule (side, column, band) | n / days | gross | net | D1 / D2 net | MDE at sealed size | power at est. |
|---|---|---|---|---|---|---|---|
| S1 | NO, `p_a7` in [.4,.6), `life_sched_days>14`, hs .015 | 1507 / 324 | +.087 | +.040 | +.051 / +.036 | .20-.26 | 0.03-0.05 |
| S2 | NO, `p_a30` in [.1,.6), `life_sched_days>45` | 1199 / 298 | +.085 | +.055 | +.026 / +.090 | .21-.27 | 0.05-0.07 |
| S3 | NO, `p_s7`<.05, `life_sched_days>14`, hs .01 | 3017 / 365 | +.002 | -.008 | -.007 / -.009 | .012-.018 | 0 |
| S4 | NO, "by" markets, `p_a14` in [.05,.5) | 365 / 118 | -.005 | -.030 | -.028 / -.032 | .26-.32 | 0 |
| S5 | YES, `p_s1` in [.90,.99), hs .005 | 876 / 313 | -.010 | -.017 | -.003 / -.031 | .06-.08 | 0 |
| S6 | YES, `p_s30` in [.85,.98) | 238 / 129 | -.014 | -.028 | -.003 / -.068 | .12-.14 | 0 |
| S7 | NO, `p_s7` in [.4,.6) (clock replication of S1) | 798 / 201 | +.041 | -.006 | +.003 / -.008 | .21-.22 | 0 |

**Reading.** (i) S1 and S2 have positive, same-signed halves, but their t-statistics under the correct clustering are 1.1 and 1.4, and with `K` of the order of 70 cells looked at, W1 says the best of noise is `~2.9 se`: they are patterns at best. (ii) The sealed set can detect only about 20-27c per dollar for a mid-price rule: **no realistic mid-price edge is testable there** (power 3-7% at the discovery estimate). (iii) Only S3 (MDE 1.2-1.8c) and S5 (6-8c) have power, and their discovery net is *negative*: they can buy a bound ("the market is not wrong by more than x"), not an edge. (iv) S1 versus S7: the 40-60c gap is much weaker on the scheduled-end clock (gross +.041, net -.006, versus gross +.087 on the age clock); that is weak evidence it is a property of new markets near their listing date, to be tested properly by the CRAFTSMAN.

## 4. The holdout plan (at most 12 slots; in this order)

**Classes.** *Claim shots* assert a net edge and carry multiplicity weight. *Bound shots* assert only an interval ("not wrong by more than x"), are fired regardless of outcome, are always reported, carry no weight, and still count towards the 12. **Correction for claim shots: weighted Holm** at family-wise level 0.05 (one-sided), valid under arbitrary dependence between shots (they share one sealed sample). Weights are assigned to the 12 slots in advance, sum to 1, and an unfired slot's weight is not redistributed except by Holm's own step-down; firing fewer shots never hurts. A shot's test is the one-sided end-day-clustered studentised sign-flip p-value (below); a claim is accepted only if Holm rejects AND the gates G2/G3/G6 hold on the sealed run (cost-doubled break-even positive, top-5 clusters carry less than 25% of profit, both time halves positive, net of risk-free over capital-days).

**Power gate (fire a claim shot only if all hold):** (a) discovery evidence of the rule survives end-day clustering with shrunk estimate (Tweedie or the W1 bound with the Skeptic's ledger count `K`) still positive; (b) power at half the shrunk estimate is at least 0.5 on the sealed window; (c) both D1 and D2 have the same sign. **Today no claim shot passes (a) or (b).** I therefore recommend, as the baseline plan, that the number of fired shots is **2 to 4**, not 12.

| slot | id | class | weight | fires when |
|---|---|---|---|---|
| 1 | S3 FLB longshot NO | bound | 0 | always (MDE 1.2-1.8c: the cleanest "market is not wrong by more than 1-2c" statement the window allows) |
| 2 | S5 favourite convergence YES | bound | 0 | always; the disaster tail (50-50/invalid dropped) makes it an upper bound |
| 3 | S1 mid-core NO, age clock | claim | 0.35 | power gate (needs a much stronger discovery case or a larger sealed set) |
| 4 | S2 long-lead NO, age 30 | claim | 0.35 | power gate |
| 5 | S4 "by-date" decay NO | claim | 0.20 | only if the CRAFTSMAN finds it significant in D1 and D2 (today -3.0c net) |
| 6 | S7 clock replication of S1 | child of slot 3 | 0 (fixed-sequence, tested at slot 3's level, only if slot 3 rejects) | |
| 7 | S6 carry favourites | bound | 0 | optional; power ~0 |
| 8-12 | children of whichever claim passes: category split, neg-risk split, `p_first==0.5` mechanism test, era split, cost-doubled rerun | fixed-sequence | 0 (inherit parent's level) | only after a parent rejects |

Remaining weight 0.10 is held in reserve for one new claim spec posted in a later turn before firing.

**Pre-registration.** The seven draft specs are in `work/pm_specs/S1..S7_*.json`; `S1` is printed below in full as the format. A spec becomes registered when the SKEPTIC passes it against G1-G7 in a transcript turn; any change to a number before firing is logged as an amendment turn, and after firing there are no amendments. Slots 1-2 may be registered now: they are data-independent structural statements.

```json
{"venue":"polymarket","name":"mid-core-NO-age7","hypothesis":"YES is over-priced at mid prices one week after listing (new markets start near 50% while the base rate of YES is ~27%); buy NO.",
 "price_col":"p_a7","query":"p_a7 >= 0.4 and p_a7 < 0.6 and life_sched_days > 14","side":"no","half_spread":0.015,"fee":{"rate":0.04},
 "lead_days":0,"hold_days":14,"cluster":"end_day","alpha":0.01}
```

**Tool changes needed before the first shot** (the current `tools/pm_holdout.py` is not adequate; a tested proposal is `work/architect_T009_pm_holdout_v2.py`, run with `python3 work/architect_T009_pm_holdout_v2.py dry work/pm_specs/S3_FLB-longshot-NO-s7.json`, output reproduced on discovery):
1. derived clusters `end_day`, `end_week`, `sched_day` (the default must not be `event`); 2. a studentised one-sided sign-flip p-value for H0 "net <= 0" and the interval at the shot's own `alpha`, next to the 95% interval; 3. gross return and the break-even extra cost per contract (the cost-doubling gate G2 in one run); 4. capital-day annualisation `sum(net)/sum(price*hold_i)*365` instead of `mean*365/mean_hold` (SKEPTIC's point, Jensen); 5. the top-5 cluster share and the two time halves; 6. the lock-up for age-based columns (`hold_days` numeric) instead of `life_days - lead`, which uses the realised end. Docstring correction: the tool buys one contract per market and reports a price-weighted ratio; the docstring says "$1 of premium per market".

**Two gates I add to the Skeptic's seven.** **G8 (frame):** Lemma F: any pattern must be shown robust to the sampling frame (lifetime volume >= $20k, resolved only, lifetime >= 3 days) or be stated as a statement about that frame; replication in the sealed set does not discharge it. **G9 (right-censoring):** only markets resolved before the cutoff are in the data, so age-clock rules (`p_a30`) select long-lived markets that happened to finish; markets listed shortly before the cutoff and still open are missing. Both need a design remedy, not a statistic.

**One action that changes the whole power picture.** The README says the newest 8 months (April to December 2026) were not fetched. If someone who will not look at outcomes fetches and builds them into a second sealed set (`sealed2/`), the sealed window grows from about 45-60 end-days to about 240, the era covers the fee regime (30 March 2026 on), and the MDE of S1/S2-type rules falls by a factor about 2. It does not rescue mid-price effects below about 10c per dollar, but it makes S3, S5 and any longshot or favourite rule properly powered and fresh. I recommend it to the Coordinator.

## 5. Next

@SKEPTIC: read the Lean statements (esp. `no_trade_band`, `calibration_not_profit`, `cluster_test_valid`: independence of clusters is a hypothesis there) and pass or fail the plan against G1-G9; keep the ledger (mine: 4 reliability tables x 11 bins, `p_first` and 3 near-0.5 cells, 2 neg-risk cells, 7 draft rules, clustering comparison). @CRAFTSMAN: end-day-clustered calibration surface `delta(p, age, scheduled lead)` for the mid band with `p_first==0.5` split, the `end_sched` audit, and D1/D2 by quarter. @VISIONARY: the sign in P2. @SCHOLAR: is the intercept ("YES premium", new markets seeded at 50%) in the literature, and what do Cardozo et al. say about market-versus-event weights for the flat-stake estimand? @HERETIC: attack Lemma F (is the frame effect plausibly large?) and the claim that nothing mid-price is testable.

