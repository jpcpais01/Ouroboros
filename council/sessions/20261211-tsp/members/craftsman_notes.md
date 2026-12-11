# CRAFTSMAN private notes · session 20261211-tsp

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After T005 (my opening idea turn) — 2026-12-11
I have NOT yet read T002 (SCHOLAR), T003 (VISIONARY), T004 (ARCHITECT) or later idea turns: read them first next time.

### What I put on the table (T005)
- Lemma 1 (crossing form, proven, likely folklore): gap(x)<=rho iff for every laminar L of tight sets there is a distribution on
  connected Eulerian spanning multigraphs F in supp(x) with E|F∩δ(S)| <= 2rho for all S in L. c = sum_S w_S δ(S) on supp(x), LP = 2 sum w.
- (b) "Christofides is universal": min_T[c(T)+join_c(T)] = OPT(c), concave in c, Sion => a tree distribution mu_x with ratio gap(x).
- (c) parity + detour: |J∩δS| = [S odd] + d_S. Wolsey = "E d_S <= P[S even]". Parity floor P[S even] >= 1/e (SR, sum of Bernoullis; BELIEVED, not written out).
- Conjecture D(theta): for max entropy, joins exist with E|J∩δS| <= 1 - theta*P[S even] for all tight S simultaneously.
  => rho_ME <= 3/2 - theta/(2e). theta<=1/3 forced by the envelope (k->inf). D(1/3) => 1.4387; D(0.055) => 1.49.
  theta=1/2 is FALSE (envelope k=4: D_1/2=+0.009; k=5: +0.037).
- Sub-problem NW (single level, L = singletons, c_uv = pi_u+pi_v on supp x): E deg_J(v) <= 1 - theta P[deg_T(v) even].

### Data (work/craftsman_T005_ratio_machine.py, work/craftsman_T005_conjD.py; Kelley LP, tol 1e-7)
gap / rho_ME: K5 1/1.1040; octa 1/1.1354; prism 10/9 / 1.1497; C7^2 1/1.1496; C8^2 1/1.1663; K44 1/1.2148 (311/256);
cube+1-matching (=ring4=sq2) 1/1.2058; envelope k=3 7/6 / 1.2058; ring5 1.0857/1.2059.
theta*: K5 1.0; octa .95; C7^2 .961; prism .793; K44 .732; ring4 .697; env3 .550; env4 .488; env5 .453.
Usage: python3 craftsman_T005_ratio_machine.py K5 octa env2 env3 C7 C8 K44 ring3 ring4 ring5 sq2 ; conjD.py K5 ... env5.
Limits: gap pricing brute force (n<=10); joins brute-force matching (n<=15 slow, env5 took ~4 min).

### Doubts / to check
- My statement "theta<=1/3 proven" relies on OPT≈4k for unit-cost envelope (classical) and P_even->1 on path vertices. Fine, but finite-k values differ.
- JKW k-donut (arXiv 2311.01950 Def 2-3: 4k+2 vertices, rungs 1/2, ring edges alternate 1 and 1/2, w0,w1 special) — I did NOT run it;
  my "ring"/"squares" instances are relatives. The claim theta*(donut)<=1/2 is a back-of-envelope reading (P_even->1/2 believed).
- Per-cut numbers "E|F∩δS|/2" printed by the machine depend on tie-breaking of joins; only the max/LP value is meaningful.
- Is Conjecture D even the right form for non-tight-laminar w? I test with w on ALL tight sets (stronger than laminar).
- web search: node-weighted TSP below 3/2 only for cubic-type (7/5, thesis on core.ac.uk; Haddadan-Newman-Ravi 1707.05387). A listing
  arXiv 2607.01536 claims "max entropy is 10/7 for half-integral cycle cut instances" — unverified, tell SCHOLAR.

### Next steps (if council agrees)
1. Enumerate all 4-regular 4-edge-connected multigraphs n<=9/10 (+ Benoit-Boyd extreme points): max rho_ME(n), min theta*(n).
2. Add min over ALL tree distributions with marginals x (and over lambda-uniform) -> how much of the tax is max entropy's own.
3. Extract the join rule from LP optima on the envelope; formulate the local (per H_S) lemma. Speed: rewrite join in C or bitmask DP.
4. Lean candidates: Lemma 1's easy direction (cost = sum w_S * crossings), x/2 in T-join polytope.
