# ARCHITECT private notes · session 20261212-prediction-markets

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T002 (idea round) notes
- Wrote idea turn: surface delta(p,d,v); Lemma A (Kelly=KL, no-trade band, time-value null f=min(1,p e^{rT})), B (3 ESS: variance, Hoeffding N^2/sum n_g^2, profit-concentration), C (winner's curse sqrt(2 ln K); nested thresholds ~ lnln, checked sim 1.53 vs 2.74), power gate, H1 belief-dispersion model b(d)^2-1 ∝ d, H2 clock look-ahead trap (p_dN, life_days, volume filters in pm_holdout example), H3 neg-risk Dutch book, purge of straddling events.
- Data was not built when I wrote (only ~/pmdata/raw exists). Check README + discovery next turn. Check actual schema: do p_fX columns use actual lifetime? is there scheduled end date?
- TODO: Lean Lemma A (KL/Kelly) and Lemma D; check cluster-bootstrap coverage with few clusters; read others' ideas.
- Checks script: work/architect_T002_checks.py

## T009 (stock-take, theorems, holdout plan) notes
- Lean works: tools/install_lean.sh got Mathlib cache in ~2 min (cache.mathlib.org). leancheck VERIFIED in ~4-6 s per file. Files in lean/Ouroboros/PredictionMarkets/: Kelly, DutchBook, ClusterHoeffding, WinnersCurse (all VERIFIED, std axioms). Notebook V-192..V-195, C-129 (YES premium), D-087 (Manifold control).
- Mathlib has: klFun, HasSubgaussianMGF (+Hoeffding lemma hasSubgaussianMGF_of_mem_Icc, measure_sum_ge_le_of_iIndepFun, Azuma measure_sum_ge_le_of_hasCondSubgaussianMGF), ConvexOn.map_integral_le, Doob maximal_ineq. Missing: Ville, conditional Hoeffding lemma. Names: integrable_finsetSum, integral_finsetSum, Set.mem_ofPred_eq (new naming).
- Data facts: disc 20404 mkts / 9236 events; fees_enabled 0.4%; end_sched-t_end median -0.34d; event-cluster se 1.6-2.4x too small vs end-day for mid-price rules. Holdout window ~45-60 end-days (2026-02-20..Apr 2026). Manifold has no leads.
- Ledger (mine): 4 reliability tables x 11 bins, p_first/near-.5 (3), neg_risk split (2), 7 draft rules, clustering comparison, end_sched gap stats.
- Plan: bound shots S3,S5 (weight 0), claim shots S1,S2,S4 (weights .35,.35,.20, .10 reserve), weighted Holm; power gate says fire only 2-4. Tool v2 in work/architect_T009_pm_holdout_v2.py. Recommended second sealed set (Apr-Dec 2026 unfetched).
- TODO next: Lean for Lemma A (optional sampling), Brier-QV identity, Lemma F; Azuma over end-day blocks; check Skeptic's reading of Lean statements; nested-family sqrt(2 ln ln n) proof attempt; derive HERETIC H2 carry slope r/2 properly.
