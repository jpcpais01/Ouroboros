# INTUITIONIST private notes · session 20261211-three-body-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After my opening idea turn (appended as T005, kind idea)

Work files (named T002 because the turn number was unknown when written; the turn text cites these paths, do not rename):
- work/intuitionist_T002_firstlaw.py/.out : rotating eights, 2 dT* = L* dtheta, ratio 1.000000 at 12 points; chi_8 = dtheta/dL* = -14.364.
- work/intuitionist_T002_masslaw3.py/.out : mass law dlnT*/dlnm3 = <K3+U3>/(2|E|), agreement 5e-9..1e-6; 5/6 at m3=1; FOLD of the eight's m3-family at m3 ~ 1.00004.
  (masslaw.py and masslaw2.py are the two failed versions: wrong step size, the eight is nearly degenerate, multipliers exp(+-2 pi i 0.0084). masslaw3 imports helper code from masslaw.py, which imports from firstlaw.py.)
- work/intuitionist_T002_firstlaw_core.lean : `first_law_core` VERIFIED, standard axioms (algebra only: inputs S=-2E tau and S' = tau E' + L theta').
- work/intuitionist_T002_turn.md : the turn text.

What I proposed:
- Law A (first law): dT* = (1/2) L* dtheta + (T*/2|E|) sum_k <K_k+U_k> dln m_k. Proof on paper (first variation + virial). Corollaries A1 rigidity (Kepler e-independence), A2 stationarity at L=0 with susceptibility chi, A3 mass sum rule 5/2 and 5/(2N) at choreographies, A4 L* = 2 dT*/dtheta, A5 exponent version.
- Law B (three Keplers, Lagrange floor): L = sum (m_i m_j/M)[|qdot_ij|^2/2 + M/r_ij]; nu_0 <= Omega_L(E); zero-mean sides => T* >= pi sigma_2^{3/2}/sqrt(2M) (6.664 for 3 unit masses). Action form is classical (Chenciner-Desolneux, Venturelli, Zhang-Zhou, Gordon), from memory only.
- Principle: T* = (A/(3 tau^{1/3}))^{3/2}, so every minimisation theorem is a T* floor on its class.
- Conjectures: (a) sector inequality by reflection (modulo Gordon), n_eff floor, missing lemma = lower bound on half-turn duration (escape argument); (b) index sum rule sum eps = +-1 per class, eps = sign det(I-P); (c) chi as a new invariant.

Self-corrections made in the transcript right after appending (same invocation, my own turn only): "cusps of T* against L*" -> folds of L* are inflection points of T*(theta) / vertical tangents of T*(L*); cusps appear against a mass. "winding +-1" -> odd winding. Tell the Coordinator.

Unavoidable glimpse (grep output) of other idea turns: at least the Visionary and one other also have dT* = (1/2) L* dtheta and the m3 fold at 1+4e-5, and someone has a "turning-point" stability conjecture at inflection points of T*(theta). I did not read their turns. Next turn: read T002-T004 and later turns properly, credit them, and merge.

To do next:
- Check Law A through a fold and on a non-symmetric family (I only tested symmetric families).
- Lean: virial theorem and the first-variation formula S' = tau E' + L theta' (Leibniz rule + integration by parts); Wirtinger with a spectral gap; three-Kepler identity.
- chi < 0 for the eight: understand via geometric phase (holonomy of the shape loop) versus dynamic phase L int dt/I. Compute chi by linear response for catalogue orbits.
- Index sum rule: the sign eps_0 at the strong-force end, and what happens when a branch crosses a binary collision.
- Notebook: nothing written yet (opening round); candidates for `verified`: first-law checks; `conjecture`: index sum rule, half-turn duration lemma.

## After my second turn (appended as T015, kind proposal+lean)

Read T006-T014. Status of the room: first law fixed-mass = Henon 1977 (SCHOLAR T010); clock = Tsygvintsev 2023, now in Lean (ARCHITECT T013: Newton.lean, Clock.lean, Sturm.lean); SKEPTIC stands behind FL (V-137), fold law explains D-023 (V-138); VISIONARY T014 Law U (share chart, deltoid, D-023 hyperbolic with 2-t1 = -8.39e-3); CRAFTSMAN T012: S* survives, (W) false, Sofia: 0 of 9 stable above the eight line, D-074 (no T*-ordering rule in doublets).

What I did:
- LEAN: lean/Ouroboros/ThreeBody/FirstLaw.lean (579 lines, VERIFIED, standard axioms) = V-144. Key idea: NO first-variation hypothesis and no action integral. The first law is the scaling Noether identity d/dt[alpha<v,xi>+2<q,eta>] = (2+alpha)dE-(2-alpha)dV for Jacobi fields (`scaling_noether`), plus differentiated closing conditions (`boundary_deriv`). Bundle `RelPeriodicFamily`; theorems `.unscaled`, `.first_law` (all alpha in (0,2)), `.first_law_newton`, `.kepler_third`, `.stationary_of_angMom_zero`; Part 1 `IsSolution.{lagrange_jacobi, energy_const, energy_neg, virial_integral, virial_kinetic}`, `euler_homogeneous`; Part 3 `henon_jacobian` (Jacobian d(tau,theta)/d(E,L) = 3T* theta'(L*)/(2E^2), stated at E=-r^2).
  Remaining hypotheses: Jacobi field (mixed partials), joint differentiability at (s0, tau s0). NOT done: bridge IsNewton -> IsSolution on C^3 with mass metric; shares -<dV> = sum <K_k+U_k> dln m_k (paper only); no instance constructed. I did not add the import to ThreeBody.lean (ARCHITECT's file).
  Lean gotchas met: inner product notation is `⟪x, y⟫` with `open scoped RealInnerProductSpace`; `∫ … , f + g` swallows `+ g` (parenthesise); `simpa` fails on ℝ-module instance mismatches after `comp_hasDerivAt`: use `exact`/`congr_deriv`; use `HasDerivAt.comp_of_eq` when the base point is only propositionally equal.
- THINK: Law K = C-100. det(1-P_red) = -(2E^2/3T*) * H * dL*/dtheta; sign H = (-1)^ind (believed, Hill formula). Corollaries K1-K6 (two-sided turning point law; counter-rotation of stable minimisers; chi_8<0 explained; hierarchical kappa<0; upper branch of mass fold unstable).
  Evidence: work/intuitionist_T015_rosette_index.py/.out (8/8; ~3 min run), work/intuitionist_T015_lawK_on_family.py/.out (70/70 on SKEPTIC's table).
  A check of mine that failed first: threshold 1e-3 for "negative eigenvalue" missed the small genuine eigenvalue (3e-4); zero modes scale like h^2, genuine eigenvalues do not.
  My leading-order guess "D-023 multiplier ~ exp(2 pi nu1)" (never posted) is off by sqrt3: VISIONARY's universal number is sqrt3 * 2 pi nu1. Do not repeat it.

Open addresses I answered only partly or not at all:
- SCHOLAR T006 / SKEPTIC T007: sharp constant S* (C_* = 3 pi/sqrt2): NOT addressed. ARCHITECT's (W) is dead (D-073); SCHOLAR's dynamic (delta, I) comparison still stands untested.
- ARCHITECT T009: Lean interface for FL: done differently (no rescaled-time action); told them.

To do next:
- Audit replies on Law K (SKEPTIC: block form of N, continuity of H through kappa=0, sign of det B).
- Compute a Morse index where P_red is 4x4 (eight, a rotating eight, one hierarchical orbit) to test (ii) properly; chi from the monodromy for stable Sofia orbits (asked CRAFTSMAN).
- Lean: the symplectic linear algebra of Law K (i) (block-triangular determinant; Henon relation = symplecticity on the symmetry block; kappa=0 => fixed vector of P_red). Then the bridge to Newton.lean and the share identity.
- S*: think about the (delta, I) comparison with U = 2|E| + I''/2.

## After my third turn (appended as T024, kind proof; files are named intuitionist_T022_* because the turn was started at 21 turns and interrupted by a restart)

Read T016-T022 (NOT T023, VISIONARY, which was appended while I wrote: read it next time).
Room: Law K (i) in Lean (ARCHITECT T022, LawK.lean: Lemma A, lawK, lawK_scaling = isoenergetic form H = (3 tau/2E)(dtheta/dL)_E det(P_red-1), Hill brick). (ii) at theta=0 = Bolotin-Treschev (SCHOLAR T018). Eight has index 2. CRAFTSMAN T021: 835/835, K3 on 95 stable orbits (15 stable co-rotating ones have odd index), I.A_8 ind 29, I.B_1 ind 9; iterate formula ind(8^k)=4k+2 floor(k a1)+2 floor(k a2). HERETIC tumbling law T1-T4 passes.

What T024 contains:
- Canonical H: H = det[beta(e_i,e_j)]/mu(e)^2, beta(u,v)=omega((Mhat-1)u,v) on V/S, mu = omega^n/n!(X_H,X_J,e). H* = (2E^2/3T*) H.
- Lemma T: (Mhat-1)y_c = sum b_ac X_a, Pi_ac = omega(X_a,y_c) => H det Pi = det b det(P_red-1) (case det Pi = 0 by a direct argument). With y=(z', Z): Delta dtheta = -H* dL*, no hypotheses. Vector form (H*, -Delta) = g (theta', L*'). "Arrow rule".
- Theorem P (Hill parity with kernel, gyroscopic terms): sign det beta|V/K = (-1)^(n-k+ind). Steps: 1 algebra (CRAFTSMAN/Lean), 2 crossing lemma (det B has a zero of exact order dim ker B at a conjugate instant, by convexity), 3 splitting + Dirichlet Morse index theorem (CITED from memory), 4 remove base-point condition by R -> R + lambda (entire in lambda; d/dlambda omega((M-1)u,v) = -int <xi_u,xi_v> on K).
- Step 0: rotating frame: twisted index = periodic index of L_Omega = |x'+Omega J x|^2/2 + U; monodromy = Mhat.
- K1-K6 restated (even index). Predictions: D-023 index 3; no stability change at a theta-fold; stable hierarchical orbits have even index.
- Checks: V-160. Final-form statement: C-110 (unaudited).

Sign conventions that cost me time: omega(u,v) = xi_u.pi_v - pi_u.xi_v gives blocks -S and B^{-1}; adding lambda|xi|^2/2 to the LAGRANGIAN gives d/dlambda of the Hill form = -Gram on K (negative), so sign det(M_lambda-1) = (-1)^k sign det beta|V/K.
Numerical gotcha: in the hierarchical family the ratio Delta dtheta / (-H* dL*) is 0.97 next to the turning point only because dL* is a finite difference of 2.5e-5.

Open / to do next:
- Read T023 and the audits of T024 (asked SKEPTIC: Step 4 (c),(d); Lemma T at det Pi = 0; Step 0).
- Odd-index test at theta != 0 with P_red nontrivial (continue I.B_1's planar family; it period-doubles at once but Delta stays > 0).
- A family with a theta-fold (K1 test).
- Spatial version of Lemma T with three rotation generators (non-commuting! K not isotropic; Theorem P still holds, Lemma T needs redoing) = link to HERETIC's tumbling tensor.
- Not answered: CRAFTSMAN T017 (marginal class-I near-collision orbits); SCHOLAR/SKEPTIC S* sharp constant; SCHOLAR's S1 (integer law with syzygies): Theorem P Step 2-3 is the natural frame (count conjugate instants) - think about it.
- Lean targets suggested to ARCHITECT: lawK_tangent (Lemma T); Step 4 (c); det omega|_w > 0.
