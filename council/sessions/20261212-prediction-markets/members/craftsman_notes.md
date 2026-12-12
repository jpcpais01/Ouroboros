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

## T016 (tool merge + K6 controls + final specs) -- done
- tools/pm_holdout.py = consolidated v3 (old: work/craftsman_T009_pm_holdout_OLD.py, work/craftsman_T012_pm_holdout_PRE_MERGE.py, architect_T009_pm_holdout_v2.py). Subcommands spec-example, hash, check (no data), dry [--show-leak] [--no-diagnostics], run (needs --session and --hash; NEVER run on real data; test via run_shot() on fake home, work/craftsman_T016_run_test.py). Gate = ast whitelist + clock ordering (work/craftsman_T016_gate_tests.py, 40 cases ok). cluster end_day = SCHEDULED end day; real_end_* dry-only.
- K6 findings: gap decays with age on every clock (5.4pp <2d -> 0.7pp 16-32d); standalone no decay, legs decay (ln_age -0.016, t -3); gap also rises with scheduled lead at fixed age (+0.012/ln unit, t 2.4: unexplained); seeding mechanism dead (coef on p_first-base +0.035 se .044); sibling count matters (legs with 1 sampled sibling negative; 4+ siblings +10-13pp) -- frame count not ex-ante; lifetime-volume terciles: standalone gap RISES with volume, legs fall.
- Edge table: K6 age3 hold: gross 15.1 (t 5.2), net 11.9/8.4/2.2 at 1/2/4c, BE 4.8c (3.8c with conservative fee); drift exit p_a7 gross 9.9 but BE 1.8c; standalone gross 27 net 23/18/10. Eras +11.8/+14.6/+16.3 (no decay).
- Final specs: work/pm_specs_final/{F1,F2,C1}*.json hashes fb6f51dac6c9db06, 6ad7f7acda796436, db138db435cf8072; leaky tests in pm_specs_final/tests. Power at x0.6: F1 .65, F2 .74, drift .58.
- Open/to do: spread snapshot (Coordinator); vol_a* and event_n_markets columns for part-2 build (needs raw reader, not me); P5 complete-events overround; check Skeptic's G1-G9 verdict; if spec amended, recompute hash. Do not run `run`.
- Pitfall: candidates script labels 'age>=' were off by 7 (tag arithmetic) -- the numbers/queries are right (life_sched_days >= lo+N); C1 uses life_sched_days>=23.

## T018 (T017 fixes + REGISTRATION) -- done
- tools/pm_holdout.py = v3.1 sha 3b9f2e43...418e; pm_build.py unchanged sha 085b6f17...a838. Do NOT edit either now (voids registration). Pre-edit copy: work/craftsman_T018_pm_holdout_v3_PRE.py.
- New: preflight() in run_shot (session transcript exists + hash in transcript, no re-fire, header-only columns, null counts of id/neg_risk/t_start/t_end/end_sched/life_sched_days), also_cluster gross+net both blocks, headline.p_by_cluster_key / reject_all_clusters / reject_end_day_and_end_week; lock covers numbering + re-fire check. Test: work/craftsman_T018_run_test.py(.out), fake home /tmp/cr18.
- Final specs (work/pm_specs_final/, old in superseded_T016/): F1 f0742588389c9aa4, F2 0c5cd3e2a282b449, C1 e852e8060ef8ff1a. Names changed (no 'young'). Registration = transcript T018.
- Deviation flagged: two decision fields (event key not in the rule); ask Skeptic.
- Pending: Skeptic re-test; builder structural audit; spread snapshot; do not run `run` on real data.

## Stand-behind round (after T021) -- done
- Re-checked writeup vs holdout_log.jsonl/work: sealed numbers all OK. Sent 11 edits (gate tests 38 not 40; ledger p-value rows 379 not 375; 0.25c BE belongs to S3 not K2/K3; 4.8c is no-fee; discovery net halves also fell; 1.6-2.4 clustering ratio is S1/S2; spread snapshot n; C1 79% legs is discovery; slopes 0.92-1.14 scheduled clock only; crypto beta label; singleton 56% of events not markets).
- Turn file: work/craftsman_standbehind_turn.md. Own errors to remember: T009 "56% of markets singleton" (it is events), T016/T018 "40 gate tests" (38), T009 "375 p-values" (379).
