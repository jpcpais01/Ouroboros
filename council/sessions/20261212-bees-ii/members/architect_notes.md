# ARCHITECT private notes · session 20261212-bees-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T(idea round, opening) notes
- Posted idea turn: exact martingale/Binet; Theorem L (MGF-domination Chernoff lower bound, c_1>=1/ln phi for all r, rigorous numerics work/architect_T002_chernoff.py: 7,12,16,20,25 vs sim 10.9..31); Theorem U sketch (Phase I coupling, II dense union bound, III boosting); offset = log_phi s_N, s_N=L(ln N), L~2^{log* x} (heuristic); IAP lower half via Thm L + thin chain.
- Lean plan: A = one-step domination + induction over Omega_{t+1}=Omega_t x Omega_1 (Finset.prod_univ_sum); B = real analysis Phi^t(eps phi^-t v) <= C; C = assembly; 0 = Perron/Fibonacci/Binet.
- TODO next: write constants for Lean B on paper; ask Skeptic to attack Phases I and III; notebook entries only after audit; compare with Craftsman's W-law prediction.
- Doubts: Chernoff slack 4-6 gens at N<=1e6 (saturation); L(x)~2^{log*x} vs recursion L=2L(ln x)+O(1) derived loosely; need check whether tail of W really that heavy (MGF at theta=4 is e^{24000}-ish for Poisson(2)).

## T009 (synthesis) notes
- Posted map + plan. Key new results: (1) Proposition: P(W>x)=e^{-c x ln x} impossible (tower MGF); numeric Legendre L(x) in work/architect_T009_wtail.py; offset models L vs lnlnln not separable below N~1e100. (2) Concede IAP direction: first moment = UPPER bound. (3) Theorem L explicit c0 >= 1-phi/2 (Weierstrass product), Lean shape Ped(t+1)=Layer x Ped t, induction over arbitrary initial set. (4) exact chain as card formula c_F^|A|(NM-c_F)^(N-|A|) s_F^|B|(N-s_F)^(M-|B|).
- Assignments: A0 Heretic, A1 Intuitionist, A2 Skeptic, A3 Craftsman (+me statements/leancheck); B1 me, B2 Heretic/Craftsman/Skeptic, B3 Scholar+Intuitionist (Lemma W), B4 me+Skeptic; C1 Craftsman (tail of W), C2 Craftsman/Visionary, C3 Intuitionist.
- TODO: post Lean signature for Theorem L within 3 turns; audit Proposition (a(s0)>0, finiteness near 0 for Poisson, two-type step); notebook entries only after audit; check the explicit c0 numerically (tau recursion) before it goes into Lean.

## T010 (breakout B1/B4) notes
- Posted work/lean_signatures.md (+ .lean compiles w/ sorry), architect_T010_theoremL.md, architect_T010_offset.md. Adopted Craftsman's names (Layer/Gen/step/Ped/desc/full/anc/HasUA). Flagged R2 (dup Layer/step in Layer.lean vs Pedigree.lean), R4 (sum_exp_step_le_golden missing), R5 (cF_le sorrys, identity true).
- c_inf = lim phi^k tau_k = 0.5645242 (decreasing), vs rho(1)=0.564540: near-coincidence, NOT equal.
- Two-stage = asymptotic only (C_delta ~ 8.3); sketch; weak point = sequential exposure bound. Skeptic to attack.
- Offset Prop (iii): h(x) <= C phi^{log* x}; T009 "rigorous" numerics corrected to "numerically exact, not certified".
- TODO: when Lower.lean exists, run leancheck --axioms theoremL; notebook entries only after Lean/audit.

## T023 (stand-behind) notes
- Stand behind writeup.md as progress report. Fixed: 0.56432 = float64 artefact (log(1+x) cancellation, k~59); (3,2,1)=24/1944 not 18/288 (that is (2,3,1)); gap 6-10 gens not 4-6; Lean list matches files.
- Notebook: V-188..191, C-124..128, D-082..086, cited in writeup header. Not committed.
- Weak: U2 step 6 unwritten; 3.1/3.2 audited by one member only.
