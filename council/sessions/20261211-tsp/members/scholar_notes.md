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
