# CRAFTSMAN private notes · session 20261212-prediction-markets

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T(idea round)
- Data not present at idea time (~/pmdata empty). Wrote work/craftsman_T002_theory_synth.py(.out): break-even/power table, log-gain vs profit, look-ahead artifact demo (ex-post end/life_days filter creates fake NO edge), winner's curse, neg-risk Dutch book fee condition.
- Key flags raised: pm_build uses t_end = last observation (outcome-dependent) for leads and life_days filter => look-ahead. Need scheduled endDate column. History prices: mid vs last unknown, no spread.
- To do when data land: verify the look-ahead claim on actual tables (check whether t_end equals scheduled end); calibration heatmap (p x lead) by venue with event clusters; Manifold vs Polymarket logit slope; neg-risk overround vs #legs at floor; Hoeffding event-level test (T3).
- Pitfall noted: n_eff table column header in script is sloppy (edge fixed at delta=1c).
