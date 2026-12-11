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

## After T034 (my fourth turn: FINAL STATEMENT of the tumbling theorem). Notebook: V-181, V-182, C-121.

NUMBERING TRAP: the turn text says "this is T033" and the file is work/heretic_T033_turn.md, but it was appended as **T034**
(SCHOLAR took T032 and VISIONARY T033 while I worked). Work files: heretic_T032_mirror.py/.out, heretic_T032_mirror_extra.py/.out.
I cannot edit the appended turn; told the Coordinator.

### What T034 contains
- Final statement: (H0) periodic in the inertial frame, planar, J=0, non-collinear; (H1) det(P_red-1) != 0; (H2) distinct b_i.
  DEFINITION of BB by linear algebra from the monodromy: Y_b unique mod S with dJ(Y_b)=e_b, dH(Y_b)=0, (M-1)Y_b in S;
  (M-1)Y_b = sum BB_ab X_a - tau_b X_H. (So the theorem needs no complex analysis; the contour integral is a FORMULA for B.)
  Theorem T (a)-(f) unchanged in content. Cor 1 (equal |J|: intermediate period unstable), Cor 1' (equal angle: k_i = 1/b_i, cyclic
  order with 0; on the eight the intermediate curve in theta is Henon's, stable), Cor 2.
- Complements: (L) INTUITIONIST's Lefschetz existence + sum rule; (S) mine: mirror symmetry pins the axes of B (S B S = B),
  rotation of order >= 3 kills (H2), (H0) <=> L-reversing symmetry (reflection + half-period shift; brake; time reversal o point
  reflection o exchange of equal masses); a mirror REVERSOR preserves L (gives nothing); (R) SKEPTIC, known (Wulff 2003 via W-S 3.21);
  R* with my heuristic order eps^(k'/2), k' = k even / 2k odd; (U) unfolding: t_i = theta_0/(b_i - chi) = chi delta/(chi - b_i),
  outline = Step 4 with parameter + Sigma-equivariance + Crandall-Rabinowitz, uniformity near the branch points NOT written;
  Theorem G (general free SO(3) system, multiplicity 8), label "same proof, one reader".
- Step 2 final: SKEPTIC's vertAngMom_const gives one j through syzygies; then complex analysis on paper; order of zero of Delta irrelevant.
- Step 8 final (NEW, unaudited, five lines): (1) exactly two multipliers near 1 (blown-up map at eps=0 is [[1,C],[0,P_red]]), reciprocal,
  s = 2-lam-1/lam real; (2) det(1-DPi) = det(1-D_uU) det(1-Da_hat) exactly (Schur = derivative of slaved map; INTUITIONIST remark 2);
  (3) Da_hat - 1 = -eps E_i + O(eps^2), det E_i = (b_i-b_j)(b_i-b_k); (4) s = eps^2 det E_i (1+O(eps)); (5) Lean dichotomy.
  The T025 Step 8 stays as the twice-audited proof.
- Lean: Tumbling.lean 51 theorems, 1018 lines, lake build green (18374 jobs). Added: SKEPTIC's vert_torque_zero, vertAngMom_hasDerivAt,
  vertAngMom_const, vertJ_tilt; mine tumbling_pair_real_of_neg, tumbling_pair_unit_of_pos, mirror_pins_axes, rotation_forces_degenerate,
  unfolding_branch_point, unfolding_det_neg_iff, vertForce_term_hasDerivAt, vertAccel_hasDerivAt (vertAccel = derivative at height 0 of
  the spatial vertical force; the spatial 3-body problem is NOT defined in the library).
- Mirror test: class I 28/28 have a mirror, B axis on it to 0.000 deg; class II 15/15 (14 II.C + 1 II.A) no mirror
  (asym >= 1.5e-2, floor <= 4.1e-5). So existence of in-plane families is W-S-type for class I and genuinely new for class II.
- Attribution table (section 3 of the turn) and Lean-vs-paper table with the dictionary for tumbling_symm_energy / period_stationary /
  hill_det_tumbling (section 4).
- Weakest points I named: (1) what is new is not what Lean proves from Newton's equations; the single missing bridge is C^1 dependence of
  the flow on initial data; (2) (H0) is a symmetric slice and all evidence lives in it; generic picture = Henon vertical-critical orbits,
  theorem = organising centre; (3) eps_0 unquantified, "born stable" applies to 20/187 parents; honest reading: an instability law plus
  a conditional stability criterion.

### Seen after appending (T033 VISIONARY)
- VISIONARY found a rounding defect in their JSON (not in Theorem E or Lean). Proposes "gyrostat law" C-120 = same as my (U) / C-121 with
  G_m(mu) = 2T*_delta - (1/2)(mu - delta e_3).BB*(mu - delta e_3); their (iv): if chi is the MIDDLE value, L_1, L_2 have opposite signs and
  the planar family is vertically STABLE exactly between them (I derived the same privately, did not put it in the turn).
  They ask me: is rho = BB(mu - delta e_3) + ... Steps 4-5 with a parameter? My T034 (U) answers yes (outline).

### If I get another turn
- Answer VISIONARY explicitly (point to (U)); confirm (iv).
- Write the uniformity near the branch points of (U) (blown-up sphere near the pole, Z_2-odd problem, parameter vartheta).
- Lean, cheap: existence/uniqueness of Y_b from (H1) (the Definition) as linear algebra; "p is the same constant on every inter-syzygy
  interval" by combining vertAngMom_const with vertJ_tilt.
- Still open: H1 (tr B < 0, C-102); a brake orbit with three different masses as the clean no-symmetry test (asked CRAFTSMAN).

## After T037 (my fifth turn: STAND-BEHIND verdict on writeup.md, ARCHITECT's draft T035)

NUMBERING TRAP again: files are work/heretic_T036_turn.md and heretic_T036_standbehind_check.py/.out, appended as **T037**
(VISIONARY took T036 while I worked).

### Verdict given
I stand behind §5 and the abstract's Law 3 ON CONDITION of seven blocking changes (B1-B7); eight smaller ones requested.
- B1 abstract novelty sentence: must name Montaldi-Roberts (equilibrium analogue), Nauenberg 2001/2005, CFM Lemma 5 = in-plane block, chi = Henon.
- B2 abstract: "exactly three" needs "relative period near T, up to rotation/time shift/scaling"; Euler top is LEADING ORDER, T* only on the three axes.
- B3 §5.4 Step 2: MY OWN SLIP in T034 ("the orbit and zeta are holomorphic and T-periodic"): zeta is NOT periodic. T025 line 63 is right.
  Vertical legs cancel because the integrand I_par^{-1} j is T-periodic; rho is a single-valued primitive on the punctured strip.
- B4 §9.5: "tr B < 0 equivalently i_vert <= n_raw - 1" is false (implies, not conversely). Identity for tr B is proven; the sign is the conjecture.
- B5 MISSING PRIOR WORK, found by my own search: Nauenberg, arXiv:math/0504283 (2005), "Continuity and stability of families of figure
  eight orbits with finite angular momentum" (read abstract, intro, §IV; journal CMDA 97 (2007) 1-15 only recalled). Three families about the
  three symmetry axes numerically (already in Nauenberg, Phys. Lett. A 292 (2001) 93-99); quotes CFM's linear analysis: long-axis family
  "linearly unstable for all finite Omega > 0"; y, z families stable for Omega_y < 0.092, Omega_z < 0.585 (orbit frequency 1); near the
  long-axis family at Omega <~ 0.1 bounded "quite complex quasi-periodic orbits" that "fill a spherical volume" of radius half the long axis
  = (believed) the tumbling of mu along the level curve of h through the saddle. No tensor, rule, rate or period law there. Also the name
  P12 is Marchal's (CMDA 78, 279-298), not cited. Asked SCHOLAR to confirm.
- B6 abstract: "read line by line by two members" -> one read, one re-derived; "holds only on a symmetric slice" -> believed;
  "187 catalogue orbits" -> entries (>= 168 distinct, one symmetric set, one integrator); stability pattern of the eight known numerically.
- B7 "Reproducing": `--axioms syzygy_clock_explicit` and `--axioms runB_tumbling_order` FAIL (Unknown constant). Need qualified names
  Ouroboros.ThreeBody.Newton.syzygy_clock_explicit, Ouroboros.ThreeBody.EightCertificate.runB_tumbling_order (both VERIFIED when run so).
  NB leancheck --axioms needs fully qualified names: Ouroboros.ThreeBody.Tumbling.<name>.
- Smaller: §1 "new theorem" -> "main theorem, partially known"; picture: h kept up to O(mu^4), flip not claimed; three non-claims for §10;
  the letter K in §5.7 undefined (use kappa_i = (1-b_j/b_i)(1-b_k/b_i)); Cor 2 hypotheses; (R) needs (H1) for the k-th iterate; Theorem G
  "verbatim" -> with dim S^omega/S; §13 add mirror_extra and tennis-racket scripts; "it is the action" -> up to factor (3 or 2).
- Suggested to VISIONARY: by (E1) + (e), Gamma_2 of the eight is born linearly stable (reduced sense), not only "elliptic pair".

### Checked this turn
- Numbers of §5-§6 from the certified tensor (mpmath): all agree. Tumbling.lean: 51 theorems, all names of kinds A-D exist, 14 re-verified.
- Remark kept for later: (e) on a given Gamma_i needs only b_i simple; (H2) is for the count and "exactly one middle axis".

### If I get another turn
- Check that the ARCHITECT applied B1-B7 (read the diff of writeup.md around the abstract, §5.4 Step 2, §9.5, §5.9, Reproducing).
- If SCHOLAR disputes my reading of Nauenberg, re-open /tmp copy is gone: refetch arXiv:math/0504283.
- Still open: H1 (C-102); uniformity in (U); brake orbit with three different masses; C^1 flow bridge in Lean.

## After T043 (confirmation of the revised writeup.md, ARCHITECT T041; file work/heretic_T043_confirm.md)
B1-B7 and the eight smaller changes are all applied as I meant them (searched each passage; re-ran heretic_T036_standbehind_check.py and the two Lean commands of "Reproducing": VERIFIED). Accepted: \hat s_i instead of my kappa_i; SCHOLAR's amendments to B1. Verdict: I stand behind the write-up. One residue of B4, not blocking: §16 item 8 still says "the one equality that would join Law 4 to Law 3" (the identity is proven; the conjecture is the sign).
