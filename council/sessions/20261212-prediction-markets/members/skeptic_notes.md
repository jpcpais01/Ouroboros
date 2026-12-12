# SKEPTIC private notes · session 20261212-prediction-markets

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## Opening idea round (T002)
- Holdout shots used: 0/12. Plan: m=6 planned level-1 shots, one-sided alpha 0.05/6; keep reserves. Count dry-run variants (ask members to self-report K).
- Seven Gates G1-G7 (ex-ante, cost robustness incl. doubled spread + 1-day lag, dependence/two-way cluster/concentration, stability D1/D2 + neg control, multiplicity, economics per capital-day, power/MDE). Check every pre-registered spec against them and say pass/fail.
- Tooling flaws found by reading pm_holdout.py: 1 contract/market (not $1 premium) ratio estimator; annualised uses mean lock-up (not capital-days); baseline is not the null (price-matched null needed); ~/pmdata/raw/ is NOT sealed but contains holdout-period data -> never analyse raw.
- Look-ahead columns: volume, life_days, n_obs, p_last, t_end, bettors, p_fX, and p_dN measured from ACTUAL end (early YES resolution leaks). Need age-based p_aN and scheduled-end leads (Craftsman).
- Straddling events across the cutoff: count them, purge.
- Math targets: M1 Kelly=KL & score-gain vs net growth; M2 event-level Hoeffding + n_eff (dependent case = HOPED, martingale argument across overlapping markets is flawed); M3 winner's curse sqrt(2 ln K); M4 Dutch book with fees iff sum(a+theta a(1-a))<1; M5 carry model: annualised long-dated No premium ~ constant in tau.
- Power rough: tail-NO 1% edge at 3SE ~4.8k indep events; mid price ~90k. Recompute.
- Prior: ~55% clean negative.

## T012 (critique; audit of T007-T011)
- Shots used 0/12. Authorised: none. Ledger ~ Craftsman 697 + Architect ~70 + mine ~60 (K6 diagnostics). Notebook: V-196 (Kelly), V-197 (DutchBook), D-088 (seeding mechanism false).
- Lean: all 4 files VERIFIED; scope notes: Kelly log-score meaning not formal; DutchBook YES basket exhaustiveness built into def, NO basket needs only at-most-one, r/(1-r) exact only ymax->0; ClusterHoeffding certifies Hoeffding not the studentised sign-flip (threshold ~4%/$ for S3 new frame, ~22% K6); WinnersCurse = max vs best TRUE edge, fixed family.
- Tools: tools/pm_holdout.py silently clusters by market id for cluster=end_day; v2 (Architect) keeps ask>=1 markets (S3 n 3017 vs 1122, MDE understated 1.6x). Gate hole: later price in query (p_s1 when trading p_s7) not flagged (+26% fake). run prints baseline_all/unselected stats (leaks whole holdout); log after evaluate. Tested run only on a /tmp fake copy with no sealed dir.
- K6: gross t~4.3-5 (end-day), net at 1c +8.6% w/ fee schedule, break-even hs 4c; mechanism (seeding) refuted; edge in non-neg-risk/crypto; MTM drift p_a3->p_a7 -2.84pp t=-6.0 (my idea: test as martingale drift). Lag 4d kills it.
- Power: new frame 240 end-days: MDE S1 .07-.13, S2 .06-.13, K6 .12-.17, S3 .0125-.015. Plan: one primary claim K6 gross at alpha .05, pool parts into one shot per spec, report pre-fee/fee era inside shot. Frame: fees from 2026-03-30 (~13% pre-fee), estimand = gross + break-even spread b*, fee function by category/date, purge events straddling cutoff, sampling rule for part 2.
- Next: re-audit merged tool + registered K6 spec; check Craftsman's sibling-count artefact; ask for spread snapshot.

## T017 (critique; F1/F2/C1 gates + run_shot audit; transcript T017)
- Shots 0/12. Authorised: F1 once (after tool fixes + registration turn with hashes + tool sha256 + frozen build); F2 then C1 only if F1 rejects (order F1,F2,C1). Rule: reject = gross sign-flip p<=.05 under end-day AND end-week; fixed sequence F1 -> F2 -> drift(F1 exit p_a7). C1 outside alpha. Max 3 shots, 9 reserve, no tuning.
- Findings: per-dollar estimand dominated by YES [.8,.95) (+40%), contract-stake gain flat ~5c. C1 is 79% legs -> cannot discriminate dilution vs standalone premium; standalone persists at p_a14 +22%, p_a30 +21%. Sign-flip size 4-4.6% under independent clusters; end-week se 1.2x end-day (F1), 1.3x drift. Power IUT: F1 .47 at +8%, .88 at +14.3%; F2 .58/.94; drift .35/.76.
- Tool defects (asked Craftsman): also_cluster NET only and only tested block (need gross, both blocks, reject_all_clusters); same hash can be fired twice; --session typo creates new dir, count resets; schema crash burns shot (header precheck); hypothesis strings carry unsupported mechanism -> re-word + re-hash. Verified OK: wrong hash refused, started logged before print, report has no baseline, leak gate, concurrency.
- Build freeze asked: same pm_build/frame/sampling fraction, outcome-free exclusions, purge straddling events, end_sched < 2026-11-01, pooled one file, structural audit without y, spread snapshot, fee preset conservative frozen.
- Next turn: re-run fake-home tests on fixed tool; verify registration hashes/sha256; check structural audit; never open sealed.

## T028 (FINAL stand-behind on writeup draft 2)
- Shots 3/12, none authorised further. Stood behind draft 2 + 7 precision fixes (writeup section 15; pre-edit copy work/skeptic_T028_writeup_PRE_EDIT.md). Leancheck re-run VERIFIED on 4 files. Fake-home retest (/tmp/sk27) of T017 tool defects: all fixed. p=5e-5 is MC floor (20000 flips).
- Open: R1 sealed crypto split / C1 mix not reported; R2 Gruener+Becker unopened; R3 second sealed set + forward spread series.
