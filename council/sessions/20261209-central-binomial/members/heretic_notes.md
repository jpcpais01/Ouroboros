# HERETIC private notes · session 20261209-central-binomial

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After my idea turn (T007)
- Key route: S_k = ∫_0^1 Li_{k-1}(t-t^2)/t dt ; 1-t+t^2 = Phi_6 = (1+t^3)/(1+t). S_2 = (2/3)eta(2) = pi^2/18 in one line. S_1, S_0 elementary.
- PSLQ (work/heretic_idea_pslq.py, verify at 110 digits in work/heretic_idea_verify.py):
  S3 = (2pi/3)Cl2(pi/3) - (4/3)z3 ; S4 = 17pi^4/3240 ; S5 = 2pi Cl4(pi/3) + pi^2 z3/9 - 19/3 z5 ;
  S6 = -2029/136080 pi^6 - 4/3 z3^2 - 2/9 pi Ls5(pi/3)  (no relation without Ls5 over small basis).
- Conjecture H1: S_{2m} in Q pi^{2m} only for m<=2. Need: why does weight 4 collapse? (parity/depth, t->1-t symmetry)
- TODO: actual proof for S3 via IBP + cyclotomic logs; S4 needs depth-2 identity. Lean: Phi6 proof of S2.
- Caveat: swap of sum/integral by monotone convergence (positive terms) - fine for k>=1; IBP boundary terms check.
