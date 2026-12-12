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

