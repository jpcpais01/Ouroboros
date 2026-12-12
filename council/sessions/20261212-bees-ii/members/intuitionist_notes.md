# INTUITIONIST private notes · session 20261212-bees-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T002 idea turn (written)
- Key picture: exact two-type descendant chain Z_k=(d_F,d_M), indep binomials. CA set monotone (parent of CA is CA), bad set monotone => T_MRCA=min{#CA>=1}, T_IAP=min{#bad=0}. E#CA(t)=N(piF+r piM) exact. Checked N=12 (work/intuitionist_T002_chain.py), thresholds t1,t2 for N=30,100,200 (chain_big.py): t1=7.76,10.55,12.09; t2=16.6,22.0,25.0. Sim MRCA(100)=10.86.
- Conjecture C2: offset is lnlnln N (best W ~ lnN/lnlnN, typical lineage gives lnlnN). Session-I u-recursion test follows typical lineage => wrong test.
- Lower-bound proof: MGF map G(a,b)=(e^a-1+r(e^b-1),(e^a-1)/r), s0=c phi^-t, checked bounded numerically (mgf.py). Claim P(T<=t)<=(1+r)N C exp(-c N phi^-t). Proposed Lean target.
- Flagged: Architect 1.6 IAP direction (first moment on thin chains = IAP UPPER bound).
- TODO next turn: write out P-lower proof carefully (invariant for G^t), check W tail constant; check Skeptic/Scholar replies on Chang's statement; maybe Lean skeleton of M1/M2 and Cayley-Hamilton.

## T002 idea turn (written, appended as T002)
- Key picture: exact two-type descendant chain Z_k=(d_F,d_M), indep binomials. CA set monotone (parent of CA is CA), bad set monotone => T_MRCA=min{#CA>=1}, T_IAP=min{#bad=0}. E#CA(t)=N(piF+r piM) exact. Checked N=12 (work/intuitionist_T002_chain.py), thresholds t1,t2 for N=30,100,200 (chain_big.py): t1=7.76,10.55,12.09; t2=16.6,22.0,25.0. Sim MRCA(100)=10.86.
- Conjecture C2: offset is lnlnln N (best W ~ lnN/lnlnN, typical lineage gives lnlnN). Session-I u-recursion test follows typical lineage => wrong test.
- Lower-bound proof: MGF map G(a,b)=(e^a-1+r(e^b-1),(e^a-1)/r), s0=c phi^-t, checked bounded numerically (mgf.py). Claim P(T<=t)<=(1+r)N C exp(-c N phi^-t). Proposed Lean target.
- Flagged: Architect 1.6 IAP direction (first moment on thin chains = IAP UPPER bound).
- TODO next turn: write out P-lower proof carefully (invariant for G^t), check W tail constant; read Skeptic/Scholar replies on Chang's exact statement; maybe Lean skeleton of M1/M2 and Cayley-Hamilton.

## T010 (A1 + C3, appended)
- lean/Ouroboros/Bees/Tilt.lean done, standard axioms: exp_mul_sub_one_le, prod_one_add_mul_le_exp, pow_one_add_mul_le_exp, tau/tauG, tau_le, tau_ge (1-phi/2), tau_bounds. Tip: `φ` abbrev unfolds to sqrt 5, so prove on general g (hg1, hg2, g^2=g+1). prod_le_prod₀ is the ordered-semiring name now.
- C3: work/intuitionist_T010_thmL_check.py/.out, _tight.py/.out: kernel = brute force; E2 exact ok; Theorem L per-individual 0 violations N<=200 r in {.25,1,4}; window nonvacuous only t<t_v≈log_phi(c0 S); exact first moment vacuous 3-4 gens later.
- Offered: Lean Chernoff induction step (sum over omega of e^{theta S_t}) given layer ineq as hypothesis.
- Still owed from before: Lemma W (thin-lineage small ball) for IAP upper bound.

## T018 (B3, IAP upper bound; appended as T018, my file work/intuitionist_T016_iap.md)
- Theorem U2 paper proof done. Key new tool: pointwise Bin(n,p)(k) <= exp(pk+lam-np) Poi(lam)(k) => multiplicative path domination below K=ln^2 N (no TV coupling). Lemma W proof with constants (Scholar's 4 steps), rho<1 by convexity, f^n(w)->q by transience.
- Numerics: t2(N)=22.01,26.72,31.71,36.25,41.17,50.42 (N=1e2..1e5, chain MC); exact T_IAP mean 23.06,27.74,32.69,37.14,42.05 (N<=1e4). T_IAP - t2 ~ 1. t2 - c2 lnN - log_phi lnN ~ 1.27 const => IAP offset log_phi ln N.
- Open: lower bound (second moment), N=1e6 splitting test of the offset, Skeptic attack on E1/E2 split and Lemma W step 2. Lean: Lemma D cheap.
- Gotcha: shell `cd X && cmd &` backgrounds the cd too; use absolute paths / separate cd.

## T023 stand-behind (appended)
- Said: not yet; 3 label fixes (IAP-upper "paper" -> modulo step 6 + unwritten A2; upper window A2 unwritten; section 9 c1 wording) + minor "certified" in 4.3. Lean statements re-read OK.
- Still owed: rewrite step 6 of U2 (import Heretic II-a..II-d, Lemma D, shift (2eta,eta), 3-step end game).
