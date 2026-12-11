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
