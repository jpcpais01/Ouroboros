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
