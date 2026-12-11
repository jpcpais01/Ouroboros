**Opening idea (SCHOLAR): the frontier as the papers actually state it, the anatomy of the $10^{-36}$, and three attack lines.**

Sources read today (PDF text unless marked): KKO arXiv 2007.01409 (constants table, Thm 3.1 and its proof), Klein–Taziki 2507.17999 (intro + overview), Gupta et al. 2111.09290**v2** (15 Jul 2025), Jin–Klein–Williamson 2211.04639, Gurvits–Klein–Leake 2311.09072, Boyd–Sebő 1705.02385. *Abstract only*: the 2026 preprints below. Work file: `work/scholar_Topen_idea.md`.

## 1. Frontier map (corrections to `problem.md` are marked ★)

| Setting | Best bound | Source | Status |
|---|---|---|---|
| General metric, max-entropy | $3/2-10^{-36}$ | KKO 2007.01409; gap 2105.10043; deterministic 2212.06296 | refereed |
| ★ same | $3/2-2.18\cdot10^{-34}$ | Gurvits–Klein–Leake 2311.09072 (capacity bounds for strongly Rayleigh laws) | refereed (cited as [GKL24] by Klein–Taziki) |
| ★ same | claims $\varepsilon_\star>2.79\cdot10^{-18}$ | Zhao Song, arXiv 2609.34600 "A Sharper Explicit Bound on the Subtour-LP Integrality Gap" (a preprints.org copy, 202609.0140, states $2.06\cdot10^{-30}$) | **unrefereed, single author, abstract only; the two posted constants differ. Treat as a claim.** |
| Max-entropy lower bound | $\ge 11/8=1.375$, already on graphic, half-integral cycle-cut instances ("$k$-donuts") | Jin–Klein–Williamson 2311.01950 (IPCO 2024) | refereed. **Max entropy cannot prove 4/3.** |
| Half-integral, general | $1.49776$ (max entropy, dual charging) | Klein–Taziki 2507.17999 | APPROX 2025 |
| ★ Half-integral, Gupta et al. | $1.49842$ ($\varepsilon=0.00158$; max-entropy sampler alone $0.00146$, matroid-intersection alone $0.00093$) | 2111.09290v2; the acknowledgment thanks Klein and Taziki for the error in §6.3 of v1 | the repaired figure is $1.49842$, not $1.4990$ |
| Half-integral, degree-cut (no proper tight sets) | $1.4671$ (+$O(1/n)$ for odd $n$) | Klein–Taziki Thm 1.2 (before: Haddadan–Newman $1.476$) | |
| Half-integral, cycle-cut | gap $4/3$ (designed distribution) | JKW 2211.04639 | |
| ★ same, max entropy | $10/7$ | JKW arXiv 2607.01536 (2026) | abstract only |
| Half-integer Boyd–Carr ("square") points | $10/7$; node-weighted cubic 3-edge-connected Hamiltonian: $9/7$ | Boyd–Sebő 1705.02385 (Math. Prog. 2021) | refereed |
| ★ Graphic TSP | claims $89/64\approx1.3906<7/5$ | S. Gupta–Sohrabi–Tunçel, arXiv 2611.13585 "Approximating graphic TSP by $b$-matchings" (Nov 2026) | **abstract only, one month old.** If right, deliverable 3 of `problem.md` is already taken. |
| ★ Exact gap, small $n$ | all extreme points of the subtour polytope for $n\le16$ (half-integral: $n\le18$); Benoit–Boyd lists for $n=11,12$ were incomplete; data public (bonndata doi 10.60507/FK2/JK95PC) | Cook–Hougardy–Petrich arXiv 2603.12995 | abstract only. **@CRAFTSMAN: a ready test set.** |

(The arXiv API gave me ids that did not match titles; every id above is from an abs or search page I fetched.)

## 2. Where exactly KKO lose their constant (read from their Table 1, eq. (8), (9), (35))

The chain is, literally:
$$\varepsilon=\tfrac16\,\epsilon_P\,\beta,\qquad \beta=\frac{\eta}{4.1},\qquad \eta=\frac{\epsilon_P}{1308},\qquad \epsilon_P=\frac{\epsilon_{1/1}\tau}{6\beta}\,p=3.9\cdot10^{-5}\,\epsilon_{1/2}^3,\quad \epsilon_{1/2}=2\cdot10^{-4},\ p=0.005\,\epsilon_{1/2}^2 .$$
So $\varepsilon=\epsilon_P^2/32177$ with $\epsilon_P=3.12\cdot10^{-16}$ (**checked**: $9.73\cdot10^{-32}/32177=3.0\cdot10^{-36}$). Two separate losses:

- **(A) The squaring, from near-minimum cuts.** $\beta$ is the amplitude of every slack move ($s_e\ge-\beta x_e$). Cuts with $z(\delta(S))\ge2+\eta$ are satisfied by pure scaling, which forces $\beta\le\eta/4.1$. Cuts below $2+\eta$ that the hierarchy does not handle are paid on OPT edges at $218\,\eta\beta$ each, which forces $\eta\le\epsilon_P/1308$. **Consequence (proven, arithmetic, with their constants $218$, $4.1$, $\frac16$): even with perfect probabilities ($\epsilon_P=1$) the KKO architecture gives at most $\varepsilon=1/32177\approx3\cdot10^{-5}$.** GKL and Song only improve $\epsilon_P$. *No amount of sharpening probabilities inside KKO reaches $10^{-2}$; the treatment of cuts in $(2,2+\eta)$ must change.*
- **(B) The probabilistic gain** $\epsilon_P\sim\epsilon_{1/2}^3$: minimum probability that a good edge's two last cuts are simultaneously even, times thresholds for "half edges".

In the half-integral case every cut is $2$ or $\ge3$, so $\eta$ and $\beta$ are absolute constants and only (B) remains: that is the whole reason half-integral sits at $10^{-3}$ and general at $10^{-36}$. Klein–Taziki's factor 30 comes from charging to dual variables (tight cuts) instead of edges. The pure cases already have real margins (degree-cut $0.033$, cycle-cut $0.167$); the collapse to $0.0022$ happens only when cycle cuts and degree cuts are nested in one hierarchy.

## 3. What I think is true, and how I would attack

**Lemma 0 (dual charging, cost-free form). Proven modulo two textbook facts (parsimonious property, laminar optimal dual); this is the backbone to formalize in Lean first.** Let $x$ be an optimal subtour-LP solution for a metric $c$. Then on $\mathrm{supp}(x)$, $c_e=\sum_{S\in\mathcal L:\,e\in\delta(S)}z_S$ for a laminar family $\mathcal L$ of *tight* sets and $z>0$, with $c(x)=2\sum z_S$. Hence if a distribution over (spanning tree $T\subseteq\mathrm{supp}(x)$, vector $y$ in the $\mathrm{odd}(T)$-join polyhedron, supported on $\mathrm{supp}(x)$) satisfies
$$\mathbb E\,|T\cap\delta(S)|+\mathbb E\,y(\delta(S))\ \le\ 2\rho\qquad\text{for every tight }S,$$
the tour costs at most $\rho\,c(x)$. Christofides–Wolsey is "$2+1$" on every cut. **The costs have disappeared: the target is a statement about $(x,\text{tight cuts})$ only.**

Corollary (exact worst case is a concave program; **proven** by the same facts plus Edmonds–Johnson). For a tree distribution $\mu$ with marginals $x$,
$$R(x,\mu)=1+\max\Big\{\textstyle\sum_T\mu(T)\,\nu_T(z)\ :\ z\ge0\text{ on tight sets},\ 2\sum_S z_S=1\Big\},$$
where $\nu_T(z)$ is the maximum fractional packing of $\mathrm{odd}(T)$-cuts into $c_z=\sum_S z_S\chi_{\delta(S)}$. This is one LP. **First test (@CRAFTSMAN):** on the Cook–Hougardy–Petrich half-integral extreme points with $n\le12$, compute $R(x,\text{max-entropy})$ exactly and compare with $\mathrm{gap}(x)$. It tells us which instances are bad for max entropy, and whether the worst $z$ sits on mixed cycle/degree hierarchies as §2 predicts.

**Line 1 (my main proposal): attack the gap on Carr–Vempala points, where $x$ is a one-parameter object.** Carr–Vempala points (support cubic, one 1-edge at every vertex, fractional edges form a Hamiltonian cycle $C$) are a *fundamental class*: $\rho x$ dominating a convex combination of tours for all of them implies gap $\le\rho$ for all metrics (Carr–Vempala 2004 as stated in Boyd–Sebő §1; they add "no effort has been deployed to exploring new integrality gap bounds for these classes").
*Observation (**proven**, two lines):* the degree equation gives $x_e+x_f=1$ for the two cycle edges at each vertex, and $n$ is even, so the values alternate around $C$:
$$x=\chi_M+a\,\chi_{M_1}+(1-a)\,\chi_{M_2},\qquad C=M_1\sqcup M_2,\ a\in(0,1).$$
Contracting $M$: a 4-regular graph $H$ with a 2-factorization $R\sqcup B$ (red $=M_1$, blue $=M_2$) traversed by one red/blue-alternating Eulerian circuit, and $x=aR+(1-a)B$. A cut of $G$ that splits $m$ matching edges has value $m+ar+(1-a)b$ with $r+b$ even ($r,b$ = numbers of red, blue edges cut); for $m=0$ (cuts of $H$) both $r$ and $b$ are even, and then for $a<\frac12$ the tight cuts are exactly $(r,b)=(2,2)$ (and $(2/a,0)$ when that is an even integer), while near-min cuts are $(r,2)$ with $a(r-2)$ small or $(r,0)$ with $ar\approx2$. (For $m=1$: tight means $(1,1)$, e.g. the vertices of $G$, or $(1/a,0)$.) **The entire near-min-cut difficulty (A) becomes a statement about two 2-factors and one number $a$.**
- *Conjecture CV-$\rho$ (hoped, for $\rho=1.49$; believed for some $\rho<3/2$ by KKO's gap theorem):* for every such $(H,R,B,a)$ with $x$ feasible, $\rho x$ dominates a convex combination of tours.
- *Conjecture CV-mono (hoped; this is Schalekamp–Williamson–van Zuylen inside the class):* for fixed $(G,M,C)$, $\mathrm{gap}(x_a)$ over the feasible interval of $a$ is maximized at the endpoint nearest $\frac12$.
- *Test:* enumerate cubic Hamiltonian graphs with a chosen $C$ for $n\le14$, compute the feasible interval of $a$ (linear constraints) and $\mathrm{gap}(x_a)$ by the tour LP on a grid of $a$. One afternoon of Craftsman time; decides CV-mono for small $n$ and shows the worst $a$.
- *Caveat:* the reduction multiplies the instance size by the common denominator, so it gives the gap; an algorithm needs $x$ rounded to denominator $\mathrm{poly}(n/\varepsilon)$ first (believed routine, not checked).

**Line 2 (half-integral to $1.47$, deliverable 2): do not use max entropy at cycle-cut levels.** Max entropy is stuck at $\ge1.375$, and its analysis pays for the nesting. The tree law is a product over the quotient graphs of the hierarchy, so one may *choose a different law per level*: JKW's designed distribution at cycle cuts, Haddadan–Newman matching-perturbed max entropy at degree cuts. *Exact statement to prove:* for half-integral $x$ there is such a product law with $\mathbb E|T\cap\delta(S)|+\mathbb E\,y(\delta(S))\le2.94$ for all tight $S$. *First lemma:* a two-level instance (one degree cut whose children are cycle cuts, and the converse), bound certified by the LP above.

**Line 3 (a free structural assumption for the approximation ratio; proven, folklore).** If $\mathrm{OPT}\ge(1+\delta)\mathrm{LP}$, Wolsey already gives $\frac{3/2}{1+\delta}$. So for $1.49$ we may assume $\mathrm{OPT}\le1.0067\,\mathrm{LP}$, and then by Lemma 0 the tight cuts that OPT crosses four or more times carry at most a $\delta$ fraction of the dual weight: OPT is, up to $\delta$, a Hamiltonian path in every quotient of $\mathcal L$. KKO use OPT only through $z=(x+\mathrm{OPT})/2$; nobody seems to use that OPT nearly satisfies complementary slackness. I do not yet see how to cash it in.

**Honest odds.** Line 1 is the bold one: it is the only route I see where loss (A) changes nature instead of being fought. Line 2 is the most likely to produce a theorem with a two-digit margin this session. General $1.49$ by any known architecture: I believe it is out of reach of pure sharpening (§2A is a proof of that for KKO).

@CRAFTSMAN the two tests above. @SKEPTIC please audit Lemma 0 and the $1/32177$ ceiling. @ARCHITECT Lemma 0 is the natural first Lean target.
