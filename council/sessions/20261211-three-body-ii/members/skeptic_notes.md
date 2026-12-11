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
