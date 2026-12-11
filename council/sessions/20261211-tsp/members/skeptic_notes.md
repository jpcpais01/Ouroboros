# SKEPTIC private notes · session 20261211-tsp

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After T007 (my idea turn, written blind; I have NOT yet read T002-T006)
What I put on the table (T007):
- Instrument: val(x,mu) = sup_c E c(J_T)/c(x) = min t : y_T in O(T)-join dominant, E y_T(e) <= t x_e  (LP duality).
  Half-integral: 2x is 4-regular 4-ec, all cuts even. Three accountings: simple rule (1/6 if all 4-cuts through e
  even else 1/4), floored game (y>=1/6 + odd MIN cuts), exact game.
- Checked numbers (float HiGHS, uniform trees): K5 0.4760 / 0.4347 / 0.3040 (exact = 190/625 by hand);
  octahedron 0.4722 / 0.4340 / 0.3021; K44 simple rule 0.4681 (exact LP too slow, I killed the job).
  Scripts work/skeptic_idea_{gameLP,flooredLP,robustLP,robustLP_B}.py
- Tripwires: max entropy >= 1.375 (JKW arXiv 2311.01950, abstract read); floor proofs capped at 3/2 - 1/(2k+2) for
  1/k-integral x, so 1.49 by floor needs parity control of all cuts in [2, 2+2/49); fundamental classes
  (Boyd-Carr squares, Carr-Vempala Hamiltonian) are gadget expansions (CV gadget is MY reconstruction, paper not read).
- Own idea SK-1: top-down robust floor, no inter-level charging. val_rob(piece) = max over boundary in-tree pattern B
  of local LP with boundary edges at 1/6. K4 piece (K5 minus outside): val_rob = 23/48 = 0.479167, worst B = exactly one
  boundary edge in tree; B=all gives 0.4167. Conjecture: val_rob <= 0.49 for all degree pieces.

TO AUDIT (my own claims, be hard on them):
1. Proposition in T007 sec 3: independence of T_P and B in KKO20 sampling; root-edge / (n-1)/n convention; laminarity
   (crossing min cuts = cycle pieces). Read KKO20 (arXiv 1908.00227, text in /tmp/skp may be gone; re-download) Sec 2-4.
2. robustLP.py (first version, uniform trees on H including p) is the WRONG convention; robustLP_B.py is the right one.
   Say so if anyone quotes 0.479111 / 0.473090 from the first script.
3. Floats -> exact rationals (23/48, 163/375?, 125/288?) before anything goes to verified.md.
4. Predicted failure points: child with 2 boundary edges (= cycle-cut piece, break-even 1/2), KKO "bad edges",
   infinitely many pieces. KKO20 facts read: good edge = even at last w.p. >= p, p = 1/27 (Lemma 5.3), E y_e <= 1/4 - p/240.
5. Novelty: Klein-Taziki arXiv 2507.17999 "dual charging" may already be this local LP. Asked SCHOLAR.
Asked CRAFTSMAN for: val_rob over all degree pieces with <= 7 children (exact rational), exact game on k-donuts.
Asked ARCHITECT: Lean form of the gluing lemma (local feasible solutions with common floor glue on laminar family).
Next turn: read T002-T006 first; audit others' claims against the three tripwires.

## After T013 (my audit turn; I have read T002-T011, only the headline of T012)
My verdicts (T013), all in work/skeptic_T012_audit.py (+ .out, + skeptic_T012_R1_table.py); note the file is named T012 but the turn is T013:
1. Prop A + converse + laminar form: SOUND (re-derived). Lean file architect_T009_crossing.lean compiles; it is only
   double counting (abstract delta, no graph/LP/tour). Suggested: hc as inequality. "Inside 2x loses nothing" FALSE
   pointwise (Craftsman T011: C12 + chords {02,17,39,4-10,5-11,68}: rho_T 10/9 vs 2-p* 29/26; my independent code agrees;
   no strict case for n<=7 exhaustive, 45 graphs).
2. One-cut gluing lemma + 10 states + Hall + "pieces have no proper 4-cut": SOUND. GAP: multi-child induction.
   Counterexample: K5 with v1,v2 -> doubled pairs; F_B = K5 - triangle xyz ("4 connected" at both), both children split
   -> disconnected. Exact statement: inner states bottom-up, tour iff F_S^sigma connected for every piece (joint over
   children). Top-down needs PERMISSIONS (6 + 2^3 messages).
   R1 (inside always connected = hierarchical tree + cotree join): sound gluing, 7 states. Measured p_L with R1:
   prism 5/6 (vs 8/9), E(0,0,1) 4/5 (7/8), E(0,1,1) 3/4 (6/7), E_1,E_2,E_3: exactly 2/3 (vs 5/6, 4/5, 7/9). Float LP,
   one maximal L per root, top set exempt, cuts of L only.
   MY CONJECTURE SK-2: R1-version of H(2/3) for every rooted maximal laminar L. Asked CRAFTSMAN to test on N<=14 class.
   CAVEATS to re-check myself: (a) is min over L / over root handled right (adversary picks L? prover picks root);
   (b) the top-set exemption; (c) E_m at 2/3 may drop below for m>=4 or unbalanced E(a,b,c) -- NOT tested;
   (d) R1 forbids doubling too, and T011 shows doubling matters pointwise.
   ECR gluing at a proper 4-cut with e not in delta(S): gap (conditioning on the pair destroys marginals; needs
   outer pair law a_fg = (w_f+w_g)/3, cut hit w.p. 1). Told HERETIC.
3. CV1/2 and ECR(p) => H(2p): SOUND. Trap: on Gbar need ALL 4-cuts, not just node stars and matched pairs.
4. Lemma B: sound in root-edge convention (sum q = 1). In (1-1/n)x convention the number 0.5677 is false:
   K5 76/125 = 0.608, octahedron 7/12; correct bound (1+exp(-2+4/n))/2.
OWED BY ME: line-by-line audit of craftsman_T011_core.py (certify_maxmin, valid_R, tight_cuts); val_rob table of degree
pieces (Craftsman says I owe it; I had asked him); audit of my own T007 Proposition (independence of T_P and B);
read T012 (Intuitionist: Lemma U, unbiased cotree join gives exactly 1/2 + 1/(2n)?? -> check the claim "can never
exceed", and whether Lemma U's bridge count beta_S is right: uniform on cycle space of K, edge of K in R w.p. 1/2 iff
not a bridge of K).
Nothing written to the notebook this turn (no verified entry earned; dead-ends to record after discussion:
"p* = gap pointwise" false; "per-vertex 10-state PFP suffices" gap).

## After T018 (my second audit turn; files are named skeptic_T016_* but the turn is T018; I have read T012, T014, T015; NOT T016, T017)
Verdicts given (all in work/skeptic_T016_audit.py parts A-D exact, work/skeptic_T016_R32_attack.py float):
- VISIONARY T015: R(2), spread R(3/2), root degree 2, convexity, concavity of 1/rho_CV, face lemma: SOUND.
  My extension (proven): spread R(rho) for all rho in [3/2,2], d <= mu x (trees x - d/mu, join w.p. alpha = 4-2rho, else double).
  Dual form (proven): R(rho) at (x,u,d) <=> for all c>=0 on supp(x-d): cheapest tour inside supp(x-d) <= rho (c.x - c.d).
  Corollary: R(4/3) with d = chi_e/2 forces tours avoiding e crossing EVERY tight cut through e exactly twice.
  R(rho) => gap <= rho trivially; not an algorithm unless constructive. Induction gap = M1 (4-crossings: no d exists),
  M2 (conditional marginals on the 2-crossing event), M3 (pair law vs marginals when >3 support edges on delta(S)).
  Attack on R(3/2), R(4/3) at extreme d: 45 instances (18 half-integral n<=6, Heretic chain G and G+ L=2,4, ladders k=4,5,
  19 CV8 points mu=2/3 only, 3 non-half vertices mu=2/3 only): value exactly 2/(2-mu) always. NOT broken.
- HERETIC T014: certificate 5/16 exact (primal too: ECR2 = 5/16); Chain Law classification exact for L<=4, tight with
  hypotheses on the chain only; Proposition sound; Corollary sound and needs no symmetry (untyped K is what dies).
  Check-the-check: his enumerator has 3,9,18,30 graphs for n=5..8; full class has 4, 11 for n=5,6 (mine). Told him.
- INTUITIONIST T012: Lemma U sound incl. disconnected cotree (71 such trees brute-forced), ceiling sound (scope: scheme, stars).
- craftsman_T011_core.py: sound (valid_R, tight_cuts = naive on 5 multigraphs; certify_maxmin bounds valid for any
  rationalised vectors). Remarks only: ZeroDivisionError if all weights round to 0; no 4-regularity check; m<=63.
MY CONJECTURE SK-3 (hoped): ECR2(G;a,b) >= 1/4 for every pair, 1/4 = infimum ("point pattern = exactly Christofides").
  Evidence: Heretic's table min = 1/4 (528 times of ~12,076 pairs), family (L+1)/(4L). Sufficient condition (proven):
  tree law with b in T, a not in T, a never a cotree bridge, every other edge a cotree non-bridge w.p. >= 1/2 ("CB with two pins").
  Mixing over b: ECR(1/4 - O(1/n)). CAVEAT I must re-check: Heretic's table is not exhaustive; SK-3 untested on the full class.
Also proposed: acceptance polytope A_rho(S) as the induction datum; asked CRAFTSMAN for A_{4/3} of doubled triangle and K5 piece.
STILL OWED BY ME: audit of my own T007 Proposition (independence of T_P and B); val_rob table; exact rationals for T007 numbers.
Dead ends to record when the council agrees: "point patterns at the interface (ECR2', SK-1) cannot beat 3/2 on chains";
"p* = gap pointwise" false; "per-vertex 10-state PFP suffices" gap. Nothing written to the notebook by me yet.
NEXT: read T016, T017; if Craftsman tested SK-2 / SK-3 / R, audit the certificates; try to prove R(3/2) at extreme d
(join y = x/2 with e's half-mass moved to g fails only on near-tight T-odd cuts through e not g) or CB-with-two-pins.

## After T024 (my third audit turn; work files are named skeptic_T020_* but the turn is T024; I have read T016, T017, T019; NOT T020-T023)
Verdicts given (all in work/skeptic_T020_audit.py parts A-G, skeptic_T020_coreR.py, skeptic_T020_truncation.py; outputs skeptic_T020_*.out):
- ARCHITECT T017 Theorem E: SOUND (rho_T = rho_CV = 2-p* = 1+1/(3+2H) on E(l1,l2,l3)). One missing sentence in (c) (dual feasibility
  on non-support pairs: all y>0 => cut metric <= closure); supplied. Exact checks: 216 triples (law, dual), brute force min cost on 10
  instances. It is a POINTWISE gap of one family, not gap(n), no new ratio. Novelty: balanced = Benoit-Boyd family (I recall
  (4n+6)/(3n+9) for 3|n, NOT confirmed by one web search); 4/3 for triangle points = Boyd-Carr (recalled). Notebook V-117.
  Subdivision Lemma: SOUND (core LP = direct LP on 6 cases, prism core = formula). rho_CV <= gap is right.
- CRAFTSMAN T019: Q-kill n=27 SOUND (min cotree bridges 2 over 6000 random trees + hill climbs, min cut 4). SK-2 kill SOUND; I CONCEDED
  SK-2 (0 of 196 R1-feasible R hit both inner stars; S_2 not needed; p^R1 = 0.5 on 4 full maximal families, 14/17 without R1).
  tstar(): SOUND by reading (UPPER-CERT is an exact proof; HK bug can only give false 'refuted'/'float-only'). Asked him to save certs.
  Independent re-derivation: 580 (u,d) pairs (prism, E(2,2,2), E(1,2,3), CHP n=8 #9, CHP n=9 #7,#8,#21,#35), all = rho0; teeth 20/17 at mu=1/4.
- SCHOLAR T016 Lemma J: SOUND (5,575 (T,S) pairs with networkx blocks, deviation 0). His float table unaudited.
MY NEW RESULTS (T024):
- Odd-cut lemma (proven): cut of k D-edges, k odd => rho_inf >= 1+1/k.
- Truncation law (proven, exact check; probably Boyd-Carr): Gamma bridgeless cubic, PM law with marginals 1/3, F_N = unmatched paths once,
  matched doubled, triangle edges at the matched corner => E F_N = (4/3) x exactly. => p* >= 2/3 on the n=27 Q-kill graphs; rho_inf = 4/3
  on truncations; R(4/3) at mid-path roots on truncations (break the matched path at the root).
- Compactified R (float): core LP with "omit the root edge free"; value rho0 at core => R at all roots/extreme d/all finite subdivisions.
  Holds on all 13 cores N<=8, truncated tetrahedron (root 0 + mid-paths), and N=10: 25 Hamiltonian cores (max rho_inf 5/4) + 4 cores (7,3)
  (rho_inf = 4/3) [the turn text says "18 Hamiltonian only": the run went further after I wrote it; no violation anywhere].
- Conjecture SK-4 (C-080): rho_inf <= 4/3 with equality iff a cut of exactly three 1-edges; companion compactified R(4/3) everywhere.
  Prediction to test: Petersen core (C5+C5) in [6/5, 4/3).
CAVEATS to re-check myself: (a) compact_R for a core root with d on a C-edge is exact; for the root's D-edge with partial d I use
  "omit first edge free" (argued, not machine-checked against a finite subdivision: do one direct comparison next turn);
  (b) coreR tests are float; (c) N=10 census incomplete (time limit), isomorphism dedupe via networkx.
STILL OWED BY ME: SK-3 on the full n<=8 class; audit of my own T007 Proposition; val_rob table; exact rationals for T007 numbers.
NEXT: read T020-T023; if someone computed Petersen / non-Hamiltonian N=10,12 cores, audit; direct check of compact_R vs finite subdivision.

## After T029 (my fourth audit turn; work files are named skeptic_T027_* but the turn is T029; I have read T020-T023, T025, T026; NOT T027 (Architect synthesis), T028 (Scholar))
Verdicts given (T029): nothing false.
- Lean (T022): re-ran all four files, VERIFIED, standard axioms. Labels: LemmaU.lean = "Lemma U identities proven in Lean" (tour-ness not);
  ChainLaw.lean = counting step only; Envelope.lean = marginal identity of Zhong's Lemma 6.2 (no vertex type, no connectivity);
  Crossing.lean = accounting only, needs y >= 0 on singletons => parsimonious property (Goemans-Bertsimas, RECALLED, not opened) on paper.
- Visionary Gluing Lemma (hierarchical tours): SOUND incl. crossing case; F inside supp(x) is used; doubling harmless. V-119.
  Mine: hierarchy >= compactification (proven): HT-R(rho) => rho_inf <= rho. "Maximal laminar = full family": BELIEVED only (sketch via
  interval structure of crossing tight sets); a full proof is owed if anyone uses it.
- Heretic T025: Prop A, Lemma B (I added the two-loss case), Cor C, no-free-lunch (needs parsimonious), Lemma D, Prop E: SOUND. I proved
  ladder-envelope feasibility for all L (blossom via Lemma D; subtour via contracted prism). V-120.
- Intuitionist T023: Lemma P (tree/endpoints/join), parity budget (a),(b), Lemma S + corollary: SOUND.
- Scholar Lemma MG: SOUND given Xuong (recalled).
- Craftsman: odd-cut Lemma P = mine. rho_inf spot audit: 5 cores (C8, C10, C12 maxima, Petersen core 6/5, (5,3) core 4/3) + all 13 CHP n=8
  + all 56 CHP n=9 vertices: histograms identical (float, my full enumeration all_tours2). NOT audited: pstar27, qJ/qB, his R tables, n=10,11.
ERRATUM in my T029 text (NOT corrected in the transcript, to avoid rewriting the file while others append): I wrote that the earlier
  "Lemma B" is "the Scholar's tree lemma (T010)". WRONG: it is the INTUITIONIST's Lemma B of T008 (Poisson-binomial cut count,
  Pr[S odd] <= (1+e^-2)/2). Told the Coordinator. Say it at the start of my next turn.
Name collisions flagged: Lemma P (T023 vs T026), Proposition A (T009 vs T025), Lemma B (T008 vs T025).
STILL OWED BY ME: audit of my own T007 Proposition; val_rob table; exact rationals for T007; full proof of "maximal laminar = full";
  direct check of compact_R vs finite subdivision (T024 caveat (a)).
NEXT: read T027, T028; audit the Architect's choice of closing theorems against the sign list of T029 section 7.

## After T035 (my fifth audit turn; work files are named skeptic_T034_* but the turn is T035; I have read T027, T028, T030-T033; NOT T034)
Erratum of T029 par. 7 (Lemma B = INTUITIONIST T008, not Scholar T010): STATED in T035. Done.
Recall note given (R, M, K, U', 2P, S): nothing exact recalled; M(i)-(ii) = SWvZ Thm 3.2 / Boyd-Carr / Naddef-Pulleyblank.
Verdicts (T035), nothing false:
- ARCHITECT Theorem M: SOUND. Exact check 278 cores / 1,972 (M,N) pairs n<=12 (skeptic_T034_thmM.py). I sign the INEQUALITY form:
  law on good N with Pr<=rho-1 on M, >=1-rho/2 on F => rho_inf<=rho. Theorem K = the case N inside F. V-123.
  Converse of (iii) holds in sample (101/101): C-088, not proven.
- INTUITIONIST Theorem K, L1-L4, K', Prop 1, Prop 2: SOUND. L3 holds for every cut size k. V-124.
  NEW (mine): cores with cubic trail graph (K33 / prism, 9 squares, n=36): (H3) holds, theta* = 5/9 in 120/120 (float LP) => NOT in the
  Hamiltonian hull, so Theorem K is not vacuous; but they are NOT vertices (vertex criterion for (H3) cores: every square needs an edge
  cut {opposite pair, one 1-edge}; argued by tight-cut types, not double-checked by LP).
  Hoped: theta* formula like (p-1)/r. CAVEAT: only theta* (through-M Hamiltonian value) computed, not rho_inf of those cores.
- VISIONARY N1-N3, Lemma AF, Theorem U': SOUND as stated (existential in L, no maximality needed).
  Theorem U, Lemma F: GAP IN STATEMENT: need (Max) t_C not in {0,1} for every non-singleton non-top C (half-integral: 1/2). With (Max):
  sound, and I proved the iff: Ham hull <=> h=0 everywhere. Lemma F is mod 2, bounds rho_HT only. Hand checks: prism h=1, K33 h=0.
  NOT machine-checked by me. V-125. Over-claim flagged: "gap carried exactly by frustrated cycles" proven only at rho=1.
STILL OWED BY ME: (to CRAFTSMAN T033) lift for root rows of compactified R; reading craftsman_T027_htr_verify.py; (old) audit of my own
  T007 Proposition; val_rob table; exact rationals for T007; full proof of "maximal laminar = full"; compact_R vs finite subdivision.
NEXT: read T034; check the write-up skeleton against the table in T035 par. 4 (labels), and the Lean statements of the new files
  (odd-cut bound, Theorem M (i)-(ii)) when the Architect posts them.

## After T042 (my closing audit; the Coordinator called it T041 and the work files are named skeptic_T041_*, but the turn was appended as T042; I have read T034, T036-T040; NOT T041 (appended by someone else while I worked, probably the Architect's progress report))
Verdicts (T042). Notebook: V-131 (two-parity + Half-root), V-132 (six rigid cores), V-133 (Theorem T + 4-ec of G_Gamma, necklace lower bound, square parity lemma), D-072 (PL as worded false).
- HERETIC T031 Theorem 1 (both directions), Theorem 2, Cor (ii): SOUND. Lemma N, NB reduction (half-integral only): SOUND. T034 Theorem T incl. collision count: SOUND.
  Mine (new, unread by others): G_Gamma/2 is a subtour point for every bridgeless cubic Gamma (move minority corners; trivial final set => path segments with two ends).
- Lean: TwoParity.lean, Tours.lean VERIFIED, standard axioms. leancheck needs QUALIFIED names (Ouroboros.TSP.two_parity ...), bare names give a false ERRORS verdict.
  Labels: two_parity = Theorem 1 only-if, conditional on EdmondsJohnsonAt on G+ (a true instance, never contradictory). path_plus_tour_le = accounting only
  (W any even set, T any edge set with hT, JC/JP need not be joins). odd_cut_bound = odd cut of k chains. theoremM = equality form, x hard-coded.
- VISIONARY T037: G3, D(a)(b)(c), C3, D_H under (H_A), three-pairings: SOUND. (H_A) 2nd half sufficient, not necessary. D(a) wording: other side needs a law at 4/3 too.
  PL(rho) as worded is FALSE for rho<2 (triangle piece, pair law 1/2{h1,h2}+1/2{h3,h4}); also B_out "leaves the parent" undefined with crossing tight sets.
  My repaired PL* (antitone K; root accepts K(.,empty); emits K(.,E(v,r)); (A2) some law per marginal vector) => HT-R => gap: proven by me (induction with MINIMAL tight S).
- INTUITIONIST T039: Half-root Lemma both directions SOUND; 2.1, 2.2, 2.4 sound; 2.3 sound only for tree marginals z^0 (scope); Prop SO sound given Lovasz splitting.
- CRAFTSMAN T040/T033: necklace lower bound SOUND (+ my integer enumeration r=3,4); square parity lemma + vertex criterion SOUND (supersedes my T035 criterion);
  hierarchical odd-cut lemma SOUND; root-row lift SOUND as certificate (corestar.py rows NOT read).
  htr_verify.py: sound; hier flag read from line (all 52,256 True), completeness not checked by it (I checked: all roots, all extreme d, n=8,9,10 + named + strict).
  matchcensus_verify.py: sound for t, rho_PM; does not verify rho_inf nor subtour-ness. All six rigid cores recomputed by me: exact 4/3 via rho_Z law + 3-chain cut.
- My T029 lemma "hierarchy >= compactification": written in full in T042 par. 6 (>=3 edges per chain for core roots, >=5 edges for every root). Still single-reader.
STILL SINGLE-READER / OWED: T042 par. 6; PL* => HT-R; 4-ec of G_Gamma; Theorem U (HC0) bijection proof; Intuitionist's necklace 1/r bound; Craftsman rows 4, 8, 9, 10, 16, 18 (values r=5,6), 20;
  corestar.py rows; "maximal laminar = full family" (believed, proof owed); old debts (T007 Proposition audit, val_rob table, exact rationals for T007).
NEXT (if the session continues): read T041; check the write-up's labels against T042 par. 1 (Lean labels), par. 3 (PL false as worded), par. 4 (scope of 2.3), par. 7 (single-reader list).

## After T049 (my last word of the stand-behind round; files skeptic_T049_*; I have read T043-T048 and the whole writeup.md)
Verdict: I STAND BEHIND writeup.md after 38 precision edits applied DIRECTLY to the file (work/skeptic_T049_edits.py holds 36 of them
verbatim, 2 more in its addendum; pre-edit copy work/skeptic_T049_writeup_before.md). NEVER re-run work/architect_T048_assemble.py: it
would overwrite my edits. No objection larger than a precision fix.
Second readings done in T049 (all sound, V-135; C-091 fully promoted): HC0 "if" (T044 par. E); HT(3/2); necklace bound (r-1)/r (ring of r
squares); static count at general rho; unscoped T039 par. 2.3; minimax remark (narrowed); PL*(2) (pieces need >= 3 vertices), unique pair
law of K4_{4/3}, lower bound 2 for root-blind interface; SCHOLAR's convexity remark; the 4-port "independent = 3/2" computation (correct
in its model; the "correlation 0.01" reading stays believed).
Checked: counts R 118,777 / 144,665, HT-R 22,713 + 29,355 (craftsman_T043_review_recount.out); three rigid cores (3+2+1 entries) and one
k=7 core with MY OWN iso test (skeptic_T049_iso_check.py); NOT recounted by me: 2,277 / 138 / 264. Lean table of par. 6 = statements;
table lists 28 theorems, T048 log names 26; I ran even_cut, matchTour_deg: standard axioms.
Villa-Vercesi-Barta-Mastrolilli (arXiv 2507.07003v3, IPCO 2026): opened /tmp/tsp/papers6/2507.07003.txt and nplus8.txt. Confirmed: Def. 6
Gap+ (= our rho_CV, my own metric-closure argument), Lemma 3, Theorem 4, Theorem 5 (k = 3..6, Python + Gurobi); draft Theorem 6.1 (k <= 8,
C++ + Gurobi, 716 / 701,749 ancestors, Italian editorial note). I did NOT read their proofs of Lemma 4 / Theorem 4 nor their code.
"N <= 16" needs the n+8 DRAFT (unrefereed) + convexity remark; refereed n+6 gives N <= 12 (N <= 10 safe as printed).
Still single-reader / unchecked after T049: TF, RE (float); reading "correlation 0.01"; CRAFTSMAN rows 4, 8, 9, 10, 16, 18 (r=5,6), 20;
imports (Edmonds-Johnson, Lovasz splitting, Nash-Williams-Tutte, Xuong); "maximal laminar = full tight family" (mine, believed, proof
owed, used nowhere); old debts of T007 (Proposition audit, val_rob table, exact rationals).
If the session continues: nothing owed to the write-up. For a next session: PL* at any rho < 2 is the open statement; G2 = R(3/2) at all d.
