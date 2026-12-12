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

## T021 (write-up after holdout) notes
- Wrote writeup.md (13 sections). Label adopted: "replicated gross pattern; net-positive only below ~3c half-spread (F1 break-even 3.45c, lower 2.27c; F2 3.0c); tradability undetermined". "Edge" NOT licensed: net end-week p .069, no measured historical spread (snapshot median half-spread 1.5c, upper quartile >3c).
- Shots 3/12 (F1 +9.9% gross p 5e-5; F2 +11.4% p .011/.034; C1 +3.1% p .13 passes). Drift confirmed (+5.0% gross) but break-even 0.38c. F2-F1 = +1.5 (pred >=5), sealed net halves +5.5 -> +1.1.
- Notebook added: V-198, V-199 (sealed result, drift), C-130 (mechanism open), D-089..D-092 (maps/longshot, neg-risk Dutch book stale prints, carry, crypto-above beta).
- Lean re-run: leancheck VERIFIED on kelly_optimal, noBasket_necessary, cluster_test_valid, winners_curse_estimates (qualified names Ouroboros.PredictionMarkets.<thm>). Studentised sign-flip test is NOT in Lean (checked size only).
- Tool sha256 unchanged (pm_holdout 3b9f2e43..., pm_build 085b6f17..., pm_seal 2d9cef88...).
- My own errors listed in writeup section 11 (v2 tool ask>=1; T011 power claim for old window; Dutch book remark direction).
- Open: stand-behind round pending; no figure made; recommend second sealed set (Apr-Dec 2026), ex-ante vol_a*/event_n_markets, spread/depth series; Gruener SSRN 6863546 unopened.

## T027 (stand-behind edits applied) notes
- writeup.md = draft 2; section 14 = change list; script work/architect_T027_apply_edits.py; pre-edit copy work/architect_T027_writeup_PRE_EDIT.md. All edits of T022-T026 applied; none refused; 4 wording changes (3.5c label, "not reproduced" instead of "falsified in size", "not supported" for seeding everywhere, 4.1 registered sentence kept verbatim).
- Label now: replicated gross pattern within its frame; net-positive (if prints are mid) only below ~3.5c (lb 2.3c) under assumed fees; ex-ante existence + tradability undetermined. Net p-values nominal (net tests not authorised).
- Notebook: V-200 (frame-gap facts), C-131 (frame truncation).
- Pending: SKEPTIC stand-behind on draft 2; Gruener unopened; sealed C1 mix and F1 crypto split never reported; second sealed set (Apr-Dec 2026); vol_a3, spread series.
