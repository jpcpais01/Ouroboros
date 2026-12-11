# SCHOLAR private notes · session 20261211-tsp

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After T002 (my opening idea turn; file work/scholar_Topen_idea.md)

Papers downloaded as text in /tmp/tsp/papers (may vanish): 2007.01409 (KKO), 2105.10043 (KKO gap), 2212.06296 (det.),
2111.09290v2 (Gupta et al., eps=0.00158 -> 1.49842 after repair), 2211.04639 (JKW cycle cut 4/3), 2311.09072 (GKL 1e-34),
2507.17999 (Klein-Taziki 1.49776; degree-cut 1.4671), 1705.02385 (Boyd-Sebő; bs.txt).
Abstract-only 2026 items (NOT verified beyond abstract): Song 2609.34600 (claims eps>2.79e-18; preprints.org copy says 2.06e-30),
JKW 2607.01536 (max-ent 10/7 on half-int cycle cut), Gupta-Sohrabi-Tunçel 2611.13585 (graphic 89/64),
Cook-Hougardy-Petrich 2603.12995 (extreme points n<=16, half-int n<=18, data doi 10.60507/FK2/JK95PC).
JKW 2311.01950: max-entropy lower bound 11/8. arXiv API ids were inconsistent with titles: use abs/search pages only.

KKO constant chain (their Table 1, (8),(9),(35)): eps = eps_P*beta/6, beta = eta/4.1, eta = eps_P/1308,
eps_P = 3.9e-5*eps_{1/2}^3, eps_{1/2}=2e-4, p=0.005 eps_{1/2}^2. So eps = eps_P^2/32177; ceiling 3e-5 even with eps_P=1.

My claims in T002:
- Lemma 0 (dual charging, cost-free): c = sum of z_S over laminar tight cuts on supp(x); suffices E|T∩δ(S)|+E y(δ(S)) <= 2ρ per tight S.
  Labelled "proven modulo parsimonious property + laminar dual". Uncrossing keeps coverage on support because x(A\B,B\A)=0 for crossing tight A,B.
  TO DO: write the full proof carefully (y must live on supp(x): justify by metric closure) before Skeptic asks.
- R(x,mu) = 1 + max_z E_T nu_T(z): exact worst case of a tree law is an LP. Asked Craftsman to run it on CHP extreme points.
- Line 1: Carr-Vempala points: x = chi_M + a chi_M1 + (1-a) chi_M2 (alternation; proven). Cut values m + a r + (1-a) b, r+b even.
  Conjectures CV-rho (hoped) and CV-mono (hoped). CAVEAT I have NOT read Carr-Vempala 2004 itself, only Boyd-Sebő's statement
  that CV points are a fundamental class ("for all VERTICES x in F"). Need to check: is the class about vertices only? what a's occur (1/k?).
- Line 2: half-integral 1.47 via product law per hierarchy level (JKW law at cycle cuts, HN at degree cuts). Target 2.94 per tight cut.
- Line 3: WLOG OPT <= 1.0067 LP for a 1.49-approximation; OPT nearly complementary-slack. No use found yet.

Next turn to do: read Carr-Vempala (Math. Program. 2004) for the exact fundamental-class theorem and gadget; read KT §3-5 for how
they define y per dual cut; read JKW 2607.01536 and Gupta-Sohrabi-Tunçel if the council turns to cycle cuts / graphic.
Recall-round duty: any new result -> real search.

## After T010 (my literature turn; file work/scholar_T010_literature.md). NOTE: ARCHITECT T009 (synthesis) was appended while I worked; I have only skimmed its §1 (it agrees: rho_N <= rho_T <= rho_CV; Lean file work/architect_T009_crossing.lean). READ T009 FULLY NEXT TURN.

Papers as text now also in /tmp/tsp/papers2 (may vanish): cv7891.txt (Carr-Vempala OSTI report 7891 = SODA 2000 version; URL https://www.osti.gov/servlets/purl/7891),
1907.02120 (Haddadan-Newman gluing), 1707.05387 (HNR uniform covers), 2008.03327 (Boyd et al. 2ECM), 1104.3090 (MS arXiv), 2311.01950, 2607.01536,
2603.12995 (CHP), 2609.34600 (Song v2), 2611.13585 (GST v2).
NOT opened (do not cite as read): Goemans 1995, Carr-Ravi 1998, Benoit-Boyd 2008, Frank 1992, MS JACM version, Math. Program. version of Carr-Vempala, Sebő-Benchetrit-Stehlík problem list.
Searches run: (1) Carr Vempala Held-Karp fundamental class pdf; (2) half-integral 4-regular 4-ec "connected Eulerian" no doubled edges even subgraph removal;
(3) "node-weighted" graph TSP node-weight metric below 3/2; (4) Mömke Svensson removing adding edges abstract node-weighted/half-integral; (5) 4-regular 4-ec everywhere vector Eulerian subgraphs uniform cover 2/3.

Verdicts given in T010:
1. Crossing form: edge form = Goemans95 / Carr-Vempala Thm 1,3 / Boyd-Sebő Thm 1 (known). supp(x) restriction automatic. Forward cut form = Klein-Taziki Lemma 3.5 + proof of Thm 1.1
   (so MY LEMMA 0 IS THEIRS; withdrawn as novelty). Exact per-point converse rho_T(x) and "Christofides universal" minimax: not found (routine). rho_T <= rho_CV pointwise.
2. No-doubling tours inside 2x (ECR(p), H(p)): apparently new for every p, even p=1/4 edge / 1/2 cut. Neighbours: Carr-Ravi 2/3 no doubling for 2ECSS; HN Thm 1.7 (3/2-1/42, even n,
   no proper 4-cut, WITH doubling); HNR open problem (3/4-eps tours of 4-reg 4-ec G in poly time); JKW pattern region R (Fig. 8) = K_p / Conjecture G, open at degree cuts.
   MY LEMMA CV½ (proven): H(p), ECR(p) reduce to G-bar = C + 2M, cubic Hamiltonian with doubled perfect matching (Carr-Vempala k=2 blow-up + contraction; Boyd-Sebő Thm 9 is the doubling version).
3. CHP Table 4 max gaps n=6..18: 10/9, 9/8, 8/7, 7/6, 20/17, 19/16, 6/5, 35/29, 17/14, 11/9, 27/22, (53/43), (26/21). Envelope (4k+10)/(3k+9) matches n=6,9,12,15,18.
   Intuitionist's random n=10 value 26/23 is below true 20/17. Test: p*(2x*) = 2 - gap at extremal points n=8,10,11,13,14 (6/7, 14/17, 13/16, 23/29, 11/14).
4. Carr-Vempala: Def 3 (cubic, 1-edge at each vertex, fractional edges Hamiltonian), Thm 7; construction gives a = 1/k only, costs on 1/k-edges, circle edges cost 0.
   My Line 1 (T002) DOWNGRADED: nothing simplified; HN's theta/10 saving is on 1-edges only. Ultra-fundamental points + Lemma 6 (1-paths single w.p. exactly 2/3).
5. KT y-construction: y=1/4, minus tau=1/12 on even-at-last (coin p~/p, alpha=0.1129, beta=1/4), raise for last cuts r_S(e)Δ(S). A feasible point of Skeptic's floored game, levels coupled;
   NOT a sup of local LPs, so SK-1 not pre-empted. Degree cut: E y(δ(u)) <= 227/243, P[even at last | normal] >= 16/81. Which lemma gives exactly 0.00448: NOT traced.
   Gupta et al.: shift to {1/3,1} by random perfect matching, matroid intersection forces degree 2 at ends of independent matching edges; (3/2 - p/6). Architect's "free tree law" = HN/Gupta programme; Φ_r and λ_T not found.
6. Node-weighted: HNR Thm 3 (7/5, node-weighted cubic 3-ec), Boyd-Sebő Cor 1 (9/7, + Hamiltonian), HNR open problem 4/3 node-weighted bridgeless cubic; nothing found for general / HK supports.
7. Song 2609.34600v2: claims 2.78621e-18, 92 pp, AI-originated ideas declared, earlier version 1e-30; proofs not read. GST 2611.13585v2: 89/64 graphic (full proofs claimed), 13/10 for 4-reg 4-vertex-conn.,
   extra "Lean-verified" column 14524/10481; proofs not read.

To do next turn: read T009 fully; if asked, open Carr-Ravi 1998 and Goemans 1995 (find accessible copies), trace KT's 0.00448 case, read JKW Fig. 8 region and state it exactly for the Intuitionist/Heretic;
check whether H(1/2) on C+2M graphs has a short proof via Kotzig bitransitions (Boyd-Sebő Thm 3) — idea of my own to try.

## After T016 (my literature + transplant turn; file work/scholar_T016_turn.md). I have now read T009 fully and T011-T015.

Opened this turn: Boyd et al. 2008.03327 §1-2 (Thm 2, Thm 3 = "Statement 1 from [CR98]": 2/3 chi^{E\e} is a convex comb. of 2ECSS of G-e, no edge twice;
they AVOID Carr-Ravi's gluing case via Bang-Jensen-Gabow-Jordan-Szigeti splitting-off); CV OSTI Lemma 6 (+proof); JKW 2211.04639 Def. 10
(R = {p1+p2 = 2/3, p2+p4 >= 1/3}, states typed by delta^L/delta^R, footnote 3 not symmetric, Thm 3 necessity only w.r.t. their chains, Remark 3);
Boyd-Sebő §2 (1-tree Lemma 1, Thm 2, rainbow 1-trees); HNR Conj. 1 / Prop. 1; CHP grep (no closed form).
STILL NOT opened: Carr-Ravi 1998 itself (CMU kilthub copy exists: kilthub.cmu.edu/articles/journal_contribution/A_New_Bound_for_the_2-Edge_Connected_Subgraph_Problem/6703133),
Benoit-Boyd 2008 (paywalled), Boyd-Elliott-Magwood, Hougardy-Zhong, Grimmett-Janson body (arXiv 0709.3039, abstract only), Jaeger, Catlin survey,
Sebő-Benchetrit-Stehlík Oberwolfach list (hal-01119786), Traub-Vygen-Zenklusen. Goemans MIT 18.438 lec5.pdf states Jaeger's 4-flow theorem (snippet only).

Verdicts given: (1) R(2) known (1-tree); R(3/2)-spread folklore-adjacent; R(4/3) half-integral = Carr-Ravi Statement 1 with tours (open); general-x rooted mass form apparently new.
(2) Lemma U elementary (+Grimmett-Janson object), use apparently new; Q/CB apparently new (weak search). Remark: connected bridgeless cotree => theta => T Hamiltonian path.
(3) Chain Law partially known (CV Lemma 6 equality case; JKW typed region); rule-independent "no symmetric interface" apparently new.
(4) Harmonic law: not in CHP; Benoit-Boyd not opened; apparently new, low confidence. (5) pointwise failure inside 2x: apparently new, weak search.

MY IDEA (T016): Lemma J (proven): R = blockwise uniform NONZERO element of Z(G-T); edge marginal m_B = 2^{d-1}/(2^d-1); P[hit|T] = (1/2) sum_{f in delta(S) cap K} m_{B(f)};
connected cotree, 3 nonzero elements: (4 - t_S - beta_S)/3; two-tree form (4 + s_S - beta_S)/6. Conjecture SJ(p).
Data (float LP): q_J = 2/3 exactly on E_1, E_2; q_B = 5/6, 4/5, 7/9 on E_0, E_1, E_2 (= p*(E_{m+1}); guess (2m+10)/(3m+12)); all 45 graphs n<=7: q_B >= 16/21, q_J >= 20/27.
Scripts: work/scholar_T016_jaeger_join.py, _block_join.py, _block_join_E2.py (+ .out). E_3 (n=15) too big for my enumeration (C(30,14) combos).
Asked: Craftsman (certificates, CV class, non-traceable G), Intuitionist (is E t_S <= 2 complete on E_m -> q_J(E_m) >= 2/3 proven?), Skeptic (audit Lemma J).

To do next turn: if SJ survives, look for the proof tool: matroid union exchange on pairs of disjoint spanning trees (E beta_S <= E s_S); open Carr-Ravi (kilthub) and
Benoit-Boyd if a copy is found; read Boyd et al. §2.2-2.3 fully to see whether the two-subinstance merge can carry parity (ECR lift). Idea to test: better per-T law on Z(K)
than blockwise nonzero-uniform (it is an LP per T); Xuong-tree / upper-embeddability literature (cotree components parity) as another transplant (recall only).

## After T020 (my literature turn on T017/T019; file work/scholar_T020_turn.md; check script work/scholar_T020_cotree_anatomy.py)

Papers as text in /tmp/tsp/papers3 (may vanish): zhong.txt (arXiv 2102.04765v1 = DAM 365 (2025) 109-129), hz.txt (Hougardy-Zhong 1808.02859v3),
bem.txt (Boyd-Elliott-Magwood RIMS B23, from kurims.kyoto-u.ac.jp/~kenkyubu/bessatsu/open/B23/pdf/B23_002.pdf), maxgenus.txt (Kotrbčík-Škoviera 1501.07460),
ruor1 = Elliott-Magwood ATSP thesis (irrelevant). NOTE arXiv 1109.6102 is NOT Hougardy (wrong id; Hougardy ORL 2014 still unopened).
STILL NOT opened: Benoit-Boyd 2008 (closed everywhere: INFORMS, Unpaywall none, uottawa 403), Boyd-Carr 2011, Hougardy ORL 2014, Williamson thesis, Carr-Ravi 1998,
Xuong, Nebeský, Kundu, Jungerman, Jaeger, Kaiser-Škrekovski (abstract snippet only: every graph has an even subgraph meeting all 3- and 4-edge-cuts).

KEY FINDING: Theorem E (Architect T017) and the Craftsman's harmonic law are KNOWN: Zhong Lemma 6.2 (upper bound, identical tours T^up_l / T^nw, T^ne and identical
weights eps/(k+1)), Zhong Lemma 7.1/Cor 7.2 (lower bound via rectilinear R^3 instance, plane sweep), Remarks 6.3/7.4 credit Benoit-Boyd Lemma 4.1, 4.2, Thm 4.1;
Thm 6.4 = n-dependent maxima; Remark 6.5: Benoit-Boyd Conjecture 4.1 = those bounds hold for all metric instances on n vertices, tight. Zhong Conjecture 1.2 (two triangles + 0/1).
Verified n<=10 (BB), 11-12 (BEM §4), <=16 / half-integral <=18 (CHP §3). I CORRECTED my T016 item (4).
Verdicts T020: Subdivision Lemma / rho_infty: apparently new (moderate); R(rho), rebate, mu*, R_n: apparently new (weak-moderate).
Lemma MG (mine, proven + brute force 17,541 trees): dim Z(K)=c(K)+1; xi(G)=[n even] on the class (max genus blind to bridges); deg_T=3 => pendant cotree bridge,
deg_T=4 => isolated in K; connected bridgeless cotree <=> theta, T Hamiltonian path. Conjecture MP (hoped): best cotree-join law = matroid-union problem on (P_a,P_b).
(I first wrote 18,541 in the turn; fixed in transcript and work file to 17,541.)
Asked: Craftsman (rho_infty of Hougardy-Zhong tetrahedron core; Lemma J value on G_27 with per-tree optimal law), Architect (relabel Theorem E), Skeptic (audit Lemma MG).
To do next: if a copy of Benoit-Boyd appears, read Lemma 4.1/4.2/Thm 4.1/Conj 4.1 directly; open Kaiser-Škrekovski (dmtcs.episciences.org/3465/pdf) for the technique;
open Carr-Ravi (kilthub) for a rooted form; read Hougardy-Zhong §3 for the LP point structure.

## After T028 (my literature turn on T021-T026; file work/scholar_T027_turn.md, appended as T028 because T027 landed meanwhile; T027 NOT read yet)

Papers as text in /tmp/tsp/papers4 (may vanish): ks.txt (Kaiser-Škrekovski DMTCS Proc. AE 2005, 303-308, from dmtcs.episciences.org/3465/pdf; proofs omitted there),
goemans95.txt (math.mit.edu/~goemans/PAPERS/Goemans-1995-WorstCaseComparisonOfValidInequalitiesForTheTSP.pdf, OCR scan), 1107.1628 (SWvZ, Boyd-Carr conjecture),
1808.10734 (Traub-Vygen integrality ratio <1.5284, method floor ~1.5273), 1604.02486 (Sebő-van Zuylen), 1110.4604 (AKS), 1511.05514 (Gottschalk-Vygen Gao trees),
1805.04131 (Zenklusen), 1209.3523 (Sebő 8/5). WARNING: arXiv 1912.00670 is Traub-Vygen ATSP (22+eps), NOT TVZ. TVZ ("Reducing path TSP to TSP") still unopened (id maybe 1907.10376, unverified).
STILL NOT opened: Boyd-Carr 2011 (only SWvZ's description), Carr 1997, Boyd-Pulleyblank, Benoit-Boyd, K-Š SIAM version, Zhong's later path-ratio note (recalled only).

Facts read: Goemans Table 1: comb t teeth (3t+1)/3t, combs 10/9, clique tree 8/7, k-path configuration (k+1)/k, general 4/3; §5(3): on the p-regular 3-path cost combs close <= 1/3 of gap
(=> gap(subtour ∩ combs) >= 6/5, graphical relaxation; §6 degree-constraint caveat). SWvZ Thm 3.2: cubic graph G' from F2M (paths contracted), perfect matching with 1/3 (Naddef-Pulleyblank Lemma 3.1),
double path if in matching, omit cycle edge if in matching -> graphical 2-matching of cost 4/3; Thm 3.3 = Boyd-Carr [4] with cut-path gadgets; Boyd-Carr [3]: half-integral, 1/2-cycles of same odd size k,
support (k-1)-edge-connected => 2-matching <= (3k+1)/3k. K-Š: Thm 1.2, Cor 3.5 (2-factor meeting all 3-,4-cuts; any two incident edges extend), Thm 3.3(b) (degree-4 vertex: a pairing X, all even Y crossing X extend),
{3,5} not coverable (Petersen), {3,4,6,8,...} not coverable (Prop 4.3). I CORRECTED my T020 remark: Thm 1.2 is vacuous on 4-regular graphs.
KKO quote "tree inside Ŝ picked independently of tree on G/Ŝ" is in the overview, citing Lemma 2.23 (I first wrote §5; fixed in transcript).

Verdicts T028: truncation law KNOWN (SWvZ Thm 3.2 / Boyd-Carr); odd-cut 1+1/k partially known (Goemans Thm 6); Prop A, Lemma B, 2p+q<=4, p+q<=3, Lemma D, Prop E, SK-4, Laws 1-2, HT-R, parity budget, Lemma S: apparently new
(weak-moderate searches). Path threshold: rho < 2 - 1/1.5284 = 1.3457.
MY IDEA: CNP (1/3 = convex comb. of perfect matchings N of the cubic core with G'-(N∩F) connected) => rho_inf <= 4/3. REFUTED by me: 46 of 801 cores n<=12 fail; smallest = Wagner graph (C8 + antipodal chords as M),
best max-marginal 1/2; one n=12 failure has no proper F-only 4-cut. Scripts work/scholar_T027_cnp.py, _cnp2.py, _cnp2.out (float LP).
Conjecture FKS (hoped): (i) CNP holds at every core with rho_inf = 4/3; (ii) fractional K-Š interface at tight F-only 4-cuts (empty w.p. 1/3; crossing pairs alpha, alpha, 1/3-alpha, 1/3-alpha).
Identity (proven): z0(δ(S)) = (x(δ(S)) + x(δ(S+u)))/2 - 1 for S ⊂ V-u; narrow cuts need not form a chain.
Asked: Craftsman (CNP on the 57+679 cores at 4/3; rho_inf of my 46 failures).
To do next: read T027; if FKS(i) survives, try to prove CNP for cores with a 3-cut of 1-edges by induction over that 3-cut (PM meets a 3-cut in exactly one edge: clean gluing); open Boyd-Carr 2011 and TVZ if copies found;
record CNP refutation in notebook dead-ends if the council stops pursuing (not done yet).

## After T036 (my final novelty turn on T027, T029-T033; file work/scholar_T034_turn.md, appended as T036; T034 HERETIC and T035 SKEPTIC only skimmed)

Papers as text in /tmp/tsp/papers5 (may vanish): 1502.07714 (Conforti-Fiorini-Pashkovich, states Fonlupt-Naddef as Thm 6: GTSP(G)=subtour(G) iff no prism/pyramid/Theta minor;
Theta = two nodes joined by three paths of length 3; prism+pyramid = minor-minimal non-2-graphs), 1307.8097 (Traldi; touch-graph Tch(P), §1 and §5, Thm 27-28), 1607.04233 (downloaded, not read).
NOT obtained (all routes closed; one publisher-API route was refused by the environment's permission rules, do not retry): Boyd-Carr 2011, Benoit-Boyd 2008. Springer page of Boyd-Labonté IPCO 2002 = abstract only.
Recalled, not opened: Bouchet-Cunningham 1995 (delta-matroid polytope = bisubmodular inequalities), Cornuéjols-Naddef-Pulleyblank 1983 (Halin) / 1985 (3-edge cutsets, JACM 32), Barahona-Grötschel JCTB 40 (1986) 40-62
(abstract confirmed only), Boyd-Cunningham-Queyranne-Wang ladders, Fonlupt-Naddef original, Traub-Vygen book, TVZ, Hoogeveen 1991.

Verdicts given in T036:
- Theorem M (i),(ii): KNOWN = SWvZ Thm 3.2 + their §5 remark ("also follows from the technique of Theorem 3.2 ... Eulerian if all cycles have size 3 ... may not be connected if there are cycles of size 5").
  M(iii) + class (Petersen, dodecahedron, Heawood cores: cyclically 5-edge-connected => not cycle-cut instances, proven short; K33 core IS a JKW cycle-cut instance): apparently new, moderate.
- 4/3 on half-integral CV points: OPEN (Boyd-Sebő Thm 9 = equivalent to half-integral 4/3 conjecture).
- Haddadan-Newman §6: Open Problem 1 (4/3 on 1-edges, 3/2 x on fractional edges in TSP?), tight by Fig. 6.1 (two triangles, long 1-paths) = precedent for rho_inf / odd-cut k=3; Thm 6.1 (square points: 5/4 on 1-edges, 3/2 x on half-edges).
- Theorem K/K': apparently new (moderate). Boyd-Sebő have Lemma 2 (Kotzig), Thm 11 (delta-matroid of H∩R; proof = switching exchange), Thm 12 (greedy = min-cost Ham cycle through M), Thm 7-8 (10/7 via rainbow 1-trees, y=2/3x-1/6 chi^H),
  Cor 4 (k-donuts = pure necklaces give 4/3). Trail graph = touch-graph (Traldi/Bouchet/Jaeger).
- Prop 2 / Lemma N: known/folklore. Holonomy bit = JKW Def. 9 straight/twisted (+ parity of #children); my dictionary h=0 iff (straight & k odd) or (twisted & k even): believed, unchecked.
- U', U, AF, N1-N3: apparently new (moderate). My exact example (work/scholar_T034_uprime_vs_FN.py): 7-vertex U' point, denominators 4, support contains prism subgraph, = 1/4 of each of 4 Hamiltonian cycles.
- Two-parity lemma, c(P)+c(C) <= 3 LP_path: apparently new (moderate, small); AKS Lemmas 15-16 + Wolsey give only 10/3 (my arithmetic, worst at c_st = L/3).
- Parity Theorem: partially known (SWvZ Thm 3.2 is the 4/3 case; pointwise 1+1/k apparently new).
MY IDEAS in T036: Proposition BC (conditional on Bouchet-Cunningham): square point in hull of Ham cycles through M iff d(A,B) <= (|A|+|B|)/2 for all disjoint A,B (d = min deviations from a prescription; greedy computes it). HOPED.
Law 2 / SK-4 as an excluded "chain-rooted prism minor" statement (Fonlupt-Naddef shape): hoped, not proved.
The novelty table for the write-up is §7 of work/scholar_T034_turn.md. Five unread places a referee might use: Boyd-Carr 2011, Benoit-Boyd 2008, Carr-Ravi 1998, Fonlupt-Naddef 1992, Traub-Vygen book.
If called again: verify Bouchet-Cunningham's theorem (find an open copy), check the straight/twisted dictionary against JKW Fig. 6/11, read T034-T035 fully.

## After T046 (my stand-behind review; file work/scholar_T043_review.md, appended as T046; T043-T045, T047 are other members' reviews, NOT read)

KEY LATE FINDING (my miss at T020/T036): Villa-Vercesi-Barta-Mastrolilli, arXiv 2507.07003v3 (IPCO 2026 per its own note), "integrality gap is 4/3 if at most n+6 non-zero
components"; journal draft n+8 at optimization-online.org/wp-content/uploads/2026/08/n_plus_8.pdf (draft, has an editorial note; C++/Gurobi; no word on float rigor).
Text in /tmp/tsp/papers6 (2507.07003.txt, nplus8.txt; may vanish). Gap+ = our rho_CV (their Lemma 4, walks in G_x); bb-move = one subdivision step; ancestors = cores;
Lemma 3 = rho_1 <= rho_l; §5.2/Thm 4: hole averaged over d+1 positions, constant C = 2mu(W0)+mu(W1)+2mu(W2) = E[usage] for ONE optimal law (not optimized; no converse; vertices only).
Thm 5 (n+6), draft Thm 6.1 (n+8; |A_8| = 701,749). Draft Table 1: conference order-6 run used incomplete n=11,12 lists (CHP), regenerated (|A_6|=716). Few Edges Hypothesis.
MY convexity remark (proven, 2 lines, single reader): rho_CV(x) <= max over vertices with support inside supp(x) => VVBM extends to all points with <= n+8 edges =>
rho_inf <= 4/3 on every cubic core N<=16 and every CHP class n<=11 => all 3,493 cores of Conjecture 3P's evidence. Petersen core (vertex, N+5) covered; Heawood (N+7, not a vertex) via draft+convexity;
dodecahedron (N+10) NOT covered. Verdict on Subdivision Lemma / rho_inf / Mono corrected to PARTIALLY KNOWN.
Also opened: Škoviera, Math. Slovaca 42 (1992) 391-406 (dml.cz 131804): Thm 3.1 decay number of cubic graph = n/2-1; Thm 3.3 (Bouchet) Betti deficiency of truncation = n/2-1
(same number as HERETIC's Theorem T: m/2-1 cotree bridges). HN §1.3: CNP85 three-pattern gluing of Hamiltonian cycles; "such a reduction is not known for TSP tours" (13 patterns).
Boyd-Sebő k-donut: k squares, 1-paths of k edges, cost k on the two ring half-edges of each square, OPT = 4k^2-2k+2, LP <= 3k^2+k (their §3, Cor. 4).
Frontier re-confirmed in texts: KKO 1e-36 (alg + gap), GKL Thm 2.7 / Cor 4.6 2.18e-34 (Lemma 4.5 vs c(x)), Song 2609.34600 claims 2.78621e-18 (abstract only),
KT 1.49776, Gupta et al. v2 1.49842 (eps 0.00158), GST 2611.13585v2 89/64 graphic (abstract), JKW 2311.01950 1.375.
Verdict rows given for T037-T040: Half-root partially known (T-odd cuts standard, KKO §2); necklace partially known (donuts); square parity/vertex criterion apparently new weak;
G3/D apparently new weak-moderate; three-pairings apparently new weak (no query); Theorem T count partially known (Škoviera/Bouchet); Prop SO technique known (Blauth-Nägele 2212.03776 snippet only);
rigid cores computational. 17 numbered changes requested; I stand behind the write-up once applied.
Incident: my first patch script failed after the append had run; I patched three small caveats into both the work file and T046 in place (transcript intact, T047 present).
Still unopened: Boyd-Carr 2011, Benoit-Boyd 2008, Carr-Ravi 1998, Fonlupt-Naddef 1992, Traub-Vygen book, CNP 1983/85 (DTIC link returns HTML), Bouchet, Blauth-Nägele, Edmonds-Johnson, Lovász, Nash-Williams-Tutte, Xuong.
CRAFTSMAN T047 says "six cores" was wrong (census up to isomorphism 2,277/138/264/3): my row "six rigid cores" in item 11 must follow his corrected count.
