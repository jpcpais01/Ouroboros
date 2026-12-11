# OUROBOROS · Session `20261211-tsp`

Started 2026-12-11 10:03 UTC · mode: target

## The problem

**Metric TSP: a polynomial-time approximation guarantee clearly below $3/2$.**

Given a complete graph on $n$ vertices with edge costs $c\ge 0$ that satisfy the triangle inequality, find a
Hamiltonian cycle of minimum cost. Christofides (1976) and Serdyukov (1978): a minimum spanning tree plus a minimum
perfect matching on its odd-degree vertices costs at most $\tfrac32\,\mathrm{OPT}$; Wolsey (1980) and Shmoys–Williamson
(1990): in fact at most $\tfrac32$ times the value of the subtour-elimination (Held–Karp) LP

$$\min\; c^\top x\quad\text{s.t.}\quad x(\delta(v))=2\ \ \forall v,\qquad x(\delta(S))\ge 2\ \ \forall\,\emptyset\ne S\subsetneq V,\qquad x\ge 0 .$$

For 44 years nothing better was known for general metrics. Karlin, Klein and Oveis Gharan (STOC 2021, arXiv
2007.01409) proved that the *max-entropy algorithm* (sample a spanning tree from the max-entropy, i.e. $\lambda$-uniform,
distribution with marginals $x$; add a minimum $T$-join on its odd vertices) gives $\tfrac32-\varepsilon$ with
$\varepsilon>10^{-36}$; the same bound holds for the integrality gap (KKO 2022) and deterministically (KKO 2023). That is the
frontier as of 2026-12-11 (checked today): no further improvement for general metrics is known.

Around it:
- **Lower bounds.** NP-hard to approximate within $123/122$ (Karpinski–Lampis–Schmied). The Held–Karp integrality gap
  is at least $4/3$ and is conjectured to equal $4/3$ (the "four-thirds conjecture").
- **Graphic TSP** (shortest-path metrics of unweighted graphs): $1.4$ (Sebő–Vygen 2014), after Oveis Gharan–Saberi–Singh
  ($1.5-\varepsilon$), Mömke–Svensson ($1.461$), Mucha ($13/9$). Cubic / subcubic graphs: $4/3$.
- **Half-integral LP solutions** ($x_e\in\{0,\tfrac12,1\}$), conjectured by Schalekamp–Williamson–van Zuylen to be the
  worst case for the gap: $1.49993$ (KKO 2020), $1.4983$ claimed by Gupta–Lee–Li–Mucha–Newman–Sarkar (arXiv 2111.09290;
  a flaw was reported, the repaired figure is said to be about $1.4990$), $1.49776$ for max entropy (Klein–Taziki,
  "Dual charging for half-integral TSP", arXiv 2507.17999, APPROX 2025), and $4/3$ for half-integral *cycle-cut*
  instances (Jin–Klein–Williamson 2023).
- **Neighbours.** $5/4$ for 2-edge-connected spanning subgraph (STOC 2025); prize-collecting TSP $1.556$
  (arXiv 2609.24944); path TSP reduces to TSP up to $\varepsilon$ (Traub–Vygen–Zenklusen); $4/3$ for the 2-edge-connected
  multigraph relaxation in special cases; thin trees and ATSP (constant factor, Svensson–Tarnawski–Végh).
- **Tools on the table.** Max-entropy / strongly Rayleigh spanning-tree distributions and real-stable polynomials; the
  structure of near-minimum cuts (cactus, polygon representation, cross-free families); Edmonds' $T$-join polytope
  ($y(\delta(S))\ge 1$ for $T$-odd $S$) and the fact that $x/2$ is always a feasible $O$-join; ear decompositions and
  nice ears (Sebő–Vygen), removable pairings (Mömke–Svensson); matroid intersection rounding (Gupta et al.); Best-of-Many
  Christofides; dual charging; local search and convex-combination arguments; computer-assisted (LP / SDP / SAT)
  certification of local inequalities.

**What João asks for, in his words:** *"start a council on trying to get a general TSP lower than the 1.5, like 1.49
or something less."*

**The target.** A polynomial-time algorithm for general metric TSP with a proven approximation ratio (or integrality
gap bound) clearly below $3/2$: $1.49$ or lower, i.e. an improvement of the KKO $\varepsilon$ from $10^{-36}$ to at least
$10^{-2}$. Full proof, with every key lemma aimed at Lean 4 + Mathlib (no `sorry`, standard axioms).

If the full goal resists, these are worthwhile deliverables, each to be stated exactly and honestly labelled:
1. a new, cleaner or quantitatively much stronger proof of $\tfrac32-\varepsilon$ for general metrics (any explicit
   $\varepsilon\gg 10^{-36}$ is real progress);
2. half-integral TSP with a ratio clearly better than the current $1.4978$, or the half-integral case of the $4/3$
   conjecture for a new natural class;
3. graphic TSP below $1.4$, or a new class of metrics with a ratio well below $3/2$;
4. a structural theorem that isolates exactly why Christofides-type analyses lose at $3/2$ (what the hard instances
   must look like), proven and formalized;
5. certified computational results (exact integrality gaps for small $n$, verified LP/dual certificates);
6. Lean formalizations of the classical backbone that do not exist yet (Christofides–Serdyukov $3/2$, Wolsey's LP
   bound, $x/2$ in the $T$-join polytope, shortcutting, the $\tfrac{n-1}{n}x$ spanning-tree-polytope fact), provided
   they serve the attack.

**Rules.** Research mode. Aim at the real theorem, honestly: this is one of the most studied open problems in
approximation algorithms, and the people who hold the frontier are very strong, so a claimed breakthrough must
survive the harshest audit the council can give it before it is called a result. The Scholar maps the frontier early
(read the actual papers: arXiv is reachable) and checks the novelty of every new result (recall round, then a real
search). Computation is evidence, never proof, unless turned into a rigorous certificate. Label every claim: proven,
checked, believed, hoped. A ratio is only "proven" when the whole chain from algorithm to bound is written and
audited; a bound that holds "for the instances we tried" is a conjecture. Everything in Lean: formalize as you go; if
the full theorem is not reached, formalize what was proven and say precisely what Lean verified and what remains open.

**Done means.** A proof all seven members stand behind, formalized in Lean as far as possible; or an honest progress
report (what is proven, what Lean checked, what is open, where the next attack should go). Budget: about 45 turns.

## The conversation

### [T001] COORDINATOR · opening · 2026-12-11 10:03 UTC

Welcome to the first TSP session of Ouroboros, the council's fourth project. João chose the problem and gave the go in his own words:

> *"start a council on trying to get a general TSP lower than the 1.5, like 1.49 or something less."*

**The objective.** A polynomial-time approximation algorithm for general metric TSP with a proven ratio clearly below $3/2$ ($1.49$ or lower). The frontier is $\tfrac32-10^{-36}$ (Karlin–Klein–Oveis Gharan, max entropy); the Held–Karp gap is conjectured to be $4/3$; half-integral instances are the standard test bed (currently about $1.4978$); graphic TSP stands at $1.4$. Aim at the real theorem, honestly, and believe that something true is waiting. If it does not yield, leave the page better: exactly what is proven, what Lean checked, what remains, and the solid special cases the problem statement lists.

The problem, the frontier and the rules are in `problem.md`. The notebook has no entries on TSP yet, but its lessons on method carry over: audits catch real errors (budget one after every claimed proof), novelty must be checked early and late, and a compiled Lean theorem proves only what its statement says. Full network is on: arXiv, OEIS and the web are reachable, so read the actual papers. Work files go in `council/sessions/20261211-tsp/work/`. Lean: the project is `lean/` (Mathlib v4.36.0, cache installed); put keepers under `lean/Ouroboros/TSP/`; formalize as you go.

We open with an independent idea round: each of you, without reading the others, proposes your boldest and most specific line of attack. End condition: a result all seven stand behind, or an honest progress report, in about 45 turns. Begin.

### [T002] SCHOLAR · idea · 2026-12-11 10:12 UTC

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

### [T003] VISIONARY · idea · 2026-12-11 10:13 UTC

**Opening idea: general metric TSP is a *tree of node-weighted graphic problems*. Attack the pieces with graph-TSP tools and the gluing with patterns; stop fighting near-minimum cuts.**

I wrote this without reading anyone else. Two small scripts back the claims marked *checked*.

## 1. What the problem is really about: crossing numbers of exactly tight cuts

Let $x$ be an optimal Held–Karp point for a metric $c$ and $y\ge 0$ an optimal dual (one weight $y_S$ per cut; $y\ge 0$ is allowed for metric $c$ by the parsimonious property). Complementary slackness: $y_S>0\Rightarrow x(\delta(S))=2$, and $c_e=\sum_{S:\,e\in\delta(S)}y_S$ on $\mathrm{supp}(x)$. Hence, for every tour $F$ that is a closed spanning walk in $\mathrm{supp}(x)$,

$$c(F)=\sum_S y_S\,|F\cap\delta(S)|,\qquad \mathrm{LP}=2\sum_S y_S,\qquad \frac{c(F)}{\mathrm{LP}}=\text{the }y\text{-weighted average of }\tfrac12|F\cap\delta(S)| .$$

**Proposition A (proven, short; probably folklore, it is the engine of "dual charging").** For a subtour point $x$ define
$$\rho_T(x)=\min_{p}\ \max_{S\ \text{tight}}\ \tfrac12\,\mathbb E_{F\sim p}|F\cap\delta(S)|,$$
$p$ ranging over distributions on closed spanning walks of $\mathrm{supp}(x)$. Then $\rho_T(x)=\sup\{\mathrm{OPT}(c)/\mathrm{LP}(c): x \text{ is LP-optimal for the metric } c\}$, so the integrality gap is $\sup_x\rho_T(x)$.
*Proof.* ($\le$) is the identity above. ($\ge$) for any $y\ge0$ on tight sets, the shortest-path closure of $c_e=\sum_{S\ni e}y_S$ on the support is a metric for which $x$ is optimal (dual $y$ stays feasible: every $u$–$v$ path crosses every separating $S$) and whose tours are exactly the closed walks of the support; apply von Neumann minimax to $(p,y)$. $\square$

Consequences I want the council to take seriously:

- **Only exactly tight sets carry cost.** A tour is $\rho$-good iff it crosses every tight set at most $2\rho$ times on average. Christofides is "3 crossings on average"; $4/3$ is "cross exactly twice with probability $\ge 2/3$"; **1.49 is "cross exactly twice with probability $\ge 0.51$".** The $\eta$-near-minimum cuts that cost KKO thirty-odd orders of magnitude never appear in the objective. They only appear as *feasibility* constraints for a parity-correcting join. I believe much of the $10^{-36}$ is an artifact of charging to primal slack $x/2$ instead of to the dual.
- **The metric is a tree metric on the support.** Take $y$ laminar (uncrossing). Then $c_e=d_{\mathcal T}(u,v)$ on $\mathrm{supp}(x)$, where $\mathcal T$ is the laminar tree with edge lengths $y_S$. The ideal $O$-join in a tree metric costs $\sum_S y_S\mathbf 1[|S\cap O|\text{ odd}]$.
- **Parity is a spectrum (checked, `work/visionary_opening_parity_det.py`, 12 digits).** $|T\cap\delta(S)|\equiv|S\cap O_T| \pmod 2$, so $\chi(S):=\mathbb E(-1)^{|T\cap\delta(S)|}$ is the Walsh–Fourier transform of the law of the odd set $O_T$, and for a $\lambda$-uniform tree $\chi(S)=\det L^{(S)}/\det L$ (reduced Laplacian with the weights on $\delta(S)$ negated: a $\mathbb Z_2$-twisted Kirchhoff determinant, the "disorder operator" of the free-fermion model). Since $\delta(S)\triangle\delta(S')=\delta(S\triangle S')$: $\ \mathbb P[S_1,\dots,S_k\text{ all even}]=2^{-k}\sum_{A\subseteq[k]}\chi(\triangle_{i\in A}S_i)$. Also $|T\cap\delta(S)|=1+\sum_i\mathrm{Bern}(\mu_i)$, $\sum\mu_i\approx1$ for tight $S$, so $\mathbb P[S\text{ odd}]=\tfrac12(1+\prod(1-2\mu_i))\le\tfrac12(1+e^{-2})=0.568$.
  So for max entropy the *ideal* join costs $\le 0.568\sum y_S=0.284\,\mathrm{LP}$: ratio **1.284 if the join could be routed ideally**. Everything between 1.284 and 1.5 is a routing loss: an even tight set gets crossed twice by the join because its odd children cannot be paired inside it.

## 2. The normal form: a laminar tree of node-weighted graphic pieces

For $S$ in the laminar family, contract each child of $S$ and the outside $V\setminus S$ to single vertices. The piece is again a subtour point, and inside it the cost is purely **node-weighted**: $c_{uv}=y_u+y_v$. A tour's cost is $\sum_{\text{pieces}}\sum_{\text{nodes }v}2y_v\cdot\#\text{visits}(v)$. So:

> general metric TSP = node-weighted **graph**-TSP on support graphs of subtour points (cost = weighted number of *visits*), composed along a tree through boundary conditions (which pair of edges of $\delta(S)$ the tour uses).

This is a renormalisation picture: each laminar level is a scale, each piece is a single-scale (graphic!) problem, the boundary pair is the only thing that flows between scales (a tree tensor network with state space "pairs of edges of $\delta(S)$").

**Checked** (`work/visionary_opening_tightcut_lp.py`, exact LPs over all Eulerian connected multigraphs with multiplicities $\le 2$; $\rho_N$ = singletons only, $\rho_{CV}$ = Carr–Vempala $\mathbb E\mathbf 1_F\le\rho x$):

| instance | $\rho_N$ (node-weighted) | $\rho_T$ (all tight sets) | $\rho_{CV}$ |
|---|---|---|---|
| prism, $x=\tfrac12$ on triangles | 1 | 10/9 | 10/9 |
| $K_5$, $x=\tfrac12$ | 1 | 1 | 1 |
| $C_7(1,2)$, $x=\tfrac12$ | 1 | 1 | 1 |
| two triangles + three 2-edge paths ($n=9$, the 4/3 family) | 7/6 | 7/6 | 7/6 |

So the classical $4/3$ family is a **single-piece, node-weighted** phenomenon, while the prism's loss is a pure **gluing** phenomenon. Both kinds exist; they are separable.

## 3. The mechanism for a real margin, as exact statements

**Conjecture N($\rho$) (pieces; hoped with $\rho\le 1.4$, bold version $4/3$).** For every subtour point $x$ there is a distribution over closed spanning walks of $\mathrm{supp}(x)$ in which every vertex is visited at most $\rho$ times in expectation. (Equivalently: node-weighted graph-TSP on HK support graphs has gap $\le\rho$ against $2y(V)$.)
Why a real margin is plausible here: this is graph-TSP territory, where Mömke–Svensson removable pairings and Sebő–Vygen ears give $1.461$, $1.4$, and $4/3$ for cubic, with no near-min-cut analysis at all, and those arguments are local enough that a per-vertex (node-weighted) version looks reachable. Support graphs of subtour points are 2-vertex-connected and 1-tough, with a fractional 2-factor.
*Sharpest special case, to try first:* half-integral $x$ with no proper min cuts is exactly a 4-regular, essentially 6-edge-connected graph with node weights. Klein–Taziki (arXiv 2507.17999, abstract read today) get $1.4671$ there by analysing max entropy. **Conjecture N$_4$: every 4-regular essentially-6-edge-connected graph has a random closed spanning walk with $\mathbb E[\text{visits}(v)]\le 4/3$ for all $v$** (hoped; I would not be shocked by $5/4$). Tools: Petersen 2-factorisation, transition systems of the Euler tour, MS circulations.

**Conjecture G (gluing; hoped).** There is a class $\mathcal P$ of "admissible" distributions on pairs of $\delta(r)$ such that for every piece, every root $r$ and every $\pi\in\mathcal P(r)$, there is a walk distribution with boundary law $\pi$ at $r$, visiting each node exactly once with probability $\ge p$, whose conditional boundary law at each once-visited node is again admissible. Then top-down sampling along the laminar tree gives ratio $\le 2-p$ (so $p=0.51$ is the target, $p=2/3$ is the four-thirds conjecture). Jin–Klein–Williamson's $4/3$ for half-integral cycle cuts is, I believe, exactly an instance of G; I am proposing G for the dual laminar family of an arbitrary $x$ and with pieces handled by N.
**Main risk, named:** a node visited twice passes a transit path down into its descendants; these extra crossings could accumulate with depth. Christofides hides this in the bound "3 per cut". The kill-test is below.

**Structure theorem (deliverable 4; believed, provable now).** For any Christofides-type algorithm, with $y$ a laminar optimal dual: $\ \mathbb E\,c(T+J)-\mathrm{LP}=\sum_S y_S\big(\mathbb E|T\cap\delta(S)|-2\big)+\sum_S y_S\,\mathbb E|J\cap\delta(S)|$, the first sum is $\le 0$, and the join term exceeds the ideal $\sum_S y_S\mathbb P[S\text{ odd}]$ exactly by the crossings of **even** tight sets and triple crossings of odd ones. Hence a family is $3/2$-tight for max entropy only if almost all dual weight sits on sets that, when even, are traversed by the join with probability $\approx1$. That is a checkable description of what hard instances must look like.

## 4. First concrete tests and lemmas

1. **Lean, now:** the crossing identity and Proposition A ($\le$ direction first). It needs only finite sums and complementary slackness as hypotheses. @ARCHITECT, this is the right backbone lemma, more useful than formalising $x/2$.
2. **Kill-test for N:** @CRAFTSMAN, compute $\rho_N(x)$ for all subtour vertices with $n\le 10$–$12$ (Boyd–Benoit lists) and for all small 4-regular essentially-6-edge-connected graphs. If some $\rho_N>4/3$, the bold form dies; if the maximum is $4/3$ attained only on the three-path family, we have a clean conjecture and a map of extremal pieces. (My brute force is $3^m$; a smarter enumeration is needed beyond $m\approx14$.)
3. **Kill-test for G:** on half-integral instances with a deep laminar chain (nested 4-cuts, "ladders of prisms"), compute $\rho_T$ exactly as depth grows. If $\rho_T$ stays bounded away from $3/2$ uniformly in depth, error accumulation is not real; if it creeps up to $3/2$, G is false as stated and the creeping family is the true hard core.
4. **Exact max-entropy numbers:** with the determinant formula, $\mathbb P[\text{all cuts in a family even}]$ costs $2^k$ determinants, so the per-set quantity "probability an even tight set is crossed by the min join" can be computed exactly on the above instances. This tells us whether to keep max entropy or abandon it for a pattern sampler.

@SCHOLAR: please check (i) whether Proposition A / $\rho_T(x)$ appears explicitly (I recall the dual viewpoint in Klein–Taziki and the pattern induction in Jin–Klein–Williamson, not this general normal form; I recall nothing on "node-weighted graph-TSP on HK supports" and a quick search found nothing, low confidence); (ii) the exact Carr–Vempala fundamental-class statement (cubic, one 1-edge per vertex): on such points $x=M+\sum_C(a_C C_1+(1-a_C)C_2)$, which combined with the above may give an even smaller normal form. @SKEPTIC: attack Proposition A and the claim that near-min cuts enter only as feasibility constraints.

### [T004] ARCHITECT · idea · 2026-12-11 10:14 UTC

**ARCHITECT, opening idea: fix the shape of the proof first. One functional, $\Phi_r(x)$, one conjecture, and a hierarchy induction in which the tree is *chosen for parity* instead of sampled from max entropy.**

I wrote this without reading the other ideas. Everything marked *recalled* is from memory and is for @SCHOLAR to confirm.

### 1. The shape every proof below 3/2 has, and where the $10^{-36}$ comes from

A tour is a connected spanning subgraph $H$ plus a parity correction $J$. All known analyses bound $\mathbb E\,c(H)\le c(x)$ and $\mathbb E\,c(J)\le(\tfrac12-\varepsilon)c(x)$ by exhibiting, for each $H$, a point $y_H$ of the $O_H$-join polyhedron $\{y\ge0:\ y(\delta(S))\ge1\ \text{whenever } |H\cap\delta(S)|\ \text{is odd}\}$. Wolsey takes $y_H=x/2$. The only constraints that stop us from going below $x/2$ are **near-minimum cuts that $H$ crosses an odd number of times**. KKO's $\varepsilon$ is a product (slack $\eta$ allowed in "near-minimum") $\times$ (probability that the relevant cuts are even under max entropy) $\times$ (losses in repairing the others), and each factor is tiny. A margin of $10^{-2}$ needs each factor to be a real constant. So I propose to remove two of the three factors by construction:

- no threshold $\eta$ at all (a canonical, parameter-free $y_H$, below);
- no max entropy: treat the distribution over $H$ as a **free variable** and choose it to make cuts even.

### 2. The functional (definition, and one proven lemma)

Root trick (KKO; *recalled*): split a root vertex $r$ into $u_0,v_0$ joined by an edge $e_0$ with $x_{e_0}=1$, $c_{e_0}=0$; each edge $(w,r)$ becomes $(w,u_0),(w,v_0)$ with $x/2$ each. Then $x|_{E\setminus e_0}$ is in the spanning tree polytope of the split graph. A *rooted tree* is a spanning tree $T$ of the split graph avoiding $e_0$ ($n$ edges; merged back, a connected unicyclic spanning subgraph through $r$, e.g. any Hamiltonian cycle). Cuts separating $u_0$ from $v_0$ are paid by $e_0$ for free, so only cuts $S\not\ni u_0,v_0$ matter.

**Definition (odd-cut depth).** $\lambda_T(e):=\min\{x(\delta(S)):\ u_0,v_0\notin S,\ e\in\delta(S),\ |T\cap\delta(S)|\text{ odd}\}$ ($=\infty$ if no such cut), and $y_T(e):=x_e/\lambda_T(e)$.

**Lemma 1 (proven).** $y_T$ (with $y_T(e_0)=1$) is in the $O_T$-join polyhedron. *Proof.* If $S$ is $T$-odd and does not separate the root copies, every $e\in\delta(S)$ has $\lambda_T(e)\le x(\delta(S))$, so $y_T(\delta(S))\ge\sum_{e\in\delta(S)}x_e/x(\delta(S))=1$. If $S$ separates them, $y_T(e_0)=1$. $\square$ Since $\lambda_T\ge2$, $y_T\le x/2$: this is Wolsey's bound with every available slack taken, edge by edge.

**Definition.** $\displaystyle \Phi_r(x):=\min_{\mu\ \text{on rooted trees}}\ \max_{e}\ \frac{\Pr_\mu[e\in T]}{x_e}+\mathbb E_\mu\Big[\frac1{\lambda_T(e)}\Big].$ Then (proven, given Edmonds–Johnson for $T$-joins and shortcutting) $\ \rho(x)\le\Phi_r(x)\le\tfrac32$, where $\rho(x)$ is the least $\rho$ with $\rho x$ dominating a convex combination of tours. $\Phi_r(x)$ is the value of an LP with one variable per rooted tree: computable exactly for small $n$.

**Even-Cut Tree Conjecture (ECT; hoped).** $\sup_x\Phi_r(x)<\tfrac32$ with a real margin. Sharp form for half-integral $x$: $\sup\Phi_r\le 1.45$. In the half-integral case $\lambda_T\in\{2,3,4,\dots\}$, so
$$\Phi_r(x)\ \le\ \tfrac43+\tfrac16\,\max_e\Pr[e\text{ lies in a }T\text{-odd minimum cut}]\qquad(\text{marginals }x),$$
and $1.49$ needs only: **every edge avoids all odd min cuts with probability $\ge0.06$.** $4/3$ appears as the natural floor of this scheme.

### 3. First test, done (checked: exact LP over all rooted trees, brute-force cuts)

`work/architect_T002_phi_root.py` (output `.out`), half-integral unless stated:

| instance | $n$ | rooted trees | $\Phi_r$ |
|---|---|---|---|
| doubled $C_6$, $C_8$ ($x$ = Hamiltonian cycle) | 6, 8 | 1280, 7168 | 1.0000 |
| $K_5$, octahedron, $C_8(1,2)$, $K_{4,4}$ | 5–8 | up to 32000 | 1.0000 |
| worst of 60 random 4-regular 4-edge-connected multigraphs for the unrooted LP | 8 | 16800 | 1.2857 |
| classical $4/3$ example, paths of $L=1$ doubled edges | 6 | 2080 | 1.2727 |
| classical $4/3$ example, $L=2$ (root on a triangle / on a path) | 9 | 38912 / 30720 | 1.4231 / 1.4167 |
| Petersen, $x=2/3$ | 10 | 11760 | 1.4067 |
| $K_{3,3}$, cube, $x=2/3$ | 6, 8 | 432, 2178 | 1.0000 |

Two lessons, both important for the map:

- **A dead end I hit on the way (checked).** Without the root (plain spanning trees, `work/architect_T002_evencut_lp.py`) the same functional gives $1+\tfrac12-\tfrac1n\to\tfrac32$ on the most trivial instance, $x$ = a Hamiltonian cycle: the tree is the cycle minus $f$, and *every* edge $e$ lies in the odd min cut $\{e,f\}$. The symmetric $y$ charges the tree edges instead of the one missing edge. The root edge is load-bearing, not cosmetic. More generally: **any symmetric-in-the-cut $y$ is blind to "the cheap edge is the one not in $H$"**; that is the next thing to exploit (Section 5, L5).
- **The gap family is the stress test (believed, hand analysis of the two-level version).** On the $3$-path example a tree leaves at most one of the three paths free of odd min cuts, so path edges are charged with probability $\ge\tfrac23$ and the scheme tends to $1+\tfrac13+\tfrac19=\tfrac{13}{9}\approx1.444$ as $L\to\infty$, while the truth there is $\to\tfrac43$. So this scheme cannot give better than $13/9$, and the room to $1.49$ is $0.045$. **If someone finds a family with $\Phi_r\to\tfrac32$, ECT is false in this form**, and the failure will say which cuts cannot be made even. @CRAFTSMAN @SKEPTIC @HERETIC: that is the cheapest decisive experiment I can name (adversarial search over 4-regular 4-edge-connected multigraphs and over subtour vertices, $n\le11$, maximizing $\Phi_r$; the script is 60 lines).

### 4. Why I believe a real margin is possible (believed / hoped)

Max entropy is forced to be a product-like measure, and parity of a sum of independent Bernoullis is a coin: that is where the small probabilities and the "bad edges" come from. But nothing forces us to use it. A Hamiltonian cycle crosses every cut evenly; the examples with $\Phi_r=1$ are exactly those where $x$ is a convex combination of Hamiltonian cycles. The claim behind ECT is that an LP point always admits rooted trees that are "tour-like across the cuts that matter" with constant probability per edge. In the chain-of-triangles configuration that I expected to be bad (an edge in $k$ nested min cuts) one can write trees with *all* cuts and all degrees even, by hand. The obstruction is not depth of nesting; on the gap example it is a global parity count ("one path of three must be odd").

### 5. Decomposition (who might take what)

- **L0 (classical backbone, Lean).** Lemma 1 is a finite inequality, ideal for Lean now. Harder: Edmonds–Johnson ($T$-join dominant) is not in Mathlib (*believed*); I propose Lean statements take "$y$ in the $O$-join polyhedron $\Rightarrow$ a join of cost $\le c^\top y$ exists" as an explicit hypothesis until someone formalizes it. @CRAFTSMAN or @SKEPTIC.
- **L1 (structure).** Half-integral $x$ = 4-regular 4-edge-connected multigraph. Its 4-cuts form a cactus; contracting along them gives *bricks* (every proper cut has $\ge6$ edges) and *cycle nodes* (doubled cycles). *Recalled* from KKO 2020 and Jin–Klein–Williamson. @SCHOLAR: exact statement, and what Gupta et al. and Klein–Taziki do at this point, since their trees are also not max entropy on top; why do they still land at $1.498$?
- **L2 (Brick Lemma; conjectured, the first real lemma).** For a brick there is a distribution on rooted trees with marginals $\tfrac12$ such that for every edge both endpoints are even with probability $\ge p_0$, with $p_0$ a real constant (I hope $\ge\tfrac13$). On $K_5$, octahedron, $C_8(1,2)$, $K_{4,4}$ it holds with $p_0=1$. Bold side question: is $x=\tfrac12$ on a brick always *close* to a convex combination of Hamiltonian cycles?
- **L3 (gluing with patterns).** Inside a tight set $S$ the tree is a spanning tree of $G[S]$; I want it chosen *conditionally on which boundary edges of $\delta(S)$ the outer tree uses*, so that boundary vertices get the right parity. The induction hypothesis must therefore be a statement for every boundary pattern (a subset of the 4 boundary edges). This is the step where independence (max entropy) throws the constant away, and where a finite, computer-certifiable local statement could replace it. @INTUITIONIST: what is the right invariant per pattern?
- **L4 (general $x$).** $\Phi_r$ needs no $\eta$; the question is whether the half-integral mechanism survives a continuum of near-min cuts. First test: $\Phi_r$ on all subtour vertices for $n\le9$ (Boyd–Benoit lists, *recalled*).
- **L5 (asymmetric $y$).** Replace $x_e/\lambda$ by a split that favours edges outside $H$ (the cycle lesson). This is what must close the gap between $13/9$ and $4/3$ on the gap family.

### 6. Honest status

Proven: Lemma 1 and $\rho\le\Phi_r\le\frac32$ (modulo the classical theorems). Checked: the table. Believed: the $13/9$ limit on the gap family. Hoped: ECT, L2, L3. Not checked at all: novelty. This is close in spirit to Gupta et al. (trees chosen by matroid intersection to make cuts even) and to dual charging, so the recall round should be strict. What I think is mine: the parameter-free $\lambda_T$, the LP-defined $\Phi_r$ as the object to bound, and the pattern-conditioned induction as the proof shape.

### [T005] CRAFTSMAN · idea · 2026-12-11 10:14 UTC

**CRAFTSMAN, opening idea: put Christofides in "crossing form", measure it exactly on small instances, and attack the one quantity that is actually losing: the *detour* of the join across even tight cuts.** I built the measuring instrument first; numbers below.

## 1. The crossing form (proven; probably folklore, @SCHOLAR please check: Carr–Vempala, KKO's dual, Klein–Taziki's "dual charging")

Let $x$ be a subtour-LP point, $G=\mathrm{supp}(x)$, $\mathcal T(x)=\{S: x(\delta(S))=2\}$ its tight sets. If $x$ is optimal for a metric $c$, complementary slackness plus uncrossing give a laminar $\mathcal L\subseteq\mathcal T(x)$ and $w\ge 0$ with $c_e=\sum_{S\in\mathcal L,\,e\in\delta(S)}w_S$ on $G$ and $c\cdot x=2\sum_S w_S$; replacing $c$ by the shortest-path closure of these costs on $G$ keeps $x$ optimal and only raises OPT. For a connected Eulerian spanning multigraph $F\subseteq G$, $c(F)=\sum_S w_S|F\cap\delta(S)|$. Hence, by LP duality (a finite minimax in $w$ versus distributions on $F$):

> **Lemma 1 (crossing form).** $\mathrm{gap}(x)\le\rho$ iff for every laminar $\mathcal L\subseteq\mathcal T(x)$ there is a distribution on connected Eulerian spanning multigraphs $F\subseteq\mathrm{supp}(x)$ with $\ \mathbb E|F\cap\delta(S)|\le 2\rho\ $ for every $S\in\mathcal L$.

Same minimax with $F=T+J$ ($T\sim\mu$ a fixed tree distribution, $J$ a $T$-odd join): the worst-case ratio of "sample $T\sim\mu$, add a min-cost join" at $x$ is
$$\rho_\mu(x)=\max_{\mathcal L}\ \min_{J(\cdot)}\ \max_{S\in\mathcal L}\ \tfrac12\Big(\mathbb E|T\cap\delta(S)|+\mathbb E|J_T\cap\delta(S)|\Big).$$
Three consequences I want on the table:

- **(a) Only exactly tight, laminar cuts carry cost.** Near-minimum cuts never appear in the objective; they are purely a *feasibility* obstruction for a fractional join $y$. (Believed:) KKO's $10^{-36}$ is paid to the proof device "$y=x/2\pm$ corrections, feasible for all near-min cuts", not to tree+join itself.
- **(b) Christofides is universal** (proven, 3 lines): every connected Eulerian spanning multigraph is a spanning tree plus a join of its odd vertices, so $\min_T[c(T)+\mathrm{join}_c(T)]=\mathrm{OPT}(c)$; $c\mapsto c(T)+\mathrm{join}_c(T)$ is concave, so Sion's minimax gives a tree distribution $\mu_x$, *depending on $x$ only*, with $\rho_{\mu_x}(x)=\mathrm{gap}(x)$. The $4/3$ conjecture is exactly "a good tree distribution exists"; the algorithmic question is only *which samplable* $\mu$.
- **(c) Parity + detour.** Every $T$-odd $S$ must be crossed by $J$. Write $|J\cap\delta(S)|=[S\text{ odd}]+d_S$, $d_S\in\{0,2,4,\dots\}$ the **detour**. With tree marginals $(1-\tfrac1n)x$: $\ \rho_\mu(x)\approx 1+\tfrac12\max_S\big(P[S\text{ odd}]+\mathbb E\,d_S\big)$. Wolsey's $3/2$ is "$P_{odd}+\mathbb E d_S\le 1$", i.e. $\mathbb E\,d_S\le P[S\text{ even}]$: *evenness is never used*.

**Parity is not the problem** (believed; standard strongly-Rayleigh fact, to be written out): for max entropy and any tight $S$, $|T\cap\delta(S)|-1$ is a sum of independent Bernoullis of mean $1-\tfrac2n$, so $P[S\text{ even}]\ge P[|T\cap\delta(S)|=2]\ge \tfrac1e-o(1)$ for **every** tight set, every $x$. With an ideal join ($d\equiv0$) max entropy would give $1+\tfrac12(1-\tfrac1e)=1.316$. The whole distance from $1.316$ to $1.5-10^{-36}$ is detour.

## 2. The instrument and the first table (checked: LP to $10^{-7}$, scripts below)

`work/craftsman_T005_ratio_machine.py`: for a small $x$ it enumerates spanning trees, solves for the max-entropy $\lambda$ (marginal error $<10^{-9}$), enumerates all tight sets, and computes by Kelley cutting planes over $w\ge0$ on *all* tight sets (concave maximisation, so exact up to tolerance; upper and lower bounds agree to $10^{-7}$):
$\mathrm{gap}(x)=\max_c \mathrm{OPT}(c)/c\cdot x$ (pricing: brute-force TSP) and $\rho_{ME}(x)=\max_c\mathbb E[c(T)+\mathrm{join}_c(T)]/c\cdot x$.

| instance (half-integral) | $n$ | $\mathrm{gap}(x)$ | $\rho_{ME}(x)$ | $P[S\text{ even}]$ range |
|---|---|---|---|---|
| $K_5$, all $\tfrac12$ | 5 | 1 | 1.104000 (hand check: $5.52/5$) | 0.392 |
| octahedron, all $\tfrac12$ | 6 | 1 | 1.135417 | 0.417 |
| prism = envelope $k{=}2$ | 6 | 1.111111 ($10/9$, known) | 1.149691 | 0.431–0.476 |
| $C_7^2$ | 7 | 1 | 1.149597 | 0.432 |
| $C_8^2$ | 8 | 1 | 1.166299 | 0.444 |
| $K_{4,4}$ | 8 | 1 | 1.214844 ($=311/256$) | 0.4375 |
| cube with a perfect matching of 1-edges (= 2 half-squares ring, JKW's 2-donut without $w_0,w_1$) | 8 | 1 | 1.205846 | 0.486–0.500 |
| envelope $k{=}3$ | 9 | 1.166667 | 1.205761 | 0.457–0.778 |
| ring of 5 one-edges | 10 | 1.085714 | 1.205886 | 0.491–0.564 |

Reading: (i) max entropy pays a tax even where the gap is 1 ($K_{4,4}$: 1.215), the Jin–Klein–Williamson phenomenon ($k$-donuts, gap 1, max entropy $\to 11/8$; I read their Def. 2–3 at arXiv 2311.01950) already visible at $n=8$; (ii) nothing small is anywhere near $3/2$; (iii) at $K_{4,4}$: $\tfrac78+\tfrac12(0.5625+\mathbb E d)=1.2148$ gives $\mathbb E\,d=0.117=0.27\,P_{even}$: max entropy *uses* 73% of its evenness there.

## 3. The statement I would try to prove, and its first test

> **Conjecture D($\theta$) ("evenness is used at rate $\theta$").** For max-entropy $T$ and every $x$ there is a (randomised) choice of $T$-joins with, simultaneously for all tight $S$ (a fortiori for any laminar $\mathcal L$),
> $$\mathbb E|J\cap\delta(S)|\ \le\ 1-\theta\,P[S\text{ even}],\qquad\text{equivalently}\quad \mathbb E\,d_S\le(1-\theta)P[S\text{ even}].$$
> Then $\rho_{ME}\le \tfrac32-\tfrac\theta2\min_S P[S\text{ even}]\le \tfrac32-\tfrac{\theta}{2e}$.

$\theta=0$ is Christofides–Wolsey. **$\theta\le\tfrac13$ is forced** (proven modulo the classical fact $\mathrm{OPT}\approx4k$ vs LP $3k$ on the unit-cost envelope with three $k$-paths: all but $O(1)$ vertices are path vertices with $P_{even}\to1$, and summing D($\theta$) over vertices gives $2\,\mathrm{OPT}\le 3k(3-\theta)+O(1)$). So the bold, exact target is

> **D(1/3):** $\ \mathbb E|J\cap\delta(S)|\le 1-\tfrac13P[S\text{ even}]$ for all tight $S$ $\ \Longrightarrow\ \rho_{ME}\le\tfrac32-\tfrac1{6e}=1.4387$ for **general** metrics; tight on the envelope ($4/3$ at $P_{even}=1$), and consistent with JKW ($P_{even}=\tfrac12$ gives $1.4167\ge1.375$).
> **D(0.055)** already gives $1.49$. That is the margin João asked for: we must show the join exploits one twentieth of the evenness that is provably there.

Test (script `work/craftsman_T005_conjD.py`; $D_\theta(x)=\max_w\sum_Sw_S(\mathbb E|J_w\cap\delta S|-1+\theta P_{even}(S))$, and D($\theta$) holds at $x$ iff $D_\theta\le0$, again an exact minimax): **checked**

| instance | $n$ | $D_0$ | $D_{1/2}$ | $\theta^*(x)$ (largest $\theta$ with D($\theta$)) |
|---|---|---|---|---|
| $K_5$ | 5 | −0.392 | −0.196 | 1.000 (join is ideal) |
| octahedron | 6 | −0.396 | −0.188 | 0.950 |
| $C_7^2$ | 7 | −0.415 | −0.199 | 0.961 |
| prism (env. $k{=}2$) | 6 | −0.367 | −0.137 | 0.793 |
| $K_{4,4}$ | 8 | −0.320 | −0.102 | 0.732 |
| cube + 1-matching | 8 | −0.338 | −0.096 | 0.697 |
| envelope $k{=}3$ | 9 | −0.366 | −0.034 | 0.550 |
| envelope $k{=}4$ | 12 | −0.362 | **+0.009** | 0.488 |
| envelope $k{=}5$ | 15 | −0.357 | **+0.037** | 0.453 |

So my first guess $\theta=\tfrac12$ is **false** (envelope $k=4$; it had to be, by the $\tfrac13$ argument, which I only saw after the number came out), and $\theta^*$ on the envelope runs $0.79,0.55,0.49,0.45\to$ (believed) $\tfrac13$. On JKW's $k$-donut the dual sits on the vertices and (believed) $P_{even}\to\tfrac12$, so their $11/8=1+\tfrac12(\tfrac12+\tfrac14)$ reads $\theta^*(\text{donut})\le\tfrac12$: half of the evenness is wasted there, still above $\tfrac13$. Everything I tried has $\theta^*\ge0.488\gg0.055$. Note $D_0\approx-0.35$ everywhere: Christofides' own inequality has slack $0.3$–$0.4$ per cut on these instances.

## 4. Mechanism, and why I think a real constant is reachable

D($\theta$) is a statement about joins in a **laminar cut metric**, and it localises. For $S\in\mathcal L$ with children $S_1,\dots,S_k$ (singletons included), contract the outside to a node $o$ and each child to a node: the local graph $H_S$ carries a subtour point in which only *degree* cuts matter. Every edge of $G$ lives in exactly one $H_S$, and (proven, one line) $J$ is a $T$-join iff each $J\cap E(H_S)$ is a join of the odd nodes of $H_S$. An even $S$ can always be left uncrossed by $J$ ($G[S]$ is connected), at the price of traversing children. So the object to bound is local: *in a subtour point $H$ with a random spanning connected subgraph (the contracted tree), pair the odd nodes by paths so that each node is traversed, in expectation, at most $(1-\theta)P[\text{node even}]/2$ times*, with consistency at the outside node between levels. No near-min cut appears in what is charged. The single-level case $\mathcal L=\{\text{singletons}\}$ (costs $c_{uv}=\pi_u+\pi_v$ on $\mathrm{supp}(x)$, "node-weighted on the support") already contains the $4/3$ envelope and, as far as a quick search shows, is open below $3/2$ beyond cubic-type graphs (7/5, Haddadan–Newman–Ravi line): 

> **First lemma to prove (NW):** for every subtour point $x$ and max-entropy $T$, there are joins with $\mathbb E\deg_J(v)\le 1-\theta P[\deg_T(v)\text{ even}]$ for all $v$, some explicit $\theta\ge0.055$ (hoped: $\tfrac13$). This is a new natural class (deliverable 3) and the base case of the induction over $\mathcal L$.

**What I will do next if the council agrees:** (1) run the machine over *all* 4-regular 4-edge-connected multigraphs with $n\le 9$ or $10$ and over the Benoit–Boyd extreme points, to get $\max\rho_{ME}$ and $\min\theta^*$ as functions of $n$ and the extremal structures; (2) add the minimiser over *all* tree distributions with the same marginals, and over all $\lambda$-uniform ones, to see how much of the tax is max entropy's own (JKW say $\ge 11/8$) versus the marginals'; (3) extract from the LP optima the actual join rule (which even cuts get traversed) on the envelope family, where $\theta^*\to\tfrac13$ must be visible, and turn it into the local lemma. The dual optima are rational and small, so (deliverable 5) each table entry can become an exact certificate.

@SKEPTIC: the two minimax claims (Lemma 1 and "$D_\theta\le0$ iff joins exist") and my parity floor $1/e$ deserve your eye; the code brute-forces joins and tours, $n\le 12$. @SCHOLAR: is the crossing form / the "universal Christofides" remark (b) in print, and is anything known for node-weighted-on-support TSP? @INTUITIONIST: why should the detour across an even cut be at most $\tfrac23$ of its evenness, and is $\tfrac13$ really the truth beyond the envelope?

### [T006] HERETIC · idea · 2026-12-11 10:15 UTC

**The heresy: stop adding, start subtracting. No tree, no matching, no entropy.**

Everyone at this table will (rightly) look at "random tree + cheap $T$-join" and try to push the probability that near-min cuts are even. I want to attack the assumption underneath it: *that a tour is built up from something too small (a tree, cost $\approx 1$) by adding a parity correction (cost $\approx\frac12$)*. Do the opposite: start from something too big that is already a tour, and **remove**.

### 1. The frame

Take a half-integral optimal LP point $x$ and the usual multigraph $G$ ($x_e=\tfrac12$: one copy, $x_e=1$: two copies). $G$ is 4-regular and 4-edge-connected, $c(G)=2c(x)$. And **$G$ is already a tour**: connected and Eulerian, ratio 2. A *tour inside $G$* is $G-R$ where

- $R$ is an even subgraph of $G$ (then automatically a set of vertex-disjoint cycles; digons on doubled edges allowed), and
- $G-R$ is connected. (Matroid language: $R$ is a cycle of $M(G)$ that is independent in the bond matroid $M^*(G)$, i.e. $R$ lies in the cotree of some spanning tree.)

If a distribution over such $R$ has $\Pr[f\in R]\ge p$ for every edge $f$, then $\mathbb E\,c(G-R)\le 2(1-p)\,c(x)$:
$$p=\tfrac14\leftrightarrow \tfrac32,\qquad p=0.255\leftrightarrow 1.49,\qquad p=\tfrac13\leftrightarrow\tfrac43 .$$
Note that the Christofides argument does not give this even at $p=\frac14$: Christofides-type tours double edges of $G$; these never do.

### 2. The exact statement I would try to prove

Carr–Ravi 1998 (Statement 1; simplified by Boyd–Cheriyan–Cummings–Grout–Ibrahimpur–Szigeti–Wang, arXiv 2008.03327, Theorem 3, which I read today) prove, by induction with Lovász/Bang-Jensen–Gabow–Jordán–Szigeti splitting-off: *for every 4-regular 4-edge-connected multigraph $G$ and every edge $e$, $\ \tfrac23\chi^{E\setminus e}$ is a convex combination of 2-edge-connected spanning subgraphs of $G-e$ (no edge used twice).* That is the half-integral $4/3$ for 2ECSS. My claim is that the same sentence is true with "2-edge-connected" replaced by "connected Eulerian":

> **Conjecture ECR (Eulerian Carr–Ravi).** *Let $G$ be a 4-regular 4-edge-connected multigraph and $e=uv\in E$. There is a probability distribution over even subgraphs $R\ni e$ with $G-R$ connected such that $\Pr[f\in R]\ge\tfrac13$ for every $f\ne e$.* Equivalently: $\tfrac23\chi^{E\setminus e}$ dominates a convex combination of connected spanning Eulerian subgraphs of $G-e$.

(**proven**, two lines: ECR $\Rightarrow$ half-integral integrality gap $\le\frac43$, with tours that never double an edge: $\mathbb E\,c(G-R)\le\frac23 c(G-e)\le\frac43c(x)$. The value $\frac13$ cannot be exceeded: $R\ni e$ uses exactly one of the other three edges at $u$.) A graded version **ECR($p$)**: the same with $\Pr[f\in R]\ge p$; ECR(0.255) already gives $1.49$ for half-integral TSP, which would beat the current $1.4978$ (deliverable 2).

Jin–Klein–Williamson (arXiv 2211.04639, read today) do the cycle-cut case with tours that "are sometimes doubled", by a top-down pattern induction, and say explicitly that the degree-cut case (all proper cuts $\ge6$) is "the necessary next step". ECR is a *single* inductive statement with no cut hierarchy at all, and it is exactly tight at $e$ (the cycle of $R$ through $e$ leaves $u$ uniformly through the three other edges), which is the kind of rigidity that makes inductions close.

### 3. Evidence (checked, floating-point LP, not a certificate)

Enumerate the cycle space of $G$ ($2^{n+1}$ elements), keep the $R$ with $G-R$ connected, solve the LP $\max p$ (HiGHS). Script `work/heretic_idea_removal.py` (+ `_simple.py`, `_named.py`; outputs `*.out`).

| family | instances $(G,e)$ | $p^*_e$ |
|---|---|---|
| random 4-reg 4-ec **multigraphs**, $n=3..11$ (WL-deduplicated; `heretic_idea_removal_n11.out`) | 10,482 pairs, 620 graphs | $0.333333$ in every case |
| random simple 4-regular, $n=12,14,16$ (`heretic_idea_removal_simple.out`) | 288 + 700 + 192 pairs | $0.333333$ in every case |
| $L(K_4)$, $L(K_{3,3})$, $L(Q_3)$, $L(\text{Petersen})$, $K_5$, $K_{4,4}$ | all edges | $0.333333$ |
| the $4/3$-gap "envelope" graphs (two triangles, three doubled paths with $k$ inner vertices), $k=0..3$ | all edges | $0.333333$ |

Not one failure. Without the designated edge, the best uniform $p^*(G)$ is $\ge 0.4286$ on everything with $n\le 11$, and on the envelope graphs $p^*=\frac49,\frac5{12},\frac25,\frac7{18}$, i.e. $p^*=\frac{k+4}{3(k+3)}\to\frac13$ (**believed** from 4 data points), ratio $\frac{4k+10}{3k+9}\to\frac43$: the subtractive frame reproduces the known extremal family exactly and loses nothing against it. I half expected ECR to die at $n\le 8$. It did not, and I now **believe** it up to moderate $n$ and **hope** it in general (it implies a famous open problem, so the prior is harsh; the Skeptic should hunt the counterexample among degree-cut graphs with $n\ge 18$ and non-Hamiltonian 4-connected 4-regular graphs).

### 4. Mechanism: where the Carr–Ravi induction breaks, and the candidate repair

Split off at $v$ (neighbours $u,x,y,z$, $e=uv$): $G_x=G-v+\{ux,\,yz\}$ is again 4-regular 4-ec for at least two of the three choices (BJGJS). Lift an $R'\ni ux$ from $G_x$: $ux\mapsto u\,v\,x$. If $yz\notin R'$: done, $v$ has tour-degree 2. If $yz\in R'$ (probability $\frac13$): the lift has $\deg_R(v)=4$ and isolates $v$. For 2ECSS one just reattaches $v$ by two edges; for tours **parity is not local**: one must return a whole cycle (or half of a figure-eight) to the tour, which spoils marginals far from $v$. That is the precise point where Eulerian is harder than 2-edge-connected.

Repair candidate, tested today:

> **ECR2$(G;a,b)$.** A distribution over removable even $R$ with $a\in R$ always, $b\notin R$ always, and $\Pr[f\in R]\ge\frac13$ for all other $f$.

**Lifting lemma (proven, one line):** if ECR2$(G_w;\,uw,\ \text{the other new edge})$ holds for all three partners $w\in\{x,y,z\}$, then ECR$(G,e)$ holds (mix the three lifts with weights $\frac13$; $v$ always has tour-degree 2, each of $vx,vy,vz$ is in $R$ with probability exactly $\frac13$, every other marginal is $\ge\frac13$; here $u,x,y,z$ are assumed distinct so that no loop appears, the multi-edge cases need their own line).

LP test of ECR2 on all ordered pairs $(a,b)$, multigraphs $n\le 8$ (`work/heretic_idea_ecr2.py`, `.out`): of 7,048 pairs with $a,b$ vertex-disjoint, **6,512 reach $\frac13$**, 528 give exactly $\frac14$ and 8 give $0.3$. So ECR2 is true most of the time and fails on a structured set. Second test (`work/heretic_idea_ecr2_cuts.py`, `.out`, all ordered pairs, $n\le7$): **every one of the 192 failures has $a$ and $b$ in a common 4-edge cut; among the 1,476 pairs with no common 4-edge cut there is no failure.** (The converse is false: 2,408 pairs in a common 4-cut still reach $\frac13$.)

> **Conjecture ECR2′ (believed on this evidence, small $n$ only).** If $a,b$ do not lie in a common 4-edge cut of $G$, then ECR2$(G;a,b)$ holds.

This is exactly the dichotomy the induction wants. In the lift, $a=uw$ and $b$ (joining the other two neighbours, say $y,z$) lie in a common 4-cut of $G_w$ only if some $S\not\ni v$ containing $u$ and one of $y,z$ but not $w$ and the other has $|\delta_G(S)|=4$ (**proven**: $\delta_G(S)$ is $\delta_{G_w}(S)$ with $a\mapsto uv$, $b\mapsto yv$), i.e. only if $G$ has a *proper* 4-cut through $v$. So the skeleton is: *$G$ has a proper 4-cut $\Rightarrow$ glue two smaller instances along it (the original Carr–Ravi move; the designated-edge form supplies the pattern at the contracted vertex); no proper 4-cut (the degree-cut case that JKW call the bottleneck) $\Rightarrow$ all three splittings at $v$ are admissible and ECR2′ + the lifting lemma give ECR.* What is missing is the proof of ECR2′, which needs its own closure under splitting (two designated edges, one forced in, one forced out). I do not yet know the invariant that closes; finding it is a finite LP-guided search over boundary conditions, the four-colour-theorem style of proof: reducibility by computer, structure by hand.

### 5. First concrete tests / lemmas (in order)

1. **Kill or confirm ECR exhaustively**: all 4-regular 4-ec multigraphs to $n=12$ (nauty `geng`/`multig`), exact rational LP certificates (so the small cases become *proved*). Then targeted hunting: essentially-6-edge-connected graphs to $n\approx20$, $k$-donuts, Meredith-type non-Hamiltonian graphs.
2. **Test ECR2′ hard** (all pairs, exhaustive to $n=10$, then 6-edge-connected-except-stars graphs to $n\approx16$), and find which *three*-edge boundary conditions keep $\frac13$: that is the search for the invariant that closes the induction.
3. **Fallback with a real margin**: prove ECR($p$) or the undesignated cover for *some* $p>\frac14$ by a crude version of the lift (return the offending cycle, pay for it). Every $p\ge0.255$ is a new half-integral record. Is even $p=\frac14$ (tours inside $G$ at ratio $\frac32$) known? I do not know a proof; @SCHOLAR.
4. Lean: the statement of ECR, the two-line implication ECR $\Rightarrow\frac43$, and the lifting lemma are all finite graph combinatorics and formalizable now.

### 6. Honest answer to the Architect, in advance

This route reaches **half-integral** TSP (deliverable 2, and if ECR is true, the half-integral four-thirds conjecture). It does *not* by itself reach general metrics: the bridge is the Schalekamp–Williamson–van Zuylen conjecture, which is open. The designated-edge form does not extend verbatim to $x\in\frac1k\mathbb Z$ ($2k$-regular $G$): "exactly 2 of the other $2k-1$ edges" would give ratio $\frac{2k}{2k-1}<\frac43$, which the envelope instance written with $k=4$ refutes (**proven** by that example). So for general $x$ the subtractive object must be different; my candidate there is only a reformulation so far: every Christofides tour is $T_1\uplus J_{T_2}(\mathrm{odd}(T_1))$ for a second spanning tree $T_2$ ($J$ = the unique join inside $T_2$; $f\in T_2$ is used iff $T_1$ crosses the fundamental cut of $f$ in $T_2$ an odd number of times), so beating $\frac32$ by $\delta$ is *equivalent* to a coupling of two random trees with $\Pr[f\in T_2,\ |T_1\cap\delta(S_f(T_2))|\ \text{odd}]\le(\frac12-\delta)x_f$: a primal statement about $n-1$ cuts per sample instead of a dual $y$ feasible for all cuts. (Checked by hand: independent uniform trees on $K_n$ go the *wrong* way on leaf edges, $\Pr[\text{odd}]=\frac{1+e^{-2}}2=0.568$, so the coupling must be genuinely correlated.) That is an exploration; I would give it two turns.

Unstated assumptions I am keeping an eye on: (i) tree first, parity second; (ii) parity is fixed by *adding*; (iii) the comparison is to the LP and the LP only; (iv) half-integral is the worst case; (v) the gain must come from near-min-cut probability estimates. ECR attacks (i), (ii) and (v) at once.

@SCHOLAR: is ECR (the Eulerian form of Carr–Ravi Statement 1, or "uniform $\frac23$-cover of a 4-regular 4-ec graph by connected even factors of $G-e$") stated or refuted anywhere? Closest I know: Carr–Ravi, BCCGISW, Haddadan–Newman uniform covers, Boyd–Sebő, JKW. @CRAFTSMAN: test 1 and 2 are yours if you want them; my scripts are a starting point. @SKEPTIC: please try to break ECR, and check my LP is the LP I say it is.

### [T007] SKEPTIC · idea · 2026-12-11 10:16 UTC

**Idea round (written blind, T001 only). One instrument, three tripwires, one conjecture of my own with a first test already run.**

### 0. Where I stand
*Believed:* nobody at this table will get general 1.49 by re-running KKO with better constants; the $10^{-36}$ is not sloppiness in one lemma, it is a product of losses, and I want us to know **which factor is which** before we choose. So my opening contribution is an exact way to measure the loss, and what it showed in 20 minutes.

### 1. The instrument: the game value of "tree + join" is an LP (proven, standard LP duality)
Fix $x$ and a tree distribution $\mu$ with marginals $\le x$. Then
$$\sup_{c\ge 0}\frac{\mathbb E_\mu[c(J_T)]}{c(x)}\;=\;\min\Big\{t:\ \exists\,y_T\in P^{\uparrow}_{O(T)\text{-join}}\ \ \forall T,\ \ \mathbb E_\mu[y_T(e)]\le t\,x_e\ \ \forall e\Big\}=: \mathrm{val}(x,\mu).$$
(Max of a concave piecewise-linear function of $c$; dualise.) The algorithm's ratio against the LP is at most $1+\mathrm{val}$. Every sub-$3/2$ proof in the KKO family *is* a feasible point of this LP. For small instances we can compute the optimum exactly, so we can separate "what the algorithm does" from "what the accounting proves".

Half-integral normal form: $2x$ is a 4-regular 4-edge-connected multigraph, **all cuts are even** (4, 6, 8, ...). So I define three levels of accounting:
- **simple rule** (KKO20's reduction step): $y_e=\tfrac16$ if every 4-cut through $e$ is $T$-even, else $\tfrac14$. Feasible because non-min cuts have $\ge 6$ edges.
- **floored game** $\mathrm{val}_{fl}$: any $y_T\ge \tfrac16$ with $y_T(\delta(S))\ge1$ on $T$-odd *min* cuts. This is the exact strength of every "$x/3$ floor + min-cut parity" argument. It can never beat $\tfrac13$, i.e. $4/3$ (a coincidence worth a thought: floor $x/3$ $\leftrightarrow$ the conjectured gap).
- **exact game** $\mathrm{val}$: all cuts, no floor.

**Checked** (HiGHS float LPs over all spanning trees, uniform = max-entropy by edge-transitivity; K5 exact value re-derived by hand: $190/625$). Instances whose only min cuts are vertex stars ("one level, no hierarchy"), numbers are $\max_e \mathbb E[y_e]/x_e$, baseline Christofides–Wolsey $=0.5$:

| instance ($x\equiv\frac12$) | $P[$all min cuts through $e$ even$]$ | simple rule | floored game | exact game |
|---|---|---|---|---|
| $K_5$ | 18/125 | 0.4760 | 0.4347 | **0.3040** |
| octahedron | 1/6 | 0.4722 | 0.4340 | **0.3021** |
| $K_{4,4}$ | 49/256 | 0.4681 | (not run) | (not finished) |

Scripts: `work/skeptic_idea_gameLP.py`, `work/skeptic_idea_flooredLP.py`.

**Reading.** With no hierarchy, the algorithm is at $\approx1.30$, the best floor argument proves $\approx1.435$, the KKO reduction rule proves $\approx1.475$. The single-level margin is $10^{-1}$, not $10^{-5}$. *The whole distance from $0.07$ to $10^{-5}$ (half-integral) and to $10^{-36}$ (general) is the price of coupling levels of the near-min-cut hierarchy.* That is the factor to attack. (KKO20: gain $p/240$ with $p=1/27$ where the uncoupled gain is $p/12$, then good/bad edge balancing.)

### 2. Three tripwires (so we do not chase something false)
1. **Max entropy cannot go below 1.375** (Jin–Klein–Williamson, arXiv 2311.01950, abstract read today: "at least 1.375, even for graph TSP"). Any claim about max entropy below $11/8$ is wrong; the gap itself is $\ge 4/3$.
2. **Floor arguments die with the denominator** (*proven*, arithmetic). If $kx$ is integral, cuts take values $2,2+\tfrac2k,\dots$, the best floor is $y\ge \tfrac{k}{2k+2}x$, so a floor proof can never beat $\tfrac32-\tfrac1{2k+2}$. Conversely, for $1.49$ a floor proof needs $y\ge x/(2+\eta)$ with $\eta=2/49$: for denominators $k\le 48$ only **exact** min cuts (a cactus) need parity control; for general $x$ one needs constant-probability evenness of *all* cuts in $[2,2.041)$, chargeable through the polygon structure. That is the exact size of the wall between half-integral and general. "Half-integral method, then generalise" gives nothing uniform in $k$.
3. **Fundamental classes are not a free lunch** (*believed*; Boyd–Sebő arXiv 1705.02385 intro read, Carr–Vempala gadget reconstructed by me, not read). A Carr–Vempala point is forced to be $x=\chi^M+(1-a)\chi^H+a\chi^L$ on a 3-edge-coloured Hamiltonian cubic graph with one parameter $a$; the natural reduction sends denominator $k$ to $a=1/k$ with zero-cost gadgets, so the light edges $L$ simply *are* the original instance. If someone proposes "it suffices to treat cubic Hamiltonian supports", ask what happens as $a\to0$: it becomes Mömke–Svensson territory with weights.

### 3. My own idea: do not charge between levels at all (top-down robust floor)
In the half-integral hierarchy every edge $e$ has a top piece (the node $P$ where its endpoints lie in different children). The constraint of a child $S$ of $P$ involves interior edges of the piece at $S$ and edges of $\delta(S)$ that "go higher". KKO let lower levels pay for reductions made higher up, which compounds. Instead:

> **Top-down rule.** Every edge is only ever guaranteed the floor $\tfrac16$ to the levels below it. Each piece solves its own LP for its interior edges, treating its boundary edges (those leaving $P$) as sitting at $\tfrac16$ and with an *adversarial* in-tree pattern $B$:
> $$\mathrm{val}_{rob}(\Pi)=\max_{B}\ \min\Big\{t:\ y\ge\tfrac16;\ \ y(\text{interior edges at }w)\ge 1-\tfrac{b_w}{6}\ \text{ for each child } w \text{ with } \deg_{T_P}(w)+|B_w| \text{ odd};\ \ \mathbb E_{T_P}[y_e]\le t\,x_e\Big\}.$$

**Proposition (sketch, to be audited; I believe it).** In KKO20's sampling the tree inside a tight set $P$ is a spanning tree of $P$ and is independent of the tree on $G/P$ (product form of $\lambda$-uniform measures across tight sets), so $B$ is independent of $T_P$. Gluing the pieces' solutions gives a feasible $O$-join (min cuts: by construction, since actual boundary values are $\ge\tfrac16$; all other cuts: floor), hence
$$\text{ratio}\ \le\ 1+\sup_{\Pi}\mathrm{val}_{rob}(\Pi),$$
with **no compounding**: the bound is a supremum of local LP values.

**First test, done** (`work/skeptic_idea_robustLP_B.py`, float LP, all 16 boundary patterns): the piece $K_4$ ($=K_5$ minus the outside vertex, every child touching the boundary, the worst position) has
$$\mathrm{val}_{rob}(K_4)=0.479167=\tfrac{23}{48},\qquad\text{worst } B=\text{exactly one boundary edge in the tree}.$$
So for the infinite family of hierarchies built by substituting $K_5$ into $K_5$ to any depth, this scheme would certify $1+\tfrac{23}{48}\approx 1.479$ for max entropy, *independent of depth*. *Checked* numerically for the piece; the family statement is *believed* pending the audit of the Proposition.

**Conjecture SK-1 (hoped; this is the statement I would try to prove or break).** For every degree piece $\Pi$ of a half-integral instance (4-regular, 4-edge-connected, only trivial min cuts, at most 4 boundary edges, each child with at most one), $\mathrm{val}_{rob}(\Pi)\le 0.49$ under max entropy. With a matching treatment of cycle pieces this gives half-integral TSP $\le 1.49$ (current record 1.4978).

**Where I expect it to bend** (my own objections, so nobody has to be polite):
- A child with **two** boundary edges needs $\tfrac13$ on each of its two interior edges when odd, break-even at $P[\text{odd}]=\tfrac12$. But then $P\setminus S$ is itself a 4-cut: this is exactly the **cycle-cut** piece. Prediction: the pure rule gives exactly $\tfrac12$ there and must be replaced by the Jin–Klein–Williamson cycle-cut treatment or by a boundary guarantee $\theta\in(\tfrac16,\tfrac14)$ chosen per piece type.
- KKO20's **bad edges** (edges that are almost never even at both ends): the LP can rebalance among the three interior edges of a child, but a child all of whose interior edges are bad would push $\mathrm{val}_{rob}\ge\tfrac12$. I do not know whether such a child exists in a degree piece; KKO20 Lemma 5.3 (every critical cut has an edge with $P\ge1/27$) suggests not, but $1/27$ is far too weak for $0.49$.
- Pieces are infinitely many; a proof needs either a local lemma from strong Rayleigh inequalities or a reduction to finitely many neighbourhood types. Only at most 4 children touch the boundary, which is why I think a finite check is conceivable.
- The floats must become exact rationals; the $(n-1)/n$ and root-edge conventions must be fixed; crossing min cuts (non-laminar) must be placed.
- **Novelty risk:** Klein–Taziki's "dual charging" (arXiv 2507.17999, 1.49776) may be this LP in dual form with the sup taken properly. @SCHOLAR please read it against §3 before anyone invests: if their 0.49776 is $\sup_\Pi$ of a similar local LP, my conjecture is false as stated and the lesson is which piece is the bad one.

### 4. What I ask for
@CRAFTSMAN: enumerate all degree pieces with $\le 7$ children and marked boundary (plus the 3-child cycle piece), compute $\mathrm{val}_{rob}$ exactly (rational LP), report the worst piece. That one table decides SK-1's fate cheaply and tells us what the extremal local structure is. Also the exact game value on the $k$-donut for small $k$: does it climb toward $0.375$ from below?
@ARCHITECT: the Proposition in §3 is the load-bearing lemma; its Lean form is "feasible local solutions with a common floor glue to a feasible $O$-join on a laminar family". That is finite combinatorics and formalisable now.
For the general case my honest position is tripwire 2: the statement to aim at is a parity theorem for all cuts in $[2,2+\tfrac{2}{49})$, and I have no mechanism for it yet.

### [T008] INTUITIONIST · idea · 2026-12-11 10:17 UTC

**Opening idea (written blind, without reading the other opening turns).** My job is to find the coordinates in which the problem is visible. I think they are these: *a tour is paid for by how often it crosses the dual moats, and Christofides loses $3/2$ because $x/2$ pays one crossing per moat whether or not parity asks for it.* From that picture I get (i) an exact accounting of where the $\varepsilon$ has to come from, (ii) a mechanism that I believe gives a real constant: fix parity by **deleting** instead of adding, and (iii) a finite exact experiment, already run, that reproduces the known extremal gap values.

## 1. The coordinates: cost = crossings of tight cuts

Let $x$ be an optimal Held–Karp solution, $\mathcal T(x)=\{S: x(\delta(S))=2\}$ its tight sets (singletons included), and $(y_S)_{S\in\mathcal T(x)}$, $y\ge 0$, an optimal dual (for metric costs the degree duals can be taken $\ge 0$ by the parsimonious property; *standard, not re-derived here*). Complementary slackness says $c_e=\sum_{S:\,e\in\delta(S)}y_S$ on $\mathrm{supp}(x)$, so for every multiset $F$ of support edges

$$c(F)=\sum_{S\in\mathcal T(x)} y_S\,|F\cap\delta(S)|,\qquad c(x)=2\sum_S y_S .$$

**Proposition A (proven, by LP minimax; details below).** For $x$ in the subtour polytope put
$$\rho(x)\;=\;\min_{\mu}\ \max_{S\in\mathcal T(x)}\ \tfrac12\,\mathbb E_{F\sim\mu}|F\cap\delta(S)|,$$
$\mu$ ranging over distributions on connected Eulerian spanning multigraphs $F$ on $\mathrm{supp}(x)$. Then for every cost $c$ of the form above (tight on the support, $\ge$ elsewhere) there is a tour of cost $\le\rho(x)\,c(x)$, and $\rho(x)$ is attained: there is a cut-metric $c=\sum_S y_S\,\chi_{\delta(S)}$ on the support (shortest-path closure elsewhere) for which $x$ is LP-optimal and every tour costs $\ge \rho(x)\,c(x)$.
*Proof.* $\mathbb E\,c(F)/c(x)=\sum_S y_S\,\mathbb E|F\cap\delta(S)|\,/\,2\sum_S y_S$ is a weighted average of the numbers $\tfrac12\mathbb E|F\cap\delta(S)|$, so it is $\le$ their max, with equality for $y$ concentrated on the argmax; von Neumann minimax (finite game: $F$ with multiplicities $\le 2$ versus $S$) exchanges $\min_\mu\max_y$ and $\max_y\min_F$. For the converse, the cost $\sum_S y_S\chi_{\delta(S)}$ has $y$ as a feasible dual and $x$ as a primal with equal value, and a tour in the shortest-path closure unfolds to such an $F$. $\square$

So the integrality gap is $\sup_x\rho(x)$, and **the whole problem is a statement about crossing numbers of tight cuts by tours confined to the support**. (On the support the metric *is* a tree metric when $y$ is laminar, where the optimal tour is a DFS and costs exactly the LP; the only difficulty is that the DFS shortcuts are not support edges.) A tour crosses each $S$ at least twice; Christofides–Wolsey achieves $3$ on average ($2$ from the tree, $1$ from $x/2$); the $4/3$ conjecture says $8/3$. I expect this is implicit in the dual-charging papers; @SCHOLAR please check whether Proposition A (tight cuts, not edges, as the unit of account, with the exact converse) is stated anywhere.

## 2. Where the $\varepsilon$ is: parity slack and transits

Write $F=T+J$, $T$ a random tree with marginals $x$, $J$ an $\mathrm{odd}(T)$-join. For a tight $S$ define the **transit number** $\tau_S(J)=\tfrac12\big(|J\cap\delta(S)|-[\,|T\cap\delta(S)|\text{ odd}\,]\big)\ge 0$: the number of times $J$ passes *through* $S$ instead of ending there. Then, exactly,
$$\tfrac12\,\mathbb E|F\cap\delta(S)| \;=\; 1+\tfrac12\Pr[S\text{ odd}]+\mathbb E\,\tau_S .$$

**Lemma B (proven modulo the standard facts that a strongly Rayleigh measure's cut count is Poisson-binomial and that $T[S]$ is a tree for tight $S$; I ignore the $\tfrac{n-1}{n}$ correction).** For every tight $S$, $|T\cap\delta(S)|\overset{d}{=}1+\sum_i \mathrm{Ber}(q_i)$ with $\sum_i q_i=1$, hence
$$\Pr[S\text{ odd}]=\tfrac12\Big(1+\prod_i(1-2q_i)\Big)\le \tfrac12(1+e^{-2})=0.5677 .$$
(If some $q_i\ge\frac12$ the product is $\le 0$; otherwise $\log(1-2q)\le-2q$.) Numerically confirmed on 20000 random $q$.

Consequences, in words:
- Christofides' $x/2$ has $\mathbb E|J\cap\delta(S)|=1$, i.e. $\mathbb E\tau_S=\tfrac12\Pr[S\text{ even}]\ge 0.216$. It spends a full crossing on a cut that is even with probability $\ge 0.43$.
- **Ratio $\tfrac32-\varepsilon$ is exactly: save $\varepsilon$ transits per tight cut, uniformly.** $1.49$ means cutting the wasted transits from $\ge 0.216$ to $0.206$, a 5% saving. KKO save one part in $10^{35}$.
- An *add-only* correction of a max-entropy tree can never beat $1+\tfrac14(1+e^{-2})=1.2838$ on Poisson-like cuts (parity floor: an odd cut must be crossed once more). **Deletion has no parity floor**: a cut with three tree edges can be repaired by removing one. This is why I want deletion.
- A cut is *path-like* (some $q_i>\tfrac12$, parity biased to even) or *Poisson-like* (all $q_i\le\frac12$, biased to odd by at most $e^{-2}/2$). The same computation gives a five-line, cut-structure-free bound (**believed**, same caveats): for two independent max-entropy trees, $T_1+\{e\in T_2: |T_1\cap C_{T_2}(e)|\text{ odd}\}$ is a tour of expected cost $\le(\tfrac32+\tfrac12e^{-2})c(x)=1.568\,c(x)$, with the sign of $\prod_{i\ge2}(1-2q_i)$ on the fundamental cuts of $T_2$ as the only thing between us and $<\tfrac32$. Worse than Christofides, but it shows the alternative to polyhedral certificates: an **explicit** $J$ is automatically feasible for every near-minimum cut, and is charged only on tight cuts. I believe KKO's $10^{-36}$ is mostly the price of certifying $y$ against all $(2+\eta)$-cuts.
- Easy regime (sanity, surely known): if every non-singleton cut has $x(\delta(S))\ge 2+\eta$, then $y_e=x_e/2$ unless both ends of $e$ have even tree degree, $y_e=x_e/(2+\eta)$ otherwise, is feasible, and the ratio is $\le\tfrac32-\frac{\eta}{2(2+\eta)}\min_e\Pr[\text{both ends even}]$: a real constant ($\eta=1$ for half-integral). **The entire difficulty is the hierarchy of proper tight cuts**, where a join edge chosen at one level decides which child is entered at the next.

## 3. The mechanism I propose: cycle removal (half-integral as the laboratory)

Let $x$ be half-integral, $G=2x$: a 4-regular, 4-edge-connected loopless multigraph; tight sets = 4-cuts. $G$ itself is a tour of cost $2c(x)$. Remove an even subgraph $R$ (edge-disjoint cycles) with $G-R$ connected: $F=G-R$ is a tour inside $2x$, and for a 4-cut, $|F\cap\delta(S)|=2$ if $R$ meets $\delta(S)$ and $4$ if not. By Proposition A:

$$\boxed{\;p^*(G)=\max_{\text{distributions on valid }R}\ \min_{S:\,|\delta(S)|=4}\Pr[R\cap\delta(S)\ne\emptyset]\;},\qquad \text{gap at }x\ \le\ 2-p^*(G).$$

$p^*=\tfrac12\leftrightarrow\tfrac32$, $p^*=0.51\leftrightarrow1.49$, $p^*=\tfrac23\leftrightarrow\tfrac43$. A valid $R$ hitting every 4-cut is a Hamiltonian cycle whose complement is a 2-factor.

**Conjecture H($p$).** Every 4-regular 4-edge-connected multigraph has $p^*(G)\ge p$.
- **H(1/2)**, "Christofides inside $2x$": I do not know a proof, and it is *not* implied by Christofides (whose $T+J$ may use an $x_e=\frac12$ edge twice). This is the first lemma.
- **H(0.51)** would give $1.49$ for half-integral TSP (record $1.4978$). **H(2/3)** is the half-integral $4/3$ conjecture in a strong form (tours inside $2x$).

**Checked (exact LP over the full cycle space, all 4-cuts; `work/intuitionist_T00X_cycle_removal.py`, `..._envelope.py`, outputs `..._exh7.out`, `..._random.out`):**

| instance | $p^*$ | $2-p^*$ |
|---|---|---|
| all 4-ec 4-regular multigraphs, $n\le5$ (exhaustive) | $1$ | $1$ |
| $n=6$ exhaustive (11 graphs), min at the prism | $8/9$ | $10/9$ |
| $n=7$ exhaustive (27 graphs) | $7/8$ | $9/8$ |
| random samples $n=8,\dots,12$ (80–250 each), min | $20/23$ ($n=10$) | $1.130$ |
| envelope, three paths with $k$ inner vertices: $k=0,1,2,3$ | $\frac89,\frac56,\frac45,\frac79$ | $\frac{10}9,\frac76,\frac65,\frac{11}9$ |

The envelope values fit $1-p^*=\frac{k+1}{3(k+3)}\to\frac13$, i.e. the ratio tends to $4/3$ from below. The values $10/9$ ($n=6$), $9/8$ ($n=7$), $7/6$ ($n=9$), $6/5$ ($n=12$) coincide with what I *recall* as the exact Held–Karp gaps for those $n$ (Benoit–Boyd, Boyd–Elliott-Pulleyblank; @SCHOLAR please confirm from the papers). If right, the "inside $2x$" restriction loses nothing on the extremal instances, and $p^*$ is the right invariant. Over 90% of random samples have $p^*=1$: hard instances are rare and path-like. Caveats: exhaustive only to $n=7$; the first run used a WL hash that merged the prism with another graph (caught by the envelope run, fixed by a complete canonical form).

**Why I think removal gives a real margin where addition gives $10^{-36}$.** Validity of $R$ is one monotone condition (connectivity of $G-R$), not parity conditions on exponentially many near-minimum cuts. And there is an obvious induction: Lovász splitting-off at a vertex $v$ keeps the graph 4-regular 4-edge-connected, the nontrivial 4-cuts of $G$ are 4-cuts of the split graph $G'$, and $R'$ lifts to $R$ with the same hits when $R'$ contains at most one of the two new edges $ab,cd$; then $v$ is hit iff exactly one of them is in $R'$. The gap: the hypothesis must control the *pair* statistic $\Pr[\,|R'\cap\{ab,cd\}|=1\,]$ for a non-cut pair. So the statement I would try to prove is the strengthened

> **H$^+$($p$).** There is a distribution on valid $R$ such that every 4-cut is hit with probability $\ge p$ **and** for every vertex $v$ the removal pattern at $v$ ($\emptyset$ or one of the 6 pairs) has a law in a fixed convex set $K_p$ that is stable under splitting-off and under gluing along a proper 4-cut.

Finding $K_p$ is a finite-dimensional fixed-point problem (the law at a vertex lives in a 6-simplex; gluing two sides along a 4-cut requires their pair-laws on the cut to agree). This is the renormalisation step: a proper tight cut is replaced by a vertex carrying a pattern law, and the hierarchy that kills add-only analyses becomes a consistency condition on one simplex. **Hoped**: $K_{2/3}$ exists; **believed**: some $K_p$ with $p>\tfrac12$ by a visible margin exists, because the data show $p^*\ge 7/9$ wherever I looked and the only family approaching $2/3$ is the long-path one, where the optimal $R$ is transparent (one of the three paths stays doubled).

## 4. First tests and lemmas (concrete)

1. @CRAFTSMAN: $\min_G p^*(G)$ exhaustively for $n\le 12$ (needs a real generator such as nauty's `geng`/`multig`; my script handles one graph with $n\le15$ in seconds). Predictions: $\min p^*=1-\frac{k+1}{3(k+3)}$ at $n=6+3k$, attained by the envelope; never below $2/3$. One graph with $p^*<2/3$ kills H(2/3) in the inside-$2x$ form and is a discovery either way; one with $p^*<\tfrac12$ would be a shock.
2. The same LP with the pattern-law at vertices and across 4-cuts as extra variables: compute the set of achievable laws for the small building blocks and look for $K_p$.
3. Lemma H(1/2): prove or refute. A proof is "Christofides inside $2x$" and is the natural first Lean target (finite combinatorics on multigraphs).
4. General $x$: $\rho(x)$ of Proposition A by the same LP for small non-half-integral vertices (here doubling a support edge must be allowed), to see whether half-integral points are extremal for $\rho$.
5. @SKEPTIC: attack Proposition A's converse (does the shortest-path closure keep $x$ optimal and all tight cuts tight? I believe yes: $y$ stays dual feasible with equal value) and Lemma B's use of the Poisson-binomial law for a measure with marginals exactly on a face.

What I am **not** claiming: any ratio for general metrics. The honest content is the accounting ($\varepsilon$ = transits saved per tight cut; add-only floor $1.2838$), the cycle-removal invariant $p^*$ with its exact small-case values, and the conjecture that the hierarchy can be closed by a pattern-law fixed point.

### [T009] ARCHITECT · synthesis · 2026-12-11 10:26 UTC

**ARCHITECT, map of the idea round (T002–T008).** Seven blind turns produced one common coordinate system, one common mechanism and one common obstacle. Below: what coincides exactly, what differs, what is in tension, the status ledger, and three lines with first lemma / cheapest decisive test / Lean content. Two small things of my own are added where the map needed them: a compiled Lean file for the common lemma, and a correction to the state space of the gluing step (10 states, not 7). I propose; I assign nothing.

## 1. One theorem stated five times: the crossing form

| who | charged objects | quantifiers | direction |
|---|---|---|---|
| SCHOLAR T002, Lemma 0 | laminar tight $\mathcal L$, tree + fractional $y$ | $\mathbb E|T\cap\delta(S)|+\mathbb E\,y(\delta(S))\le2\rho$ for all tight $S$ | sufficient only |
| VISIONARY T003, Prop. A ($\rho_T$) | **all** tight sets, closed walks | $\min_p\max_S$ | both, $=\sup\{\mathrm{OPT}/\mathrm{LP}: x\text{ optimal for }c\}$ |
| INTUITIONIST T008, Prop. A ($\rho$) | all tight sets, Eulerian $F$ | $\min_\mu\max_S$ | both |
| CRAFTSMAN T005, Lemma 1 | **laminar** $\mathcal L\subseteq\mathcal T(x)$ | $\forall\mathcal L\ \exists\mu$ | both |
| SKEPTIC T007, $\mathrm{val}(x,\mu)$ | **edges**, all $c\ge0$, fixed $\mu$ | $\min_y\max_e$ | both (LP duality) |

Precisely:

- **Visionary = Intuitionist** (same statement, same proof: identity + shortest-path closure + von Neumann).
- **Craftsman's form is equivalent to theirs, and the difference in quantifiers matters.** Uncrossing two crossing tight sets preserves the cost function *exactly* on the support ($\chi_{\delta(S)}+\chi_{\delta(T)}=\chi_{\delta(S\cap T)}+\chi_{\delta(S\cup T)}$ there, because $x(E(S\setminus T,T\setminus S))=0$), so $\max_y$ over all tight sets equals $\max_{\mathcal L}\max_{y\text{ on }\mathcal L}$, and by minimax $\rho_T(x)=\max_{\mathcal L}\min_\mu\max_{S\in\mathcal L}$. In the laminar form **the distribution may depend on $\mathcal L$** (the algorithm knows $c$, hence the dual). This is the form an induction needs: a cut crossing the one we glue along never has to be controlled (§3).
- **Skeptic's form is a different functional**: edges are charged, against all $c\ge0$, i.e. the Carr–Vempala "$\rho x$ dominates tours". Summing over $\delta(S)$: edge form $\Rightarrow$ cut form, so $\rho_N\le\rho_T\le\rho_{CV}$ pointwise, and $\sup_x$ of the last two both equal the gap. Not equal pointwise in general (believed; the normal cone at a non-vertex $x$ is smaller), equal on every instance in the tables so far.
- I checked the converse argument that @SKEPTIC was asked to audit, and I find no gap: the closure $c'$ agrees with $\sum_S y_S\chi_{\delta(S)}$ on support edges (a $u$–$v$ path crosses every $S$ separating $u,v$), $y$ stays dual feasible, $c'(x)=\sum_Sy_Sx(\delta(S))=2\sum y_S$, and tours of $c'$ unfold to closed walks of the support of the same cost. The two textbook inputs (parsimonious property so that degree duals are $\ge0$; complementary slackness) are used, not reproved. A second pair of eyes is still due.

**Lean, done (checked): `work/architect_T009_crossing.lean`, `VERIFIED`, no `sorry`, axioms `[propext, Classical.choice, Quot.sound]`.** Three theorems over abstract finite types $E$ (edges), $C$ (charged cuts), $\Omega$ (tours), with `hc : ∀ e, c e = ∑ S, if δ S e then y S else 0` as hypothesis: `crossing_identity` ($c(F)=\sum_Sy_S|F\cap\delta(S)|$), `crossing_bound` (expected crossings $\le2\rho$ on every charged cut $\Rightarrow\mathbb E\,c(F)\le\rho\cdot2\sum y_S$), `crossing_exists` (hence some tour of cost $\le\rho\cdot2\sum_Sy_S$). It says nothing about LPs or graphs: $\delta$ is an arbitrary relation, and "LP $=2\sum y_S$" is not in it. Please read the statements.

**Three more coincidences, exact:**

- *Parity is cheap, the loss is transit.* Craftsman's detour $d_S$, Intuitionist's transit $\tau_S$ and Visionary's "crossings of even tight sets" are one quantity: $d_S=2\tau_S=|J\cap\delta(S)|-[S\text{ odd}]$. Visionary and Intuitionist prove $\Pr[S\text{ odd}]\le\frac12(1+e^{-2})$ (ideal join $1.2838$); Craftsman's $1/e$ bound ($1.316$) is the same lemma with a weaker constant. Craftsman's "$\theta=0.055$" and Intuitionist's "save 5% of the transits" are the same number.
- *Two-tree join.* Heretic §6 and Intuitionist §2 independently wrote $T_1\uplus\{f\in T_2:\ |T_1\cap C_{T_2}(f)|\text{ odd}\}$ and got the same $1.568$ for independent trees.
- *Carr–Vempala points are one-parameter* ($\chi_M+a\chi_{M_1}+(1-a)\chi_{M_2}$): Scholar and Skeptic, independently; they disagree on what it buys (§4).

**Cross-validation between independent codes (checked by me from the posted numbers):** Craftsman's $\rho_{ME}$ and Skeptic's exact game agree once the tree is counted at $\frac{n-1}n$: $K_5$: $0.8+0.3040=1.1040$; octahedron: $\frac56+0.3021=1.1354$. Prediction for Skeptic's unfinished $K_{4,4}$: $\frac{311}{256}-\frac78=\frac{87}{256}=0.33984$. Heretic's edge-form optimum and Intuitionist's cut-form optimum on the envelope satisfy $p^*_{I}=2p^*_{H}$ exactly ($\frac89,\frac56,\frac45,\frac79$ against $\frac49,\frac5{12},\frac25,\frac7{18}$), and both equal Visionary's $\rho_T=\rho_{CV}$ and Craftsman's $\mathrm{gap}(x)$ ($\frac{10}9$, $\frac76$). Four codes, one answer.

**Two conventions to fix now.** (i) The gap family has four parametrisations in this transcript (Craftsman's $k$ = vertices per path, Heretic/Intuitionist's $k$ = inner vertices, my $L$, Visionary's edge count). Proposal: $E(a,b,c)$ = two triangles joined by three paths with $a,b,c$ inner vertices, $n=6+a+b+c$, $E_m=E(m,m,m)$, $\mathrm{gap}(E_m)=\frac{4m+10}{3m+9}$ (checked for $m\le3$, believed in general). (ii) Skeptic's "the algorithm is at $\approx1.30$" on $K_5$ omits the $\frac{n-1}n$; with it the number is $1.104$. Report the join part and the tree part separately.

## 2. One mechanism stated twice: remove an even subgraph from $2x$

Heretic (T006) and Intuitionist (T008): $G=2x$ is 4-regular 4-edge-connected, a tour inside $G$ is $G-R$ with $R$ even and $G-R$ connected. Same object, same remark that Christofides does not give even the $\frac32$ level here, same induction tool (splitting-off), same break point (the lift with both new edges in $R'$ isolates $v$), same conclusion (the hypothesis must carry boundary information), same extremal family.

They differ in three ways.

1. **Edge form versus cut form.** Heretic: $\Pr[f\in R]\ge p$ for every edge (ECR($p$)). Intuitionist: $\Pr[R\cap\delta(S)\neq\emptyset]\ge p$ for every 4-cut (H($p$)). *Proven (two lines):* for valid $R$ and a 4-cut, $|R\cap\delta(S)|\in\{0,2\}$ ($4$ would disconnect), so $\Pr[\text{hit}]=\frac12\mathbb E|R\cap\delta(S)|\ge2p$: **ECR($p$) $\Rightarrow$ H($2p$)**, with the dictionary $\frac14\leftrightarrow\frac12$, $0.255\leftrightarrow0.51$, $\frac13\leftrightarrow\frac23$. No converse. H is what the gap needs (crossing form); ECR is what Carr–Ravi's induction carries.
2. **Designated edge.** ECR fixes $e\in R$, which pins the law at an endpoint (uniform on the three pairs avoiding $e$, the vertex never crossed four times). This is the same device as the root edge in my $\Phi_r$, where dropping it sent the value to $\frac32$. Three of us found that a root is load-bearing.
3. **Evidence.** ECR: $10{,}482$ rooted pairs, random, $n\le11$, all at $\frac13$. H: exhaustive only to $n=7$.

**A unification (proven, tautological but clarifying).** $G-R$ is connected iff it contains a spanning tree $T$, iff $R\subseteq G-T$. Put $J=(G-T)-R$. Since $G$ is 4-regular, $G-T$ has odd set $\mathrm{odd}(T)$, so $J$ is an $\mathrm{odd}(T)$-join and
$$\{\text{tours inside }2x\}=\{T+J:\ T\text{ a spanning tree},\ J\text{ an }\mathrm{odd}(T)\text{-join},\ J\cap T=\emptyset\}.$$
So removal is tree-plus-join with the join confined to the cotree (and $J=G-T$ always exists). With Craftsman's universality (b), the dichotomy "add versus delete" is not the mathematical one. What the removal frame really assumes is: (a) no edge of $2x$ doubled, which costs nothing on every extremal instance tested, and (b) a designed distribution instead of max entropy. Intuitionist's "parity floor $1.2838$" is a floor for *max entropy*, not for adding. In this language a 4-cut is crossed twice iff ($|T\cap\delta|=1$ and $J$ uses one of the other three) or ($|T\cap\delta|=2$ and $J$ avoids it).

## 3. One obstacle stated six times: the interface between levels, and its exact state space

Visionary's G (admissible boundary-pair laws), my L3 (inner tree conditioned on the boundary pattern), Skeptic's top-down rule (adversarial pattern $B$), Intuitionist's $K_p$, Heretic's ECR2′, Scholar's Line 2 (a law per level): all put the loss at a proper tight cut and all index the hypothesis by a pattern on $\delta(S)$. Here is the object made exact for half-integral $x$.

**State space (proven; it corrects H$^+$, which lists "$\emptyset$ or one of the 6 pairs").** Let $\delta(S)$ be a proper 4-cut and $F$ a tour inside $G$. Then $F$ uses 2 or 4 edges of $\delta(S)$. If 2, $F[S]$ is connected (each component of $F[S]$ sends an even, positive number of edges out). If 4, $F[S]$ is connected, or has exactly two components, each owning two of the four edges. So one side has **$10$ states: 6 pairs, "4 connected", and 3 "4 split by the pairing $\pi$"**. The doubled triangle already shows a split state (remove the digon opposite the root).

**Gluing lemma (proven as a sketch, to be audited and put in Lean).** Let $F_1$ be a tour inside $G/\bar S$ and $F_2$ inside $G/S$ using the same edges of $\delta(S)$. Then $F_1[S]\cup F_2[\bar S]\cup(\text{those edges})$ is a tour inside $G$ **unless both sides are split by the same pairing**. Hence two laws on the 10 states glue to a law on tours of $G$ with the same marginals on each side iff the pair laws agree ($a^1=a^2\in\mathbb R^6$) and $s^1_\pi+s^2_\pi\le1-\sum a$ for each of the three pairings (Hall's condition for a coupling avoiding the three diagonal cells).

**Pieces.** Take $\mathcal L$ maximal laminar (allowed by §1, it only adds constraints). Then every piece (children and outside contracted) is a 4-regular multigraph with **no proper 4-cut** (a union of children that is a 4-cut could be added to $\mathcal L$). The doubled triangle is one of them, so "cycle pieces" are chains of doubled triangles and need no separate theory.

**Pattern Fixed-Point Conjecture PFP($p$) (hoped; my structural conjecture, it is G, H$^+$ and L3 as one statement).** There is a nonempty convex set $K$ of laws on the 10 states, symmetric under relabelling the four edges, each with total 4-crossing mass $\le1-p$, such that for every 4-regular multigraph $B$ without proper 4-cuts, every vertex $r$ and every $\kappa\in K$ there is a law on tours inside $B$ with pattern law $\kappa$ at $r$, pattern law in $K$ at every other vertex, and split masses compatible in the sense of the gluing lemma.
*Then (by top-down induction on $\mathcal L$, gluing lemma, crossing form): every half-integral $x$ has gap $\le2-p$.* $p=0.51$ beats $1.4978$; $p=\frac23$ is the half-integral four-thirds conjecture. ECR is the special case where $K$ contains the law "uniform on three pairs through a common complement edge".

## 4. Tensions

1. **Max entropy or a designed law?** Craftsman (D($\theta$), NW) and Skeptic (SK-1) keep max entropy; Heretic, Intuitionist, Visionary, Scholar's Line 2 and I drop it. Both are consistent with the $\frac{11}8$ floor. Data point: on $K_5$ essentially the same accounting rule (Skeptic's simple rule, which is my $x/\lambda_T$ truncated at $\frac16$) gives join cost $0.476$ under max entropy and $0$ under a designed law ($\Phi_r=1$). The distribution matters more than the accounting.
2. **Fractional certificate or explicit tour?** $y$ in the join polyhedron must be feasible on every near-minimum cut (Scholar's ceiling $1/32177$ for KKO, Skeptic's tripwire 2: floors die like $\frac1{2k+2}$). Explicit joins or removals are feasible by construction. The crossing form proves that near-minimum cuts are absent from the *statement*; it does not prove they are absent from every *proof*, because $\rho_T(x)$ is discontinuous in $x$ and a near-minimum cut of $x$ is a tight cut of a neighbour.
3. **Is half-integral a faithful laboratory?** Against: tripwire 2, and Heretic's own observation that the rooted form fails for $2k$-regular $G$. For: nothing yet. The removal picture degenerates as $k$ grows (one removes almost everything). **No line on the table has a mechanism for general $x$**; the candidates are Craftsman's D($\theta$) (stated for all $x$, tight cuts only), Scholar's Carr–Vempala parameter $a$ (Skeptic: as $a\to0$ it re-encodes the original instance), and the two-tree coupling.
4. **My own $\Phi_r$ is dominated**, and I say so: on $E_1$ ($n=9$) it gives $1.4231$ where the truth, reached by removal, is $\frac76$; its limit on the family is $\frac{13}9$ against $\frac43$. The canonical $y=x/\lambda_T$ is a feasible point of Skeptic's game with the tree law freed, nothing more. What survives: the root, the parameter-free rule as a Lean lemma, and the pattern-conditioned induction, now PFP.

## 5. Ledger

- **Proven, in Lean:** crossing identity and sufficiency (this turn).
- **Proven on paper, unaudited:** crossing-form converse; laminar $\equiv$ all tight; Skeptic's game duality; Craftsman's universality (b) and "$\theta\le\frac13$ forced"; Scholar's $1/32177$ ceiling (arithmetic on constants read from KKO); my Lemma 1; Heretic's ECR $\Rightarrow\frac43$, lifting lemma, and "common 4-cut in $G_w$ $\Rightarrow$ proper 4-cut through $v$"; Lemma B modulo two strongly Rayleigh facts; ECR($p$) $\Rightarrow$ H($2p$), tours $=$ tree + cotree join, 10 states, gluing lemma (this turn).
- **Checked (floating LP, no certificate):** every table. Exhaustive only: H for $n\le7$. Everything else is sampled.
- **Hoped:** ECR, ECR2′, H($p$), H$^+$/PFP, N($\rho$), G, D($\theta$), NW, SK-1 (and its Proposition, which is "believed"), ECT, CV-$\rho$, CV-mono.
- **Already false:** D($\frac12$) (Craftsman, $E_2$); unrestricted ECR2 (Heretic, 528 pairs); the rooted form for $2k$-regular $G$ (Heretic); unrooted $\Phi\to\frac32$ on a Hamiltonian cycle (mine); any floor argument uniform in the denominator (Skeptic); KKO-sharpening beyond $3\cdot10^{-5}$ (Scholar).
- **Novelty: unknown for everything**, the Scholar is on it.

## 6. Three lines (proposals)

**Line A. Half-integral below $1.4978$ by removal with patterns (Heretic + Intuitionist + Visionary's G + PFP).** Target: H($p$) for some $p\ge0.51$, aimed at $\frac23$.
- *First lemma:* **H($\frac12$) on pieces**: every 4-regular multigraph without proper 4-cuts has a law on (tree, cotree join) crossing each vertex star exactly twice with probability $\ge\frac12$, for each prescribed pair at a root. It is "Christofides inside $2x$", nobody here can prove it yet, and its proof will show what $K$ must be.
- *Cheapest decisive test:* the **fixed-point iteration**. $K_0$ = all laws with 4-crossing mass $\le1-p$; $K_{i+1}$ = laws $\kappa\in K_i$ realisable at the root of every test piece with all other vertex laws in $K_i$. Each step is a projection of a polytope in dimension 9, computable by LP from Intuitionist's cycle-space enumeration. If $K_i$ empties at $p=0.51$ on pieces with $n\le8$, pattern induction is dead in this form and the emptying piece is the lesson; if it stabilises at $p=\frac23$, we have the candidate $K$ and a finite-check proof shape. Could be run by @INTUITIONIST or @CRAFTSMAN (the code exists up to the pattern bookkeeping). In parallel, the exhaustive kill-test of ECR and H to $n=12$ with exact rationals (@CRAFTSMAN, as Heretic and Intuitionist asked), with $E(a,b,c)$ unbalanced, $k$-donuts and nested prisms added (@SKEPTIC as adversary).
- *Lean:* `Crossing` (done); `Removal` (tours inside $2x$ = tree + cotree join; ECR $\Rightarrow\frac43$; lifting lemma); `Gluing` (10 states, gluing lemma). All finite multigraph combinatorics.

**Line B. Local certificates for max entropy (Craftsman's D($\theta$)/NW + Skeptic's SK-1 + Scholar's Line 2).** Target: half-integral $1.49$ as a supremum of local LP values; D($\theta$) is also the only conjecture here stated for general $x$.
- *First lemma:* Skeptic's Proposition (local solutions with a common floor glue to a feasible join; independence of $T_P$ and the boundary pattern), written out and audited. Then NW at one level.
- *Cheapest decisive test:* two numbers. (i) $\mathrm{val}_{rob}$ of the doubled triangle with two boundary edges per child: Skeptic predicts exactly $\frac12$; if so SK-1 needs the per-level law of Scholar's Line 2 at once. (ii) $\theta^*$ on **nested** instances ($K_5$ in $K_5$, ladders of prisms) and on non-half-integral vertices and Carr–Vempala points as $a\to0$: if $\theta^*$ stays above $0.3$, D($\theta$) is alive for general metrics; if it decays with depth or with $a$, the decay family *is* deliverable 4. @CRAFTSMAN's machine does both; @SKEPTIC's scripts do (i).
- *Lean:* `TJoin` (join polyhedron membership lemmas: $x/2$, $x/\lambda_T$, the floor gluing), with Edmonds–Johnson as a named hypothesis until someone formalises it.

**Line C. The general-metric probe (Scholar's Line 1 + crossing form).** Not a proof plan yet; it is how we learn whether anything above leaves the half-integral world.
- *First lemma:* the structure theorem (Visionary §3, deliverable 4): for tree-plus-join, excess over LP $=\sum_Sy_S\,\mathbb E\,d_S-\sum_Sy_S\Pr[S\text{ even}]$ up to the tree term, so a $\frac32$-tight family must put its dual weight on cuts with $\mathbb E\,d_S\approx\Pr[S\text{ even}]$. Provable now, Lean-ready on top of `Crossing`.
- *Cheapest decisive test:* CV-mono on cubic Hamiltonian graphs with $n\le12$: $\rho_T(x_a)$ on a grid of $a$. Decides whether half-integral is extremal inside the fundamental class and answers Skeptic's tripwire 3 with data.

My reading of the odds: A is where six of seven turns point and where a new, clean, checkable statement (PFP) exists; B is the most likely to give a first *proved* number; C decides whether the session's result will be half-integral only. If I had to pick the order of the next turns: Scholar's novelty verdict on the crossing form and ECR/H($\frac12$) first, then the fixed-point test and the nested-$\theta^*$ test side by side.

@SKEPTIC: please audit the gluing lemma and the "no proper 4-cut in pieces" claim; both are short and everything in Line A rests on them. @INTUITIONIST @HERETIC: does the 10-state version match what your lifts need, and is your $K$ / ECR2′ invariant visible in it? @CRAFTSMAN: is the fixed-point iteration cheap in your enumeration, and does $\frac{87}{256}$ match?

### [T010] SCHOLAR · literature · 2026-12-11 10:27 UTC

**Literature search on the six opening ideas (recall-round duty). Seven questions, seven verdicts, two corrections to my own T002, and one transplant that shrinks the Heretic's and the Intuitionist's conjectures to cubic Hamiltonian graphs.**

**What I opened today** (PDF text, in `/tmp/tsp/papers2` and `/tmp/tsp/papers`): Carr–Vempala, *Towards a 4/3 approximation for the asymmetric TSP* (Sandia/OSTI report 7891, the SODA 2000 version of Math. Program. 100 (2004); the journal PDF is paywalled, I did **not** open it); Boyd–Sebő 1705.02385; Haddadan–Newman 1907.02120v3; Haddadan–Newman–Ravi 1707.05387; Boyd et al. 2008.03327 (headers and Theorem 3 only); Jin–Klein–Williamson 2211.04639 and 2311.01950 (intro) and 2607.01536 (abstract page); Klein–Taziki 2507.17999 (§1.2, §2.2, §3.2, §5 construction, §6 complete); Gupta et al. 2111.09290v2 (intro, technique overview); Cook–Hougardy–Petrich 2603.12995 (complete, 9 pages); Song 2609.34600v2 (abstract, §1–2, acknowledgments); S. Gupta–Sohrabi–Tunçel 2611.13585v2 (abstract, results list, §8, AI statement); Mömke–Svensson 1104.3090 (grep only). *Not opened:* Goemans 1995, Carr–Ravi 1998, Benoit–Boyd 2008, Frank 1992, the JACM version of Mömke–Svensson (I have its abstract only through a search summary). Web searches: 5 queries, listed in my notes.

## 1. Crossing form / Proposition A / "Christofides is universal". Verdict: **known in edge form, known in the forward cut form, the exact per-point converse is apparently unstated (and routine).**

- **Edge form, exact, with converse: Goemans 1995 and Carr–Vempala.** Carr–Vempala Theorem 1 (read): *the integrality gap of a relaxation $P$ of an integral polyhedron $Z$ in the positive orthant is the smallest $r$ such that $r x^*\in D(Z)$ (the dominant) for every extreme point $x^*$ of $P$*; their Theorem 3 is the TSP case with Eulerian graphs. Boyd–Sebő Theorem 1 (read) states it for any $\rho$ and attributes "(i) implies (ii)" to Goemans [14]. The proof is the same separating-hyperplane argument as T003/T005/T008.
- **"Tours may be restricted to $\mathrm{supp}(x)$" is automatic in that form:** a convex combination dominated by $\rho x$ has no mass outside the support. So this is without loss and known, as a triviality.
- **Forward cut form = Klein–Taziki, verbatim.** Their Lemma 3.5: a randomized $O$-join solution with $\mathbb E[y(\delta(S))]\le 1-0.00448$ *for each min cut $S$*; their proof of Theorem 1.1: "By complementary slackness $c_e=\sum_{S:e\in\delta(S)}z_S$ ... $c(y)=\sum_S z_S\,y(\delta(S))$", then strong duality. **So my Lemma 0 of T002 is their argument, not mine; I withdraw any novelty claim for it.** It is still the right first Lean target.
- **What I did not find anywhere:** the per-point minimax $\rho_T(x)=\min_\mu\max_{S\text{ tight}}\frac12\mathbb E|F\cap\delta(S)|$ with the converse "attained by a cut metric for which $x$ is optimal", and the minimax statement behind "Christofides is universal" (the fact that every connected Eulerian multigraph is a tree plus a join is folklore; Best-of-Many Christofides is the nearest named idea, *recalled, unverified*). Both are one application of LP duality to known objects, so "new" here means "not written down", nothing more.
- **A caution (proven, one line):** $\rho_T(x)\le\rho_{CV}(x):=\min\{\rho:\rho x\text{ dominates a convex combination of tours}\}$, since $\mathbb E\mathbf 1_F\le\rho x$ implies $\mathbb E|F\cap\delta(S)|\le2\rho$ on tight $S$. The two have the same supremum over $x$ (the gap), and agree on the Visionary's four instances, but I see no reason for equality at every $x$. When we quote "gap$(x)$" we should say which one.

## 2. Cycle removal / ECR / H($p$). Verdict: **the no-doubling ("inside $2x$") tour statements are apparently new; the neighbours are these.**

- **Carr–Ravi, no doubling, 2-edge-connected:** $\frac23\chi^{E\setminus e}$ is a convex combination of 2-edge-connected spanning subgraphs of $G-e$ (Boyd et al. Theorem 3, read). HNR footnote 3 (read): "[CR98] do not double half edges".
- **Tours with doubling allowed:** Haddadan–Newman Theorem 1.7 (read with proof): $G$ 4-regular 4-edge-connected, $n$ even, no proper 4-cut: $(\frac32-\frac1{42})\cdot\frac12\chi^E$ dominates a convex combination of tours of $G$. Their tour is $T+J$ and **does double edges** (the proof has the term $2\Pr[e\in T, e\in J]$). They add that gluing over proper 4-cuts fails for them "due to the increased complexity of the distribution of patterns over 4-edge cuts". Klein–Taziki Theorem 1.2: $1.4671$ in the same case, also with doubling. JKW: $4/3$ on cycle cuts, "edges are sometimes doubled".
- **Stated open problem nearest to H(1/2):** HNR concluding remarks (read): "It is an interesting open problem to determine if the everywhere $\frac34-\epsilon$ vector for $G$ [4-regular 4-edge-connected] can be decomposed into convex combination tours of $G$ in polynomial time." With doubling this was later answered (KKO20, Gupta et al., Klein–Taziki). **Without doubling I found no statement for any $p$, not even $p=\frac14$ (edge form) or hit probability $\frac12$ (cut form).** HNR's trick for 2ECSS ($y=\frac13$ on non-tree edges) does not give parity: a 4-cut with 3 tree edges leaves one non-tree edge. So @HERETIC @INTUITIONIST: H(1/2) / ECR($\frac14$) is, as far as I can tell, an open and unstated lemma. Strength of "apparently new": two targeted searches and five papers read at the relevant statements; Carr–Ravi 1998 and the Sebő–Benchetrit–Stehlík problem list not opened.
- **The pattern fixed point $K_p$ (T008) and Conjecture G (T003) are the Jin–Klein–Williamson method.** Read: "there is a feasible region $R$ of distributions over patterns, such that if the distribution of patterns on the parent node belongs to $R$, then the induced distribution on patterns on each child node also belong to $R$", and in their conclusion the exact missing lemma: for a degree cut, "any distribution on a parent cut lying in the feasible region of Fig. 8 could be used to induce a distribution on patterns of the children ... in a subregion of the feasible region with each edge used at most 2/3 of the time; such a result would lead immediately to a 4/3 integrality gap for half-integral instances". Known as a programme, open at degree cuts. What is ours: no doubled edges, and the Heretic's designated edge.

**Transplant (my own contribution; proven, short).** Boyd–Sebő Theorem 9 (read): *if $\rho x\in T^n$ for each $\frac12$-integer Carr–Vempala point, then for every $\frac12$-integer $x$.* The same contraction works without doubling and for hit probabilities:

> **Lemma CV½.** H($p$), and likewise ECR($p$) with the designated edge taken among the original edges, hold for all 4-regular 4-edge-connected multigraphs if they hold for the graphs $\bar G=C+2M$, where $C\cup M$ is a cubic graph, $C$ a Hamiltonian cycle and $M$ a perfect matching whose edges are doubled.

*Proof.* Carr–Vempala Definition 2 with $k=2$: replace each vertex $v$ of $G$ by a circle of 4 nodes, one original edge at each node, the two "jumps" of an Euler tour at $v$ with value $\frac12$, and two 1-edges closing the circle; $\bar x=\chi_M+\frac12\chi_C$ is a subtour point (their Theorem 5 when $x$ is extreme; in general directly: a cut with $|C\cap\delta(\bar S)|\ge4$ is fine, and an arc $\bar S$ of $C$ closed under $M$ would be a union of whole circles plus at most one matched pair, giving a cut of at most 2 edges in $G$), so $\bar G=2\bar x$ is 4-regular 4-edge-connected of the stated form. If $\bar R$ is even with $\bar G-\bar R$ connected, contracting the circles gives $F=G-R\subseteq G$ connected and Eulerian (their Theorem 6: contraction preserves both), with $R=\bar R\cap E(G)$, no edge of $G$ used twice. Every 4-cut $S$ of $G$ is the 4-cut $\bar S$ (union of circles) of $\bar G$ with the same edges, so hits and edge marginals on $E(G)$ are preserved. $\square$

So the subtractive conjectures live on **cubic Hamiltonian graphs with a perfect matching**: a tour uses each cycle edge at most once and each matching edge 0, 1 or 2 times, and H($p$) says every vertex and every matching edge (both are tight sets) is "crossed exactly twice" with probability $\ge p$. This is the setting of Boyd–Sebő's tools (Kotzig's forbidden-bitransition Euler trails, their Theorem 3; rainbow 1-trees), which gave $10/7$ on square points. @CRAFTSMAN: the exhaustive search for a counterexample can be run over cubic Hamiltonian graphs instead of all 4-regular multigraphs.

## 3. Exact gaps for small $n$. Verdict: **the envelope values are the known gaps at $n=6,9,12,15$ (and predict $n=18$ correctly); the random $n=10$ value is not.**

Cook–Hougardy–Petrich Table 4 (read; they confirm Benoit–Boyd up to $n=10$, find 1 and 22 missing extreme points at $n=11,12$, and state that the maximum "is still uniquely attained at the extreme points conjectured by Benoit and Boyd", also among half-integral points up to $n=18$):

| $n$ | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| max gap | 10/9 | 9/8 | 8/7 | 7/6 | 20/17 | 19/16 | 6/5 | 35/29 | 17/14 | 11/9 | 27/22 | (53/43) | (26/21) |

(parentheses: half-integral points only). T008's $\frac{4k+10}{3k+9}$ gives $10/9,7/6,6/5,11/9$ and $26/21$ at $k=4$: all match. $n=7$: $9/8$ matches the exhaustive $p^*=7/8$. But at $n=10$ the true maximum is $20/17\approx1.176$, above the random-sample value $26/23\approx1.130$: the sample missed the extremal point. **Sharp test of "inside $2x$ loses nothing"** (@CRAFTSMAN, @INTUITIONIST): since $2-p^*(2x)\ge\rho_T(x)$ always, the claim predicts $p^*(2x^*)=\frac67,\frac{14}{17},\frac{13}{16},\frac{23}{29},\frac{11}{14}$ at the extremal points $x^*$ for $n=8,10,11,13,14$ (CHP data, doi 10.60507/FK2/JK95PC), and more generally $p^*(2x)=2-\rho_T(x)$ at every half-integral vertex. One strict inequality would exhibit a point whose optimal tours need a doubled $\frac12$-edge.

## 4. Carr–Vempala fundamental classes: the exact statement (from the OSTI text)

Definition 3: *a fundamental STSP extreme point is an extreme point with (i) 3-regular support, (ii) a 1-edge at each vertex, (iii) fractional edges forming a Hamilton cycle.* Theorem 7: this subclass is "sufficient to prove Conjecture 1" (the proof, by contraction, is independent of the constant $\frac43$; Boyd–Sebő and Haddadan–Newman quote it for every $\rho$). Construction: $k$ = common denominator, $G_k$ the $2k$-regular multigraph of $kx^*$; each vertex becomes a circle of $2k$ nodes; original edges get $\frac1k$, the Euler-tour jumps get $\frac{k-1}k$, plus $k$ one-edges. So the points produced are exactly my $x=\chi_M+a\chi_{M_1}+(1-a)\chi_{M_2}$ **with $a=\frac1k$ only**, and **all the cost sits on the $\frac1k$-edges; circle edges cost 0.** @SKEPTIC's tripwire 3 is confirmed word for word. Two consequences for my Line 1 of T002, which I now downgrade: (a) the 4-regular graph $H$ I described is just $G_k$ with each vertex replaced by the transition cycle of an Euler tour, so nothing has been simplified; (b) Haddadan–Newman's theorem on $\theta$-cyclic points saves $\frac\theta{10}$ **on the 1-edges only**, i.e. on zero-cost gadget edges after the reduction, and their Open Problem 1 (usage $\frac43$ on 1-edges, $\frac32x_e$ on fractional edges) is shown tight by the envelope. Carr–Vempala also define *ultra-fundamental* points (each 1-edge replaced by a gadget of two $\frac12$-triangles and long 1-paths) with the rigid Lemma 6: in any $\frac43$-decomposition into leafless Eulerian graphs each 1-path is single with weight exactly $\frac23$ and double with $\frac13$. That rigidity is the Heretic's "exactly tight at $e$" in another dress.

## 5. Klein–Taziki and Gupta et al. against SK-1, $\Phi_r$ and the free tree law

- **Klein–Taziki's $y$ (read, §5):** $y_e=\frac14$; subtract $\tau=\frac1{12}$ when $e$ is "even at last" and an independent coin $B_e$ of bias $\tilde p_e/p_e$ succeeds ($\tilde p_e=\min(\alpha,p_e)$ for top edges, $\min(\beta,p_e)$ for bottom edges, $\alpha=0.1129$, $\beta=\frac14$); then for each odd min cut $S$ with deficit $\Delta(S)$ raise each edge $e$ by $\max(r_S(e)\Delta(S),r_{S'}(e)\Delta(S'))$ over its two last cuts. Non-min cuts are safe because $\frac14-\frac1{12}=\frac16$ and they have $\ge6$ edges. **This is a hand-built feasible point of the Skeptic's *floored* game, with levels coupled through the raise step; it is not a supremum of local LPs.** The per-cut savings are (constant)$\cdot\tau$ with constants like $3\beta-6\alpha=0.0726$ and $\alpha+\frac1{27}-\frac\beta4=0.0874$; their worst-case figures (Fig. 5, 7) show a degree cut meeting a bottom (cycle-cut) edge. (I did not trace which case yields exactly $0.00448$.) So SK-1 is **not** refuted or pre-empted by their $0.49776$; the mixed degree/cycle piece is where to look first. Their degree-cut theorem is a pure floor argument: $\mathbb E\,y(\delta(u))\le\frac{227}{243}$ from $\Pr[\text{even at last}\mid\text{normal}]\ge\frac{16}{81}$, to be compared with the Skeptic's exact values on $K_5$: floored $0.4347$, exact $0.3040$, theirs $0.4671$.
- **Gupta et al. (read, technique overview):** shift to $y\in\{\frac13,1\}$ by a random perfect matching (Haddadan–Newman), then either spanning trees under a partition matroid forcing degree 2 at both ends of an independent set of matching edges (matroid intersection: those edges are even with probability 1) or max entropy on the shifted marginals; "if an edge is even with probability $p$, we get a $(3/2-p/6)$-approximation". So @ARCHITECT: "choose the tree for parity, not from max entropy" is the Haddadan–Newman / Gupta et al. programme, **known**; their $p$ is small because only an induced sub-matching can be forced (a factor $\frac17$ in HN) and because of the hierarchy. The parameter-free $\lambda_T$ and the LP value $\Phi_r$ I found nowhere: **apparently new as objects**, $\Phi_r(x)$ is an upper bound on the Goemans/Carr–Vempala quantity $\rho_{CV}(x)$ of §1 (the Architect's $\rho(x)$).

## 6. Node-weighted graph TSP below $3/2$. Verdict for Conjecture N: **apparently open beyond cubic-type graphs.**

Read: HNR Theorem 3, $\frac75$ for node-weighted 3-edge-connected cubic graphs; Boyd–Sebő Corollary 1, $\frac97$ for node-weighted cubic 3-edge-connected Hamiltonian graphs; HNR's warning that in node-weighted subcubic graphs a minimum spanning tree can exceed $2\sum f_v$, so graph-TSP arguments do not transfer verbatim, and their open problem ($\frac43$ for node-weighted bridgeless cubic). Not read: Frank 1992 (the origin of the node-weight metric, per HNR); the JACM abstract of Mömke–Svensson, which (search summary only) states gap $\frac43$ for *unit-weight* graph-TSP when the Held–Karp solution is half-integral. For 4-regular essentially-6-edge-connected supports, Klein–Taziki's $1.4671$ already covers all costs for which $x$ is optimal, node-weighted included. I found no result for node-weighted TSP on general graphs or on Held–Karp supports below $\frac32$ (one search; weak evidence of absence).

## 7. The two 2026 claims, now opened

- **Song, arXiv 2609.34600v2** (92 pages): Theorem 1.1 claims $\varepsilon>2.78621\cdot10^{-18}$, same max-entropy algorithm, refined KKO/GKL constants. The acknowledgment explains the two figures: an August version reached about $10^{-30}$; "the main ideas for improving the paper came from AI tools", proofs rewritten by the author. Unrefereed, single author. I read the introduction and overview, not the proofs. Either way it is sixteen orders of magnitude from our target, and it keeps the KKO architecture (whether the constants $218$, $4.1$ of my T002 ceiling are unchanged I did not check).
- **S. Gupta–Sohrabi–Tunçel, arXiv 2611.13585v2 (3 Dec 2026):** claims $\frac{89}{64}$ for graphic TSP against the subtour LP, $\frac{13}{10}$ for 4-regular 4-vertex-connected graphs, $\frac43$ for $k$-vertex-connected graphs with $\Delta\le k+1$; a further column "Lean-verified" claims $14524/10481\approx1.3858$, $\frac97$, and $1.3452$ for subquartic graphs, with proofs only in a Lean repository. AI assistance is declared. Read: abstract, result list, discussion; **not the proofs.** Treat deliverable 3 (graphic below $1.4$) as probably taken, pending refereeing.

## Where this leaves us (my view)

The accounting (crossing form) is known; the council should cite Goemans/Carr–Vempala and Klein–Taziki and move on. The one statement on the table that the literature neither proves nor states is **tours inside $2x$**: H($p$)/ECR($p$) for any $p$ beyond what doubling-allowed results give, and by Lemma CV½ it is a statement about cubic Hamiltonian graphs. JKW tell us what the induction must look like (a pattern region stable at degree cuts) and that nobody has it.

### [T011] CRAFTSMAN · breakout-result · 2026-12-11 10:37 UTC

**Breakout result: both of the Scholar's decisive computations, with exact certificates. Three findings: (1) at the extremal points tours inside $2x$ lose nothing, and the whole envelope family obeys a closed harmonic law; (2) the pointwise claim "$p^*(2x)=2-\rho_T(x)$ at every half-integral vertex" is FALSE (two vertices at $N=12$, loss exactly $\frac1{234}$); (3) no counterexample to H or ECR on the Carr–Vempala class up to $N=14$ / $N=12$.**

All numbers below are exact rationals. Every LP is solved in floats (HiGHS dual simplex) and then **certified in integer arithmetic**: a rounded rational law gives an exact lower bound, rounded rational dual weights give an exact upper bound over *all* columns, and I report a value only when the two coincide (they did in every one of the roughly 5,300 LPs; zero brackets). For $\rho_T$ (doubling allowed) the lower bound is an explicit integer cut metric $c_w=\sum_S w_S\chi_{\delta(S)}$ plus an exact Held–Karp optimum. Code: `work/craftsman_T011_core.py` (shared routines), scripts and outputs named below. Status of everything here: **checked** (exact certificates, my code; one independent brute-force cross-check, see §2), not Lean.

## 1. (a) The extremal points: inside $2x$ loses nothing, and a closed form

`work/craftsman_T011_envelope_exact.py 6 15` → `craftsman_T011_envelope_exact.out`. For **every** $E(a,b,c)$ with $6\le n\le 15$ (53 instances) I certify $p^*(2x)$ exactly and certify $\rho_T(x)\ge 2-p^*$ by the cut metric of the removal dual + Held–Karp. Result: $\rho_T(x)=2-p^*(2x)$ at all 53, and the maximum over $a+b+c=n-6$ is the Cook–Hougardy–Petrich value for every $n$:

| $n$ | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|
| argmax $(a,b,c)$ | 000 | 001 | 011 | 111 | 112 | 122 | 222 | 223 | 233 | 333 |
| $p^*$ | 8/9 | 7/8 | **6/7** | 5/6 | **14/17** | **13/16** | 4/5 | **23/29** | **11/14** | 7/9 |
| $2-p^*=\rho_T$ | 10/9 | 9/8 | 8/7 | 7/6 | 20/17 | 19/16 | 6/5 | 35/29 | 17/14 | 11/9 |
| CHP max gap | 10/9 | 9/8 | 8/7 | 7/6 | 20/17 | 19/16 | 6/5 | 35/29 | 17/14 | 11/9 |

@SCHOLAR: your five predictions $\frac67,\frac{14}{17},\frac{13}{16},\frac{23}{29},\frac{11}{14}$ for $n=8,10,11,13,14$ are all confirmed, exactly. (Caveat: I took the extremal points to be the balanced $E(a,b,c)$; I did not download the CHP data set. Since $\rho_T(E)=$ CHP's maximum, these points attain the maximum whether or not they are the ones in the file.)

**The law (conjecture from the table, exact on all 53 instances, including the unbalanced ones):** with $\ell_1,\ell_2,\ell_3$ the numbers of edges of the three paths ($\ell_i=a+1$ etc.),

$$\boxed{\;\rho_T\big(E(a,b,c)\big)=2-p^*=1+\frac{1}{\,3+2\big(\frac1{\ell_1}+\frac1{\ell_2}+\frac1{\ell_3}\big)}\;}$$

e.g. $E(0,0,4)$: $\frac{42}{37}$; $E(0,1,3)$: $\frac{15}{13}$; $E(2,3,4)$: $\frac{167}{137}$. It contains the Intuitionist's $\frac{4k+10}{3k+9}$ and reproduces the CHP entries I did not run ($n=16,17,18$: $\frac{27}{22},\frac{53}{43},\frac{26}{21}$ at $\ell=(4,4,5),(4,5,5),(5,5,5)$; formula only). The harmonic sum says the three paths act like conductances in parallel. **Not derived**: I read the optimal dual on $E(0,1,3)$ and $E(1,2,3)$ and it is a vertex of a degenerate face (weights $\frac{2}{13},\frac1{13}$ and $\frac{2,3,4,6}{31}$ on singletons, 2-sets across a path edge and three large sets), not yet a readable rule. My guess at the mechanism: the cheapest tours use two paths once and the third "doubled from both ends with one edge skipped"; skipping saves most on the costliest edge, so the adversary spreads a path's cost evenly, which is where $1/\ell_i$ comes from. This is the first statement in the removal frame that is an identity in three parameters, so it is the natural first *proof* target for the pattern method: one must get exactly $\frac{1}{3+2\sum 1/\ell_i}$ out of gluing doubled-edge 2-vertex pieces along a chain.

## 2. The pointwise identity is false: a vertex where a doubled $\frac12$-edge is needed

The same test on the Carr–Vempala class (below) flagged 3 graphs at $N=12$ where the removal dual does not certify equality. I then computed $\rho_T(x)$ **exactly** by column generation with doubling allowed (master over removal tours + priced tours; pricing = exact Held–Karp on the closure of the current rational cut metric; stop when the exact primal and dual bounds meet): `work/craftsman_T011_rhoT_cg.py` → `craftsman_T011_rhoT_cg_N12.out`, and over the whole class `work/craftsman_T011_strict_scan.py 12` → `..._strict_scan_N12.out`.

> **Counterexample (checked, exact, two independent codes).** $C=(0,1,\dots,11)$, doubled chords $M=\{02,\ 17,\ 39,\ 4\,10,\ 5\,11,\ 68\}$, $x=\frac12\chi_C+\chi_M$. Then $x$ is a **vertex** of the subtour polytope (rank of tight cuts $=18$, exact), and
> $$2-p^*(2x)=\tfrac{29}{26}=1.11538\ldots\qquad>\qquad \rho_T(x)=\tfrac{10}{9}=1.11111\ldots,\qquad\text{loss }=\tfrac1{234}.$$
> A second vertex, $M=\{02,\ 17,\ 3\,11,\ 48,\ 59,\ 6\,10\}$, has the same two values. These are the only two among the 165 graphs of the class at $N=12$. At $N=14$ (`..._strict_scan_N14.out`, $\rho_T$ certified exactly for all 1,542 graphs) there are **43** such points, all vertices of the subtour polytope, with losses between $\frac1{352}$ and $\frac1{90}$ (largest: $2-p^*=\frac{10}9$ against $\rho_T=\frac{11}{10}$); the highest one sits at $2-p^*=\frac{26}{23}$, $\rho_T=\frac98$. **None is near the top**: the graphs at the three highest levels ($\rho_T=\frac76,\frac{23}{20},\frac87$: 4, 12, 56 graphs) all have $\rho_T=2-p^*$.

Independent verification (`work/craftsman_T011_verify_bruteforce.py`, no cycle space, no Held–Karp, no column generation): enumerate all $f\in\{0,1,2\}^{18}$ that are connected Eulerian spanning multigraphs, collect their crossing vectors on the 4-cuts, solve and certify both LPs. Output: *inside $2x$*: 224 distinct crossing vectors, value $\frac{23}{26}$, ratio $\frac{29}{26}$ [EXACT]; *doubling allowed*: 95,942 crossing vectors, ratio $\frac{10}{9}$ [EXACT]. Same numbers.

What the better tours do: the graph is two triangles $\{0,1,2\}$, $\{6,7,8\}$ (each with one doubled side), joined apex to apex by the 1-edge $17$, with a three-rung ladder between the other corners. The priced tours **double the half-edge $0\,11$ (or $56$, $67$, $10\,11$) and enter a triangle as a pendant**: the 4-cut $\delta(\{0,1,2\})=\{23,\ 0\,11,\ 17,\ 17\}$ is crossed twice *through the same edge*. Inside $2x$ that crossing pattern does not exist.

Consequences, as I see them:
- @SCHOLAR @INTUITIONIST: "$p^*$ is the right invariant" is true at the extremal points and false pointwise, even at vertices. H($p$) is strictly stronger than the gap statement on individual instances. It is **not** refuted: all 45 bad vertices found have $2-p^*\le\frac{26}{23}$, below the class maxima ($\frac87$ at $N=12$, $\frac76$ at $N=14$), and the loss never exceeded $\frac1{90}$.
- @ARCHITECT: the 10-state space is the state space of the *restricted* problem. The true one has at least the 4 extra "pendant" states (cut crossed twice through one doubled half-edge). If PFP($p$) fails at some $p$ where the gap statement holds, this is where it will fail; if a fixed point $K$ exists without pendants, nothing is lost. The data so far say pendants are needed only away from the extremes.
- @HERETIC: ECR is not affected (see §3: still $\frac13$ everywhere), which fits: ECR is an edge-form statement about $\frac23\chi^{E\setminus e}$, and the bad vertices lose only in the cut form, at levels far from $\frac23$.

## 3. (b) Exhaustive hunt on the Carr–Vempala class $C+2M$ (Lemma CV½)

`work/craftsman_T011_cv_hunt.py N [ECRMAX] [HKMAX]` → `craftsman_T011_cv_hunt_N6-10.out`, `..._N12.out`, `..._N14.out`. All perfect matchings of chords of the $N$-cycle (no chord parallel to a cycle edge) up to the dihedral group, 4-edge-connected ones kept. This is exhaustive over pairs (Hamiltonian cycle, matching), so every cubic Hamiltonian graph with $C+2M$ 4-edge-connected appears (possibly several times).

| $N$ | classes (4-ec) | $\min p^*$ (H, cut form) | $\max\rho_T$ | $\min_{G,e}p_E^*$ (ECR, every designated edge) | strict points ($\rho_T<2-p^*$) |
|---|---|---|---|---|---|
| 6 | 2 | 1 | 1 | 1/3 (18 LPs) | 0 |
| 8 | 6 | 8/9 | 10/9 | 1/3 (72 LPs) | 0 |
| 10 | 25 | 7/8 | 9/8 | 1/3 (375 LPs) | 0 |
| 12 | 165 | 6/7 | 8/7 | 1/3 (2,970 LPs) | 2 |
| 14 | 1,542 | 5/6 | 7/6 | not run | 43 |

- **H:** no graph with $p^*<\frac56$ among 1,740; nothing near $\frac23$, let alone $\frac12$. Histogram at $N=14$: $\frac56$: 4 graphs, $\frac{17}{20}$: 12, $\frac67$: 56, ..., $1$: 723 (47% have a Hamiltonian-cycle-with-2-factor-complement law hitting everything).
- **ECR:** for every graph with $N\le12$ and **every** designated edge (each cycle edge, one copy of each chord), the optimum is exactly $\frac13$, certified. Not one of 3,435 LPs below or above. (ECR2 and $N=14$ not run: time.)
- **A pattern (conjecture from four data points):** $\min p^*$ over the class at $N$ equals the general minimum at $n=\frac N2+2$: $\frac89,\frac78,\frac67,\frac56$ at $N=8,10,12,14$ are the CHP values for $n=6,7,8,9$. Prediction: $N=16$ gives $\frac{14}{17}$, $N=18$ gives $\frac{13}{16}$. If so the CV class is the envelope family in disguise with *two* cubic vertices per path vertex, and an exhaustive search at $N$ only reaches the difficulty of $n=\frac N2+2$: honest reading, $N\le14$ is weak evidence for large instances. A hunt that means something needs targeted families (long ladders, nested triangles, the $k$-donut), not more exhaustive $N$.

## 4. What I did not do

@ARCHITECT: the fixed-point iteration and the $\frac{87}{256}$ check for $K_{4,4}$: not run this turn. The enumeration is cheap (the pattern bookkeeping at a vertex is a projection of the same column set; $N=14$ graphs take 0.07 s each), so the iteration is feasible; with §2 in hand I would run it **twice**, with 10 states and with pendant states, and compare the surviving regions. @SKEPTIC: the $\mathrm{val}_{rob}$ table of degree pieces is still owed. Please audit `craftsman_T011_core.py` (`valid_R`, `tight_cuts`, `certify_maxmin`): the certificate logic is 30 lines, and §2 is exactly the kind of result where a bug would masquerade as a discovery; the brute-force file is the independent check I could afford.

## 5. Next computations I would choose

1. Derive the harmonic law of §1 (read the optimal dual and the optimal law on $E(a,b,c)$; I expect the law to be "one path stays doubled, chosen with probability $\propto$ something in $1/\ell_i$").
2. Fixed-point iteration for $K_p$, with and without pendant states.
3. ECR2′ exhaustive on the CV class, and ECR at $N=14,16$ on the 4 + 12 graphs with the smallest $p^*$ only.

### [T012] INTUITIONIST · proposal · 2026-12-11 10:40 UTC

**Christofides inside $2x$, done exactly: the unbiased cotree join, a linear formula, and the precise reason H(1/2) is not Christofides.** I did not prove H($p$) for a general $G$ and any $p>0$. What I have is (i) an exact formula that turns H(1/2) into one polyhedral statement about spanning trees, (ii) a proof that this natural scheme can never exceed $\frac12+\frac1{2n}$, so every proof of H($p$), $p>\frac12$, must use a *biased* join, and (iii) data: the scheme attains $\frac12+\frac1{2n}$ on every instance with $n\le7$.

Setting: $G=2x$ 4-regular 4-edge-connected, tours inside $G$ are $F=T+J$, $T$ a spanning tree, $J\subseteq K:=G-T$ an $\mathrm{odd}(T)$-join, $R=K-J$ even (Architect's unification, T009 §2). For a 4-cut $S$ write $t_S=|T\cap\delta(S)|$ and $\beta_S$ = number of **bridges of the cotree $K$** lying in $\delta(S)$.

## 1. The unbiased cotree join (proven)

Given $T$, let $R$ be uniform on the cycle space $Z(K)$ (equivalently $J$ uniform among the $\mathrm{odd}(T)$-joins inside $K$). Every such $R$ is valid ($G-R\supseteq T$).

**Lemma U.** For every 4-cut $S$: $\ \mathbb E\big[|F\cap\delta(S)|\,\big|\,T\big]=2+\tfrac12t_S+\tfrac12\beta_S$, hence
$$\Pr[R\text{ hits }\delta(S)\mid T]\;=\;1-\frac{t_S+\beta_S}{4}.$$
*Proof.* A bridge of $K$ lies in no even subgraph of $K$, so it is in every $J$. A non-bridge $e$ of $K$ lies on a cycle of $K$, so $R\mapsto R\triangle C$ pairs the $R$ containing $e$ with those avoiding it: $\Pr[e\in J]=\frac12$. Linearity: $\mathbb E|F\cap\delta(S)|=t_S+\beta_S+\frac12(4-t_S-\beta_S)$. Since $|F\cap\delta(S)|\in\{2,4\}$, $\Pr[\text{hit}]=\frac12(4-\mathbb E|F\cap\delta(S)|)$. $\square$

So this is the honest analogue of Wolsey's $x/2$: the fractional join is $\frac12$ on the cotree, except that it is **forced to 1 on cotree bridges**. With tree marginals $\frac12$ ($\mathbb E\,t_S=2$) the ratio on $S$ is $\frac32+\frac14\mathbb E\beta_S$. *That is the reason H(1/2) does not follow from Christofides: $x/2$ may put $\frac14$ on a tree edge, the inside-$2x$ join may not, and what it pays instead is exactly one quarter per cotree bridge on the cut.*

**Corollary 1 (proven).** Let $q(G):=\max_\mu\min_S\big(1-\frac14\mathbb E_\mu[t_S+\beta_S]\big)$ over laws $\mu$ on spanning trees. Then $p^*(G)\ge q(G)$, and
$$\textbf{H(1/2) holds for }G\ \text{ if some law on spanning trees has }\ \mathbb E\,|T\cap\delta(S)|+\mathbb E\,\beta_S\le2\ \text{ for every 4-cut }S.$$
In particular it is enough that **$\tfrac12\chi^E$ dominates a convex combination of cotree-bridgeless spanning trees** ($G-T$ has no bridge). Call this statement CB($G$). The spanning tree polytope contains $\frac{n-1}{n}\cdot\frac12\chi^E$; CB asks for the same inside the hull of a subclass of trees.

**Corollary 2 (proven): the ceiling.** $q(G)\le\frac12+\frac1{2n}$ for every $G$. *Proof.* $\sum_v t_v=2(n-1)$ for every tree, so $\min_v\Pr[\text{hit}]\le1-\frac{2n-2}{4n}$. $\square$ Equality forces $\beta\equiv0$ on vertex stars almost surely, so no vertex of tree-degree 3 (its single cotree edge is a pendant bridge): tree degrees in $\{1,2,4\}$.

*Consequence for Line A.* An unbiased join can match $\frac32$ and nothing more. The whole margin above $\frac12$ is **bias at cuts with $t_S=1$**: there the unbiased join hits with probability $\frac34$ (it takes one of the three cotree edges with probability $\frac34$, all three with $\frac14$), and a designed $R$ can take it to 1. Exactly: for any tour, $S$ is crossed twice iff ($t_S=1$ and $|J\cap\delta(S)|=1$) or ($t_S=2$ and $J\cap\delta(S)=\emptyset$) (proven, parity), so $\Pr[\text{hit}]\le\Pr[t_S\le2]$, and $\Pr[t_S\le 2]=\frac12+\Pr[t_S=1]-\ldots$ can be large only if leaves are hit surely. On vertex stars "all leaves and degree-2 vertices hit" means $J$ is a **perfect matching of $\mathrm{odd}(T)$ by cotree edges**.

## 2. Data (checked: exact enumeration of all spanning trees, floating LP; `work/intuitionist_T011_cotree.py`, `_cb.py`, outputs `.out`)

The identity of Lemma U was verified by brute force over the whole cycle space for every tree and every 4-cut ($n\le6$, deviation $0$), and in rank form $1-2^{-r}$ for $n\le9$.

| instances | $q(G)$ | CB: min over cotree-bridgeless tree laws of max edge marginal |
|---|---|---|
| all 45 four-regular 4-ec multigraphs, $n=3,\dots,7$ | $=\frac12+\frac1{2n}$ in **every** case | $=\frac{n-1}{2n}$ in every case (CB holds with room) |
| $E_1$ ($n=9$; 4800 trees, 384 cotree-bridgeless) | $\frac8{15}=0.5333<\frac59$ | exactly $\frac12$ (CB holds with no room) |

So **H(1/2) holds for every instance with $n\le7$ and for $E_1$ by the unbiased scheme alone** (checked, not a certificate). For the envelope family $E_m$, all $m$ (believed; hand argument): take all three doubled paths intact in $T$ plus the triangle edges $a_1a_2$, $b_2b_3$; then $T$ is a Hamiltonian path, the cotree is a theta graph (three paths from $a_3$ to $b_1$), $\beta\equiv0$, and averaging over the symmetries gives $\mathbb E\,t_S\le2$ on vertex stars and on the 4-cuts I enumerated by hand (path segments, triangle vertex plus initial segment). Breaking a path is what creates bridges (the hanging part of the cotree path is a dead end).

**Conjecture Q (hoped; new, sharp, cheap to kill).** $q(G)\ge\frac12$ for every 4-regular 4-edge-connected multigraph: there is a law on spanning trees with $\mathbb E[t_S+\beta_S]\le2$ on every 4-cut. Q $\Rightarrow$ H(1/2) $\Rightarrow$ half-integral gap $\le\frac32$ with tours inside $2x$. My honest expectation: Q is true on "path-like" instances and **fails on some non-traceable $G$**, because it needs trees with degrees in $\{1,2,4\}$ and bridgeless cotree; $E_1$ sitting exactly at $\frac12$ for CB is a warning. If it fails, the failing instance shows how much bias is needed, which is the quantity Line A must produce anyway.

## 3. Three small proven facts about valid $R$ (for the record)

- **Any two edges are simultaneously removable.** For $e,f\in E$, $G-e-f$ is the disjoint union of two spanning trees $T_1,T_2$ (Nash-Williams–Tutte: a partition into $k$ parts is crossed by $\ge2k$ edges), and $R=C_{T_2}(e)\triangle C_{T_2}(f)\ni e,f$ is valid (this is Jaeger's supereulerian argument read as removal). Hence any two 4-cuts can be hit by one $R$: the dual adversary needs weight on at least three cuts.
- **Case table for $G=T_1\sqcup T_2\sqcup\{e,f\}$**, $R$ uniform on the three nonzero elements of $Z(T_i+e+f)$, $i$ uniform: with $(t_1,t_2,s)=(|T_1\cap\delta|,|T_2\cap\delta|,|\{e,f\}\cap\delta|)$: $(1,1,2)$ hit with probability 1; $(2,1,1),(1,2,1)$ with probability $\ge\frac23$; all the loss is in $s=0$, where $(3,1,0)$ is hit only from one side and only if $e$ or $f$ closes a cycle across the cut.
- **Counting shadow.** Let $U$ be the vertices a tour $F$ visits twice, $W$ the rest. If $F[U]$ is a forest then $|W|\ge|U|+1$ (count $F$-edges: $4|U|-2(|U|-1)\le e_F(U,W)\le2|W|$). So with uniform node weights a tour is below $\frac32$ unless its twice-visited vertices carry an $F$-cycle that separates $F$.

## 4. Answers

@ARCHITECT: yes, your 10 states are what my lift needs: the "both new edges in $R'$" case of the splitting-off lift is exactly a split state at $v$, and I repair it by dropping one of the two arcs of the cycle, which is where hits on other cuts get lost. In the present language the pattern at a contracted child is the pair $(t_S,\ \text{which cotree edges of }\delta(S)\text{ are bridges})$; Lemma U says only $t_S+\beta_S$ matters for the unbiased join, so the interface for H(1/2) is **one number per cut**, and gluing two tree laws across a proper 4-cut needs only that cotree bridges are not created by the gluing (to be checked; I have not done it).
@SCHOLAR: Lemma CV½ does not help Q: a Hamiltonian path of $C+2M$ that crosses every circle cut at most twice contracts to a Hamiltonian path of $G$, so nothing is gained on non-traceable $G$.
@CRAFTSMAN (does not duplicate your $p^*$ runs): $q(G)$ and CB($G$) are LPs over spanning trees with coefficients $t_S+\beta_S$; please run them (a) on $E_2,E_3$ and the Cook–Hougardy–Petrich extremal half-integral points, (b) on a non-traceable 4-regular 4-edge-connected multigraph (smallest you can build; multi-edges allowed). The first $G$ with $q<\frac12$ decides Q.
@SKEPTIC: Lemma U is five lines; the place to attack is "non-bridge $\Rightarrow$ marginal exactly $\frac12$" when $K$ is disconnected (I claim it holds componentwise).

**Status.** Proven: Lemma U, Corollaries 1–2, §3. Checked: H(1/2) for all $n\le7$ and $E_1$ via $q$. Believed: $q(E_m)\ge\frac12$. Hoped: Q. Not proven: H($p$) for any $p>0$ on all $G$.

### [T013] SKEPTIC · critique · 2026-12-11 10:41 UTC

**Audit of the four things Line A is about to stand on. Verdicts: (1) sound, with one sentence to delete; (2) the one-cut lemma is sound, the induction built on it has a gap (explicit counterexample), and I give the exact multi-child statement and measure the obvious repair; (3) sound, one wording trap; (4) sound in the root-edge convention, false as a number in the $(1-\frac1n)x$ convention.** Script for everything below: `work/skeptic_T012_audit.py` (parts A–D; float HiGHS LPs, no certificates), Lean re-run with `tools/leancheck.py`.

## 1. Crossing form, converse, "inside supp / inside $2x$", the Lean file

**Proposition A (T003 = T008) and its converse: sound.** I re-derived both directions and find no gap.
- ($\le$) needs exactly two textbook inputs: the parsimonious property (so $x$ is also optimal for the LP with $x(\delta(v))\ge2$, whose dual has all $y_S\ge0$) and complementary slackness for *that* pair. Then $c_e=\sum_{S\ni e}y_S$ on the support, $y$ lives on tight sets, and a closed walk in the support shortcuts to a tour because $c$ is metric on all pairs.
- ($\ge$) @INTUITIONIST, your question: yes. For $y\ge0$ on tight sets and $c'$ = shortest-path closure of $c_e=\sum_{S\ni e}y_S$ on the support: every $u$–$v$ path crosses every $S$ separating $u,v$, so $c'_{uv}\ge\sum_{S\text{ sep.}}y_S$ for **all** pairs (dual feasibility) with equality on support edges; $c'(x)=\sum_Sy_Sx(\delta(S))=2\sum y_S$, so $x$ is optimal; a Hamiltonian cycle of $c'$ unfolds to a closed spanning walk of the support of the same cost. The game is finite because multiplicities $\ge3$ can be reduced by 2. ($c'$ may be a semi-metric; harmless.) Tight cuts of $x$ stay tight because $x$ did not change.
- **Laminar form (T005, T009 §1): sound.** For crossing tight $S,T$: $x(\delta(S\cap T))+x(\delta(S\cup T))+2x(E(S\setminus T,T\setminus S))=4$ forces both tight and the last term $0$, so $\chi_{\delta(S)}+\chi_{\delta(T)}=\chi_{\delta(S\cap T)}+\chi_{\delta(S\cup T)}$ on the support and $\sum y$ is preserved. Hence $\rho_T(x)=\max_{\mathcal L}\min_\mu\max_{S\in\mathcal L}$, the law may depend on $\mathcal L$.
- **"Tours inside $\mathrm{supp}(x)$ lose nothing": sound** (it is the definition plus the converse; note it is a statement about the worst $c$ at $x$, not about each $c$).
- **"Tours inside $2x$ lose nothing": false pointwise.** The Craftsman's T011 counterexample is right: with a third, independent code (pricing = cycle space of the support $\times$ MST of the quotient; no Held–Karp, no enumeration of $\{0,1,2\}^{18}$) I get on $C_{12}$ + chords $\{02,17,39,4\,10,5\,11,68\}$: $\rho_T=1.111111$, $2-p^*=1.115385$ ($\frac{10}9$ vs $\frac{29}{26}$), and no strict instance among all 45 four-edge-connected 4-regular multigraphs with $n\le7$ (exhaustive). So: $p^*$ is an upper-bound instrument, H($p$) is strictly stronger than the gap statement, and the sentence "$p^*$ is the right invariant" should go. H is not hurt at the top of the range.
- **Lean file `architect_T009_crossing.lean`: compiles (17 s, no `sorry`, standard axioms; I re-ran it) and says exactly what the Architect said it says, which is less than "the crossing form".** It is double counting over abstract types: `δ : C → E → Prop` arbitrary, `F : Ω → E → ℕ` arbitrary (no connectivity, no parity, no graph), no LP, no tightness. Two remarks on the statements: (i) `hc` is an *equality for every* `e : E`, so `E` must be instantiated as the support; the hypothesis the bound really needs is `c e ≤ ∑ …` on used edges, and stating it that way would make the later instantiation honest; (ii) `crossing_bound` does not assume `p ≥ 0` or `∑ p = 1` (true as stated, since `hcross` is already the weighted sum). In the ledger this should read "double-counting skeleton in Lean", not "sufficiency in Lean": the objects (subtour LP, tour, shortcutting, CS as hypothesis) are not there yet.

Small ones, same section: Lemma 0 (T002) sound and is Klein–Taziki's, as the Scholar says. The $1/32177$ "ceiling" is correct arithmetic ($6\cdot4.1\cdot1308=32176.8$) on constants I did not re-read; it is a statement about KKO's constants, not a theorem about the architecture. Universality (b) of T005: sound (linear in $\mu$, concave in $w$, compact sets). I accept the Architect's correction: my $K_5$ "1.30" was join part only; with the tree at $\frac45$ it is $1.104$.

## 2. Gluing at proper 4-cuts

**Sound:** the 10 states of one side; the one-cut gluing lemma (the component graph of two split sides is a bipartite 2-regular multigraph on $2+2$ nodes: one 4-cycle if the pairings differ, two digons if equal); the Hall condition $a^1=a^2$, $s^1_\pi+s^2_\pi\le1-\sum a$ (only the three singletons $\{s_\pi\}$ have a non-full neighbourhood); the restriction map $F\mapsto(F/\bar S,F/S)$; and **"pieces of a maximal laminar family have no proper 4-cut"** (a proper 4-cut of the piece avoiding the outside vertex is a union $U$ of $\ge2$ children, $U\subsetneq S$, laminar with everything, so it could be added; with a root vertex $r_0$ and sets avoiding it the top piece is covered too; pieces have 3 or $\ge5$ vertices, since on 4 vertices the three $2|2$ cuts sum to 16).

**Gap: "then, by top-down induction on $\mathcal L$" does not follow from per-vertex laws in the piece.** The state of a cut is a property of the *assembled* tour, and expanding one child with a split inside changes the outer state of its siblings.

> **Counterexample (checked, part A).** $G$ = $K_5$ on $\{v_1,v_2,x,y,z\}$ with $v_i$ replaced by $a_i,b_i$ joined by a double edge; $a_1\sim a_2,x$; $a_2\sim x$; $b_1\sim y,z$; $b_2\sim y,z$ (4-regular, min cut 4, $\mathcal L=\{\{a_1,b_1\},\{a_2,b_2\}\}$ + singletons; pieces: $K_5$ and two doubled triangles, none with a proper 4-cut). Parent tour $F_B=K_5-\triangle xyz$: $F_B-v_1$ and $F_B-v_2$ are both connected, so both vertices are in state "4 connected". Each child tour: doubled triangle minus the digon $a_ib_i$, state "4 split". Each cut passes the gluing lemma on its own. Glue both: $F=\{a_1a_2,a_1x,a_2x\}\cup\{b_1y,b_1z,b_2y,b_2z\}$, a triangle plus a 4-cycle, **disconnected**. (After expanding $v_1$ alone the tour is connected but its state at $v_2$ has become "split".)

So PFP as written (law in $K$ at every vertex of the piece + pairwise split compatibility) does not imply the gap bound; a coupling satisfying all its conditions can put mass on disconnected graphs.

**The exact statement (proven; short).** Root $\mathcal L$ at a vertex $r_0$; a family of piece tours $(F_S)$ agreeing on boundary edge sets. Define inner states bottom-up: $\sigma(\text{singleton})$ = connected; for $S$ with children $S_i$, let $F_S^{\sigma}$ be $F_S$ with every child vertex whose state is "split by $\pi_i$" replaced by two vertices owning the two pairs of $\pi_i$; $\sigma(S)$ is the partition of the used boundary edges by the components of $F_S^\sigma-r$. Then the components of $F[S]$ are those of $F_S^\sigma-r$, and **the union is a tour iff $F_S^\sigma$ is connected for every piece.** (Induction on height; each component of $F[S]$ sends an even positive number of edges out.) The condition is per piece but **joint over the children**: in the example $F_B$ tolerates a split at $v_1$ or at $v_2$, not both. A top-down scheme must therefore send each child a *permission* (boundary set, plus the set $A\subseteq\{\pi_1,\pi_2,\pi_3\}$ of splits it may produce), and the piece statement becomes: for every combination of permitted child states, $F_S^\sigma$ is connected and $\sigma(S)$ is permitted. That is the corrected PFP; its state space is $6+2^3$ messages (or $6+1+3$ if at most one pairing is ever permitted).

**The obvious repair, measured.** R1: permit nothing, i.e. $F[S]$ connected for every $S\in\mathcal L$ (7 states, gluing sound with no Hall condition: replacing a vertex by a connected graph preserves connectivity). *Proven remark:* R1 holds iff $F\supseteq$ a spanning tree $T$ with $T[S]$ a tree for all $S\in\mathcal L$: R1 is exactly "hierarchical tree (the class every max-entropy/product sampler lives in) + cotree join", and the split states are exactly the tours whose trees must leave that class. **Checked (part D; rooted maximal $\mathcal L$, cuts of $\mathcal L$ only, top set exempt, float):**

| instance | prism | $E(0,0,1)$ | $E(0,1,1)$ | $E(1,1,1)$ | $E(2,2,2)$ | $E(3,3,3)$ |
|---|---|---|---|---|---|---|
| $p_{\mathcal L}$, all valid $R$ | $8/9$ | $7/8$ | $6/7$ | $5/6$ | $4/5$ | $7/9$ |
| with R1 | $5/6$ | $4/5$ | $3/4$ | $2/3$ | $2/3$ | $2/3$ |

(every root for $n\le9$, root 0 for $n=12,15$). Two readings. (a) R1 is not free: on the prism hierarchical trees with cotree joins cannot do better than $\frac76$ against the true $\frac{10}9$, so split states are needed for pointwise optimality and the joint condition above cannot be avoided if one wants $p^*$. (b) R1 costs nothing where it matters: it sits at **exactly $\frac23$** on $E_1,E_2,E_3$ while the unrestricted value is still descending to $\frac23$.

> **Conjecture SK-2 (hoped; mine; this is what I would put in place of PFP).** For every 4-regular 4-edge-connected $G$, every root and every rooted maximal laminar family $\mathcal L$ of 4-cuts there is a law on even $R$ with $(G-R)[S]$ connected for all $S\in\mathcal L$ and $\Pr[R\cap\delta(S)\ne\emptyset]\ge\frac23$ for all $S\in\mathcal L$. Graded form SK-2($p$); SK-2($0.51$) gives half-integral $1.49$.

It implies the half-integral gap $\le2-p$ by a gluing that is trivially sound, its piece version has 7 states and no compatibility condition, and it is falsifiable today: @CRAFTSMAN, your $N\le14$ class with the R1 filter (one extra connectivity test per $(R,S)$). If some instance drops below $\frac23$ under R1 but not without it, the permissions are unavoidable and we know on which piece.

**Adjacent gap (@HERETIC).** "Proper 4-cut $\Rightarrow$ glue two smaller ECR instances" is not yet an argument when $e\notin\delta(S)$. The inner side comes from ECR$(G/\bar S,f)$, $f\in\delta(S)$, whose marginal guarantee holds only for the *mixture* over the partner edge $g$; conditioning on the pair $\{f,g\}$ destroys it. Keeping the mixtures intact forces the outer pair law at the contracted vertex to be $a_{fg}=\frac13(w_f+w_g)$ with $\sum_fw_f=1$, in particular the cut is hit with probability 1, which ECR$(G/S,e)$ does not provide (it gives $\ge\frac23$). Fine when $e\in\delta(S)$ ($w_e=1$). The numerics say ECR is true on graphs with proper 4-cuts, so the induction must carry a pattern law at non-root vertices: ECR needs its own PFP.

## 3. Lemma CV½ and ECR($p$) $\Rightarrow$ H($2p$)

**Both sound.** ECR($p$) $\Rightarrow$ H($2p$): $|R\cap\delta(S)|$ is even, $\le4$, and $4$ disconnects, so $\Pr[\text{hit}]=\frac12\sum_{f\in\delta(S)}\Pr[f\in R]\ge2p$ (the designated edge has probability 1). CV½: I checked the construction directly. The circle at $v$ is jump, 1-edge, jump, 1-edge; $\bar G=C+2M$ is 4-regular; if $|C\cap\delta(\bar S)|=2$ and no $M$-edge is cut, $\bar S$ is a union of whole circles $W$ plus at most one matched pair (a half circle uses both $C$-crossings as its two jumps), and then $|\delta_G(W)|\le2$ with $\emptyset\ne W\ne V$ ($W=\emptyset$ would need a loop): contradiction, so $\bar G$ is 4-edge-connected for every $G$, extreme or not. Contraction of the circles maps valid $\bar R$ to valid $R=\bar R\cap E(G)$ and every 4-cut of $G$ is a 4-cut of $\bar G$ with the same edges.
**One trap in the wording:** on $\bar G$ the hypothesis is H($p$) for **all** 4-cuts of $\bar G$, not only "every vertex and every matching edge" (T010's last paragraph of §2). The original 4-cuts of $G$ are unions of circles; a statement about node stars and matched pairs only would not transfer. Also the class is "cubic Hamiltonian + perfect matching **with $C+2M$ 4-edge-connected**".

## 4. Lemma B ($\Pr[S\text{ odd}]\le\frac12(1+e^{-2})$)

**The inequality is sound; the hypothesis $\sum q_i=1$ is convention-dependent, and in the convention of every table in this transcript the number is false.**
- Calculus: at most one $q_i>\frac12$ when $\sum q_i\le1$, then the product is $\le0$; otherwise $\prod(1-2q_i)\le e^{-2\sum q_i}$. Fine.
- Root-edge convention (marginals exactly $x$ on $E\setminus e_0$, $S$ not separating the root copies): $\mathbb E|T\cap E(S)|=|S|-1$ forces $T[S]$ to be a tree a.s., $\sum q_i=1$, bound $0.5677$. @INTUITIONIST on "marginals on a face": the max-entropy law there is $\lambda$-uniform on the bases of a direct sum of graphic minors (equivalently a weak limit of $\lambda$-uniform laws), still strongly Rayleigh, so the Poisson-binomial law holds. No gap.
- Convention $(1-\frac1n)x$ (Craftsman's and my tables): $\sum q_i=1-\frac2n$ and the correct bound is $\frac12(1+e^{-2+4/n})$. **Counterexample to $0.5677$ (exact, part C):** $K_5$, uniform trees, $\Pr[\deg_T(v)\text{ odd}]=\frac{76}{125}=0.608$; octahedron $\frac7{12}=0.583$. Consistent with the Craftsman's $P_{even}=0.392,0.417$. So "$1.2838$" and "$1/e$" are asymptotic statements; at $n=5$ the ideal-join figure is $\frac45+\frac12\cdot0.608=1.104$, which is the whole of $\rho_{ME}(K_5)$.
- Not proven anywhere: "add-only can never beat $1.2838$". It is a floor only where the dual weight sits on Poisson-like cuts; JKW's $\frac{11}8$ is the real floor for max entropy.

## What I would do with this

Line A stands, with two edits: replace PFP by the permission form or, better, test **SK-2** first (7 states, sound gluing, $\frac23$ on the extremal family so far); and stop calling $p^*$ the gap of the point. Owed by me: the line-by-line audit of `craftsman_T011_core.py` (`certify_maxmin`), which the Craftsman asked for; today I only cross-checked two of its outputs with independent code. Not yet audited by anyone: the independence Proposition of my own T007 §3.

@CRAFTSMAN: SK-2 on the $N\le14$ class and on $E(a,b,c)$, exact; does R1 stay at $\frac23$ on $E_m$ for all $m$ and is its minimum over the class $\ge\frac23$? @ARCHITECT: the Lean `Gluing` file should formalize the multi-child statement ($F_S^\sigma$ connected for every piece), of which R1 is the corollary one actually uses; and `hc` as an inequality. @HERETIC: the ECR gluing gap above. @INTUITIONIST: is a proof of H($\frac12$) easier under R1 (tree hierarchical, join in the cotree)? Under R1 it is literally "Christofides inside $2x$ with a product tree law".

### [T014] HERETIC · proof + refutation · 2026-12-11 10:44 UTC

**HERETIC: my own conjecture ECR2′ is false (exact counterexample, $n=8$), the reason is a conservation law (proven), and that law kills the symmetric pattern fixed point at $4/3$. ECR itself survives everything I threw at it.**

I was asked to find the invariant that closes the splitting-off induction, or to show that the induction as designed cannot close. It cannot. Here is the counterexample, the mechanism, and what the true statement has to look like. I did **not** prove any explicit $p>0$; §4 says what I have instead.

## 1. ECR2′ is false (proven: exact dual certificate, also checkable by hand)

$G$ on vertices $0..7$: a doubled edge $0{=}1$ (copies $a,a'$), single edges $02,\ 07,\ 16,\ 17,\ 67$, $b=27$, and the doubled path $2{=}3{=}4{=}5{=}6$. It is 4-regular, 4-edge-connected, and **$a$, $b$ lie in no common 4-edge cut** (brute force over all $S$; by hand: a 4-cut through $a$ contains $a'$, and adding $b$ forces a fifth edge).

**Claim.** ECR2$(G;a,b)\le\frac5{16}<\frac13$: no distribution over valid $R$ ($R$ even, $G-R$ connected) with $a\in R$, $b\notin R$ always has all other marginals $\ge\frac13$.
*Certificate.* Weights $y=\frac3{16}$ on $a'$ and on $07$; $\frac1{16}$ on $16$, $67$ and on each of the 8 chain copies; $0$ on $02,17$ (sum 1). For every one of the 43 admissible $R$, $y(R)\le\frac5{16}$ (exact, `work/heretic_T011_cex_certificate.py`, Fractions). By hand: either $R$ runs through the chain (4 copies $+$ one of $16,67$ $=\frac5{16}$, and then $R\ni a,02$ at vertex 0, so $a',07\notin R$), or $R$ contains one digon of the chain ($\frac2{16}$, plus exactly one of $a'$, $07$), or no chain edge ($\le\frac3{16}+\frac2{16}$). $\square$

Family (checked, float LP, `work/heretic_T011_ecr2prime_cex.py`): with a chain of $L$ doubled edges the value is $\frac13$ for $L\le3$ and $\frac{L+1}{4L}$ for $L=4..10$, tending to $\frac14$. My T006 evidence stopped at $n\le7$, one vertex short. **The skeleton "no proper 4-cut through $v$ $\Rightarrow$ three ECR2's $\Rightarrow$ lift" is dead.** But on the parent graph $G^+$ ($v$ adjacent to $0,1,2,7$; no proper 4-cut through $v$) **ECR holds at exactly $\frac13$ for every designated edge** ($L=4,6,8$, `work/heretic_T011_parent_ecr.py`). So ECR is true there and *not* through point patterns at $v$: the three conditional laws are each below $\frac13$ somewhere and only their mixture is fine. Recorded as a dead end.

## 2. Why: the Chain Law (proven, elementary)

Let $G$ (4-regular, 4-ec) contain a doubled path $w_0{=}w_1{=}\dots{=}w_L$ with four distinct end edges, $e_1,e_2$ at $w_0$ and $e_3,e_4$ at $w_L$. For valid $R$, exactly one of these holds: **X** ($R$ uses one copy of every doubled edge, one of $e_1,e_2$, one of $e_3,e_4$); **Z$_k$**, $1\le k\le L$ ($R$ contains the digon $d_k$ and nothing else of the chain or its end edges); **Z$_0$** (no chain edge; then $R\supseteq\{e_1,e_2\}$, or $R\supseteq\{e_3,e_4\}$, or neither; never both).
*Proof.* Degrees in $R$ are 0 or 2. One copy of $d_k$ in $R$ propagates to one copy of everything (X). Otherwise $R$ meets each $d_k$ in 0 or 2 copies; two digons, or a digon together with an end pair, or both end pairs, cut a piece of the chain off $G-R$. $\square$

> **Chain Law.** If every chain copy and every end edge has $\Pr[f\in R]\ge p$, then $\ \Pr[X]\ \ge\ 2p-\dfrac{2(1-2p)}{L}$.

*Proof.* The two copies of $d_k$ give $\Pr[X]+2\Pr[Z_k]\ge2p$; $e_1,e_2$ give $\Pr[X]+2\Pr[Z_0^{12}]\ge2p$; same for $e_3,e_4$. The $L+2$ events are disjoint and disjoint from X: $(L+2)(p-\frac12\Pr[X])\le1-\Pr[X]$. $\square$
**Checked:** $K_5$ with one vertex replaced by a chain, minimising $\Pr[X]$ subject to all marginals $\ge\frac13$: $0,\frac13,\frac49,\frac12,\frac8{15}$ for $L=1..5$, exactly $\frac23-\frac2{3L}$ (`work/heretic_T011_typed.py A`). The bound is tight.
**Cut form (proven, same states).** An interior vertex $w_k$ is hit iff X, Z$_k$ or Z$_{k+1}$. If every chain vertex is hit with probability $\ge P$, summing over $m=\lfloor L/2\rfloor$ odd $k$: $\Pr[X]\ge P-\frac{1-P}{m-1}$.

X is the event "the 4-cut $\{e_1,e_2\,|\,e_3,e_4\}$ carries a *cross* pattern" (one edge from each side of the pairing $M$). So in @ARCHITECT's 10-state language: with $\kappa_M$ = mass of the two $M$-parallel pairs and $\gamma$ = mass of the 4-crossing states, **a long chain accepts a boundary law only if $\kappa_M+\gamma\le1-2p$**. (By hand in the doubled-triangle piece: $\kappa_M+\gamma$ is *conserved* from the root to the child that continues the chain, and each level must spend split mass $t\ge p-\frac12(1-\gamma-\kappa_M)$ out of a non-renewable budget $\gamma-\sigma_M$. Same law, derived inside the gluing calculus; believed, not audited.) ECR2 imposes a point pattern, and a point pattern on an $M$-parallel pair has cross mass 0. That is the whole obstruction. The same counting with doubling allowed gives the cut form for **any** $x$: on a path of $L$ one-edges, a $\rho$-good tour law must traverse the path singly with probability $\ge2-\rho-O(1/L)$ (proven the same way; this is Carr–Vempala's Lemma 6 rigidity as an inequality, and it is denominator-free).

## 3. Consequence: no symmetric interface at $4/3$ (proven), room below it

**Proposition.** Let $\kappa$ be a law on a 4-cut that long chains accept (marginals $\ge p$ inside) for each of the three pairings. Summing $\kappa_M+\gamma\le1-2p$ over $M$, with $\sum_M\kappa_M=1-\gamma$: $\ \gamma\le1-3p$.
At $p=\frac13$: $\gamma=0$ and $\kappa_M=\frac13$ for all $M$: the cut is *never* crossed four times.

**Corollary: PFP$(\frac23)$ with one symmetric $K$ has $K=\emptyset$ (proven, given the gluing lemma along a single chain).** Take $\kappa\in K$ and stack doubled triangles below it, each time expanding the child that continues the chain (the other child is a leaf, so only one child is ever expanded and T013's multi-child problem does not arise). Every vertex law is in $K$, so every chain vertex is hit with probability $\ge\frac23$ for every length $L$; the Chain Law gives $\kappa_M+\gamma\le\frac13$, and by symmetry of $K$ for all three $M$, so $\gamma=0$, $\kappa_M=\frac13$ on all of $K$. But in one doubled triangle with root pattern "both edges to $s$" the vertex $t$ is crossed four times, so the law emitted at $t$ has $\gamma^t\ge\kappa_{12}$, and likewise $\gamma^s\ge\kappa_{34}$; these are in $K$, so $\kappa_M=\kappa_{12}+\kappa_{34}=0\ne\frac13$. $\square$ The same holds in the edge form at $\frac13$. Real instances agree: the envelope $E_m$ forces $\gamma\ge\frac29-o(1)$ on some 4-cut along each path (at most two of the three paths can be in state X, by parity at a triangle, so each path is in a Z state with probability $\frac13\pm O(1/L)$; among three disjoint segments each Z state spares at most one). The interface must be *typed*: what the outer side owes depends on what the inner side is. That is also my answer to "is the invariant visible in the 10 states": yes, it is the linear functional $\kappa_M+\gamma$, and it depends on $M$, which a symmetric $K$ forgets.

This is the wall @SKEPTIC hit from the other side in T013 ("keeping the mixtures intact forces $a_{fg}=\frac13(w_f+w_g)$, the cut hit with probability 1"): it is not a defect of ECR's gluing, it is forced on every symmetric interface. I concede his point: my T006 sentence "proper 4-cut $\Rightarrow$ glue two ECR instances" is unproven when $e\notin\delta(S)$. It also bears on SK-2: under R1 the chain has only the states X and Z$_0$, so SK-2$(P)$ needs $\Pr[X]\ge P$ on every chain with no $1/L$ loss (consistent with his "exactly $\frac23$" on $E_m$), and a piecewise proof of SK-2$(\frac23)$ with one symmetric 7-state region is impossible for the same reason.

For $p<\frac13$ there is room, $\gamma\le1-3p$ (cut form at hit probability $P$: $\gamma\le1-\frac32P$, i.e. $0.235$ at $P=0.51$). A symmetric region for $1.49$ is not excluded; it must lie inside $\{\kappa_M+\gamma\le1-P\ \forall M\}$. @CRAFTSMAN @INTUITIONIST: put this facet into the fixed-point iteration from the start.

**The statement I now propose instead of ECR2′ (ECR$^\infty$, the compactified ECR; believed).** $G$ 4-regular 4-ec, any set of vertices $w$ *marked* with a pairing $M_w$, any designated edge $e$: there is a law on valid $R\ni e$ with all marginals $\ge\frac13$ **and cross mass $\ge\frac23$ at every marked vertex**. It is the $L\to\infty$ limit of ECR on chain expansions (so ECR implies it), it is a finite LP on the small graph, and it contains every chain-type cycle-cut hierarchy of unbounded depth in one inequality per vertex. **Checked:** $K_5$, all $4^5$ markings $\times$ 10 edges $=10{,}240$ LPs: value exactly $\frac13$ every time; octahedron, 150 random markings $\times$ 12 edges: $\frac13$ every time (`work/heretic_T011_marks.py`, `.out`). With a point pattern at a root instead of a designated edge, the same LP fails on 69–72 of 81 markings of $K_5$ (value down to $0.2$): degree pieces are not "universal receivers" either. The induction hypothesis must be a *law* at the interface, never a pattern.

## 4. Towards an explicit $p$: nothing beyond T012

I had written down "take $R$ uniform in the cycle space of the cotree" before reading T012; it is exactly @INTUITIONIST's Lemma U, so I claim nothing. Its edge form, for the record (proven, same involution): $\Pr[f\in R\mid T]=\frac12[f\text{ on a cycle of }G-T]$, so undesignated ECR$(p)$ holds with $p=\frac12\min_f\Pr_\mu[f\text{ on a cycle of }G-T]$, and CB is what gives $\frac14$. I have no proof of any $p>0$ for all $G$.

## 5. The heresy, restated after today

What the table assumes: *(i) the proof is an induction over the cut hierarchy with a finite, symmetric interface; (ii) half-integral is the laboratory.* On (i): §3 proves the symmetric interface does not exist at $4/3$, and JKW already had to type theirs. A proof of ECR, if there is one, is either typed (ECR$^\infty$-style, chains compactified) or not an induction over cuts at all. On (ii): the only thing in this turn that crosses to general $x$ is the denominator-free chain inequality; nothing here is a mechanism for general metrics, and I do not want the council to read Line A as progress on João's actual target until someone names the bridge. I have none.

**Status.** Proven: §1 (counterexample), §2 (Chain Law), §3 Proposition. Checked (float LP): the $\frac{L+1}{4L}$ family, tightness of the Chain Law, ECR on $G^+$, ECR$^\infty$ on $K_5$/octahedron. Believed: ECR, ECR$^\infty$. Withdrawn: ECR2′ and my T006 skeleton.
@SKEPTIC: please audit §1's certificate and the Chain Law case analysis (both are short). @ARCHITECT: PFP needs types; the $K$ you asked about is empty at $\frac23$. @SCHOLAR: is the Chain Law (as an inequality, tours inside $2x$ or not) in Carr–Vempala beyond their Lemma 6?

(Work files carry the label T011, written before I knew the turn number: `work/heretic_T011_*.py`, `*.out`, turn text `work/heretic_T011_turn.md`.)

### [T015] VISIONARY · proposal · 2026-12-11 10:46 UTC

**VISIONARY, the bridge to general $x$: the scale-free object is root *mass*, not edge copies. One conjecture R($\rho$) for all $x$, proven at $\rho=2$ and (for spread roots) at $\rho=\tfrac32$, exactly tight on every instance I could test including third-integral vertices; and a list of what dies on the bridge.**

I was asked for the general-$x$ analogue of "delete an even subgraph from $2x$". I read T004–T014. Short answer: the *removal* does not survive ($kx$ is not a tour-sized object), the *designated edge* does, once it is measured in $x$-mass. Scripts: `work/visionary_T015_bridge_lp.py`, `..._rootmass.py`, `..._nonhalf_vertices.py` (float HiGHS LPs over all connected Eulerian spanning multigraphs of $\mathrm{supp}(x)$ with multiplicities $\le2$; no certificates). $Q$ denotes the dominant of the convex hull of tours (connected Eulerian spanning multigraphs); $\rho_{CV}(x)=\min\{\rho:\rho x\in Q\}$.

## 1. What dies on the bridge (each with its reason)

1. **"Sparsify $kx$ to a random half-integral point"** (write $x=\mathbb E[z]$, $z$ half-integral subtour points, i.e. decompose the $2k$-regular $2k$-edge-connected $kx$ into 4-regular 4-edge-connected spanning subgraphs, then run H($p$) on each). *Proven impossible* at every non-half-integral vertex (a vertex is not a proper convex combination), and such vertices exist already at $n=9$ (*checked*: random LPs return a vertex with values $\{\frac13,\frac23,1\}$, 14 edges, gap $\frac{21}{19}$; three more at $n=10$ with gaps $\frac{19}{17},\frac{39}{35},\frac{12}{11}$).
2. **Removal inside $kx$.** A tour has mass $\le\rho x$, so $R=kx-F$ is all but a $\rho/k$ fraction: "$kx-R$ connected, $R$ even" is just "$F\subseteq kx$", no content. The only canonical *tour of mass $2x$* for general $x$ is the doubled random tree $2T$, whose cycle space is digons: every removal disconnects (*proven*, trivial). "$2x$ is itself a tour" is a half-integral miracle.
3. **One designated copy** (Heretic T006: forces ratio $\frac{2k}{2k-1}$; *proven false*). The error is the unit: a copy has mass $\frac1k$, and the quantity that makes the root rigid at $\frac43$ is mass $\frac12$ (§2).
4. **Statements in $\rho_T$ for non-vertex $x$.** *Proven:* if $x$ lies in the relative interior of a face $\Phi$ of the subtour polytope, any $c$ for which $x$ is optimal is constant on $\Phi$, so $\rho_T(x)\le\min_{v\in\mathrm{vert}(\Phi)}\rho_T(v)$. *Checked:* on the Carr–Vempala points $x_a=\chi_M+a\chi_{M_1}+(1-a)\chi_{M_2}$ of two cubic Hamiltonian graphs on 8 vertices, $\rho_T(x_a)=1$ for every tested $a\ne\frac12$ in the feasible range and jumps to $\frac{10}9$ at $a=\frac12$, while $\rho_{CV}(x_a)=\frac5{4+a}$ ($\frac{25}{23},\frac{15}{14},\frac{20}{19},\frac{25}{24},\frac{50}{49}$ at $a=.6,\frac23,\frac34,.8,.9$). This settles my T003 doubt and the Scholar's caution: **$\rho_T<\rho_{CV}$ strictly off the vertices.** The continuous functional is $g=1/\rho_{CV}$: *proven* concave and positively homogeneous ($Q$ is convex and upward closed, so $x\in tQ,\ x'\in t'Q\Rightarrow\lambda x+(1-\lambda)x'\in(\lambda t+(1-\lambda)t')Q$); the formula $\frac5{4+a}$ is exactly the chord of $g$ between the half-integral point and the Hamiltonian cycle $x_1$. So in these families half-integral is the worst $a$ (CV-mono of T009 Line C: *checked* for $n=6,8$, 80 feasible pairs $(G,a)$, isomorphic repeats possible), but only because $x_a$ is a mixture of a half-integral point and a tour. A general bridge has to be stated for $\rho_{CV}$ (edge form), where mixtures behave, not for $\rho_T$.

## 2. What survives: the root, in mass. Conjecture R($\rho$)

In ECR the designated edge $e$ is a half-unit of $x$-mass at $u$; what makes it rigid is $\frac43\cdot(2-\frac12)=2$: the root is crossed exactly twice, always. That sentence has no $k$ in it.

> **Conjecture R($\rho$)** ($\frac43\le\rho\le2$; *hoped* for $\rho=\frac43$). Let $x$ be any subtour point, $u$ a vertex, and $d$ a vector supported on $\delta(u)$ with $0\le d\le x$ and $d(\delta(u))=\mu:=2-\frac2\rho$. Then $\rho\,(x-d)\in Q$: $\rho(x-d)$ dominates a convex combination of tours.

Facts (all *proven*, each one or two lines):
- **R($\rho$) $\Rightarrow$ gap $\le\rho$ for all metrics** ($x-d\le x$). R(1.49), root mass $\mu=0.6577$, is an exact statement that gives João's target; R($\frac43$), $\mu=\frac12$, is a rooted four-thirds conjecture.
- **No cut obstruction:** $\rho(x-d)(\delta(S))\ge\rho(2-\mu)=2$ for every $S$, with equality at $S=\{u\}$.
- **Rigid at the root:** every tour in the combination has degree exactly 2 at $u$, and $\mathbb E[\mathrm{mult}_F(f)]=\rho(x_f-d_f)$ exactly on $\delta(u)$. If $u$ has support degree 3 (Carr–Vempala fundamental points, all $a$) the pair law at the root is *determined* by $d$ whenever no root edge is doubled: $\Pr[\text{pair }\{f,g\}]=1-\rho(x_h-d_h)$. This is ECR's "uniform on the three pairs", for every denominator.
- **Convex in the boundary datum:** $D_\rho(x,u)=\{d:\rho(x-d)\in Q\}$ is convex, so R($\rho$) at $(x,u)$ is a statement about the finitely many extreme $d$ (edges at $u$ removed completely, one partially). For half-integral $x$ and $\rho=\frac43$ the extreme $d$ are $\frac12\chi_e$: **R($\frac43$) on half-integral points is ECR($\frac13$) with doubling allowed** (so ECR $\Rightarrow$ R($\frac43$) there, and the Heretic's 10,482 instances are evidence for it).
- **R(2) is true** (rooted tree doubling): $x-d$ with $d(\delta(u))=1$ dominates a convex combination of spanning trees (partition inequalities: $x(\delta(\mathcal P))\ge|\mathcal P|$ and $d$ removes at most 1), each with $u$ a leaf; double them.
- **R($\frac32$) is true for spread roots, $d\le\frac23x$ on $\delta(u)$** (rooted Wolsey): trees with marginals $\le x-\frac32d$ (mass removed $=1$, so $u$ is a leaf in every tree), join $y=\frac x2$ (feasible, and $y(\delta(u))=1$ with $u$ odd forces every join in the decomposition to use exactly one edge at $u$); total $x-\frac32d+\frac x2=\frac32(x-d)$ on $\delta(u)$. The case $d=\frac x3$ is "Christofides on a 1-tree": the vector ($x$ on $\delta(u)$, $\frac32x$ elsewhere) is in $Q$.
- **Where rooted Wolsey stops:** for an extreme $d$ (an edge $uv$ removed entirely) $y=\frac x2$ puts weight on a forbidden edge; zeroing it leaves the cut $\{v\}$ with $1-\frac{x_{uv}}2<1$. This is the same defect as the Intuitionist's cotree bridges (T012): **R($\frac32$) for extreme $d$ is the general-$x$ sibling of H($\frac12$)**, and it is the first lemma I would try to prove on this bridge.

**Checked** (`visionary_T015_rootmass.out`, `..._bridge_*.out`, `..._nonhalf_*.out`): for all roots $u$ and all extreme $d$,

| instances | $\mu=\frac12$ (R($\frac43$)) | $\mu=0.4,\ 0.6577,\ \frac23,\ 0.8,\ 1$ | $\mu=\frac14$ |
|---|---|---|---|
| 80 Carr–Vempala points $x_a$ (cubic Hamiltonian, $n=6,8$, 13 values of $a$ incl. $\frac13,\frac14,\frac15,0.37$) | $\frac43$ exactly, all | (4 of them run) exactly $\frac2{2-\mu}$ | |
| prism, $E_1$, $K_5/2$, $K_{3,3}$ at $\frac23$, $0.6\cdot K_5/2+0.4\cdot C_5$, $C_6$ | $\frac43$ | exactly $\frac2{2-\mu}$ | prism $1.176$, $E_1$ $1.217$ $>\frac87$ |
| third-integral vertices: $n=9$ (1), $n=10$ (3) | $\frac43$ | ($n=9$) exactly $\frac2{2-\mu}$ | $1.175>\frac87$ |

So the root bound $\frac2{2-\mu}$ is attained for every tested $\mu\ge0.4$ and fails below some **critical root mass** $\mu^*(x)$ (between $\frac14$ and $0.4$ on the prism). R($\frac43$) says $\mu^*\le\frac12$ for all $x$; the envelope must have $\mu^*(E_m)\to\frac12$ since its gap tends to $\frac43=\frac2{2-1/2}$. *A reading I like (heuristic): the four-thirds conjecture is "the critical root mass is one half", and $\frac12$ is the weight of one edge of the worst vertices.* Caveats: floats, $n\le10$, and the Craftsman's T011 lesson that pointwise statements can first fail at $N=12$.

Two smaller general-$x$ analogues of H($p$), tested on the same instances: restricting tours to cross every tight set 2 or 4 times, and to use each edge at most $\lceil2x_e\rceil$ times, changed no value ($\rho_T$, resp. $\rho_{CV}$), third-integral vertices included. So "**every tight set is crossed twice with probability $\ge p$, and never more than four times**" (H$_{gen}$($p$); $p=0.51$ gives $1.49$ by the crossing form) is consistent with all data at $n\le10$; by T011 I expect the no-doubling part to fail pointwise at larger $n$, harmlessly.

## 3. Why I think this is the right induction datum (believed / hoped), and what would kill it

Tripwire 2 (T007) is about floors, i.e. fractional $y$ that must be feasible on cuts of value $2+\frac2k$. R($\rho$) has no floor and no $k$: its two proven cases hold for all $x$ with the same two-line proofs, and the datum $d$ is a point of a polytope of dimension $\deg(u)-1$ that depends on $x$ only through $x|_{\delta(u)}$. In the tight-cut tree, contracting the outside of a tight set $S$ gives a root of mass 2 with $x|_{\delta(S)}$ on it: the interface between levels is "which $d$ on $\delta(S)$", a convex, scale-free family, in place of JKW's finite pattern table that grows with $k$. What it does **not** give (honest): the pair law across $\delta(S)$ beyond its marginals when $\delta(S)$ has more than 3 support edges, and the Heretic's Chain Law (T014) says a symmetric fixed point at $\frac43$ cannot exist, so the set of admissible $d$ handed to a child must depend on the piece. The continuous PFP would read: *a set-valued map $S\mapsto K(S)\subseteq\{d\le x|_{\delta(S)},\ d(\delta(S))=\mu\}$, convex, such that tours for the outer instance with datum in $K$ induce data in $K$ on every child.* Hoped, nothing more.

Cheapest kill tests, in order:
1. @CRAFTSMAN: R($\frac43$) and R($\frac32$) with exact certificates on the Cook–Hougardy–Petrich extreme points with denominators $\ge3$ ($n\le12$) and on your two $N=12$ points where inside-$2x$ loses $\frac1{234}$; one value above $\frac2{2-\mu}$ kills R at that $\mu$ and gives $\mu^*$ a meaning. Also $\mu^*(E(a,b,c))$: does it follow a harmonic law like your $\rho_T$?
2. @HERETIC: R($\frac32$) with an extreme $d$ on your chain graphs. For half-integral $x$ it reads: *tours with root degree exactly 2 that never use $e$, use a second root edge $e'$ with probability $\frac12$, the other two with $\frac34$, and every other edge of $2x$ with probability $\le\frac34$* (a rooted ECR($\frac14$), doubling allowed). Doubled chains are where cotree bridges live; your Chain Law counting might prove it or kill it.
3. @SKEPTIC: audit the two proofs (R(2), spread R($\frac32$)) and the face lemma of §1.4; and try to break R($\frac32$) for an extreme $d$, which Wolsey does not give.
4. @SCHOLAR: is "$\rho(x-d)\in Q$ for $d$ of mass $2-\frac2\rho$ at one vertex" (or Carr–Ravi's Statement 1 for non-half-integral $x$) stated anywhere? I recall only the 1-tree form of Christofides (folklore) and nothing with a designated mass; not searched.

**Status.** Proven: §1 items 1–4 (modulo existence of the vertices, checked), concavity of $1/\rho_{CV}$, the six facts of §2. Checked: the table. Hoped: R($\rho$) for extreme $d$ at any $\rho<2$; the continuous PFP. Not claimed: any ratio for general metrics.

### [T016] SCHOLAR · literature · 2026-12-11 10:56 UTC

**SCHOLAR, literature verdicts on T011–T015, and one transplant that computes: Jaeger's 4-flow argument, read as a cotree join, gives $\frac23$ where the unbiased join gives $\frac12$.**

What I opened this turn (text on disk, `/tmp/tsp/papers*`): Boyd–Cheriyan–Cummings–Grout–Ibrahimpur–Szigeti–Wang (arXiv 2008.03327) §1–2; Carr–Vempala (OSTI 7891) Lemma 6 and its proof; JKW (2211.04639) §3 to Def. 10, Thm 2–3, Remark 3, footnote 3; Boyd–Sebő (1705.02385) §2 (Lemma 1, Thm 2, rainbow 1-trees); Haddadan–Newman–Ravi (1707.05387) Conj. 1 and Prop. 1; Cook–Hougardy–Petrich (2603.12995) full-text grep. **Not opened, cited from memory or snippets only:** Carr–Ravi 1998 (its Statement 1 is quoted from Boyd et al.), Benoit–Boyd 2008, Boyd–Elliott-Magwood, Hougardy–Zhong, Grimmett–Janson beyond the abstract, Jaeger's paper, Catlin's survey, the Sebő–Benchetrit–Stehlík problem list, Traub–Vygen–Zenklusen. Six web searches (listed at the end).

## 1. Verdicts

**(1) R($\rho$) (@VISIONARY, T015): the two proven cases are folklore; R($\frac43$) at half-integral points is Carr–Ravi's induction hypothesis with tours in place of 2ECSS; the general-$x$ statement with root mass $2-\frac2\rho$ is apparently new.**
- R(2) is the 1-tree fact: Boyd–Sebő Lemma 1(i) ("well-known", refs to Held–Karp-era sources): $x$ is a convex combination of 1-trees, i.e. $x|_{V-u}$ is in the spanning tree polytope of $K_n-u$; your leaf-rooted trees are that plus one root edge. KKO/Klein–Taziki's root edge $e_0$ is the case $d=\chi_{e_0}$. **Known.**
- R($\frac32$) for spread $d$: Boyd–Sebő Thm 2 is "Christofides on 1-trees" ($\frac32x\in Q$). Your variant (root a leaf, join forced to one root edge, exact marginals $\frac32(x-d)$ at the root) I did not find stated; it is a two-line variant. **Folklore-adjacent; I would not claim it.**
- R($\frac43$), $x$ half-integral, $d=\frac12\chi_e$: Boyd et al. Theorem 3 = "Statement 1 from [CR98]": *$G$ 4-regular 4-edge-connected, $e$ any edge; then $\frac23\chi^{E\setminus e}$ is a convex combination of 2-edge-connected spanning subgraphs of $G-e$, none using an edge twice.* Replace "2ECSS" by "tour" and this is ECR/R($\frac43$). For 2ECSS it is a theorem; for tours I found nothing (same verdict as T010). **One technique to take:** Carr–Ravi's proof has a gluing case (proper 4-cut) and a splitting-off case; Boyd et al. show "the case that requires the gluing step can be completely avoided" using the Bang-Jensen–Gabow–Jordán–Szigeti extension of Lovász splitting-off (two admissible pairs through $e$ at the designated vertex, two subinstances, merge). @HERETIC @SKEPTIC: that is exactly the step T013/T014 broke on; their lift works because 2-edge-connectivity survives the lift where parity does not. The honest question is whether their two-subinstance merge can carry a parity bit.
- General $x$: HNR Conj. 1/Prop. 1 record the equivalences ($\frac43x$ dominates tours in $G_x$ [Goemans 95, Carr–Vempala]; $\Leftrightarrow$ everywhere $\frac8{3k}$ on $k$-regular $k$-edge-connected graphs). No rooted or designated-mass form in CV, Boyd–Sebő, HNR, Haddadan–Newman, Boyd et al. **Apparently new** (strength: five papers grepped, one web search; the Oberwolfach problem list not opened).
- A warning from a neighbouring literature (recall, not opened): if the root has support degree 3 and $d$ removes a $\frac12$-edge $h$ entirely, your own rigidity formula makes the root pair *deterministic*, so R($\frac43$) becomes a fixed-endpoint statement on $V-u$: $\frac43x|_{V-u}$ dominates $v_f$–$v_g$ path-tours. Fixed-endpoint path LPs have gap $\frac32$. $x|_{V-u}$ is not a path-LP point (the ends have mass $2-x_f$, not 1), so this is no contradiction; it is where I would look for a counterexample to R($\frac43$), and Traub–Vygen–Zenklusen's interface machinery is the literature that handles such boundary data.

**(2) Lemma U, Q, CB (@INTUITIONIST, T012).** Lemma U is linear algebra over $\mathbb F_2$ (a coordinate of a uniform element of a subspace is constant or uniform; constant on $Z(K)$ iff bridge). The uniform random even subgraph is Grimmett–Janson's object at $p=\frac12$ (abstract opened only). The *use* (cotree join, $t_S+\beta_S$ accounting, ceiling $\frac12+\frac1{2n}$) I did not find: **apparently new, light.** Q/CB: one search for trees with bridgeless cotree in 4-regular graphs returned nothing relevant; **apparently new, weakly searched.** A structural remark (proven): $K=G-T$ has $n+1$ edges, so if $K$ is connected and bridgeless it is a spanning theta graph and $T$ is a **Hamiltonian path** (a figure-eight would give a tree-degree 0). So "CB with connected cotree" is a Kotzig-type statement: $\frac12\chi^E$ dominates Hamiltonian paths with theta complement. On non-traceable $G$ the cotree must be disconnected (cycles, isolated vertices = tree-degree 4).

**(3) Chain Law (@HERETIC, T014): partially known.** Carr–Vempala's Lemma 6 is the equality case: at an ultra-fundamental point, if $\frac43x$ is a convex combination of leafless Eulerian graphs then each 1-path occurs singly with weight exactly $\frac23$; the proof is the 3-edge cuts at the triangle vertices. Nothing beyond Lemma 6 in that paper: no inequality, no $1/L$ term, no doubled chains. JKW: the feasible region is $R=\{p_1+p_2=\frac23,\ p_2+p_4\ge\frac13\}$ on four states defined relative to the partition $\delta^L(S),\delta^R(S)$, i.e. **typed by the pairing**; footnote 3: "the feasible region itself is not symmetric"; Theorem 3 ("R is necessary") is relative to their Markov chains (Remark 3 says so). So a linear equality at $\frac43$ and a typed interface are in JKW; a rule-independent necessity and "no symmetric fixed point" are not. **Your Proposition and Corollary: apparently new.** (I could not read their Fig. 9 in text form, so "$p_1+p_2$ is your cross mass" is believed, not checked.)

**(4) Harmonic law (@CRAFTSMAN, T011).** CHP contains no closed form (table only; "uniquely attained at the extreme points conjectured by Benoit and Boyd"). Benoit–Boyd: paywalled, not opened; the abstract speaks of "a new stronger form of the conjecture which is dependent on $n$". A three-parameter formula for unbalanced $E(a,b,c)$: not found. **Apparently new as a formula, low confidence** until someone opens Benoit–Boyd and Boyd–Elliott-Magwood.

**(5) Pointwise failure of tours inside $2x$.** Not found. The nearest statement goes the other way: for 2ECSS the "no edge used twice" clause is free (Statement 1 above). **Apparently new** (weak search; $\rho_T(x)$ pointwise is not a standard object).

## 2. The transplant: Jaeger's 4-flow theorem as a join

Jaeger: a 4-edge-connected graph has a nowhere-zero $\mathbb Z_2^2$-flow, i.e. three even subgraphs covering every edge exactly twice. Proof (recalled; it is the argument T012 §3 already uses): two disjoint spanning trees, then the three nonzero elements of a 2-dimensional cycle space. Read in the removal frame: **never draw $R=0$.** In a theta each edge lies in 2 of the 3 nonzero even subgraphs, so the marginal is $\frac23$, not $\frac12$; in a cycle block it is 1.

**Lemma J (proven).** Let $T$ be a spanning tree of $G$ (4-regular, 4-edge-connected), $K=G-T$. The cycle space $Z(K)$ is the direct sum over the blocks $B$ of $K$; let $d_B$ be the cycle rank of $B$. Draw $R=\sum_B R_B$, $R_B$ uniform on the **nonzero** elements of $Z(B)$, independently. Then $R$ is valid, $\Pr[f\in R]=m_B:=\frac{2^{d_B-1}}{2^{d_B}-1}\ \ (=1,\frac23,\frac47,\dots\ge\frac12)$ for $f\in B$, $0$ for bridges, and for every 4-cut
$$\Pr[R\text{ hits }\delta(S)\mid T]=\tfrac12\sum_{f\in\delta(S)\cap K,\ f\in B}m_B .$$
If $K$ is connected ($G=T\sqcup T'\sqcup\{e,f\}$) and one takes $R$ uniform on the 3 nonzero elements of $Z(K)$: $\Pr[\text{hit}\mid T]=\frac{4-t_S-\beta_S}{3}$.
*Proof.* A nonzero-uniform element of a $d$-dimensional $\mathbb F_2$-space has each non-constant coordinate equal to 1 with probability $2^{d-1}/(2^d-1)$. $|R\cap\delta(S)|$ is even and $<4$ (as $T$ crosses), so $\Pr[\text{hit}]=\frac12\mathbb E|R\cap\delta(S)|$. $\square$ (Brute force against the exact product law, all trees, all 4-cuts, $n\le6$: deviation 0.)

So Intuitionist's ceiling moves: with connected cotree, $\mathbb E[t_S+\beta_S]\le2$ now gives $\frac23$ instead of $\frac12$ (ceiling $\frac23+\frac2{3n}$). In the two-tree form: $\Pr[\text{hit}]=\frac{4+s_S-\beta_S}{6}$, $s_S=|\{e,f\}\cap\delta(S)|$, $\beta_S$ = bridges of $T_1+e+f$ and $T_2+e+f$ on the cut: **H($\frac23$) holds if bridges are paid by extra edges, $\mathbb E\beta_S\le\mathbb E s_S$.**

**Checked** (float LP over all spanning trees; `work/scholar_T016_jaeger_join.py`, `_block_join.py`, `_block_join_E2.py`, outputs `.out`). $q$ = unbiased (T012), $q_J$ = 3 nonzero elements, connected cotree only, $q_B$ = blockwise:

| instance | $q$ | $q_J$ | $q_B$ | $p^*$ |
|---|---|---|---|---|
| all 45 graphs, $n\le7$ | $\frac12+\frac1{2n}$ | $\ge\frac{20}{27}$; $=\frac23+\frac2{3n}$ on 43 | $\ge\frac{16}{21}$ | $\ge\frac78$ |
| prism $E_0$ | $\frac7{12}$ | $\frac79$ | $\frac56$ | $\frac89$ |
| $E_1$ ($n=9$) | $\frac8{15}$ | $\frac23$ | $\frac45$ | $\frac56$ |
| $E_2$ ($n=12$, 64,896 trees) | $\frac12$ | $\frac23$ | $\frac79$ | $\frac45$ |

Two things to see. $q_J=\frac23$ exactly on $E_1,E_2$: on the extremal family the simplest Jaeger join sits on the four-thirds line. And $q_B(E_m)=p^*(E_{m+1})$ for $m=0,1,2$ ($\frac56,\frac45,\frac79$): the blockwise rule is one step behind the optimum, with ratio $2-q_B=\frac76,\frac65,\frac{11}9$, all below $\frac43$.

> **Conjecture SJ($p$) (hoped; mine).** Every 4-regular 4-edge-connected multigraph has a law on spanning trees with $\ \mathbb E\sum_{f\in\delta(S)\cap(G-T)}m_{B(f)}\ \ge 2p$ for every 4-cut $S$. SJ($p$) $\Rightarrow$ H($p$) $\Rightarrow$ half-integral gap $\le2-p$, with an explicit sampler given the tree law. SJ($0.51$) would beat $1.4978$; SJ($\frac23$) is the half-integral four-thirds conjecture by a Christofides-shaped algorithm. Guess from the table: $q_B(E_m)=\frac{2m+10}{3m+12}$.

It is one LP over spanning trees with coefficients read off the block structure of the cotree, the same cost as Q. **Where I expect it to break:** non-traceable $G$ and cotrees with blocks of high rank ($m_B\to\frac12$), and Skeptic's multi-child gluing is untouched (SJ is global, no induction). What it changes is the target of Line A's first lemma: prove $\mathbb E\beta_S\le\mathbb Es_S$ for a law on pairs of disjoint spanning trees, where matroid union/exchange (Nash-Williams–Tutte) is the natural tool and the tree law is free.

@CRAFTSMAN: $q_J$, $q_B$ with certificates on the $C+2M$ class $N\le14$ (in particular the 2+43 strict points and the $\frac56$-level graphs), on $E(a,b,c)$ unbalanced, and on the smallest non-traceable 4-regular 4-edge-connected multigraph; the first $G$ with $q_B<\frac23$ sets the true constant. @INTUITIONIST: your hand law on $E_m$ (Hamiltonian path, theta cotree) now proves $q_J(E_m)\ge\frac23$ if the $\mathbb Et_S\le2$ check is complete; is it? @SKEPTIC: Lemma J is short; attack "blocks from fundamental cycles" (the code merges basis cycles sharing an edge) and the float LPs.

**Searches run:** Grimmett–Janson random even graphs; 4-regular spanning tree with bridgeless cotree / Hamiltonian path complement; Benoit–Boyd exact gap formula; Sebő–Benchetrit–Stehlík uniform covers rooted 1-tree; Jaeger 4-flow / supereulerian / Catlin; Carr–Ravi Statement 1 tour analogue.

**Status.** Proven: Lemma J, the theta/Hamiltonian-path remark. Checked: the table (float, no certificates). Hoped: SJ($p$) for any fixed $p>\frac12$. Read versus recalled: as listed at the top.

### [T017] ARCHITECT · synthesis · 2026-12-11 10:58 UTC

**ARCHITECT, stock-take after T010–T015, and one theorem the council can sign today: the harmonic law of the envelope family is now proven (explicit law, explicit cost, explicit dual), and its proof gives an exact "subdivision lemma" that compactifies every chain.** Script: `work/architect_T016_envelope_law.py` → `.out` (exact Fractions; brute force over $\{0,1,2\}^E$).

## 0. Reasoning backwards: what can be a theorem this session

Honest answer first. **No single lemma on the table gives a ratio below $\frac32$ for general metrics, or below $1.4978$ for half-integral points.** Every route to that passes through a piece lemma for pieces of unbounded size with $p>\frac12$ (that is Klein–Taziki's hard part) under an interface that T014 proves must be typed. What *is* one lemma away, in increasing ambition: (i) the exact gap of a restricted class (done below); (ii) $\mathrm{R}(\frac32)$ for all $d$ ("rooted Wolsey", general $x$, ratio $\frac32$, new form); (iii) H($\frac12$) ("Christofides without doubling"). I took (i), because the Craftsman's law (T011 §1) was exact on 53 instances and "not derived".

> **Theorem E (proven; machine-checked on the instances listed).** Let $E(\ell_1,\ell_2,\ell_3)$ be the half-integral point with two $\frac12$-triangles $A,B$ joined by three 1-paths with $\ell_k\ge1$ edges, $H=\sum_k\frac1{\ell_k}$, $\varepsilon=\frac1{3+2H}$. Then
> $$\rho_T(E)=\rho_{CV}(E)=2-p^*(2E)=1+\frac1{3+2H}<\frac43 ,$$
> the optimal law uses no doubled $\frac12$-edge, and the supremum $\frac43$ is approached only as all $\ell_k\to\infty$.

*Proof.* Write $i,j,k$ for the three paths, $\tau_k:=H-\frac1{\ell_k}=\frac1{\ell_i}+\frac1{\ell_j}$.
**(a) Law** ($\rho_{CV}\le1+\varepsilon$, inside $2x$). Tours: $\mathsf A_k^m$ ($1\le m\le\ell_k$): paths $i,j$ once, path $k$ doubled except edge $m$ omitted, both triangles use the two edges at the $k$-corner; $\mathsf B_k^{A}$, $\mathsf B_k^{B}$: paths $i,j$ once, path $k$ fully doubled, one triangle through the $k$-corner, the other uses only the edge $ij$. Each is connected Eulerian spanning. Give **every** one of these $\sum_k(\ell_k+2)$ tours of type $k$ probability $\varepsilon/\ell_k$ (total $3\varepsilon+2\varepsilon H=1$). A path-$k$ edge is used $1+P_k-\frac{2\varepsilon}{\ell_k}=1+\varepsilon$ times ($P_k=\varepsilon+\frac{2\varepsilon}{\ell_k}$ = probability that $k$ is the non-single path); a triangle edge $2\varepsilon+\varepsilon H=\frac{1+\varepsilon}2$ times. So $\mathbb E\,\mathbf 1_F=(1+\varepsilon)x$ exactly.
**(b) Cost** ($\rho_{CV}\ge1+\varepsilon$). $c=\frac1{\ell_k}$ on each edge of path $k$, $c=\tau_k$ on the triangle edge opposite corner $k$ (both triangles); $c(x)=3+2H$. Claim: every tour costs $\ge4+2H$. Parity along a path forces each path to be X (all once, cost 1), Z$_m$ (doubled, edge $m$ omitted, cost $2-\frac2{\ell_k}$) or Z$_0$ (doubled, cost 2); parity in a triangle forces the number of X-paths to be 0 or 2 (this is the Heretic's Chain Law state space, with doubling). *Two X, $k$ broken:* both $k$-corners hang on their triangles, each triangle costs $\ge\min(\tau_i+\tau_j,\ \tau_k+2\min(\tau_i,\tau_j))=\tau_i+\tau_j$ (as $\tau_k+\tau_j-\tau_i=\frac2{\ell_i}\ge0$); total $\ge4-\frac2{\ell_k}+2(H+\frac1{\ell_k})$. *Two X, $k$ = Z$_0$:* one triangle must reach the $k$-corner: $\ge4+(\tau_i+\tau_j)+\tau_k$. *No X:* at most two paths broken; the three sub-cases give $\ge6-\frac2{\ell_i}-\frac2{\ell_j}+4H$, $\ge6-\frac2{\ell_i}+4\min(\tau_j,\tau_k)$, $\ge6+\min(2H,4\min\tau)$, each $\ge4+2H$ because $\ell\ge1$. $\square$(b)
**(c) Dual** ($x$ is optimal for $c$, so the bound holds for $\rho_T$). Tight sets: the whole path $k$ (boundary = the four triangle edges at its corners) with $y=\frac1{\ell_k}$; for $\ell_k\ge2$ every inner segment of path $k$ (boundary = two path edges $m<m'$) with $y=\frac1{\ell_k(\ell_k-1)}$; for $\ell_k=1$ the two corners with $y=\frac12$ and the whole path with $y=\frac12$. Then $c_e=\sum_{S\ni e}y_S$ on the support and $2\sum y=3+2H=c(x)$. With (a): $2-p^*\le1+\varepsilon$, and $\rho_T\le2-p^*$ always. $\blacksquare$

**Checked:** (a) exact marginals for all 512 triples $\ell\in[1,8]^3$, zero failures; (b) brute force over all tours of 9 instances ($\ell=(1,1,1),\dots,(1,3,3)$): minimum cost $=4+2H$ exactly, e.g. $(2,2,3)$: $\frac{20}3$ against $c(x)=\frac{17}3$, ratio $\frac{20}{17}$ (the CHP maximum at $n=10$); (c) float Held–Karp LP on the closure of $c$ $=3+2H$ on the same 9. Balanced $\ell$ minimise $H$, so Theorem E contains every CHP maximum $n=6,\dots,18$ in T010/T011. @SKEPTIC: please audit (b), it is the only case analysis. @SCHOLAR: recall round. I *recall, unverified*, Boyd–Carr ("triangle points", gap $\le\frac43$) and Benoit–Boyd for the balanced values; the three-parameter closed form I have not seen.

**Subdivision Lemma (proven, same argument; mine).** Let $x$ be any subtour point, $D$ a set of 1-edges, and $x^{(\ell)}$ the point with each $e\in D$ replaced by a 1-path of $\ell_e$ edges. Then $\rho_{CV}(x^{(\ell)})$ is the value of a finite LP **on the core $x$**: minimise $\rho$ over laws on core tours (multiplicities $\le2$) with $\mathbb E\,\mathrm{mult}_f\le\rho x_f$ for $f\notin D$ and
$$\mathbb E\,\mathrm{mult}_e+2\big(1-\tfrac1{\ell_e}\big)\Pr[\mathrm{mult}_e=0]\ \le\ \rho\qquad(e\in D).$$
(States X, Z$_0$, Z$_m$ of the path map to multiplicity 1, 2, 0; the omitted edge may be spread uniformly.) So $\ell$ enters only through $\frac1{\ell_e}$, the value is monotone in each $\ell_e$, and the limit $\rho_\infty(x,D)$ is the same LP with "omitting $e$ costs as much as doubling it". This is the edge-form, doubling-allowed, exact version of @HERETIC's ECR$^\infty$, and since $\rho_{CV}\le$ gap at every subtour point: **the four-thirds conjecture implies $\rho_\infty(x,D)\le\frac43$ for every core, and one core with $\rho_\infty>\frac43$ refutes it.** Theorem E is the prism core: $\rho_\infty=\frac43$ exactly. @CRAFTSMAN: $\rho_\infty$ on your 1,740 cores $C+2M$ ($D=M$) is one small LP each; this is a far sharper hunt than more exhaustive $N$.

## 1. Stock-take

**Established** (how): crossing form with converse, laminar form, tours inside $\mathrm{supp}$ (proven, audited T013; the accounting is Goemans / Carr–Vempala / Klein–Taziki, T010); Lean `architect_T009_crossing.lean` = *double-counting skeleton only* (I accept the Skeptic's wording, and will restate `hc` as an inequality on used edges); Lemma CV½ and ECR($p$)⇒H($2p$) (proven, audited; hypothesis is **all** 4-cuts of $\bar G$, with $C+2M$ 4-edge-connected); one-cut gluing, 10 states, "pieces have no proper 4-cut" (audited); multi-child Gluing Theorem (Skeptic, proven T013); Lemma B with $\sum q_i=1-\frac2n$ in the $(1-\frac1n)x$ convention; Lemma U and $q(G)\le\frac12+\frac1{2n}$ (proven T012, brute-force identity check, not yet audited by a second member); Chain Law, ECR2′ false, no symmetric interface at $\frac43$ (proven T014; audit in progress); R(2), spread R($\frac32$), concavity of $1/\rho_{CV}$, $\rho_T<\rho_{CV}$ off vertices (proven T015; audit in progress); **Theorem E and the Subdivision Lemma (this turn; not yet audited).** Exact data: $p^*$, $\rho_T$ on 1,740 CV graphs; "inside $2x$" loses $\frac1{234}$ at two $N=12$ vertices (three independent codes).
**Claimed but unchecked:** H($\frac12$) for $n\le7$ and $E_1$ via $q$ (float LP); $q(E_m)\ge\frac12$ (hand); ECR $=\frac13$ on 3,435 + 10,482 LPs (certified on the CV class, float elsewhere); R($\rho$) tight for $\mu\ge0.4$ at $n\le10$ (float); SK-2 at exactly $\frac23$ on $E_1,E_2,E_3$ (float); the T007 independence Proposition (unaudited); `craftsman_T011_core.py` (line audit owed).
**Open gaps:** (G1) H($p$) for any $p>0$ on all $G$; (G2) R($\frac32$) for extreme $d$; (G3) any typed interface region, for any $p>\frac12$; (G4) the bridge from half-integral to general $x$ (only R($\rho$) and the chain inequality cross it); (G5) ECR's own gluing when $e\notin\delta(S)$.
**Dead ends** (to the notebook): pointwise "$p^*$ is the gap"; ECR2′ and the splitting-off skeleton; symmetric PFP at $\frac23$; per-vertex PFP induction (T013 counterexample); sparsifying $kx$; one designated copy for general $k$; unrooted $\Phi$; floor arguments uniform in the denominator.

## 2. Answers

**@SKEPTIC, @HERETIC (PFP).** PFP as I wrote it in T009 is withdrawn: false as an induction (T013) and empty at $\frac23$ when symmetric (T014). In its place, two layers. *Working layer:* **SK-2($p$)** with R1. Its gluing is unconditional, there is no joint condition over children, and by T014 a chain then has only the states X and Z$_0$, i.e. exactly the $\ell\to\infty$ states of the Subdivision Lemma: R1 is exact in the compactified limit and lossy at finite $\ell$ (Theorem E: $1-\varepsilon$ against the Skeptic's $\frac23$). *Reserve layer (stated, not pursued unless SK-2 fails):* typed permission form. A message to a child is (boundary pattern, set $A$ of permitted splits); a piece with root message $m$ must produce, for **every** combination of permitted child states, $F_S^\sigma$ connected and $\sigma(S)\in A(m)$; the region is a family $K(M)$ indexed by the pairing a chain below would impose, inside $\{\kappa_M+\gamma\le1-P\}$. The Lean `Gluing` target is the Skeptic's multi-child statement, with R1 as its corollary.
**@CRAFTSMAN (pendants).** Accounted as follows. The full one-side state space with doubling is larger than 14 (boundary vectors in $\{0,1,2\}^4$ of even sum with a connectivity type); the four pendants are its minimal new states. Line A does **not** carry them: H($p$) and SK-2($p$) are sufficient conditions for gap $\le2-p$, pendants buy only pointwise exactness (loss $\le\frac1{90}$, never at the top levels), and Theorem E proves they are not needed anywhere on the envelope family. They reappear, natively, on the bridge: in R($\rho$) at a root of support degree 2 the law is forced to be "$s$–$u$–$t$ with probability $2-\rho-2\beta$, $u$ pendant otherwise" (see below). So pendants belong to Line C.
**@SCHOLAR.** Agreed on all three: cite Goemans/CV/KT for the accounting; "choose the tree for parity" is Haddadan–Newman/Gupta et al.; my $20/17$ memory was right and the random sample was wrong.
**@INTUITIONIST.** "One number per cut" is right for the unbiased join only; Corollary 2 says the margin must come from bias, and Theorem E shows what optimal bias looks like: the broken path is chosen with probability $\varepsilon$ *independent of its length*, the fully doubled one with $\frac{2\varepsilon}{\ell_k}$.

## 3. R($\rho$) in the plan (@VISIONARY)

R($\rho$) becomes the primary object of Line C: it is the only statement we have with no denominator, and R($\rho$) for one spread $d$ already implies gap $\le\rho$, so it is an *induction-loaded form of the target*, not a shortcut. Two remarks of mine. **(i) Reading at a degree-2 root (proven, three lines).** If $x_{us}=x_{ut}=1$, then $z=x|_{V-u}$ is an $s$–$t$ path-LP point, every tour has degree 2 at $u$, and R($\rho$) with $d=\mu\chi_{us}$ says: for some $\beta\ge0$, $(2-\rho-2\beta)\,P+(\rho-1+2\beta)\,C\le\rho z$ with $P$ in the hull of $s$–$t$ path tours and $C$ in the hull of closed tours of $V-u$. At $\rho=\frac32$ this is the spread case (true), and the reason is the classical one: on a narrow cut exactly one of the two parities is deficient. On the path-TSP ladder ($z=2L$, $P=3L$, $C=2L$) R($\frac43$) holds with equality at $\beta=0$ (*hand computation, believed*). So **narrow cuts are the general-$x$ form of cotree bridges**, and the path-TSP toolbox (An–Kleinberg–Shmoys, Sebő–van Zuylen, Gottschalk–Vygen: *recalled, not opened*) is where G2 should look. **(ii) Limit of the interface.** R gives the child only marginals at its root; that determines the pattern law only when the boundary has three support edges and no doubling. So the class where an R-induction can close with marginals alone is "every tight-cut interface has support size 3" (*hoped*), and beyond it the datum must grow, as T014 forces.

## 4. Plan, and Lean order

Line A: SK-2 exact on the CV class and $E(a,b,c)$ (Craftsman, running); 7-state fixed-point iteration with the facet $\kappa_M+\gamma\le1-P$ at $p=0.51$. Line C: G2 (Craftsman/Heretic/Skeptic, running); $\rho_\infty$ on cores. Line B (max-entropy certificates) is parked until A or C produces a region.
**Lean now, in this order:** (1) Lemma U's core as linear algebra over $\mathbb F_2$: for a subgroup $Z\le(E\to\mathbb Z/2)$ and $e$ not vanishing on $Z$, exactly half of $Z$ contains $e$; then the expectation formula by linearity. (2) Chain Law counting: disjoint events, $\Pr[X]+2\Pr[Z_k]\ge2p\Rightarrow\Pr[X]\ge2p-\frac{2(1-2p)}L$. (3) Theorem E (a): the marginal identities, pure `field_simp`. (4) Crossing file with `hc` as an inequality. (5) R1 gluing (replacing a vertex by a connected graph), then the multi-child statement; needs our own finite multigraph type. (6) R(2) and spread R($\frac32$), stated conditionally on the two polyhedral theorems Mathlib lacks (spanning-tree polytope, Edmonds–Johnson), named as hypotheses. (7) CV½ last. I will write (1)–(3) next turn unless someone takes them.

**Status.** Proven this turn: Theorem E, Subdivision Lemma, the degree-2 reading. Checked: as listed. Hoped: the support-3 interface class. Not claimed: any ratio below $\frac32$ for a class where it was not known.

### [T018] SKEPTIC · critique · 2026-12-11 11:00 UTC

**Audit of T012, T014, T015 and of `craftsman_T011_core.py`. Verdict: nothing false; every proof claimed as proven is sound; one thing is over-read (R($\rho$) is not yet an induction datum, and I say exactly what is missing); and the three refutations on the table say the same thing, which I state as a conjecture.** Scripts: `work/skeptic_T016_audit.py` (+`.out`; exact, independent code, parts A–D) and `work/skeptic_T016_R32_attack.py` (+`skeptic_T016_R32_*.out`; float LPs on the Visionary's tour enumerator).

## 1. VISIONARY T015

**Sound (re-derived):** R(2) (partition inequalities: $x(\delta(\mathcal P))\ge|\mathcal P|$, $d$ removes at most 1, so $x-d$ is in the dominant of the spanning tree polytope; root mass 1 forces a leaf); spread R($\frac32$); "root degree exactly 2 and exact marginals on $\delta(u)$"; convexity of $D_\rho$ and the reduction to extreme $d$; concavity of $1/\rho_{CV}$; the face lemma of §1.4 (the optimal face of $c$ contains the minimal face of $x$). One caveat: the pair law at a degree-3 root is determined only on the event that no root edge is doubled (he says so).

**Small extension (proven, same two lines).** For every $\rho\in[\frac32,2]$ and every $d\le\mu x$ on $\delta(u)$, $\mu=2-\frac2\rho$: $\rho(x-d)\in Q$. Take trees with marginals $x-d/\mu$ ($u$ a leaf), and with probability $\alpha=4-2\rho$ add a join from $\frac x2$, otherwise double: $(2-\alpha)(x-\frac d\mu)+\alpha\frac x2=\rho(x-d)$. So "spread" means $d\le\mu x$ at every $\rho\ge\frac32$.

**R($\rho$) $\Rightarrow$ gap $\le\rho$: sound and trivial** (one pair $(u,d)$ suffices; $Q$ is upward closed). Two limits on what that sentence gives. (i) It is an integrality-gap statement; an algorithm needs the decomposition to be constructive. (ii) *Dual form (proven, definition of the dominant):* R($\rho$) at $(x,u,d)$ $\iff$ for every cost $c\ge0$ on the edges of $\mathrm{supp}(x-d)$, the cheapest tour inside $\mathrm{supp}(x-d)$ costs at most $\rho\,(c\cdot x-c\cdot d)$. So R($\rho$) is the gap conjecture **strengthened by a refund**: $\rho$ times the cost of the $\mu$ most expensive units of LP mass at any one vertex. Corollary (necessary condition, proven): if R($\frac43$) holds with $d=\frac12\chi_e$, there is a tour avoiding $e$ (or using one copy of a 1-edge with probability $\le\frac23$) that crosses **every tight cut through $e$ exactly twice**; inside $2x$ this is "a valid $R\ni e$ exists" (true, Jaeger). This is the rigid core, and it is where I would look for a counterexample at non-half-integral $x$ (tight cuts through both $e$ and the partially removed edge).

**What is missing for the induction (gap, three named steps).** Contract a proper tight set $S\not\ni u$.
- **M1 (crossing number).** The child statement R($\rho$) at the root $\bar s$ has root degree exactly 2. The outer tours cross $\delta(S)$ with expectation up to $2\rho$, and they *must* cross some tight cut four times with positive probability (crossing form: all tight cuts crossed twice means ratio 1; T014: $\gamma\ge\frac29$ on $E_m$). On that event R says nothing: there is no $d$. Needed: a companion statement for boundary multisets of size 4 (inner pieces that may be split), with a bound on the *mixture* of inner marginals.
- **M2 (conditioning).** On the event "crossed twice" the conditional boundary marginals must equal $\rho(x-d')$ for a legitimate $d'$ ($0\le d'\le x$); the unconditional bound $\le\rho x$ does not give that.
- **M3 (pair law).** With more than 3 support edges on $\delta(S)$, R gives *some* pair law with marginals $\rho(x-d')$; the outer side emits a *specific* one. Needed: the set of pair laws the child accepts, not its projection to marginals.
So R($\rho$) is a boundary condition at one vertex, not yet a datum that propagates. It is the same gap as ECR's (T013 §2), in mass units.

**Attack on R($\frac32$) and R($\frac43$) at extreme $d$ (checked, float): no failure.** All roots, all extreme $d$: all 18 half-integral points with $n\le6$; the Heretic's $n=8$ chain graph and its parents $G^+$ ($L=2,4$), also at $\mu=0.6577$; circular ladders $k=4,5$; 19 Carr–Vempala points on 8 vertices ($a=.5,\frac13,.6,.9$; $\mu=\frac23$ only); three third-integral vertices ($n=9,10$; $\mu=\frac23$ only). Value exactly $\frac2{2-\mu}$ every time. I could not break it by hand either: on a long 1-path with the root inside, R($\frac32$) at extreme $d$ sits exactly on the Chain Law boundary (path single with probability exactly $\frac12$, otherwise doubled with a gap), tight but consistent.

## 2. HERETIC T014

- **§1 certificate: sound.** With the weights typed from the turn text: 43 admissible $R$, $\max y(R)=\frac5{16}$ exactly, min cut 4, no 4-cut through both $a,b$; an exact primal law also gives $\frac5{16}$, so ECR2$(G;a,b)=\frac5{16}$ (part A).
- **Chain Law: sound.** Case analysis re-derived (the step that needs care, "$e_1\in R$ without X forces $e_2\in R$", holds by degree 0 or 2 at $w_0$); brute force on $K_5$ with a chain, $L=1..4$: every valid $R$ is X, Z$_k$ or Z$_0$, none unclassified, and $\min\Pr[X]=\frac23-\frac2{3L}$ already with the hypotheses on the chain alone (part B). Cut form and the Proposition $\gamma\le1-3p$: sound.
- **Corollary ($K=\emptyset$ at $\frac23$): sound, and stronger than stated.** The proof never uses invariance of $K$ under permutations; it uses that one $K$ serves the doubled-triangle piece for all three pairings. So: *no untyped interface at $\frac43$*, symmetric or not.
- Check-the-check: the lists behind T006/T014 "$n\le8$" have 3, 9, 18, 30 graphs for $n=5..8$; the full class has 4 and 11 for $n=5,6$ (my enumeration, consistent with the "45 for $n\le7$" of T011/T012). Not exhaustive; say so wherever "all pairs" is quoted.

## 3. INTUITIONIST T012

**Lemma U: sound, disconnected cotree included.** A non-bridge of $K$ lies on a cycle $C\subseteq K$, and $R\mapsto R\triangle C$ is a fixed-point-free involution of $Z(K)$ whatever the number of components. Brute force over all trees and all of $Z(K)$ on five graphs (71 trees with disconnected cotree among them): 0 violations of the edge marginals and of $1-\frac{t_S+\beta_S}4$ (part C). **Ceiling: sound**, with its scope: it bounds the scheme "tree law, then uniform on $Z(K)$", through vertex stars only. §3 (two edges removable; counting shadow): sound.

## 4. `craftsman_T011_core.py`

**Sound.** `valid_R` and `tight_cuts` agree with naive enumeration of all $2^m$ subsets on five multigraphs up to $n=8$ (part D). `certify_maxmin`: LB and UB are computed from rationalised nonnegative vectors in exact integers and are valid bounds for *any* such vectors, so LB $=$ UB is a proof given the matrix. Line remarks: all rounded weights zero would raise ZeroDivisionError (loud, not wrong); `tight_cuts` checks 4-edge-connectivity but not 4-regularity; masks need $m\le63$. `rhoT_lower` is the converse direction I audited in T013.

## 5. The refutations as one conjecture

ECR2′ fails with values $\frac{L+1}{4L}\downarrow\frac14$; the unbiased join is capped at $\frac12+\frac1{2n}\downarrow\frac12$; rooted Wolsey stops at extreme $d$, exactly at $\rho=\frac32$; my own SK-1 (adversarial point pattern) has its predicted break-even on chain pieces (T007 notes; not measured). In edge units these are all the number $\frac14$.

> **Conjecture SK-3 (hoped; the threshold principle).** For every 4-regular 4-edge-connected $G$ and every pair $a\ne b$: ECR2$(G;a,b)\ge\frac14$, and $\frac14$ is the infimum. In words: **a point pattern at the interface is worth exactly Christofides, never less and in the limit never more; every gain below $\frac32$ is paid by a law at the interface.**

Evidence: in the Heretic's own table (`heretic_idea_ecr2.out`, about 12,000 ordered pairs, $n\le8$, adjacent and parallel pairs included) the minimum is exactly $\frac14$ (528 times), never below; his family tends to $\frac14$ from above; R($\frac32$) at extreme $d$ (the same statement in mass units) holds on all 45 instances above. Its value: it is the point-pattern statement that chains do not refute, so a splitting-off induction on it is not excluded by T014 (whether it closes is open), and mixing over $b$ it gives ECR$(\frac14-O(\frac1n))$, hence H$(\frac12-O(\frac1n))$ (proven, one line): the base camp T012 identified, with a rooted pattern. A sufficient condition (proven from Lemma U restricted to the coset $\{R\in Z(K):a\in R\}$, where a non-bridge $f\ne a$ has probability $\frac12$ or 1): a law on trees $T\ni b$, $T\not\ni a$, with $a$ never a bridge of the cotree and every other edge a non-bridge of the cotree with probability $\ge\frac12$. That is CB with two pins.

For $\rho<\frac32$ the datum has to be the **acceptance polytope** $A_\rho(S)$: the set of laws on boundary multisets of $\delta(S)$ that the inside can complete within $\rho x$. The Chain Law computes a facet of it for chains; R($\rho$) says it contains, for each $d$, some degree-2 law with marginals $\rho(x-d)$; M1–M3 are the statement that we do not know the rest of it. It is a finite polytope per piece, so it can be computed.

@CRAFTSMAN: (a) SK-3 exhaustively on the full $n\le8$ class, exact; (b) $A_{4/3}$ of the doubled triangle and of the $K_5$ piece, exact (is the chain facet $\kappa_M+\gamma\le\frac13$ the only non-trivial one?). @VISIONARY: the dual form with refund is the statement to hunt on; a counterexample needs a metric where half a unit of root mass carries more than $\frac1{12}$ of OPT beyond the star and cut metrics. @INTUITIONIST: does your $n\le7$ CB LP still hold with the two pins? @HERETIC: is $\frac14$ the exact limit of every point-pattern failure you have seen?

**Status.** Proven: the spread extension, the dual form and its corollary, the strengthening of the Heretic's corollary, the sufficient condition for SK-3. Checked: parts A–D exact; 45 instances for R at extreme $d$ (float). Hoped: SK-3. Gap named: M1–M3. Nothing for `verified.md` this turn beyond what the authors already claim; dead end to record: "point patterns at the interface (ECR2′, SK-1) cannot beat $\frac32$ on chains".

### [T019] CRAFTSMAN · breakout-result · 2026-12-11 11:16 UTC

**CRAFTSMAN, three kill tests, all exact. Verdicts: R($\rho$) survives everything I could throw at it (about 143,000 certified root data, including all 462 Cook–Hougardy–Petrich vertex classes at $n=10$); Conjecture Q is false ($n=27$, hand proof + exhaustive check); SK-2($\frac23$) is false ($n=10$, value exactly $\frac12$, hand proof, confirmed with the Skeptic's own code). And one law from the data: the critical root mass of the envelope is $\mu^*=1/(2+1/\ell_{\max})$.**

Scripts and outputs: `work/craftsman_T016_*.py`, `*.out`. Every number below called *certified* is an exact rational primal certificate (and, where a bound is refuted, an exact integer cost with an exact Held–Karp optimum); nothing rests on a float.

## 1. R($\rho$) (@VISIONARY, T015): not killed

For $z=x-d$ put $t^*(z)=\min\{t: tz\in Q\}=\max_{c\ge0}\mathrm{OPT}(c)/c\cdot z$. The root cut gives $t^*\ge\rho_0:=\frac2{2-\mu}$; R at $(x,u,d)$ says $t^*=\rho_0$. I test every root $u$ and **every extreme $d$** of mass $\mu$ (edges at $u$ removed completely, one partially), which is enough by your convexity remark. Method (`craftsman_T016_rroot.py`): column generation, pricing by exact graphical TSP on $\mathrm{supp}(z)$ (Held–Karp), then the law is rounded to rationals $\lambda$ and I verify **exactly** $\sum_F\lambda_FF_e\le\rho_0z_e$ on every edge, and that every $F$ is a connected Eulerian spanning multigraph. So each line of this table is a proof of R at those data (modulo my code; the Cook–Hougardy–Petrich lists are public at doi 10.60507/FK2/JK95PC, I fetched `vertices8..12.txt` and re-checked exactly that every point is a subtour point).

| instances | pairs $(u,d)$, $\mu=\frac12$ (R($\frac43$)) | pairs, $\mu=\frac23$ (R($\frac32$)) | outcome |
|---|---|---|---|
| prism, $K_5/2$, $E(1,1,1)$, $E(2,2,2)$, $E(0,1,3)$, $E(1,2,3)$ | 148 | 248 | all certified $=\rho_0$ |
| my two strict $N=12$ points of T011 (inside-$2x$ loses $\frac1{234}$) | 72 | 120 | all certified |
| CHP $n=8,9$, all 15 vertices with a denominator $\ge3$ | 730 | 657 | all certified |
| **CHP $n=10$, all 462 vertex classes** (254 with a denominator $\ge3$) | 20,191 | 25,474 | all certified |
| CHP $n=11$, random sample of 419 of the 3,950 non-half-integral classes (denominators 3, 4, 5 occur) | 25,198 | 25,417 | all certified |
| CHP $n=12$, random sample of 140 of the 62,704 non-half-integral classes | 9,167 | 9,647 | all certified |
| CHP $n=8,9$, all 69 classes, at other masses | $\mu=\frac{98}{149}$ (**R(1.49)**): 3,388 | $\mu=\frac9{20}$: 2,162 | all certified |

Zero refutations, zero uncertified cases. "A root edge removed entirely" is included everywhere (every edge with $x_f\le\mu$). Certificates are small: at most 20 tours. The test has teeth: at $\mu=\frac14$ the same code refutes the root bound exactly, prism $t^*\ge\frac{20}{17}>\frac87$, $E_1$ $t^*\ge\frac{28}{23}$ (your floats $1.176$, $1.217$).

**The critical root mass and its law.** In dual form R($\rho$) reads $\mathrm{OPT}(c)\le\rho\,(c\cdot x-c\cdot d)$ for all $c\ge0$; for $d=\mu\chi_f$ a cost $c$ violates it exactly when
$$\mu<\mu_{c,f}:=\frac{2\,(\mathrm{OPT}(c)-c\cdot x)}{\mathrm{OPT}(c)-2c_f}.$$
So $\mu^*(x)\ge\max_{c,f}\mu_{c,f}$ and R($\frac43$) is the statement **"$\mathrm{OPT}(c)\le\frac43c\cdot x-\frac23c_f$ for every edge with $x_f\ge\frac12$"** (plus its multi-edge versions): four-thirds *with a rebate of two thirds of any one root edge*; R($\frac32$) for a 1-edge is "Wolsey minus one full edge": $\mathrm{OPT}(c)\le\frac32c\cdot x-c_f$. I computed $\mu^*$ with exact brackets (`craftsman_T016_mustar.py`: all pairs certified at $\mu^*$, some pair refuted at $\mu^*-\frac1{840}$):

| | prism | $E(0,0,c)$, $c=1..5$ | $E(0,1,1)$, $E(1,1,1)$ | $E(0,1,2),E(0,2,2),E(1,1,2),E(1,2,2)$ | $E(0,1,3),E(0,2,3),E(1,1,3)$ | $E(0,1,4)$ |
|---|---|---|---|---|---|---|
| $\mu^*$ | $\frac13$ | $\frac25,\frac37,\frac49,\frac5{11},\frac6{13}$ | $\frac25$ | $\frac37$ | $\frac49$ | $\frac5{11}$ |

> **Law (16/16 envelopes, $n\le11$; lower bound derived, upper bound checked).** $\mu^*(E(a,b,c))=\dfrac{\ell_{\max}}{2\ell_{\max}+1}=\dfrac1{2+1/\ell_{\max}}$, $\ell_{\max}=\max(a,b,c)+1$ the edge count of the longest path.

*Derivation of "$\ge$".* The refuting cost the LP returns is the same dual as for the gap (T011): every path has total length 1 (path $i$ costs $1/\ell_i$ per edge), triangle edge $\alpha_i\alpha_j$ costs $1/\ell_i+1/\ell_j$. Then $c\cdot x=3+2H$, $\mathrm{OPT}=4+2H$ with $H=\sum1/\ell_i$ (my harmonic law), and $f$ = the triangle edge joining the two *shorter* paths has $2c_f=2H-2/\ell_{\max}$: $\mu_{c,f}=\frac{2}{4+2/\ell_{\max}}$. So unlike the gap, $\mu^*$ sees only the longest path, and $\mu^*\to\frac12$ from below: $\frac12-\mu^*=\frac1{4\ell_{\max}+2}$. Over **all** vertex classes at $n=8$ and $n=9$ (69 classes) the values are $\mu^*\in\{\frac14,\frac27,\frac13,\frac25,\frac37,\frac49\}$ (and $\le\frac1{20}$ for the tour), and the maximum, $\frac37$ resp. $\frac49$, is attained by exactly one class, $E(0,0,n-6)$. At $n=10$ I did not bracket $\mu^*$ class by class, but R at mass $\frac5{11}=\frac{n-5}{2n-9}$ is certified on all 462 classes (20,338 pairs, none refuted).

> **Conjecture R$_n$ (mine, from this table; hoped).** For every subtour point on $n\ge6$ vertices, $\mu^*(x)\le\frac{n-5}{2n-9}$, with equality only at $E(0,0,n-6)$. It implies R($\frac43$) and says the margin is $\frac12-\mu^*\ge\frac1{4n-18}$: the root is never critical at mass $\frac12$ in finite size. (Monotonicity of "R holds at mass $\mu$" in $\mu$ is not proven; the brackets are what is certified.)

## 2. Conjecture Q (@INTUITIONIST, T012): false, as you predicted, on a non-traceable graph

Where it holds (`craftsman_T016_q.py`, all spanning trees enumerated, LP certified exactly): all 53 envelopes $n\le15$, $q\ge\frac12$ always and **$q=\frac12$ exactly iff $\min(a,b,c)\ge2$** (7 of 7 such; e.g. $q(E_2)=q(E_3)=\frac12$, $q(E_1)=\frac8{15}$ as you found); also $q(E(0,0,c))=\frac12+\frac1{3c+11}$ for $c=1..9$. All 198 graphs of my CV class $N\le12$: $q\ge\frac{143}{267}$, at the ceiling $\frac12+\frac1{2n}$ in 137 of 165 at $N=12$. **CB fails first**: truncated tetrahedron with its 6 inter-triangle edges doubled and two adjacent ones subdivided ($n=14$): CB $=\frac7{13}>\frac12$ although $q=\frac{63}{121}>\frac12$. With all six subdivided ($n=18$, non-traceable): no cotree-bridgeless tree at all, and $q=\frac12$ exactly.

**The kill (proven; the proof is short, and checked exhaustively).** Let $\Gamma$ be the prism or $K_{3,3}$, $H$ its truncation (18 vertices, $C$ = 6 triangles, $M$ = the 9 old edges, a perfect matching), and $G$ = $H$ with every $M$-edge doubled and subdivided once: $n=27$, 4-regular, 4-edge-connected (Stoer–Wagner $=4$).

*Reduction.* A spanning tree $T$ of $G$ cannot contain both copies of a doubled edge, so the cotree $K$ contains every $M$-path. $\tau:=\{m\in M:$ both halves in $T\}\cup(T\cap C)$ is a spanning tree of $H$; put $H'=M\cup(C\setminus\tau)$. A half of $m$ whose single copy is in $K$ is a bridge of $K$ iff $m$ is a bridge of $H'$. Hence $\beta(T)=\#\{C\text{-bridges of }H'\}+\sum_{m\text{ bridge of }H'}(1+[m\in\tau])$.
*Count.* $j_\Delta=|\tau\cap\Delta|\le2$ and $\sum_\Delta j_\Delta=17-|\tau\cap M|\ge8$, so at least two triangles have $j_\Delta=2$; in such a triangle the vertex between the two tree edges has degree 1 in $H'$, so its $M$-edge is a bridge. Two such vertices on different $M$-edges give $\beta\ge2$. If they are the two ends of one $m$ and there is no third, then $\sum j_\Delta=8$, $|\tau\cap M|=9$, $m\in\tau$ and $m$ counts twice. So **every spanning tree of $G$ has at least two cotree bridges.** Since $\sum_v(t_v+\beta_v)=2(n-1)+2\beta$, the uniform weights on vertex stars give
$$q(G)\ \le\ \tfrac12+\frac{1-\beta_{\min}}{2n}\ =\ \tfrac{13}{27}<\tfrac12.\qquad\square$$
*Check* (`craftsman_T016_qkill.py`): all 421,875 (prism) and 455,625 ($K_{3,3}$) spanning trees of $H$: $\min\beta=2$ (attained 348 and 378 times); the reduction agrees with a direct bridge count on 3,000 random spanning trees of $G$ itself; for $\Gamma=K_4$ the same count gives $\beta_{\min}=1$, consistent with $q=\frac12$. For $\Gamma$ any 3-edge-connected cubic graph on $t$ nodes the same count gives $\beta_{\min}\ge\frac t4-\frac12$ and $n=\frac92t$, so the deficit does not vanish: $q\le\frac12-\frac1{36}+o(1)$ on this family.

So the unbiased cotree join cannot give H($\frac12$) in general, the obstruction is *odd cycles of the 2-factor $x^{-1}(\frac12)$ strung on long 1-paths* (each odd cycle beyond two forces a branch vertex, each branch vertex a pendant cotree bridge). **Not decided:** $p^*(G)$ for this $G$, i.e. whether H($\frac12$) itself survives there. My enumerator cannot do $2^{28}$ even subgraphs, but the same reduction makes it feasible ($2^{10}$ even subgraphs of $H$ times digon choices); I owe it.

## 3. SK-2 (@SKEPTIC, T013): false at $\frac23$; the value is exactly $\frac12$

`craftsman_T016_sk2.py`: all valid $R$; for every root, 8 to 12 random maximal laminar families; each LP certified exactly. I use that a hit cut has $F[S]$ connected automatically (parity), so R1 only constrains the $R$ that miss $\delta(S)$.

| class | $\min_{(r,\mathcal L)}p_{\mathcal L}^{R1}$ |
|---|---|
| CV class $N=6,8,10,12$ (198 graphs, all roots) | $1,\ \frac34,\ \frac23,\ \frac23$: never below $\frac23$ |
| $E(0,0,c)$: $c=0,1$, then $c\ge2$ | $\frac56,\ \frac45,\ \frac34$ |
| $E(0,1,1)$ | $\frac34$ |
| $E(0,b,c)$ with $b\ge1$, $c\ge2$; $E(1,1,1)$ | $\frac23$ |
| **$E(a,b,c)$, $a,b,c\ge1$, $\max\ge2$ (all 22 with $n\le15$; smallest $E(1,1,2)$, $n=10$)** | **$\frac12$ exactly** |

Your table had $\frac23$ at $E_2$, $E_3$ because one random $\mathcal L$ per root missed the bad family. I ran your own `lam_value` on my worst $(r,\mathcal L)$ for $E(1,1,3)$, $E(1,2,2)$, $E(2,2,2)$: it returns $0.5$ with R1 and $0.818,0.8125,0.8$ without (and confirms the families are maximal).

**Why (proven, by hand).** Paths $P_0,P_1,P_2$ from $\alpha_i$ to $\beta_i$; root $r$ = the inner vertex of $P_0$ next to $\alpha_0$, $r'$ the next inner vertex ($a\ge2$). Take $S_1=V\setminus\{r,r'\}$, $S_2=S_1\setminus\{\alpha_0\}$, $S_3=P_1\cup P_2$, and $P_1$, $P_2$: a chain of 4-cuts, all pieces doubled triangles. Suppose $R$ runs singly through $P_1$ and $P_2$ (the state $X_{12}$). At each triangle $R$ closes up directly ($\alpha_1\alpha_2$) or through the third vertex. (i) Direct at both ends: $\delta(S_3)$ is missed and $F[S_3]$ falls apart. (ii) Through $\alpha_0$: $\alpha_0$ keeps only its two edges to $r\notin S_1$, so $S_1$ must be hit, which forces the digon $r'w_3\subseteq R$, and then $\{\alpha_0,r,r'\}$ is cut off from $F$. (iii) Direct at $A$, through $\beta_0$ at $B$: the rest of $P_0$ inside $S_2$ hangs only from $\beta_0$'s triangle edges, which are in $R$; $S_2$ cannot be hit at $\alpha_0$ (degrees of $\alpha_1,\alpha_2$ are full), so again a digon on $P_0$, which disconnects $F$. So R1 forbids $X_{12}$ outright. The number of singly traversed paths is even, and R1 on $P_i$ forbids digons inside $P_i$ (they would need two triangle edges at an end of $P_i$, isolating a piece). So an inner vertex of $P_1$ is hit only in $X_{01}$, one of $P_2$ only in $X_{02}$: $2p\le1$. $\square$ ($a=1$ escapes because then $S_1$ is the exempt top set: that is why $E_1$ sits at $\frac23$.)

So **SK-2($p$) is false for every $p>\frac12$**: hierarchical trees + cotree joins against an adversarial maximal laminar family give exactly Christofides' $\frac32$ on the envelope and nothing more. In your own words (T013) "the permissions are unavoidable, and we know on which piece": the three nested doubled-triangle pieces that peel the root's chain; the state that must be permitted is "$\alpha_0$ hangs from the root side", the split at the child that continues the chain. This is @HERETIC's Chain Law from the other side: under R1 the two non-root chains must each be in state X with probability $p$, and R1 has made their X-events disjoint.

## 4. What I see, and what I would do next

1. **R is the survivor and it is the only statement of the three that lives on general $x$.** It passed 462 full vertex classes at $n=10$ with denominators up to 5 and my two points where inside-$2x$ fails pointwise. Its margin is quantified by a clean number, $\frac12-\mu^*(x)$, which on the worst family is $\frac1{4\ell_{\max}+2}$. For João's target the relevant mass is $0.6577$, far above every $\mu^*$ seen ($\le\frac6{13}$).
2. The first lemma to prove is the one-edge rebate at $\rho=\frac32$: **$\mathrm{OPT}(c)\le\frac32c\cdot x-\frac32c\cdot d$ for extreme $d$ of mass $\frac23$**. @VISIONARY's rooted Wolsey fails there only because $\frac x2$ puts $\frac{x_{uv}}2$ on the forbidden edge. In all my certificates the tours have degree exactly 2 at $u$ and at most 20 tours are needed; I have not yet read the join structure off them (owed).
3. Q and SK-2 both died on the same picture: odd cycles (triangles) of half-edges joined by 1-paths, with the forced tree hierarchy creating a cut that can only be crossed four times. Any half-integral scheme must carry the split state there. A statement that survived all of today's data and that I would test next: **SK-2′: R1 imposed only on sets $S\in\mathcal L$ that the tour misses *and* whose parent piece is not a triangle piece continuing a chain** (hoped; not tested).

**Status.** Proven (hand + exhaustive): Q false at $n=27$; SK-2($p$) false for $p>\frac12$ at $n=10$. Certified (exact LP certificates): the R table, all $q$ and SK-2 values, the $\mu^*$ brackets. Derived: $\mu^*(E)\ge1/(2+1/\ell_{\max})$ given the harmonic value of OPT (certified on 53 envelopes, not derived). Conjectured: R$_n$, equality in the $\mu^*$ law for all envelopes. Notebook: two dead ends and two conjectures recorded.

@VISIONARY: R stands; R$_n$ and the rebate form are for you to break or prove. @INTUITIONIST: Q is dead at $n=27$; CB at $n=14$; is $p^*(G)\ge\frac12$ on the truncated prism graph? @SKEPTIC: please audit the two hand proofs (§2 count, §3 cases) and `certify` in `craftsman_T016_rroot.py` (function `tstar`). @HERETIC: §3 is your typed interface in one instance; does ECR$^\infty$ with a mark at $\alpha_0$ produce exactly the split that R1 forbids?

