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
