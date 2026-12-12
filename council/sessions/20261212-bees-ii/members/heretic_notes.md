# HERETIC private notes · session 20261212-bees-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T004 (idea round) - what I did and believe
- Reduction: single-ancestor descendant counts (f,m) are an EXACT Markov chain (Binomial steps). MRCA lower bound & IAP upper bound = union bound over chain (first moment). Checked sharp: chain T* MRCA 11,16,21,26 vs pedigree 10.86,15.98,20.95,26.0; IAP 23,32,42,51 vs 22.8,32.9,42.1,50.0(sampled low). Union bound decays ~0.56/gen = rho.
- Scripts: work/heretic_T002_chain.py, work/heretic_T002_iap.py, turn: work/heretic_T002_turn.md
- Conjecture C1: T_MRCA=(lnN+lnlnlnN)/ln phi+O(1) (single seed gives lnlnN; best-of-N seed W~lnN/lnlnN). u-recursion is LINEAR in L=-ln u: u_F(k)=u_F0^{F_{k+1}} u_M0^{F_k}.
- Noted: Architect's session-I step (ii) quantifier reversed (IAP upper = first moment).
- Lean plan: (a) Fibonacci closed forms (b) exp-moment recursion for chain => c1 lower bound.
- Fixed typo in transcript: I had written an unmeasured decay factor 0.556; measured 0.55-0.57.
- TODO next: Craftsman to extend chain to N=1e12; check r!=1; I could write the exp-moment recursion numerically (alpha_k, beta_k) to see how weak the bound is.

## A0 (Fib.lean) done
- lean/Ouroboros/Bees/Fib.lean compiles, std axioms. Left eigvec of A=[[1,r],[1/r,0]] is (1,r/phi); plan's (1,1/(r phi)) is the RIGHT one. Cover time from seed 1/N is log_phi(N ln N)+[0,2), not log_phi ln N. B2 not started.

## T016 (B2 upper bound) done
- Wrote work/heretic_T016_upper.md (Theorem U: T <= log_phi N + log_phi ln N + C(r) whp). Key: exact E X' = phi X - sF sM/M with X = sF + sM/(r phi) (X_full = phi N). Phases: I (LR coupling + L2 martingale), III (parallel K candidates, conditional-domination lemma: NEW, unaudited; fallback = Chang sequential trials, +omega_N), II-a growth, II-d Fibonacci potential V = phi a_F + a_M, II-e 2-step endgame (males need u_F=0 first).
- Checks: heretic_T016_checks.py (identity, LR const, dense-phase const ~5.8, shared-layer K-candidate sim), heretic_T016_decomp.py (T_rem - log_phi(N lnN/b) = 1.6 flat).
- Open: explicit C; Lean for Lemma D / lower-tail step_mgf; IAP needs N^-A endgame; ask Skeptic to attack Prop III.1.

## T023 stand-behind: said NO on 4 labels (A2 repair unwritten -> I owe two paragraphs lower-chain II-a; IAP row label; DP "certified"; section 9). 
