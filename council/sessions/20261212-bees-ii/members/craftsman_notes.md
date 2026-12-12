# CRAFTSMAN private notes · session 20261212-bees-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T008 (idea round) done
- Key facts: (F_k,M_k) of one founder is an EXACT Markov chain (binomial kernels). Union bound P(T<=t)<=N(P_F+rP_M). First-moment threshold tracks exact sim: N=100 DP t1~10.4 vs sim 10.86; hybrid (Poisson chain k0 steps + mean-field + Poisson last step) offsets T-log_phi N: 1.65 (1e4), 1.85 (1e6), 2.0 (1e10), 2.26 (1e20), unreliable >1e30. IAP first-moment (thin states, alive prob 1-qF^F qM^M): 23,32,42,51,60,78,96 for N=1e2..1e10 vs exact sim 22.8,32.9,42.1.
- Rigorous Chernoff LB on T_MRCA: Z=F+M/(r phi), g(t)=max((e^t-1)+r(e^{ct}-1), phi(e^t-1)); gives log_phi N - log_phi ln N - C.
- Duality: IAP upper bound is first moment (easy), MRCA upper + IAP lower need existence (second moment/Chang two-block).
- TODO next: Lean the MGF theorem (finite prob space) + Fibonacci/u-recursion closed forms; check offset ln ln ln N; r != 1 hybrid; w tail exponent kappa=ln(1/rho)/ln phi check; log-periodicity.
- Files: work/craftsman_T002_{chain,hybrid,iap,mgf}.py + logs, craftsman_T002_turn.md.
- Others' T002 files exist in work/ (not read yet).

## T010 (A3 + C1) done
- Lean: lean/Ouroboros/Bees/Pedigree.lean (defs, M1 HasUA.cons) and Lower.lean (step_mgf, ped_mgf, tau_lower c0=phi^-2, theoremL, theoremL_cor, probUA_tendsto_zero, probUA_mono): all compile, standard axioms. Scratch: work/craftsman_T010_step.lean. Did NOT touch Ouroboros.lean, did NOT commit.
- Theorem L bound closed form gives t<=4,8,13,17,21,35 for N=1e2..1e6,1e9 (r=1) vs optimised 7,12,16,20,25 vs sim 10.9..31.3.
- C1: exact pmf iteration (work/craftsman_T010_wtail*.py, K=2500,k<=10), reliable x<=20; burst mechanism 3.5x too expensive at x=20; local slope increments shrink; Chernoff L(x)/ln x flat 0.31 for x 10..80. Not decisive between lnlnln and log_phi L.
- TODO: HasBad first moment (IAP upper), Lean for two-stage improvement, C2 (t1(N) to 1e100 in log space), notebook entries V for Lean results after Skeptic audit.

## T016/T017 (C2 + figures F1, F2) done
- Scripts work/craftsman_T016_*.py: tower (tower MGF, BR tail), firstmoment (W-method: BR density x mean-field x exact last step), curve/dense (t1 grid to 1e100), exactdp (pruned DP, N=100: 10.554, N=300: 12.988; N=1000 pending/log), table (CSV), fits, fit_sstar, fig_F1, fig_F2, style.
- Results: offset Delta=t1-log_phi N: 1.45(1e3) 1.73(1e6) 1.86(1e9) 2.14(1e20) 2.54(1e100) smoothed, rising, log-periodic ripple 0.02 (integer-t artefact). lnln / lnlnln / log_phi s* indistinguishable (rms 0.013 on 1e20..1e100); const rejected. Extrap 1e1000: 2.6-3.1.
- Bug: gammaln cancellation for N>1e12 (fixed by sum ln(1-j/N)). Last-step Jensen factor 1/(1-e^-1).
- W-method vs exact DP: +0.156 (N=100), +0.100 (N=300).
- Union bound => exact S(t) is a rigorous bound; DP at N=100 certifies T>10 vs Lean 4.
- TODO: DP N=1000 result (log), IAP first moment, r != 1, simulate 1e7..1e9?, Lean-checked finite computation of S(t) for small N?
