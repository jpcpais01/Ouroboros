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
