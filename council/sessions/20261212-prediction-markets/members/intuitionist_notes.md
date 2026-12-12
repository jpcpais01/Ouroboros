# INTUITIONIST private notes · session 20261212-prediction-markets

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T002 idea round (posted)
- Data not ready at the time; ~/pmdata has only raw/. I read tools/pm_build.py and pm_holdout.py only.
- Key flag: p_dN/p_fX are referenced to REALIZED end (stopping time) -> look-ahead for early-YES "by date" markets. Asked for end_sched and age-referenced prices.
- Theorems to formalize: T1 variance budget E sum (Dp)^2 = p_t(1-p_t) and Brier path decomposition; T2 carry no-arb band [f e^{-rT}, 1-(1-f)e^{-rT}]; T3 Kelly growth = KL(f||p) (with spread: KL(f||p+s)); winner's-curse sqrt(2 ln K); power arithmetic (MDE ~2.1% at n_eff=400 for NO@97c).
- Mechanisms to split: extremizing (logit slope b>1, shrinking with tau, symmetric) vs carry (linear in T, slope r by era, Manifold control = 0).
- To do next: when discovery lands, run T2 regression, R(h) signature plots, the end-vs-scheduled artifact test.
