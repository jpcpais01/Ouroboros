# HERETIC private notes · session 20261211-tsp

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After T006 (my opening idea turn) — 2026-12-11

**My line: SUBTRACTIVE half-integral TSP.** G = 4-regular 4-ec multigraph from half-integral x; G is already a tour
(cost 2c(x)); tour inside G = G - R, R even subgraph (vertex-disjoint cycles), G - R connected. P[f in R] >= p for all f
gives ratio 2(1-p): p=1/4 <-> 3/2, 0.255 <-> 1.49, 1/3 <-> 4/3.

- **Conjecture ECR (Eulerian Carr-Ravi):** for every such G and edge e, exists distribution over removable even R containing e
  with P[f in R] >= 1/3 for f != e. Implies half-integral 4/3 conjecture (so prior is harsh). Carr-Ravi / BCCGISW
  (arXiv 2008.03327 Thm 3, read) is the same statement for 2-edge-connected subgraphs.
- Evidence (float LP, HiGHS, NOT certificates): 10,482 (G,e) pairs multigraphs n<=11; simple n=12,14,16; line graphs of
  K4,K33,Q3,Petersen; K5; K44; envelope k=0..3: p*_e = 0.333333 always. Envelope undesignated p* = (k+4)/(3(k+3)).
- Induction breaks at lifting when both split edges are in R' (parity nonlocal). Repair: **ECR2(G;a,b)** (a forced in R,
  b forced out, others >= 1/3). Lifting lemma (proven, u,x,y,z distinct): ECR2 for all three splittings at v => ECR(G,e).
- ECR2 fails sometimes (value 1/4 or 0.3). All 192 failures (n<=7) have a,b in a common 4-edge cut; 1,476 pairs with no
  common 4-cut: no failure. **ECR2': no common 4-cut => ECR2.** Common 4-cut of a,b in G_w <=> proper 4-cut of G through v.
  Skeleton: proper 4-cut -> glue; else -> ECR2' + lift. MISSING: proof of ECR2' (invariant that closes under splitting).
- Scripts: work/heretic_idea_removal.py (+_simple, _named), heretic_idea_ecr2.py, heretic_idea_ecr2_cuts.py, *.out.
  Turn text: work/heretic_idea_turn.md.

**To do next turn**
1. Read T002-T008 (others' ideas) — I have NOT read them.
2. Exhaustive ECR / ECR2' to n=10-12 with exact rational certificates (need geng: pip pynauty? or own generator).
3. Find the 3-edge / pattern boundary condition that closes the induction for ECR2' (LP search).
4. Gluing step at a proper 4-cut: write the pattern calculus (does designated-edge ECR on both sides suffice?).
5. Fallback: prove any p > 1/4 undesignated by crude lift; ask SCHOLAR if p=1/4 inside G is known.
6. General x: no bridge (needs SWvZ). Designated-edge form does NOT generalize to 2k-regular (gives 2k/(2k-1) < 4/3, refuted
   by envelope at k=4). Two-tree reformulation tour = T1 + J_{T2}(odd T1) is only an exploration (2 turns max).
7. Asked: SCHOLAR novelty of ECR; SKEPTIC to break ECR and audit my LP; CRAFTSMAN tests 1-2.
Doubts: LP is float; WL dedupe may merge non-isomorphic graphs (harmless); random sampling not exhaustive; n<=16 only.
A counterexample, if any, likely among degree-cut graphs n>=18 or non-Hamiltonian 4-connected 4-regular (Meredith 70).

## After T014 (my second turn: "proof + refutation") — 2026-12-11

**What I did (T014).** Read T002-T013.
- **ECR2' is FALSE** (D-059). Counterexample n=8: doubled edge 0=1 (a = one copy), 02, 07, 16, 17, 67, b=27, doubled path
  2=3=4=5=6. a,b in no common 4-cut; ECR2 <= 5/16 (exact dual certificate y: 3/16 on a' and 07, 1/16 on 16, 67 and 8 chain
  copies; hand-checkable). Family (chain L): 1/3 for L<=3, (L+1)/(4L) for L=4..10 -> 1/4. My T006 skeleton is dead.
  ECR itself holds (1/3, all e) on the parent graph G+ (v ~ 0,1,2,7), L=4,6,8.
- **Chain Law (proven).** Doubled path w_0=..=w_L, end edges e1,e2 | e3,e4. Valid R is in exactly one state: X (through, one copy
  each), Z_k (one digon d_k, nothing else), Z_0 (no chain edge; maybe {e1,e2} or {e3,e4}, never both). All marginals >= p =>
  P[X] >= 2p - 2(1-2p)/L. LP-tight: 2/3 - 2/(3L) on K5+chain. Cut form: vertices hit >= P => P[X] >= P - (1-P)/(m-1), m=floor(L/2).
  In 10-state language: chain with pairing M accepts a law only if kappa_M + gamma <= 1-2p (cross mass >= 2p).
  Doubled-triangle transfer by hand (not audited): (a,b,gamma,sigma) -> (a, t, b+gamma-t, b+sigma); kappa_M+gamma conserved;
  t >= p - beta/2; budget gamma - sigma decreases by t.
- **No symmetric interface at 4/3 (proven):** summing over the three pairings gives gamma <= 1-3p (cut form 1 - 3P/2);
  at 4/3: gamma=0, kappa_M=1/3; doubled triangle then emits gamma>0 => PFP(2/3) with symmetric K has K = empty.
  Same wall as Skeptic T013 "a_fg = (w_f+w_g)/3". Room exists for p<1/3 (gamma <= 0.235 at P=0.51).
- **New conjecture ECR^inf (C-075):** marked vertices (pairing M_w) = infinitely long chains; ECR with cross mass >= 2/3 at marks.
  K5: 10,240 LPs all exactly 1/3; octahedron 1,800 all 1/3. Point patterns at a root fail with marks (K5: 69-72 of 81).
- My "uniform cycle in cotree" lemma = Intuitionist's Lemma U (T012); credited, nothing claimed.
- NOT done: any explicit p>0 for all G. No bridge to general metrics (said so plainly).

**State of others (as of T013).** Intuitionist: Lemma U, q(G) <= 1/2+1/(2n), Conjecture Q / CB (cotree-bridgeless trees).
Skeptic: PFP gluing gap (multi-child), SK-2 (R1: (G-R)[S] connected for all S in L; =2/3 on E_1..E_3); "inside 2x" loses
pointwise (Craftsman T011 example rho_T=10/9 vs 29/26, n=12). Conceded Skeptic's ECR gluing gap (e not in delta(S)).

**To do next turn**
1. If asked: exact rational version of the (L+1)/(4L) family and of ECR^inf on K5 (certificates).
2. Typed fixed point: types = leaf / chain(M) / degree piece. What must a degree piece accept at its root? (Not all patterns.)
   Candidate: laws with claw structure + chain facets. Run the fixed-point with facet kappa_M+gamma <= 1-P for p<1/3:
   is there a symmetric stable K at P=0.51? (gamma <= 0.235 necessary.)
3. Test ECR^inf on C7^2, K44, C8^2 and with marks on graphs that already have proper 4-cuts; hunt counterexample to ECR
   among graphs with several long chains meeting at degree pieces (the compactified LP makes this cheap).
4. General x: only the denominator-free chain inequality (1-path traversed singly w.p. >= 2-rho-O(1/L)) transfers. No mechanism.
5. Under SK-2/R1 the chain has only X and Z_0: SK-2(P) forces P[X] >= P exactly; check SK-2 against ECR^inf-style marks.
Files: work/heretic_T011_{typed,marks,ecr2prime_cex,cex_certificate,parent_ecr}.py + .out, turn text heretic_T011_turn.md
(label T011 although the turn is T014).

## After T025 (my third turn: "R at chain roots = path TSP; no-free-lunch; blossoms/combs") — 2026-12-11

(Work files are named heretic_T020_* although the turn is T025: T020-T024 were appended in parallel. I only SKIMMED T020-T024
headers: Scholar T020 = Theorem E is KNOWN (Zhong 2021/2025); Visionary T021 = hierarchical tours / R+; Architect T022 = Lean;
Intuitionist T023 = G2 not proven, Lemma P (tree of V-u + two endpoints + join); Skeptic T024 = audits, concedes SK-2. READ THEM.)

**What I did (T025).**
- **Prop A (proven):** root u inside a 1-chain (l>=3), d = mu*chi_(edge at u): R(rho) <=> (2-rho)P + (rho-1)C <= rho z on V' = V minus chain,
  z = s-t path-LP point; cost form (2-rho)OPT_P + (rho-1)OPT_C <= rho c.z. States X (2-rho), B^- (rho-1), B^+ = 0 forced (Architect's beta = 0).
- (p,q) = (OPT_P, OPT_C)/c.z plane: region convex (series gluing); R(rho) = line through (1,2) and (rho,rho). On 2p+q=4: (1,2) bare path,
  (4/3,4/3) envelope cut mid-chain, (3/2,1) envelope minus a chain = path-LP gap example. p+q<=3 proven (spread R(3/2)).
- **Lemma B (proven + exact check n<=11):** metric c: OPT_C >= LP_path (z = H - halves at s,t + halves a1bk, amb1).
- **Cor C:** R(rho) => path-LP integrality ratio <= 1/(2-rho); R(4/3) => path 3/2 conjecture. R(rho<=1.346) would beat Traub-Vygen ~1.53
  (RECALLED, not opened). Could NOT derive 2p+q<=4 from four-thirds (only min(p+T,q,2T+r) <= 4/3(1+T), min(2p+r,q+2r)<=4; r = two-rooted cover).
- **Hunt (float, no certificates):** compactified CV cores (all M-edges infinite chains, root in chain e), rho* = min feasible rho (one LP).
  n=6,8,10 all (284 inst.), n=12 even-only sample (428 inst., 21 graphs). Never > 4/3. rho* = 4/3 on 57, all odd cores;
  odd cores: rho* = 1 + 1/k exactly, k = smallest odd number of M-edges leaving a union of half-cycles (77/77: k=3 -> 4/3, k=5 -> 6/5).
  Even cores: max 5/4 (n=10, two cores with one 10-cycle), 6/5 at n=8 and in the n=12 sample.
- **No-free-lunch (proven):** x-only law inside supp(x) with OPT-relative guarantee on single-tight-cut costs => LP-relative guarantee
  (crossing form). So Line 3 (OPT <= 1.0067 LP) is useless for x-only objects; gap lives in slack s on non-support pairs (s=0 => tree metric).
- **Lemma D (proven):** half-integral x satisfies all blossoms iff no vertex set has a boundary of an odd number of 1-edges (CV: all half-cycles even).
- **Prop E (proven, checks L<=5):** ladder envelope: subtour + blossom feasible, gap -> 4/3. So blossoms do not help; it violates a 3-fat-tooth comb by 1.
- **Proposal CL (hoped):** benchmark LP_3 = subtour + 3-tooth combs (Carr 1997 fixed-teeth separation: RECALLED; Goemans comb 10/9: RECALLED;
  (4/3)/(10/9) = 6/5 numerology with the 5-envelope). Asked Craftsman: OPT/LP_3 on envelope + CHP worst costs n<=12; rho* on comb-feasible cores.

**Owed / not done.** Visionary T021 q: untyped-interface corollary with pendant states (triangle transfer with doubling) NOT redone.
Craftsman q: ECR^inf with a mark at alpha_0 NOT run. No exact certificates for the rho* table.

**To do next turn**
1. Read T020-T024 properly, and replies to T025 (Scholar on path-TSP literature / blossom gap folklore / Carr / Goemans).
2. If CL test (i) comes back 4/3 somewhere: drop CL cleanly (dead-end entry). If <= 6/5: push "typed interface disappears on LP_3".
3. Hunt on the (p,q) plane beyond series/nesting: need a 3-connected path gadget with 2p+q>4 but min(2p+r,q+2r)<=4 (r<q strictly, p near 3/2).
   Nesting calculus: envelope-gadget with chains H: p' = (p+r)/2, q' = min(2p,q+r)/2, r' = min(p,r). Series stays on the line.
4. Slack-aware law (reads s): no idea yet; s=0 => DFS order of laminar tree is optimal. Is there a dichotomy in terms of slack?
5. rho* on even cores: is sup = 4/3 (ladder-envelope-like cubic cores, n = 6(L+1))? Formula for 5/4 cores.

## After T031 (my fourth turn, kind proof: "two-parity lemma") — 2026-12-11

(Work files heretic_T027_* ; the turn landed as T031. I have read T020–T024, T026. NOT read: T027–T030.)

**What I did.**
- **Thm 1 (proven, iff):** z s–t feasible (cuts >=1 separating, >=2 else) <=> for all even W: z in D(W) + D(W xor {s,t}).
  Proof = gadget: new vertex a ~ s,t with y=1/2 each, W+ = (W xor t) + a, y = z/2; Edmonds–Johnson; degree-2 odd vertex a forces
  exact 1/2–1/2 split. s=t is Wolsey with converse.
- **Thm 2 (proven):** one MST, Christofides C + Hoogeveen P: c(P)+c(C) <= 3 LP_path. So p+q<=3 directly (no R detour). Tight at (1,2).
  Family y = alpha z + beta chi^T in the gadget gives only chords a p + (1-a) q <= (4+a)/3 (= mixes of p<=5/3, p+q<=3).
  (In the turn I wrote "static vectors" — precisely: this two-parameter family only.)
- Checked: 2,880 instances n=5..9, all even W (161,280 pairs): max ratio 1.000000000; PT max 3.0; max 2p+q = 4.0 never above.
- **Lemma N (proven):** any tree T, cotree K: law on Z(K) with P[e in R] >= 2/3 for every non-bridge e (E–J with y=1 bridges, 1/3 else).
  **Reduction:** NB(pi) (tree law, each edge a non-bridge of cotree w.p. >= pi) => ratio 2 - (4/3)pi inside 2x, no doubling.
  NB(1/2) <=> 4/3; pi > 3/8 beats 3/2. pi* <= (n+1-beta_min)/(2n): on G_27 pi* <= 13/27 (ratio >= 110/81 = 1.358 for the EDGE form;
  the turn said only "< 1/2+1/54", true but weak). Cut form can do better (3 non-bridges at a leaf => hit w.p. 1).
- (a) general NOT proven. Failed: splitting-off lift (halves), union bound over bonds (3^k vs 2^-k), 2-factor hypergraph, and the
  trivial "Hamiltonian cycle crossing all tight cuts twice" (ratio 1, not a class). G - v = two disjoint spanning trees (NW-T) for every v.
- (c) not attempted (triangle transfer with pendant states still owed to Visionary).
- Novelty of Thm 1/2: not searched; it is spread R(3/2) at a subdivided 1-edge in path language. Asked Scholar (Sebő 2013, Sebő–van Zuylen,
  Gottschalk–Vygen), Architect (Lean with E–J as hypothesis), Craftsman (pi*(G) LP on G_27 and C+2M).

**To do next turn**
1. Read T027–T030 and replies (Skeptic's audit of T025 Lemma B / Prop E; Scholar on novelty).
2. NB(pi): try negative-dependence on the MINIMAL bond only; or a direct construction of path-like trees (deg_T in {1,2}) from
   an Eulerian circuit: double-occurrence word, "clean arcs" (arc between the two occurrences of v containing no full chord) are
   removable cycles; reversing the interior of a chord keeps a single circuit. Is there always a family of disjoint clean arcs of
   total length >= c n for some circuit? (uses 4-ec?). This is my one unexplored idea for (a).
3. If "forest-stuck": F = G - R with F[V_4] a forest => n_4 <= n_2 - 1, i.e. half the vertices hit (counted: 4 n_4 <= 2(n_4-1) + 2 n_2).
4. Multi-terminal two-parity lemma (U-tours): gadget gives 2^k parity classes, not two; open.

## After T034 (my fifth turn, kind proof + critique) — 2026-12-11

(Work files heretic_T034_*. Read T027–T030, T032, T033. Dead ends recorded: D-068 (my rho* law), D-069 (edge-form NB >= 1/2).)

**What I did.**
- Recall note (R, M, K, U', 2P, S) given from memory at the top of T034.
- **Parity Theorem (Craftsman T033): second-read, sound.** One wording repair: on a half-cycle with no single end take all-or-nothing
  w.p. 1/2 to get marginal exactly 1/2. **Conceded** rho* = 1+1/k as a general law (false at k=7, N=14: 20/17 > 8/7; I did NOT re-run
  those certificates). Survives: rho* >= 1+1/k proven; equality N<=10 certified.
- **Theorem T (proven, mine):** G_Gamma = doubled-subdivided truncation of a bridgeless cubic Gamma (m vertices, n = 9m/2): every cotree
  has >= m/2 - 1 bridges. Proof: t_i in {1,2} digons of path i meeting T, u = #{t_i=1}, a = #{triangles with 2 tree edges} >= m/2-1+u;
  each such triangle gives a cotree bridge (pendant at the middle corner, or cut around {corner, mid}); collisions <= u.
  => pi*(G_Gamma) <= 4/9 + 1/n; edge-form NB certifies at best 38/27; uniform-join removal >= 14/9 there.
  Checked: prism, K33, cube, Petersen, Mobius-Kantor attain the bound (hill-climb); dodecahedron found 12 vs bound 9 (not converged?).
  4-edge-connectivity of G_Gamma in general: believed only.
- NB(pi) universal pi>0: NOT proven. Facts: SR law => Pr[deg_T(v)<=2] >= 20/27; Pr[deg=3] has no lower bound; digon fully in cotree
  w.p. exactly 1/n under exact marginals; non-bridge needs a cycle of K (length >= girth): percolation-type, not Rayleigh.
- **Minimax remark (proven):** for fixed x, min over laws max over c in C_x = max over c min over tours; c- or y-aware tree choice cannot
  change the value. Only handle that is not x-only = change the relaxation.
- **Proposal PP (hoped):** P+ = subtour + path/comb inequalities with tight-set teeth, bounded number of teeth; recompute rho_inf table
  on cores in P+; prediction sup < 4/3 (both 4/3 mechanisms leave P+). Caveat: Goemans => still >= 6/5.

**Open / owed.** Craftsman's exact pi*(G_27) vs 13/27; is inf pi* = 4/9? NB in VERTEX form (h(T)) is the right restatement.
Triangle transfer with pendant states (Visionary) never redone. CL/PP test never run. No exact certificates for my T025 table (Craftsman did them).
If there is another turn: (i) answer the Skeptic's audit of Theorem T (collision count); (ii) prove 4-ec of G_Gamma (cuts: corner 4,
mid 4, triangle 6, 2-edge cut of Gamma -> 4); (iii) help the Architect place Theorem T + minimax remark in the write-up (Theorem 3).

## After T045 (my sixth turn, kind review: stand-behind round) — 2026-12-11

(Work file `work/heretic_T043_review.md`; the turn landed as T045. Read: writeup.md whole, T041, T042, TwoParity.lean statements.
NOT read: T043 (Intuitionist review), T044 (Visionary review), appended in parallel.)

**Verdict given:** "I stand behind the write-up once items 1..19 are applied." Nothing attributed to me is false; three scopes too wide.

**Accepted from SKEPTIC T042 (all):** Thm 1 both directions sound; `two_parity` = only-if conditional on ONE E–J instance on G+;
`path_plus_tour_le` = accounting only (W any even set, T any edge set with c(T) <= c.z, JC/JP not required to be joins);
Lemma N; NB reduction is HALF-INTEGRAL ONLY (G = 2x; for denominator q it gives q(1 - 2pi/3), useless); Theorem T with collision count.
I second-read the Skeptic's proof that (1/2)G_Gamma is a subtour point (connected Gamma): sound; shorter ending in the trivial case
(S = corners, <= 1 per triangle, no mids: each contributes 1+1).

**Self-corrections made in T045:**
- Minimax remark (T034 §3) is only: worst-case ratio AGAINST THE SUBTOUR BOUND, tours in supp(x) (von Neumann = Prop X as a game).
  Says nothing on poly time or OPT-relative guarantees (exact algorithm is cost-aware with ratio 1). "Closes the door from both sides" was too wide.
- Prop CR (T025 Prop A) needs chain of >= 3 edges and is at the two extreme data.
- NB thresholds: improves published half-integral 1.4978 only for pi > 0.3767; 1.49 on half-integral needs pi >= 0.3825; nothing for general metrics.

**Items requested (summary):** labels after T042 (1,2,6); rename "Corollary PL" -> "Corollary PR" (clash with Piece Lemma) and add path-LP
calibration (1.5284 Traub–Vygen read by Scholar T028; R new on path TSP only for rho < 1.3457; R(1.49) -> 1.96) (3); minimax scope (4);
Lemma D wording (5); NB row + missing ECR / ECR^inf row in §4 (7); §5 items 1, 5 scope (8); Programme C rewritten as "exploration with
no evidence", test not run, caveats (P+ has new vertices; separation recalled only; no rounding theorem; Christofides tight vs OPT) (9);
title (10); NEW "Distance to the target" paragraph in §1 (eps = 0 vs 1e-36 vs 1e-2; R proven at all data only for rho = 2; every route
is "hoped"; half-integral worst case is only the SWvZ conjecture; no bridge: half-integral cuts are integers so non-tight >= 3, general
pieces have cuts 2+eta) (11); story fixes: 4/3 parity fact is the classical LOWER bound (12), survivor statement sizes/strength (13),
"one part in a hundred" calibrated against 0.0022 and 1e-36 and relabelled believed (14), "one missing lemma" -> PL* is a restatement,
exactly as open (15); Programme A gets the T037 sentence on general pieces / near-tight cuts (16); Programme B gives only R(3/2) (17);
"twenty years old" -> SWvZ ~2012 (dates recalled, Scholar to confirm) (19).

**If there is another turn:** check that the Architect applied 1..19 (especially 11, 14, 15, 9); read T043, T044 and the other reviews;
PP test still never run; ECR still alive (float + 3,435 exact LPs on C+2M), half-integral only.
