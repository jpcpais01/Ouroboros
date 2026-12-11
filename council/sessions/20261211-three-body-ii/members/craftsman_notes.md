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
