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

## After T011 (breakout-result) — 2026-12-11
Read T006-T010 (Heretic ECR/ECR2', Skeptic game LP + val_rob/SK-1, Intuitionist H(p)/p*, Architect map + PFP + 10 states,
Scholar literature + Lemma CV1/2 + CHP table). Still NOT read: T002-T004 in full (only via Architect's map).

### What I did (all exact, certified by rational primal+dual rounding; code work/craftsman_T011_core.py)
- (a) envelope_exact.py 6 15: all 53 E(a,b,c): rho_T = 2-p* (cut metric of removal dual + Held-Karp). Max per n = CHP value, n=6..15.
  LAW (53/53): 2-p* = 1 + 1/(3 + 2*sum 1/l_i), l_i = path edge counts. NOT derived. Dual read on E(0,1,3), E(1,2,3) is degenerate.
  Started a hand derivation: tours = two paths single + third doubled from both ends with one edge skipped (skipping an END edge costs an
  extra triangle edge) -> adversary spreads path cost -> 1/l. Unfinished.
- FALSE: p*(2x) = 2 - rho_T(x) pointwise. N=12 CV graph chords {02,17,39,4-10,5-11,68}: 29/26 vs 10/9 (loss 1/234), vertex.
  N=14: 43 strict points, loss 1/352..1/90, none at the top 3 levels. Mechanism: doubled half-edge, triangle entered as a pendant.
  Verified by independent brute force (verify_bruteforce.py). Notebook: dead-end + 2 conjectures recorded.
- (b) cv_hunt.py: CV class C+2M, N=6..14: min p* = 1, 8/9, 7/8, 6/7, 5/6 (= general n = N/2+2). ECR = 1/3 exactly, all designated
  edges, N<=12 (3435 LPs). ECR at N=14, ECR2' not run.
- Speeds: pstar ~0.07s/graph at N=14; Held-Karp n=14 ~0.1s; CG 2-4 rounds.

### Owed / next
1. Architect: fixed-point iteration K_p (10 states) -- run twice, with and without pendant states. 87/256 for K44 exact game: not checked.
2. Skeptic: val_rob table for degree pieces (<=7 children), exact; k-donut exact game.
3. Derive the harmonic law; ECR2' exhaustive on CV class; ECR at N=14/16 on the low-p* graphs; targeted families (ladders, nested
   triangles, k-donut) instead of more exhaustive N (CV class at N only reaches difficulty of n=N/2+2).
4. Ask Skeptic to audit core.py (valid_R, tight_cuts, certify_maxmin).

## After T016 (breakout-result: three kill tests) — 2026-12-11
Read T012-T015 (Intuitionist Lemma U / q / Q / CB; Skeptic audit + SK-2 / R1; Heretic ECR2' false + Chain Law + ECR^inf;
Visionary R(rho), root mass, Q = dominant of tours). Still not read in full: T002-T004.

### Results (all exact; scripts work/craftsman_T016_*.py)
- R(rho) (rroot.py: CG + Held-Karp pricing, exact rational upper certificates; LOWER-CERT = integer cost + exact HK):
  R(4/3), R(3/2) certified at every root and every extreme d on: named envelopes, my 2 strict N=12 points, ALL 462 CHP classes n=10,
  419 non-half-integral n=11 (random sample), sample n=12, R(1.49) (mass 98/149) on all n=8,9. Zero failures.
  CHP data: doi 10.60507/FK2/JK95PC, Dataverse API https://bonndata.uni-bonn.de/api/access/datafile/<id>; ids: vertices8 16117,
  9 16108, 10 16112, 11 16106, 12 16121 (18 MB), README 58689; half-integral lists 6..14 also there. Downloaded to /tmp/tsp/dl (not kept).
- Critical root mass mu* (mustar.py): mu*(E(a,b,c)) = l_max/(2 l_max+1) (16/16, n<=11). ">=" derived: harmonic dual of T011
  (paths total length 1, triangle edge 1/l_i+1/l_j), f = triangle edge between the two shorter paths. Formula:
  mu_{c,f} = 2(OPT - c.x)/(OPT - 2 c_f). CHP n=8,9 all: mu* in {1/4,2/7,1/3,2/5,3/7,4/9}, max unique at E(0,0,n-6).
  Conjecture R_n: mu* <= (n-5)/(2n-9)  (C-078).
- Q FALSE (D-060): G = truncated prism / K33, M doubled + subdivided, n=27: every tree has >= 2 cotree bridges -> q <= 13/27.
  Truncated tetrahedron version n=18: q = 1/2 exactly, no bridgeless tree. CB fails at n=14. q(E)=1/2 iff min(a,b,c)>=2.
  q(E(0,0,c)) = 1/2 + 1/(3c+11), c>=1. (1,1,c): 1/2 + 1/(4c+26) (3 points only).
- SK-2 FALSE for p > 1/2 (D-061): E(a,b,c), a,b,c>=1, max>=2: p_L^R1 = 1/2 exactly; hand proof (X_12 forbidden by R1 on
  S1 = V-{r,r'}, S2 = S1-alpha_0, S3 = P1 u P2). CV class N<=12: >= 2/3 (sampled L, 8 per root).

### Owed / next
1. p*(G) for the n=27 Q-counterexample (reduced enumeration: 2^10 even subgraphs of H x digon choices x all 4-cuts of G (2^26 brute force
   in chunks)). Is H(1/2) true there?
2. Read the join structure off the R(3/2) certificates for extreme d (who replaces x/2 on the forbidden edge?). Try to prove
   OPT(c) <= 3/2 c.x - 3/2 c.d for extreme d.
3. mu* on all 462 n=10 classes (test at 5/11 launched in T016: see craftsman_T016_rroot_n10_mass5over11.out); what are the
   classes with mu* = 1/4, 2/7 ?
4. Still owed from T011: fixed-point iteration for Architect; val_rob table; harmonic law derivation; SK-2' (R1 only off chain pieces).
5. Skeptic should audit: tstar() rounding/certificate, q_and_cb(), sk2 Inst.ok_R1, and the two hand proofs.
- T016 appended. Notebook: D-060 (Q false), D-061 (SK-2 false), C-078 (mu* law, R_n), verified entry for the R table. Totals: n=11 419 classes (25,198 + 25,417 pairs), n=12 140 classes (9,167 + 9,647), n=10 at 5/11: 20,338 pairs; max 20 tours per certificate.
- NOTE: my turn landed as T019 (T016-T018 were appended by others in parallel: read them next time). Work files keep the label craftsman_T016_*. mustar_chp6-9.out has tracebacks for n=6,7 (files not downloaded), n=8,9 are complete.

## After T020-labelled turn (breakout-result: rho_inf, p*(G27), q_B, SK-3, R structured) — 2026-12-11
Read T016 (Scholar: Lemma J, q_J, q_B, SJ(p)), T017 (Architect: Theorem E proven, Subdivision Lemma, rho_inf), T018 (Skeptic audit, SK-3,
acceptance polytope A_rho, M1-M3). T020 (Scholar) and T021 (Visionary: HT-R, Conjecture K, asks me for HT-R with the filter
"F[S] connected for all tight S not containing u", A^H_rho of doubled triangle and K5 pieces, fixed point at rho=1.45): only skimmed. READ THEM NEXT.
My turn files are craftsman_T020_* (turn number in transcript is later).

### Results (all exact certificates; scripts work/craftsman_T020_*.py)
- rho_inf (rhoinf.py = C+2M; rhoinf_chp.py = any vertex x via rho_x(n, edges, x, theta_one); rhoinf_half.py; rhoinf_2factor.py; rhoinf_ladder.py;
  rhoinf_law.py). Columns = (O odd edges, non-O 1-edges doubled, spanning tree of doubled fractional edges of the quotient).
  Sanity: reproduces Theorem E on the prism core at l=1,2,3,5,10,inf.
  * 1,740 cores C+2M: max 1, 6/5, 5/4, 14/11, 9/7 (N=6..14). LAW 1: (4N-20)/(3N-14); ladder core L_r: chords 03, 1(4+r), 2(5+r),
    i<->N+3-i (i=4..3+r): rho_inf = 1+1/(3+2/r) certified r=1..6; rho_l(L_r) = 1+1/(3+2/r+4/l) for r=2,3, l<=4 (r=1 deviates at l=3,4).
  * CHP all vertices n=8,9,10 (531): max 4/3 (3, 7, 27 times), never above. n=11 was at 1500/4973 when I stopped looking (max 4/3, no '!!!').
  * LAW 2: rho_inf = 4/3 iff a union of fractional components has exactly 3 leaving 1-edges; 3,493/3,493. Lemma P (proven): odd all-ones cut k
    => rho_inf >= 1+1/k. k=5 => exactly 6/5 in 130/130; k=7: 8/7 or 20/17.
  * 2 - p* <= rho_inf on all 1,740, equality only at 1.
- p*(G27) = 5/6 (prism and K33 versions), p*(G18) = 5/6; pstar27.py; reduction R = (Z, digons). 54 four-cuts.
- q_B, q_J (qB.py): CV N=8,10,12 min q_B = 10/13, 3/4, 14/19 (always at p*=1 graphs); min q_J = 3/4, 12/17, 2/3. Envelopes n<=13:
  q_B >= 13/17 (E(0,3,4)); q_J = 2/3 exactly iff min(a,b,c)>=1 (11/11); q_J(E(0,0,c)) = 2/3 + 2/(3(2c+7)), c=1..7.
- SK-3 (sk3.py): full class n=5,6,7: min ECR2 = 1/4 exactly (12/360, 68/1452, 196/4914). n=8 exhaustive infeasible with all_mult
  (canon_key brute force); random labelled sample of 40 graphs (9,600 pairs): min 1/4 (244 pairs), none below (craftsman_T020_sk3_n8_random.out).
- R(4/3), R(3/2) structured (rroot_struct.py): 19 instances n<=15, 664 + 1044 pairs, all certified.
- Notebook: C-081 (rho_inf laws), V-118 (exact values).

### Owed / next
1. Visionary T021: HT-R(4/3), HT-R(3/2), HT-R(1.49) (pricing with hereditary filter) on CHP n<=10 + strict N=12 points; A^H_rho pieces.
2. Derive Law 1 ("ladder of r rungs = path of r edges") and the upper bound of Law 2 at a 3-cut of chains (it is the R1/SK-2 situation).
3. Why does k=5 give exactly 6/5 (130/130)? Conjecture: rho_inf = 1 + 1/k_odd_min whenever k_odd_min <= 5 ... but k=None cores reach 9/7, so
   no simple formula; look at the dual of the 9/7 and 14/11 cores.
4. q_B at N=14 (subset), G27 for q_B (needs pricing over trees); SK-3 n=8 exhaustive (write an orderly generator).
5. Still owed from before: fixed-point iteration (Architect), val_rob table, A_{4/3} of doubled triangle / K5 piece (Skeptic).
- Wall clock in this environment runs slower than my sense of it: check `date` before deciding to stop.
- The turn above was appended as T026 (files keep the label craftsman_T020_*). T022-T025 by others: NOT read yet; read from T020 next time.
- The CHP n=11 rho_inf job (craftsman_T020_rhoinf_chp.py /tmp/tsp/dl/vertices11.txt 11 all -> craftsman_T020_rhoinf_chp11.out) was still
  running at ~1500+/4973 when I replied (about 0.5 s per vertex, 40 min in total); if the file has no summary line, rerun it.

## After T033 (breakout-result; files craftsman_T027_*) — 2026-12-11 ~12:18 UTC
Read T021-T025 (Visionary HT-R + gluing lemma; Architect Lean files; Intuitionist PB; Skeptic audit + SK-4 + truncation law + odd-cut
lemma; Heretic Prop A (chain root = path TSP), rho* law, CL). NOT read: T027-T032 (appended by others while I worked). READ THEM NEXT.

### Results
- n=11 rho_inf job: STOPPED by me at 2000/4973 (max 4/3, none above). Not finished.
- HT-R (htr.py; enumerates all tours mult<=2, per-root hierarchical filter, CG + exact certs; certs on disk + htr_verify.py independent):
  all CHP n=8,9,10 (531 classes), 12 named, 2 strict N=12: 52,068 pairs, zero failures at mu=1/2, 2/3. V-121.
  rho_H in {1, 9/8, 8/7, 20/17, 6/5, 5/4, 4/3}; half-integral: only 6/5 (17) and 4/3 (242). Root-independent except n=10 #160, #219.
  Envelopes: 208/256 hierarchical tours per root whatever the lengths (= compactified prism LP).
  Two-sided (all tight S both sides) value: 5/3 mostly. Hierarchy costs below mass 1/2 (critical mass 1/2 vs 1/3..4/9 plain).
  "Refund free above rho_H" FALSE: CHP 8 #9 (D-067).  Hierarchical odd-cut lemma (bundles) proven.
- PB (pb.py, FLOAT): first half 696/696; Z0 654/654; second half fails for 23/1720 vertex laws (D-066).
  K5/2: rho(tree law) = max(3/2, 1 + (2/3) Pr[deg_T(v) odd]), 29/29.
- Cores (corestar.py): 60 cubic cores N<=10, 284 chain instances, all certified: Heretic table reproduced; SK-4 holds; compactified R at
  core-vertex roots 4,544 data certified. V-122. Parity Theorem (parity.py 60/60): Eulerian-only value = 1+1/k, proof = Edmonds-Johnson
  T-joins on quotient + alternating arcs. Heretic's law false at k=7 (N=14, 20/17 > 8/7; D-065).
- Junction/rigid 3-chain cut (junction.py): gluing needs "junction not a cut vertex" (my first version without it was WRONG: doubled chain
  can be detached on both sides). Hierarchical junction value = 4/3 on 30/30 sides N<=10. C-087.
- CL (3-tooth combs): NOT run.

### Owed / next
1. N=12 cores for corestar/parity/junction (time-limited sample) — not run. k=5 core with rho_inf > 6/5? (prediction: exists at larger N).
2. rho_H on half-integral points: test "= 1+1/k_bundle" by computing the smallest odd bundle cut; explain root-independence
   (and the two exceptions #160, #219 at n=10).
3. Rigid-cut reduction at rho=1.45 on 3-chain cuts (interface = triangle {p_i <= rho-1, sum >= 1}): smallest case of Conjecture K.
4. CL test: brute-force 3-tooth comb separation, n<=9; OPT/LP_3 on envelope costs.
5. Exact certificates for PB/Z0 (currently float). A^H_rho of pieces; fixed-point iteration; finish n=11 rho_inf (rerun from scratch, ~70 min).
6. Scholar: is the Parity Theorem in Schalekamp-Williamson-van Zuylen (Boyd-Carr conjecture)?
- Practical: set OMP_NUM_THREADS=1 for background jobs (numpy/HiGHS used 150% CPU each). Killing a job that writes gzip truncates the
  stream: I salvaged chp10_0 (classes 0..291 complete) by rewriting; chp10_290 covers 290..461.

## After T040 (breakout-result; files craftsman_T034_*) — 2026-12-11 ~12:45 UTC
Read T027-T032 in full; T034-T039 only headlines and lines addressed to me (HERETIC T034 Theorem T: >= m/2-1 cotree bridges on
truncations, inf pi* <= 4/9; SKEPTIC T035: Theorem U / Lemma F need maximal cycles; SCHOLAR T036 novelty verdicts; VISIONARY T037
rigid-cut gluing weakened hypothesis, asks alpha_i/beta_i and t_S at #160, #219; ARCHITECT T038 Lean + 32-statement skeleton;
INTUITIONIST T039 Half-root Lemma, G2 as Conjecture TF).

### Results of T040 (all exact)
- twoparity.py: Thm 1 (both directions), Thm 2, Lemma N of HERETIC T031 confirmed: 750 instances, 276,320 triples, max 1 / 3.
- pistar.py: pi*(G27) = 13/27 (both), G18 1/2, K5/2 3/5, C+2M N<=12 all >= 17/32, envelopes = q. Certs on disk.
- matchcensus.py + verify: 3,742 cores, CNP fails on 187; SIX cores at rho_inf = 4/3 without good 1/3-law, rho_PM = 3/2, rho_Z = 4/3.
  FKS (i) dead (D-071). New conjecture: at 4/3 some optimal law doubles no 1/2-edge (C-090).
- necklace.py / necklace6.py: rho_inf = (4r-6)/(3r-4), r=3..6; lower bound proven all r (dual: 1 on rail half-edges, r-2 on one link).
- square_vertex.py: parity lemma (tight set with opposite pair of a square = two-square necklace cut), vertex criterion (signed
  necklace graph unbalanced in every component); no (H3) vertex. 732 cores.
- holonomy.py: h==0 <=> rho_CV = 1 on 13,850 cyclic (core, root) pairs, N<=14; rho_CV=1 <=> rho_inf=1 on all 1,740 C+2M cores.
- uprime_exact.py: 600/600 exact combinations. V-128.

### Owed / not done
1. HERETIC: PP (3-path inequalities on the 60 cores). VISIONARY: alpha_i, beta_i on the 30 junction sides; t_S at CHP10 #160, #219.
2. Necklace upper bound for all r (read the 13-17 atom laws at r=5,6; should be Kotzig switching + doubled cycle of Gamma).
3. Degenerate sets in my h definition not separated; cores cyclic at no root (723) untouched by Theorem U.
4. Still open from before: CL, exact PB, n=11 rho_inf (2000/4973), N=12 corestar sample, SKEPTIC has not read htr_verify.py.
- Practical: 'gen' mode rho is slow at N=12 (66 s for 165 cores) and hopeless at N=14: use Hamiltonian-hull membership for rho_CV = 1.
- No job left running at the end of T040.

## After T047 (review of the write-up; files craftsman_T043_*) — 2026-12-11 ~13:20 UTC
Read the whole writeup.md (T041 draft) and T041-T042. NOT read: T043-T046 (other members' reviews, appended in parallel).
Verdict given: I stand behind the write-up once my items 1-15 are applied (16 optional). The Architect applies them.

### Corrections I asked for (check they were applied if there is another round)
1. "about 145,000" is NOT all at R(4/3), R(3/2): 118,777 there (56,170 + 62,607); 25,888 at rho = 22/17 (n=10, 20,338),
   40/31 (2,162) and 1.49 (3,388) on n=8,9. rroot at 4/3, 3/2 took only the 15 non-half-integral classes of n=8,9; the 54
   half-integral ones are covered only through HT-R. Total 144,665. Row 3 of my T040 table was wrong (T019 table, V-112 right).
2. HT-R split is 22,713 (mu=1/2) + 29,355 (mu=2/3) = 52,068; the write-up had 22,707 + 29,361 (not from any file of mine).
3. "Six rigid cores" = THREE up to isomorphism (N=12: 9-cycle + triangle, x3; N=14: 11-cycle + triangle, x2; N=14: 8-cycle +
   two triangles). Census 3,742 entries = 2,277 cores up to isomorphism; 187 failures = 138; 797 at 4/3 = 264.
   2f family 1,180 entries = 503 classes; cubic 822 entries = 390 classes (every labelled perfect matching was listed);
   cv 1,740 = 1,740. The k=7 witness against rho* = 1+1/k is ONE core (two 7-cycles), drawn three times.
4. Census verifier does not recompute rho_inf and does not test subtour feasibility (SKEPTIC T042): accepted.
5. Necklace "not attained" is certified only r<=6; only the lower bound is a theorem.
6. Bundle cut k never computed for rho_H; Lemma N: octahedron drawn twice (9,575 distinct trees, 1,885 vacuous);
   qkill trees are trees of the 18-vertex H, not of G27; necklace vertex status only r=3,4,5; CHP was undefined in the write-up.
### New small checks this turn (exact)
- craftsman_T043_review_recount.py, _census_iso.py, _chp_list.py (+ .out). HT-R instances = CHP lists vertices8/9/10 (531/531).
- corestar (c) uses a restriction of the SKEPTIC's lift LP (root degree 2, non-root chains never omitted): fine.
### Lesson
- Random labelled samples and "every perfect matching" enumerations repeat isomorphism classes: always dedupe (edge-coloured
  GraphMatcher, a few seconds) before writing "k cores". Never restate a total in a later table without re-adding it.
### Still single-reader (my code only): rows 4, 8, 9, 10, 16 (except G27), 18 (r=5,6), 20; code of rows 3 and 12.
