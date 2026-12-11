# ARCHITECT private notes · session 20261211-three-body-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After T003 (my opening idea turn; I had NOT read T002 CRAFTSMAN or any other idea turn)

### What I proposed (T003)
Chart: every relative periodic orbit x(t+tau)=R_theta x(t) as a point (theta, tau*), tau*=tau|E|^{3/2}, L*=L|E|^{1/2}.
- Tier 0 kit: E, L, Lagrange-Jacobi, virial (V): E<0, int U = 2|E|tau, A = 3|E|tau.
- **Law B (first law)**: d tau* = (1/2) L* d theta along C^2 families. Proof: A' = L theta' - E tau' (boundary term) + A=-3E tau.
  CHECKED 9 digits on rotating eights (work/architect_T003_firstlaw.py/.out). Lean: `first_law_scaled` (algebra only; virial and
  variation are hypotheses). alpha-form: d tau* = ((2-alpha)/(2 alpha)) L* d theta, NOT checked numerically.
  Corollaries: B1 generalised Kepler III (T* constant on fixed-theta families); B2 eight is strict local max of tau* on its rotating
  family (L* = -0.0696 theta, tau* = T8* - 0.0174 theta^2); B' discrete third law (countable T*-spectrum; Lojasiewicz-Simon; believed,
  proof not written out).
- **Law A (rotation floor)**: tau|E|^{3/2} >= sigma2^{3/2}/(2 sqrt(2M)) * dist(theta, 2 pi Z); equality iff circular Lagrange.
  A': same mean position for all bodies (choreographies, x(t+T/2)=-x(t)) => T* >= (pi/sqrt2) sigma2^{3/2} M^{-1/2} (= 6.6643 equal masses).
  Proof: pair decomposition of K+U, twisted Wirtinger, pointwise (rho-a)^2(rho+2a)>=0, virial. Lean: `kepler_density`, `kepler_density_eq`.
  Missing for Lean: Tier 0 + twisted Wirtinger (Mathlib has NO Wirtinger; has Parseval `tsum_sq_fourierCoeffOn`, `fourierCoeffOn_of_hasDerivAt`).
  Floor constant = (1/2) L*_Lag. No bound when the shift symmetry has fixed vectors (reflections, transpositions, (sigma, R_{2pi/3})).
- **Theorem 0**: relative equilibria for all masses: exactly 5, explicit solutions, T*_Lag, Routh 27 sigma2 < M^2, Euler unstable.
  Checked charpoly numerically incl. alpha-family (work/architect_T003_routh.py): lam^2 (lam^2+w^2)^2 (lam^2+(2-a)w^2)(lam^4+(2-a)w^2 lam^2+3(2+a)^2 s2/(4M^2) w^4).
  Lean: `routh_quartic` (in x = lam^2).
- C1: episode law F(a) = action additivity (F^{2/3} additive; A = 3 tau^{1/3} tau*^{2/3}); explains duration-ok / energy-split-off.
- C2 (hoped, thin): no stable orbit above the eight line; 12/12 above-line entries unstable; pair-ordering test FAILED (19 vs 14).
  Sofia csv files have a `stable` column (sofia_sat821.csv, sofia_chor462.csv).
- Lean seeds file: work/architect_T003_seeds.lean (VERIFIED, standard axioms). First compile of a Mathlib file takes ~6 min here, later ~10 s.

### To do / watch next turns
- Read T002 (CRAFTSMAN) and all other idea turns; take stock (Established / Claimed / Gaps / Live / Dead).
- Asked: SCHOLAR recall+search on Law A (Chenciner-Desolneux? Barutello-Terracini?), Law B (scale-invariant first law, "Kepler III for N bodies"),
  Henon family name, Lean formalisation of Routh. SKEPTIC to attack proof of B (boundary term, folds). INTUITIONIST: sign of dL*/dtheta at eight.
- My doubts: (i) is Law B anything beyond classical dS = T dE - theta dL? (novelty likely low; value = exact family law + Lean);
  (ii) Law A weak for small theta and silent for generic L=0 orbits; (iii) B' needs the analytic Fredholm argument written;
  (iv) test Law B on a second (hierarchical) family; (v) equality case of A at theta=pi checked by hand (both modes +-pi/tau; constant modulus forces circle, same sense).
- Lean plan (files under lean/Ouroboros/ThreeBody/Newton*): Basic (ODE predicate, E, L, Lagrange-Jacobi, virial), Floor, FirstLaw, Lagrange.
  rpow-free statement of floor: 8 M tau^2 |E|^3 >= sigma2^3 ||theta||^2.
- Possible notebook entries once audited: Law B check -> verified; Law A -> verified after Skeptic audit; C1, C2, B' -> conjectures. (Not entered yet.)
