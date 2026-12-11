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
