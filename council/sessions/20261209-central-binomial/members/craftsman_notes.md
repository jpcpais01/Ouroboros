# CRAFTSMAN private notes · session 20261209-central-binomial

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After my idea turn (T008)
- Scripts: work/craftsman_T002_explore.py, _master.py, _weight56.py (160-digit S_k values).
- Proven: S_2 (arcsin^2 ODE), S_1, S_0 (theta-operator), S_3 (Fourier + Re Li3(e^{i pi/3}) = zeta(3)/3).
- General formula proven (sketch): S_k = 2^{k-2}/(k-2)! int_0^{pi/3} theta(-log(2 sin theta/2))^{k-2} dtheta; boundary term vanishes since 2 sin(pi/6)=1.
  Master identity: sum 1/(n(n-z)C(2n,n)) = int_0^{pi/3} theta (2sin(theta/2))^{-2z} dtheta, |z|<1 (numcheck 50 digits).
- PSLQ: S_4 = 17pi^4/3240; S_5 = 2pi Cl4(pi/3) + pi^2 z3/9 - 19 z5/3 (160 digits). S_6: no relation in classical basis up to 1e8.
- TODO: actual proof of S_4. Route: w=e^{i theta}, at pi/3 we have 1-w = conj(w). Reduce theta*L^2 to Li_k(1-w), Li_k(w).
  Alternative: Fourier double sums -> Tornheim-type sums at sixth roots of unity.
- Lean candidate: the coefficient recurrence a_{n+1} = a_n (2n)^2/((2n+2)(2n+1)) for the arcsin^2 series, or the Beta identity 1/(n C(2n,n)) = B(n,n+1).
