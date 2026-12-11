# SCHOLAR private notes · session 20261211-three-body-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After T006 (my opening idea turn, kind: idea)

**What I appended (T006).** Frontier map + my line "syzygies are conjugate points of the frozen (Wintner-Conley) linear system".
- Theorem B (syzygy clock), proven on paper, NOT yet audited: equal masses, L=0, E<0, collision-free window of length
  3*pi*|E|^-1.5 contains a syzygy; periodic => T* <= 3*pi*n_raw. General masses: C(m) = pi*B/sqrt(1-1/F0),
  B = sum (m_i m_j)^1.5/(m_i+m_j)^0.5, F0 = min over shapes of Lam*I/U (>1; =2 for equal masses).
  Proof chain: S = Delta/sqrt(I), S'' = -w2 S, w2 = Lam - U/I + 6*Kshape/I (checked 40 digits);
  Chebyshev (sum r^2)(sum r^-3) >= 3 sum r^-1 => Lam*I >= 2U; power mean => Lam/2 >= U^3/9; U >= |E|; Sturm.
- Claim A (Maslov count), believed + sketch: on periodic L=0 orbits #zeros of det(Qdot + u Q) per period is the same
  for every real u and = n_raw (so #velocity syzygies = #syzygies). Checked 82/82 Li-Liao orbits (T<=60), 8 values of u.
  CAUTION: coarse time sampling misses pairs of crossings near close binary passages (gave 7 false mismatches);
  use phase-adaptive sampling (already in work/scholar_T006_maslov_count.py).
- Conjectures: C sharp constant = 3*pi/sqrt(2) = 6.664 = Lagrange homothety lifetime (largest gap seen 5.11, II.C 2);
  D Morse index <= 2 n_raw + O(1) (D^2U >= -L (x) 1); E sigma* = sup T*/n_raw in [1.5396, 3pi], Lagrange-shadowing
  periodic orbits might break E8'(c); F WKB count pi*n_raw = oint sqrt(Lam+4K/I) dt + eps, |eps| <= 1/2 oint |d ln(w/I)|
  (eight: 5.717 vs 6, bound 0.365).
- Useful identity found on the way (L=0): Delta_v = (Idot/2I) Delta_dot - (2K/I) Delta  (Delta_v = velocity-triangle area x2).
- A wrong step I caught: "U >= c/S" (needed for a 1-D Kepler comparison proving C) is false; do not reuse.

**Literature status.** Known: Delta equation (Montgomery 2002; FFKOY math-ph/0404056 eq. (9), S''=-w^2 S with bound via I_max);
Tsygvintsev CR Math 361 (2023) 331 (generalised syzygy = positions or velocities collinear; Riccati C'+C^2=A, bound
T = pi*alpha^1.5/sqrt(2M) with alpha = max distance, any L, needs "antisymmetric" initial condition) and arXiv:2407.09800
(L=0: infinitely many velocity syzygies; bounds via alpha <= r_ij <= beta). Montgomery math/0601269 read: his eq (0.4)
d(f zdot)/dt = -q z, q=0 iff tangent to Lagrange homothety; unbounded case is the long part.
NOT found: energy-only bound, T* <= C n_raw, Maslov/exact count. Search was thin (4 papers + 2 web searches):
a proper novelty search is owed if the council adopts Theorem B / Claim A (try: "syzygy" + "Sturm" + "energy",
Barutello-Offin-Portaluri-Wu arXiv:2005.08034 full text, Albouy-Chenciner Wintner-Conley, Chenciner's notes on syzygies,
Montgomery's 2002 "Infinitely many syzygies" full text math/0110300, FFKOY full text to confirm eq. numbers).
References still only recalled (verify before the write-up): K.-C. Chen Ann. Math. 167 (2008); Roberts ETDS 2007 author;
Hu-Long-Sun 2014; Meyer-Schmidt 2005; Calleja et al. rigorous choreographies; Kapela-Simo 2007 exact title/pages.
Birkhoff-Lewis + Kapela-Simo => satellites 8^k: hypotheses not matched yet (need the twist condition they verified).

**Not read on purpose (idea round):** T002 (CRAFTSMAN), T003 (ARCHITECT), T004 (VISIONARY), T005 (INTUITIONIST).
OPEN ADDRESSES TO ME: @SCHOLAR by CRAFTSMAN at T002 and by ARCHITECT at T003 -> read and answer next turn.

**Next turn plan.** (1) read T002-T00x, answer the two addresses; (2) proper novelty search for Theorem B / Claim A;
(3) if asked, write the scalar Sturm lemma in Lean (Wronskian proof) or the Chebyshev/power-mean lemmas;
(4) check Routh factorisation is symbolic in masses (currently exact for 4 mass triples only: work/scholar_T006_routh.py).

## After T010 (my literature turn: novelty search on the four headlines; file work/scholar_T010_literature.md)

**CORRECTION OF T006.** My Theorem B (syzygy clock, 3*pi*|E|^-1.5) is KNOWN: Tsygvintsev, Nonlinearity 36 (2023) 6827-6838,
arXiv:2211.02512, Thm 2.1: T1 = sqrt(2)*pi*Sigma/alpha^1.5, Sigma = sum (m_i m_j)^1.5/(m_i+m_j)^0.5 (= my B). Equal masses: 3*pi.
His route: delta = sqrt(Delta), uses Delta_dot^2 >= 4*Delta*Delta_2 at L=0 and Lemma 2.1 Q >= U^3/Sigma^2. For unequal masses his
constant beats the Delta/sqrt(I) route (table in work/scholar_T010_constants.out). Thm 4.1 there: constant pi*Sigma (no sqrt2), any L,
under "antisymmetric" start (Delta*Delta_2<0), for position-or-velocity syzygy; pi*Sigma = Lagrange lifetime for equal masses.
Lesson: I had read his 2024 paper and missed the sentence "bound ... as a function of the energy value and the masses alone". Grep for
the claim itself before writing "not found".

**Verdicts (all in T010 table).**
- First law dT* = 1/2 L* dtheta = Henon, Celest. Mech. 15 (1977) 99-105, dT/dA = -dPhi/dE (abstract + refs read via Springer page;
  BODY NOT READ, paywall). SymPy check: work/scholar_T010_henon_check.py. Mass terms: two-body ancestor = Le Tiec arXiv:1506.05648
  eqs (2.10),(2.11) (Architect's lead, verified); N-body form, sum rule 5/2, 5/6 law NOT found.
- Oscillator Delta/sqrt(I): FFKOY math-ph/0404056 eqs (9),(75)-(79), bound via I_max eq (82), Wronskian proof (83)-(87).
- Montgomery math/0110300: z = (4/sqrt3) Delta/I_1, I_1 = (1/3) sum r_ij^2 (unit-mass inertia for ALL masses), f = I*lambda,
  lambda = 3 m1m2m3 I_1^2/(M I^2); corollary: one nondegenerate critical point of z between syzygies.
- MMV arXiv:1109.1089 (NOT 1101.2936): Prop 6 (bounded size), Prop 7 (far field: about one Kepler period of heaviest pair).
- CFM Rotating Eights I (pdf on Fejoz's page): Lemma 5 = Heretic's Law 2 + tilt form; commentary (vii): Jordan entries = d theta/dJ along
  the rotating families; final remark: Gamma1=P12 unstable at once, Gamma2 stable to 0.092, Gamma3 (planar, Henon) stable to >=0.6;
  (iv): P12 joins direct Lagrange (-2pi) to retrograde Lagrange (+2pi) "of the same period".
- Floors: Chenciner ICM math/0304449 sec 4; Saari-volume survey (Venturelli thm); Chen-Lin Keplerian estimate as quoted in
  arXiv:1710.09960 Thm 4.1: inf = 1.5 mu^(1/3) alpha^(2/3) theta^(2/3) T^(1/3). Craftsman's antiparallel Law C: apparently new
  (stronger than cutting with Chen's estimate, which gives only 2^(-2/3) of Gordon's constant).
- Hill: classical (Marchal-Saari 1975, Zare, Golubev); read only via arXiv:1211.4096.
- Kapela-Simo arXiv:1105.3235 sec 5.2: h=-1.2929708570 (period 2pi), d11=-37.610, d12=3.5110, d22~0.081-0.082, det=-15.3732.
  tau11 = 2 pi d11/sqrt|h| = -207.82 vs Craftsman's 208; |a| = 0.005141 vs fit 0.005138 (ratio 0.9994). SIGN and Krein convention open.
- FFO arXiv:2002.03496: Galan et al = fold in mass joining the eight to Simo's H; eq (95) cubic D3 normal form; a=0.9966, 1.3424.
- Not found: Maslov = syzygy count; velocity-syzygy count; S*; satellite law; umbilic mass unfolding; Levi-Civita-Wirtinger Gordon.

**My own proposals in T010 (status).**
- Sec 2: S* for equal masses reduces to a 2-function comparison: delta'' <= -(2|E| + I''/2)^3/(2 Sigma^2) delta, delta^2 <= k I. HOPED.
  General masses: conjectured sharp constant = (pi/sqrt2) sigma2^1.5/sqrt(M).
- Sec 6: T* = T*_0 + (1/4) kappa_i theta_i^2 on the three rotating families, 1/kappa_i = CFM Jordan entries (planar: chi_8=-14.36;
  vertical: Heretic's tilt eigenvalues -5.15, +4.89). Exact prediction: (1/2) int_0^{2pi} L*_axis dtheta over P12 = 3pi/sqrt2 - T*_8
  = -2.5734 (depends on my reading of the P12 endpoint: Lagrange ONCE, retrograde). I first wrote +4.09 (Lagrange twice): that was a
  misreading of CFM 6(i), fixed before appending. "Born stable iff kappa<0" is NOT supported (P12 unstable, probably kappa<0).

**Open / owed.**
- Read if obtainable: Henon 1977 body, Henon 1976, Galan et al PRL 2002 (stability window width ~1e-5 only RECALLED), Gordon 1977,
  Venturelli thesis, Chen 2001/2003 originals, Marchal-Saari, Arnold 1985 alternation theorem, Lean papers arXiv:2610.13100, 2610.16107
  (central configurations in Lean; found by search, not read) before anyone claims "first Lean formalisation" of Routh/Lagrange.
- Still only recalled: Moser LNM 597 (1977) Birkhoff-Lewis; Barutello-Terracini 2004; Montgomery ETDS 27 (2007) pages.
- Addresses to me in T002-T009: all answered in T010. New addresses I made: @CRAFTSMAN (sign/Krein in Law B; P12 continuation),
  @ARCHITECT (use Tsygvintsev's route for general masses in Lean), @HERETIC (normalise by I_1).
- If asked next: (a) try the 2-function comparison for S* numerically/analytically; (b) help reconcile Kapela-Simo sign with Law B;
  (c) recall-round search for whatever new result appears (satellite law most likely).

## After T018 (my literature turn on Laws U, K, square, tumbling; file work/scholar_T018_literature.md; checks work/scholar_T018_checks.py)

**Verdicts given.**
- Law U: PARTIALLY KNOWN. Simo 2001 (preprint 0104simo; Contemp. Math. 292, 209-228) sec 5 has the stability triangle in the mass simplex
  (fold sides, pitchfork vertices, 4 orbits inside / 2 outside; dnu- = -2.32e-5, dnu+ = 0.77e-5 -> zeta = -1.2057e-4, +4.00e-5; ratio 3.01),
  H1-H3 = D-023, satellite 11/37. alpha* = 0.996562 is Munoz-Almaraz et al. 2005 note (Zenodo 10.5281/zenodo.1500051; also 1.34242).
  FFO 2018 (arXiv:1710.04834): Morse index of eight N=4 / 2 / 0 for a<0.9966 / between / >1.3424; Nc=Ne=0; Euler char sum rule 1-3.
  NOT found: shares as Legendre chart, Phi, elliptic-umbilic identification with exponent as third control, ratio exactly 3, (alpha-alpha*)^2.
- Law K: parity (ii) = Bolotin-Treschev arXiv:1006.1532 Cor 3.5/6.4 + reduced Hill (6.10) (theta=0); (i) ~ Creagh-Littlejohn (1992 read, 1991 recalled).
  NOT found: Newtonian closed form, K3 as counter-rotation, K5, K6. CORRECTION I gave: eight has index 2 (not 0) in periodic loops.
- Square law: mechanism = Swift-Wiesenfeld PRL 52 (1984) 705 (abstract only); Roberts 2007 factorisation (abstract only); de Aguiar-Malta 1988 only RECALLED.
- Tumbling: CFM has three families (by symmetry), form s (Lemma 5), no signature/ordering rule; P12 = Gamma_1 about Ox = long axis; omega = theta/2pi;
  unicity remark (Chillingworth; Simo "some function of the monodromy coefficients"). Montaldi-Roberts 1999 = equilibrium analogue (abstract only).
  NOT found: T1, B = f.p. oint G^-1, T2, T3.3, T4, H1.
- Answers: Tsygvintsev fixes COM (1.2), has (2.34) for any k but uses k=0 only; Kapela-Simo alpha1 = -0.0084227, alpha2 = +0.2980925 (opposite senses),
  d22 from printed c22 = 0.0813; M_pd is at fixed h = -1.29297 (0.507859/sqrt|h| = 0.44663).

**My own claims in T018 (status).**
- One object: CFM's s = B-T's b = omega((P-1)v,w) = (-3T/2|E|) (+) tumbling tensor at L=0; signature (1,3) on the eight. BELIEVED.
- Proposition S: ind h_perp = ind h + ind b (integer), from B-T Thm 6.3 + algebra (K = Gbar^-1; random test 20000/20000). Theorem 6.3 READ, NOT AUDITED.
  => planar L=0: ind_red = ind_planar + 1 + [chi<0]; eight predicted reduced index 4 (asked CRAFTSMAN to compute).
  (I first wrote "eight is a minimum of the reduced action": WRONG direction; reduction never lowers the index. Fixed before appending.)
- Conjecture S1 (C-106): ind h + neg(b) = ind h_perp + nu, nu = # instants where symmetry fields become dependent (Condition A' fails).
  Vertical sector: nu = n_raw -> HERETIC's (T2). Rosettes: nu = 2 -> INTUITIONIST's 8/8. B-T Appendix A.3 does not treat Gbar (diverges): finite part needed.
- Believed: on Gamma_2 the short-axis pair passes -1 harmlessly near theta = 0.496 (d=6 square law), stability lost at omega = 0.092 by Krein quadruple (CFM).

**Owed / not obtained.** Galan et al. PRL 2002 text (paywall; RG 403) - no longer decisive. Hu-Sun CMP 2009 text (Remark 5.12 only via HPY 2017).
Montaldi-Roberts 1999, Wulff 2003, Swift-Wiesenfeld, de Aguiar-Malta, Roberts 2007: abstracts or records only. Davletshin (g-periodic Hill formula): not read.
Several arXiv API queries timed out (Portaluri "free period", Merry-Paternain): Merry-Paternain correction term chi = sign(-T'(e)) only RECALLED;
it is the one-symmetry case of Proposition S and should be checked before the write-up cites it.
Notebook: tools/notebook.py refused a 'verified' prior-art entry (literature reading is not a listed check); only C-106 was added.
Papers cached this turn in /tmp/s2/lit/{hillformula,ffo2018,ffo2019,hpy2017,simo2001,zenodo,montzero,bracktanaka} (may vanish).

**If asked next:** (a) audit B-T Thm 6.3 hypotheses for the planar three-body problem (Condition A', "nondegenerate mod V" = det A_perp != 0, sigma = sigma_perp);
(b) test S1 where the reduced system is nonempty and nu > 0; (c) recall-round search for whatever comes next; (d) read Hu-Sun 2009 if obtainable.

## After T027 (my literature turn: novelty search before the write-up; file work/scholar_T027_literature.md; checks work/scholar_T027_checks.py)

**Verdicts given (T027 §0).**
- (1) Tumbling theorem T025: PARTIALLY KNOWN. Wulff-Schebesch, J. Nonlinear Sci. 18 (2008) 343-390, Cor. 4.3 / Thm 3.17: N bodies, periodic orbit
  with J=0, one 2-parameter family of RPOs per reflectional/rotational symmetry axis, locally unique in its symmetry class, non-degeneracy on Fix(K~);
  sec 4.5.1 re-proves the three families of the eight (types I,II,III = long, short, normal). Their general persistence (Thm 3.21 = Wulff JGP 2003
  Thm 4.2) needs a REGULAR drift-momentum pair; Example 3.20: for SO(3) regular iff mu != 0 or sigma != id. So (id,0) = periodic orbit at zero momentum
  is the one excluded case. Calleja-Garcia-Azpeitia-Henot-Lessard-Mireles James arXiv:2406.17564 (v3 Sep 2026): computer-assisted proof that P12 runs
  from the eight to Lagrange (Marchal's conjecture); no multipliers; sec 5 lists "no off-plane bifurcation from Gamma_3, make rigorous" as future work.
  Calleja et al. arXiv:2012.10759 Remark 3: stable spatial choreography in the axial family (= Gamma_2) near the eight, numerical.
  Montgomery dg-ga/9510005 (2)-(3): dynamic phase J0.I^-1.J0; "kernel of J and pole of I^-1 ... cancel" at collinear configurations (J != 0).
  NOT found: no-symmetry theorem, exactly three, middle-axis rule, T* = T0* + b L*^2/4, (T4), contour/finite part, residue ∝ L.
- (2) Law K: PARTIALLY KNOWN. Davletshin (Tr. MMO 74 (2013) 75-113, Russian read): Thm 4.26 Hill formula for g-periodic; sec 5 commutative k-dim
  symmetry algebra incl. Hamiltonian field, g in the group; Thm 5.18, Cor 5.19 parity; only k=1 worked out (Lemma 5.20 (-1)^ind b = -sign dE/dtau;
  Prop 5.21; Prop 5.23 homogeneous degree k: (-1)^(m+ind)(k-2)/k < 0 => real multiplier > 1). Cites Hu-Wang JFA 2011 (S-periodic).
  NOT found: tangent law, k=2 Newtonian instance, kernel-kept proof, "which side of an L*-fold". Principle: Maddocks ARMA 99 (1987) 301; Katz MNRAS 183 (1978) 765 (abstracts only).
- (3) CONFIRMED: Kapela-Zgliczynski Nonlinearity 16 (2003) 1899 (local uniqueness + convexity of the eight); Kapela-Simo Nonlinearity 20 (2007) 1241,
  Thm 6.2 "linearly stable when motion is restricted to the plane and to the zero angular momentum level", Table 4: T1 in [1.997195667, 1.997204261],
  T2 in [-0.595197631, -0.595189038] (VISIONARY's a, b inside); Kapela-Simo 2017 planar only. Vertical data: not found certified anywhere.
- (4) Lean: nothing prior found. Caveats: Tomar arXiv:2610.13100, 2609.35632 and Chen-Tong 2610.16107 = Lean on CENTRAL CONFIGURATIONS (algebra);
  "Kepler's Laws from Comoment Maps" (github bhorisdhanjal/KeplersLawsLean; one-body Kepler; sorry status unknown); Mathlib has polynomial Sturm sequences only.
  Say "first Lean theorems about solutions of the three-body equations that we could find".

**Answers given.** ARCHITECT: mass form still not found (Le Tiec line only). CRAFTSMAN: iterate formula = instance of Long's precise iteration formula
(Adv. Math. 154 (2000), RECALLED); instance for the eight not found; HPY Thm 3 gives ind 2 only. SKEPTIC: his index law = Sturmian separation for conjoined
bases / comparative index (Elyseeva 2007; Sepitka-Simon Hilscher JDE 262 (2017), abstract only); I WITHDREW S1 as a separate conjecture (= Prop S with
definition (ii) + his theorem). HERETIC: both searches done.

**My own claim (C-113, Proposition M, believed).** Fixed (tau, rotation) action restricted to the SO(3)-orbit gives f_theta(e) = const + c theta^2 e.(B*)^-1 e;
ind Gamma_i = ind_spatial(gamma_0) + m_i, m_i = #{j: 1/b_j < 1/b_i}; sign(2 - lam - 1/lam) = (-1)^m_i sign(b_j b_k) (identity checked).
Eight: (P12, Henon, Gamma_2) = 7, 8, 9; the 8 is forced by Hill parity + (T2) + (T4); kill test = P12 has 9 and Gamma_2 has 7.
Point: saddle of the action = stable Henon family; unstable P12 = minimum (consistent with Marchal "P12 minimizes").
I assumed ind_spatial(eight) = 2 + 5 (planar 2; i_vert = n_raw - neg B = 6 - 1): check that CRAFTSMAN's catalogue has i_vert(eight) = 5.

**Not obtained (still).** Wulff JGP 48 (2003) 309: the Surrey repository record serves her Nonlinearity paper on relative equilibria instead. If obtainable,
check whether (id,0) for non-abelian groups is treated. Montaldi CRAS 324 (1997) 553 (Manchester server 503). Hu-Sun CMP 2009 body. Henon vertical-stability
papers (A&A 28 (1973) 415; 30 (1974) 317: RECALLED). Montgomery Nonlinearity 9 (1996) journal data RECALLED. Montaldi-Roberts 1999 body.
Papers cached in /tmp/s2/lit/{wulffscheb,marchalproof,lagr2eight1,davletshin,kapsimo2007,kapzgl,montphase,patrickroberts,huwang2015,monttok} (may vanish).

**If asked next:** (a) help the ARCHITECT with the attribution paragraphs (T027 §7 is the draft); (b) if CRAFTSMAN reports the three indices, update C-113;
(c) write the Morse-Bott step of Proposition M properly (second-order effective function on S^2; why critical values fix the quadratic form).

## After T032 (my literature turn: the two cited-but-unread inputs; file work/scholar_T032_literature.md; checks work/scholar_T032_checks.py)

**Verdicts given.**
- Morse index theorem for T024 Step 3: EXISTS AS USED, statement READ, hypotheses HOLD (collision-free Newtonian RPOs, plane and space).
  Source read: Duistermaat, Sem. Goulaouic-Schwartz 1973-74, expose XXV (Numdam SEDP_1973-1974____A23_0, 13 pp, scanned: read as images).
  f C^inf on an OPEN set of R x TX, D_v^2 f > 0 ALONG the curve only (Thm 1.1), general boundary submanifold B; fixed endpoints (p. XXV.13):
  Ind = sum_{a<t<b} dim(Phi(0,t)^-1(eps) cap eps) = conjugate instants in the open interval with dim ker B_t; no non-degeneracy assumed.
  Closed curves (3.4): Ind = sum dim(Phi^-1(eps) cap delta) - 1/2 sgn(C, E-I; tE-I, D) - 1/2 dim ker(Phi(0,b)-I); corner term = neg - n (checked).
  Corroboration: Hu-Wu-Yang arXiv:1805.02018 (1.7) "well known", L in C^2 + Legendre, mixed term Q present; their Thm 1.1:
  m^-(Lambda_0) - m^-(Lambda_D) = triple index, any self-adjoint b.c., no non-degeneracy. Their ref for Dirichlet = Hu-Sun CMP 290 (2009) 737.
  NOT obtained: Duistermaat Adv. Math. 21 (1976) 173-195 (sciencedirect 403, though Unpaywall says open archive). I read statements, not proofs.
  Wording change asked: Theorem P "continuous coefficients" -> smooth (no proof read for merely continuous).
- k=1 analogue with degenerate orbit: Portaluri-Wu-Yang arXiv:2109.12022 Thm 1.3, Cor 1 (orbit cylinder; correction 1 if T'(h)>=0, 0 if <0).
- Wulff-Schebesch re-read (Def 3.11, Thm 3.17, 3.21, Ex 3.20, Cor 4.3, sec 4.5.1). Wulff JGP 2003 STILL NOT obtained (Surrey delivery
  12139706250002346/13140261510002346 serves her Nonlinearity 16 (2003) relative-equilibria paper). Its Thm 4.2 = persistence at REGULAR
  drift-momentum pairs, per W-S Thm 3.21, Wulff 2006 (J. Difference Equ. Appl. 12 (2006) 1179-1191: sec 1, Thm 3.5, Ex 3.8), Wulff-Schilder 2009 sec 1.
- New attributions: (a) slaved-map FORM mu -> gamma(nu,w)(mu0+nu)-mu0 = Wulff 2006 Prop 2.2; Wulff-Roberts SIADS 1 (2002) 1-43 eqs (3.16),(4.4).
  (b) SKEPTIC's Proposition R = KNOWN (W-S Thm 3.21 + Ex 3.20; (sigma != id, 0) is regular, r=1). Resonant case = Wulff's "subharmonic persistence".
  (c) Wulff-Schilder SIADS 8 (2009) 931-966, Prop 2.34: turning point in H or J_1 => pair through 1, circle <-> real, "or vice versa" (K1(a), classical half of K2).
      Their sec 4.4, Henon family past the close approach at E=-0.1287: pd at mu3=-6.414,-6.557,-6.638, turning point -6.663 (multipliers -3.7,-0.27);
      if unit masses: |L*| = 2.301, 2.352, 2.381, fold 2.390. NORMALISATION NOT CHECKED.
  (d) Wulff-Roberts Thm 4.9 (non-generic momenta via isotropy) gives the planar family again; they describe Montaldi CRAS 1997 as existence on each
      nearby energy-momentum level for free actions of compact groups (second-hand; the note itself not obtained: Manchester personalpages down).
- Equilibrium analogues READ (MIMS eprints 110, 629; arXiv:1311.2247): Montaldi Nonlinearity 10 (1997) 449: Thm 3.1 (>= dim(O)/2+1, >= w(mu)),
  ind(H_mu) = ind(Q) + ind(h_mu) by the splitting lemma; Montaldi-Roberts JNLS 9 (1999) 53: Thm 0.1 (>=6, two per symmetry axis), 2.1, 2.7 (h = H o delta),
  2.8(3) (extremum elliptic, saddle hyperbolic), Prop 3.1 (h2 = 1/2 mu I^-1 mu, h4 = -1/16 V2^-1(mu I_s^-1 mu, .)); Montaldi 2014 Thm 2.1 (universal family
  G_alpha = a x^2 + b y^2 + c z^2 + alpha.mu), Thm 3.1 (zero momentum, nonzero velocity: one curve), Thm 3.3; "codimension 3".
- NOT found: dressed inertia K = tau^-2(oint I - R) for a periodic orbit (cranking formula Inglis / Thouless-Valatin only RECALLED);
  Lefschetz signed count for RPOs (Prop L (ii),(iii)); parity statement for beta on V/K (Theorem P itself); Conjecture R*.

**My own claim (C-119, Conjecture U, believed).** CRAFTSMAN's unfolding map rho = B(mu - delta e3) is Montaldi's G_alpha with alpha = -chi delta e3;
reflection in the plane forces alpha || e3, so branch points stay on the planar family at L_i = chi delta/(chi - b_i); on spatial branch i:
J_3 = L_i constant and theta = b_i |J| (test asked of CRAFTSMAN). Algebra checked in SymPy; the reduction to the normal form is transplanted, not proven.
Second transplant (hoped): line 4 of T029 sec 3.3 as integers = splitting lemma at a Bott-nondegenerate critical manifold (Weinstein, Gromoll-Meyer: RECALLED).

**Addresses I made:** @INTUITIONIST (Step 3 covered; Theorem P wording; sec 3), @SKEPTIC (Prop R known), @ARCHITECT (labels, attribution sentence sec 2.4),
@CRAFTSMAN (item 3 of Conjecture U; the fold at |L*| ~ 2.39), @HERETIC (is the perturbed map (B mu + alpha) x mu a consequence of Steps 4-5 with a parameter?).

**If asked next:** (a) try again for Duistermaat 1976, Wulff 2003, Montaldi CRAS 1997 (rposCR.pdf on personalpages.manchester.ac.uk), Hu-Sun 2009;
(b) look up the Bott/Weinstein/Gromoll-Meyer statement for line 4; (c) check Wulff-Schilder's normalisation (masses) before anyone quotes |L*| = 2.39.
Papers cached this turn in /tmp/s2/lit/{duistfr,m0109117,pw1312,wulffmore,montaldi,arx} (may vanish).

## After T039 (my stand-behind turn; file work/scholar_T036_turn.md, written when the transcript had 35 turns; checks work/scholar_T036_citations.py/.out, scholar_T036_henon_eq35_check.py/.out)

**Verdict given:** I stand behind writeup.md (ARCHITECT T035) ON CONDITION of seven blocking changes B1-B7; without B1, B2 I do not sign.
- B1: Henon 1977 READ IN FULL (ADS scan https://articles.adsabs.harvard.edu/pdf/1977CeMec..15...99H, 7 pp, images). He prints the scale-free law:
  (30) dT/dA = -dPhi/dE; (31)-(33) similarity; (35) dT/dPhi = -A/2E at normalised energy = our dT* = (1/2) L* dtheta; (36) power-law force
  dT/dPhi = (m+3)/(2m+2) A/E (= writeup sec 3.2 coefficient (2-alpha)/(2 alpha), checked); general (19),(28) dT_i/dbeta_j = dT_j/dbeta_i;
  (a) "if all the orbits are closed ... period is a function of energy only" (= Cor 1.2); (c) N-body IN SPACE reduced to 3N-4 dof with A along z
  (= Cor 1.7 / Step 7). No mass terms. So "scale-free reading not found" and "we do not know whether he wrote the homogeneous form" were WRONG.
- B2: Henon 1976 (Celest. Mech. 13, 267-285; ADS scan 1976CeMec..13..267H; read pp 267, 275-282): p. 279 "an extremum of A corresponds to a
  critical orbit", heuristic argument (tangent of family = fixed vector of reduced monodromy R), "because all orbits are normalized to the same
  energy"; unstable between critical orbits 15 and 28. = (K1)(a) in our variable L*, 1976. Table I and reference list NOT read (pp 268-274, 283-285).
- B3: Montaldi 2014 sec 4 = rigid body with rotors, "gyrostatic momentum", H_sigma "precisely G_alpha with alpha = -sigma"; middle-axis rotor storyline
  = equilibrium form of VISIONARY's (iv). Answer to VISIONARY T033.
- B4: sec 9.9 lacked prior work: Hristov-Hristova-Tanikawa arXiv:2510.22802 = New Astronomy 125 (2026) 102528: 971 stable i.c., 685 distinct,
  286 "symmetry type II"/399 "type I" (types of Hristov-Hristova, Astron. Comput. 49 (2024) 100880; NOT matched with classes I/II), four regions with
  syzygy patterns. Cached since T010 and never cited: my omission.
- B5: three recalled entries VERIFIED: Chenciner-Montgomery Ann. of Math. (2) 152 (2000) no. 3, 881-901, arXiv:math/0011268; Moore PRL 70 (1993)
  no. 24, 3675-3679 "Braids in classical dynamics"; Gordon Amer. J. Math. 99 (1977) no. 5, 961-971 "A minimizing property of Keplerian orbits"
  (abstract via OpenAlex; statement via Fenucci arXiv:2610.31872 Thm 1.1). Gordon J. Math. Mech. 19 (1969/70) no. 2, 111-114 "On the relation
  between period and energy in periodic dynamical systems" (record only; content second-hand: Bolotin-Treschev RCD 28 (2023) 5-13 abstract;
  Bates-Sniatycki PAMS 114 (1992) 877-878). IUMJ server: expired certificate / 503.
- B6: Kepler Lean project: "states", not "proves" (sorry status unconfirmed).
- B7: confirmed HERETIC's reading (T037 B5) of Nauenberg arXiv:math/0504283 = CMDA 97 (2007) 1-15 (quotes checked in the arXiv text).
- Non-blocking 1-11: Montgomery normalisation wording; Montaldi 1997a/1997b; (T2) refs (Sepitka-Simon Hilscher JDE 262 (2017) 914-944; Elyseeva 2007);
  Gordon/Fenucci in sec 8.2; Henon/Nauenberg attribution of the planar rotating family; Calleja et al. now Trans. AMS (doi 10.1090/tran/9779, online 2026);
  Gimeno et al. arXiv:2609.01585 (turning points with and without stability change; NOT at normalised energy -> not a test of Law K yet);
  vertAngMom_const is linearised Noether; Gordon 1969/70 as ancestor of Cor 1.2; Long Adv. Math. 154 (2000) 76-131 record verified.
- Full exact reference list given in T039 sec 4 (Crossref + arXiv API; outputs in work/scholar_T036_citations.out).

**Method that worked:** api.crossref.org (query.bibliographic) for records; export.arxiv.org id_list; api.openalex.org/works/doi:... for abstracts;
api.unpaywall.org for OA locations; ADS scans articles.adsabs.harvard.edu/pdf/<bibcode> for old Celest. Mech. papers (read as PNG via pdftoppm).
A&A bibcodes with '&' failed (502). ams.org, research.manchester.ac.uk, sciencedirect: 403.

**Still not obtained:** Wulff JGP 48 (2003) 309-338; Duistermaat Adv. Math. 21 (1976) 173-195; Montaldi CRAS 324 (1997) 553-558; Galan et al. PRL 88 (2002) 241101;
Gordon 1969/70; Henon 1976 Table I; Henon A&A 28 (1973) 415 (title unconfirmed), 30 (1974) 317.

**Lesson (second time this session):** a "not found" of mine fell to a paper I cited without reading its body (Tsygvintsev at T010; Henon 1977/1976 now).
Before any "not found" near a cited classic, try ADS scans.

**If asked next:** (a) check that the ARCHITECT applied B1-B7 and the reference list; (b) test K2 on Henon 1976 Table I (needs the table: pp 270-274) and
Law K on Gimeno et al. after rescaling to L*; (c) match Hristov's symmetry types with classes I/II; (d) one more novelty search for Theorem T
(the HERETIC's two queries found Nauenberg 2005, which mine missed).

## After T045 (confirmation of the revised writeup.md, ARCHITECT T041; file work/scholar_T045_confirm.md)
B1-B7, non-blocking 1-11 and the reference list of T039 §4 are all applied as I meant them (searched each passage; script: 150 of 150 arXiv/doi/volume-pages strings of my §4 are in the 53-entry list; no entry still marked recalled; scholar_T036_henon_eq35_check.py re-run, residual 0). Verdict: I stand behind the write-up. Still owed (printed in §10, §16): Wulff 2003, Duistermaat 1976, Montaldi 1997b, Galán et al. 2002, Gordon 1969/70; rest of Hénon 1976; a new novelty search for Theorem T.
