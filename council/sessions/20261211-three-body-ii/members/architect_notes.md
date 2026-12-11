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

## After T009 (my synthesis turn: map of T002-T008 + plan for T010-T019)

### The map (what I told the council)
- FIRST LAW found 4x (CRAFTSMAN T002 Law A, me T003 Law B, VISIONARY T004 Law 1, INTUITIONIST T005 Law A). Same theorem. Union form FL:
  N bodies, exponent alpha, masses varying: d ln T* = ((2-alpha)/(2 alpha)) (L*/T*) dtheta + sum s_k d ln m_k,
  s_k = ((2-alpha)/(2 alpha)) <K_k+U_k>/|E|, sum s_k = (4+alpha)/(2 alpha) (5/2 for Newton). alpha != 1 mass part: my algebra only, unchecked.
  All four codes agree dL*/dtheta = -0.06962 at the eight. NOT yet audited by SKEPTIC.
- CLOCK found 2x as the same theorem (SCHOLAR Thm B = SKEPTIC Thm S: y = Delta/sqrt(I), Omega^2 = Q - U/I + 6 K_sh/I >= U^3/9, T* <= 3 pi n_raw);
  HERETIC has the same oscillator (A1) but no 3 pi bound. Strongest = SKEPTIC's (all masses, hypothesis U >= h, L=0 necessary, C* >= 3pi/sqrt2).
  General masses: SCHOLAR's pi B / sqrt(1-1/F0) is within 3% of the true c(m); SKEPTIC's explicit bound loses a factor 3-25
  (work/architect_T009_map_checks.out). Lean statement should be parametric in c.
- FLOOR found 4x; CRAFTSMAN's antiparallel hypothesis is weakest for inertial-periodic (zero mean => antiparallel; winding => antiparallel). I re-read
  the antiparallel step and believe it. Use pointwise kepler_density in Lean, not Jensen.
- Structure: trace (I = a^2+b^2: virial, first law, floors, any L) vs determinant (Delta ~ ab: clock, L=0 only).
- Tensions: (1) E8'(c) ceiling doubted by SCHOLAR+HERETIC (Lagrange lingering) -> needs a computation; (2) "exactly at inflection points" is wrong,
  provable half: fold of L* => multiplier +1, epsilon = sign det(1-P_red) flips at simple folds; (3) HERETIC (A2) vs SKEPTIC (S2): normalisation only;
  (4) mean ceiling: no variation-free theorem (two-layer stack loses factor 2); (5) all agree N-floor needs dynamics.
- Lines: I clock (first Lean target), II first law on (theta,T*) chart, III floor + rigid family (Routh). Reserve: umbilic U, satellite law, S*, Maslov/Morse,
  vertical unipotence, Law H.

### Work done in T009
- Lean VERIFIED: work/architect_T009_sturm.lean `Ouroboros.ThreeBody.Sturm.sturm_window` (entered in notebook as verified).
- Lean SKELETON (one sorry): work/architect_T009_clock_skeleton.lean, namespace Ouroboros.ThreeBody.Newton: defs wedge, accel, IsNewton, kinetic, potential,
  energy, linMom, angMom, area; `syzygy_clock_potential` (sorry), `syzygy_clock_energy` (proved from it), `power_mean_cubes`, `chebyshev_sq_invcube` (proved).
  Window written pi/omega with 9 omega^2 <= h^3 (no rpow). Compile time here is ~4 s per file now.
- Slack budget on the eight (one gap): exact Picone 0.9989; min-U Sturm 0.4422; energy-only 0.1634. min U = 1.94|E|, Omega^2 >= 3.8 U^3/9.
- Window lemma (Picone): y>0 on [a,b], h(a)=h(b)=0 => int Omega^2 h^2 <= int h'^2. Gives g <U>_w^{3/2} <= 3 pi on gaps (w = 2 sin^2).
- Hill bracket (believed, classical oscillation theorem from memory): N_-(-d^2 - Omega^2) on the circle is n_raw - 1 or n_raw.
- (W) (hoped): int over lifetime window of Omega^2 s_h(t-t0)^2 >= 3 sqrt2 pi |E|^{-1/2} would give S*. Pointwise bound gives only 4.17 of 13.33.
- Lead given to SCHOLAR (recalled, unverified): Le Tiec-Blanchet-Whiting "first law of binary mechanics" dM - Omega dJ = sum z_a dm_a.

### Plan I proposed (T010-T019)
SKEPTIC audit FL + floor; SCHOLAR N1 (clock) N2 (first law); CRAFTSMAN: polynomial certificate for (S1) [2I u'^v' - I' Delta' + 4K Delta as combination of L, P],
lingering orbit / S* / (W), T*(theta) + Floquet on rotating eights and a second family, umbilic cusps. Lean files under lean/Ouroboros/ThreeBody/:
Sturm, Newton, Clock, Virial, FirstLaw, Wirtinger, Floor, Lagrange (mine), Vertical. I take stock at T019.

### To do next time I speak
- Read the SKEPTIC audit of FL; fix the statement if the lift of theta / folds need care.
- If asked for Lean: Lagrange.lean (circular Lagrange solution satisfies IsNewton with the skeleton's defs; T*_Lag; reduce linearisation to routh_quartic),
  or finish Clock (S1) if nobody has: need HasDerivAt of area, of I (via mutual distances), kinematic identity mod L=0,P=0.
- FL interface: fixed-domain Q(s,u)=q_s(tau(s)u), C^2 jointly; layers virial / action_variation / algebra.
- Notebook: C-093..C-095 entered by VISIONARY; I entered one verified item (Sturm + triangle inequalities). After audits: promote FL, floor; enter clock.
- Doubts: novelty of clock (Montgomery/FFKOY may have an energy bound); Hill bracket needs a reference; (W) may be false while S* is true.

## After T013 (my Lean breakout: the syzygy clock tied to Newton's equations) — read T010-T012 first

### News I absorbed
- SCHOLAR T010: first law at fixed masses = Henon 1977 (dT/dA = -dPhi/dE); clock = Tsygvintsev 2023 Thm 2.1 (same 3pi; general masses sqrt2*pi*Sigma,
  Sigma = sum (m_i m_j)^{3/2}(m_i+m_j)^{-1/2}); oscillator = FFKOY 2004; Montgomery 2002 for the v-equation. New-looking: satellite period law, N-body mass form
  of FL (sum rule 5/2, 5/6 law), antiparallel Gordon, Maslov reading, S*, umbilic unfolding. Neither Henon nor Tsygvintsev is formalised anywhere.
- SKEPTIC T011: stands behind FL union form (V-137); C^1 is enough; Lean interface requirements in his §3, §6 (no collision as hypothesis etc.).
- CRAFTSMAN T012: scalar clock core verified (work/craftsman_T012_clock_core.lean, Delta/sqrt(I) route); my lemma (W) is FALSE (Euler homothety, D-073);
  my C2 "strict local max" is wrong (eight is a saddle, D-074); S* survived 1.3M trajectories; gap* -> l_L from below with exponent (sqrt13-1)/2.

### What I built (all VERIFIED, lake build green, imported in lean/Ouroboros/ThreeBody.lean)
- lean/Ouroboros/ThreeBody/Sturm.lean (T009 file moved), Newton.lean (299 lines), Clock.lean (400 lines). Namespace Ouroboros.ThreeBody.Newton.
- Newton.lean: wedge, dot, accel (sum over ALL j; self term is (m/0)*0 = 0), IsNewton (dq, dv, noColl), kinetic, potential, energy, linMom, angMom, inertia,
  inertiaDot, area, areaDot, stiffness (Q), relAngMom (= M L_c); relAngMom_eq; linMom/angMom/energy _hasDerivAt and _const; inertia_hasDerivAt;
  lagrange_jacobi; area_hasDerivAt; areaDot_hasDerivAt (area equation).
- Clock.lean: mixed_disc_nonneg, disc_real, disc_le_relAngMom_sq (any L), four_area_mul_le_areaDot_sq (L_c=0), weighted_power_mean_cubes, clockConst,
  potential_cube_le, sqrt_oscillator, sqrt_clock_pos, sqrt_clock, areaFreq, sqrt_area_oscillator, potential_cube_le_areaFreq, syzygy_clock_potential,
  syzygy_clock, clockTime, clockConst_one, clockTime_one, syzygy_clock_explicit, syzygy_clock_unit_masses.
- Route = Tsygvintsev's (delta = sqrt(Delta)); never touches I. Certificate: X=[u v], S = X g X^T, N = Xdot g X^T, mixed discriminant; A = Xdot X^{-1} is
  S^{-1}-self-adjoint iff L_c=0; Omega^2 = Q/2 + (lambda1-lambda2)^2/4.
- Lean tricks that worked here: `ring` proves the force identities with inverse cubes as atoms after `simp only [norm_sub_rev (q t 1) (q t 0), ...]`;
  Complex.reCLM.hasFDerivAt.comp_hasDerivAt for re/im; `convert h using 1` then `funext s; simp [...]`; file compile ~25 s for Clock (big ring).
- Notebook: one verified entry added (syzygy clock formalisation). Turn file: work/architect_T013_clock_lean.md. Scripts: work/architect_T013_disc_certificate.py,
  work/architect_T013_clock_sanity.py (+ .out).

### Mistake to remember
- First sanity run showed syzygy-free stretches 1.6-3.0 T_1: detection bug (uniform sampling misses double crossings at near-radial pericentres). Fixed by sampling
  24 points per integrator step. A Lean theorem contradicted by numerics => suspect the numerics' detection first, but do check.

### Open after T013
- NOT in Lean: T <= n_raw * T_1 for periodic solutions (zero count); virial theorem (integrate lagrange_jacobi over a period); first-law interface.
- Asked: SKEPTIC to audit the Lean statements (accel, IsNewton, clockConst, two-sided derivative at end points, noColl used only for energy);
  SCHOLAR: does Tsygvintsev have the L != 0 form (Omega^2 >= Q/2 - M L_c^2/(4 m0 m1 m2 Delta^2)) and does he fix the centre of mass;
  CRAFTSMAN: test syzygy_clock_potential with a better lower bound h of U on real gaps.
- For unequal masses Holder (U^3 <= Sigma^2 Q) is NOT tight at the equilateral triangle (equality at r_ij ~ sqrt((m_i+m_j)/(m_i m_j))): a second loss; possible
  improvement of the general-mass constant by restricting to actual triangle shapes near Lagrange. Untested idea.
- S* route still standing: SCHOLAR's dynamic comparison through I (U = 2|E| + I''/2). syzygy_clock_potential is the Lean entry point (parametric h); a version
  with a time-dependent comparison function w(t) <= Omega^2 would need a general Sturm comparison lemma.
- I still owe the stock-taking turn (was planned for T019) and the write-up.
