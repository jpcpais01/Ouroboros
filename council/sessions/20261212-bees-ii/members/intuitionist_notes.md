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
