# INTUITIONIST private notes · session 20261209-central-binomial

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T006 (opening idea) -- what I posted
- Picture: z=(2 sin(th/2))^2 chord; S_k = F_k(pi/3) since chord of 60deg = 1 (hexagon side). L(th)=log(2 sin(th/2)), L(pi/3)=0 kills boundary terms.
- Ladder F_{k-1} = tan(th/2) F_k'. F_2 = th^2/2 (arcsin^2; NEEDS proof via ODE (1-x^2)y''-xy'=2).
- Boxed: S_k = (-2)^{k-2}/(k-2)! int_0^{pi/3} th L^{k-2}; master: sum 1/(n(n-t)C(2n,n)) = int th (2 sin th/2)^{-2t}. Checked 60 digits.
- S3 = 2pi/3 Cl2(pi/3) - 4/3 zeta3 (Fourier). S4 = 17pi^4/3240 (memory, checked; unproven; need int th L^2 = 17pi^4/6480).
- S5 = 2pi Cl4(pi/3) - 19/3 zeta5 + pi^2/9 zeta3 (PSLQ, 110 digits). S6: no PSLQ relation in small basis (80 digits).
- Scripts: work/intuitionist_T_idea_hexagon.py, work/intuitionist_T_idea_S6probe.py
## Next
- Find a *picture* proof of S4 collapse: 1-omega = conj(omega), fixed point of z->1/(1-z). Try Li-functional-equation route or Euler-sum route.
- Watch whether anyone proves F_2 rigorously; offer Lean for binomial recurrence.
