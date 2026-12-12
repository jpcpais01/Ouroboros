# CRAFTSMAN private notes · session 20261212-prediction-markets

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T(idea round)
- Data not present at idea time (~/pmdata empty). Wrote work/craftsman_T002_theory_synth.py(.out): break-even/power table, log-gain vs profit, look-ahead artifact demo (ex-post end/life_days filter creates fake NO edge), winner's curse, neg-risk Dutch book fee condition.
- Key flags raised: pm_build uses t_end = last observation (outcome-dependent) for leads and life_days filter => look-ahead. Need scheduled endDate column. History prices: mid vs last unknown, no spread.
- To do when data land: verify the look-ahead claim on actual tables (check whether t_end equals scheduled end); calibration heatmap (p x lead) by venue with event clusters; Manifold vs Polymarket logit slope; neg-risk overround vs #legs at floor; Hoeffding event-level test (T3).
- Pitfall noted: n_eff table column header in script is sloppy (edge fixed at delta=1c).

## T009 (data turn) -- done
- Scripts/outputs: work/craftsman_T009_{common,audit,surface,extra,bootcov,candidates,ledger_summary}.py, run_all.sh, turn.md, ledger.csv (697 rows), heatmap.csv, slopes.csv. tools/pm_holdout.py REWRITTEN (old copy in work/craftsman_T009_pm_holdout_OLD.py); never run `run` (an attempt to even test the refusal was blocked by the permission classifier: do not run `run` at all).
- Key numbers: p_d vs p_s differ in sharpness (Brier .064 vs .101 at lead 1), not calibration. Slopes b_s 0.92-1.14, rising with log lead (b1=+.023 [.008]); intercept a<0 (YES premium, -0.7pp at 1d to -4.9pp at 30d). Longshot overpricing decays E1->E3 (-0.55pp -> +0.97pp at p_s7). Manifold b=1.4 at lead 0. Learned maps lose D1->D2. Only strong cell: age-1..3 mid/high prices overpriced (K6, z -5 to -7), dies at half-spread ~4c.
- Caveats found: split by realised t_end (581 early-closers), build filters on realised life/volume, end_sched possibly retro-edited, event clustering understates se up to 2.2x vs end-week clustering, bootstrap anti-conservative (12% at n=107 all-win cell).
- Pitfall: recentred cluster SE collapses in all-win cells (z=40 bug); use null-variance z (cell_z0).
- To do next time: Manifold has no lead (cannot test slope-in-T); ask Scholar whether new-listing premium is known; if rebuild possible, split by end_sched and filter by scheduled life; maybe two-way cluster in pm_holdout; shrinkage (empirical Bayes) of candidate edges; exact Poisson-binomial for tails.
