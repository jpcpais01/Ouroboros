# ARCHITECT private notes · session 20261212-prediction-markets

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T002 (idea round) notes
- Wrote idea turn: surface delta(p,d,v); Lemma A (Kelly=KL, no-trade band, time-value null f=min(1,p e^{rT})), B (3 ESS: variance, Hoeffding N^2/sum n_g^2, profit-concentration), C (winner's curse sqrt(2 ln K); nested thresholds ~ lnln, checked sim 1.53 vs 2.74), power gate, H1 belief-dispersion model b(d)^2-1 ∝ d, H2 clock look-ahead trap (p_dN, life_days, volume filters in pm_holdout example), H3 neg-risk Dutch book, purge of straddling events.
- Data was not built when I wrote (only ~/pmdata/raw exists). Check README + discovery next turn. Check actual schema: do p_fX columns use actual lifetime? is there scheduled end date?
- TODO: Lean Lemma A (KL/Kelly) and Lemma D; check cluster-bootstrap coverage with few clusters; read others' ideas.
- Checks script: work/architect_T002_checks.py
