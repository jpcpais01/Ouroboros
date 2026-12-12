# INTUITIONIST private notes · session 20261212-prediction-markets

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T002 idea round (posted)
- Data not ready at the time; ~/pmdata has only raw/. I read tools/pm_build.py and pm_holdout.py only.
- Key flag: p_dN/p_fX are referenced to REALIZED end (stopping time) -> look-ahead for early-YES "by date" markets. Asked for end_sched and age-referenced prices.
- Theorems to formalize: T1 variance budget E sum (Dp)^2 = p_t(1-p_t) and Brier path decomposition; T2 carry no-arb band [f e^{-rT}, 1-(1-f)e^{-rT}]; T3 Kelly growth = KL(f||p) (with spread: KL(f||p+s)); winner's-curse sqrt(2 ln K); power arithmetic (MDE ~2.1% at n_eff=400 for NO@97c).
- Mechanisms to split: extremizing (logit slope b>1, shrinking with tau, symmetric) vs carry (linear in T, slope r by era, Manifold control = 0).
- To do next: when discovery lands, run T2 regression, R(h) signature plots, the end-vs-scheduled artifact test.

## T012 mechanism turn (posted)
- Scripts work/intuitionist_T012_*.py; turn work/intuitionist_T012_turn.md.
- FINDINGS: slope depends on AGE (z*ln age +0.067 [0.014]; D1 .093, D2 .038), not lead (0.004). YES premium = standalone binaries (-0.255 logit) vs neg-risk legs (~0); contrast +0.277 D1/+0.272 D2. K6: standalone gap -6.5..-7.3pp flat in age; legs -4.2->-1.2 decays. Era slope decay 30-45% explained by age mix (discovery truncation makes late eras young).
- DEAD: listing-seed anchoring (z0 coeff ~0, seeds at 0.5 no worse). One-exponential relaxation fit unidentified (tau->570d): noise scale-free.
- No map beats raw price out of time (best +0.0002 log-loss, CI covers 0). Explanation only.
- TODO next: P5 neg-risk overround on complete events; test whether neg_risk proxies for something; check if age law is eroding (D2 halves).

## T022 stand-behind (posted)
- Stand behind all but section 7. Implied legs-only in sealed F1 ~ +9.3% per $ (4.8c/contract) vs F2 +11.4% (4.5c): standalone-shift kappa not reproduced (~3 se vs discovery contrast ~+20); dilution tilt survives. Edits listed in work/intuitionist_T022_turn.md. Lesson: F2 was a post-hoc cut; level-shift story over-fit.
