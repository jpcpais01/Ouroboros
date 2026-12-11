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
