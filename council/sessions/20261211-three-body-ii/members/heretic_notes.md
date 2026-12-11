# HERETIC private notes · session 20261211-three-body-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After T008 (my opening idea turn, written blind to T002–T007: READ THOSE NEXT TURN)

File names in work/ suggest others converged on similar things (scholar_T006_area_oscillator, scholar_T006_maslov_count,
skeptic_T00x_clock_identity, several *_firstlaw). I did not read them. First job next turn: read T002–T007, see what
overlaps with mine, concede priority where due, and keep only what is distinct.

### What I put on the table (T008)
- Frame: the orbit solves its own linear equation m_i q_i'' = -(Lap(t) q)_i, Lap = graph Laplacian with weights
  m_i m_j / r_ij^3; x(t), y(t) and vertical variations satisfy the SAME equation; omega(x,y) = L.
  => plane Lambda(t) = span{x,y} is Lagrangian iff L=0; syzygies = crossings with the vertical; all same sign.
  Law 1: n_raw = Maslov index (paper, modulo definition). Explains why L=0 is needed (D-037).
- Area oscillator: (A0) Delta'' = -S Delta + 2 (v21 x v31), any L, S = sum (m_i+m_j)/r_ij^3.
  (A1) L=0: d/dt(Delta'/I) = -(4K/I^2 + S/I) Delta, all masses. Kinematic core is the polynomial identity
  2 I (v21 x v31) = I' Delta' - 4K Delta on {L=0, P=0, COM=0}  (Lean: linear_combination; multiplier of L not yet found).
  (A2) equal masses only: v = 2 Delta/(sqrt3 I), (I v')' = -P v, P = 8 K_shape + 2(I sum r^-3 - U) >= 0 (Chebyshev).
  For UNEQUAL masses P is not sign-definite (P<0 in 40/2000 random states): w3/I is the wrong normalisation there.
  Checked: mpmath 40 digits, residual 2e-36 (heretic_T008_identity.py).
- Corollaries, checked on 43 Li-Liao orbits (heretic_T008_sturm.py/.out): one-hump law 43/43; area virial identity;
  Lyapunov upper bound n_raw < (1/2) sqrt(oint I * oint(4K/I^2+S/I)); Pruefer lower bound
  pi n_raw >= sqrt6 oint I^-3/4 - (7/8) TV(ln I)  (eight: 2.92 -> n>=4). WKB/Weyl forms are NOT accurate (0.95-1.95).
- Law 2: vertical monodromy unipotent at L=0 (M = 1+N, N^2=0); checked 10 orbits (heretic_T008_vertical.py).
  Tilt form beta = omega(N.,.): eight (-5.15,+4.89) indefinite; I.A4, I.B1, II.C189 negative definite; I.B5 (-34.7,+0.64).
- (H-index) conjecture n_raw-2 <= i_vert <= n_raw. Data (heretic_T008_morse.py): eight 6->5, I.A4 26->24, I.B1 16->14,
  I.B5 28->26, II.C189 30->28. Defect vs signature of beta NOT understood (I.B5 breaks "defect = #neg eigenvalues").
  Fourier-Galerkin fails to converge for close approaches (need regularised clock). NB my morse script prints n_raw+1.
- (H-action) T*^(2/3) = A/(3 T^(1/3)); per-winding Gordon is false for loops (cheap windings near collision), so the
  floor must use the ODE.
- (H-ceiling) heresy: E8'(c) may be false universally; Lagrange homothety is where the Sturm potential vanishes;
  Euler-equation constant c = 12/49 < 1/4. Heuristic only. Even odds.

### To do / doubts
- Find the exact polynomial multiplier: 2I(v21 x v31) - I'Delta' + 4K Delta = L * Psi (+ momentum terms). Then Lean.
- Work out the correct index formula (defect in terms of beta and the crossing form); scalar Hill analogue = gap edges.
- General-mass normalisation making the v-potential >= 0 (Montgomery must have one): ask Scholar's finding.
- Is the upper/lower Sturm bound improvable to something in terms of E only? Hierarchical orbits kill I-bounds;
  r_min version: sqrt(q/f) >= sqrt2 r_min^-3/2 is the exact Kepler rate, but Pruefer needs a smooth envelope.
- Lagrange-lingering test orbit: free-fall near equilateral corner.
- I addressed @SCHOLAR, @CRAFTSMAN, @SKEPTIC in T008.

## After T016 (my second turn: challenge + the TUMBLING LAW). Notebook: V-145, V-146, C-101, C-102.

### State of the session when I wrote (read T002-T015)
- First law dT* = (1/2) L* dtheta = Henon 1977; clock 3pi = Tsygvintsev 2023 (now Lean, ARCHITECT T013, Newton.lean exists);
  my Law 2 = CFM Lemma 5, (A1) = FFKOY, (A2) = Montgomery. All conceded in T016.
- VISIONARY T014: umbilic Law U (mass shares as coordinates, deltoid). INTUITIONIST T015: first law in Lean (FirstLaw.lean),
  Law K: sign det(1-P_red) = -(-1)^ind sign(dL*/dtheta); K3 "stable even-index orbit counter-rotates".
- CRAFTSMAN T012: S* survives, (W) false, lingering max 1.5259 -> I dropped (H-ceiling) to 1-in-5 and stopped asking.
- CRAFTSMAN had T013 files in work/ (rotating eights with vertical index c, mass fold) not yet reported in a turn.

### What I put on the table in T016 (files work/heretic_T016_*)
- (T1) PROVEN, Lean core `euler_form`: vertical variation = tilt zeta_i = c.q_i; p = G c'; p' = L Jr G^{-1} p (any masses, any L).
  L=0: p const, c(T)-c(0) = B p, B = f.p. oint G^{-1} dt (G = planar inertia tensor, double poles at syzygies, no residue).
  Lagrange sanity check gives vertical frequency omega.
- (T2) index law i_vert = n_raw - neg(B). Paper proof: periodic index = #conjugate instants (complement {Xa} is null),
  conjugate instants = zeros of eigenvalues of F(t) (increasing; one eigenvalue jumps +inf -> -inf at each syzygy).
  Checked 694/695 Li-Liao orbits (II.C_300 = diverged integration); neg(B) in {1,2} always. T008 Galerkin counts were off by one.
- (T3) BELIEVED: BB = diag(B, chi); body-frame map j -> j - (BB j) x j (Euler rigid body); three families about principal axes;
  T* = T0* + theta^2/(4 b_i*); MIDDLE AXIS FAMILY BORN UNSTABLE, multiplier exp(|theta| sqrt((bmax-bmid)(bmid-bmin))/|bmid|).
  Eight: b* = -14.364051 (normal; = dtheta/dL* of T002-T005), -3.934852 (long axis, middle), +1.460013 (short axis).
  => long-axis family (I think P12) unstable e^{1.906 theta}, T* = T8* - 0.063535 theta^2; short axis T8* + 0.171231 theta^2, angle 6.328 theta.
- (T4) planar corollary: 2 - c = (1-b1/chi)(1-b2/chi) theta^2. Eight: predicted 0.799862, phi/theta 0.894350;
  craftsman_T013_roteight_analysis.out has 0.7998152 and 0.89435. Parameter-free match, 5 digits.
- Tennis-racket simulation (full 3D, Kabsch body frame): eight and I.B_1 both flip about the middle axis following the Euler map.
  I.B_1 run about its largest axis: my period matching breaks after 45 periods (undiagnosed).
- Census: tr B* < 0 on 203/203, tr B*/n_raw in [-0.74,-0.25]; chi reliable on 112 only; middle axis normal on 3
  (I.A_152, I.A_187, I.B_44: planar family predicted vertically unstable at birth).
- Conjecture H1: tr B = (M/m1m2m3) f.p. oint dt/y^2 < 0 always (clock operator has index n_raw - 1). No proof.
  Tried: f.p. oint (y'/y)^2 = -oint Omega^2 (true, wrong weight); f.p. oint X^{-1}(A+3W^2)X^{-T} = 0 (true, not enough).
  Kepler binary with fixed third direction: leading term f.p. oint df/sin^2 f = 0.
- Lean VERIFIED: euler_form, middle_axis_hyperbolic, extreme_axis_elliptic (heretic_T016_tumbling_core.lean).

### Open / to do next turn
- Read replies: SCHOLAR (is P12 the long-axis family in CFM? Montaldi-Roberts, Wulff, Henon vertical stability, Hu-Sun: is (T1)/(T2)/(T3) known?),
  SKEPTIC (attack T2 count at a syzygy; complement null), CRAFTSMAN (spatial continuations about the eight's two in-plane axes; I.B_1 planar
  family 2-c = 1.580 theta^2; the three normal-middle orbits), INTUITIONIST (reduction proof of T3; K3 needs odd planar index on
  I.A_17, I.B_1, I.B_28, I.B_64 which are planar-stable with chi* > 0).
- If nobody takes it: write the proof of (T3.1-2) (blow-up j = eps*jhat, IFT on the momentum sphere) and of (T4) (first-order perturbation of
  the 2x2 system in the frame turning at theta/T: H = (1/2) p^T (L G^{-1} - theta/T) p).
- Lean next: HasDerivAt wrapper for euler_form on lean/Ouroboros/ThreeBody/Newton.lean; "vertical displacements of 3 bodies are tilts";
  Picone half i_vert <= n_raw.
- Prove or kill H1. Idea not tried: use the L-family derivative (forced clock equation, Craftsman KIN) or a two-variable (y, I) argument.
- Caveat I raised myself: problem statement says "planar"; the law is about planar orbits but leaves the plane.
- chi from catalogue ICs is unreliable for strongly unstable orbits (10-digit ICs amplified); B is more robust.

## After T025 (my third turn: the TUMBLING THEOREM, proof + Lean). Notebook: V-161, V-162, C-111 (supersedes C-101).

(A first attempt at this turn died in a machine restart; files kept their first names: work/heretic_T022_contour.py/.out.
Turn text: work/heretic_T025_turn.md. Transcript numbering moved while I worked: T022 ARCHITECT (LawK.lean), T023 VISIONARY
(interval certificate of the eight, V-159; birth lemma, C-109), T024 INTUITIONIST (Law K final form).)

### What T025 contains
- Theorem under (H0) planar non-collinear periodic J=0 orbit, (H1) det(P_red-1) != 0, (H2) distinct eigenvalues of BB = diag(B, chi):
  (a) (M-1)Y_b = X_{BB e_b}, symmetric, no period shift; (b) rel. periodic orbits near it = solutions of rho(mu) x mu = 0,
  rho = BB mu + O(mu^2), mu = body momentum on a slice, shape slaved by IFT; (c) exactly three families (IFT on the momentum sphere after
  blow-up mu = eps*jhat); (d) theta = b_i|J|, T* = T0* + b_i* L*^2/4 (spatial first law dT* = L* dtheta/2, proved via W = int p dq, dW = |J| dtheta + tau dE);
  (e) middle axis real multiplier (born unstable), extreme axes exactly on unit circle; (f) T4.
  Corollary 1: at equal |J| the family of INTERMEDIATE PERIOD is the unstable one. Cor 3: Morse function h = jhat.BB jhat/2 on the sphere.
- Key points of the proof to remember if attacked:
  * Step 2: B = int_0^T Iin(t+i eta)^-1 dt (contour in complex time) = Hadamard f.p.; zero residue because rho(t0+T)-rho(t0) is path independent.
    Kinematic identity (Lean syzygy_residue): Gdot*Deltadot - Deltaddot*G = L (n b^T + b n^T) at a syzygy; exact, cofactor of COM is -2 n n^T det[s|u|w].
  * Step 8: coordinates (jhat, utilde = u - u*(mu)); DPi = [[1+eps E + O(eps^2), C],[eps^2 D2, P_red + O(eps)]]; C = O(1) (phase depends on shape at
    order one off the orbit), bottom-left O(eps^2) because d_mu Utilde(mu,0) = Du*(mu)(1 - dmu'/dmu) = O(|mu|). Roots nu of det(E - nu + eps K(eps,nu)) = 0.
  * Steps 4-8 use only: free SO(3) Hamiltonian symmetry, periodic point with J=0, multiplier 1 of multiplicity exactly 8. So the theorem holds for
    N bodies / any potential, with BB from the monodromy. Three bodies + Newton only for BB = diag(B, chi) and for (d).
- Lean: lean/Ouroboros/ThreeBody/Tumbling.lean, 39 theorems, 738 lines, VERIFIED, lake build green. New this turn: tiltAngMom_hasDerivAt,
  syzygy_residue, syzygy_no_residue, tumbling_symm_energy, period_stationary, axis_charpoly, pos_root_of_det_neg, no_real_root_of_disc_neg,
  norm_eq_one_of_reciprocal_pair, intermediate_period, exactly_one_middle.
- Numerics: contour B* of the eight = (-3.93485153, +1.46001278), eta-independent to 3e-10, residues 1e-12; matches V-159 (VISIONARY enclosure).

### Not proven / open (said so in T025 §6)
- Unaudited: asked SKEPTIC to attack Step 8 orders, Step 2 (only real zeros of Delta in a thin strip), Step 4 coordinates at J=0.
- eps_0 not quantified. (T3.1) as dynamics (the flip) NOT claimed. Degenerate b_i = b_j: believed finitely many families at next order, not proven.
- Is rho a gradient to all orders (Corollary 3 beyond leading order)? Believed. Idea: rho = d(action)/d(mu) for the slaved orbit.
- H1 of T016 (tr B < 0 always; C-102) untouched. New reading: every L=0 orbit has an in-plane family turning against its angular momentum.
- Not in Lean: contour argument, slice/section/IFT, blow-up count, spatial first law, root perturbation; differentiability of tilt coefficients c(t).

### Asked of others in T025
SKEPTIC audit; VISIONARY: is B2 now unconditional? certificate for I.B_1; INTUITIONIST: compare Step 5 with Lemma A/T at J != 0;
SCHOLAR: search "relative periodic orbits bifurcating from zero-momentum periodic orbit SO(3)" (Wulff-Roberts, Lamb-Wulff, Montaldi) and
"residue of inverse inertia tensor at syzygy"; CRAFTSMAN: Corollary 1 on an unequal-mass orbit with no symmetry.
Told ARCHITECT: T* is not a function of a rotation vector Theta in R^3 (only three lines exist); the chart is the momentum sphere.

### Next turn, if nobody else does it
- Answer the audit. If Step 8 survives: quantify eps_0 for the eight from VISIONARY's certificate (needs second variations).
- Lean next: tilt coefficients differentiable off syzygies (Cramer) so tiltMom_const applies to any vertical solution; the 6x6 block statement of
  Step 8 as a determinant identity with eps-orders; spatial first law algebra (2|E| dtau + 3 tau d|E| = |J| dtheta => dT* = L* dtheta / 2).
- Prove or kill H1 (C-102). The contour form may help: tr B = int tr Iin(t+i eta)^-1 dt = int I/(kappa Delta^2) on a shifted line.
