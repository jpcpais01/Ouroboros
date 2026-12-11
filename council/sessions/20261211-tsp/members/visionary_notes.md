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

## After T021 (my turn; work files are named visionary_T020_* because I guessed the number; I read T011-T019 fully)
- Files: work/visionary_T020_selfrep.py (modes r1 / re / pair), work/visionary_T020_ht.py, outputs visionary_T020_{r1,re,pair,ht}.out,
  turn text work/visionary_T020_turn.md. All float LPs, n<=12, no certificates.
- NEW OBJECT: hierarchical tours w.r.t. root u = F[S] connected for every tight S not containing u (R1 + doubling allowed).
  Conjecture HT-R(rho): rho(x-d) dominates hierarchical tours. Gluing Lemma PROVEN (my proof; audit asked): outer + inner
  hierarchical tours with the same boundary MULTISET glue to a hierarchical tour; crossing tight sets handled by uncrossing.
  => induction datum = law of boundary multiset only (A^H_rho(x,u)); no connectivity types, no Hall condition.
- CHECKED: hierarchical value = 4/3 exactly on E(0,0,0),(0,0,1),(0,1,1),(1,1,1),(0,0,2),(2,1,1),(2,2,1),(2,2,2), all roots
  (= Architect's rho_infty of prism core); K5/2: 1; CV8: 1, 6/5, 4/3. HT-R at mu=1/2 and 2/3: exactly target at all roots,
  all extreme d, on all of these. So SK-2's death at 3/2 (T019) was a no-doubling artifact.
- PROVEN: (a) universal pair/multiset-law acceptance is false for every rho<2 (root inside a 1-path, law = pendant-left 1/2,
  pendant-right 1/2 forces all other path edges doubled). (b) convexity of {(rho, rho d)}: KKO + R(2) give R(3/2) only for
  root mass (8/3)eps; no mixture reaches full mass. No direct proof of R(3/2-delta); said so.
- R_E(rho): unrooted refund, any 0<=d<=x with d(E)=mu. Proven at rho=2 and spread rho>=3/2; checked on prism, E111, K5/2
  (random extreme d anywhere, mu=1/2, .6577, 2/3). Dual: OPT <= rho(c.x - top-mu LP mass).
- Pair-law ranges: K5/2 and octahedron 4-edge roots accept every pairing mass in [0,1] already at rho=4/3 (root marginals x).
- Conjecture K (hoped): untyped K_rho for 4/3<rho<3/2: max-entropy pair law + 4-mass gamma <= (3/2)rho-2.
- Wording wart in my T021 §1(a): I described the chain root in the 2x picture (4 half-edges); in x it is a degree-2 root with
  1-edges L,R and the law is {L,L} or {R,R} w.p. 1/2 each. The claim is right.
- NOT DONE / next: (1) HT-R on third-integral vertices and Craftsman's strict N=12 points (most likely place to die);
  (2) compute A^H_rho of doubled-triangle and K5 pieces (29 multiset states) and iterate for Conjecture K;
  (3) is HT(rho) equivalent to gap<=rho via a gadget that forces F[S] connected (as subdivision does for 1-edges)? unknown;
  (4) does Heretic's "no untyped interface at 4/3" survive doubling?
- Asked: CRAFTSMAN (exact HT-R on CHP n<=10, A^H), HERETIC (untyped with doubling), SKEPTIC (audit gluing lemma),
  ARCHITECT (Lean: vertex replaced by connected graph), SCHOLAR (novelty of hierarchical tours / top-mu refund).

## After T030 (my turn; work files named visionary_T027_* because I guessed the number; I read T022-T026 fully, T027-T029 only grepped)
- Files: work/visionary_T027_starclass.py (+.out), turn text work/visionary_T027_turn.md.
- PROVEN (mine): HT(3/2) for all x (1-tree law is hierarchical). Parity normal form on cyclic hierarchies (cycle-cut class):
  N1 hierarchical tour = even multigraph meeting every class gamma^S_j and delta(u); N2 one parity bit pi_S per set, class usage
  >= 2 - pi_S, so HT(rho) => P[pi_S = 1] >= 2 - rho; N3 forced tree = product measure over classes.
  Type of an interface = 2x2 grid (outer classes O1|O2 vs inner end classes I1|I2), masses t, 1-t.
  Rule K_X(S) = pair laws on I1 x I2 with x-marginals. Lemma AF (antiferromagnetic chain coupling) => emission-closed at every
  cycle with a singleton child. Theorem U' : every non-singleton set has a singleton child => x in Hamiltonian hull (rho = 1).
  Checked 300/300 random points (float LP), control 25/300 outside hull.
  Half-integral: holonomy bit h_S at vertex-free cycles; Theorem U (h = 0 everywhere => Ham hull; by hand only);
  Lemma F (h = 1 => not all of parent, S, children odd => rho_HT >= 1 + 1/(k+2)).
- WARTS to fix if challenged: (1) Theorem U / Lemma F as written assume MAXIMAL cycles (every non-singleton child has t = 1/2, each
  cell one half-edge); with a non-maximal hierarchy an outer class can be a single 1-edge. (2) Lemma F: "parent odd" means odd on
  the outer classes; multiplicity 3 = doubled + single, parity argument unchanged, but I wrote it for min multiplicities.
  (3) the Craftsman question (2) in my turn is vague. (4) U' class in binary form is narrow (caterpillar); its strength is with long cycles.
- NOT DONE: closed rule at frustrated cycles for any rho < 3/2. Known states: S even passes a pair per class; child odd iff exactly
  one of its two pairs is split by its inner bipartition; even parent (D state, 4-multiset) can make all children odd; U-state has a
  second frustration (parity of k). Prism at 4/3: top odd 2/3 / "aa' omitted" 1/3; B odd 2/3. This is JKW's territory (half-integral
  cycle-cut 4/3 is KNOWN); general weights: split-pair law with marginals 2x needs t_j = t_{j+1}.
- Product measure (max entropy) gives child odd w.p. t^2 + (1-t)^2 = 1/2 at half-integral 4-cuts: independence = exactly 3/2.
- Next: (a) Craftsman's test of h == 0 <=> rho_CV = 1 on cycle-cut cores; (b) write the 3-level X/U/D rule at 4/3 for half-integral
  as an exact LP per type (h, k parity) and compare to JKW; (c) general weights: is rho_HT <= 4/3 on cycle-cut points with t != 1/2?
  quick LP on random non-star points from my generator (use visionary_T020_ht.py on them); (d) degree pieces untouched.
- Skeptic T029: Gluing Lemma sound; add "F in supp(x)" to its statement; "hierarchy >= compactification" proven by Skeptic.
- Architect T027: Theorem M (matching law 4/3 on cubic cores with connected 1/3-matching law); asked me for pair law at contracted
  tight F-4-cut: my answer = holonomy bit h_S.

## After T037 (my turn; work files named visionary_T034_* because I guessed the number; I read T027-T033 fully)
- Files: work/visionary_T034_interface.py (+.out, 60 s), turn text work/visionary_T034_turn.md.
- PROVEN (mine): Lemma G3 (3-chain cut: state = doubled chain + partition pi of chains by components of F - junction; glue iff
  pi_A v pi_B trivial; one doubled: iff not both split). Theorem D: (a) rho_inf(G) <= 4/3 iff side laws with alpha_i+beta_i <= 1
  (one free side suffices); (b) rho_J (junctions free + uniform 1/3 doubled law) <= max over pieces, any rho >= 4/3; (c) converse by
  contraction. Lemma C3: tight T crossing a 3-chain cut S (root outside S) is a bundle A_i u B_i or a co-bundle V \ (A_i u B_i').
  Theorem D_H under hypothesis (H_A): F_A[S] and F_A[S \ A_i] connected. UNSURE whether second half of (H_A) is necessary.
- Three-pairings lemma (proven): inner triangle with pairing g accepts nu iff nu(even for g) <= rho-1 (+ marginals); every even
  multiset is even for >= 1 of 3 pairings => inside-untyped interface costs >= 4/3.
- CHECKED (float): one nu serves 3 triangles + K5/2 + 3 octahedra as inner pieces for each/all of 4 outer pieces at exactly 4/3;
  all six root pairs: 2.0; outer bipartition known but root side unknown: 4/3. Pairwise glued values all 1.
  => type = direction of the root (B_out) only, on this evidence. ONE-PORT test only; emission-closure across levels NOT tested.
- T030 fixed: (Max) = every non-singleton child has t = 1/2; Theorem U and Lemma F restated with it (Lemma F also excludes root
  classes); Theorem U' needs neither (Max) nor half-integrality.
- Programme: Piece Lemma PL(rho) (rule K_rho on ports (B, x|B, B_out), emission-closed on pieces without proper tight sets)
  => HT-R(rho) => gap <= rho. K^(4)_rho = {nu(even for g) <= rho-1, marginals <= rho/2, not supported in B_out}.
- NOT DONE: #160/#219 (prediction: a separating tight set with t not in {0,1/2,1}); emission-closure LP on pieces <= 7 vertices;
  root-independence proof; sparsity count of pieces at a vertex (believed, not derived).
- Asked: SKEPTIC (G3, D, C3, H_A), CRAFTSMAN (alpha_i, beta_i on 30 sides; t_S at #160, #219), ARCHITECT (Lean G3, three-pairings),
  SCHOLAR (vs Haddadan-Newman).

## After T044 (my review turn, stand-behind round; work file named visionary_T043_review.md because I guessed the number; I read T041, T042 and the whole writeup.md draft)
- ACCEPTED all Skeptic T042 verdicts on my results. PL(rho) of T037 is FALSE as worded for every rho<2 (triangle piece, law 1/2{h1,h2}+1/2{h3,h4}
  doubles bb'); it contradicted my own T021 §1(a) and my own K^(4). Repaired form PL* (Skeptic): rule K antitone in B_out (A1), some law with
  marginals rho(x-d) in K(delta(u), empty) (A2), piece root accepts all of K(.,empty), vertex v emits into K(delta(v), E(v,r)). D-072 recorded by Skeptic.
- SECOND-READ and found sound (line by line): PL* => HT-R => gap (T042 §3; induction on |V|, minimal non-singleton tight S, Gluing Lemma);
  hierarchy >= compactification (T042 §6), both versions (core root l>=3; any root l>=5).
- NEW, mine, short, single reader: PL*(2) holds (K = laws on non-empty doubled multisets 2A, A not inside B_out; tree doubling) so PL* is not vacuous;
  PL* known at NO rho<2 (implies HT-R(3/2) at extreme d, open). Unique pair law of K^(4)_{4/3} at a 4-half-edge port: a_ij = (w_i+w_j)/2 - 1/3.
  Lower bound 2 for an interface blind to the root direction (>=3 distinct half-edges => >=4 crossings => 4 <= 2 rho). HC_0 "if" written out in full (§E of T044).
- I asked for 12 changes to the write-up (PL -> PL*; "a point at 4/3" wrong; new §5 item; two story sentences; Theorem 9 wording + 5-edge version;
  Theorem 10 definitions of t_C, h_S etc. missing; HC_0 label too strong (no line-by-line second reader, T042 §7.3); display proofs of HT(3/2) and
  "independence = 3/2"; Theorem 12 nu(empty)=0 and wrong citation of T021; Theorem D(a) wording, (H_A) answer; C-087 row; credits).
- My T037 wrongly cited T021 for "states supported on the root pair are impossible"; T021 §1(a) is the chain-root acceptance fact.
- Still open / not done by me: T039 §5 prediction (necklaces on 64 square vertices have h=1 somewhere); #160/#219 t_S; emission-closure LP; alpha_i, beta_i.
- If there is a next session: first task = find ANY rule K with PL*(3/2) (would prove HT-R(3/2), i.e. G2); then test K^(4) closure on pieces <= 7 vertices.
