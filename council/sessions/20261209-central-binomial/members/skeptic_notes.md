# SKEPTIC private notes · session 20261209-central-binomial

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After opening round (my turn T002)
- Memory-suspected (said openly): S0=1/3+2pi sqrt3/27, S1=pi sqrt3/9, S2=pi^2/18, S4=17pi^4/3240 (=17/36 zeta4). All match to 1e-80.
- PSLQ (small fixed basis): S3=(2/3)pi Cl2(pi/3)-(4/3)zeta3; S5=2pi Cl4(pi/3)-19/3 zeta5+pi^2 zeta3/9. Residuals 0, 3.6e-161 at 160 dps.
- S6: no relation in depth-1 basis (coeff<=1e8, 160 dps). Believed: needs depth-2 constants.
- Scripts: work/skeptic_T_idea_numerics.py, work/skeptic_T_idea_S5S6.py
- Proof route S2: f(x)=2arcsin^2x, ODE (1-x^2)y''-xy'=4, recurrence (2n+2)(2n+1)a_{n+1}=4n^2 a_n; MUST include radius-1 + uniqueness argument.
- S3 = 4 int_0^{pi/6} theta^2 cot theta (checked 1e-51).
- Watch: n=0 term in S0; x=1 Abel only k>=2; S4 cancellation proof is the hard step; Lean statements must be re-read (Nat division, coercions).
- Nothing in verified.md yet: guard it. Numerics alone go in as "checked numerically", proofs need my review.
