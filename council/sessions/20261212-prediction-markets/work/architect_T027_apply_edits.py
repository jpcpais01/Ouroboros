#!/usr/bin/env python3
"""ARCHITECT T027: apply the stand-behind edits (T022-T026, Scholar E1-E9) to writeup.md.
Every replacement must match exactly once (else the script stops and writes nothing).
Pre-edit copy: work/architect_T027_writeup_PRE_EDIT.md"""
import sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent / "writeup.md"
text = W.read_text()
lines = text.split("\n")

# ---- Section 0 paragraph (lines 27-47, 1-indexed) replaced as a block ----
assert lines[26].startswith("**One pattern replicated out of sample"), lines[26][:60]
assert lines[46].endswith("with the scope limits in section 6."), lines[46][-60:]
SEC0 = """**One pattern replicated out of sample, in its gross form; nothing was shown to be an edge.** On Polymarket, buying the NO
side of a market at the price observed three days after its listing, when the YES price is between 35c and 95c, and holding
to resolution, earned a positive gross return in discovery (+14.3% per $ in the 6,222 band markets of 20,404, 583 scheduled end-days) and again
in a sealed holdout of 18,509 markets from 272 scheduled end-days that nobody had looked at: **+9.9% per $ (95% CI
6.7 to 13.2; n = 7,709; one-sided studentised sign-flip p at its floor of 5e-5 under end-day, end-week and event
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
fee-adjusted Dutch-book condition; Hoeffding on cluster sums; the winner's-curse bound), with the scope limits in section 6."""
lines[26:47] = SEC0.split("\n")
text = "\n".join(lines)

R = []  # (old, new)


def rep(old, new, count=1):
    R.append((old, new, count))


# ---- header and legend ----
rep("**Progress report, draft 1** (ARCHITECT, T021), written after the",
    "**Progress report, draft 2** (ARCHITECT; draft 1 was T021; draft 2, T027, applies the stand-behind edits of T022 to T026, listed in section 14), written after the")
rep("holdout result (T020). The stand-behind round of the other members has not happened yet: nothing below is signed by anyone\nbut its author, and the SKEPTIC's labelling rule",
    "holdout result (T020). Five members (INTUITIONIST, VISIONARY, HERETIC, SCHOLAR, CRAFTSMAN) stated in T022 to T026 what they stand behind, each subject to edits that are applied below; the SKEPTIC has not yet re-read this draft, and nothing here is signed as a whole. The SKEPTIC's labelling rule")
rep("- ***artifact**: shown to be produced by the data pipeline or the analysis, not by the market;*\n",
    "- ***artifact**: shown to be produced by the data pipeline or the analysis, not by the market;*\n"
    "- ***beta**: a pattern accounted for by market-wide exposure (for example a short crypto position in a falling market), not alpha; it is not an artifact in the sense above;*\n"
    "- ***null** (a discovery test whose interval excludes anything tradable), **not supported** (tested, no test in favour, not shown false), **dead** (negative net of cost or risk in discovery); none of the three was put to the sealed set;*\n")

# ---- 1.1 ----
rep("56% singleton\n  events, largest event 32 markets", "56% of events\n  singletons (25.5% of markets), largest event 32 markets")
rep("applied only to markets deployed after each\n  activation date (SCHOLAR T012, opened from the official docs and a thesis).",
    "applied only to markets deployed after each\n  activation date (rates and formula: official docs fee page; activation dates: the Jörnell-Perez Lund thesis, which cites news sources, since the official page gives no dates; secondary pages differ on rates; SCHOLAR T012, T022).")

# ---- 1.2 ----
rep("a whitelist gate on the parsed query (40 gate tests, `work/craftsman_T016_gate_tests.out`)",
    "a whitelist gate on the parsed query (38 gate tests, failures 0, `work/craftsman_T016_gate_tests.out`; T016 and T018 said 40, a miscount)")

# ---- 1.3 ----
rep("end-day clustering inflates the standard\n  error by 1.6 to 2.4 (T011, checked) and end-week by a further 1.2 (F1) to 1.3 (drift). The decision rule uses both.",
    "for the draft rules S1/S2 in discovery, end-day clustering inflated the event-clustered standard\n  error by 1.6 to 2.4 (T011, checked). For the sealed F1 the standard errors are .0138 (event), .0164 (end-day, 1.19 times event) and .0209 (end-week, a further 1.27); for the drift 1.3. The decision rule uses end-day and end-week.")

# ---- 2.1 ----
rep("of which **375 are formal tests with a p-value**.", "of which **379 rows carry a p-value** (re-counted from the file in T027).")
rep("**Honest count: at least 375 formal tests,", "**Honest count: at least 379 p-valued ledger rows,")

# ---- 2.2 table ----
rep("| 3 | Calibration is within a few points almost everywhere | logit slopes 0.92 to 1.14 at every lead | weak **pattern** |",
    "| 3 | Calibration is within a few points outside F1 (not \"not wrong\") | scheduled-clock logit slopes 0.92 to 1.14 at every lead; **age clock: 0.87 at age 1** (Wald p 5e-27), 0.91 at age 3; intercepts -0.01 to -0.34 (`work/craftsman_T009_slopes.csv`) | weak **pattern** |")
rep("contrast +0.277 (D1) and +0.272 (D2), end-week clusters, z 5.2 | **pattern**, stable inside discovery; its sealed cousin is F2 (below) |",
    "contrast +0.277 (D1) and +0.272 (D2), end-week clusters, z 5.2 | **pattern**, stable inside discovery; **not reproduced in the holdout** (F2 rejects, but F2 minus legs is about +2 +/- 5 per $ against about +20 predicted; section 7) |")
rep("| 5 | **New-listing over-pricing of mid and high prices (K6 = F1)** |", "| 5 | **New-listing over-pricing of mid and high prices (K6 = F1), within the sampling frame** |")
rep("| 7 | The effect is price drift: mark-to-market of the age-3 to age-7 price | mean -2.84pp, t -6.0 (end-day); exit gross +9.4% (t 4.8), break-even 1.8c |",
    "| 7 | Part of the effect is price drift: mark-to-market of the age-3 to age-7 price (sealed: **4.95 of the 9.87 points** of gross arrive by age 7) | mean -2.84pp, t -6.0 (end-day); exit gross +9.4% against +14.3% held (t 4.8), break-even 1.8c |")
rep("| 10 | Longshot rules net of cost | K2/K3/K3b (NO below 5c): net -0.1% to -1.1%, break-even about 0.25c |",
    "| 10 | Longshot rules net of cost | K2/K3/K3b (NO below 5c): net -0.1% to -1.1%; break-even about 0.9c for K2/K3 (gross +0.9/+1.0% against 1.0% cost), none for K3b (gross -0.04%); about 0.25c is S3's |")
rep("| **false** (D-088; three tests: SKEPTIC, INTUITIONIST, CRAFTSMAN) |",
    "| **not supported** (three tests: SKEPTIC, INTUITIONIST, CRAFTSMAN; recorded as D-088) |")
rep("| **artifact** (stale last-trade prints; HERETIC E1) |", "| **pattern, consistent with stale last-trade prints** (HERETIC E1; not tested with bids and asks) |")
rep("| **artifact** (short-crypto beta in a falling market; HERETIC E3) |", "| **beta**, not alpha (short-crypto exposure in a falling market; HERETIC E3) |")
rep("| 6 fits, 2 directions: log-loss gain +0.00002 to +0.0016, one -0.0019 |", "| 6 fits, 2 directions: log-loss gain -0.0019 to +0.0016, 4 of 6 negative |")
rep("the sealed set; nothing else in the 700-row ledger", "the sealed set; nothing else in the 700-row ledger", 0)
rep("nothing else in the 700-row ledger survives end-day clustering, halves, doubled costs and the profit-concentration gate.*",
    "nothing else in the 700-row ledger survives end-day clustering, halves, doubled costs and the profit-concentration gate.* (ARCHITECT, T027: in the sealed holdout the standalone-versus-legs part of this sentence was **not reproduced**, section 7.)")

# ---- 3.2 ----
rep("| discovery value (gross, net break-even) | +14.3% (se 2.7); 4.8c |", "| discovery value (gross, net break-even) | +14.3% (se 2.7); 4.8c with no fee (3.8c with the conservative fee, as in the sealed 3.45c) |")
rep("that contrast is descriptive only (not\n  tested) and the design cannot separate \"standalone premium\" from \"age dilution\" (section 7).",
    "that contrast is descriptive only (not\n  tested) and the design cannot separate \"standalone premium\" from \"age dilution\" (section 7). From the log (ratio of sums): the legs-only part of F1 is about +9.4% per $ (4.7c per contract), against F2 +11.4% (4.5c).\n- **The net rows of the table are descriptive.** Net tests were not authorised by the registration (section 1.4), so the net p-values and intervals are nominal, not corrected, and not decisions.")
rep("(discovery thirds showed no such decay; not tested; section 9.7).",
    "(not tested; section 9.7). Discovery net halves also fell, +14.7 to +9.2 (CRAFTSMAN T016) and +10.9 to +5.9 (SKEPTIC T017); only the gross thirds rose (+12 / +14 / +17%).")

# ---- 3.3 ----
rep("median **full** spread 2c at age at most 1 day, 3c at 1 to 3 days and at 3 to 7\n  days",
    "median **full** spread 2c at age at most 1 day, 3c at 1 to 3 days and at 3 to 7\n  days (n = 83, 140 and 186 live markets in the three age bins)")
rep("which is consistent.", "which is consistent. Dubach (arXiv 2604.24366, Polymarket order-book microstructure, 52 days, 600 markets; half-spread 650 to 900 bps in the lowest-probability decile) and Kurg (Zenodo 24164214, displayed depth and cost of size, seen via abstract) bear on spread and capacity, but none reports spread by age; they do not change \"no historical spread was measured\".")

# ---- 4.1 ----
rep("C1 is consistent with, and does not prove, an age effect (its composition is 79% legs).*",
    "C1 is consistent with, and does not prove, an age effect (its composition is 79% legs).*\n\n(The sentence is quoted as registered. ARCHITECT, T027: 79% legs is the **discovery** mix; the sealed mix of C1 was not reported. The label of section 0 adds the frame qualification, which the registered sentence did not carry.)")
# ---- 4.2 ----
rep("the net is significant under end-day clustering (p = 0.026) and not under end-week clustering (p = 0.069), so",
    "the net is nominally significant under end-day clustering (p = 0.026, descriptive: net tests were not authorised) and not under end-week clustering (p = 0.069), so")
rep("The maximum label is \"replicated gross pattern, tradability undetermined\"; the COORDINATOR's addition, adopted here, is \"net-positive only at half-spreads below about 3c\".**",
    "The maximum label is \"replicated gross pattern, tradability undetermined\"; the COORDINATOR's addition \"net-positive only at half-spreads below about 3c\" is replaced here by the measured break-even, 3.5c with 95% lower bound 2.3c under the assumed fee schedule, and the label carries the frame (section 0, after the HERETIC, T024).**")
# ---- 4.3 ----
rep("It is 79% neg-risk legs, where F1 itself is weak and decaying (discovery: +5% gross at age 3), so it was expected near zero whatever the truth",
    "In discovery it is 79% neg-risk legs (the sealed mix was not reported), where F1 was weak (discovery: +5% gross at age 3; in the sealed log the legs-only part of F1 is about +9%), so it was expected near zero whatever the truth")
rep("C1 cannot rule out that the over-pricing is not confined to young markets**", "C1 cannot rule out that the over-pricing is not confined to young markets** (it is a composition-limited control)")
# ---- 4.4 ----
rep("the gross pattern is a calibration gap of about 5c per contract in a specific frame, inside a spread that is unmeasured.",
    "the gross pattern is a calibration gap of 4.7c per contract in the sealed set (52.2% hit rate against a mean NO price of 0.475; discovery about 5c) in a specific frame, inside a spread that is unmeasured.")
rep("F2 stays positive for standalone binaries and discovery says it does not decay with age; the F-names carry no age claim after T018.",
    "F2 stays positive for standalone binaries, and the legs-only part of F1 is also positive in the sealed log; the F-names carry no age claim after T018.")
rep("- Not \"the seeding mechanism\": refuted three times (section 7).",
    "- Not \"the seeding mechanism\": three tests found no support for it (section 7).\n- Not \"not beta\": F1 is not shown to be non-beta. In discovery the crypto-like markets earn +30.6% against 5.9% and 7.9% for the other two groups; the split of the sealed F1 was not reported; the sealed end-day profile is diffuse (largest cluster 2.6% of capital), which is weak evidence only (HERETIC T024).")

# ---- 5 ----
rep("break-even 0.25c; 1,120 to 1,706 more contracts per rule untradable at a 1c spread)",
    "break-even about 0.9c for K2/K3 and none for K3b, 0.25c being S3's; 1,120 to 2,274 more contracts per rule untradable at a 1c spread)")
rep("The 50c-seeding mechanism: false (D-088 and sections 2.2 row 11).", "The 50c-seeding mechanism: not supported by three tests (D-088 and section 2.2 row 11).")
rep("The Visionary's straight line in logit space: rejected at the shortest leads (curvature -0.022 [0.005] at `p_s1`, z about -4).",
    "The Visionary's straight line in logit space (P1): rejected at the shortest leads (curvature -0.022 [0.005] at `p_s1`, z about -4; stated at event clustering, not re-done under end-day).")
rep("was stated backwards (T011 note) and was corrected.",
    "was stated backwards (T011 note) and was corrected; the model's own sign (slope b below 1 for young markets, i.e. young mid and high prices over-priced) is what the age clock shows, and is the INTUITIONIST's mechanism (section 7). P3 (slope rising to 1) holds in age and fails in lead. P4: carry is not supported (item 4), the Manifold slope b = 1.4 above 1 contradicts the noise signature that P4a predicted, and the lottery signature (bias confined to prices below 0.10) is absent on Polymarket (no significant longshot cell on the scheduled clock). The by-date theta conjecture failed (S7, net -0.5%). Pennies (K1) died net of risk (item 7). The VISIONARY's drift surface (T004 section 2) was never run; the SKEPTIC's age-3 to age-7 drift (step 3) is one cell of it.")
rep("a \"Dutch book\" is a stale last-trade print:", "a \"Dutch book\" is consistent with a stale last-trade print:")
rep("the crypto rule is beta (top 5 days carry 49% of the profit;", "the crypto rule is explained by beta (top 5 days carry 49% of the profit;")
rep("**Where the market is not wrong (the clean negatives with their widths):** the calibration slope is within 0.92 to 1.14 at every lead;",
    "**Where the discovery data show the market not wrong by more than a few points (the clean negatives with their widths):** outside F1 the calibration is not wrong by more than a few points: on the scheduled clock the logit slope is within 0.92 to 1.14 at every lead (on the age clock it is 0.87 at age 1, Wald p 5e-27, and the intercepts run from -0.01 to -0.34, so \"not wrong\" is too strong);")

# ---- 6 ----
rep("(about 700 formal cells)", "(about 700 ledger rows, 379 with a p-value)")
rep("**Believed, not proven:** nested one-parameter families pay about `sqrt(2 ln ln n)` rather than `sqrt(2 ln K)` (simulation: 1.53 against 2.74 for the maximum of 200 independent normals); Brier equals the expected remaining quadratic variation (known: Augenblick-Rabin 2021).",
    "**Proven on paper (VISIONARY T004, edit T023), not in Lean:** if `p_t = P(y = 1 | F_t)` is a martingale on a finite grid with `p_T = y`, the increments are orthogonal (`E[Dp_i Dp_j] = 0` for `i < j`, tower property), so the Brier score of `p_0`, `E(y - p_0)^2`, equals the expected remaining quadratic variation `E sum (p_{i+1} - p_i)^2`; known (Augenblick-Rabin 2021). It holds for prices that are conditional probabilities at stopping times, not as a statement about the data. **Believed, not proven:** nested one-parameter families pay about `sqrt(2 ln ln n)` rather than `sqrt(2 ln K)` (simulation: 1.53 against 2.74 for the maximum of 200 independent normals).")

# ---- 7 ----
old7a_start = "- *Standalone premium:* a level shift of about `kappa = 0.26` logit that does not decay with age"
rep(old7a_start, "- *Standalone premium (discovery **pattern; not reproduced in the holdout**):* a level shift of about `kappa = 0.26` logit that did not decay with age in discovery")
rep("Reason believed: neg-risk complete sets (mint, merge, convert) pin the sum near 1 so a YES premium on one leg is a NO discount on another and is arbitraged away; a standalone binary has no such constraint. **Hoped, not shown:** a direct test needs the order book.",
    "**Sealed arithmetic (INTUITIONIST T022, re-computed by me from `holdout_log.jsonl`; ratio of sums, descriptive, unregistered, the covariance of F2 with F1 ignored):** the legs-only part of F1 (F1 minus F2) is about +9.4% per $ (4.7c per contract; T022 rounded to 9.3 and 4.8), against F2 +11.4% (4.5c); F2 minus legs is about +2 per $ (se about 5) and about 0 in cents, whereas discovery had F2 about +26% against legs +5 to +7%, so the standalone shift predicted a contrast of about +20 and the observed one is roughly 3 se below it (crude). F2 was also the more post-hoc cut, so winner's curse is the cheap reading. Reason once given: neg-risk complete sets (mint, merge, convert) pin the sum near 1, so a YES premium on one leg is a NO discount on another and is arbitraged away, while a standalone binary has no such constraint; this is now only **hoped**, and a direct test needs the order book.")
rep("**Falsified:** (1) listing-seed anchoring (three independent tests; D-088);", "**Falsified or not supported:** (1) listing-seed anchoring (not supported by three independent tests; D-088);")
rep("**What the sealed result adds:** F1 and F2 both rejecting is what dilution plus a standalone premium predicts, but the F2 minus F1 contrast came out at +1.5 against a predicted 5 or more, and C1 (79% legs) is consistent with both. **The mechanism question is open.**",
    "**What the sealed result adds:** F1 and F2 both rejecting is what dilution alone predicts (believed, INTUITIONIST T022); the standalone shift predicted F2 minus legs about +20, observed about +2 +/- 5 (arithmetic from the log, not a test), and F2 minus F1 came out at +1.5 against a predicted 5 or more. Dilution (slope below 1 for young markets) stays believed, now with the legs not weak at age 3 in the sealed log; a tilt is not a level shift, so the neg-risk adding-up argument does not forbid it. C1 (79% legs in discovery) is consistent with both. **The mechanism question is open;** what was lost is the \"persistent standalone level shift carries F1\" reading, which I keep only as a discovery pattern.")
rep("a thin-market (count-weighting) account", "a thin-market (count-weighting) account", 1)
rep("Mechanism (INTUITIONIST T014), and what is falsified", "Mechanism (INTUITIONIST T014), and what is falsified or not supported")

# ---- 8 ----
rep("## 8. Novelty (SCHOLAR T008 and T012; no further search after the result)", "## 8. Novelty (SCHOLAR T008, T012, T022; the T022 re-run covered F1 after the sealed result)")
rep("Cardozo and Rivero-Wildemauwe (arXiv 2609.12878; aggregation unit flips the sign of the longshot result: -6.3c, -19.3c, +4.1c);",
    "Cardozo and Rivero-Wildemauwe (arXiv 2609.12878; the aggregation unit flips the sign of the longshot result: contract-weighted -6.3c per dollar, event-grouped +4.1c, and -19.35% when weighted by dollars paid, 588M trades; abstract and tables checked);")
rep("(2612.15568: thin markets miscalibrated, count against volume weighting flips the favourite gap, administrative-clock audit);",
    "(2612.15568: thin markets miscalibrated, count against volume weighting flips the favourite gap, administrative-clock audit; their \"freshness\" means quote staleness, 48 h since the last trade, not market age); Moshrefi (arXiv 2607.14430, Kalshi sports, 23M trades: calibration is U-shaped in time to expiry, worst well before the event and in the last minutes; this is time to expiry in sports, not age since listing); Selfmaker662 (LessWrong, 16 and 30 Nov 2026, full text; below); Link and Hommola (HEC Paris MIF thesis, abstract, literature review, sections 1 to 3; below);")
rep("*Crowds Believe in You* (2610.40324);", "*Crowds Believe in You* (Chen, Zheng, Zhu, 2610.40324; 90% of external markets and 95% of self-created markets open at the default 50%, and the first day moves external-market prices 4.5pp toward NO; T012 had said 95% of markets);")
rep("Gruener (SSRN 6863546, \"cautionary note on pooled strategy entries\": **unopened and on our exact problem**), SSRN 7151878 and 7735339, the Kalshi fee PDF.",
    "Gruener (Luis Phillip Gruener, SSRN 6863546, \"Are Short-Horizon Crypto Prediction Markets Calibrated? Evidence from 209,000 Polymarket Contracts, and a Cautionary Note on Inference with Pooled Strategy Entries\": **unopened after two attempts**, SSRN returns 403 and OpenAlex has no abstract; the title concerns short-horizon crypto contracts, so \"our exact problem\" is not established; its one citing paper is on five-minute bitcoin markets, not on calibration), SSRN 7151878, 7735339, 7746178 and 7766558, Becker (press summaries only), Dubach (2604.24366) and Kurg (Zenodo 24164214), the Kalshi fee PDF.")
rep("Forward-citation lookups ran on Page-Clemen,", "Forward-citation lookups after the sealed result (T022, OpenAlex) on Cardozo (4 citing papers), Kampakis (0), Chen et al. (1) and Dubach (24) found none on listing age. Earlier lookups ran on Page-Clemen,")
rep("| **apparently new as a Polymarket finding; mechanisms known** | no paper found that buckets Polymarket or Kalshi by days since listing; closest are the Manifold first-day repricing, spread dynamics and thin-market weighting; search was titles and abstracts on OpenAlex and the web, plus the opened papers above. **Issued before the holdout (T012) and not repeated after it.** |",
    "| **partially known as a stylised fact (unrefereed); apparently new as a pre-registered out-of-sample, net-of-cost test** | An age-anchored version exists on a blog: Selfmaker662 (LessWrong, 16 and 30 Nov 2026, opened) measures Polymarket calibration at 1, 7 and 30 days after opening (Becker data, regex plus LLM junk filter, volume at least $1,000) and finds YES over-priced: a market priced 50% resolves YES about 40% (log-odds shift -0.42, 3,742 \"nothing happens = NO\" markets), larger on Manifold; no age profile, bands, fees, spreads or clustering. Not found: any refereed paper or preprint that bins Polymarket by days since listing. Closest otherwise: the Manifold first-day repricing, spread dynamics, thin-market weighting. Re-run after the sealed result (T022): forward citations and title/abstract searches found nothing else; Gruener unopened. |")
rep("| apparently new for prediction markets | none of the opened papers does it; Gruener unopened |",
    "| apparently new for prediction markets (the 1.6 to 2.4 is event to end-day for the draft rules S1/S2 in discovery; sealed F1: 1.19 then 1.27) | none of the opened papers does it; Gruener unopened |")
rep("| End-day and end-week clustering inflating errors 1.6 to 2.4 times |", "| End-day and end-week clustering inflating standard errors |")
rep("| known as the volume trap (Koroleva; Kampakis uses pre-cutoff volume) | |", "| known as the volume trap (Koroleva, 5 Nov 2026, opened; Kampakis uses pre-cutoff committed volume, opened) | |")
rep("Nothing here contradicts these; F1 is a different object (age since listing, mid to high prices, NO side).",
    "Nothing here contradicts these; F1 is a different object (age since listing, mid to high prices, NO side). One opposing result: Link and Hommola (HEC Paris MIF thesis 2025-26; Polymarket sports, 4,363 contracts, Aug 2025 to Apr 2026; hold-to-maturity, touch-once, per-integer test) report mid-probability contracts **under**-priced (+2.0pp, peak +4.2pp near 0.45), weakening after Feb 2026. The frame differs (sports, touch-once, no age clock); the council has not checked the sports share of the sealed set.")

# ---- 9 ----
rep("The gap exists in all three lifetime-volume terciles in discovery, so I do not expect it to be a pure frame artefact, but nothing in the sealed set can show that it is not.",
    "\"The gap is present in all lifetime-volume terciles\" has no power against truncation, which would show in every tercile (HERETIC T024; checked, discovery, `work/heretic_T022_frame_volume.py/.out`): inside the F1 band, gross per contract by lifetime-volume sextile is 7.2 / 3.7 / 4.4 / 1.8 / 2.9 / 7.3c, U-shaped and largest next to the $20k threshold, and the log-volume coefficient given price is -0.0003 (se 0.021). A 4.5c gap would need YES outcomes to clear $20k 16 to 35% less often than NO outcomes at the same price (odds ratio 0.84 at p = .5, 0.66 at .9; arithmetic re-checked). That is not measurable here, and the sealed set shares the frame.")
rep("5. **The price is a daily price of unknown type**; **spreads are assumed** (2c half-spread, symmetric, constant); depth and capacity are unknown.",
    "5. **The price is a daily price of unknown type**; **spreads are assumed** (2c half-spread, symmetric, constant); depth and capacity are unknown. The gross includes any skew of prints toward the YES ask: at the snapshot half-spread of 1.5c that explains at most a third of about 4.5c, and the break-even halves if prints sit at the ask. Section 7 treats print noise as market error, while the HERETIC's E1 says prints are stale; the same doubt applies to the age-3 print (HERETIC T024).")
rep("Discovery showed no decay in K6 but the longshot slope decays by era", "Discovery net halves for K6 also fell (+14.7 to +9.2, +10.9 to +5.9; only the gross thirds rose), and the longshot slope decays by era")
rep("9. **Intersection testing is conservative for the decision and the net claim fails it:** the net return of F1 at 2c is positive under end-day (p 0.026) and event (p 0.009) clustering and not under end-week (p 0.069).",
    "9. **Intersection testing is conservative for the decision and the net claim fails it:** the net return of F1 at 2c is nominally positive (descriptive; net tests were not authorised) under end-day (p 0.026) and event (p 0.009) clustering and not under end-week (p 0.069).")

# ---- 10 ----
rep("is a data question.\n", "is a data question. Dubach (2604.24366) and Kurg (Zenodo 24164214) bear on spread and depth in general; none reports spread by age.\n")
rep("6. **The unopened papers**: Gruener (SSRN 6863546) on pooled strategy entries;",
    "6. **The unopened papers**: Gruener (SSRN 6863546; the title concerns short-horizon crypto contracts and pooled strategy entries, not shown to be our problem; SSRN returned 403 twice);")
rep("The stand-behind round (each member reads this report and says what they stand behind) is pending.",
    "The stand-behind round took place in T022 to T026 (five members; the SKEPTIC's is pending) and its edits are in this draft (section 14).")

# ---- 12 ----
rep("`transcript.md` (T001 to T020; this report is T021's content);", "`transcript.md` (T001 to T026; this report is T021's content, revised in T027);")
rep("ARCHITECT: `work/architect_T002_checks.py`,", "HERETIC T022: `work/heretic_T022_frame_volume.py/.out`. SCHOLAR T022: `work/scholar_T022_standbehind_edits.md`. CRAFTSMAN T026: `work/craftsman_standbehind_turn.md`. ARCHITECT: `work/architect_T027_apply_edits.py` (this revision; pre-edit copy `work/architect_T027_writeup_PRE_EDIT.md`), `work/architect_T002_checks.py`,")
rep("D-090 (neg-risk Dutch book is stale prints), D-091 (carry), D-092 (crypto \"above\" beta).",
    "D-090 (neg-risk Dutch book, stale prints), D-091 (carry), D-092 (crypto \"above\" beta); and from T027 the HERETIC's frame-gap facts (entries named in section 14).")

# ---- 13 ----
rep("- **VISIONARY**: the dilution model and the Brier-QV identity (T004); the sign of P2 was stated backwards and corrected by the council.",
    "- **VISIONARY**: the dilution model (T004; its sign b < 1 for young markets is what the age clock shows) and the Brier-QV identity (proven on paper, section 6); the straight-line prediction P1 was rejected at short leads (event clustering), the sign of P2 was stated backwards and corrected, P3 holds in age and fails in lead, P4 (carry, noise against Manifold, lottery) was not supported, the by-date theta conjecture failed, and the drift surface was never run (section 5.5).")
rep("- **SCHOLAR**: the literature map, fee schedules and dates, the novelty verdicts (T008, T012).", "- **SCHOLAR**: the literature map, fee schedules and dates, the novelty verdicts (T008, T012, T022), including the Selfmaker662 anticipation of F1.")

fail = 0
for old, new, count in R:
    n = text.count(old)
    if count == 0:  # optional, only if present
        if n:
            text = text.replace(old, new)
        continue
    if n != count:
        print("MISMATCH", n, repr(old[:90]))
        fail += 1
        continue
    text = text.replace(old, new)
if fail:
    sys.exit(f"{fail} edits did not match; nothing written")

# ---- section 14 ----
text = text.rstrip("\n") + """

---

## 14. Stand-behind edits applied in draft 2 (T027)

Sources: INTUITIONIST T022 (I1 to I4), VISIONARY T023 (V1 to V10), HERETIC T024 (H1 to H5), SCHOLAR T025 and `work/scholar_T022_standbehind_edits.md` (E1 to E9), CRAFTSMAN T026 (C1 to C11). All applied, with these differences of wording or number:
- The label uses the VISIONARY's 3.5c (lower bound 2.3c) in place of the HERETIC's "about 3c", and carries the HERETIC's frame qualification; the COORDINATOR's "about 3c" is retired.
- INTUITIONIST I1 and I2 are applied as arithmetic that I re-computed (legs-only part of F1 +9.4% per $, 4.7c per contract; T022 had 9.3 and 4.8, a rounding difference). His phrase "falsified in size" is softened to "not reproduced": the contrast was never a registered test, F2 and F1 overlap, and the standalone shift is kept as a discovery pattern.
- VISIONARY V8 ("false" to "not supported") is extended to every place the seeding story was called refuted (section 0, 2.2, 4.4, 5, 7); the notebook entry D-088 keeps its original title.
- CRAFTSMAN C1 and C2 were re-counted (38 gate tests, 379 p-valued ledger rows); C3 (K2/K3 break-even and untradable counts) and C6 (sealed standard errors) were re-read from the files; C7, C8 and C11 are taken from his turn.
- T021's own text and the T022 to T026 turns are not edited (the transcript is append-only); where they differ from this draft, this draft governs.
- Notebook (T027): the HERETIC's frame-gap facts, V-200 and C-131 (ids as printed by `tools/notebook.py`; see the T027 turn).
"""
W.write_text(text + ("\n" if not text.endswith("\n") else ""))
print("applied", len(R), "edits")
