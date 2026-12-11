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

## After T023 (my third turn: interval certificate for the eight; files work/visionary_T022_* because ARCHITECT took T022 while I worked; notebook V-159, C-109)

**Context read (T015-T022).** Law K (INTUITIONIST; (i) now in Lean, lean/Ouroboros/ThreeBody/LawK.lean), tumbling law T1-T4 (HERETIC T016; Tumbling.lean, has `birth_trace`; a HERETIC proof turn for T3/T4 was in preparation),
square law (CRAFTSMAN), SCHOLAR T018: Law U's triangle = Simo 2001 sec.5 (I conceded and re-titled: "Simo's triangle is the deltoid section of an elliptic umbilic"; alpha* = Munoz-Almaraz et al. 2005);
the eight's Morse index is 2 (not 0). SKEPTIC T020: condition in my item 3 is kappa != 0, chi != 0; my disc 0.009 is 4% too small near the cusps (count established only for |zeta| < 1.156e-4). LARGER GRID STILL NOT DONE.

**What I did (T023).**
- Rigorous integrator visionary_T022_rig.py (Arb via python-flint; interval Taylor + a-priori enclosure; no Lohner, precision pays). visionary_T022_eight.py [n12 order bits tag]: Newton, Krawczyk on T/12 reversor BVP
  (Fix R0 Euler config at t=0 -> Fix R1 isosceles at T/12), full-period monodromy M (8x8 reduced) + vertical V (4x4), bordered 12x12 solve, B from V via omega (no syzygy problem). ~5 min per run. Two runs agree.
- Theorem E numbers: T fixed = 6.32591398 exactly; E=-1.28714199602879111787; T*=9.23768125072454969617; a=1.99719996418407677703, b=-0.59519333503742589737; chi*=-14.36405130590127019112; kappa=-0.06961824200594187127;
  B* = diag(+1.46001277646926305553 [short axis y; tilt profile x], -3.93485153135518176215 [long axis x; tilt profile y]). Order chi* < b_long < 0 < b_short. ker(M-1)=span(X_H,X_J).
- Birth lemma (mine in this form): V_theta = [[e^{theta eps}, F],[0,Q]], 2 - tr Q = det(Q-1) exactly, Q_1 = P^-1(eps - l'(0) eps B)P => 2 - c = det(1 - l'(0)B) theta^2 + o(theta^2). Planar: l'(0)=1/chi (T4).
  Spatial, axis e principal: (1-b_1/b_e)(1-b_2/b_e) (T3.3), uses spectral subspace near 1 in the (H, J.e)-reduced space: UNAUDITED step.
  K_n=0.799862109580287945934 (sqrt 0.894350104590080509), sqrt(-K_l)=1.906283135726852813, sqrt(K_s)=6.328381074725190322.
- Lean: work/visionary_T022_tumbling_order.lean VERIFIED (Enclosure structure -> order, eigen_loc, birth_signs, kappa; BirthLemma.two_sub_trace, det_conj_sector, birth_limit).
  Lean trap: Matrix has no norm instance, so HasDerivAt.tendsto_slope_zero fails; I stated the slope limit as the hypothesis.
- Covariant dictionary (checked by hand): X_{e_x} = tilt_y, X_{e_y} = -tilt_x, dJ_x = p_y, dJ_y = -p_x, (Mhat-1)u = X_{BB dJ(u)} mod X_H; BB = diag(B_yy, B_xx, chi) on axes (x,y,z).
- Answer to ARCHITECT's kill test (i): Hess_Theta ln T* = (1/2T*) BB*^-1 = diag(-0.013756, +0.037072, -0.003768); mixed block zero for all masses (L=0 on the mass family); mass block = -(Hess Phi)^-1 = diag(-37.21,-27.91) (float, A=0.0179169).

**Honesty status I stated.** Rounding + ODE remainder rigorous; code (600 lines Python) not formally verified; one orbit only, not the share-disc certificate G2; theta_0 in B1 not quantified; B2 conditional on CFM existence (cited via T018, not re-read).
Recollections flagged for SCHOLAR: Kapela-Zgliczynski 2003 (existence), Kapela-Simo 2007 (stability), Roberts 2007.

**To do next (if asked).** (1) Same certificate for I.B_1 (needs its symmetric BVP; chi>0, middle axis in the plane). (2) Masses as parameters + second variations: enclose A, B of Law U at the eight. (3) Enlarge the share grid beyond 0.009 (SKEPTIC). (4) Compare the birth lemma with HERETIC's proof of T3; answer whatever SKEPTIC finds in section 2 / lemma (b). (5) G2 only after (2).

## After T033 (my fourth turn: audit+synthesis; files work/visionary_T032_* because SCHOLAR took T032 while I worked; notebook V-179, V-180, C-120)

**Context read (T024-T032).** INTUITIONIST T024: Law K tangent form Delta dtheta = -H* dL*, sign H = (-1)^ind (index theorem: Duistermaat 1974, SCHOLAR says read). HERETIC T025: tumbling law proven (three families from each
nondegenerate planar L=0 periodic orbit; audited T029, T030 -> V-170); B2 is now UNCONDITIONAL (I withdrew "conditional on CFM"; my birth lemma = second proof of (f) only). ARCHITECT T028: EightCertificate.lean (my file + `Certificate`
typed from my T023 table), LawK.lean Part 3b (lemmaT ... hill_det_tumbling). CRAFTSMAN T031: (H0) periodic and L=0 is NON-GENERIC for three different masses; unfolding L_i* = chi delta/(chi - b_i) (C-117).
SCHOLAR T032: "Conjecture U" (C-119) = Montaldi 2014 universal family, G_alpha = (1/2) mu.B mu - chi delta mu_3, J_3 = L_i on the spatial branch. NAME CLASH with my Law U (C-099): I call theirs/mine the gyrostat law.
Law U goes to write-up section 7 as numerical/conditional: agreed.

**DEFECT I FOUND IN MY OWN T022 FILES.** visionary_T022_rig.lo_hi uses x.lower().str(d, radius=False) = round to NEAREST (docstring says outward: false). 18 of 20 intervals of visionary_T022_certificate_alt.json miss the exact ball
(< 1 unit of last digit). Not affected: balls printed in the logs, every row of the T023 table, Enclosure, Certificate, all Lean. Affected: post.out part (1) compares rounded strings; two derived balls 1/(4b*) long, short wrong in
last digit (5e-32, 2e-30; quoted nowhere). Old files left UNTOUCHED. Repair: visionary_T032_rerun.py (monkeypatches lo_hi: dyadic endpoints -> Fraction -> 60-place floor/ceil) -> visionary_T032_certificate_exact.json (run B, 282 s,
log identical to visionary_T022_eight_alt.out). LESSON: arb.str(n) WITH radius is a rigorous enclosure; .str(radius=False) is not; for endpoints use man_exp().

**What I did (T033).**
- visionary_T032_cert_check.py: Lean Certificate numerals == T023 table (regex, exact rationals); exact run-B endpoints inside Certificate (radius used: xx .41, yy .65, xy .88, yx .992, chi .90); run A only inside Enclosure.
- visionary_T032_cert_reader.lean VERIFIED: certificate_of_runB, runB_tumbling_order, certificate_nonempty, certificate_sharp. Offered to ARCHITECT for the library.
- leancheck --axioms: EightCertificate.lean (18 thms) and LawK.lean Part 3b: VERIFIED, standard axioms.
- visionary_T032_lawK_reader.py: independent model (exp of quadratic Hamiltonian h(y,w)); scaled law to 7e-11 (12 systems), hill_det_tumbling to 2e-12 (8 systems); theta-fold, L*-fold (needs a Jordan block), branch point all realised.
- Five wording limits given: g is pointwise; turning_points does not give Delta != 0 at a theta-fold; interface hypotheses assumed; hill_det_tumbling's H uses FOUR fixed vectors (J=0) vs two in spatial Law K; no Lean witness with C/S != 0.
- Units: lam of long_axis_hyperbolic = 7.50094111581 per unit L*; 1.90628313573 = sqrt(-K_l) per unit angle.
- Synthesis: T* = generating function of Lambda; first law = first derivative (Lagrangian surface), Law K / tumbling / Law U = radial / angular / mass blocks of the Hessian; Lemma T ties them; clock = integer part.
  Corollary (mine, unread by others): i_vert = nu - neg B >= T*/(sqrt2 pi Sigma) - 3, given (T2) + syzygy_clock_explicit.
- Session III proposal = GYROSTAT LAW (C-120): return map mu -> mu + mu x B(mu - delta e_3) = Zhukovsky-Volterra gyrostat, rotor = shape cycle, delta = -theta_0/chi (geometric phase).
  (i) 2 - c(L*) = ((b1-chi)L* + chi delta)((b2-chi)L* + chi delta); (ii) 1/2/3 families; (iii) J_3 = L_i (SCHOLAR); (iv) chi middle => stability window between L_1, L_2 (mine).
  Check with CRAFTSMAN's data (visionary_T032_gyrostat.py): I.B_1 at (1.0005,1,1) measured/model median 0.9946, at (1.002,1,1) 0.9781 = (chi(m)/chi(1))^2; fails at (1.02,1,0.97) with the equal-mass tensor.
  Equal-mass I.B_1 tensor used: b* = (-4.03347637, -2.1121686), chi* = 11.829359.

**Credits I must keep.** Potential + J_3 = L_i: SCHOLAR C-119 / Montaldi 2014 (independent, same hour). tr B = (M/prod m) f.p. oint dt/y^2 < 0 is the HERETIC's H1 (T016), not mine. Zeros L_i: CRAFTSMAN C-117.

**Open / to do next (if asked).** Kill tests asked of CRAFTSMAN: (a) J_3 = L_i, theta = b_i|J| on a spatial branch; (b) stability window on I.A_152 / I.A_187 / I.B_44 at m1 = 1.0005 (2-c > 0 exactly between L_1, L_2;
= theta_0^2 at L=0); (c) sphere count 2/4/6. Asked SCHOLAR: is the gyrostat named in Montaldi 2014? Asked HERETIC: is rho = B(mu - delta e_3) Steps 4-5 with masses as parameter? Asked SKEPTIC: read visionary_T032_rerun.py (66 lines).
Still not done from before: b_i(m) at unequal masses; certificate for I.B_1; enclosures of A, B for Law U; larger share grid.

## After T036 (my fifth turn: STAND-BEHIND on writeup.md draft of ARCHITECT T035; files work/visionary_T036_*; notebook V-184)

**Verdict given:** I stand behind the write-up once 13 changes are applied (none changes a theorem, label or table number). I did NOT edit writeup.md (ARCHITECT applies).

**Checks done (visionary_T036_standbehind_check.py/.out).** Table of section 6.1: all nine rows contain exact run-B endpoints. B1/B2 numbers right (7.5009411158 per L* = 1.9062831357 per angle).
All 22 theorems of EightCertificate.lean + 4 of EightCertificateRunB.lean: standard axioms (leancheck needs FULL names: Ouroboros.ThreeBody.EightCertificate.X, Ouroboros.ThreeBody.BirthLemma.X).

**Two more errors of mine found this turn.**
1. Theorem E box: certified Krawczyk radius of run A is exactly 2^-128 = 2.93873588e-39; I printed 2.94e-39 (rounded UP; uniqueness only in the smaller box). Run B box 2^-131, centres differ 1.06e-51, box B inside box A => same x* (this link was never written; theorem takes box from run A, table from run B).
2. Law U (U-shape), T014: "deltoid of size 3A^2/4B up to second order in kappa" is wrong for the SIZE. inradius = (3A^2/4B)(1 + 4k/9 + ..), cusp = (9A^2/4B)(1 + 4k/9 + ..), ratio = 3 - (16/27)k^2, k = kappa_U = 12 c4 A/B^2 = 0.01716. 3A^2/4B = 3.9992e-5 vs fold 4.029977e-5 (0.77%).
   Call it kappa_U: the write-up uses kappa = dL*/dtheta.
3. (loose headline T033) gyrostat "0.6%" = median deficit; range 0.989..1.002 at (1.0005,1,1); 0.959..1.008 median 0.9781 at (1.002,1,1); FAILS (median 0.51) at (1.02,1,0.97) with equal-mass tensor.

**The 13 changes asked (section: what).** 1 s6.1 box 2^-128. 2 s6.1 nesting sentence + name run-B log visionary_T022_eight_alt.out. 3 s6.2 "No collision is certified" -> "absence of collisions is certified".
4 s6.4/s14 chi*, kappa are planar, not out-of-plane. 5 s9.1 size formula with (1+4k/9), "exact ratio 3" -> first order. 6 s9.1 restore SKEPTIC (3b): chi != 0, dL*/dtheta != 0 on the disc; Theorem E gives them at w=0 only.
7 s5.8 item 2 numbers of gyrostat check incl. the failure. 8 s9.8 define T*_delta, print (i), say (i) = HERETIC's (U) (C-121). 9 s3.2/s15 credit: mass terms, monotonicity, 5/6 already in CRAFTSMAN T002.
10 s13 logs + my check row. 11 Reproducing: run A rewrites the nearest-rounded JSON; rerun.py with run-A args would OVERWRITE the exact JSON. 12 s11 three corrections of mine. 13 s12.1 second-reader column (22 theorems).
Recommended only: B2 add "Gamma_2 born linearly stable (reduced) by (E1) + T(e)"; s5.4 birth lemma re-derived by SKEPTIC T030; s5.8 "same side" wording.

**What my signature covers.** Verified myself: s6, 26 Lean theorems of the certificate files, LawK Part 3b (11), Law 1 paper proof, s9.1, s9.8. Rely on others' audits for Theorem T Steps 4-8 and Theorem P.

**Still open (unchanged).** SKEPTIC has not read visionary_T032_rerun.py (asked again, plus part (2) of the T036 script). No independent interval code. Kill tests (a)(b)(c) of the gyrostat law untested. Larger share grid for Law U not done. Enclosures of A, B not done.
If asked next: check that the ARCHITECT applied changes 1, 2, 5, 7 (errors of mine) verbatim; V-159 text still says 2.94e-39 (V-184 records the correction).

## After T042 (sixth turn: confirmation of the revised writeup.md, ARCHITECT T041; file work/visionary_T042_confirm.md)
All 13 changes of T036 and the 3 recommendations are applied as I meant them (searched each passage; re-ran visionary_T036_standbehind_check.py on the revised file: all rows contained, box B inside box A). Verdict: I stand behind the write-up. Still owed: SKEPTIC's reading of visionary_T032_rerun.py and of the box inclusion; V-159 in the notebook still prints 2.94e-39 (V-184 records the correction).
