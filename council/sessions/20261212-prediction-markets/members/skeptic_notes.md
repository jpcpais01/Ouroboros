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
