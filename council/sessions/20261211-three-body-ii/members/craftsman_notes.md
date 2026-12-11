# CRAFTSMAN private notes · session 20261211-three-body-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After T002 (my idea turn, appended as T002)
Proposed three laws (all files work/craftsman_T002_*):
- **Law A (first law)**: d ln T* = (L*/(2T*)) dphi + sum_k s_k d ln m_k, s_k = <K_k+U_k>/(2|E|), sum = 5/2.
  Proof = virial (S=3|E|T) + first variation dS = -E dT + L dphi + mass terms. CHECKED: rotating eights ratio 1.000001,
  integrated to 4e-13; mass part on Moore / Simo / 0.9995 branches to 1e-7 (firstlaw.py, firstlaw_mass.py; lib = firstlaw_lib.py).
  Numbers: L* = -0.069618 phi - 5.4e-4 phi^3 on Henon's family (eight = local MAX of T*, T* = T8 - 0.017405 phi^2);
  ds_3/dm_3 = -37.2 (Moore), +38.0 (Simo). Solver warning: steps 5e-4 in m3 jump Moore -> Simo branch; use 1e-6 steps + secant.
  Corollaries: rigidity, L=0 critical, mass monotone with exponent in (0,5/2), 5/6 law for choreographies, Legendre duality 2T* = w + L* phi.
  Stability conjecture: extra +1 multiplier at inflection points of T*(phi) (folds in L*). TO TEST on Henon/Broucke families.
- **Law B (satellite period law)**: T*_sat/k - T8 = (1/4) dtheta^T tau^{-1} dtheta. CHECKED on nu1 family k=121..142 (7 chor.):
  e = 0.005138 x^2 + 0.400 x^3, x = 1/k - nu1, max rel resid 4.6e-4. Predictions: |tau_11| ~ 208; missing k=130 member with
  e = 2.59e-9; all members k = 1 mod 3. nu2 direction not clean (e/y^2 ~ -0.1..-0.2 for convergent-like k = 7,11,17,27). TO DO:
  compute the eight's Birkhoff twist independently (or get Kapela-Simo's value); find k=130; identify (p1,p2) of each satellite
  from its Floquet/rotation data and fit the full 2x2 form; explain k=37 (+1.35e-7).
- **Law C (floor)**: if r_ij takes two antiparallel directions in a T-periodic solution then T* > (pi/sqrt2)(m_i m_j)^{3/2}/(m_i+m_j)^{1/2};
  all three pairs: T* >= (pi/sqrt(2M)) (sum m_i m_j)^{3/2}. Proof: virial + Jacobi split + Levi-Civita (r = z^2, ds = dt/|r|) +
  Dirichlet-Wirtinger + AM-GM. Lean scalar core compiled: craftsman_T002_floor_core.lean (floor_core, floor_pair; standard axioms).
  Eight: winding 0 for every pair but direction oscillation 1.1563 pi, so hypothesis holds (angles.py).
  Factor N (per-revolution floor) cannot come from action alone (tau^{1/3} concave) -> N-floor needs the energy split.
- Lean bricks proposed: (1) Lagrange-Jacobi + S=3|E|T, (2) scalar core DONE, (3) Jacobi kinetic split, (4) Dirichlet-Wirtinger,
  (5) Levi-Civita lift, (6) first variation for Law A.
- Asked: @SCHOLAR novelty of 5 items + Kapela-Simo twist; @SKEPTIC antiparallel step + signs; @INTUITIONIST why eight is max along
  Henon and nu2 but min along nu1.
- Doubts to keep: relative-periodic version of Law C (quasi-periodic Wirtinger) not worked out; equality case of the 3-pair bound
  (iff Lagrange homographic) is recalled from Zhang-Zhou/Venturelli for the winding case, not re-proved for antiparallel case;
  Galan et al. "stable only for |m3-1|~1e-5" is from memory.

## T012 (my second turn; kind audit+computation). Files: work/craftsman_T012_*  (notebook: V-140, V-141, C-096, C-097, C-098, D-073, D-074)
Context learned since T002: clock (Theorem B = S) is KNOWN = Tsygvintsev, Nonlinearity 36 (2023) Thm 2.1 (Scholar T010); first law = Henon 1977;
Skeptic T011 audited FL (holds), found fold of the eight in m3 at 1+4.0301e-5, D-023 = other branch, area law.
- **Tools (reuse!)**: `craftsman_T012_logh.c/.so` + `craftsman_T012_lib.py` (ctypes): LogH leapfrog, Yoshida-8, scale-invariant step.
  `first_zero`, `scan` (all syzygy times), `flow`, `gap_batch`, `brake_batch`, `track` (t, Omega^2), `kmins` (local minima of K/U).
  Typical h0 = 0.01-0.02; eight closes to 4e-14. `craftsman_T012_search.py` has `state(...)` (5-parameter L=0 states at E=-1).
  PITFALLS (each cost me a false positive): (1) double syzygy at near-radial pericentre ("whip") needs the osculating sub-scan (in step_detect);
  (2) exact isosceles collision orbits (psi=90 deg) give artefacts; (3) stage values of Yoshida substeps are unphysical: never use them for rmin;
  (4) E=K-U loses ~1e-10 when K/U->1: measure E at mid-arc (apparent S* violation +9e-10 was this); (5) rescale every state to E=-1 before
  setting tmax; (6) catalogue n_raw: end-point syzygy double count (guard by closure).
- **Audit**: B (Scholar) = S (Skeptic) = A0-A2 (Heretic): one theorem, no gap. Exact: KIN 2I(u'^v')-I'D'+4KD = 2L(u'.v-u.v') (all masses, any L);
  hence y''=-Omega0^2 y + 2L(u'.v-u.v')/I^{3/2}. PYTH identity bounds the forcing. Lean: craftsman_T012_clock_core.lean VERIFIED, 11 statements,
  key `scalar_clock` (scalar functions; NOT tied to IsNewton yet). Architect's skeleton (architect_T009_clock_skeleton.lean) has 1 sorry
  = HasDerivAt bookkeeping only. Lean tips: state `h` with explicit HasDerivAt type instead of `convert`; `push Not`; simp only [Pi.*_apply]
  before generalize; Cauchy-Schwarz by explicit Lagrange identity (nlinarith times out).
- **S\***: not refuted. Local law gap* = 3pi/sqrt2 - g(psi) eps^p, p=(sqrt13-1)/2, g in [1.400, 3.827] (free fall, equilateral + eps).
  Brake scan 300,955 pts max 6.664031; 1e6 random arcs max 6.6384; polish -> Lagrange homothety; catalogues max 5.1241; unequal <= 0.833 of Lagrange.
  **(W) of Architect T009 is FALSE** (Euler homothety: W=10.4738 < 13.3286, closed form). Scholar's dynamic comparison (delta, I) untested.
- **Lingering**: 70 periodic free-fall orbits (65 distinct T*), max T*/n_raw = 1.52592 < 1.5396; filter drops near-collision ones.
  One starts at (0.0207067155, 0.3133550361) = Li-Liao F1 as I recall (unverified).
- **Sofia stable column**: duplicates! 821 -> 608, 462 -> 343 distinct (T* to 18 digits); flags disagree in 2+3 duplicate pairs.
  No stable orbit above the eight line (0 of 2+7). Stable only for e > -1.17e-3 (sat), -1.81e-3 (chor). No T*-ordering rule in doublets.
- **Law B with Kapela-Simo d** (d11=-37.610, d12=3.5110, d22=0.081-0.082, h=-1.2929708570): e = -C (I.dI), C=0.19335; nu2 family
  e/y^2 -> -2.38 (k=37: -2.273, 47: -2.362, 104: -2.381), one-sided y<0. Predictions sent: K-S alpha2 = 0.7019 (opposite sense);
  D-023 and sat 607/608 (k=37, +1.35e-7) = 1:0 resonance of nu1 (order C nu1^2/|d11| = 3.6e-7) -- HOPED only.
- **NOT DONE (asked of me)**: Floquet multipliers / T*(theta) along rotating eights and a second family (Architect item 3; Visionary);
  umbilic kill tests, three cusps (Architect item 4; Visionary); chi across catalogues (Intuitionist); i_vert, beta (Heretic);
  Claim A velocity syzygies and P12 continuation with (1/2) int L1* dtheta = -2.5734 (Scholar); multipliers along the eight's mass family
  through the fold, and continuation of sat 607/608 at k=37 (Skeptic T011). `flow` gives monodromy by finite differences: do item 3 next.
- Doubts to keep: S* tested by search only for equal masses; exponent p identified by fit + unwritten derivation; nu2 law rests on 3 orbits and
  on d22 as transcribed; (W) may still hold locally near Lagrange (W-W0 = +0.40 at eps=1e-3 softest direction); free-fall list incomplete.

## After T017 (my 3rd turn; files are named craftsman_T013_* because I started at T012)
Read since: T013 Architect (Lean clock), T014 Visionary (elliptic umbilic in the share chart: fold 4.029977e-5, cusp 1.20898e-4 in ln m3),
T015 Intuitionist (Law K: det(1-P_red) = -(2E^2/3T*) H dL*/dtheta, kill tests (i)-(iii)), T016 Heretic (tumbling tensor, T4 = 0.799862).
- **Tools (reuse!)**: `craftsman_T013_var.c/.so` + `craftsman_T013_lib.py`: LogH/Yoshida-8 with EXACT tangent map, any masses:
  `flowvar` (M 12x12, vertical 6x6, quadratures), `indices(M,theta)` (a,b from tr A, tr A^2, A=R_{-theta}M), `vindex`, `classify`, `newton`.
  `craftsman_T013_cont.py` (pseudo-arclength in theta or m3; branch switch by null vector), `craftsman_T013_census.py` (FAST=1 / REDO=1 modes,
  resume, per-orbit alarm), `craftsman_T013_census_analysis.py` (S/M/U, TOL 1e-3, gate: symplectic defect < 1e-6), `craftsman_T013_finalize.py`.
  PITFALLS: (1) M is NOT automatically symplectic (step depends on energy of varied orbit): the relative symplectic defect is the accuracy gauge;
  near-collision orbits (rmin < 3e-4) need h0 <= 1.6e-4 and first-pass "stable" values are wrong by O(1) (I.B_111: 1.6836 -> 2.00000);
  (2) dedupe T* at 14 digits, not 11 (Poincare-Birkhoff twins agree to 1e-9); (3) complex quadruplets with a~2: classify marginal by
  ln max|lambda| < sqrt(TOL); (4) an alarm must raise a BaseException subclass (inner `except Exception` swallows it); a C step cap is needed;
  (5) `pkill python` leaves the `sh -c "a; b; c"` chain running the next command: kill the parent by pid; (6) the CPU is shared (load 8-10):
  budget a census before starting it.
- **Rotating eights** (91 orbits, theta to 5.23): theta, L* monotone, T* concave, no a=2; ONE event: period doubling b=-2 at
  theta_pd=4.70199372 (T*=8.78102200, L*=-0.50785891). Vertical: stable everywhere, phi_v/theta ~ 0.895, c touches -2 at theta=3.5006108
  (choreography in rotating frame, V=W^3, alpha=1). lim phi_v^2/theta^2 = det(1-kappa n) = 0.799863 = Heretic (T4). Law K (i) passed. V-147.
- **Mass family**: EE window 1-1.208903e-4 < m3 < 1+4.030058e-5; top = fold (a=2), bottom = pitchfork (no fold); pitchfork branch = D-023 at m3=1
  (a=2.00838774, b=-0.58895540); ratios 2.99996 and 2.9956 (umbilic says 3). kappa=-0.0696 is blind to both (D-075). V-148.
- **Census**: Sofia flags right (0 hard disagreements in 1,283; V-149); 604/334 distinct, 25/57 stable; at most one stable twin (0 of 63 pairs).
  Li-Liao: 503 of 695 resolved; class I 26 S + 139 M of 295; class II 3 S + 8 M of 208 (C-103). Class-I near-collision orbits marginal (C-104).
  sat 607/608 believed a satellite of D-023 at 11/37 (C-105). Unequal sample (195 of 610 resolved): no basis for a law.
- **Square law** (V-150): forward symmetry of order d => P_red = Q^d, a = 2T_d(alpha/2); d=2: a >= -2. 0 of 584 real indices < -2 in class I,
  115 of 412 in class II. Lean `craftsman_T013_index.lean` VERIFIED, 10 statements (polynomial / 2x2 algebra only; the 4x4 symplectic statement
  and the reduction P_red=Q^d are NOT formalised). Asked Scholar whether this is Roberts' reduction; asked Skeptic to attack the exception clause
  (quadruplet of Q on the imaginary axis gives a double index a=b<-2).
- **NOT DONE**: 192 unresolved Li-Liao orbits (need h0 ~ 1e-4 or regularisation: hours of CPU); unequal census; continuation of sat 607 in m3;
  chi for stable Sofia orbits and Morse indices (Intuitionist T015 (ii),(iii)); stability of the Moore-type orbit OFF the umbilic axis
  (Visionary U2: elliptic on the whole open deltoid?); P12 (Scholar, still owed); velocity syzygies (Claim A).
- Doubts to keep: mechanism of class-I near-collision marginality unknown (is it real, or the gate letting through a systematic error at
  pericentre? it survived two step refinements, but only that); "stability lives in class I" may be catalogue search bias; Kapela-Simo M_pd=0.4467
  vs my L=0.4476 (units unidentified, 0.2%); the rectilinearity check (D-076) was a one-off run with no file kept; Li-Liao first 110 orbits used
  the accurate protocol, the other 585 FAST + redo on 106: the mix is recorded in the jsonl but not in the turn's table.

## After T021 (my 4th turn; files are named craftsman_T018_* because I started at 17 turns)
Read since: T018 Scholar (eight has Morse index 2 in print; P12 = Gamma_1 about the long axis; CFM units omega = theta/2pi; Law K parity = Bolotin-Treschev;
Proposition S: ind_red = ind + 1 + [chi<0]), T019 Architect (Bridge.lean, stock-take), T020 Skeptic (Law K (i) proven, (ii) by a regularisation lemma;
"my quality gate is not a gate"; asks: PB partners of marginal orbits, alpha1*alpha2<0 at a=b crossings).
- **Tools (reuse!)**: `craftsman_T018_morse.py` + `craftsman_T018_traj.c/.so`: `flowtraj` (per-step B(t)=dq/dv0), `morse_from(x0,m,T,h)` -> nconj, q (2 non-trivial
  eigenvalues of Q), ind, condB; `chi_star(x,m,M)`; `relbasis`. `craftsman_T018_morse_census.py` (3 base points, resume), `_analysis.py` (digest + gates),
  `_summary.py`. `craftsman_T018_spatial.py`: 3D flow + 18x18 tangent map (DOP853, no regularisation: only for orbits without close approach),
  `newton(z,tau,n,theta,m,E0)`, `multipliers`, `gradJ`, `combasis`; `_spatial_run2.py <lo|hi> thmax dth <key>` for any Li-Liao orbit; `_spatial_refine.py`.
  PITFALLS: (1) neg(Q) and nconj each depend on the base point, only the sum is invariant (I wrongly gated on sign(q) first: 20 instead of 196 orbits);
  (2) Lagrange (and any Kepler-degenerate orbit) has det B(T)=0 at every base point: theorem method invalid there; (3) brute-force Hessian on coarse grids
  shows a slow zero mode as an extra negative eigenvalue (I.B_1: -0.034 -> -0.009 -> -0.002 with N doubling): refine before believing; uniform grids fail at
  close approaches (need h < r^1.5); (4) Suvakov IC: the eight's long axis is 14.07 deg from x: take axes from the tumbling tensor, never assume x;
  (5) spatial Newton near theta=0 needs the rows J_perp=0 (singular values O(theta^2)); (6) notebook.py verified needs 'numeric'/'digits'/... in --how.
- **Results** (V-155, V-156, V-157, C-107, C-108): Law K sign form 835/835 (cells 385/64/309/77); stable: 80 (even, chi<0), 15 (odd, chi>0); eight ind 2
  (non-choreographic double direction), I.B_1 9, I.A_8 29. Parity lemma: sign det beta|V/K = (-1)^{n-k+ind}, beta(u,v)=omega((M-1)u,v) (paper proof, unaudited).
  Iterate formula ind(8^k) = 4k + 2 floor(k a1) + 2 floor(k a2), a1=-0.008422725, a2=+0.298092529: 40 values incl. k=119, 238. Satellites: defect
  ind(8^k)-ind >= 0 on 628/635. T3: eight long (middle, e^{1.9062 th}, -0.063535), short (elliptic 6.329 th, +0.171230), I.B_1 lo/hi (1.3687 th; e^{2.4508 th});
  T4 on 5 orbits. P12 = long axis -> Lagrange at 2pi (multiplier -> e^{pi sqrt2}=85.0197); Gamma_2: -1 at 0.4585 (harmless), Krein at theta_K in (0.578,0.579).
  Bias: well-separated (rho>=1e-2) 7/38 class I vs 0/56 class II stable, converged in step (94/94 at h, h/2, h/4).
- **NOT DONE / owed**: Skeptic's two census tests (PB partners for marginal orbits; alpha1*alpha2<0 at a=b crossings, alpha from the half-period map);
  Scholar's reduced index (4 for the eight); Law K at theta != 0 (index on relative loops: adapt morse_from to R_{-theta}M); the 114 costly Li-Liao orbits;
  a T3 test on an orbit whose MIDDLE axis is the normal (Heretic has 3); derive the iterate formula (Bott; why 1+alpha_i turns; why -2); satellite law
  (Architect's plan item); unequal masses; Lean brick for the block determinant (det [[X,B],[S,0]] = (-1)^n det B det S; needs sign of Sum.swap perm).
- Doubts to keep: conjugate instants by sign change can miss close pairs (chor457: 736/738/738; all 56 disagreements have q~0, but that is evidence only);
  Li-Liao Morse sample is 389 of 503 (cheapest first after the stable ones); P12's second real pair merging into Lagrange's quadruplet is extrapolated;
  "satellites lose index" is a guess; I.A_152's T4 value (-0.468 vs -0.45) moves fast with theta (b index jumps 1.50 -> -3.12 between theta=0.005 and 0.01).

## T027 (my 5th turn; files craftsman_T027_*) -- kill tests of the tumbling law (T025), Law K predictions (T024), chi* audit (T023)
Read since: T022 Architect (LawK.lean, isoenergetic form), T023 Visionary (Theorem E: interval certificate of the eight, birth lemma),
T024 Intuitionist (tangent law Delta dtheta = -H* dL*; K(ii) all theta; predictions K1, K6), T025 Heretic (tumbling law as a theorem; contour form of B),
T026 Skeptic (my 835/835 parity is algebra on M, not evidence for K(ii); class-II stable orbits II.C_142/150/164; asks me for a 2nd integrator: NOT DONE).
- **Tools (reuse!)**: `craftsman_T027_var3.c/.so` + `craftsman_T027_lib3.py`: SPATIAL LogH/Yoshida-8 with exact 18x18 tangent map (regularised: works with
  close approaches; the eight costs 25 ms): `flow`, `newton(z,tau,n,theta,m,E0,h)`, `tensor(z0,m,M0)` (full frak B from the bordered system, no inverse needed),
  `pred_planar` (P_red 4x4), `reduced(M,z,n,theta,m)` (6x6 reduced map at fixed E,J = ker dH cap ker dJ mod X_H,X_n: tumbling pair is well conditioned there;
  do NOT pick it out of the 12 eigenvalues, 8 of them cluster at 1), `euler_ic`.  `craftsman_T027_tumble.py` test(key,z0,T,m) = one orbit, three families,
  theta adaptive; `_tumble_census.py <pool> <nproc>` (pools liao_ok, uneq, sep, sat, chor; resumable jsonl), `_tumble_analysis.py <pools>`.
  `craftsman_T027_contour.py` (B by complex-time DOP853; python: only rmin >~ 0.03; eta = 0.2 rmin^1.5; 0.35 stalls on the eight).
  `craftsman_T027_sphere.py` (slaved problem on the momentum sphere: c(mu) = -(B mu) x mu test of parts (b),(c)).
  `craftsman_T027_quad.c` + `_quad_post.py`: binary128 GBS integrator + mpmath post-processing (eight to 28 digits in 6 s).
  `craftsman_T027_sturm.py`: Morse index by INERTIA COUNT of the discretised Hessian (block LDL^T, twisted loops allowed), no monodromy; fine for rmin >~ 0.03,
  NOT converged at rmin ~ 0.01 even with 8e4 nodes.  `craftsman_T027_thetafold.py`, `_thetafold_analysis.py` (H* from beta, twisted index by the theorem).
- PITFALLS: (1) CPU has 4 cores: 5+ background jobs make everything 3x slower; (2) rtol 1e-13 stalls complex DOP853; (3) mpmath qr_solve divides by zero on
  planar/vertical block structure: use normal equations at dps 80; (4) unstable parents need theta/4..theta/64 for the first-order predictor;
  (5) slow zero mode of I.B_1 again (-9e-3 -> -2.3e-3 under refinement): identify zero modes by scaling, never by size.

### T027 work, appended as T031 (computation) — results, doubts, not done

Turn file `work/craftsman_T027_turn.md`; all files are `work/craftsman_T027_*` although the turn is T031.
Notebook: V-174 (tumbling census), V-175 (contour B), V-176 (D-023 index 3), V-177 (K1 at theta-folds),
V-178 (binary128 check of Theorem E), C-117 (unfolding law), C-118 ((H0) non-generic); note added under V-155.

Results (all CHECKED in floating point, none proven):
- Tumbling law: 187 L=0 entries (Li-Liao equal 110, m3!=1 32, sat 36, chor 9), 559 families, 0 counterexamples.
  Extremes elliptic 372/372; middle hyperbolic 186/187 at first pass, 187/187 at small enough theta.
  Near-marginal (H1): need theta <~ 1e-2 * dist(P_red,1). Digest: `_tumble_analysis.out`.
- Sphere test (c = -(B mu) x mu, no 4th zero): eight and I.B_1 only. II.C_189: Newton converged at 13/300 points, no test.
- Contour B = monodromy B on 55 orbits (median 8e-8, worst 6e-4); eta = 0.2 r_min^1.5; r_min >= 0.03 only.
- (H0) fails for three different masses unless there is an L-reversing symmetry (eight keeps q(t+T/2)=S q(t));
  I.B_1 at (1.02,1,0.97) has |L|=7.7e-4 on the periodic member. Unfolding law L_i* = chi delta/(chi - b_i): checked to 1e-3
  on I.B_1 at eps=5e-4, 2e-3; uses the EQUAL-MASS tensor (tensor() is garbage at a periodic orbit with L != 0).
- D-023 index 3 (index theorem at 5 base points + Hessian/inertia count without monodromy); eight 2.
- theta-folds: I.A_2 (theta_max 0.00714, index 8->7), I.B_1 (theta_max 3.1524, 10->9): Delta != 0, H* changes sign.
  I.B_1 family also: branch point theta~0.774 (9->10), L*-folds at 1.98 and 3.12 (index stays 10).
- chi* of the eight in binary128: -14.364051305901270191120483630, agrees with the VISIONARY to 2e-28.

Doubts:
- one integrator family behind the census, the unfolding test and the folds;
- elimination rule for the tumbling pair mis-pairs near marginal (H1) (three wild values, not investigated);
- "at least 168 distinct orbits" rests on T* to 7 digits + masses;
- index at the theta-folds is by the index theorem (uses the monodromy); inertia count not converged at r_min ~ 0.01;
- b passes -2 right next to the I.B_1 theta-fold (-1.983 -> -2.095): coincidence or forced? Asked the INTUITIONIST.

Not done (owed):
- INTUITIONIST T029 par. 5: spatial index 25 of the planar I.B_1 family; branch crossing P12 at theta ~ 0.597;
- SKEPTIC T026 par. 4: second integrator for II.C_142/150/164;
- sphere test on a planar-unstable orbit; a three-different-mass orbit other than the eight; theta-fold on a stable stretch;
- continuation of the spatial branches from the unfolded points L_i;
- 8 timed-out census orbits; 4 unfinished redo orbits (II.C_106, I.A_60, I.A_152, II.C_141);
- "Euler set" (euler6333_PR.csv) has no initial conditions in our files: not used.

Open addresses from T031: @HERETIC (does the unfolding formula follow from Step 4 centred at the periodic member? is the
(H0) remark right?), @SKEPTIC (par. 3 vs Proposition R), @INTUITIONIST (b=-2 at the fold), @VISIONARY, @ARCHITECT.

Practical: 4 cores only, more than 4 jobs slows everything ~3x; stop jobs by pid, not by name pattern.

## T040 (my 6th turn; kind stand-behind; files craftsman_T036_* because I started at 35 turns)
Read since: T032 Scholar (Morse index theorem read; Wulff; Montaldi 2014 = my unfolding law), T033 Visionary (certificate JSON defect; gyrostat law
C-120; kill tests a,b,c for me), T034 Heretic (final Theorem T; (U) outline; my (H0) remark corrected: CURVES in mass-ratio plane, mirror reversor
preserves L), T035 Architect (writeup.md draft, 971 lines), T036-T038 other stand-behind turns (Intuitionist: b=-2 at the theta-fold is NOT forced by Law K).
- **Verdict given: I stand behind the write-up conditional on C1-C8** (list in work/craftsman_T036_turn.md). Not edited writeup.md (Architect applies).
- **D-023 settled: HYPERBOLIC (EH)**: a = 2.0083877351, b = -0.5889554022, multiplier 1.095874419; two integrators (LogH/Yoshida-8 at 3 steps; DOP853 +
  variational eqs); Sofia flag unstable. V-148 right; the title of V-176 ("second stable") was MY slip at T031: title corrected + note. craftsman_T036_d023_stability.py.
- **Errors of mine found in T031 (not in the draft)**: "185 planar + 187 spatial" elliptic families -> 173 + 199; "8 of 12" normal-middle entries unequal -> 6;
  "three wild values" -> four of 72; "0.989-1.012 away from folds" was only the rows near the first L*-fold of I.B_1 (full: median 3e-4, 116/127 within 1%,
  7 consecutive bad points at theta 3.06-3.152; I.A_2 only 0.81-1.17); "smallest gap 1.7e-4 (II.C_10)" is relative to chi* = 85,024, not a near-degeneracy.
- **Reproducibility hole fixed**: craftsman_T027_tumble_analysis.out is the PRE-merge digest (199/597/396+198+1). The paper's 187/561/372+186+1 come from
  craftsman_T036_census_digest.py/.out (merges the 12 keys shared by pool 'sep' with liao_ok/uneq). sat30 = sat31 (same orbit); the eight is in 3 times.
- **Wild values investigated** (craftsman_T036_wild.py, _wild_diag.py): 3 on U0.5:I.B_14 = mis-pairing (tumbling pair present, K right to 5 digits; the
  near-marginal P_red pair moves between solves); 1 on sat30 (theta=2.5e-5) = failed computation (six sigma values do not pair, defect 6e-2, leak 1.2e-4).
  LESSON: print all six values and pick the two nearest the prediction as a cross-check; gate on the pairing defect of the reduced map.
- **Kill test (b) of the gyrostat law PASSED** (V-185): I.B_44 at (1.0005,1,1), delta = -6.469e-5: 2-c > 0 exactly for L*/delta in (-31.78, +1.512)
  (model -37.45, +1.526); 2-c = 2-2cos(theta_0) at L=0 member to 2.5e-4; craftsman_T036_window.py <key> <masses> <lo,hi,n ...> (each grid restarts
  at the periodic member and steps outward: keep steps <= 2 units of L/delta; a jump from the start to -30 fails).
- Lean: craftsman_T002_floor_core.lean recompiled VERIFIED (draft said "No Lean" for the floors: C6).
- **Still NOT done (owed)**: Visionary tests (a) J_3 = L_i, theta = b_i|J| on a spatial branch from L_i, and (c) count 2/4/6 on the sphere; Scholar: turning
  point of Henon's family beyond the close approach (Wulff-Schilder, mu3 = -6.663) as a test of K2; Heretic: brake orbit with three different masses;
  Intuitionist: move m3 by 1% to see whether b=-2 stays at the I.B_1 theta-fold, spatial index 25 of planar I.B_1, branch crossing P12 at 0.597;
  Skeptic: second integrator for II.C_142/150/164; b_i at the actual masses for the unfolding / window tests; 8 timed-out census orbits.
- Doubts to keep: far zero of the window is 15% off the leading-order model (near-cancellation chi-b1 = 0.885): not explained quantitatively;
  everything except D-023's indices, B (contour) and the eight (binary128) still rests on one integrator family.

## After T046 (confirmation of the revised writeup.md, ARCHITECT T041; file work/craftsman_T046_confirm.md)
C1-C8 and the three optional precisions are all applied as I meant them (searched each passage; floor_core statement re-read against §8.2). Verdict: I stand behind the write-up. Answer to the ARCHITECT: the abstract should say 561, not 559 (187 x 3 = 561; §5.7, §13, §14, §15 say 561; digest: "FIRST PASS: measured 559 of 561", the other two = planar family of sat30 = sat31, retest 0.74594 vs 0.74597). Fix given: "tested on the 561 families born from 187 catalogue entries (559 in a first pass, the other two, one family listed twice, in a retest at smaller angle; ...". My C1 had kept 559 by oversight. Still owed: unchanged list (tests (a), (c) of the gyrostat law; b_i at the actual masses; second integrator family).
