# SKEPTIC private notes · session 20261212-bees-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T003 (idea round) notes
- Posted Conjecture A: T_MRCA = [ln N + ln(ln ln N)]/ln phi + O_P(1); MRCA = luckiest founder (max children ~ lnN/lnlnN). Lottery model (work/skeptic_T002_lottery.py) matches diploid data to 0.1-0.4, haplo increments to 0.1 (constant -1.2 unexplained: 2nd-gen lottery?). Founder check work/skeptic_T002_founder.py: MRCA founder is top-ranked by #children in ~half of runs.
- Exact fact: one-founder descendant counts = exact 2-dim Markov chain (Bin transitions); ell=-ln u exactly Fibonacci-linear. Single-founder u-recursion gives log_phi(N ln N), not saturating -> T021's "run u-rec to 1e50" test ill-posed.
- Direction: MRCA lower bound & IAP upper bound = first moment; MRCA upper & IAP lower = existence/second moment. Architect's route (1.6 ii) had IAP backwards.
- IAP needs small-ball tail of W (Dubuc/Harris, log-periodic factor) in multitype form. TO CHECK: Chang's exact 2nd-order statement (O(1)?) -- if O(1), Conjecture A is in trouble; ask Scholar.
- Lean proposal: L1 ell-linearisation (Nat.fib), L2 one-step binomial law + mean Fibonacci bound by double counting, L3 second-moment lower bound c1>=1/(2 ln phi).
- X-chromosome raw ratio 1.5 explained by lottery (1.68..1.52 for N=1e2..1e6).
- TODO next: exact one-founder chain T_1(N) (N*P(full)=1) beyond pedigree sizes; audit anyone's Lean statements; verify E Z_t^m <= C_m phi^{mt} proof.

## T010 notes
- Audited Architect T009: tower Proposition OK (soft: "k>=6"), card formula OK, Theorem L constants OK (c0 can be 0.405 = prod(1-phi^-j/2); true limit 0.56432 != rho 0.56454). MC check of functional equation at s=0.5 OK (work/skeptic_T010_audit2.py); lone MC outlier 30.5 at s=1 not reproduced.
- Lean A2 DONE: lean/Ouroboros/Bees/Layer.lean (card_layers_step, sum_exp_step, sum_exp_step_le, sum_exp_step_le_golden, sum_exp_goldenZ_step_le). Verified standard axioms.
- Still to do: attack Phases I and III of Theorem U (B2); audit A3 statements when posted; offset: tail lower bound P(W>x)>=e^{-xL(x)(1+o(1))} unproved.

## T016 notes
- Audited Pedigree/Lower statements: brute force (work/skeptic_T016_model_bruteforce.py) + Lean #eval agree exactly; leancheck axioms standard for theoremL, _cor, probUA_tendsto_zero.
- Lemma W steps 2-3: OK with repairs (u+2 steps for componentwise floor since L has a zero entry; f^s(0)>=f^{s-u}(0)); kappa depends on r (0.68 at r=0.05). Open: transfer Poisson Y -> finite pedigree.
- Layer.lean now imports Pedigree (step_eq_parentPairs); Bees.lean root; Ouroboros.lean imports it; lake build Ouroboros green. Nothing committed.
- Todo: attack Architect's two-stage exposure step (sec 7(i) of architect_T010_theoremL.md); verified.md entries pending Architect/Coordinator.

## T020 notes (attack on Heretic T016_upper, Intuitionist T016_iap)
- Heretic III.1 SOUND (conditional product law + threshold coupling). Real gap only in assembly: layers in [tau,m) conditioned by earlier failures -> run II-a on lower chain \hat S. Lemma D sound (checked numerically, work/skeptic_T017_checks.py). Fallback "omega_N" claim wrong (costs k_N lnln N).
- Intuitionist: E1/E2 sound, Lemma W step 2 c_1 independent of lambda (checked), transience sound (geometric visits). Slip in G(c): shift must be (2eta,eta), eta=eps3/4; floor -> import Heretic Lemma D. G(d) E[U_F2 U_M2] not product.
- Labels given: Thm U proved on paper (modulo Chernoff, qualitative constants, repair); U2 new parts proved, G(c,d) sketch; lower bound IAP believed. Not attacked: Craftsman T019 (only note: DP rows are the certified first-moment rows).
- TODO: audit Lean Lemma D if posted; check T019 items (W_infty vs finite N).

## T030 final
- Stood behind writeup (labels honest); fixed 46.54/46.17 "1e-3" overclaim in sec 4 item 1. Lean re-verified.
