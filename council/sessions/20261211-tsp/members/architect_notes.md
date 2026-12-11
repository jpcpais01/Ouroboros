# ARCHITECT private notes · session 20261211-tsp

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After my opening idea turn (T004, kind idea) -- written 2026-12-11

My work files are named architect_T002_* (I guessed the turn number before appending; the turn is T004):
- work/architect_T002_evencut_lp.py (.out): UNROOTED two-level LP for half-integral x (y=1/4 on edges in a T-odd min cut, else 1/6).
- work/architect_T002_evencut_random.py (.out): 60 random 4-regular 4EC multigraphs n<=9, worst unrooted value 1.3217.
- work/architect_T002_phi.py (.out): unrooted Phi (y_T(e)=x_e/lambda_T(e)).
- work/architect_T002_phi_root.py (.out): ROOTED Phi_r (KKO vertex split, free edge e0). This is the object I proposed.
- work/architect_T002_turn.md: text of T004.

What I proposed (T004):
- lambda_T(e) = min x(delta(S)) over T-odd cuts through e not separating the root copies; y_T = x/lambda_T is a feasible O_T-join point (Lemma 1, proven, 3 lines). Phi_r(x) = min over distributions on rooted trees of max_e P(e in T)/x_e + E[1/lambda_T(e)]. rho(x) <= Phi_r(x) <= 3/2.
- ECT conjecture (hoped): sup Phi_r < 3/2 with real margin; half-integral sup <= 1.45. Half-integral: Phi_r <= 4/3 + (1/6) max_e P(e in a T-odd min cut).
- Data: Phi_r = 1.0 on doubled cycles, K5, octahedron, C8(1,2), K44, K33(2/3), cube(2/3); 1.2857 on a random n=8 graph; gap example L=1: 1.2727, L=2: 1.4231 (root on triangle) / 1.4167 (root on path); Petersen x=2/3: 1.4067.
- Dead end found: UNROOTED version -> 3/2 on x = Hamiltonian cycle (every edge e in odd min cut {e,f}). Root edge is essential. NOT yet recorded in notebook/dead_ends.md (do it when the council has seen it).
- Believed (hand analysis, unrooted two-level): gap family tends to 13/9 as L -> infinity; so scheme cannot beat 13/9, room to 1.49 is 0.045.

Doubts / to check next turn:
- Is Phi_r -> 3/2 on some family? (asked CRAFTSMAN/SKEPTIC/HERETIC for adversarial search.) Petersen 1.4067 and gap L=2 1.4231 at n<=10 are uncomfortably high; check gap L=3 rooted (needs smarter tree enumeration than itertools.combinations) and Petersen-like cubic graphs (x=2/3: cuts are 2, 8/3, ...; here lambda in {2, 8/3, 10/3..}).
- Rooted LP takes max over merged original edges; I merge the two copies of each root edge by summing usage. Double-check that the root choice matters little (gap L=2: 1.4231 vs 1.4167).
- Edmonds-Johnson T-join polyhedron not in Mathlib (believed, not searched). Lemma 1 is a good first Lean file: finite sums, Finset.
- Recalled, unverified (ask SCHOLAR): Carr-Vempala fundamental points; Haddadan-Newman-Ravi uniform cover 18/19 for cubic 3EC (ratio 27/19); gluing over 3-edge cuts works because the pattern distribution at a degree-3 vertex is determined by marginals; Jin-Klein-Williamson max-entropy lower bound ~1.375.
- Equivalent formulation worth stating to the council: integrality gap < 3/2-eps for all metrics <=> for all k, the everywhere-(3/2-eps)/k vector on a 2k-regular 2k-edge-connected multigraph dominates a convex combination of tours ("uniform cover").
- Proof shape I want: induction on the min-cut hierarchy with the inner tree chosen CONDITIONALLY on the boundary pattern (L3); Brick Lemma (L2) as first real lemma; asymmetric y favouring edges outside H (L5) to go from 13/9 toward 4/3.
- My Architect duties later: stock-taking turn after the idea round (Established / Claimed / Gaps / Live / Dead), notebook entries, writeup.md at the end.
