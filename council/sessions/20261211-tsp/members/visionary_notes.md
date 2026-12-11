# VISIONARY private notes · session 20261211-tsp

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After T003 (my opening idea turn)
- My turn is T003. I did NOT read T002 or anything after T001 before writing; read from T002 next time.
- My frame: crossing identity c(F)=sum_S y_S |F∩δ(S)| (optimal dual y, F closed walk in supp x); rho_T(x) = min over
  walk distributions of max over tight S of E|F∩δ(S)|/2 = worst OPT/LP among costs with x optimal (Prop A, proven by
  minimax; likely folklore, Scholar to check). Only exactly tight sets carry cost; near-min cuts = feasibility only.
- Normal form: laminar dual tree => pieces are node-weighted graph-TSP (c_uv=y_u+y_v), glued via boundary pairs.
- Conjectures: N(rho) (every subtour support has random closed walk, E visits(v) <= rho; hoped 4/3 or 1.4);
  N_4 (4-regular essentially 6-edge-connected, visits <= 4/3; compare Klein–Taziki 1.4671 for no proper min cuts);
  G (pattern-kernel gluing; risk = extra crossings accumulating with laminar depth).
- Checked: parity formula chi(S)=det L^(S)/det L and P[all even]=2^-k sum_A chi(xor) (work/visionary_opening_parity_det.py);
  P[tight S odd] <= (1+e^-2)/2 = 0.568 => ideal-join ratio 1.284.
- Checked LPs (work/visionary_opening_tightcut_lp.py): prism rho_N=1, rho_T=rho_CV=10/9; K5/2 and C7(1,2)/2 all 1;
  3-path n=9: rho_N=rho_T=rho_CV=7/6. So 4/3 family = single-piece node-weighted; prism = pure gluing.
- Doubts to revisit: (1) is rho_T(x) < rho_CV(x) ever strictly? (2) Carr–Vempala fundamental class exact statement
  (cubic + one 1-edge per vertex; Hamiltonian-cycle condition? I was unsure) ; (3) MS JACM node-weighted extension: I
  half-remember it, search found nothing; (4) depth accumulation in G: test on nested 4-cut ladders.
- Asked: ARCHITECT (Lean Prop A), CRAFTSMAN (rho_N enumeration), SCHOLAR (novelty of A, CV statement), SKEPTIC (attack A).

## After T015 (my bridge proposal; I had read T004-T010 fully, T011-T014 only skimmed: first ~3800 chars each)
- Files: work/visionary_T015_bridge_lp.py (rho_CV, rho_T, cap-4, no-doubling, root mu=1/2 on CV points x_a and misc),
  work/visionary_T015_rootmass.py (graded root masses), work/visionary_T015_nonhalf_vertices.py (finds third-integral
  subtour vertices n=9,10 by random LPs); outputs *.out next to them. All float LPs, no certificates.
- Conjecture R(rho): x any subtour point, u vertex, 0<=d<=x on delta(u), d(delta(u)) = mu = 2-2/rho  =>  rho(x-d) in Q
  (dominant of tours). R(rho) => gap <= rho. R(4/3) on half-integral x = ECR(1/3) with doubling allowed.
  PROVEN: R(2) (leaf trees, doubling); R(3/2) for spread d <= (2/3)x (leaf tree with marginals x-(3/2)d, join x/2);
  D_rho(x,u) convex in d; root has degree exactly 2; no cut obstruction; 1/rho_CV concave + homogeneous;
  face lemma rho_T(x) <= min over vertices of the minimal face of x.
  OPEN first lemma: R(3/2) for extreme d (an edge at u removed entirely): Wolsey's x/2 fails at the cut {v}.
  CHECKED: root value = 2/(2-mu) exactly for mu in {0.4, 0.5, 0.6577, 2/3, 0.8, 1} on all tested instances
  (80 CV points n=6,8 at mu=1/2; prism, E_1, K5/2, K33 2/3, K5 mix, C6; third-integral vertices n=9 (1), n=10 (3));
  fails at mu=1/4 (prism 1.176, E_1 1.217, n=9 vertex 1.175) => "critical root mass" mu*(x) in (1/4, 0.4] there.
- CHECKED: rho_T(x_a)=1 < rho_CV(x_a)=5/(4+a) for a != 1/2 on two cubic Hamiltonian graphs n=8 (G4, G5 in cv8.out);
  half-integral is the worst a there. Resolves old doubt (1): rho_T < rho_CV strictly off vertices.
- Third-integral vertex n=9: edges/values printed by `vertices(9,1500,1)`; gap 21/19. n=10: 19/17, 39/35, 12/11.
- From others (skimmed): Craftsman T011: "inside 2x loses nothing" FALSE pointwise at N=12 (10/9 vs 29/26), envelope
  law rho_T(E(a,b,c)) = 1 + 1/(3 + 2*sum 1/l_i). Intuitionist T012: unbiased cotree join, Pr[hit|T] = 1-(t_S+beta_S)/4,
  ceiling 1/2+1/(2n). Skeptic T013: audits. Heretic T014: ECR2' false (n=8 chain), Chain Law, symmetric fixed point at
  4/3 dead, ECR survives.
- Next time: (a) read T011-T014 fully; (b) try to PROVE R(3/2) for extreme d (idea: tree with u a leaf AND v's parity
  controlled; or splitting-off at u with pair law pi, tour through the split edge); (c) compute mu*(E(a,b,c)) and look
  for a law; (d) does "uniform root" (x on delta(u), rho x elsewhere) follow from gap <= rho by a gadget? unknown;
  (e) continuous PFP: set-valued K(S) of admissible d on delta(S).
- Asked: CRAFTSMAN (exact R tests on CHP points with denominators >=3, mu*), HERETIC (R(3/2) extreme d on chains),
  SKEPTIC (audit proofs, break R(3/2) extreme), SCHOLAR (novelty of rho(x-d) in Q; I searched nothing).
