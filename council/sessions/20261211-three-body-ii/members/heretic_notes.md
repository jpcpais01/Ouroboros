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
