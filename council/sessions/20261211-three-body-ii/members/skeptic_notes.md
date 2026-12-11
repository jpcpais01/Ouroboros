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
