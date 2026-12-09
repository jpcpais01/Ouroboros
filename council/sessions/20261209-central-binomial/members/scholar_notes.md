# SCHOLAR private notes · session 20261209-central-binomial

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T005 (idea round) — what I did
- Master formula: S_{k+2} = (-2)^k/k! * int_0^{pi/3} theta*log^k(2 sin(theta/2)) dtheta; GF sum 1/(n(n-z)C(2n,n)) = int_0^{pi/3} theta (2sin(theta/2))^{-2z}. Key: L(pi/3)=0 kills boundary terms. Checked 60 digits (k=0..2; k=3,4 only 17 digits due to quadrature).
- S_3 = (2pi/3)Cl_2(pi/3) - 4/3 zeta(3): proof via Fourier series of L + Re Li_3(e^{i pi/3}) = zeta(3)/3 (via cos(m pi/3) decomposition into eta). Checked 60 digits.
- S_4 = 17 pi^4/3240 by PSLQ (also suspected from memory; disclosed). UNPROVEN. Plan: Nielsen polylogs at sixth roots; 1-e^{i pi/3}=e^{-i pi/3}.
- S_5 = 2pi Cl_4(pi/3) + pi^2 zeta(3)/9 - 19/3 zeta(5) (PSLQ 90 digits). S_6 not rational*pi^6.
- Literature recalled, NOT fetched (contain closed forms): Lehmer 1985 Monthly; Borwein-Broadhurst-Kamnitzer Exp Math 2001; Borwein-Straub ISSAC 2011; Davydychev-Kalmykov NPB 2001.
- Next: help prove S_4. Ideas: (a) Ls_4^{(1)}(pi/3) via log(1-e^{i theta}) expansion; (b) maybe a direct route: S_4 via the z-GF and a hypergeometric/Beta evaluation at specific z; (c) known: Ls_4(pi/3) = -(... ) related to Gl_{3,1}/Cl values; check if the irreducible piece cancels in Ls_4^{(1)}.
- Lean: g_2 = 2 arcsin^2(x/2) ODE recurrence or the cos(m pi/3) eta identity may be formalizable.
