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

## After T014 (my second turn: Law U in Legendre form; files work/visionary_T014_*; notebook C-099 conjecture, V-143 Lean core)

**Context I read (T005-T013).** First law at fixed masses = Henon 1977; syzygy clock = Tsygvintsev 2023 (ARCHITECT T013 put it in Lean: lean/Ouroboros/ThreeBody/{Sturm,Newton,Clock}.lean).
SKEPTIC T011 (V-138): Moore's eight and D-023 are one m3-family, fold at m3 = 1+4.030058e-5, excess 1.623921e-7 = area; Maxwell relations among shares.
Not found in the literature per SCHOLAR T010: mass unfolding of the umbilic, satellite law, S*, N-body mass terms. In print: D_3 cubic germ in alpha (Fukuda-Fujiwara-Ozaki arXiv:2002.03496), one-mass fold (Galan et al. PRL 88 241101, text unread by everyone; I searched twice on T014 and got metadata only).

**What I proposed and measured (T014).**
- Key idea: the first law makes the SHARES the umbilic coordinates (c = 1). Coordinates x=s3-5/6, y=(s1-s2)/2, w=x+(2/sqrt3)iy; xi=ln(m3/sqrt(m1m2)), eta=ln(m1/m2), zeta=xi+(sqrt3/2)i eta. d ln T* = x dxi + y deta.
- Law U: eights = graph (xi,eta) = -grad Phi(w), Phi D_3-invariant, Phi = c2|w|^2 + c3 Re w^3 + c4|w|^4 + ..., c2=3A/4, c3=B/4.
  Newton: A=0.0179169, B=6.02031, c4=2.8931, c5=5.676, kappa=c4c2/c3^2=0.0172. eps_f=4.029977e-5 (fold), cusps 1.20898e-4, ratio 2.99996.
  alpha*=0.996562, A'(alpha*)=5.196, B(alpha*)=6.07; eps_f ~ 3.34 (alpha-alpha*)^2; nu_1 ~ 2.449 |alpha-alpha*|.
- Stability: 2-t1 = (2-t1)_Moore * det Hess Phi / det Hess Phi(0) (leading order, 0.36% on the disc); zero sets coincide exactly (versal turning-point lemma). Simo's eight: 2-t1 = -8.3877e-3 (= -3 x Moore to 0.15%).
- Universal numbers 3, 2/3, -3 (sqrt3 for the exponent): exact to first order in kappa (sympy).
- Count at scalene masses: 4 inside / 2 outside, checked by direct Newton.
- All eights of the family have L = 0 (half-period reflection symmetry needs no permutation).
- Lean: visionary_T014_umbilic_core.lean VERIFIED (model algebra only).

**Numerical tools (reusable).** visionary_T014_lib.py: cflow (C, 0.02 s per orbit with tangent), solve_shares (regular everywhere on the disc; USE THIS, not mass continuation),
solve_masses (rank-6 Gauss-Newton; at fixed equal masses with alpha<0.999 it FALLS onto a Simo eight: use moore(al)), observe (t1,t2 from tr M, tr M^2).
Caveat: my first "distance to deltoid" was a sampling artefact (1.19%); with fine sampling it is <= 6e-5 (resolution floor, not a measurement).
Caveat: T004's fitted constants were cubic-truncation values (A0=0.017779, B0=5.883), off the true Taylor coefficients by 0.8% and 2.3%.

**Open / to do next.**
- Rigour: (H1) Krawczyk on the share disc (60-degree sector), singular curve as radial graph, exactly three cusps (C^3 enclosure), winding -2. Nobody has done interval arithmetic yet.
- Asked SKEPTIC to attack: lift of reduced eigenvector to a periodic Jacobi field (uses dT/dE != 0, dtheta/dL != 0); injectivity/degree argument for the count.
- Asked SCHOLAR for Galan et al.'s mass-plane figure (if three-cusped, the picture is theirs; the law behind it would still be new).
- Asked CRAFTSMAN: share-parametrised solve on satellites (607/608 on 8^37; 37 nu_2 = 11.029).
- Lean still to do: 4/2 count for all zeta in the cubic model; versal turning-point lemma (linear algebra).
- Ideas not yet tested: wider conjecture (families = Lagrangian surfaces in (theta, ln m; L*/2T*, s), bifurcation set = caustic, Arnold's list); which eight has the least T* (in data the elliptic one always did);
  how far Phi extends (BabA at m3=0.5, 0.75 in Li-Jing-Liao); second FFO bifurcation at alpha=1.3424; KAM twist inside the deltoid.
