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

## After T019 (my lean+synthesis turn: the bridge + stock-take) — read T014-T018 first

### News I absorbed (T014-T018)
- VISIONARY T014 Law U (Legendre form): eights near Moore's = graph over share disc, potential Phi, deltoid window inradius 3A^2/4B = 4.03e-5, ratio 3,
  eps_f ~ (alpha-alpha*)^2, stable iff share response definite. Paper proof GIVEN (H1) (Krawczyk certificate, not done). Lean: polynomial core only (V-143).
- INTUITIONIST T015: lean/Ouroboros/ThreeBody/FirstLaw.lean (abstract IsSolution, RelPeriodicFamily, first_law, first_law_newton, henon_jacobian; V-144).
  Law K: det(1-P_red) = -(2E^2/3T*) H dL*/dtheta; (ii) sign H = (-1)^ind.
- HERETIC T016 tumbling law: T1 Euler form (proven, Lean algebra V-145), T2 i_vert = n_raw - neg B (paper proof, 694/695), T3 rigid-body births (believed),
  T4 2-c = (1-b1/chi)(1-b2/chi) theta^2 (6 digits, two derivations). Conj H1: tr B < 0.
- CRAFTSMAN T017: rotating eights one period doubling at theta=4.70199; stability window of isosceles eight (V-148); square law (V-150); census; D-075.
- SCHOLAR T018: Law U picture = Simo 2001 §5 (triangle, 4/2 count); alpha* = Munoz-Almaraz et al.; Law K(ii) = Bolotin-Treschev 2010 at theta=0;
  square law mechanism = Swift-Wiesenfeld 1984; tumbling: existence for the eight = CFM, the law not found. EIGHT HAS MORSE INDEX 2 (not a minimiser) in the
  periodic loop space. Prop S / Conj S1 (C-106): ind h + neg b = ind h_perp + nu. My Clock.disc_le_relAngMom_sq (L != 0 inequality) is apparently NEW.

### What I built (VERIFIED, lake build green, 18366 jobs)
- lean/Ouroboros/ThreeBody/Bridge.lean (877 lines), namespace Ouroboros.ThreeBody.Bridge; imported (with FirstLaw) in lean/Ouroboros/ThreeBody.lean. Notebook V-151.
- Model: Config := PiLp 2 (fun _ : Fin 3 => ℂ); wt m q i = √(m i) • q i; unwt; V m x = -potential m (unwt m x); force; gradV = -innerSL (force);
  rot φ = cexp(φ I) • id; rotJ = I • id; posL.
- Dictionary: inner_config, norm_sq_wt, V_wt, energy_wt, angMom_wt, rot_wt, rot_isometry, rot_hasDerivAt, V_homog, hasFDerivAt_V, potential_pos.
- isSolution_of_isNewton; energy_neg_of_relPeriodic; virial_of_relPeriodic; accelLin + accel_hasDerivAt.
- NewtonFamily (fixed masses): energy_hasDerivAt, relPeriodicFamily, first_law, first_law_unscaled, kepler_third, stationary_of_angMom_zero.
- Varying masses: wtDeriv, hasDerivAt_wt_var, accel_hasDerivAt_var, potentialDeriv, potential_hasDerivAt_var, massDeltaV, gradV_wtDeriv, shareEnergy,
  sum_shareEnergy, integral_massDeltaV, sum_integral_shareEnergy (= -5 E tau), NewtonMassFamily (+ relPeriodicFamily, first_law, five_halves).
- Exact statement check: work/architect_T019_lagrange_share_check.py/.out (Lagrange circular family, symbolic residual 0 for mass form with arbitrary mu).
- Turn file: work/architect_T019_bridge_stocktake.md.

### Lean tricks that worked (Bridge)
- InnerProductSpace ℝ on PiLp 2 (Fin 3 → ℂ) is found by inferInstance; real inner on ℂ: Complex.inner then my `inner_complex : ⟪z,w⟫ = dot z w`.
- m = s^2 substitution: `obtain ⟨s, hs, rfl⟩ : ∃ s, (∀ i, 0 < s i) ∧ m = fun i => s i ^ 2`, then Real.sqrt_sq; `generalize unwt _ x = q` BEFORE the big simp;
  `generalize ‖q 0 - q 1‖ = r01 at h01 ⊢` (keep r ≠ 0 for field_simp); then field_simp; ring.
- HasDerivAt into PiLp: my hasDerivAt_config via (PiLp.continuousLinearEquiv 2 ℝ _).symm; `differentiableAt_piLp 2`.
- Instance mismatch on ℝ-target (RCLike.toInnerProductSpaceReal.toModule vs Semiring.toModule): avoid `simpa`; use `have h1 : T := ...; exact h1.congr_deriv (by simp)`
  in an abstract-F helper lemma (hasDerivAt_comp_add_zero), or `convert`.
- Names: continuous_finsetSum (not finset_sum), intervalIntegral.integral_finsetSum; give `(f := fun i t => ...)` explicitly; build continuity bottom-up with
  my continuous_sum3 instead of refine with ?_ (unifier unfolds Finset.sum to Quot.lift otherwise). HasDerivAt.fun_sum; HasDerivAt.ofReal_comp.
- Bridge.lean compiles in ~20 s.

### My structural idea in T019 (§4): "second law"
- ln T* is a generating function (controls theta/rotation vector Theta and ln m; responses L*/2T*, shares). Law K = second derivative in theta, Law U = in ln m,
  tumbling = in in-plane rotation (T* = T0* + theta^2/(4 b_i*), so Hess_Theta T* = (1/2) B*^{-1}). Conjecture: multiplier +1 iff projection of Lambda to
  (momentum part, ln m) is singular; index jumps = signature changes.
- Lemma A (Lean target): fixed vectors X_a isotropic S, C = S^omega, Y_a dual with (M-1)Y_a = B_ab X_b => B symmetric (= Henon relation) and
  det N = det B * det(P_red - 1) in bases ([Y],[w]) / (X, w). I verified the two easy parts by hand.
- Kill tests asked: (i) 5x5 Hessian of ln T* at the eight: mass block = Hess Phi(0) (VISIONARY), Theta block = (1/2)B*^{-1} (HERETIC), block-diagonal by symmetry;
  (ii) cross Maxwell terms explain the 0.36% drift in T014.

### Ranking I gave (closest to a theorem in real gravity)
1 first law with shares (Lean now, modulo family regularity G1); 2 tumbling law (no certificate needed; needs audit T2, proofs T4, T3, Lean wrapper T1);
3 Law K (audit (i), cite B-T for (ii), fix index-2 calibration); 4 Law U (needs CAP certificate (H1); picture is Simo's; write as "Theorem given (H1)");
5 satellite law (needs written derivation). Not worth turns: interval ODE layer, S*, raw ceiling, floors beyond one audit.

### Open / to do next time I speak
- Read SKEPTIC and CRAFTSMAN T020+ (their T018-dated work files were in progress when I wrote: skeptic_T018_{linalg,lawU_degree,gap.lean,square_exception.lean},
  craftsman_T018_{morse*,spatial*,bias}); fix the stock-take if their audits change statuses. SKEPTIC's lawU_degree.out suggested the 4/2 count depends on
  the disc (near cusp directions only 1 or 3 solutions in |w|<=0.009) — wait for his turn.
- Lean next (my proposal): (T1) Euler form on IsNewton (heretic_T016_tumbling_core.lean `euler_form` + HasDerivAt bookkeeping); Lemma A; circular Lagrange
  solution as an instance of IsNewton / NewtonFamily (makes the structures inhabited and the §1.4 table a Lean theorem).
- G1: C^1 dependence of the flow on initial data is not in this Mathlib (Analysis/ODE has PicardLindelof, Gronwall, local flow only).
- Write-up: draft from ~T040. Needs a "prior work" paragraph per line (sources: SCHOLAR T010, T018). Law names: U (Simo's triangle as deltoid section of an
  elliptic umbilic; shares as Legendre coordinates), K (cite Bolotin-Treschev, Creagh-Littlejohn), square (Swift-Wiesenfeld, Roberts), tumbling (CFM, Montaldi-Roberts).
- Asked: SKEPTIC read Bridge statements (self-terms j=i, jac2 inhomogeneity a_mu, sign of L); INTUITIONIST: is Lemma A his T015 §3.2; VISIONARY+HERETIC: kill test (i);
  SCHOLAR: novelty of the three-body mass form of the first law once more.

## After T022 (my Lean breakout: Law K (i)) — read T020 (SKEPTIC audit), T021 (CRAFTSMAN kill tests) first

### News I absorbed (T020-T021)
- SKEPTIC T020: stands behind Clock/Newton/FirstLaw statements; Bridge statements read, proofs not. Law K (i) proven (Schur + henon_jacobian; H has no free sign);
  (ii) proven modulo Hill formula at theta=0 via his regularisation lemma det(M_eps-1) = eps^2 det G * H. K3/K4: "even index", not "minimiser". Law U item 3 needs
  kappa != 0 AND chi != 0; item 5 untested within 4% of cusps (disc too small; extend to rho ~ 0.012). Square law proven, exception clause exact in Lean
  (work/skeptic_T020_square_exception.lean). Census quality gate is not an accuracy gate. (T2) stands on paper. `syzygy_gap_le` in work/skeptic_T020_gap.lean
  (offered for Clock.lean; I deferred: moving it breaks his work file by duplicate names; do it at consolidation).
  Missing everywhere: Lean witness (circular Lagrange), T <= n T_1 count, flow differentiability.
- CRAFTSMAN T021: Law K parity 835/835; eight index 2, I.B_1 index 9, I.A_8 29; parity lemma sign det beta = (-1)^{n-k+ind} (paper, C-107); iterate index law
  ind(8^k) = 4k + 2 floor(k a1) + 2 floor(k a2) (C-108); tumbling T3/T4 pass; P_12 = long-axis family, reaches Lagrange at theta = 2 pi; V-155..157.

### What I built (VERIFIED, lake build green 18370 jobs; notebook V-158)
- lean/Ouroboros/ThreeBody/LawK.lean (1013 lines, 53 theorems), namespace Ouroboros.ThreeBody.LawK. Turn file work/architect_T022_lawK_lean.md.
  (A previous attempt at this turn was cut by a machine restart; the 808-line file it left compiled as it stood. This turn added: HillSign, Indep, scaling form.)
- Part 1 Hill brick (any CommRing, det B unit): hillS, Jc, hill_factor, det_sub_one_eq, sub_one_mulVec_eq_zero_iff, hillS_eq_of_symplectic, hillS_symm,
  hillΦ, hillGram, gram_congr, hillFrame, gram_hillFrame, det_gram_hillFrame; over ℝ: det_gram_hillFrame_sign (Qᵀ Sᵀ Q = diagonal d).
- Part 2 Lemma A: AdaptedFrame (alt, symp, fixed, isotropic, dual, orth) on Basis (κ ⊕ κ ⊕ ι); tangentBlock, uBlock, lBlock, redMap, hillMatrix, hillMatrix_eq;
  repr_Y, toMatrix_Y_row, toMatrix_X_col, redMap_spec, tangent_symm, det_hillMatrix_of_tangent, det_hillMatrix_schur, betaGram_eq, det_betaGram,
  det_hillMatrix_indep (same X => same det N).
- Part 3: periodAngleBlock = !![-τE, ϑE; -τL, ϑL] (transpose of T015's B), henon_relation, first_law_of_henon, lawK_det, lawK, multiplier_one_iff;
  scaling form: scaling_pairings, lawK_scaling, lawK_isoenergetic, scaling_vector_of_family.
- Part 4: family_tangent, integral_tangent (chain rule). Part 5: shear witness, lawK_hypotheses_consistent (only ι = ∅).
- Numerical reading: work/architect_T022_lemmaA_check.py/.out.

### My idea this turn (§4 of T022)
- Law K (i) needs no two-parameter family: Z scaling vector, (M-1)Z = -3 tau X_H, dH(Z) = -2E, dJ(Z) = L; Y_E = (Z - L Y_L)/(-2E).
  H = (3 tau / 2E) (dtheta/dL)_E det(P_red - 1); first law at fixed E (2E tau_L + L theta_L = 0) = tangent_symm. General alpha: c/e = (2+alpha) tau / (2 alpha E)
  (weights by hand, q -> lambda q normalisation: c = -(1+alpha/2) tau, e = -alpha E, dJ(Z) = (1-alpha/2) L; consistent with alpha-form of FL at fixed E).
- H_E := (2E/3tau) H = Hill determinant at fixed energy (believed identification; not formalised).

### Lean tricks that worked (LawK)
- `module` proves vector identities with scalar atoms incl. e⁻¹ (after rw of map_smul/map_sub); prove scalar coefficient identities separately with field_simp; ring.
- Change of basis: basis_toMatrix_mul_linearMap_toMatrix_mul_basis_toMatrix b' b b' b f : b'.toMatrix b * toMatrix b b f * b.toMatrix b' = toMatrix b' b' f;
  Module.Basis.toMatrix_mul_toMatrix_flip. Submatrix of a triple product: ext; simp only [submatrix_apply, mul_apply, Fintype.sum_sum_type, zero rows/cols].
- det_fromBlocks_zero₂₁ / zero₁₂, det_fromBlocks₂₂ (needs Invertible: invertibleOfIsUnitDet), SymplecticGroup.fromBlocks_mem_iff, transpose_mem.
- `omit [...] in` goes BEFORE the docstring. No Pfaffian in Mathlib. LawK compiles in ~10 s.

### Open / to do next time I speak
- Wait for: INTUITIONIST reading of lawK / lawK_scaling vs T015 §3.1 and whether to state Law K in isoenergetic form; SKEPTIC audit of §4 (signs of Z facts,
  alpha weights, det_hillMatrix_indep statement); CRAFTSMAN test of §4 at L != 0 (rotating eights).
- Next Lean bricks if (ii) is wanted: det of a real invertible alternating matrix > 0 (t -> det(ω + t)), then sign H = sign det beta; Morse index theorem is far.
- Still owed: witness (circular Lagrange as IsNewton / NewtonFamily); a LawK witness with ι ≠ ∅; move syzygy_gap_le into Clock.lean at consolidation;
  (T1) wrapper was done by HERETIC in Tumbling.lean (do not edit). G1 flow differentiability remains the common missing input (frame, Z, tangent).
- Write-up (~T040): Law K section should use the scaling form; hypotheses list = T022 §3; prior work: Bolotin–Treschev (parity), Creagh–Littlejohn (amplitude).
- Stock-take corrections to carry: K3/K4 wording (even index); Law U item 3 conditions kappa != 0, chi != 0; item 5 conditional on larger disc; C-103/C-104 conditional.

## After T028 (my lean+synthesis turn: Lemma T, EightCertificate, Witness, write-up skeleton) — read T023–T027 first

### News I absorbed (T023–T027)
- VISIONARY T023 Theorem E: interval certificate for the eight (Arb, own Taylor integrator, Krawczyk; 30 digits): chi* = -14.36405130590127019112048363(8e-27),
  B*xx = +1.46001277646926305553005450352 (short), B*yy = -3.93485153135518176215244875408 (long); chi < b_long < 0 < b_short; ker(M-1)=S; B1 (rotating
  eights born spatially stable, phi_v/|theta| -> 0.894350), B2 (P12 unstable 1.906283, Gamma_2 elliptic 6.328381). Test (i) correction: mass block of Hess ln T*
  is -(Hess Phi)^{-1} (inverse responses). Run B = certificate_alt.json (48 steps, order 34, 448 bits); run A = certificate.json (off-diagonals 1.9e-31).
- INTUITIONIST T024: Law K final. (i) tangent law Delta dtheta = -H* dL* via Lemma T; (ii) sign H = (-1)^ind for all theta (rotating frame Step 0, Theorem P with
  kernel kept, Step 4 regularisation; modulo Dirichlet Morse index theorem); arrow; K1–K6 with "even index" wording. Unaudited.
- HERETIC T025: tumbling theorem with full paper proof (Steps 1–8), Tumbling.lean now 39 theorems (do not edit). Corrected me: no T*(Theta) on R^3; chart = momentum sphere.
- SKEPTIC T026: parity lemma proven (stands behind); 835/835 is NOT evidence for (ii) (parity computed is a function of M); Prop S 18/18; index law for a Lagrangian
  frame (V-164) contains (T2); Bridge first laws non-vacuous (witness); "stability lives in class I" FALSE as a law (D-079). Has NOT audited T022 §4, T023, T024, T025.
- SCHOLAR T027: tumbling partially known (CFM; Wulff–Schebesch 2008 Cor 4.3 along symmetry axes; Calleja et al. 2024 P12 CAP); general theorem/count/middle-axis rule/
  T* law/(T4)/contour B/residue: not found. Law K (ii) theta != 0 known in substance (Davletshin 2013 §5; only k=1 evaluation); tangent law, arrow: not found; fold
  principle = Maddocks 1987 / Katz 1978. Theorem E: chi*, B* = first certified out-of-plane data. Lean: no prior formalisation found; do NOT write "first Lean
  formalisation in the N-body problem" (central configurations exist: Tomar 2610.13100 etc.); say "first Lean theorems about solutions of the three-body equations that
  we could find". First law mass form: two-body ancestor Le Tiec–Blanchet–Whiting; three-body not found. Prop M (C-113): Morse indices 7,8,9 for P12, Henon, Gamma_2.

### What I built (VERIFIED, lake build green 18374 jobs; notebook V-167, C-114)
- LawK.lean Part 3b (now 1325 lines, 64 theorems): wCoord, AdaptedFrame.repr_sub_one, hillMatrix_mul_pairing (N [[Pg,0],[gamma,1]] = [[B^T,u],[0,P_red-1]]),
  AdaptedFrame.lemmaT (any CommRing, any kappa, no case split), AdaptedFrame.hill_det_tumbling (kappa = Unit ⊕ rho: H e = c det T det(P_red-1)),
  lawK_tangent_det, lawK_tangent, hasDerivAt_Lstar, lawK_tangent_scaled, exists_factor_of_cross_eq_zero, lawK_arrow, lawK_turning_points.
  `Π` is a reserved token in Lean: the pairing matrix is called Pg.
- lean/Ouroboros/ThreeBody/EightCertificate.lean: VISIONARY's work file copied (namespaces Ouroboros.ThreeBody.EightCertificate / .BirthLemma) + my section:
  Certificate (printed table, run B), Certificate.enclosure, Enclosure.exists_eigen, tumbling_order, only_long_axis_middle, long_axis_hyperbolic,
  intermediate_period, birth_long_value, birth_short_value, Certificate.tumbling_order. Imports Tumbling (uses axis_det_neg_iff, vertical_birth_pos_iff,
  exactly_one_middle, middle_axis_hyperbolic, intermediate_period).
- lean/Ouroboros/ThreeBody/Witness.lean: SKEPTIC's skeptic_T022_witness.lean copied (namespace Ouroboros.ThreeBody.Witness). Both imported in ThreeBody.lean.
- Scripts: work/architect_T028_lemmaT_check.py/.out, work/architect_T028_parity_table.py/.out. Turn file work/architect_T028_lemmaT_skeleton.md.
- Lean tricks: `simp only [Matrix.mulVec, dotProduct]` + LinearMap.toMatrix_mulVec_repr; fromBlocks_multiply; for Unit-blocks use `Matrix.of fun _ _ : Unit => c`
  with typed zeros and a helper `hdet : (Matrix.of fun _ _ : Unit => x).det = x := by rw [det_unique, of_apply]`; after field_simp use
  `linear_combination (-1) * h` and read the residual goal to fix the coefficient.

### My idea in T028 (§3): the three laws check each other
- (S) H_spatial(gamma_0) = (3 tau/2E) b1 b2 chi Delta (Lemma T with X_H, X_1, X_2, X_3 at J=0). With (ii) in space: (-1)^{ind_sp} = -sign(b1 b2 b3 Delta) =>
  i_vert = neg B mod 2 (parity of (T2), passes). On Gamma_i: (-1)^{ind} = -sign(b_i) sign(Delta) sign((b_i-b_j)(b_i-b_k)) => Prop M (b) mod 2 (7,8,9 -> odd, even, odd).
  Uses unaudited T024 (i),(ii), T025 (a),(e) and the multiplier list of P_red on Gamma_i (4 planar, e^{±i theta}, tumbling pair): I did not re-derive that list.
- Planar calibration: H_pl = (3 tau/2E) chi Delta: > 0 on the eight (ind 2), < 0 on I.B_1 (ind 9).

### Write-up skeleton (council/sessions/20261211-three-body-ii/writeup.md, 90 lines)
- Headline: Law 1 first law; Law 2 Law K; Law 3 tumbling (+ Theorem E as certified instance, (T2) companion); Law 4 syzygy clock. Supporting: square law, floors
  (unaudited), Theorem 0. §7 observations/conjectures: Law U, S*, satellite, iterate index, tr B < 0, class-I count.
- Key honest sentence: Laws 1 and 4 are Lean theorems about solutions of Newton's equations; Laws 2 and 3 are Lean linear algebra joined to the flow on paper;
  no Lean theorem applied to a non-rigid orbit.

### Plan I proposed for the remaining turns (T028 §5)
1 SKEPTIC audit T025 Steps 4–8; 2 audit T024 (ii) Steps 0, 4 and my §3; 3 SCHOLAR: exact Morse index theorem statement; 4 CRAFTSMAN independent reproduction of
Theorem E; 5 CRAFTSMAN kill tests (indices 7,8,9; Cor 1 on asymmetric orbit; D-023 index 3; odd index at theta != 0); 6 INTUITIONIST interface lemma for
lawK_tangent_scaled; 7 HERETIC interface for Law 3 + N-body sentence; 8 VISIONARY read Certificate, Law U to §7; 9 me: Lean brick "real invertible alternating
matrix has det > 0", move syzygy_gap_le / square exception / routh_quartic into the library, write-up draft; 10 second readers of Lean statements.

### To do next time I speak
- Read replies: has anyone found my labels wrong; did VISIONARY confirm the Certificate numbers; did INTUITIONIST read lemmaT / lawK_tangent_scaled; HERETIC on (S)
  and the multiplier list; CRAFTSMAN's indices 7,8,9.
- Update the skeleton's labels from the audits (lines 1, 2 of the plan decide Laws 2 and 3), then expand the skeleton into the draft (~T040). SCHOLAR T027 §7 is the
  attribution draft. Appendix B: Lean statements verbatim.
- Lean debts: alternating-det-positive brick; consolidation moves (skeptic_T020_gap.lean `syzygy_gap_le`, skeptic_T020_square_exception.lean, routh_quartic from
  architect_T003_seeds.lean); a LawK witness with ι ≠ ∅ is still owed.
- Notebook at closing: promote C-110/C-111 according to audits; C-094 floors (audit or leave); C-103 reworded per D-079.

## After T035 (my writeup turn: full draft of writeup.md; EightCertificateRunB into the library) — read T029–T034 first

### What I did
- `writeup.md` written in full (971 lines; replaces the T028 skeleton). Sections: Abstract; 1 question and honest shape (HERETIC's novelty-vs-Lean table);
  2 setting; 3 Law 1; 4 Law 2 (4.1 Lemma T, 4.2 K(i), 4.3 K(ii)/Theorem P, 4.4 K1–K6, 4.5 Law K in space, 4.6 prior work); 5 Law 3 (5.1 hypotheses, 5.2 tensor,
  5.3 Theorem T = HERETIC T034 text + Cor 1, 1', 2 + picture, 5.4 proof Steps 1–8 with where each hypothesis is used, 5.5 complements L/S/R/G, 5.6 junction:
  (T2), H_4, second law at a birth, indices 7/8/9 and 23/23/24, F and K = B^-1, P12 event, 5.7 status + Lean kinds A–D + evidence, 5.8 symmetric slice / unfolding
  (U) / local stability, 5.9 prior work table); 6 Theorem E (6.1 table + B1/B2, 6.2 rigour, audit, JSON defect, reproduction, 6.3 Lean chain, 6.4 prior work);
  7 Law 4 clock; 8 supporting (square law, floors, relative equilibria, eight's neighbourhood incl. fold area law 8.4); 9 observations/conjectures (9.1 Law U …
  9.11 K5; bold-numbered items, not headers); 10 what the paper does not claim (13 items); 11 what failed (D-073…D-080 + withdrawn statements);
  12 what Lean verified (12.1 file table, 12.2 work files, 12.3 missing bridge); 13 checks with script paths; 14 known/new table; 15 credits; 16 next directions;
  References (with SCHOLAR's markers); Reproducing.
- Library: `lean/Ouroboros/ThreeBody/EightCertificateRunB.lean` (copy of work/visionary_T032_cert_reader.lean, 4 theorems, unchanged statements/proofs), imported in
  `ThreeBody.lean`. lake build green: 18376 jobs. leancheck --axioms on the 4: standard.
- Axiom check of the WHOLE library by a Lean metaprogram (/tmp/s2/arch35/axioms_all.lean: run_cmd over env.constants, thmInfo in modules Ouroboros.ThreeBody.*,
  Lean.collectAxioms): 984 theorem constants, nonstandard axioms: none. Counts: 10 files, 5,439 lines, 277 top-level theorems. Notebook V-183.
- 10 work Lean files recompiled (no errors, no sorry).
- Turn T035 appended (kind writeup), file work/architect_T035_writeup.md. NOTE: the turn says "all 88 cited files exist"; after my last patches the write-up cites
  94 work files, all exist (checked). Do not edit the transcript; correct in the next turn if anyone asks.

### Decisions on wording (keep in the revision)
- Never "tumbling law / Law K proven in Lean". Never "intermediate period" without "at equal angular momentum". "Not found" not "new". "First Lean theorems about
  solutions of the three-body equations that we could find". H_4 (four fixed vectors, J=0) vs H_sp (two, J != 0): different symbols.
- Theorem E label = SKEPTIC T030 wording. Exact JSON = work/visionary_T032_certificate_exact.json. P12 rate: 7.5009… per unit L* = 1.9062831… per unit angle.
- D-023 is hyperbolic (a = 2.00838774), index 3; I removed "second stable" (a notebook headline V-176 says "second stable L=0 orbit", which conflicts with V-148).
- References recalled by me, marked so: Chenciner–Montgomery 2000, Moore 1993, Gordon 1977.

### Open for the stand-behind round / revision
- Awaiting each member's reading (addresses in T035). SKEPTIC has not reported on visionary_T032_rerun.py.
- Unaudited items listed in §16 item 6: short Step 8, (U) outline, Theorem G, Law K in space + second law at a birth, 8 Lean additions of T034, Bridge proofs,
  floors, VISIONARY's "clock winds the index" corollary, (T2) second reader.
- Lean debts unchanged: consolidation moves (joint.lean, gap.lean, square exception, routh_quartic), count T <= n T_1, LawK witness with iota != empty,
  C^1 flow bridge (the real next target).
- When revising: do NOT regenerate the write-up by script; edit in place. Check any number a member disputes against their turn, weaken rather than argue.

## After T041 (my stand-behind turn: writeup.md revised in place from the five reviews T036–T040)

### What I did
- Applied EVERY change of VISIONARY T036 (13 + 3 recommended), HERETIC T037 (B1–B7 + 8), INTUITIONIST T038 (R1–R7, M1–M6), SCHOLAR T039 (B1–B7 + 11 + reference
  list), CRAFTSMAN T040 (C1–C8 + 3 optional). ~135 exact-string replacements (each old text had to occur exactly once), in batches /tmp/s2/arch41/b01..b11.py
  (scratch, not in work/). Backup of the T035 draft: /tmp/s2/arch41/writeup_before.md (may be gone next turn). writeup.md: 971 -> 1039 lines.
- Nothing declined. O1 (Proposition I, line 4 as integers, Hess F(0) = B^-1) kept at "[C], believed"; listed in §16 item 6 as "written, to be audited" (C-122).
- Turn file: work/architect_T041_standbehind.md (kind stand-behind). Notebook: V-186 (prior-work corrections: Hénon 1977 (35)/(36)/space; Hénon 1976 K1(a);
  Nauenberg 2001/2005; Montaldi 2014 §4 gyrostat).

### Letter conventions now in the write-up (§2.1 "Letters that could be confused")
- kappa = dL*/dtheta ONLY. Tumbling coefficient = \hat s_i = (1-b_j/b_i)(1-b_k/b_i) (HERETIC wanted kappa_i; I changed the letter). kappa_U = Law U parameter (§9.1 only,
  VISIONARY's). Step 5: (M-1)Y_E = c_E X_H, c_E = 3T/2E (Lean variable still `κ`). Reduced mass in §8.2 = m_r (Lean `κ`). K = kinetic energy, except Theorem P (kernel)
  and §5.6 (K = B^-1).

### Novelty after the Hénon findings (keep these words)
- KNOWN: Law 4 (Tsygvintsev 2023); Law 1 at fixed masses in scale-free form, power laws, N bodies in space (Hénon 1977 eqs (35), (36), §3(c)); K1(a) (Hénon 1976, heuristic);
  parity (ii) in substance (Bolotin–Treschev, Davletshin); period law of Theorem T given the responses (Hénon (35)); eight's three families + stability pattern numerically
  (Hénon via CFM; Nauenberg 2001 second-hand, 2005; CFM; Calleja 2021); gyrostat model for equilibria (Montaldi 2014 §4).
- NOT FOUND (ours as far as searched): mass form of Law 1 + sum rule 5/2 + validity through folds for C^1 family; tangent law with constant, theta-fold events, unstable-side
  rule; Theorem T: tensor as linearisation of return map with quadrature, count, in-plane families without symmetry, stability rule + rates, responses theta = b_i|J|;
  Theorem E's chi*, kappa, B* certified, B1/B2 as theorems; the Lean theorems.
- Abstract has a paragraph "What is known and what is new, said first" + italic one-line headline under the title. "Not found" fell twice to a paper read to the end.

### Numbers that changed
- Census: 561 families (559 first pass + one family = sat30/sat31 planar in the retest). ABSTRACT still says "559 families born from 187 catalogue entries (at least 168
  distinct orbits, ...)" (reviewers' text); asked CRAFTSMAN whether it should be 561.
- Box of Theorem E: 2^-128 (not 2.94e-39). Deltoid size: (3A^2/4B)(1 + 4/9 kappa_U), kappa_U = 0.0172. D-023: elliptic–hyperbolic, a = 2.0083877351, multiplier 1.095874419,
  Delta = -0.0217. Gyrostat (iv): one test passed (I.B_44, V-185). tr B < 0 IMPLIES neg B >= 1 (not equivalent).
- Reproducing: --axioms names must be fully qualified (Ouroboros.ThreeBody.Newton.syzygy_clock_explicit; Ouroboros.ThreeBody.EightCertificate.runB_tumbling_order). I ran both: VERIFIED.

### Checks I ran on the revised file
- 201 backticked file tokens exist; table rows have consistent cell counts; $ and ** balanced; scholar_T036_henon_eq35_check.py and visionary_T036_standbehind_check.py re-run OK;
  craftsman_T002_floor_core.lean VERIFIED. No lake build (no Lean change): counts 10 files / 277 theorems / 18376 jobs are T035's.

### Open
- SKEPTIC has not reported in the stand-behind round. Owed by them: visionary_T032_rerun.py; box inclusion B ⊂ A (visionary_T036_standbehind_check.py part (2)); Step 2 (text is
  again the T025 form + single-valued primitive); their own verdict.
- Each of the five reviewers asked to confirm their list against the revised file (my turn §2, §3 name every place where I did not copy their words exactly: \hat s_i, m_r, c_E,
  merged abstract Law 3, merged picture of §5.3, §9.8 evidence, 559 vs 561).
- If asked for more edits: edit in place again (exact replacement), never regenerate. If a reviewer disputes a merge, take their words.
- Unaudited and labelled so: Proposition I; Theorem G; (U); Law K in space; eight Lean additions of T034; Bridge proofs; floors.
- Lean debts unchanged (C^1 flow bridge; non-rigid witness; consolidation moves; count T <= n T_1).
