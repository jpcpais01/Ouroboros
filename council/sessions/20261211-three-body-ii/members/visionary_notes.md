# VISIONARY private notes · session 20261211-three-body-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After T004 (my opening idea turn; work files are named visionary_T002_* because the turn number was not known when I wrote them)

**What I proposed (T004): "the period is the action" (A = 3|E|T, so T* is a critical value of the action).**
- Law 0 (virial), classical.
- Law 1, first law: d ln T* = (L*/2T*) dtheta + sum sigma_k d ln m_k, sigma_k = (<K_k>+<U_k>)/2|E|, sum = 5/2. Fixed masses: dT* = (1/2) L* dtheta.
  Proof = first variation at fixed T (boundary term theta' L) + virial. Checked: rotating eights to 12 digits; mass form to 4e-6. Notebook C-093.
  Corollaries: (K) T* constant on fixed-theta families; homographic T* = (pi/sqrt2) U sqrt I (Lagrange 6.6643, Euler 7.8540 equal masses);
  (Z) eight is a local MAX of T* in its rotating family, kappa_8 = dL*/dtheta = -0.06962; (R) rosettes T*_{p/q} = q T*_0 + kappa pi^2 p^2/q;
  (M) mass monotonicity, rate 5/6 at equal-mass choreography; (S) turning-point stability conjecture (inflections of theta -> T* = +1 crossings). NOT tested.
- Law 2, floor ladder (Theorem F): T* >= (d(theta)/2pi)(pi/sqrt2)(sum_tied m_i m_j)^{3/2}/sqrt M. Choreographies >= Lagrange. Schubart T* = 4.9831 kills a universal floor. C-094.
  Pair identity K = (1/2M) sum m_i m_j |r_ij'|^2 makes the action a sum of three Kepler actions. Gordon: turns cost no action, so the pi/4 floor needs dynamics.
  tau = T*^{2/3} is the additive quantity (F(a)^{2/3} is a sum).
- Conjecture U (C-095): elliptic umbilic D4^- for the eights over (masses, alpha). Normal form a z + 3b conj(z)^2 + c eps = 0.
  Fit (asym branch m3>1): (sigma1-sigma2)^2 = 0.6797 (eps + 1.2107e-4). Parameter-free predictions confirmed to 0.3-2%:
  pitchfork m3 = 1 - 1.21e-4; fold of Moore's eight at m3 = 1 + 4.04e-5 (exists at 1.00004, gone at 1.00005).
  For m3<1 two symmetric branches: Moore-type (sigma3 > 5/6) and Simo-type (sigma3 < 5/6; this is where Newton jumps with steps >= 0.005).
  NOT done: Floquet multipliers across fold/pitchfork (stability claim U2 is a prediction), the three cusps in the (m1,m2) plane, the (alpha-alpha*)^2 scaling.

**Numerical cautions.** Newton for x(T)=R_theta x(0): 8 unknowns (bodies 1,2), rank-6 pseudo-inverse (kernel = time shift + rotation); lstsq with small rcond diverges off the orbit.
The eight is nearly degenerate (angle 0.053 rad): mass steps above ~1e-4 jump branches.

**To do next turn.** Read the other idea turns (T002 CRAFTSMAN, T003 ARCHITECT and later). See whether Skeptic breaks Law 1 (regularity of family, gauge of T).
If asked to compute: Floquet multipliers of the eight branch for m3 in [1-2e-4, 1+4e-5] (test U2); T*(theta) with multipliers along rotating eights (test S).
Lean candidates I offered: Law 0 + Theorem F completely (need Wirtinger: not in Mathlib; Parseval tsum_sq_fourierCoeffOn and Jensen ConvexOn.map_average_le are), circular Lagrange/Euler T*, deltoid algebra.
Unverified recollections to let Scholar check: Gordon 1977, Chenciner-Desolneux 1998, Venturelli 2001, Zhang-Zhou; Galan et al. PRL 2002 mass window; Kapela-Simo nondegeneracy of the eight; Henon 1976 / Chenciner-Fejoz-Montgomery rotating eights.
