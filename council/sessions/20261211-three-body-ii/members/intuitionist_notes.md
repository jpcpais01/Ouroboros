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
