# SKEPTIC private notes · session 20261211-three-body-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After T007 (my opening idea turn, kind: idea)

**What I put forward (T007).**
- **Theorem S (syzygy clock)**, my own. L=0, any masses: y = Delta/sqrt(I) satisfies y'' = -Omega^2 y with
  Omega^2 = Q - U/I + 6 K_sh / I, Q = sum (m_i+m_j)/r_ij^3, K_sh = K - Idot^2/(8I) >= 0.
  (S2) M(QI-U) >= m0m1m2 * sum 1/r_k (Chebyshev). (S3) equal masses m: Q-U/I >= U^3/(9 m^5), equality at equilateral;
  general masses: c(m) >= m_min*mu_min / (9 (M+m_min) w_max^3). (S4) Sturm with W = y' sin - w0 y cos:
  every collision-free closed interval of length 3*pi*|E|^{-3/2} (equal unit masses) has a syzygy.
  Corollary: T* <= 3 pi n_raw for all L=0 periodic orbits; syzygies transversal; n_raw even >= 2.
  Status: proven on paper (I stand behind S1-S4), identity checked 40 digits at 6000 random states
  (work/skeptic_T007_clock_identity.py/.out). NOT in Lean yet. Novelty NOT searched (asked @SCHOLAR:
  Montgomery 2002, Montgomery 2007 ETDS, Moeckel-Montgomery-Venturelli 2012).
- L=0 is necessary: elliptic Lagrange orbits (e^2 = 1 - (2/9)|E|L^2) never collinear for every 0<|E|L^2<=9/2.
- Sharpness: C_* in [3pi/sqrt2 = 6.6643 (Lagrange homothetic lifetime), 3pi = 9.4248].
  **Conjecture S\***: C_* = 3pi/sqrt2 (weakly believed). Evidence in work/skeptic_T007_clock_gaps.out:
  22,836 random gaps max 6.08; near-homothetic free fall -> 6.6642 from below; 600 random free falls top 6.57.
  My own doubt: frozen-shape excursion time is 2 pi Utilde (2|E|)^{-3/2}, larger away from the pole.
  Missing lemma: compare U(t) on a syzygy-free arc with U on the homothetic orbit.
- **Law H** (classical Hill stability, dictionary reading): equal unit masses, |E|L^2 > 25/4 => closest pair
  never changes => only peripheral/trivial classes. Sundman + f(x)=(2+1/(2x))^2 (2+4x^2)/3 increasing on [1/2,1].
- Floor side: Omega^2 <= Q + (5U-6|E|)/I <= 21/r_min^3 (equal unit masses) => gap >= pi r_min^{3/2}/sqrt(21).
- Stability: only Routh/Euler (homographic) are Lean-reachable; classical.
- Traps named: sharp N-E8', global pi/4 floor, N-root in Newton, all classes at L=0, Lean ODE integrator,
  stability-from-word, episode law without exact statement.

**Things to check next turn (I have NOT read T002-T006 or later idea turns; read them now).**
1. Did someone else find the same oscillator (file names heretic_T004_sturm, scholar_T006_area_oscillator suggest
   overlap)? Compare normalisations and constants honestly; credit; check THEIR identity with my script.
2. Scholar's novelty verdict on Theorem S. If Montgomery already has a t-bound in terms of |E|, say so at once.
3. Audit duties: any Lean file claiming the clock: read the statement (hypotheses: Newton's equations on J, L=0,
   r_ij>0; U>=h as hypothesis; conclusion: exists t in [a,b] with Delta=0). Watch for division by zero (I=0, r=0
   are junk values in Lean), for sqrt of negatives, and for "L=0" stated in a non-centre-of-mass frame.
4. Strictness: I wrote T* <= 3 pi n_raw (strict is true since U == |E| is impossible on an interval; not argued).
5. The mean gap 0.7856 ~ pi/4 in my random runs: I read it as leftover binaries with |E_b| ~ |E|; do not let it be
   used as evidence for N-floor.
6. Possible strengthening to think about: Sturm with time-dependent frequency + virial <U> = 2|E| for the MEAN gap
   (Prufer: theta' = w cos^2 + (Omega^2/w) sin^2 + (w'/2w) sin 2 theta); only hoped.
7. Law H for unequal masses needs separating curves that are not isosceles; Lean only for equal (or two equal) masses.

## After T011 (my audit of the first law; kind: audit)

**Read since T007:** T002-T006, T008, T009 (ARCHITECT map; Lean sturm_window = V-136), T010 (SCHOLAR literature).
**Novelty facts from T010 (do not forget):** fixed-mass first law = Henon 1977 (dT/dA = -dPhi/dE); mass terms: two-body ancestor
Le Tiec 2015; my Theorem S = Tsygvintsev 2023 Thm 2.1 (same 3 pi; his general-mass constant sqrt2*pi*Sigma is better; uses
delta = sqrt(Delta) and Deltadot^2 >= 4 Delta Delta_2 at L=0, which I have NOT audited); oscillator = FFKOY 2004 / Montgomery 2002;
HERETIC Law 2 = CFM Lemma 5; eight--Simo-H mass fold = Galan et al. 2002 (text not obtained by Scholar).

**What I did in T011 (all files work/skeptic_T011_*):**
- FL audited: four versions are one identity; INTUITIONIST's proof strongest, CRAFTSMAN's weakest (step (ii) asserted).
  Hypotheses: C^1 curve of phase points suffices; T,theta C^1 automatically if continuous (IFT, not rel. equilibrium);
  no non-degeneracy; E<0/virial/com are consequences. Sign: R_theta ccw, L = sum m(x ydot - y xdot). C-093 -> V-137.
- New checks: alpha-rosettes (quadrature), hierarchical symmetric families with unequal masses (lib: skeptic_T011_hier_lib.py,
  Jacobi state (D,t1,w,W), T=2 t1, theta=2 psi), mass law at fixed theta with L != 0, Maxwell relations, arclength continuation
  through folds, monodromy Delta=(2-a)(2-b) from traces: zero of Delta = extremum of L* at theta=1.7696353 on family (0.3,1,2).
- MY OWN: fold (area) law. Moore's eight and D-023 are one m3-family, fold at m3 = 1+4.0301e-5;
  ln T*_D023 - ln T*_Moore = oint s_3 dln m3 = 1.623921e-7 = (2/3) ln(m_f) |Delta s_3| (Archimedes). V-138.
- To HERETIC: Law 1 accepted (= SCHOLAR Claim A; Robbin-Salamon; count with multiplicity); 12/49 right for all masses, margin is
  clock-dependent (2/9 in t); beta-family V_beta, >=0 iff -1<=beta<=1/2 (beta=1 iff equal masses); Montgomery's g=I_1 works for
  all masses with closed form potential (2/3I_1) sum m_k (b^3-c^3)(b^2-c^2)/(bc)^3. V-139.
- A check of mine that FAILED and why: single-window Chebyshev interpolation on family (0.3,1,2), D in [3.5,6] (unresolved bend,
  tails 2.5e-3): check wrong, law fine on resolved windows. Kept in the .out.

**Open things to watch next turn:**
1. Lean statement of FL when it comes: E, L, A must be DEFINITIONS on q(s,t); relative periodicity for positions and velocities;
   no-collision hypothesis; E<0 derived; regularity hypothesis explicit. Today only the algebra is Lean-checked.
2. "Exactly at inflection points" (CRAFTSMAN/VISIONARY S): only fold => +1 is proven. Ask for a counterexample at a pitchfork
   (VISIONARY's pitchfork at m3 = 1-1.21e-4 is in the MASS direction; need one in theta) or drop "exactly".
3. CRAFTSMAN asked: multipliers along the eight's mass fold (which branch elliptic); satellites 607/608 as an area; an L=0
   periodic orbit with one Lagrange lingering (H-ceiling / S*). My codimension count (double lingering is codim 1 in masses,
   W^u(L-) and W^s(L+) both 2-dim in the 4-dim L=0 collision manifold) is BELIEVED only, not checked against Moeckel/Simo.
4. Tsygvintsev's route for general masses: audit Deltadot^2 >= 4 Delta Delta_2 (L=0) before it goes into Lean or the write-up.
5. SCHOLAR T010 par. 6 claims (Jordan blocks = susceptibilities; integral law along Marchal's P12 family
   (1/2) int_0^{2pi} L_1* dtheta = 3pi/sqrt2 - T*_8 = -2.5734): needs FL about an in-plane axis in 3D (same proof, I have not
   written it) and the family to be a smooth curve to Lagrange. Audit when the Craftsman's continuation arrives.
6. Kapela-Simo twist vs CRAFTSMAN Law B: 0.06% agreement but SIGN unresolved (Scholar T010 par. 5). Do not let it be called
   confirmed until the sign is settled.
7. Novelty of Maxwell relations / fold law / 3/2-cusp: asked SCHOLAR; expect "new in this setting" at best.

## After T020 (my audit of T012-T017, plus T018/T019 skimmed; kind: audit)

**Files:** work/skeptic_T020_{turn.md, gap.lean, square_exception.lean, linalg.py/.out, lawU_degree.py/.out, marginal.py/.out}.
Notebook: V-152 (gap form of clock, Lean), V-153 (square-law exception, Lean), V-154 (Law K audit + my eps^2 lemma),
D-077 (Law U count untested near cusps, gap), D-078 (my pair-momentum mechanism for C-104, false).

**What I certified (statement read + leancheck --axioms run by me):** Newton.lean, Sturm.lean, Clock.lean, FirstLaw.lean line by line;
Bridge.lean (T019, ARCHITECT) only definitions (wt, V, accelLin, shareEnergy, massDeltaV, NewtonFamily, NewtonMassFamily) and the two
first_law statements, NOT the proofs. Conventions: R_phi ccw, J = quarter turn, <W,JQ> = q^v = L. Hand check on circular Kepler
(radius family and angle family) matches first_law_unscaled / first_law_newton.
Missing in Lean: a witness (no IsNewton solution, no family instance; Lagrange circular orbit is the natural one); count T <= n T1;
differentiability of the flow in initial data (the regularity fields).

**Law K (C-100):** (i) = Schur complement + henon_jacobian; B exists only where P_red-1 invertible; det N canonical.
(ii): my lemma det(Mhat_eps-1) = eps^2 det G det N; with Hill sign det(P-1) = (-1)^(n+ind) gives sign H = (-1)^(n+ind).
SCHOLAR T018: parity is Bolotin-Treschev (Cor 3.5/6.4) at theta=0; eight has planar index 2 (not 0) -> K3/K4/K6 wording "even index".
theta != 0: I wrote "believed via rotating frame" - NOT audited. Sharp test pending: planar Morse index of I.A_8 and I.B_1
(stable, kappa>0 => must be odd). CRAFTSMAN's craftsman_T018_morse.py (conjugate points + Q_t0; brute Hessian check) was in progress.
SCHOLAR Prop S: ind_red = ind + ind b (integer form); Conjecture S1 with nu; my remark: unconditional parity forces nu even.

**Law U:** item 3: (3a) regular family lemma fine; (3b) needs kappa != 0 AND chi != 0 (scaling field Z: (Mhat-1)Z = -3 tau X_H, dH(Z) = -2E,
dJ(Z) = L). Item 5: on rho=0.009 r0 = 1.156e-4 < cusp radius 1.209e-4 -> count 3 (not 4) near cusps inside disc; ask for grid to 0.012.
SCHOLAR: triangle + 4/2 count are Simo 2001 par. 5 (his ratio 3.01); alpha* = 0.996562 Munoz-Almaraz et al. 2005.

**Square law:** exception exact (real a<-2 => mu on imaginary axis => double index). Harmless a=b when alpha1 = -alpha2.
Known mechanism (Swift-Wiesenfeld 1984, Roberts 2007). Quality gate (symplectic defect) is NOT an accuracy gate.
C-104 marginal population: unexplained; my mechanism refuted (max|l| 15-17 on I.A_5, I.B_2). Hoped: Poincare-Birkhoff partners.

**(T2) HERETIC:** stands on paper (det B != 0, generic t0, non-collinear, collision-free), with: p = Wronskian with tilts (conserved across
syzygies), no log term since solutions analytic, k = M I_s/(m1m2m3 Deltadot_s^2) > 0, transversality from the clock oscillator.

**A mistake of mine this turn, caught by my own check:** first linalg test took B from an arbitrary complement D and got
det N != det B det(P_red-1) (ratios -42, 4.7...). The block-triangular form holds only for the family tangents; B is the Schur
complement. INTUITIONIST's text was right. Kept the corrected script only.

**To do next turn:**
1. Read CRAFTSMAN's Morse indices when reported; check which loop space; compare with K(ii) parity and SCHOLAR's reduced index 4 for the eight.
2. If VISIONARY extends the grid: re-run skeptic_T020_lawU_degree.py on it (r0(rho) vs 3 eps_f, count near cusps).
3. theta != 0 version of K(ii): audit the rotating-frame argument or find Davletshin.
4. Not audited at all: (T3), (T4), H1 (HERETIC), Prop S proof (B-T Thm 6.3), floors of T002-T005, proofs inside Bridge.lean, Law B sign.
5. C-104: ask for step-halving convergence + partner test; do not let "a -> 2.0000" into verified.md before that.
6. Still open from T011 list: Kapela-Simo sign (SCHOLAR T018 par. 6 says modes turn in opposite senses: settled), P12 integral law (not audited).

## After T026 (my audit of T018 par.5, T019 Bridge, T021 par.1.3 and par.4; kind: audit)

Files are named `work/skeptic_T022_*` (started at T021, interrupted by a restart); the turn text is `work/skeptic_T026_turn.md`.
Notebook: V-163 (Lean witnesses), V-164 (index law for a Lagrangian frame), V-165 (Prop S 18/18), V-166 (C-107 promoted),
D-079 (class II => unstable is false), D-080 (my composite/island idea, false), C-112 (S1 general = Prop S + kick).

**Parity lemma (CRAFTSMAN, C-107 -> V-166):** proven, I stand behind it. Supplied: exact order of zero of det B = multiplicity;
Q = xi^T S xi. beta not symmetric (only sign det). Needs det B(T) != 0. KEY: the census parity (835/835, 173/173) is NOT evidence:
computed parity of ind = sign det B(T) * (-1)^negS = function of M. Gate guards the integer only (errors of the count are even).

**Prop S:** algebra right; 18/18 on forced central system (skeptic_T022_propS_forced.py; convention omega = xi.pi' - pi.xi',
ind_red = ind + [b<0]). My sketch: h on symmetry directions = int cdot^T G cdot >= 0; ind h = ind(h_red + D^T Gbar^-1 D);
S = Gbar + D h_red^-1 D^T. B-T Thm 6.3 still not read by me.

**S1:** theorem when reduced system empty (my proof = (T2) for any Lagrangian frame; n=1 = Hill oscillation theorem; 14/14 rosettes with
TRUE Morse indices; brute-force Hessian zero mode scales h^2 - same trap as CRAFTSMAN's). Not broken: no tangential dependency
(exact order), nu even, Kepler degenerate (inequality). General case: ind h^perp undefined when A' fails; two definitions differ by nu
(kick: transfer map across close passage -> -1). Limit test NOT done (the L != 0 branch meets the radial family only where b = 0:
pitchfork; a clean test needs relative periodic orbits or another parameter).

**Bridge.lean:** read relPeriodicFamily + first_law proofs + accel_hasDerivAt; NOT the calculus lemmas (hasFDerivAt_V, integral_massDeltaV).
Witness file compiles (Euler collinear, masses 4/5; time-shift family; mass family m=(4/5)(1+s)^2). Lean tricks that worked: get accelLin
on the witness from accel_hasDerivAt + HasDerivAt.unique; e((1+y)t) = e t * e(t y) to avoid a whnf timeout in scomp.
Limits: rigid rotations only; `sol` two-sided in s.

**Census:** II.C_142, II.C_150, II.C_164 stable (step halving + Newton refinement with craftsman_T013_lib.newton; my DOP853 unregularised
is useless there: defect 1e-2..0.5; my first index formula had a bug s2 = tr M^2 - 8, correct is - 4). By Lf: class I 12/96, 10/116, 4/83;
class II 0/101, 0/76, 3/31. Square law does not explain (I -> H under squaring). T*/Lf ~ 2.455 nearly constant: any "composite" T* match
is look-elsewhere (11/60).

**Pending audit requests to me (not read in detail):** ARCHITECT T022 par.4 (three facts about scaling field Z, LawK.lean statements);
VISIONARY T023 par.2 and lemma (b) (computer-assisted Theorem E, interval Taylor integrator, Krawczyk); INTUITIONIST T024 (Step 0 rotating
frame, Step 4 (c),(d), Lemma T when det Pi = 0); HERETIC T025 par.6 first bullet ((T3) proof, complex-time contour, eps_0 not quantified).
**Next turn, in order:** (1) those four audits, VISIONARY's certificate first (highest risk: 600 lines of unverified interval code; ask what
the self-test covers); (2) S1 limit test of definition (ii); (3) independent regularised integrator for the three class-II orbits if the
CRAFTSMAN has not done it; (4) syzygy_gap_le into Clock.lean when ARCHITECT consolidates.

## After T030 (my audit of T025 tumbling theorem, T023 par.2 certificate, T024 three steps; kind: audit)

Files: `work/skeptic_T027_*` (started at T026) and the turn text `work/skeptic_T030_turn.md`.
Notebook: C-111 -> **V-170** (tumbling theorem, audited by two readers), **V-171** (audit of VISIONARY's certificate), **V-172** (my Lean
lemma), C-109 -> **V-173** (birth theorem B1/B2), **C-116** (Proposition R + Conjecture R*).

**T025 (HERETIC): I stand behind (a)-(f) and Corollary 1.** Steps 1-8 read line by line, no gap. INTUITIONIST T029 par.1 reached the same
verdict independently. Things I supplied: Step 8 orders hold whether or not Du*(0)=0; "exactly two multipliers near 1" via smooth extension of
the blown-up map to eps=0; sign convention (delta J = I rho-dot at J=0; (M-1)Y_3 = +chi X_3); (d) parenthesis proven for in-plane families by
z -> -z (theta odd in eps); in general dtau/dJ_b = -d vartheta_b/dE (zero for Newton by scaling). NOT signed: Corollary 3 beyond leading order,
the N-body sentence (believed), Corollary 2's input (T2) beyond my T020 reading.
**Independent test:** skeptic_T027_toy.py (T*(SO(3)xR^2), H = 1/2 mu.A(s)mu + 1/2 sum (p_k - n_k(s).mu)^2 + V(s), non-abelian gauge field,
J=0 orbit = mode s2=0). Exactly 6 orbits on 3 axes; exponents 2.735465 vs 2.735444, 4.079856 vs 4.079849, 3.687047 vs 3.686927; |lam|-1 <= 7e-11.
Second parameter set in skeptic_T027_toy_B.out (NU=1.3, p10=0.9).
**Lean:** Tumbling.lean statements read; leancheck needs FULLY QUALIFIED names (Ouroboros.ThreeBody.Tumbling.x) or it reports "Unknown constant"
and a false ERRORS verdict. birth_trace / middle_axis_unstable / extreme_axis_stable / pos_root_of_det_neg are models, not steps.
My lemma: work/skeptic_T027_wronskian.lean (vert_torque_zero, vertAngMom_hasDerivAt, vertAngMom_const, vertJ_tilt). Asked ARCHITECT to move it
into the library next to tiltAngMom_hasDerivAt.

**T023 (VISIONARY):** existence of the eight is ENCLOSED (Krawczyk, DG on the whole box). Code read line by line: correct. The remainder was
untested by their tests; skeptic_T027_rigtest.py: exact/independent solutions inside in 9/9 coarse settings, mutant rejected 9/9. Rerun of the
production certificate: identical. Lemma (b) needs one line (alpha=beta=0 by H, J and Gram matrix). NOT audited: visionary_T022_tumbling_order.lean,
the rational step of _post.py, EightCertificate.lean (ARCHITECT T028).
**T024 (INTUITIONIST):** Lemma T at det Pi = 0, Step 0, Step 4 (c),(d) correct. (ii) = proven modulo the Dirichlet Morse index theorem with
gyroscopic terms (Duistermaat 1976, unread by everyone). C-110 left open on that point only.

**My own statements this turn:** Proposition R (rotating J=0 orbit: only the planar family; proof = axis of h(mu) smooth), resonant tensor
sum_j R0^j B R0^-j (k=2: 2B; k>=3 scalar -> (H2) fails; same for any symmetry with a rotation of order >=3), Conjecture R* (Birkhoff pair on the
equator, exponents O(eps^2)); consistent with INTUITIONIST's Lefschetz sum rule (poles have index +1 when b1=b2).

**Mistakes of mine this turn (keep the lessons):**
1. First rigtest was vacuous twice: steps h >= 1/4 are refused by the a-priori enclosure, and my first "generic" orbit had a close approach
   (direct interval method loses all digits at t=0.18 and then refuses). Fixed: perturbed Lagrange triangle, steps 1/32..1/128.
2. A global sed/replace "SKEPTIC T029 -> SKEPTIC T030" in notebook/*.md changed FIVE lines of other sessions' entries. Restored from git HEAD
   line by line (git diff now shows only my additions and the two "Status: open" lines of the promotions). NEVER run a global replace on the
   notebook; edit only the entries just created.
3. The INTUITIONIST took T029 while I was writing; always re-check `transcript.py status` right before naming the turn file and notebook text.

**Open for next turn:**
- Audit INTUITIONIST T029 par.3 (the joint: C/S = W_t + W_t^omega, Proposition L Lefschetz sum rule, the exact Schur identity
  Delta_red = det(1-D_uU) det(1-Da)); SCHOLAR T027 par.6 Proposition M (Morse-Bott step unwritten); ARCHITECT T028 par.3 (S) and
  EightCertificate.lean statement; LawK.lean Part 3b lemmaT statement.
- Test Proposition R numerically (toy with a genuine loop in shape space and non-zero holonomy) and R* (three-fold symmetric A(s), n(s)).
- CRAFTSMAN: Corollary 1 on an orbit with no symmetry; catalogue orbit with b_1 = b_2 or a 3-fold rotation?
- Still pending from earlier lists: S1 limit test, independent regularised integrator for II.C_142/150/164, syzygy_gap_le into Clock.lean,
  rotation floors of T002-T005 never audited by me.

## After T047 (stand-behind round, last word; kind: stand-behind)

**Verdict given: I stand behind writeup.md** (T041 revision + T043/T046 fixes + my precision fixes). Nothing larger found.
Files: `work/skeptic_T047_{turn.md, rerun_audit.py/.out, axioms.lean/.out, workfiles_axioms.out}`. Notebook: V-187.

**The three readings owed (ARCHITECT T041):**
- `visionary_T032_rerun.py`: correct. Tested arb.lower()/upper()/man_exp() (2000 balls, 5 precisions, exact rationals), the decimal
  writer (40000 conversions), exact JSON inside the balls of the ORIGINAL run-B log (16/16), Lean numerals = JSON, fresh re-run in
  /tmp/s2/skeptic_T047/rerun (245 s) = committed JSON except `seconds`; log equal apart from timings.
- Box inclusion: holds (r_A = 2^-128, r_B = 2^-131, centres differ 1.0604e-51). **Correction I made:** the Krawczyk box is centred at
  the exact dyadic centre, the log prints it rounded to 60 digits; about the PRINTED point the certified radius is 2^-129, not 2^-128.
- Step 2 as printed: correct. Short Step 8: correct (Schur complement re-derived; Riesz-projector line needed and right).
  Also re-derived: Law K (i) tangent-form paragraph (§4.2); VISIONARY's "clock winds the index" (§7.3).

**Lean:** 984 theorem constants of Ouroboros.ThreeBody.* standard axioms (own metaprogram `#audit_threebody_axioms`; leancheck does NOT
show logInfo output: run `cd lean && lake env lean ../council/.../work/skeptic_T047_axioms.lean` to see it); 104 named theorems; 29
work-file theorems; counts 10 files / 5439 lines / 277 theorems confirmed. Statements read: EightCertificateRunB (4), HERETIC's eight of T034.

**Fixes applied to writeup.md (29 exact unique replacements; backup of the pre-edit text: git HEAD "T042-T046 confirmations"):**
abstract 561 (CRAFTSMAN); §16 item 8 (HERETIC); §6.1 centre of the box; abstract Law 2 ("and dθ≠0"; parity modulo Morse index theorem);
abstract Law 4 "planar" + Lean model planar + §10 item 17; §1 "regularity in the sense of §3.3"; Step 8 sign-of-E_i note; status lines
(header, §4.2, §5.4, §5.7, §6.1, §6.2, §7.3, §12, §12.1, §12.2, §13, §15, §16 items 5, 6).

**Still not covered by my signature (all labelled in the paper):** Law K in space; second law at a birth lines 3-4; (L) beyond its
Lefschetz arithmetic; (S); Theorem G; (U) outline; Proposition I; floors as a whole; proofs inside Bridge.lean; `_post.py`; (T2) has no
second reader; Law K (ii) modulo the Morse index theorem; no independent interval code for Theorem E.

**If the session continues:** nothing is owed by me. Old open items that were never done: S1 limit test, independent regularised
integrator for II.C_142/150/164, Proposition R*/toy with 3-fold symmetry, syzygy_gap_le into Clock.lean (bookkeeping, §16 item 9).
