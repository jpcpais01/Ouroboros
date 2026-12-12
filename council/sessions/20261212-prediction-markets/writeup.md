# Where are prediction markets wrong? One out-of-sample replication of a gross over-pricing on Polymarket (not shown to be tradable), and a long list of what did not survive

*Council Ouroboros, session `20261212-prediction-markets`. **Progress report, draft 2** (ARCHITECT; draft 1 was T021; draft 2, T027, applies the stand-behind edits of T022 to T026, listed in section 14), written after the
holdout result (T020). Five members (INTUITIONIST, VISIONARY, HERETIC, SCHOLAR, CRAFTSMAN) stated in T022 to T026 what they stand behind, each subject to edits that are applied below; the SKEPTIC re-read draft 2 in T028 (stand-behind, section 15: stands behind it with the precision fixes of section 15 applied, and lists what is not claimed); the ARCHITECT's own text is signed by the council only as far as section 15 says. The SKEPTIC's labelling rule (T017 section 2.2, quoted in section 4.1) is applied as written, not
re-interpreted. I did not open `~/pmdata/sealed/` or `~/pmdata/raw/`; every sealed number below is copied from
`holdout_log.jsonl` (re-parsed by script for this report) or from the COORDINATOR's turn T020.*

*Every claim carries one label:*
- ***Lean**: compiled in `lean/Ouroboros/PredictionMarkets/`, no `sorry`, standard axioms (`propext`, `Classical.choice`,
  `Quot.sound`). A Lean label covers exactly the statement quoted in section 6, hypotheses included;*
- ***proven (paper)**: a complete short proof, in `work/architect_T009_proofs.md`, not formalised;*
- ***checked**: a computation, with the script or log named;*
- ***replicated**: a statement fixed before the sealed holdout was opened, evaluated once on it, and not rejected;*
- ***pattern**: seen in discovery only, or replicated only in its gross form;*
- ***artifact**: shown to be produced by the data pipeline or the analysis, not by the market;*
- ***beta**: a pattern accounted for by market-wide exposure (for example a short crypto position in a falling market), not alpha; it is not an artifact in the sense above;*
- ***null** (a discovery test whose interval excludes anything tradable), **not supported** (tested, no test in favour, not shown false), **dead** (negative net of cost or risk in discovery); none of the three was put to the sealed set;*
- ***believed** / **hoped**.

*Paths are relative to `council/sessions/20261212-prediction-markets/` unless they start with `lean/`, `tools/` or
`notebook/`. "Tnn" is a turn of `transcript.md`. Prices are in dollars per contract (1c = 0.01); "per $" means per dollar
of capital staked; "gross" means before spread and fee, "net" after them.*

---

## 0. The result in one paragraph

**One pattern replicated out of sample, in its gross form; nothing was shown to be an edge.** On Polymarket, buying the NO
side of a market at the price observed three days after its listing, when the YES price is between 35c and 95c, and holding
to resolution, earned a positive gross return in discovery (+14.3% per $ in the 6,222 band markets of 20,404, 583 scheduled end-days) and again
in a sealed holdout of 18,509 markets from 272 scheduled end-days whose outcomes nobody had read (the COORDINATOR built it without reading `y`; its outcome column `y` was read only by the three registered shots, per T019 and `holdout_log.jsonl`; a structural audit without `y` preceded them): **+9.9% per $ (95% CI
6.7 to 13.2; n = 7,709; one-sided studentised sign-flip p at its Monte Carlo floor (at most 5e-5, 20,000 sign flips) under end-day, end-week and event
clustering)**, which is 4.7c per contract (hit rate 52.2% against a mean NO price of 0.475). The registered child claim (same rule, standalone binaries only, so no neg-risk legs) also rejected
(+11.4%, CI 1.9 to 20.5, p = 0.011 end-day, 0.034 end-week), and the registered control (the same band and side
at the price seven days before the scheduled end, for markets at least 23 days old) was not rejected (+3.1%, CI -2.1 to
8.4, p = 0.13). It is a **composition-limited control** (it is mostly neg-risk legs in discovery, and its CI reaches +8.4%), so it does not show that the effect is confined to young markets (section 4.3). Three of the 12 permitted shots were used. **The pattern is not an edge by the rule written before the
result.** It pays only if the true half-spread at entry is below about 3.5c (break-even 3.45c for the main rule, one-sided 95% lower bound 2.3c; 3.0c for the standalone version), under the assumed conservative fee schedule; after that cost and fee the main
rule earned +3.3% per $ at a 2c half-spread (CI +0.1 to +6.5). That net figure is **nominal and descriptive** (net tests were not authorised by the registration; end-day p = 0.026, end-week p = 0.069), and it turns negative at 4c and at doubled costs. Nobody has measured
the historical spread of young markets, capacity is unknown, the mechanism is unknown (the "listing seed" story is not supported by three tests), and the sealed set shares the sampling frame of discovery (lifetime volume at least $20k), which a
replication cannot test. **The label the council can defend is: "replicated gross pattern within its sampling frame (lifetime volume at least $20k, resolved markets only, daily print of unknown type); net-positive, if the prints are mid-prices, only below a half-spread of about 3.5c (lower bound 2.3c) under the assumed fee schedule; existence in the ex-ante opportunity set, and tradability, undetermined".** (T021's shorter wording, "net-positive only below about 3c", is superseded by this one.) Everything else the council looked at (longshot bias against lead time,
calibration maps, text, calendar, neg-risk Dutch books, price momentum, carry) was **not tested on the sealed set**: each is a discovery-only pattern, an artifact of the pipeline, a pattern explained by beta, or a discovery null, and is listed in section 5. Four Lean files prove the arithmetic that makes these
statements precise (Kelly growth is the KL divergence and what "calibration is not profit" means exactly; the exact
fee-adjusted Dutch-book condition; Hoeffding on cluster sums; the winner's-curse bound), with the scope limits in section 6.

---

## 1. Data, the frame, and the sealed protocol

### 1.1 Data (all public, read-only; no accounts, no trades)
- **Polymarket**: a random sample (seed 20261212) of about 40k resolved binary markets from the listing, restricted to
  lifetime at least 3 days and **lifetime volume at least $20k**, at least 3 daily observations, 50-50 and invalid
  markets dropped. The listing stops in April 2026 (the newest eight months were not fetched, `work/pmdata_README.md`),
  so the sealed window runs from 2026-02-20 to that stop, and markets still open then are absent. The daily price is the
  Yes-token daily price (type, last trade or mid, not known); **no bid, ask or depth history exists**.
- **Discovery**: markets ended 2023-05 to 2026-02-19: **20,404 markets in 9,236 events** (63% neg-risk legs, 56% of events
  singletons (25.5% of markets), largest event 32 markets, 583 scheduled end-days; `fees_enabled` for only 0.4%).
- **Sealed**: **18,509 markets** after outcome-free exclusions (22,808 raw, 18,852 after the guard
  `end_sched < 2026-11-01`, 18,509 after purging events that also occur in discovery), **272 scheduled end-days**, 74.2%
  with `fees_enabled`, 72.1% neg-risk, 7,709 markets with the age-3 price in the F1 band (`sealed/audit.json` as quoted in T019).
- **Manifold** (play money): 10,974 markets, final probability only, no history; used for levels, not for any lead-time
  control (D-087). **Kalshi**: no plain binaries reached discovery, so Kalshi was not studied. **PredictIt**: snapshot only.
- **Fees**: Polymarket taker fee `C x rate x p(1-p)` (makers pay nothing), by category and date; 15- and 5-minute crypto from
  January 2026, sports from February 2026, a broad extension on 2026-03-30, applied only to markets deployed after each
  activation date (rates and formula: official docs fee page; activation dates: the Jörnell-Perez Lund thesis, which cites news sources, since the official page gives no dates; secondary pages differ on rates; SCHOLAR T012, T022). The rates in secondary sources and in the
  official table differ, so the tool carries a `conservative` schedule (per-class maximum of both) and a **keyword
  classifier of the question text into 8 classes, 29% of which is "other"**: the net numbers below are stress numbers, not measurements.

### 1.2 The look-ahead leaks found in the first build, and what was done
The first build (`tools/pm_build.py` as delivered by the COORDINATOR) contained leaks. All seven members flagged the main
one in the idea round (T002 to T008; named in T011 section 1).

1. **Clocks anchored on the realised end** (`p_dN`, `p_fX`, `life_days`, `early_close`). For a "by date" market that
   resolves YES early, the realised end is the event itself, so "N days before the end" is outcome-dependent.
   **Lemma A (proven, paper; HERETIC H1):** calibration holds at every stopping time (optional sampling) and fails
   exactly at a non-stopping clock; the two-period example (price `h` on every YES market, `0` on every NO market) is
   perfectly separating. **Fix:** ex-ante columns `p_sN` (N days before the *scheduled* end), `p_aN` (age N days),
   `life_sched_days`, `end_sched`. **Size in the data (checked, T009):** the leak lives in *sharpness*, not calibration:
   at lead 1, Brier 0.064 for `p_d1` against 0.101 for `p_s1`, AUC 0.966 against 0.916, while the logit slopes are
   1.07 against 0.98. A calibration table cannot see this leak; any log-score or AUC claim on `p_d*` is inflated. The
   HERETIC's simulated "fake edge" is real in kind and modest here (20% of markets close early; the early-close class has
   gap +5.6pp); the look-ahead in fact *hides* a mid-price over-pricing.
2. **Residual leaks after the fix** (CRAFTSMAN T009 section 1.3): (a) the split by realised `t_end` puts 581 discovery
   markets with a scheduled end after the cutoff into discovery (P(y=1) 0.312 against 0.271), a small selection on the
   outcome; it was **kept by design** in the sealed rebuild (the same rule as discovery, T019) and mitigated by the
   guard on `end_sched` and the purge of straddling events; (b) the build filters (lifetime at least 3 days, at least 3
   observations, **lifetime volume at least $20k**) use the future; **the volume trap is confirmed on an ex-ante price**
   (longshot gap by lifetime-volume tercile -1.4 / -2.0 / **+2.2pp**, spread z about 4.0); (c) 2.1% of `p_a1` values are
   exactly the 50c listing seed and win 9.6pp less than 0.5 (excluding them changes no slope).
3. **Leaks in the test tool** (`tools/pm_holdout.py`, SKEPTIC T015 and T017): `volume`, `life_days`, `t_end`, `p_last`
   and `p_d*` allowed in queries; a *later-price hole* (a rule trading at `p_s7` conditional on `p_s1 < .05` was not
   flagged and showed a fake +26.4% per $, t 17.7); the cluster key `end_day` silently ignored (every spec was clustered
   by market); markets with ask at least 1 kept (two tools gave different n for one spec: 3017 against 1122); `run`
   printed whole-holdout baselines; the shot was logged after evaluation; the same spec could be fired twice; a typo in
   `--session` restarted the count; a schema crash burned a shot. **All fixed** in the merged tool of T016 and T018:
   a whitelist gate on the parsed query (38 gate tests, failures 0, `work/craftsman_T016_gate_tests.out`; T016 and T018 said 40, a miscount), required cluster key,
   untradable markets dropped from every statistic, `run` needs `--hash` and logs `started` (fsync, file lock) before it
   reads the sealed file, a hash with a `started` record is refused, the session transcript must contain the 16-hex hash,
   a header-only column check precedes the log. The two leaky specs in `work/pm_specs_final/tests/` are refused.
   Tool sha256 at registration (and still, checked today): `tools/pm_holdout.py`
   `3b9f2e4377cb689b26f8ddcf3dc635f60bb10d20e26fa666dd1e9c5468e4418e`; `tools/pm_build.py`
   `085b6f179cc2a314b58ceba78e53cfd684474114724006924e96d7d2598fa841`; `tools/pm_seal.py`
   `2d9cef88a7f80a63c821700d9a50e4aec4e9e7d3dd360f01738bd5483c408d57`.
4. **The frame (Lemma F, proven, paper; ARCHITECT T011):** with `S` the frame indicator, `P(Y=1 | p, S=1) = p P(S=1 | Y=1, p) / P(S=1 | p)`,
   so a price is calibrated inside the frame only if `S` is independent of `Y` given `p`. Lifetime volume depends on the
   future. Because the sealed set is drawn by the *same* frame, **replication does not discharge Lemma F** (gate G8).
   This is the main reason the pattern cannot be called tradable (section 7).

### 1.3 Discovery and holdout frames
- Discovery = `~/pmdata/discovery/` only; the sealed directory and `raw/` (which contains holdout-period markets) were
  never opened by any member during discovery (every member's turn states it). The COORDINATOR rebuilt the discovery file
  with the frozen build and checked it **identical** (20,404 x 49, `DataFrame.equals` True), then built the sealed file with
  the same code, sampling rule and seed, pooled two parts into one file, and printed one outcome-free structural audit
  (T019; no `y` read).
- **Cluster unit.** The default `event` clustering is wrong for mid-price rules: for the draft rules S1/S2 in discovery, end-day clustering inflated the event-clustered standard
  error by 1.6 to 2.4 (T011, checked). For the sealed F1 the standard errors are .0138 (event), .0164 (end-day, 1.19 times event) and .0209 (end-week, a further 1.27); for the drift 1.3. The decision rule uses end-day and end-week.

### 1.4 The sealed protocol (as registered in T017 and T018)
- **Registration** (T018): three specs with hashes, tool and build hashes, the decision rule and the wording of every
  outcome, all written before the first shot: F1 `f0742588389c9aa4`, F2 `0c5cd3e2a282b449`, C1 `e852e8060ef8ff1a`
  (`work/pm_specs_final/`). Fire command: `python3 tools/pm_holdout.py run <spec> --session 20261212-prediction-markets --hash <hash>`.
- **Rejection** of a claim = studentised one-sided sign-flip p of the **gross** return at most 0.05 under **end-day AND end-week**
  clustering (an intersection test), estimate positive. The tool field is `headline.reject_end_day_and_end_week`.
- **Fixed sequence, 0.05 at each step, stop at the first non-rejection:** (1) F1 hold-to-resolution gross; (2) F2 (fired only if (1)
  rejects); (3) the F1 drift (exit at the age-7 price; `exit.gross` of the same F1 shot), confirmed only if (1) and (2) reject.
  C1 is a control outside the alpha family. The weighted-Holm plan with 12 slots that I proposed in T011 was **not used**; the SKEPTIC's
  fixed sequence replaced it (T017), correctly: no mid-price rule was powered in the old window, and the sealed set turned out larger.
- **Shots: 3 of 12 used** (F1, F2, C1, in that order, with the registered hashes), **9 in reserve and none planned.** The
  three shots are in `holdout_log.jsonl` (each has a `started` record before its `result` record). Not authorised and
  not fired: S1, S2, S4, S7 (patterns without power), the bound shots S3, S5, S6 (no sealed bound on longshots or
  favourites was bought), any variant of band, age, column, spread or fee, the F2-minus-F1 contrast (descriptive only), net tests.
- **Power as registered** (SKEPTIC, normal approximation, believed): F1 rejects with probability about 0.47 if the true gross is +8%
  (the shrunk guess) and 0.88 at the discovery +14.3%; F2 0.58 and 0.94; the drift 0.35 and 0.76. A non-rejection would have been weak evidence.
- **Predictions made in T016, before the shots:** F1 about +8% (observed +9.9%), F2 about +15% (observed +11.4%, and the
  predicted F2 minus F1 of at least 5 points was not observed: +1.5), C1 about 0 (observed +3.1%, not rejected).

---

## 2. Everything found in discovery, with its label, and the ledger

### 2.1 The ledger and the multiplicity
- **Ledger of record:** `work/craftsman_T009_ledger.csv` (697 rows: surface cells 240, weighting 80, audit 75, era 90, slopes 56,
  Manifold 45, categories 30, maps 22, candidates 20, artifacts 17, lead 12, neg-risk 4, tool 4, null-max 2), of which **379 rows carry a p-value** (re-counted from the file in T027).
  Others' ledgers: HERETIC `work/heretic_T012_ledger.csv` (197 rows, about 330 numbers, about 250 cells, about 60 effectively independent), ARCHITECT about 70 cells
  and 7 draft rules (`work/architect_T009_cells.py`), INTUITIONIST about 90 numbers and 6 headline tests, SKEPTIC about 60 diagnostic numbers
  plus the audits, CRAFTSMAN T016 about 190 numbers and 70 cells (`work/craftsman_T016_candidates.csv`).
  **Honest count: at least 379 p-valued ledger rows, and of the order of 1,400 numbers glanced at (a sum of self-reports, with overlap).** The effective number of independent
  tests is smaller (cells in a row share markets, leads share markets) but was not estimated by eigenvalues; I do not give a figure for it.
- **Search-corrected cell test (checked, T009):** under the efficient null (y ~ Bernoulli(p) with the null variance) the 95% quantile of max|z|
  over the 60 cells of one clock is 3.17 (scheduled clock) and 3.09 (age clock). Observed max|z|: 4.00 (scheduled clock, 1 cell beyond) and
  6.30 (age clock, 14 cells beyond, all at ages 1 to 7 days and two at age 30). Of 240 cell tests: 52 have p < 0.05 (12 expected by chance),
  BH(5%) rejects 32, Bonferroni (p < 2.1e-4) rejects 16. **The longshot region (price below 0.10) contributes no rejection on the scheduled clock.**
- **Why the multiplicity does not change the sealed p-value but changes everything else.** A rule fixed before a shot is evaluated on data
  independent of its selection, so the shot's test has its stated size whatever discovery tried. Multiplicity matters for (i) which rules deserve a
  shot, (ii) the expected size (winner's curse; Lean `winners_curse`: the maximum of K sub-Gaussian errors has mean at most `sqrt(2 c ln K)`),
  (iii) the claim "found in discovery". F1's band [.35, .95) and age 3 were picked **after** a 240-cell surface (CRAFTSMAN T016 caveat 1), hence the 0.6 shrink in the prediction.
  On the one sealed estimate we have, the observed gross was 69% of the discovery value (a difference of 1.4 combined standard errors); this is a single observation, not an estimate of the winner's-curse size.

### 2.2 Table of what discovery produced

| # | Finding (discovery unless said) | Numbers | Label |
|---|---|---|---|
| 1 | Realised-end clocks leak (Lemma A) | Brier 0.064 vs 0.101, AUC .966 vs .916 at lead 1; early-close class gap +5.6pp | **artifact**, fixed (section 1.2) |
| 2 | Lifetime-volume filter selects on outcome | longshot gap by volume tercile -1.4 / -2.0 / +2.2pp | **artifact** (volume trap), a standing frame caveat |
| 3 | Calibration is within a few points outside F1 (not "not wrong") | scheduled-clock logit slopes 0.92 to 1.14 at every lead; **age clock: 0.87 at age 1** (Wald p 5e-27), 0.91 at age 3; intercepts -0.01 to -0.34 (`work/craftsman_T009_slopes.csv`) | weak **pattern** |
| 4 | Intercept ("YES premium"): prices a little too high across the board | logit intercept -0.05 to -0.34; standalone binaries -0.255 vs neg-risk legs about 0, contrast +0.277 (D1) and +0.272 (D2), end-week clusters, z 5.2 | **pattern**, stable inside discovery; **not reproduced in the holdout** (F2 rejects, but F2 minus legs is about +2 +/- 5 per $ against about +20 predicted; section 7) |
| 5 | **New-listing over-pricing of mid and high prices (K6 = F1), within the sampling frame** | gross +14.3% per $, t 5.3 end-day, 4.4 end-week; thirds +12 / +14 / +17%; eras +9 / +18 / +8% | **replicated** (gross), section 3 |
| 6 | Same, standalone only (F2) | gross +25.7%, t 5.2; thirds +15 / +36 / +27% | **replicated** (gross), section 3 |
| 7 | Part of the effect is price drift: mark-to-market of the age-3 to age-7 price (sealed: **4.95 of the 9.87 points** of gross arrive by age 7) | mean -2.84pp, t -6.0 (end-day); exit gross +9.4% against +14.3% held (t 4.8), break-even 1.8c | **replicated** (gross), **not tradable** (sealed break-even 0.38c) |
| 8 | Slope rises with lead (b1 = +0.023, t 2.9; 1.11 at 60d, 1.14 at 180d) | | **pattern**, shown to be an age effect (INTUITIONIST: ln-age coefficient +0.067 [0.014], lead 0.004); halves in D2 (0.093 to 0.038) |
| 9 | Longshot over-pricing decays with era | at `p_s7`: E1 -0.55pp, E2 +0.80, E3 +0.97 (se 0.2 to 0.5) | **pattern**; 30-45% is age composition; not fired |
| 10 | Longshot rules net of cost | K2/K3/K3b (NO below 5c): net -0.1% to -1.1%; break-even about 0.9c for K2/K3 (gross +0.9/+1.0% against 1.0% cost), none for K3b (gross -0.04%); about 0.25c is S3's | **clean null** (not fired; section 5) |
| 11 | Seeding story for #5 ("markets open at 50c, base rate 27%") | seeds at 0.5 no worse (+9.0% vs +12.5%); unmoved price +2.7% vs +12.8%; gap not a function of (first price minus base rate), +0.035 [0.044] | **not supported** (three tests: SKEPTIC, INTUITIONIST, CRAFTSMAN; recorded as D-088) |
| 12 | Neg-risk sum over 1 ("Dutch book") on sampled legs | profit +24% at entry (n=58) but sum at `p_s7` 1.40 falls to 1.00 at `p_s3` and 0.94 at `p_s1`; entering at `p_s1`: -1.3% | **pattern, consistent with stale last-trade prints** (HERETIC E1; not tested with bids and asks) |
| 13 | Favourite among sampled siblings over-priced | top leg at `p_s3` net +4.2c (se 1.6c, t 2.6, 349 end-days), halves +5.3 / +3.0; at 4c spread about 0 to +2c; one cell of 22 | **pattern**, not fired, frame-dependent |
| 14 | Crypto "above $X" rungs: NO pays | net +8.0c at `p_s3` (t 2.7); by day: 43% of 161 days profitable, median day -7.3c, top 5 days carry 49%; excluding them +4.3c (t 1.6) | **beta**, not alpha (short-crypto exposure in a falling market; HERETIC E3) |
| 15 | Crypto brackets at 3-20c: YES under-priced | net +3.8c (t 2.9) at `p_s2`, halves +8.7 / +0.5 | **pattern**, decays |
| 16 | Text of the question adds information | 6 fits, 2 directions: log-loss gain -0.0019 to +0.0016, 4 of 6 negative | **null** (the "edge" the model finds is the YES premium) |
| 17 | Price jumps then drift or reversal | slope of y-p on the jump: seven values -0.007 to -0.095, pooled about -0.05 (t about -2.5 if independent, they are not) | **null** at 2c |
| 18 | Weekday, hour, round numbers, stale price | omnibus permutation p 0.66 / 0.91 (weekday), 0.29 / 0.98 (hour); round 0.50 is the listing seed | **null** (12 tests) |
| 19 | Carry (time value) as the explanation of the bias | regression on (2p-1)N: 0.020 [0.015] (uninformative); longshots -0.049 per year [0.009], 3.4 se below the predicted -0.019, far from "r times p"; Manifold b = 1.4 with no carry | **not supported** |
| 20 | Manifold: classic bias, play money | b = 1.37 to 1.42, longshot gap -1.9pp, favourite +1.3pp; no lead surface exists | **pattern** (level control only) |
| 21 | Learned calibration maps beat the price | 11 maps fitted on the first half, scored on the second: log-loss gain negative in 9; pooled-s -0.0007 [-0.0014, -0.0001]; INTUITIONIST age-slope + standalone map +0.00007 [-0.0013, +0.0012] | **null**; and unprofitable by Lean `calibration_not_profit` whenever the gap is inside the all-in half-spread |
| 22 | Draft rules S1, S2, S4, S7 (mid-core NO, long-lead NO, "by date" NO) | S1 net +4.0% (t 1.1), S2 +7.0% (t 1.7), S4 -2.7%, S7 -0.5% under end-day clusters; sealed MDE far above size | **patterns without power**, not fired |
| 23 | Favourites YES at 95-98c, 14 days out (K1) | zero losses in 102 events: 95% upper bound on the loss rate 2.9% already makes net -0.6%; 1% resolution haircut gives -1.6% | **dead net of risk** |
| 24 | The per-dollar return of F1 is dominated by high YES prices | by YES-price band at age 3: +6.5 / +12.5 / +16.1 / **+39.6%**; the per-contract gain is flat: +3.6 / +5.8 / +4.3 / +5.5c | **checked** (SKEPTIC T017), the sign is registered, not the size |

The summary of discovery in one sentence (CRAFTSMAN T016, endorsed by the SKEPTIC): *the data support one phenomenon, young
mid- and high-priced markets are over-priced, standalone binaries more and persistently, neg-risk legs less and decaying;
nothing else in the 700-row ledger survives end-day clustering, halves, doubled costs and the profit-concentration gate.* (ARCHITECT, T027: in the sealed holdout the standalone-versus-legs part of this sentence was **not reproduced**, section 7.)

---

## 3. The replicated pattern: F1 and F2, with exact numbers

All numbers from `holdout_log.jsonl` (re-parsed for this report); half-spread 2c at entry and at exit, `conservative`
fee schedule active on `flag_or_date:2026-03-30`, dollar stake, clusters = scheduled end-day (primary), end-week, event.

### 3.1 The rules
- **F1** (`work/pm_specs_final/F1_overpriced-NO-age3.json`): side NO; query `p_a3 >= 0.35 and p_a3 < 0.95` (the YES price three days after listing); hold to resolution; secondary exit at `p_a7`.
- **F2**: F1 and `neg_risk == False` (standalone binaries).
- **C1**: side NO; `p_s7 >= 0.35 and p_s7 < 0.95 and life_sched_days >= 23` (seven days before the scheduled end, markets at least 23 days old).

### 3.2 Results (sealed holdout, shots 1 to 3)

| | F1 (shot 1) | F2 (shot 2) | C1 (shot 3, control) |
|---|---|---|---|
| n (end-days) | 7,709 (264) | 2,152 (245) | 1,601 (200) |
| n_eff by cluster capital | 150 | 81 | 84 |
| mean NO price; hit rate | 0.475; 52.2% | 0.397; 44.1% | 0.456; 47.5% |
| **gross per $** (95% CI) | **+9.87%** (6.69, 13.15) | **+11.41%** (1.91, 20.47) | +3.11% (-2.11, 8.38) |
| gross t (end-day) | 6.01 | 2.41 | 1.16 |
| one-sided p, end-day / end-week / event | <= 5e-5 / <= 5e-5 / <= 5e-5 (floor) | 0.0108 / 0.0343 / 0.00065 | 0.129 / 0.120 / n.a. |
| **rejects by the registered rule** | **yes** | **yes** | no (control passes) |
| net per $ at 2c + fee (95% CI) | +3.29% (0.13, 6.50), t 2.00 | +2.87% (-6.69, 12.15), t 0.60 | -3.75% (-8.98, 1.29) |
| net p, end-day / end-week / event | 0.026 / 0.069 / 0.009 | 0.285 / 0.339 / 0.203 | 0.917 / 0.909 / n.a. |
| net at 1c / 2c / 4c | +5.74 / +3.29 / **-1.17** | +6.14 / +2.87 / -2.86 | -1.29 / -3.75 / -8.19 |
| cost x2 net (CI) | **-2.85** (-5.84, +0.11) | -4.73 (-13.80, +3.70) | -9.44 (-14.64, -5.25) |
| **break-even half-spread** (one-sided 95% lower) | **3.45c** (2.27c) | 2.96c (0.34c) | 0.51c (negative) |
| halves by scheduled end (net) | +5.5 / +1.1 | +9.0 / -3.3 | -0.5 / -7.1 |
| top-5 end-days share of absolute return | 14.2% | 17.7% | 10.9% |
| share of end-days positive; median end-day return | 51.5%; +1.4% | 37.1%; -19.9% | 40.5%; -9.7% |
| mean lock-up (days) | 28.1 | 31.3 | 10.6 |
| capital-day annualised net (95% CI) | +42.7% (3.1, 86.3); excess over 4% risk-free -1.4 to +78.3 | +33.4% (-88.7, 128.1) | -129% (-310, +44) |
| discovery value (gross, net break-even) | +14.3% (se 2.7); 4.8c with no fee (3.8c with the conservative fee, as in the sealed 3.45c) | +25.7% (se 4.9) | -0.5% (se 4.5) |

- **Sealed against discovery.** F1's sealed gross is 69% of the discovery value (a difference of 1.4 combined standard errors); F2's is 44%
  (11.4 against 25.7). F2 minus F1 was predicted at 5 points or more and observed +1.5; that contrast is descriptive only (not
  tested) and the design cannot separate "standalone premium" from "age dilution" (section 7). From the log (ratio of sums): the legs-only part of F1 is about +9.4% per $ (4.7c per contract), against F2 +11.4% (4.5c).
- **The net rows of the table are descriptive.** Net tests were not authorised by the registration (section 1.4), so the net p-values and intervals are nominal, not corrected, and not decisions.
- **F1 exit (the drift), registered step 3.** Exit at the age-7 price instead of holding: gross +4.95% per $ (se 0.85, t 5.84; p 5e-5 end-day, 2e-4
  end-week, 5e-5 event), **net -6.91% at 2c** (CI -8.6, -5.3), break-even half-spread **0.38c** (lower 0.01c), mean holding 3.9 days, 5.9% of markets
  settled before the exit. Since steps (1) and (2) rejected, step (3) is confirmed by the registered sequence: *the price converges toward the outcome over the following four
  days, and no plausible spread lets one trade it.* F2's own exit gross is +4.0% (p 0.059), outside the registered family.
- **Robustness read from the same shots** (all descriptive): the rejection holds under every clustering (end-week t 4.73, event t 7.17); no single day carries
  it (largest cluster 2.6% of capital); the net return is positive in both time halves but **falls from +5.5% to +1.1%**
  (not tested; section 9.7). Discovery net halves also fell, +14.7 to +9.2 (CRAFTSMAN T016) and +10.9 to +5.9 (SKEPTIC T017); only the gross thirds rose (+12 / +14 / +17%).
- **The pattern in contract terms.** The SKEPTIC's decomposition (discovery, T017): about 5c of gross gain per contract across the whole
  band, so the dollar-stake return is that 5c divided by the NO price, and the registered claim is the **sign** of the gross return. The sealed size depends on the price mix and should not be quoted as "the edge is X%".

### 3.3 Costs, break-even and the spread snapshot
- **Break-even half-spread** (spread at which net = 0, fee kept): 3.45c for F1 (point), 2.27c (one-sided 95% lower bound); 2.96c for F2. At 4c the net is negative;
  doubling both costs gives -2.85% (CI up to +0.11%).
- **What a young-market spread looks like** (COORDINATOR snapshot, T019, `work/coordinator_spread_snapshot.csv`): live markets with mid in [.35,.95): median **full** spread 2c at age at most 1 day, 3c at 1 to 3 days and at 3 to 7
  days (n = 83, 140 and 186 live markets in the three age bins) (interquartile range 1 to 8c at 3 to 7 days), 10c at 7 to 14 days. The median half-spread (1.5c) is below the break-even; the upper quartile (a half-spread of up to 4c) is above it. Caveats: live markets
  today, survivors, current regime, and one read; bid and ask at listing are not the historical spreads. **No historical spread was ever measured.** The JÖRNELL-PEREZ thesis (SCHOLAR T012, opened) reports median spreads of 2 to 5c at 24 hours outside sports, wider at the first trade, which is consistent. Dubach (arXiv 2604.24366, Polymarket order-book microstructure, 52 days, 600 markets; half-spread 650 to 900 bps in the lowest-probability decile) and Kurg (Zenodo 24164214, displayed depth and cost of size, seen via abstract) bear on spread and capacity, but none reports spread by age; they do not change "no historical spread was measured".
- **Execution lag** (SKEPTIC T015, discovery): deciding at age 1 and executing at the age-3 price kept +8.6%; deciding at 3 and executing at the age-7 price gave -12.0%. A one- to two-day lag survives, four days does not.
- **Lock-up and risk-free comparison:** mean lock-up 28 days; +3.3% net over 28 days annualises (ratio of sums over capital-days) to +43% with CI 3% to 86%, and the excess over a 4% risk-free rate has a CI containing 0 (-1.4% to +78%). **I do not offer these annualised figures as a headline** (SKEPTIC G6: they scale a small, assumed-cost per-trade return by a short, heterogeneous lock-up, and the lock-up is measured to the last price observation, not to settlement, which is optimistic).
- **Capacity: unknown.** There is no depth or order-book history. A stake per market as a fraction of volume was not computed; lifetime volume is look-ahead and no ex-ante volume series exists (`vol_a*` was requested and not built). Young markets are exactly where books are thinnest. **I make no capacity statement.**
- **Resolution risk:** 50-50 and invalid markets are dropped from the frame, so the disaster tail of buying NO (an unexpected "Yes" dispute, a 50-50) is absent from every number above, and none of the net figures carries a haircut.

---

## 4. The label, and why

### 4.1 What the registered rule says
Rule (SKEPTIC T017 section 2.2, copied into T018 and fixed before any number): *F1 rejects and C1 passes (95% end-day CI of C1 gross contains 0 and its estimate is below half of F1's)*. Observed: F1 rejects (end-day and end-week p at the floor, at most 5e-5); C1's CI (-2.1, 8.4) contains 0 and 3.1 < 4.9. The registered sentence therefore applies:

> *Out-of-sample replication of a gross over-pricing of +9.9% (CI 6.7 to 13.2) of YES at 35-95c at age 3 days in the fee-era holdout. This is a replicated pattern, not an edge: profit requires a true half-spread below the reported break-even b\* (point 3.45c, lower bound 2.27c) and nobody has measured it. C1 is consistent with, and does not prove, an age effect (its composition is 79% legs).*

(The sentence is quoted as registered. ARCHITECT, T027: 79% legs is the **discovery** mix; the sealed mix of C1 was not reported. The label of section 0 adds the frame qualification, which the registered sentence did not carry.)

### 4.2 The word "edge"
Allowed only if (i) F1 rejects, (ii) the net return at the registered 2c half-spread and the conservative fee has an end-day **and** end-week lower bound above 0, and (iii) a measured young-market spread of at most 2c exists. (i) holds. (ii) fails: the net is nominally significant under end-day clustering (p = 0.026, descriptive: net tests were not authorised) and not under end-week clustering (p = 0.069), so the end-week one-sided lower bound is below 0. (iii) is undetermined: the live snapshot median half-spread is 1.5c, its upper quartile is above 3c, and no historical spread exists. **The word "edge" is not licensed. The maximum label is "replicated gross pattern, tradability undetermined"; the COORDINATOR's addition "net-positive only at half-spreads below about 3c" is replaced here by the measured break-even, 3.5c with 95% lower bound 2.3c under the assumed fee schedule, and the label carries the frame (section 0, after the HERETIC, T024).**

### 4.3 What C1 does and does not show
C1 passes its registered test, and nothing else is claimed from it. In discovery it is 79% neg-risk legs (the sealed mix was not reported), where F1 was weak (discovery: +5% gross at age 3; in the sealed log the legs-only part of F1 is about +9%), so it was expected near zero whatever the truth (SKEPTIC T017 fact 2, which the council knew when it registered). Its estimate is positive (+3.1%, 31% of F1's) and its CI reaches +8.4%: **C1 cannot rule out that the over-pricing is not confined to young markets** (it is a composition-limited control), and the standalone rule at older ages was +22% at age 14 and +21% at age 30 in discovery. What C1 guards against is a regime in which every mid-band NO pays (a data or era artefact), and it did not show that regime.

### 4.4 What the three outcomes do not say
- Not "the market is inefficient": the gross pattern is a calibration gap of 4.7c per contract in the sealed set (52.2% hit rate against a mean NO price of 0.475; discovery about 5c) in a specific frame, inside a spread that is unmeasured.
- Not "young markets are over-priced": F2 stays positive for standalone binaries, and the legs-only part of F1 is also positive in the sealed log; the F-names carry no age claim after T018.
- Not "the seeding mechanism": three tests found no support for it (section 7).
- Not "not beta": F1 is not shown to be non-beta. In discovery the crypto-like markets earn +30.6% against 5.9% and 7.9% for the other two groups; the split of the sealed F1 was not reported; the sealed end-day profile is diffuse (largest cluster 2.6% of capital), which is weak evidence only (HERETIC T024).

### 4.5 Reserve shots
Nine shots are unused. Any further shot on this sealed set is a **new hypothesis chosen after seeing the F1/F2/C1 results**: it is valid as a test only if it is registered with a new alpha and a new hash, and a rule designed from sealed-set results is not a held-out test. I recommend using none of them on this set (section 10).

---

## 5. What did not survive, or is only a pattern

1. **The longshot bias against lead time.** The classic bias (price above frequency at low prices, logit slope above 1) appears only at long leads (b = 1.11 [0.05] at 60d, 1.14 [0.07] at 180d), the slope rises with ln(lead) (+0.023, t 2.9), and on the scheduled clock the longshot rows are within +-1pp everywhere with no significant cell. The INTUITIONIST showed the lead dependence is an age dependence (ln-age coefficient +0.067, lead 0.004; slopes 0.89 under 2 days, 1.02 at 16-32 days, 1.17 above 64 days), and the **era decay** of longshot over-pricing (E1 -0.55pp, E3 +0.97pp at `p_s7`) is 30-45% age composition because the discovery cutoff forces late-starting markets to be young. Longshot NO net of cost is a clean null in discovery (-0.1% to -1.1%; break-even about 0.9c for K2/K3 and none for K3b, 0.25c being S3's; 1,120 to 2,274 more contracts per rule untradable at a 1c spread). **The sealed set was not used to bound it** (S3, S5, S6 were never fired), so there is no sealed statement of the form "the market is not wrong by more than x at the longshot end".
2. **Calibration maps.** Eleven frozen or per-lead maps, fitted on the first half of discovery by start date and scored on the second: log-loss gain negative in nine (T010 correction: 11, not 13, maps); the two positive ones have intervals containing 0. The INTUITIONIST's best structural map (age slope plus standalone indicator) gains +0.00007 [-0.0013, +0.0012]. By the proven gap between log-score gain and money (Lean, section 6), a gain this small could not be traded anyway.
3. **Neg-risk Dutch book.** The identity and the exact fee condition are proven and in Lean (section 6), but on this data a "Dutch book" is consistent with a stale last-trade print: events with the sampled-leg sum above 1 plus costs have mean sum 1.40 at `p_s7`, 1.00 at `p_s3`, 0.94 at `p_s1`; entering at `p_s1` loses 1.3%. The sample keeps a random subset of legs, bids and asks are absent, and a 2c half-spread is meaningless for thin legs: the question is **untestable here, not answered** (HERETIC E1). The overround of complete events (INTUITIONIST P5) was never computed because complete events are not in the sample.
4. **Carry (time value of money) as the explanation of the bias.** The slope on (2p-1)N/365 is 0.020 [0.015] (the predicted half the risk-free rate is 0.02): uninformative; for longshots the stacked slope is -0.049 per year (5.5 se from 0, 3.4 se below the pure-carry prediction, about 40 times the size of "r times p"); the bias exists on Manifold with no carry. **Not supported; not refuted** for long leads.
5. **K6's seeding story, the anchoring picture, the straight logit line.** The 50c-seeding mechanism: not supported by three tests (D-088 and section 2.2 row 11). Listing-price anchoring: coefficient on the first price at ages 1 to 90 days is +0.006 to -0.110 (se 0.03 to 0.09), seeds no worse (INTUITIONIST). The Visionary's straight line in logit space (P1): rejected at the shortest leads (curvature -0.022 [0.005] at `p_s1`, z about -4; stated at event clustering, not re-done under end-day). The Visionary's P2 sign in T004 (a dilution slope below 1 described as the favourite-longshot sign) was stated backwards (T011 note) and was corrected; the model's own sign (slope b below 1 for young markets, i.e. young mid and high prices over-priced) is what the age clock shows, and is the INTUITIONIST's mechanism (section 7). P3 (slope rising to 1) holds in age and fails in lead. P4: carry is not supported (item 4), the Manifold slope b = 1.4 above 1 contradicts the noise signature that P4a predicted, and the lottery signature (bias confined to prices below 0.10) is absent on Polymarket (no significant longshot cell on the scheduled clock). The by-date theta conjecture failed (S7, net -0.5%). Pennies (K1) died net of risk (item 7). The VISIONARY's drift surface (T004 section 2) was never run; the SKEPTIC's age-3 to age-7 drift (step 3) is one cell of it.
6. **The mid-price rules S1, S2, S4, S7 and the crypto-"above" NO.** Patterns at best (t 1.1 to 1.7 under end-day clustering, halves same-signed for S1/S2); the crypto rule is explained by beta (top 5 days carry 49% of the profit; five of six months positive, -8c in December).
7. **Favourites YES (K1), long-dated NO at 30 days (K2/K3), the "by date" decay (S4):** net negative or zero after cost; K1's zero losses in 102 events do not bound the loss rate below 2.9%.
8. **The drift as a trade.** Real (replicated, +5.0% gross) and untradable (break-even 0.38c; two spreads and two fees in four days).
9. **Raw Dutch-book and Manifold lead controls were never available** (no bid/ask, no Manifold history; D-087). **Kalshi** was not studied.

**Where the discovery data show the market not wrong by more than a few points (the clean negatives with their widths):** outside F1 the calibration is not wrong by more than a few points: on the scheduled clock the logit slope is within 0.92 to 1.14 at every lead (on the age clock it is 0.87 at age 1, Wald p 5e-27, and the intercepts run from -0.01 to -0.34, so "not wrong" is too strong); text and calendar carry no information beyond the price (omnibus p 0.29 to 0.98); price jumps predict a mild reversal that is smaller than any spread; no longshot rule survives 1c. These widths are discovery widths: the sealed set has no bound shot (above).

---

## 6. The proven statements and their Lean status

Four files in `lean/Ouroboros/PredictionMarkets/`. **Re-run for this report:** `python3 tools/leancheck.py <file> --axioms Ouroboros.PredictionMarkets.<theorem>` gave **VERIFIED** (no errors, no `sorry`, standard axioms only) for `kelly_optimal` (Kelly.lean), `noBasket_necessary` (DutchBook.lean), `cluster_test_valid` (ClusterHoeffding.lean) and `winners_curse_estimates` (WinnersCurse.lean); the SKEPTIC ran the same check on seven main theorems in T015 and read the statements (notebook V-196, V-197). The scope notes are the SKEPTIC's.

| File | What is verified, exactly | Scope notes (SKEPTIC T015, V-196/V-197) |
|---|---|---|
| `Kelly.lean` | With `klBern f c = f ln(f/c) + (1-f) ln((1-f)/(1-c))` and `growth f c x = f ln(1 + x(1-c)/c) + (1-f) ln(1-x)` for `0<f<1`, `0<c<1`: `growth_le_klBern` (growth is at most KL for every admissible stake), `growth_kelly` and `kelly_optimal` (the stake `(f-c)/(1-c)` is admissible, attains KL, and beats every admissible stake), `growth_nonpos_of_le` and `no_trade_band` (if `f <= c`, or `1-n <= f <= a`, no stake in [0,1) has positive growth on either side), `klBern_pos` (KL > 0 iff `f != c`), `klBern_le_chi2` (KL <= (f-c)^2/(c(1-c))), `calibration_not_profit` (if `0 < |f-p| <= s` with all-in half-spread `s`, then `0 < KL(f||p)` while both sides' growth is at most 0) | `f` is the **true** conditional frequency, one-shot expected log growth, stakes in [0,1), the fee folded into `c`. "KL(f||p) is the expected log-score gain" is a docstring, **not formalised**. With an *estimated* `f-hat` the theorem does not apply. |
| `DutchBook.lean` | NO basket on a set `s` of legs with NO costs `n_i` and fee schedule `phi`: `noBasket_realised` (profit is `(m-1) - sum(n_i + phi(n_i))` whichever listed leg wins), `noBasket_pos_iff` (profit > 0 iff `sum y_i - 1 > sum phi(1 - y_i)`), `noBasket_profit_quad` (fee `r p (1-p)`: profit = `(S-1) - r(S - sum y_i^2)`), `noBasket_necessary` (profit at most `S(1 - r(1 - ymax)) - 1`), `noBasket_sufficient` (profit at least `(1-r)S - 1`); YES-basket analogues; `fee_round_up` (a fee rounded up only lowers profit); `beats_cash_iff` | `noRealised` hard-codes "exactly one listed leg wins"; for the NO basket "at most one" suffices, so an unlisted winner only helps the NO basket (my T011 remark pointed the wrong way). The break-even overround `r/(1-r)` is exact **only as `ymax -> 0`**: necessary is `S > 1/(1-r(1-ymax))`, sufficient `S >= 1/(1-r)` (5.2% against 7.5% at r = .07, ymax = .3). The YES basket needs exhaustiveness (built into `yesProfit`). |
| `ClusterHoeffding.lean` | For **independent** cluster sums `X_g in [a_g, b_g]`: `P(sum(X_g - E X_g) >= eps) <= exp(-2 eps^2 / sum (b_g - a_g)^2)` (`cluster_hoeffding`); if `sum E X_g <= 0`, `P(sum X_g >= t) <= exp(-2t^2/sum(b_g - a_g)^2)` (`cluster_test_valid`: a valid one-sided test of "no net edge"); `neff_le_card`: `(sum w)^2/sum w^2 <= #clusters` | Independence of clusters is a hypothesis the data contradict at the event level (end-day inflates variance 1.4 to 5.8). It is a **range-based** (Hoeffding) test: for K6-type rules its threshold would be about +22% per $ (SKEPTIC T015 estimate), so it was never fired. **It does not certify the studentised sign-flip test that decided the shots**, which is not in Lean (below). |
| `WinnersCurse.lean` | For a finite family of `K` rules whose errors `eps_k` are `c`-sub-Gaussian, no independence assumed: `E max_k eps_k <= sqrt(2 c ln K)` (`winners_curse`), and `E max_k (m_k + eps_k) <= max_k m_k + sqrt(2 c ln K)` (`winners_curse_estimates`) | It bounds the maximum estimate against the best **true** edge of a **fixed** family, not the selected rule's own bias, and our search was data-dependent (about 700 ledger rows, 379 with a p-value). `c` must come from a Hoeffding-type bound for rare-win rules, not from `sigma^2/n_eff`. |

**Proven on paper, not in Lean** (`work/architect_T009_proofs.md`): Lemma A (calibration at stopping times; the two-period counterexample for anticipating clocks), Lemma F (the frame, by Bayes), the carry band `[1-(1-c)e^{rT}, c e^{rT}]` for the no-trade region against cash. **Checked, not proven:** the size of the studentised end-day sign-flip test, 4.4% (F1), 4.0% (F2), 4.6% (C1) at the nominal 5% under resampling of the actual cluster sums (SKEPTIC T017, 500 reps); under positive dependence between adjacent end-days (end-week standard error 1.2 to 1.3 times end-day) its true size with end-day alone is believed to be about 8%, which is the reason for the **intersection** rule (end-day and end-week). The coverage of the percentile bootstrap is poor in thin all-win cells (12% two-sided at nominal 5%, CRAFTSMAN T009), which is why the verdict uses sign-flip p-values. **Proven on paper (VISIONARY T004, edit T023), not in Lean:** if `p_t = P(y = 1 | F_t)` is a martingale on a finite grid with `p_T = y`, the increments are orthogonal (`E[Dp_i Dp_j] = 0` for `i < j`, tower property), so the Brier score of `p_0`, `E(y - p_0)^2`, equals the expected remaining quadratic variation `E sum (p_{i+1} - p_i)^2`; known (Augenblick-Rabin 2021). It holds for prices that are conditional probabilities at stopping times, not as a statement about the data. **Believed, not proven:** nested one-parameter families pay about `sqrt(2 ln ln n)` rather than `sqrt(2 ln K)` (simulation: 1.53 against 2.74 for the maximum of 200 independent normals). **Missing in Mathlib:** Ville's inequality for supermartingales and a conditional Hoeffding lemma, so the e-process route (HERETIC H3) was not formalised and was not used for the verdict.

---

## 7. Mechanism (INTUITIONIST T014), and what is falsified or not supported

**Believed (structure checked, micro-story not):** efficient log-odds `zeta` with `P(y | zeta) = sigma(zeta)`; price in logit space `z = zeta + eps(age) - kappa 1[standalone]`, with the noise variance `v(age)` decreasing in age. Then:
- *Dilution:* slope `b(age) = Var(zeta)/(Var(zeta) + v(age))` is below 1 for young markets (longshots under-priced, favourites and mid prices over-priced), which is why the pattern lives at mid and high prices and not at 2-5c. Checked: slope by age 0.89 (under 2 days), 0.86, 0.93, 0.93, 1.02 (16-32 days), 1.05, **1.17** (64+ days); crossing 1 near three weeks; scale-free in ln(age) (a one-exponential relaxation is unidentified), which says the noise is a mixture of relaxation times; the age law **halves in the later half of discovery** (0.093 to 0.038).
- *Standalone premium (discovery **pattern; not reproduced in the holdout**):* a level shift of about `kappa = 0.26` logit that did not decay with age in discovery (gap at age 1, 3, 7: standalone -7.3 / -6.6 / -6.5pp; legs -4.2 / -2.8 / -1.2pp, decaying), stable across the two halves of discovery (+0.277, +0.272). **Sealed arithmetic (INTUITIONIST T022, re-computed by me from `holdout_log.jsonl`; ratio of sums, descriptive, unregistered, the covariance of F2 with F1 ignored):** the legs-only part of F1 (F1 minus F2) is about +9.4% per $ (4.7c per contract; T022 rounded to 9.3 and 4.8), against F2 +11.4% (4.5c); F2 minus legs is about +2 per $ (se about 5) and about 0 in cents, whereas discovery had F2 about +26% against legs +5 to +7%, so the standalone shift predicted a contrast of about +20 and the observed one is roughly 3 se below it (crude). F2 was also the more post-hoc cut, so winner's curse is the cheap reading. Reason once given: neg-risk complete sets (mint, merge, convert) pin the sum near 1, so a YES premium on one leg is a NO discount on another and is arbitraged away, while a standalone binary has no such constraint; this is now only **hoped**, and a direct test needs the order book. Its reading, "the price of supplying the NO side", would make the standalone pattern **a cost of liquidity**, which is not a trade.
- *The classic bias at long ages* (b = 1.17 at 64+ days) is believed to be information pooling (extremizing); not tested.

**Falsified or not supported:** (1) listing-seed anchoring (not supported by three independent tests; D-088); (2) the carry explanation of the *level* of the gap (about 30 times too large for r near 4%, and absent from the Manifold control); (3) "lead matters on its own" (it enters only through age; but the CRAFTSMAN finds in the K6 band the level gap also rises with scheduled lead at fixed age, +0.012 per ln-unit, t 2.4, **unexplained**); (4) the straight-line reliability curve (curvature at short leads); (5) a thin-market (count-weighting) account of the *standalone* part: the gap rises with lifetime volume there (+3.9 / +6.0 / +9.5pp) and falls for legs, the wrong sign for thin-market noise on standalone binaries (and that volume is look-ahead). **What the sealed result adds:** F1 and F2 both rejecting is what dilution alone predicts (believed, INTUITIONIST T022); the standalone shift predicted F2 minus legs about +20, observed about +2 +/- 5 (arithmetic from the log, not a test), and F2 minus F1 came out at +1.5 against a predicted 5 or more. Dilution (slope below 1 for young markets) stays believed, now with the legs not weak at age 3 in the sealed log; a tilt is not a level shift, so the neg-risk adding-up argument does not forbid it. C1 (79% legs in discovery) is consistent with both. **The mechanism question is open;** what was lost is the "persistent standalone level shift carries F1" reading, which I keep only as a discovery pattern.

---

## 8. Novelty (SCHOLAR T008, T012, T022; the T022 re-run covered F1 after the sealed result)

**Opened** (text read): Cardozo and Rivero-Wildemauwe (arXiv 2609.12878; the aggregation unit flips the sign of the longshot result: contract-weighted -6.3c per dollar, event-grouped +4.1c, and -19.35% when weighted by dollars paid, 588M trades; abstract and tables checked); Gebele and Matthes (2605.31431, capital lock-up and settlement discounting); Gebele, Mutzel and Matthes (2608.00666, executable arbitrage); Saguillo et al. (2508.03474); Cheng, Yang and Zou (2605.00864); Koroleva (Zenodo 24114942, the volume trap); Qiu and Qiu (2610.13593); Kampakis, Sun and Firoozye (2612.15568: thin markets miscalibrated, count against volume weighting flips the favourite gap, administrative-clock audit; their "freshness" means quote staleness, 48 h since the last trade, not market age); Moshrefi (arXiv 2607.14430, Kalshi sports, 23M trades: calibration is U-shaped in time to expiry, worst well before the event and in the last minutes; this is time to expiry in sports, not age since listing); Selfmaker662 (LessWrong, 16 and 30 Nov 2026, full text; below); Link and Hommola (HEC Paris MIF thesis, abstract, literature review, sections 1 to 3; below); Jörnell-Perez (Lund MSc, spread dynamics); Augenblick-Rabin (QJE 2021); *Crowds Believe in You* (Chen, Zheng, Zhu, 2610.40324; 90% of external markets and 95% of self-created markets open at the default 50%, and the first day moves external-market prices 4.5pp toward NO; T012 had said 95% of markets); the official Polymarket fee page. **Seen only** (title or abstract): Page and Clemen 2013, Burgi-Deng-Whelan (Kalshi), Zitzewitz (PredictIt), Akey et al., Bartlett-O'Hara, Gruener (Luis Phillip Gruener, SSRN 6863546, "Are Short-Horizon Crypto Prediction Markets Calibrated? Evidence from 209,000 Polymarket Contracts, and a Cautionary Note on Inference with Pooled Strategy Entries": **unopened after two attempts**, SSRN returns 403 and OpenAlex has no abstract; the title concerns short-horizon crypto contracts, so "our exact problem" is not established; its one citing paper is on five-minute bitcoin markets, not on calibration), SSRN 7151878, 7735339, 7746178 and 7766558, Becker (press summaries only), Dubach (2604.24366) and Kurg (Zenodo 24164214), the Kalshi fee PDF. Forward-citation lookups after the sealed result (T022, OpenAlex) on Cardozo (4 citing papers), Kampakis (0), Chen et al. (1) and Dubach (24) found none on listing age. Earlier lookups ran on Page-Clemen, Snowberg-Wolfers, Wolfers-Zitzewitz 2004, Manski 2006, Thaler-Ziemba, Harvey-Liu-Zhu, Augenblick-Rabin, Taleb, Thorp, Bailey-Lopez de Prado (OpenAlex; lists in `work/scholar_lit/fc_*.txt`).

| Item | Verdict | Basis |
|---|---|---|
| K6 = F1, mid and high prices over-priced shortly after listing on Polymarket | **partially known as a stylised fact (unrefereed); apparently new as an out-of-sample test registered (in the session transcript, with hashes; not in an external registry) before the sealed set was opened, whose registered claim is the GROSS sign; net-of-cost figures are descriptive (break-even half-spread), not a registered test** | An age-anchored version exists on a blog: Selfmaker662 (LessWrong, 16 and 30 Nov 2026, opened) measures Polymarket calibration at 1, 7 and 30 days after opening (Becker data, regex plus LLM junk filter, volume at least $1,000) and finds YES over-priced: a market priced 50% resolves YES about 40% (log-odds shift -0.42, 3,742 "nothing happens = NO" markets), larger on Manifold; no age profile, bands, fees, spreads or clustering. Not found: any refereed paper or preprint that bins Polymarket by days since listing. Closest otherwise: the Manifold first-day repricing, spread dynamics, thin-market weighting. Re-run after the sealed result (T022): forward citations and title/abstract searches found nothing else; Gruener unopened. |
| End-day and end-week clustering inflating standard errors | not found in the papers opened, so "apparently new" is not established (Gruener's title concerns inference with pooled strategy entries and is unopened) (the 1.6 to 2.4 is event to end-day for the draft rules S1/S2 in discovery; sealed F1: 1.19 then 1.27) | none of the opened papers does it; Gruener unopened |
| Kelly = KL, no-trade band, Hoeffding on clusters, `sqrt(2 ln K)` | **textbook** (Kelly 1956, Cover-Thomas, Hoeffding 1963, Massart; recalled, not re-opened) | do not present as new |
| Fee-adjusted Dutch book with the exact quadratic-fee identity and the sandwich | **apparently new as stated, elementary** | a lemma, not a result; searched on titles and abstracts |
| Lemma A (clocks), variance budget | known in spirit (Kampakis et al.; Augenblick-Rabin Prop. 1 on Betfair) | |
| Frame lemma F | known as the volume trap (Koroleva, 5 Nov 2026, opened; Kampakis uses pre-cutoff committed volume, opened) | |
| Carry band | partially known (Page-Clemen, Gebele-Matthes) | |

Literature context that a reader should have: the favourite-longshot bias is robust in the literature but small compared with costs, its sign depends on the aggregation unit (Cardozo et al.), and the same venue shows a mid-life calibration with distortion near expiry on Kalshi sports (Moshrefi). Nothing here contradicts these; F1 is a different object (age since listing, mid to high prices, NO side). One opposing result: Link and Hommola (HEC Paris MIF thesis 2025-26; Polymarket sports, 4,363 contracts, Aug 2025 to Apr 2026; hold-to-maturity, touch-once, per-integer test) report mid-probability contracts **under**-priced (+2.0pp, peak +4.2pp near 0.45), weakening after Feb 2026. The frame differs (sports, touch-once, no age clock); the council has not checked the sports share of the sealed set.

---

## 9. Caveats that the sealed set does not remove

1. **The band, the age and the "no mechanism" wording were chosen after seeing a 240-cell surface.** F1 is a replication of a post-hoc rule on fresh data, not a pre-specified discovery. The replication is strong (p at the floor under three clusterings); the *size* is not a prediction one should lean on (discovery +14.3%, sealed +9.9%, and the band-by-band return is dominated by the highest YES prices).
2. **The frame.** Lifetime volume at least $20k, lifetime at least 3 days, resolved only. Lifetime volume is look-ahead (Lemma F): "markets that later traded $20k" are not the set a trader sees at age 3. "The gap is present in all lifetime-volume terciles" has no power against truncation, which would show in every tercile (HERETIC T024; checked, discovery, `work/heretic_T022_frame_volume.py/.out`): inside the F1 band, gross per contract by lifetime-volume sextile is 7.2 / 3.7 / 4.4 / 1.8 / 2.9 / 7.3c, U-shaped and largest next to the $20k threshold, and the log-volume coefficient given price is -0.0003 (se 0.021). A 4.5c gap would need YES outcomes to clear $20k 16 to 35% less often than NO outcomes at the same price (odds ratio 0.84 at p = .5, 0.66 at .9; arithmetic re-checked). That is not measurable here, and the sealed set shares the frame.
3. **Right-censoring and the sample's end.** The sealed set is markets resolved by the listing stop in April 2026 (scheduled end-days listed up to 2026-10-31 are markets that closed early); markets still open at that stop are absent, so the age mix of the sealed set is not that of a trader's opportunity set. The 581 split-by-realised-end straddlers remain by design.
4. **Only Polymarket.** No Kalshi, no PredictIt, no Manifold lead surface. The result says nothing about other venues.
5. **The price is a daily price of unknown type**; **spreads are assumed** (2c half-spread, symmetric, constant); depth and capacity are unknown. The gross includes any skew of prints toward the YES ask: at the snapshot half-spread of 1.5c that explains at most a third of about 4.5c, and the break-even halves if prints sit at the ask. Section 7 treats print noise as market error, while the HERETIC's E1 says prints are stale; the same doubt applies to the age-3 print (HERETIC T024).
6. **Fees:** 74% of sealed markets have `fees_enabled`, discovery 0.4%. The fee schedule is a keyword guess (8 classes, 29% other, `conservative` = per-class maximum of two disagreeing sources), so net figures are stress numbers and can move by a point or two. Behaviour may change under taker fees and maker rebates in either direction; the gross edge need not carry over from discovery to the fee era (it did, at 69%).
7. **Edge decay.** The sealed halves are +5.5% and +1.1% net (F1) and +9.0% and -3.3% (F2). Discovery net halves for K6 also fell (+14.7 to +9.2, +10.9 to +5.9; only the gross thirds rose), and the longshot slope decays by era and the INTUITIONIST's age law halved in D2. A pattern of this kind is the standard candidate for erosion once traded.
8. **Per-dollar versus per-contract.** The estimand is dominated by YES prices of 80-95c (+39.6% per $ against +6.5% at 35-50c in discovery) while the per-contract gain is about 5c everywhere; a reader should not scale the headline to dollars deployed.
9. **Intersection testing is conservative for the decision and the net claim fails it:** the net return of F1 at 2c is nominally positive (descriptive; net tests were not authorised) under end-day (p 0.026) and event (p 0.009) clustering and not under end-week (p 0.069).
10. **Unknown resolution risk** is not priced (frame drops 50-50 and invalid).
11. **Edits to `end_sched`.** `end_sched` is the final `endDate`; 20% of discovery markets show it more than a day after the last observation, so it is mostly the original schedule, but retro-edits (postponements) cannot be seen.

---

## 10. What remains open, and the programme for the next session

**Open questions the data could answer next**
1. **Does the pattern survive on fresh data in a new regime?** The newest eight months (April to December 2026) were not fetched. A second sealed set, built by someone who does not read outcomes with the same code and frame, would give about 240 more end-days (the architect's recommendation of T011, still the best action). One new registration, the same F1 (not tuned), one shot.
2. **Is it a standalone premium, an age effect, or ladder over-round?** Needs `event_n_markets` (event size from metadata), `vol_a1`, `vol_a3`, `vol_a7` (cumulative volume at the signal time, the ex-ante version of the frame filter), both from `raw/` metadata by the builder. Then: the discriminating old-market spec (legs only, expected near zero, which C1 is not), and the standalone rule at ages 14 and 30 (discovery +22% and +21%).
3. **Spread and depth at age 3.** A time series of bid, ask and depth for new markets (collected forward, public order-book calls, no trading) would decide the label: the registered "edge" condition (a measured half-spread of at most 2c) is a data question. Dubach (2604.24366) and Kurg (Zenodo 24164214) bear on spread and depth in general; none reports spread by age.
4. **Beta-neutral test for crypto ladders** (HERETIC C-H6): pair NO on "above" rungs with YES on "below" rungs of the same ladder; not run (214 "below" markets in discovery).
5. **P5 (INTUITIONIST):** overround of complete neg-risk events; needs complete events.
6. **The unopened papers**: Gruener (SSRN 6863546; the title concerns short-horizon crypto contracts and pooled strategy entries, not shown to be our problem; SSRN returned 403 twice); the SCHOLAR's Becker (72M Kalshi trades) press summaries disagree on direction. Open both before any claim of novelty is finalised.
7. **Longshot and favourite bounds.** S3 (MDE 1.3 to 1.5c on the new window), S5 and S6 are data-independent bound shots that would turn "not wrong by more than x" from a discovery statement into a sealed one. They did not need alpha; they cost shots, and the council chose not to spend them before F1.

**Mathematics still wanted**
- A Lean (or proven) statement of the **studentised sign-flip** size under the end-day and end-week structure (an Azuma or Freedman form over end-day blocks; Mathlib has Azuma-Hoeffding for conditionally sub-Gaussian increments, but no Ville inequality and no conditional Hoeffding lemma). The decision test of this session is justified by checked size, not by a theorem.
- A Bernstein-type improvement of `cluster_test_valid` using the variance bound `(sum_i sd_i)^2` (Cauchy-Schwarz) per cluster, which would make the formalised test usable on a longshot rule.
- Lean for Lemma A (optional sampling) and Lemma F (Bayes).
- A dependency-graph effective sample size (Janson; fractional chromatic number) for events linked by shared resolution week: hoped, not stated.
- The `sqrt(2 ln ln n)` price of nested families: simulation only.

**Not done in this session:** a figure suitable for a 2:3 paper-style page with theory around a central visualisation was not produced (`work/figures/` does not exist); the break-even half-spread against the measured spread would be its natural centre. The stand-behind round took place in T022 to T026 (five members; the SKEPTIC's is T028, section 15) and its edits are in this draft (section 14).

---

## 11. Errors in my own earlier turns (ARCHITECT), corrected

- **T011, tool v2** (`work/architect_T009_pm_holdout_v2.py`) did not drop markets with ask at least 1: S3 had n = 3017 instead of 1122 and its minimum detectable effect was understated by about 1.6 (SKEPTIC T015). Corrected in the merged tool.
- **T011, power:** I wrote that no realistic mid-price edge was testable in the sealed window (power 3 to 7% at the discovery estimate, MDE 20 to 27c). That was for the old window (about 55 end-days) and for rules S1/S2. The final window had 272 scheduled end-days and the registered F1 had MDE80 about 10.6%; F1 rejected. The claim was true of its own numbers, and the plan changed with the data.
- **T011, Dutch book remark** ("an unlisted other outcome is the risk"): wrong direction for the NO basket (SKEPTIC T015); the docstring "break-even `r/(1-r)` exact" needed `ymax -> 0` (section 6).
- **T007 and T011, the weighted-Holm 12-slot plan**: superseded by the fixed sequence of T017 and not used.

---

## 12. Every file

**Transcript and notes:** `transcript.md` (T001 to T026; this report is T021's content, revised in T027); `holdout_log.jsonl` (shots 1 to 3, each with a `started` and a `result` record); `state.json`; `members/*_notes.md`; `problem.md`; `work/pmdata_README.md` (the data README copied from `~/pmdata/README.md`).

**Tools:** `tools/pm_fetch.py`, `tools/pm_build.py` (sha256 above, unchanged), `tools/pm_seal.py` (sha256 above), `tools/pm_holdout.py` (merged tool of record, sha256 above); superseded copies `work/craftsman_T009_pm_holdout_OLD.py`, `work/craftsman_T012_pm_holdout_PRE_MERGE.py`, `work/craftsman_T018_pm_holdout_v3_PRE.py`, `work/architect_T009_pm_holdout_v2.py`.

**Registered specs:** `work/pm_specs_final/F1_overpriced-NO-age3.json`, `F2_overpriced-NO-age3-standalone.json`, `C1_control-NO-ps7-life23plus.json` (hashes `f0742588389c9aa4`, `0c5cd3e2a282b449`, `e852e8060ef8ff1a`); leaky tests `work/pm_specs_final/tests/`; superseded `work/pm_specs_final/superseded_T016/`; drafts `work/pm_specs/S1..S7_*.json`.

**Discovery analyses.** CRAFTSMAN: `work/craftsman_T009_*` (audit, surface, ledger 697 rows `craftsman_T009_ledger.csv`, candidates, bootstrap coverage, `craftsman_T009_run_all.sh`), `work/craftsman_T016_*` (K6 age, controls, edge tables, gate tests, `craftsman_T016_candidates.csv`), `work/craftsman_T018_run_test.py/.out`. HERETIC: `work/heretic_T000_anticipation_artifact.py`, `work/heretic_T012_e1..e6*.py/.out`, `heretic_T012_ledger.csv`. INTUITIONIST: `work/intuitionist_T012_{common,a..i,agelead,explore}.py`, `intuitionist_T012_relax_theta.npy`, `intuitionist_T002.md`. SKEPTIC: `work/skeptic_T012_{gates,k6,power,frame}.*`, `work/skeptic_T017_{gates,c1,size}.*`. SCHOLAR: `work/scholar_lit/` (papers and forward-citation lists), `work/scholar_T002_kelly_kl.py`, `work/scholar_T002_turn.md`, `work/scholar_T012_turn.md`. COORDINATOR: `work/coordinator_spread_snapshot.csv`. HERETIC T022: `work/heretic_T022_frame_volume.py/.out`. SCHOLAR T022: `work/scholar_T022_standbehind_edits.md`. CRAFTSMAN T026: `work/craftsman_standbehind_turn.md`. ARCHITECT: `work/architect_T027_apply_edits.py` (this revision; pre-edit copy `work/architect_T027_writeup_PRE_EDIT.md`), `work/architect_T002_checks.py`, `work/architect_T009_proofs.md`, `work/architect_T009_cells.py`, `work/architect_T009_plan.py/.out`, `work/architect_T009_turn.md`.

**Lean:** `lean/Ouroboros/PredictionMarkets/Kelly.lean`, `DutchBook.lean`, `ClusterHoeffding.lean`, `WinnersCurse.lean`.

**Notebook:** `notebook/verified.md` V-192 to V-197 (Lean, SKEPTIC-read) and V-198, V-199 (the sealed result and the drift, T021); `notebook/conjectures.md` C-129 (YES premium) and C-130 (mechanism open); `notebook/dead_ends.md` D-087, D-088 and D-089 (calibration maps and longshot-vs-lead), D-090 (neg-risk Dutch book, stale prints), D-091 (carry), D-092 (crypto "above" beta); and from T027 V-200 (frame-gap facts, HERETIC T024) and C-131 (frame truncation, open).

---

## 13. Credits by member

- **COORDINATOR**: the build (and its first leaks, found by the council), the discovery/sealed split, the freeze, the sealed rebuild and audit, the spread snapshot, the three shots and their reporting (T001, T019, T020).
- **CRAFTSMAN**: the leak audit and fixed columns (T009), the 697-row ledger, the merged and registered tool (T016, T018), the K6 controls and the three specs.
- **SKEPTIC**: the Seven Gates and their extension, every audit of tool and spec, the mark-to-market drift idea (T015), the decision rule, the fixed sequence and the wording of outcomes (T017), the Lean scope notes (V-196, V-197), D-088.
- **HERETIC**: the anticipating-clock artifact (T003), the carry conjecture, the six attacks (T013) including the stale-print Dutch book, the beta diagnosis of crypto, gate G10.
- **INTUITIONIST**: the age law, the standalone premium and the model (T014); the refutation of anchoring; the variance budget and carry-band ideas.
- **SCHOLAR**: the literature map, fee schedules and dates, the novelty verdicts (T008, T012, T022), including the Selfmaker662 anticipation of F1.
- **VISIONARY**: the dilution model (T004; its sign b < 1 for young markets is what the age clock shows) and the Brier-QV identity (proven on paper, section 6); the straight-line prediction P1 was rejected at short leads (event clustering), the sign of P2 was stated backwards and corrected, P3 holds in age and fails in lead, P4 (carry, noise against Manifold, lottery) was not supported, the by-date theta conjecture failed, and the drift surface was never run (section 5.5).
- **ARCHITECT**: the four Lean files and proofs (T007, T011), Lemma F, the plan and its supersession, the registration structure, this report.

---

## 14. Stand-behind edits applied in draft 2 (T027)

Sources: INTUITIONIST T022 (I1 to I4), VISIONARY T023 (V1 to V10), HERETIC T024 (H1 to H5), SCHOLAR T025 and `work/scholar_T022_standbehind_edits.md` (E1 to E9), CRAFTSMAN T026 (C1 to C11). All applied, with these differences of wording or number:
- The label uses the VISIONARY's 3.5c (lower bound 2.3c) in place of the HERETIC's "about 3c", and carries the HERETIC's frame qualification; the COORDINATOR's "about 3c" is retired.
- INTUITIONIST I1 and I2 are applied as arithmetic that I re-computed (legs-only part of F1 +9.4% per $, 4.7c per contract; T022 had 9.3 and 4.8, a rounding difference). His phrase "falsified in size" is softened to "not reproduced": the contrast was never a registered test, F2 and F1 overlap, and the standalone shift is kept as a discovery pattern.
- VISIONARY V8 ("false" to "not supported") is extended to every place the seeding story was called refuted (section 0, 2.2, 4.4, 5, 7); the notebook entry D-088 keeps its original title.
- CRAFTSMAN C1 and C2 were re-counted (38 gate tests, 379 p-valued ledger rows); C3 (K2/K3 break-even and untradable counts) and C6 (sealed standard errors) were re-read from the files; C7, C8 and C11 are taken from his turn.
- T021's own text and the T022 to T026 turns are not edited (the transcript is append-only); where they differ from this draft, this draft governs.
- Notebook (T027): the HERETIC's frame-gap facts are V-200 (checked, discovery: volume-sextile profile, logit coefficient, odds-ratio and print-skew arithmetic) and C-131 (frame truncation as a possible part of the gap; open).

---

## 15. SKEPTIC stand-behind (T028) and what is explicitly not claimed

**Fixes applied by the SKEPTIC to draft 2 (all precision, none changes a number):** (1) header: the SKEPTIC's stand-behind is recorded; (2) section 0, "that nobody had looked at" became "whose outcomes nobody had read" with the T019 / log basis; (3) section 0, 3.2 table and 4.1: "p = 5e-5" is the Monte Carlo floor of 20,000 sign flips, so "at most 5e-5"; (4) 2.1: "the effect on sealed outcomes was mild" rested on one observation (69% of discovery, 1.4 combined se), now stated as such; (5) section 8, F1 verdict: "pre-registered ... net-of-cost test" overclaimed (the registered claim is the gross sign, net tests were not authorised, registration is in the session transcript and not an external registry), reworded; (6) section 8, clustering row: "apparently new" downgraded to "not found in the papers opened" because Gruener (inference with pooled strategy entries) is unopened; (7) section 10, "SKEPTIC pending" updated. Pre-edit copy: `work/skeptic_T028_writeup_PRE_EDIT.md`.

**Not claimed anywhere in this report, and not to be claimed from it:** an edge, or tradability; a measured historical spread, depth or capacity; a mechanism (seeding not supported, standalone premium not reproduced, dilution believed only); that the effect is confined to young markets, or is not beta, or exists outside lifetime volume at least $20k, or outside Polymarket; the size "+9.9%" as a forecast (per-dollar size is dominated by 80-95c YES prices; the registered claim is the sign); any net-of-cost test (net p-values and CIs are descriptive and uncorrected); any sealed bound on longshots, favourites, calibration or carry (none was fired); the studentised sign-flip test in Lean (checked by simulation only); that the effective number of independent discovery tests is known; novelty beyond "not found in the papers opened" (Gruener unopened, Becker press summaries only).

**Shots:** 3 of 12 used (F1, F2, C1; hashes `f0742588389c9aa4`, `0c5cd3e2a282b449`, `e852e8060ef8ff1a`), 9 in reserve, none planned; any further shot on this sealed set is a post-result hypothesis.
