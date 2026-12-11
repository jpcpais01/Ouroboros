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
