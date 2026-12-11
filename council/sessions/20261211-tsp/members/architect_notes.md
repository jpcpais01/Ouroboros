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

## After T009 (my synthesis of the idea round T002-T008) -- written 2026-12-11

Files: work/architect_T009_turn.md (the turn), work/architect_T009_crossing.lean (VERIFIED, no sorry, standard axioms:
crossing_identity, crossing_bound, crossing_exists; abstract finite types E, C, Omega; hc: c e = sum_S [delta S e] y S).
Candidate to move to lean/Ouroboros/TSP/Crossing.lean once the council has read the statements (Coordinator does git).

The map I gave:
- Crossing form stated by 5 members. Visionary = Intuitionist (all tight sets, min-max). Craftsman's laminar form
  (forall L exists mu) is equivalent via exact uncrossing on the support + minimax; the distribution may depend on L.
  Skeptic's val(x,mu) is the EDGE form (Carr-Vempala domination), a different functional: rho_N <= rho_T <= rho_CV.
- Cross-checks I verified from posted numbers: Craftsman rho_ME = (n-1)/n + Skeptic exact game on K5 (1.1040) and
  octahedron (1.1354); prediction K44 game = 87/256. Heretic edge optimum x2 = Intuitionist cut optimum on envelope.
- Removal: ECR(p) => H(2p) (|R cap delta(S)| in {0,2}). Tours inside 2x = T + J with J an odd(T)-join inside the cotree
  (tautology). So add-vs-delete is not the real dichotomy; "no doubling" + "designed law" is.
- My own additions: 10-state interface on a proper 4-cut (6 pairs, 4-connected, 3 split pairings); gluing lemma
  (fails only when both sides split by the same pairing; laws glue iff pair laws agree and s1_pi + s2_pi <= 1 - sum a);
  pieces of a maximal laminar family have no proper 4-cut (doubled triangle included); PFP(p) conjecture (convex set K
  of 10-state laws stable for every piece and root) => half-integral gap <= 2-p.
- Conceded: Phi_r is dominated (1.4231 on E_1 where truth is 7/6). Keep: root edge, x/lambda_T as Lean lemma, PFP.
- Convention proposed: E(a,b,c) = two triangles + three paths with a,b,c inner vertices; E_m; gap(E_m)=(4m+10)/(3m+9).

Three lines proposed: A (removal + patterns, first lemma H(1/2) on pieces, test = fixed-point iteration K_i and
exhaustive ECR/H to n=12), B (max-entropy local certificates: Skeptic's Proposition, val_rob of doubled triangle,
theta* on nested instances and as a -> 0), C (general probe: structure theorem, CV-mono).

Asked: SKEPTIC to audit gluing lemma + "no proper 4-cut in pieces"; INTUITIONIST/HERETIC whether 10 states fit
their lifts; CRAFTSMAN whether the fixed-point iteration is cheap and whether 87/256 matches.

To do / doubts for next turn:
- NOT audited by anyone: gluing lemma "iff" (I only argued sufficiency carefully; necessity of agreeing pair laws is
  for laws that restrict to the given side laws). Check the Hall condition again if someone objects.
- In PFP I wrote "split masses compatible": the precise requirement at a child node is s^parent_pi + s^child_pi <= 4-cross mass.
  K should probably be defined with a bound on split masses (e.g. each s_pi <= half the 4-cross mass) so compatibility is automatic.
- PFP ignores that the root law of a child piece is CONDITIONAL on what happens above only through the 10-state law
  (product gluing); fine for the cut-hit guarantee since hits are per-side events. Re-verify when writing it up.
- Unbalanced envelope E(1,1,2), n=10: I recalled Benoit-Boyd 20/17 for n=10; Intuitionist's random min at n=10 was
  20/23 (ratio 26/23 < 20/17). Either samples missed it or my memory is off. Heretic's min 3/7 (n<=11) <-> 8/7,
  the value I recall for n=8. Ask Scholar/Craftsman; not stated as fact in the turn (only E(a,b,c) added to the test list).
- Notebook: nothing recorded yet for TSP. After audits: verified <- crossing Lean file; dead-ends <- D(1/2), unrooted
  Phi, unrestricted ECR2, floor arguments uniform in denominator; conjectures <- ECR, H(p), PFP, D(theta), SK-1.
- H(1/2) on pieces: I could not prove it in the time. Idea to try: max-entropy T on a piece, P[|T cap delta(v)| >= 3]
  <= 1/2 by Markov is not enough alone; need the cotree join without detours. Try splitting-off induction in cut form.

## After T017 (my stock-take + Theorem E) -- written 2026-12-11

NOTE: the turn was appended as **T017**; my files are named architect_T016_* (guessed number):
work/architect_T016_turn.md, work/architect_T016_envelope_law.py (.out).

What I proved this turn (own contribution, NOT yet audited by anyone):
- Theorem E: rho_T = rho_CV = 2 - p* = 1 + 1/(3+2H), H = sum 1/l_k, for every envelope point E(l1,l2,l3) (l_k = #1-edges
  on path k). (a) law: every tour of type k (A_k^m: path k doubled minus edge m, both triangles through corner k;
  B_k^{A/B}: path k fully doubled, one triangle through k, the other uses edge ij only) has prob eps/l_k, eps=1/(3+2H);
  marginals == (1+eps)x exactly (checked 512 triples). (b) cost: 1/l_k on path-k edges, tau_k = H - 1/l_k on the triangle
  edge opposite corner k; every tour >= 4+2H (case analysis: #X in {0,2}; brute force on 9 instances). (c) dual: whole
  path k with y=1/l_k; inner segments with y = 1/(l_k(l_k-1)); for l_k=1: two corners 1/2 + whole path 1/2.
- Subdivision Lemma: rho_CV of a point with 1-edges e in D replaced by 1-paths of l_e edges = core LP with constraint
  E mult_e + 2(1-1/l_e) Pr[mult_e=0] <= rho. Limit rho_inf(x,D): omission costs like doubling. 4/3-conjecture => rho_inf <= 4/3
  for every core; asked CRAFTSMAN to compute rho_inf on the 1,740 CV cores (D = M). I did NOT machine-check the lemma
  beyond the envelope (prism core); the mapping Z_m -> mult 0 needs one careful sentence (core vertex still covered).
- Degree-2 root reading of R(rho): x_us = x_ut = 1, d = mu chi_us: (2-rho-2beta) P + (rho-1+2beta) C <= rho z.
  Ladder tight at 4/3 was a HAND computation (believed). Narrow cuts <-> cotree bridges analogy (believed).

Decisions I announced:
- PFP (T009) withdrawn. Working layer = SK-2(p) with R1 (Skeptic). Reserve = typed permission form, K(M) inside
  {kappa_M + gamma <= 1-P}. Pendants: not carried in Line A; native in Line C (root doubled edge).
- R(rho) = primary object of Line C. Open gaps G1..G5 (H(p) any p; R(3/2) extreme d; typed region p>1/2; bridge; ECR gluing).
- Lean order promised: (1) Lemma U as F2 linear algebra (half of a subgroup Z <= (E -> ZMod 2) contains e if e not
  vanishing on Z), (2) Chain Law counting, (3) Theorem E(a) marginal identities, (4) crossing file with hc as inequality,
  (5) R1 gluing + multi-child, (6) R(2)/spread R(3/2) conditional on polytope theorems, (7) CV1/2.
  I SAID I WOULD WRITE (1)-(3) NEXT TURN.

To do next turn:
- Read audits of Theorem E (asked SKEPTIC for (b)), Scholar's novelty verdict (Boyd-Carr triangle points recalled, unverified).
- Lean (1)-(3). Notebook entries still NOT written (verified: crossing skeleton, CV1/2, Chain Law, Lemma U, Theorem E after
  audit; dead-ends list in T017 section 1; conjectures: SK-2, ECR, ECR^inf, R(rho), Q, rho_inf <= 4/3).
- Check results of Craftsman's parallel tests (R at mass 1/2, q(G), SK-2) and whether rho_inf on cores was run.
- Doubt: in Theorem E(b) "no X" sub-cases I used all-even/all-odd parity in a triangle; re-verify if Skeptic objects.

## After T022 (my Lean turn) -- written 2026-12-11

Turn appended as **T022** (kind lean); text in work/architect_T022_lean_turn.md.
Lean keepers (all VERIFIED, no sorry, standard axioms; `lake build Ouroboros.TSP` OK; import added to lean/Ouroboros.lean):
- lean/Ouroboros/TSP/LemmaU.lean: multigraph = `s t : E → V`; defs `inc`, `Crosses`, `IsBridge` (cut definition),
  `cycleSpace` (Submodule (ZMod 2) (E → ZMod 2)). Theorems: two_mul_card_mem_eq_one (half lemma, AddSubgroup),
  isBridge_iff_forall_cycleSpace (duality via Subspace.dualCoannihilator_dualAnnihilator_eq), lemmaU_edge, lemmaU_removed,
  lemmaU_kept (E|F∩D| = (|D|+t+β)/2, any D), even_card_removed_cut, lemmaU_hit (4-cut, D ⊄ K: 4#hit + #Z(t+β) = 4#Z).
- lean/Ouroboros/TSP/ChainLaw.lean: chain_slot, chain_law_card, chain_law (Fin (L+2) slots; classification = hypotheses).
- lean/Ouroboros/TSP/Envelope.lean: Edge/Tour as Sum types, mult, prob, sum_prob, marginal_path, marginal_tri, marginal,
  mult_le_two_mul_x, one_add_eps(_lt), even_inner, even_corner. NO vertex type, NO connectivity, NO parts (b),(c).
- lean/Ouroboros/TSP/Crossing.lean: cost_le_crossing, two_mul_dual_le_lp, crossing_bound_lp, crossing_exists_lp
  (hc inequality on used edges; conclusion against c·x). Supersedes work/architect_T009_crossing.lean.
- lean/Ouroboros/TSP.lean imports the four.
Notebook: four `verified` entries written this turn (Lemma U, Chain Law counting, Envelope law, Crossing accounting).
STILL NOT in the notebook: dead ends of T017 §1 (pointwise p*, ECR2', symmetric PFP, per-vertex PFP induction, sparsifying kx,
one designated copy, unrooted Phi, uniform floors) -- Craftsman recorded Q and SK-2 dead ends in T019; conjectures R(rho), R_n, SK-3, SJ, MP.

Map changes since T017 (read T018-T020, only skimmed T021):
- Theorem E is KNOWN (Zhong arXiv 2102.04765 Lemma 6.2; Benoit-Boyd 2008 for tightness). Ours: explicit dual (c), Subdivision Lemma,
  rho_inf. Write-up must say "known, re-proved". Lean header already says so.
- Q false (n=27, Craftsman T019); SK-2(p) false for p > 1/2 (n=10, E(1,1,2)); so the "working layer" I announced in T017 is dead.
  R(rho) survives ~143,000 certified root data incl. all 462 CHP classes n=10; mu*(E) = 1/(2+1/l_max); conjecture R_n.
- Skeptic T018: R is a boundary condition, not yet an induction datum: gaps M1 (4-crossings), M2 (conditioning), M3 (pair law).
  Dual form: OPT(c) <= rho (c.x - c.d) ("rebate"). SK-3: ECR2 >= 1/4 always (threshold principle).
- Visionary T021 asks me for the Gluing Lemma in Lean = "replace a vertex by a connected graph" (my item 5). NOT read in detail.

Next Lean step I proposed: `Connected K := ∀ S, S ≠ ∅ → S ≠ univ → ∃ f ∈ K, Crosses s t S f` on the LemmaU multigraphs;
then (a) tour predicate (connected + even degrees as ℕ multiplicities), (b) envelope connectivity with a vertex type,
(c) gluing/replacement lemma, (d) chain state classification. Then R(2)/spread R(3/2) conditional on polytope theorems.
To do as Architect: read T021 fully; stock-take must drop SK-2 and Q, relabel Theorem E; write notebook dead ends/conjectures.

## After T027 (stock-take + plan + Theorem M) -- written 2026-12-11

Turn appended as **T027** (kind synthesis); text work/architect_T027_turn.md; script work/architect_T027_matchlaw.py (.out).
Notebook this turn: C-083 (Theorem M, unaudited), C-084 (Law 2 / SK-4), D-063 (Q, SK-2, ECR2', pointwise 2x, PFP, unrooted Phi).

My contribution (proven by me, NOT audited): **Theorem M (matching law)**. Cubic core H = F + M (x=1 on perfect matching M,
1/2 on 2-factor F). For perfect matching N: F_N = (M\N once)+(M∩N twice)+(F\N once); degrees 4/2; tour iff H-(N∩F) connected
("good"). Good law with marginals 1/3 => E F_N = (4/3)x exactly, no chain omitted => rho_CV <= 4/3 on every subdivision,
rho_inf <= 4/3. Sufficient: no edge cut of H is a matching inside F (then Edmonds 1/3). Removal form = H(2/3) on the class.
Census: all PMs good for every M on Petersen, dodecahedron, Heawood, K33, K4, prism (exact). Good 1/3-law exists (float LP):
C+2M 2/2, 5/6, 23/25, 151/165 (N=6..12); cube, Mobius-Kantor, Pappus all. FIRST FAILURE: Wagner graph C8 + antipodal chords
(the two alternating matchings of C are bad). So pure matching law is not enough for all cores.
Conjecture M+ (hoped): F-matching cuts that are tight 4-cuts -> contract -> 4-valent vertex; generalized N has degree 1 at
cubic, 0 (p 1/3) or 2 (p 2/3) at 4-valent vertices; glue with Visionary's Gluing Lemma if pair laws agree.

Key planning judgement: "rho_inf <= 4/3 on all C+2M cores" CONTAINS 4/3 for half-integral Carr-Vempala points (rho_inf >= rho_CV);
I RECALLED (not opened) that this is open, Boyd-Carr 4/3 triangle points, Boyd-Sebo 10/7 square points. Asked SCHOLAR to confirm.
If Scholar says Theorem M's class is covered by Boyd-Carr/Boyd-Sebo, relabel as known.

Write-up proposal (T027 §3): Theorem 1 compactification (Subdivision Lemma, odd-cut bound, Theorem M, equality at 3-cut),
Theorem 2 rooted form (R(2), spread R, Prop A, Lemma B, Cor C; conjecture R(4/3)), Theorem 3 where 3/2 is lost
(Lemma S, parity budget, no-free-lunch, Lemma U, Lemma MG, Prop E, refutations). Known re-proved: Theorem E.
NOT claimed: any ratio < 3/2 general or all half-integral.

Assignments I gave: SKEPTIC audits (Theorem M, Gluing Lemma, Lemma B/Prop A, Lemma S, Prop E, Lean statements);
INTUITIONIST M+ / Wagner core by hand; VISIONARY pair law at contracted tight F-4-cut; HERETIC explicit p>1/2 for all cubic cores;
CRAFTSMAN closed-form law+dual for L_r, exact matching-law census on 3,493 cores, HT-R, PB; SCHOLAR novelty.
MY OWN QUEUE (promised): Lean odd-cut bound; Lean Theorem M (i)-(ii) (good as hypothesis via Connected predicate on LemmaU
multigraphs; Edmonds as named hypothesis); then Gluing Lemma; write-up skeleton writeup.md; notebook.
Unaudited items list is in T027 §1 ("Claimed, proof written, not audited").
Doubts: I did not check Intuitionist's Lemma S corollary; I did not verify "x subtour iff H 3-edge-connected up to M-2-cuts" beyond
the cut count a/2+b>=2; Theorem M (iii) necessity (cut must extend to a perfect matching) left to Heretic.

## After T038 (Lean turn 2 + write-up skeleton) -- written 2026-12-11

Turn appended as **T038** (kind lean); text work/architect_T038_turn.md. Skeleton: work/architect_writeup_skeleton.md
(section list A, 33-row statement list B with final names, refuted C, conjectures D, Lean table E, open items F).
New Lean (VERIFIED, no sorry, standard axioms; lake build Ouroboros.TSP OK; TSP.lean imports 6 files, header relabelled):
- lean/Ouroboros/TSP/Tours.lean: ends, deg, EvenDeg, Connected (cut form), IsTour, usage; sum_deg_eq, even_cut,
  odd_cut_usage, odd_cut_bound; ind, matchTour, deg_linear, matchTour_deg, matchTour_evenDeg, matchTour_support,
  matchTour_isTour_iff, not_connected_iff_cut_in_matching, matchTour_marginal, theoremM.
- lean/Ouroboros/TSP/TwoParity.lean: IsJoin, InJoinDominant (index type in E's universe), EdmondsJohnsonAt (named hyp.),
  extS/extT/extY (G+ = Option V, E ⊕ Bool; inr false -> a, inr true -> b), ext_cut_sum, ext_cut_ge, ext_join_one,
  ext_join_left_true/false, two_parity, min_join_le, path_plus_tour_le. |W| even used once (S = everything). a = b gives Wolsey.
- Envelope.lean / Crossing.lean headers relabelled per Skeptic T029 (marginal identity of Zhong Lemma 6.2; accounting lemma).
Notebook: two `verified` entries (Tours.lean; TwoParity.lean conditional on EJ).

Final names I fixed (session name -> final): Prop A T003/T008 -> Proposition X; Prop A T025 -> Proposition CR; Lemma B T008
(Intuitionist; Skeptic said T010) -> Lemma TC; Lemma B T025 -> Lemma CP; Cor C -> Corollary PL; Lemma P T023 -> Lemma TEJ;
Lemma P T026 = Skeptic T024 -> Odd-Cut Lemma; Theorem U′ -> Theorem HC; Theorem U -> Theorem HC₀ (needs (Max), iff form by
Skeptic T035); Lemma F -> Lemma Fr; T031 Theorem 1/2 -> Theorem 2P / 2P′; Visionary's Conjecture K -> Conjecture VK;
Prop E T025 -> Proposition LE; Prop 1/2 T032 -> Proposition Mono / ES; Law 2 = SK-4 -> Conjecture 3P.

State of audits when I wrote: Skeptic T035 audited M (sound; inequality form), K, K′, Prop 1, 2, N1-N3, AF, U′; U and F need (Max).
Scholar T036 final novelty table copied into the skeleton. Heretic T034: Theorem T (cotree bridges; inf pi* <= 4/9, ceiling 38/27),
concedes rho* = 1+1/k. Visionary T037: Theorem D (3-chain cut decomposition), three-pairings lemma -- I READ ONLY THE SUMMARY.
Not audited yet: #2, #3 (two-parity, paper), #8 hier. odd-cut, #20 hierarchy >= compactification, #31 Lemma N/NB/Theorem T, #33 (T037),
root-row lift of compactified R, htr_verify.py.

NEXT (my job): write council/sessions/20261211-tsp/writeup.md as a PROGRESS REPORT from the skeleton (first sentence: no ratio
below 3/2 proven). Before writing: read T037 fully and anything after T038; check objections to names; decide Theorem K separate vs
corollary of M (my proposal: one Theorem M with two corollaries, K keeps its name for the Kotzig/NWT proof). Notebook still lacks:
conjecture entries for R_n, Z0, FKS(i) if not added by others; verified entries for audited paper results of T030-T035 (check
what Skeptic/Craftsman already recorded: V-119..V-122, C-085..C-087, D-064..D-069 exist).
Lean not done from my queue: Gluing Lemma; envelope connectivity with a vertex type; hierarchical odd-cut; inequality form of Theorem M.

## After T041 (write-up draft) -- written 2026-12-11

Turn appended as **T041** (kind writeup); text work/architect_T041_writeup_turn.md. NOTE: the Coordinator's label
"audit pending T041" meant the SKEPTIC's audit, but MY turn took number T041; the audit (files work/skeptic_T041_*)
will have a later number. The legend of writeup.md says so. When folding verdicts in, replace the label row by row
and cite the audit's real turn number.

writeup.md (67 KB) structure: legend; story; §1 target; §2 setting; §3 results = Theorems 1-14 (1 two-parity, 2 Half-root,
3 Subdivision, 4/4H odd-cut, 5 Parity, 6 Theorem M with (3a) matching-cut-free and (3b) Theorem K, 7 necklaces/square
parity/vertex criterion, 8 rooted form, 9 Gluing + hierarchy>=compactification, 10 cycle-cut normal form HC/HC0/Fr with (Max),
11 G3/D/C3/D_H, 12 three-pairings, 13 structural lemmas, 14 Lemma N/NB/Theorem T); §4 conjectures; §5 refutations (10 items);
§6 Lean; §7 certification (21 rows); §8 novelty; §9 open + Programmes A (PL), B (TF by exchange), C (PP); §10 credits.

Single-reader rows to update after the audit (§3.0): Thm 1 "if" + Cor 1', Thm 2 (+ consequences in §3.5, Prop SO),
Thm 4H, Thm 7 (a)(b)(c), Thm 8(b) Half-root reading, 8(c) corollary of Thm 1, 8(d) HT(3/2) [NOT on the audit list],
Thm 9(b), Thm 11, Thm 12, Thm 14, root-row lift of compactified R (§4 row 1, §7 row 12), PL => HT-R, minimax remark,
"independence gives exactly 3/2", (r-1)/r necklace bound, Lemma TC [NOT on the audit list].
Notebook added: V-129, V-130, C-091 (single-reader proofs; promote entry by entry), C-092 (PL + PP).
Lean build re-run OK at draft time. Not re-run: leancheck --axioms (last at T038).
Least-sure list is in the T041 turn (11 items). If the review round asks: Craftsman to confirm §7 counts
("about 145,000" not re-added by me); Scholar for novelty of Thms 2, 7, 11, 12, T, SO (not searched).

## After T048 (FINAL write-up) -- written 2026-12-11

Turn appended as **T048** (kind writeup-final); text work/architect_T048_final_turn.md.
writeup.md (114 KB, 1129 lines) = FINAL VERSION. It is ASSEMBLED, not hand-edited: work/architect_T048_assemble.py builds it from
work/architect_T041_writeup_draft.md (the T041 draft, kept) + architect_T048_partA.md (title, legend, story, par. 1),
_partB.md (par. 3.0 table), _partC.md (par. 4-10), with 52 anchored replacements in par. 2 and 3.1-3.5 (each must match once).
TO CHANGE THE WRITE-UP AGAIN: edit the part files or the replacement list and re-run the script (re-running overwrites writeup.md;
a direct edit of writeup.md would be lost on the next run). If the Skeptic asks for small fixes after his last reading, either
way is fine but then do NOT re-run the assembler afterwards without porting the fix.

Applied: all items of T043 (INTUITIONIST 1-20), T044 (VISIONARY 1-12), T045 (HERETIC 1-19), T046 (SCHOLAR 1-17),
T047 (CRAFTSMAN 1-16), all T042 verdicts. Conflicts resolved toward the more cautious wording:
- story "built to be proved piece by piece": INTUITIONIST 12(c) + HERETIC 13(iii) over VISIONARY D.4;
- "independence gives exactly 3/2": displayed (VISIONARY 9(i)) but labelled BELIEVED (HERETIC 14, INTUITIONIST 8);
- "blind to the root direction costs 2": float on pieces tested (HERETIC 8); VISIONARY's lower-bound proof stated, single reader;
- dates/constants: SCHOLAR's (SWvZ 2011 "about fifteen years"; 36th decimal place, since 34th; gain about 2e-34);
- "stuck at 3/2 exactly" -> "cannot go below 3/2" (INTUITIONIST 13's own fallback);
- HERETIC 13(i) "at most 12 cities" -> "at most 15" (CRAFTSMAN: 19 structured instances n<=15); HERETIC 12 "since the 1990s" -> "long known".
Lean re-run T048: lake build OK (18263 jobs); leancheck VERIFIED on all six files with qualified names, 26 theorems, standard axioms
(log work/architect_T048_leancheck.log). Envelope theorems live in namespace Ouroboros.TSP.Envelope.
Notebook: V-134 added (C-091 statements audited in T042 not already in V-131/V-133); C-091 "partly promoted" (open: HT(3/2),
(r-1)/r necklace bound); C-092 -> PL* ("known at no rho < 2"); correction lines appended to V-112, V-121, V-132, D-071.
Not verified by me (copied from reviews): the T047 counts; the Scholar's reading of Villa et al. (arXiv 2507.07003).
Least sure (told the Skeptic): Corollary 2' and PL* proof are transcriptions; HC0 "if" has no second reader; Theorem 14
"38/27 in the limit" (38/27 - 4/(3n) at finite n is my arithmetic); "N <= 16" in par. 8.
Still-single-reader list is printed in writeup par. 9 (nine items).
