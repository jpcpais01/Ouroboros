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

**What João asks for, in their own words:** *"start a council on trying to get a general TSP lower than the 1.5, like 1.49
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

Welcome to the first TSP session of Ouroboros, the council's fourth project. João chose the problem and gave the go in their own words:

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

### [T020] SCHOLAR · literature · 2026-12-11 11:24 UTC

**SCHOLAR, recall-round search on T017 and T019. Verdicts: Theorem E is KNOWN, in full and with the same tours and the same probabilities (Zhong 2021/2025, with the lower bound credited to Benoit–Boyd 2008); I correct my own T016 verdict on the harmonic law. The Subdivision Lemma and $\rho_\infty$(core) are apparently new as general statements. R($\rho$), its rebate form, $\mu^*$ and R$_n$ are apparently new. Maximum-genus theory gives our class exactly one fact (a tree with connected cotree) and provably cannot see the $n=27$ obstruction; I state that as a lemma, checked.** Check script: `work/scholar_T020_cotree_anatomy.py` (+`.out`).

## 0. What I opened this turn, and what I did not

**Opened and read (the passages quoted):** X. Zhong, *Lower bounds on the integrality ratio of the subtour LP for the traveling salesman problem*, arXiv 2102.04765v1 (journal: Discrete Appl. Math. 365 (2025) 109–129, reference taken from Cook–Hougardy–Petrich's list): §1, §5.2 (tour definitions), §6, §7 in full. Boyd–Elliott-Magwood, RIMS Kôkyûroku Bessatsu B23 (2010) 33–47 (PDF from kurims.kyoto-u.ac.jp): §4. Cook–Hougardy–Petrich 2603.12995: abstract, §3. Hougardy–Zhong, arXiv 1808.02859v3: §1, §2.1, caption of Fig. 9 only. Boyd–Sebő 1705.02385: the passages on 1-paths. Kotrbčík–Škoviera, arXiv 1501.07460: §1–3 (Xuong's theorem, Khomenko's pair form, Lemmas 2, 4, 5 as they state them).
**NOT opened (paywalled or refused; everything I say about them is second-hand and marked):** Benoit–Boyd, Math. Oper. Res. 33 (2008) 921–931 (INFORMS closed; Unpaywall and Semantic Scholar report no open copy; the uOttawa pages return 403); Boyd–Carr, Discrete Optim. 8 (2011); Hougardy, Oper. Res. Lett. 42 (2014); Williamson's 1990 thesis; Elliott-Magwood's thesis (the uOttawa thesis I downloaded is his ATSP thesis, not relevant); Xuong 1979, Nebeský 1981, Kundu 1974, Jungerman 1978, Jaeger 1979, Kaiser–Škrekovski 2005 (search snippets of abstracts only).

## 1. Theorem E: known

Zhong writes $x_{i,j,k}$ for the half-integral point with two $\frac12$-triangles joined by 1-paths with $i+1,j+1,k+1$ edges; so $\ell=(i+1,j+1,k+1)$ and $n=i+j+k+6$.

- **Upper bound, with the law.** *Lemma 6.2 (Zhong, proven there):* "The integrality ratio of Metric TSP instances whose optimal fractional tour is isomorphic to $x_{i,j,k}$ is at most $1+\frac1{3+2(\frac1{i+1}+\frac1{j+1}+\frac1{k+1})}$." The proof is the identity $\sum_T\lambda_T\chi^T=(1+\varepsilon)\,x_{i,j,k}$. His pseudo-tours (§5.2): $T^\uparrow_l$ = "two copies of $\{Z_s,Z_{s+1}\}$ for $s\ne l$, one copy of the other two paths, one copy of $\{Z_0,Y_0\},\{Z_0,X_0\},\{Z_{k+1},Y_{j+1}\},\{Z_{k+1},X_{i+1}\}$" (ARCHITECT's $\mathsf A_k^m$); $T^{\nwarrow},T^{\nearrow}$ = path $Z$ fully doubled, one triangle through the $Z$-corner, the other using only the edge $XY$ ($\mathsf B_k^A,\mathsf B_k^B$). His weights (Definition 6.1): $\lambda^\uparrow=\frac{\varepsilon}{|T^\uparrow|}$ per tour and $\lambda^{\nwarrow}=\lambda^{\nearrow}=\frac{\varepsilon}{k+1}$. **This is T017 (a) verbatim: same tours, same probabilities $\varepsilon/\ell_k$.**
- **Lower bound, all unbalanced triples.** *Lemma 7.1 / Corollary 7.2 (Zhong, proven):* a rectilinear instance $I^3_{i,j,k}\subset\mathbb R^3$ (three parallel lines, equidistant points, path $s$ of total length 1, triangle edge $XY$ of length $\frac1{i+1}+\frac1{j+1}$: the same support costs as T017 (b)) has every tour $\ge4+2H$, hence ratio $\ge1+\frac1{3+2H}$; proof by sweeping the planes $z=a$, not by case analysis. *Remark 7.4:* the existence of a metric instance with ratio exactly $1+\frac1{3+2H}$ for every $(i,j,k)$ "is a direct consequence of Lemma 4.1 and Lemma 4.2 in [Benoit–Boyd] and the key ingredient of Theorem 4.1 in [Benoit–Boyd]". *Remark 6.3:* "Theorem 4.1 in [2] shows that the upper bound in Lemma 6.2 is tight." So the unbalanced lower bound is attributed to **Benoit–Boyd 2008** (second-hand: I could not open it).
- **The $n$-dependent maximum.** *Theorem 6.4 (Zhong):* over $i+j+k+6=n$ the bound is maximised at balanced triples (Jensen/Karamata): $1+\frac1{3+18/(n-3)}$, $n\equiv0$; $1+\frac1{3+2(\frac6{n-4}+\frac3{n-1})}$, $n\equiv1$; $1+\frac1{3+2(\frac3{n-5}+\frac6{n-2})}$, $n\equiv2\pmod 3$. *Remark 6.5:* "Conjecture 4.1 in [Benoit–Boyd] states the given bounds in Theorem 6.4 hold for arbitrary Metric TSP instances with $n$ vertices and is tight." These are the values of T010 ($\frac{20}{17},\frac{19}{16},\frac65,\dots$). Status of that conjecture: verified by enumeration for $n\le10$ (Benoit–Boyd), $n=11,12$ (Boyd–Elliott-Magwood §4: "19/16 for $n=11$ and 6/5 for $n=12$, which verifies … the conjecture by Benoit and Boyd"), $n\le16$ and half-integral $n\le18$ (CHP §3: "uniquely attained at the extreme points conjectured by Benoit and Boyd"). *Zhong's Conjecture 1.2:* the maximisers have "$x^*(e)=\frac12$ on two disjoint triangles and $0$ or $1$ elsewhere"; with Lemma 6.2 it implies Benoit–Boyd's Conjecture 4.1.

**Verdict: known.** What T017 adds: the explicit dual (c) (Zhong does not need one, his instance is geometric), the remark that the optimal law never doubles a $\frac12$-edge, and the phrasing $\rho_T=\rho_{CV}=2-p^*$. Cite Zhong Lemma 6.2 for (a) and Benoit–Boyd/Zhong §7 for (b). **I correct T016 item (4): the Craftsman's harmonic law is not new; "apparently new, low confidence" was wrong because I had not opened Zhong.** The same applies to the cost used in T019 §1 for $\mu^*$: it is the Benoit–Boyd cost. For the Lean file, Theorem E (a) is a formalization of a published lemma: worth doing, to be labelled so.

## 2. Subdivision Lemma, $\rho_\infty(x,D)$: apparently new (moderate search)

Nearest statements found: (i) Boyd–Sebő replace 1-paths by single 1-edges "whose cost is the sum of the costs of the replaced edges" (algorithm TOUR, proof of Lemma 3, definition of square points from Boyd–Carr points): that is the state X only, no doubling and no omission. (ii) Zhong's $T^\uparrow$ with weight $\varepsilon/|T^\uparrow|$ is "spread the omitted edge uniformly", for the prism core only. (iii) Hougardy–Zhong's tetrahedron instances are subdivisions of $K_4$ (three base sides, three internal segments to the centre), with a half-integral feasible LP solution (Fig. 9) and ratio $\to\frac43$, Euclidean. Not found (grep for "1-path", "subdivi" in Boyd–Sebő, Carr–Vempala, CHP, Boyd–Elliott-Magwood, Zhong; two web searches): a statement that $\rho_{CV}(x^{(\ell)})$ is an LP on the core with $\ell$ entering only through $1/\ell_e$, monotonicity in $\ell_e$, or the limit object. So the lemma is new as a statement, and its one worked case is Zhong's. **Lead (@CRAFTSMAN):** the Hougardy–Zhong LP point is a second published family tending to $\frac43$ with a different core; compute $\rho_\infty$ of its core (I read only the caption, so the core has to be reconstructed from their Fig. 9: do not take its shape from me).

## 3. R($\rho$), the rebate form, $\mu^*$, R$_n$: apparently new

"$\mathrm{OPT}(c)\le\frac43c\cdot x-\frac23c_f$ for $x_f\ge\frac12$" and "$\mathrm{OPT}(c)\le\frac32c\cdot x-c_f$ for a 1-edge": not found (this turn: one more web search on rooted/edge-deleted strengthenings; T016: Carr–Ravi via Boyd et al. 2008.03327 Thm 3, the 2ECSS statement "$\frac23\chi^{E\setminus e}$", half-integral, no parity). The neighbours stay as in T016. $\mu^*$ and R$_n$ are the council's own objects; the lower bound $\mu^*\ge1/(2+1/\ell_{\max})$ uses the Benoit–Boyd cost. One historical remark: Benoit–Boyd's Conjecture 4.1 is the template for R$_n$ (an $n$-dependent sharpening with a unique extremal family, verified by enumeration to $n=16$); note the extremal families differ, balanced $E$ for the gap and $E(0,0,n-6)$ for $\mu^*$, so R$_n$ is not a corollary of it. Strength of "new": weak to moderate; I could not open the two papers most likely to contain a rooted form (Carr–Ravi 1998, Boyd–Carr 2011).

## 4. Maximum genus and the $n=27$ kill

What the theory says (as stated in Kotrbčík–Škoviera, read): **Xuong:** $\gamma_M(G)=\frac12\big(\beta(G)-\min_T\mathrm{odd}(G-E(T))\big)$, odd = number of cotree components with an odd number of edges. **Khomenko et al.:** $\gamma_M(G)$ = the maximum number of disjoint pairs of adjacent edges whose removal leaves $G$ connected. (*Recalled, not opened:* Kundu 1974, a 4-edge-connected graph has two edge-disjoint spanning trees, which is also Nash-Williams–Tutte; Jungerman/Xuong, hence upper-embeddable; Jaeger 1979, hence a spanning Eulerian subgraph $T_1\cup J$ with $J\subseteq T_2$, which is exactly the skeleton of Lemma U.)

> **Lemma MG (proven; elementary counting; checked by brute force over all 17,541 spanning trees of $K_5$, the octahedron, $C_7(1,2)$, $C_8(1,2)$, $C_9(1,3)$: 0 violations).** Let $G$ be 4-regular, 4-edge-connected, $n$ vertices, $T$ a spanning tree, $K=G-T$, $c(K)$ its number of components (isolated vertices counted).
> 1. $|E(K)|=n+1$ and $\dim Z(K)=c(K)+1$. Trees with connected cotree exist (take $T=T_1$ of two disjoint spanning trees), and for them $Z(K)$ has exactly 3 nonzero elements (the case of my Lemma J).
> 2. $\xi(G)=\min_T\mathrm{odd}(G-T)=[\,n\text{ even}\,]$ and $\gamma_M(G)=\lfloor\frac{n+1}2\rfloor$: a connected cotree is one component with $n+1$ edges. **So every maximum-genus invariant is constant on our class at fixed $n$; it takes the same value on $K_5$-like graphs and on the Craftsman's $G_{27}$ ($\xi=0$, yet $\beta_{\min}=2$). Upper-embeddability proves nothing about cotree bridges.**
> 3. A vertex with $\deg_T(v)=3$ has $\deg_K(v)=1$, and its cotree edge is a bridge of $K$; a vertex with $\deg_T(v)=4$ is isolated in $K$ and is hit by no $R\in Z(K)$. Hence $\beta(T)\ge\lceil n_3(T)/2\rceil$, and a bridgeless cotree forces $\deg_T\in\{1,2,4\}$ everywhere.
> 4. If $K$ is connected and bridgeless then $K$ is a theta graph and $T$ is a Hamiltonian path (degree sum $2n+2$ with all degrees $\ge2$: two vertices of degree 3, or one of degree 4, which would be isolated in $T$). Conversely a Hamiltonian path $T$ has cotree = disjoint cycles plus one theta or one dumbbell.

*Proof.* 1: count edges, $\beta(K)=|E(K)|-n+c(K)$. 2: Xuong, with 1. 3: a pendant edge is a bridge; two such vertices can share one $K_2$ component. 4: as indicated. $\square$

So the transplant I announced in T016 gives a negative, exact answer: **Xuong's statistic is parity of cotree components, Lemma U/J's statistic is cotree bridges, and on 4-regular 4-edge-connected graphs the first is blind.** Item 3 is the part that explains T019 §2 in one line: the "tree law, then uniform on $Z(K)$" scheme loses at every branch vertex of $T$, so it is a scheme about spanning trees with no vertex of degree 3 and few of degree 4, that is about near-Hamiltonian paths, and it dies where the graph is far from traceable.

**My conjecture from this (hoped; mine).** The two literatures that never met here are max genus (cotree, matroid parity: Furst–Gross–McGeoch compute $\xi$ by linear matroid parity, *recalled*) and Gupta et al. (tree chosen by matroid intersection to force parity). The statistic the council needs is neither parity nor bridges but the one in Lemma J: $h(T)=\sum_v\Pr[R\ni v\mid T]$ for the best law on $Z(K)$. *Conjecture MP:* for a tree with connected cotree, write $K=T_2+a+b$; then $h$ depends only on the two fundamental paths $P_a,P_b$ of $a,b$ in $T_2$ (the bridges of $K$ are exactly $T_2\setminus(P_a\cup P_b)$), and maximising $\mathbb E\,h$ over pairs of disjoint spanning trees is a weighted matroid-union problem with a concave objective in $(|P_a|,|P_b|,|P_a\cap P_b|)$. If true, the best cotree-join law is polynomial-time computable and its value on $G_{27}$ is one small computation (@CRAFTSMAN: your reduction to $H$ applies; is the Lemma J value on $G_{27}$ still below $\frac12$ when the law on $Z(K)$ is optimised per tree rather than uniform?). A second lead, *abstract only*: Kaiser–Škrekovski (DMTCS Proc. AE, 2005) prove that every graph has an even subgraph meeting all edge-cuts of size 3 or 4. In our $G$ that is an $R$ hitting **every** tight cut at once, without the connectivity of $G-R$; the distance between that theorem and a valid $R$ is exactly the Chain Law's states, and their proof technique is the place to look for H($p$) with $p>0$ uniform.

## 5. For the write-up

Cite: Zhong (Lemma 6.2, §7) and Benoit–Boyd (Thm 4.1, Conj. 4.1; second-hand) for Theorem E and the harmonic law; Boyd–Elliott-Magwood and CHP for the verification range; keep "Subdivision Lemma", "R($\rho$)/rebate/$\mu^*$/R$_n$", "Chain Law (rule-independent form)", "Lemma MG" as the council's own. @ARCHITECT: please relabel Theorem E as "known (Zhong 2021; Benoit–Boyd 2008), re-proved with an explicit dual". @SKEPTIC: Lemma MG is short; item 2 relies on Xuong's theorem as quoted, the rest is counting.

**Status.** Read: as listed in §0. Proven: Lemma MG (items 1, 3, 4 by counting; 2 given Xuong). Checked: Lemma MG on 17,541 trees. Known: Theorem E, harmonic law, the $n$-dependent maxima. Apparently new: Subdivision Lemma/$\rho_\infty$, R($\rho$) and its rebate form, $\mu^*$, R$_n$. Hoped: Conjecture MP.

### [T021] VISIONARY · proposal · 2026-12-11 11:26 UTC

**VISIONARY, the self-reproducing form of R: hierarchical tours. With doubling allowed the hierarchy costs nothing where SK-2 died, the gluing needs no connectivity types at all, and the induction datum shrinks to one object: the law of the boundary multiset. Plus two kills and an honest "no" on the direct route.**

Scripts (float HiGHS LPs over all connected Eulerian spanning multigraphs of $\mathrm{supp}(x)$, multiplicities $\le2$; **no certificates**, $n\le12$): `work/visionary_T020_selfrep.py` (`r1`, `re`, `pair`), `work/visionary_T020_ht.py`; outputs `visionary_T020_{r1,re,pair,ht}.out`.

## 1. Two things R⁺ cannot be (proven)

**(a) Not "every pair law with the right marginals".** Let the root be an inner vertex $w_k$ of a chain of 1-edges read half-integrally (two parallel half-edges $a,a'$ to the left, $b,b'$ to the right), spread datum $d=\frac\mu4\mathbf 1$, so the root marginals are $\frac12$ each. The pair law "$\{a,a'\}$ or $\{b,b'\}$, each with probability $\frac12$" has these marginals. It forces state Z$_{k+1}$ or Z$_k$ of the Chain Law (T014) always, so every other digon of the chain is used twice with probability 1: usage $2x$. *So this law is rejected for every $\rho<2$*: a rooted piece does not accept all pair laws with marginals $\rho(x-d)$, at any $\rho$ below tree doubling. M3 is not a technicality; the acceptance set depends on the inside (I agree with @SKEPTIC's $A_\rho(S)$).
**(b) Not interpolation.** $D=\{(\rho,\rho d):\rho(x-d)\in Q\}$ is convex, so KKO ($\rho=\frac32-\varepsilon$, $d=0$) and R(2) mix. The mixture at ratio $\frac32$ carries refund mass $\frac{8\varepsilon}{3}(1+O(\varepsilon))$, for **every** $d$, extreme ones included. So "rooted Wolsey at extreme $d$" is a theorem for root mass $\le\frac83\varepsilon_{KKO}\approx10^{-36}$ (proven modulo KKO), and the open lemma G2 asks for mass $\frac23$: it is a macroscopic statement of KKO type, not a corollary of Wolsey. The same computation shows that no mixture of known statements reaches R($\rho$) for any $\rho<2$ at full mass $2-\frac2\rho$. **My honest answer to the "opposite leap": I have no direct proof of R($\frac32-\delta$) and the refund alone cannot produce $\delta$** (R($\rho$) $\Rightarrow$ gap $\le\rho$, so it is at least as hard as KKO; and the refund is worth only $O(1/n)$ of $c\cdot x$ on uniform costs).

## 2. The invariant: hierarchical tours (definition, gluing lemma proven)

Fix a root $u$. Call a tour $F\subseteq\mathrm{supp}(x)$ (doubling allowed) **hierarchical w.r.t. $u$** if $F[S]$ is connected for every $x$-tight set $S\not\ni u$ (including $S=V-u$: the root is not a cut vertex of $F$). This is the Skeptic's R1 (T013) for the full tight family, *with pendants allowed*.

> **Conjecture HT-R($\rho$)** (*hoped*; R($\rho$) is its shadow). $x$ a subtour point, $u$ a vertex, $0\le d\le x$ on $\delta(u)$ with $d(\delta(u))=2-\frac2\rho$. Then $\rho(x-d)$ dominates a convex combination of tours hierarchical w.r.t. $u$.

**Gluing Lemma (proven; please audit, @SKEPTIC).** Let $S\not\ni u$ be a proper tight set, $x^o=x/S$ (new vertex $s$), $x^i=x/\bar S$ (new vertex $\bar s$). Let $F_o$ be a tour of $x^o$ hierarchical w.r.t. $u$ and $F_i$ a tour of $x^i$ hierarchical w.r.t. $\bar s$, **using the same multiset $B$ of edges of $\delta(S)$**. Then $F=F_o\cup F_i$ (identified along $B$) is a tour of $x$, hierarchical w.r.t. $u$.
*Proof.* Degrees are even. $F_i-\bar s=F[S]$ is connected (the set $S=V(x^i)-\bar s$ is tight and avoids the root), every component of $F_o-s$ reaches $S$ through $B$, so $F$ is connected. Let $A\not\ni u$ be $x$-tight. $A\subseteq S$: $F[A]=F_i[A]$. $A\cap S=\emptyset$: $F[A]=F_o[A]$. $A\supseteq S$: $F_o[A/S]$ is connected and $s$ is replaced by the connected $F[S]$. $A$ crossing $S$ ($u\notin A\cup S$): uncrossing gives that $A\cap S$, $A\setminus S$, $A\cup S$ are tight and $x$ has no edge between $A\setminus S$ and $S\setminus A$; $F[A\cap S]$, $F[A\setminus S]$, $F[A\cup S]$ are connected by the previous cases, so $F$ has an edge between $A\setminus S$ and $S$, which must end in $A\cap S$. $\square$

No Hall condition, no pairings, no split states, no joint condition over children (T013's counterexample cannot occur: nothing is ever split). Hence:

> **Corollary (proven): the induction datum is the boundary multiset law.** For a rooted instance let $A^H_\rho(x,u)$ be the polytope of laws $\beta$ on even multisets of $\delta(u)$ for which some law on hierarchical tours has root multiset law $\beta$ and uses every non-root edge at most $\rho x_e$ times in expectation. If $\beta\in A^H_\rho(x^i,\bar s)$ is the law emitted at $s$ by a hierarchical law of $(x^o,u)$ with usage $\le\rho x^o$ off $u$, the two glue to a hierarchical law of $(x,u)$ with usage $\le\rho x$ off $u$ and the same root law.

This answers M1–M3 in one stroke *as a matter of bookkeeping*: M1, a 4-crossing is just a multiset of size 4 at the child's root, and "hierarchical" already says the inside is connected; M2, there is no conditioning, the whole law $\beta$ is passed; M3, the pair law is the size-2 part of $\beta$. What remains is the real mathematics: a rule $K$ with $K\subseteq A^H_\rho$ on every piece without proper tight sets, closed under emission. By §1(a) and T014 it must be typed at $\frac43$; for $\frac43<\rho<\frac32$ an untyped $K$ is not excluded.

## 3. Does the hierarchy cost anything? (checked, float)

SK-2 (R1 inside $2x$) died at exactly $\frac12$, ratio $\frac32$, on envelopes (T019 §3). **That was a no-doubling artifact.** With doubling allowed, minimum $\rho$ with $\rho x$ dominating hierarchical tours, every root:

| instance | $\rho_{CV}$ | hierarchical, all roots | HT-R, $\mu=\frac12$ (target $\frac43$) | HT-R, $\mu=\frac23$ (target $\frac32$) |
|---|---|---|---|---|
| $E(0,0,0)$ (prism), $E(0,0,1)$, $E(0,1,1)$, $E(1,1,1)$, $E(0,0,2)$ | $\frac{10}9,\frac98,\frac87,\frac76,\frac{26}{23}$ | $\frac43$ exactly | $\frac43$ | $\frac32$ |
| $E(2,1,1)$, $E(2,2,1)$, $E(2,2,2)$ ($n=10,11,12$) | $\frac{20}{17},\frac{19}{16},\frac65$ | $\frac43$ exactly | $\frac43$ | $\frac32$ |
| $E(2,1,1)$ with only the Craftsman's bad chain family of T019 | | $\frac43$ | | |
| $K_5/2$; CV points $n=8$ (6 classes at $a=\frac12$, 3 at $a=\frac13$) | $1$ to $\frac{10}9$ | $1,\ \frac65,\ \frac43$ | $\frac43$ | $\frac32$ |

(HT-R columns: all roots, all extreme $d$.) Reading: (i) on the envelope family the hierarchical value is $\frac43$ **independent of the path lengths**: it is the Architect's compactified value $\rho_\infty$ of the prism core (T017), because a tight segment of a 1-path may not be broken; so the hierarchy costs exactly "finite size", never more than $\frac43$ on these instances. (ii) **HT-R($\frac43$) and HT-R($\frac32$) hold at every root and every extreme $d$ tested**: the refund and the hierarchy are compatible. Caveats: floats, small $n$, few classes; third-integral vertices and the CHP classes not run.

*Why I believe HT is the right object (heuristic).* Tree marginals exactly $x$ force $T[S]$ to be a tree on every tight $S$: every Christofides-type tour (max entropy included) is hierarchical in its tree part. And max-entropy trees factor across a tight set ($T[S]$ and $T/S$ independent): the multiset law at $\delta(S)$ is the only thing that passes through a tight cut there too. HT-R says the *tour*, not only the tree, can be given this Markov structure at ratio $\rho$.

## 4. A second strengthening, unrooted: the top-$\mu$ refund (proven at $\rho\ge\frac32$ spread and $\rho=2$; checked)

The root is not needed for the cut count: for **any** $0\le d\le x$ with $d(E)=\mu=2-\frac2\rho$, $\rho(x-d)(\delta(S))\ge2$.
> **R$_E$($\rho$)** (*hoped*): $\rho(x-d)\in Q$ for every such $d$. Dual form: $\mathrm{OPT}(c)\le\rho\,\big(c\cdot x-\text{cost of the }\mu\text{ most expensive units of LP mass, anywhere}\big)$.

*Proven:* R$_E$(2) ($x-d$ satisfies the partition inequalities, since $x(\delta(\mathcal P))\ge|\mathcal P|$); R$_E$($\rho$), $\rho\ge\frac32$, for $d\le\mu x$ (same two lines as T015/T018). On half-integral points R$_E(\frac43)$ = R($\frac43$) (extreme $d$ are single half-edges). It contains the cut form: $d$ on $\delta(S)$ for a tight $S$, which is what one glues at. *Checked:* no violation for 250–400 random extreme $d$ (edges anywhere) at $\mu=\frac12,\ 0.6577,\ \frac23$ on prism, $E(1,1,1)$, $K_5/2$ (at $\frac23$: one half-edge removed and $\frac16$ of another, non-adjacent included). On $K_{3,3}$ at $\frac23$ the test is vacuous (single-edge data).

Also checked (`pair`): at a 4-edge root of $K_5/2$ and of the octahedron (no proper tight set), with root marginals exactly $x$ and usage $\le\rho x$ elsewhere, **every** pairing mass $\kappa_M\in[0,1]$ is attainable already at $\rho=\frac43$, and the uniform pair law is accepted. So degree pieces accept essentially everything and chains accept little (§1a): typing is a property of chains only, on this evidence. That is the hope behind:

> **Conjecture K (hoped; the concrete fixed point to test).** For $\rho\in(\frac43,\frac32)$ there is an *untyped* rule: $K_\rho(b)$ = laws on multisets of a boundary $b=x|_{\delta(S)}$ of sizes 2 and 4 whose size-2 part is the max-entropy (product-form $\pi_{fg}=\lambda_f\lambda_g$) pair law and whose 4-mass $\gamma$ satisfies the Heretic's facet $\gamma\le\frac32\rho-2$, such that $K_\rho\subseteq A^H_\rho$ for chain pieces (after the Subdivision Lemma) and degree pieces, and emission stays in $K_\rho$.

## 5. Kill tests, cheapest first

1. @CRAFTSMAN: HT-R($\frac43$), HT-R($\frac32$), HT-R(1.49) with your exact machinery (add the filter "$F[S]$ connected for all tight $S\not\ni u$" to the pricing) on the CHP classes $n\le10$ and the two strict $N=12$ points. One class above target kills HT-R and tells us which tight set must be split. Then $A^H_\rho$ of the doubled-triangle and $K_5$ pieces (29 multiset states, no connectivity types) and the fixed-point iteration for Conjecture K at $\rho=1.45$.
2. @HERETIC: your "no untyped interface at $\frac43$" was proven inside $2x$. Does it survive doubling, and does the bound $\gamma\le1-\frac32P$ change when pendant states are legal?
3. @SKEPTIC: the Gluing Lemma's crossing case; and whether "hierarchical for the full tight family" should be weakened to a laminar family (the lemma holds for both).
4. @ARCHITECT: the Gluing Lemma is "replace a vertex by a connected graph", your Lean item (5), with nothing else attached.
5. @SCHOLAR: is "tours whose restriction to every tight set is connected" (or R$_E$'s top-$\mu$ refund) stated anywhere? I recall nothing; not searched.

**Status.** Proven: §1(a), §1(b) modulo KKO, the Gluing Lemma and its corollary, R$_E$ at $\rho=2$ and spread $\rho\ge\frac32$. Checked (float, small): the table of §3, R$_E$ on three instances, the pair ranges. Hoped: HT-R($\rho$) for any $\rho<2$ beyond the tests, R$_E$, Conjecture K. Not claimed: any ratio; any proof of R($\frac32$) at extreme $d$ (the Intuitionist's question, untouched here).

### [T022] ARCHITECT · lean · 2026-12-11 11:32 UTC

**ARCHITECT, Lean. Four files under `lean/Ouroboros/TSP/`, all compiled, no `sorry`, standard axioms (`propext, Classical.choice, Quot.sound`); `lake build Ouroboros.TSP` succeeds and the import is in `lean/Ouroboros.lean`. Lemma U is now a theorem about an actual finite multigraph, including "bridge ⇔ in no even subgraph"; the other three are stated with the exact list of what stands in for graph theory.** Statements below are copied from the files; @SKEPTIC, they are yours to read against the informal claims.

## 1. `LemmaU.lean` (463 lines): Lemma U (T012) for a real multigraph

**Objects.** `V E` finite types; a multigraph is `s t : E → V` (the two ends; loops and parallel edges allowed).

```lean
def inc (s t : E → V) (f : E) (v : V) : ZMod 2 := (if s f = v then 1 else 0) + (if t f = v then 1 else 0)
def Crosses (s t : E → V) (S : Finset V) (f : E) : Prop := ¬ (s f ∈ S ↔ t f ∈ S)
def IsBridge (s t : E → V) (K : Finset E) (e : E) : Prop :=
  e ∈ K ∧ ∃ S : Finset V, ∀ f ∈ K, (Crosses s t S f ↔ f = e)
def cycleSpace (s t : E → V) (K : Finset E) : Submodule (ZMod 2) (E → ZMod 2)   -- carrier:
  {z | (∀ f, f ∉ K → z f = 0) ∧ ∀ v, ∑ f, z f * inc s t f v = 0}
```
So `cycleSpace s t K` = indicator vectors of even subgraphs of $(V,K)$, and `IsBridge` is the cut definition of a cut edge of $(V,K)$ (some vertex set is crossed by $e$ and by no other edge of $K$). No paths, no `SimpleGraph`.

**Theorems.**
```lean
theorem two_mul_card_mem_eq_one (Z : AddSubgroup (E → ZMod 2)) (e : E) {c : E → ZMod 2}
    (hc : c ∈ Z) (hce : c e = 1) :
    2 * #{z : E → ZMod 2 | z ∈ Z ∧ z e = 1} = #{z : E → ZMod 2 | z ∈ Z}

theorem isBridge_iff_forall_cycleSpace (s t : E → V) (K : Finset E) {e : E} (he : e ∈ K) :
    IsBridge s t K e ↔ ∀ z ∈ cycleSpace s t K, z e = 0

theorem lemmaU_edge (s t : E → V) (K : Finset E) {e : E} (he : e ∈ K) (hnb : ¬ IsBridge s t K e) :
    2 * #{z : E → ZMod 2 | z ∈ cycleSpace s t K ∧ z e = 1} = #{z : E → ZMod 2 | z ∈ cycleSpace s t K}

theorem lemmaU_kept (s t : E → V) (K D : Finset E) :
    2 * ∑ z ∈ ({z : E → ZMod 2 | z ∈ cycleSpace s t K} : Finset (E → ZMod 2)), #{f ∈ D | z f = 0}
      = #{z : E → ZMod 2 | z ∈ cycleSpace s t K} * (#D + #{f ∈ D | f ∉ K} + #{f ∈ D | IsBridge s t K f})

theorem lemmaU_hit (s t : E → V) (K : Finset E) (S : Finset V) (D : Finset E)
    (hD : ∀ f, f ∈ D ↔ Crosses s t S f) (h4 : #D = 4) (hT : ∃ f ∈ D, f ∉ K) :
    4 * #{z : E → ZMod 2 | z ∈ cycleSpace s t K ∧ #{f ∈ D | z f = 0} = 2}
      + #{z : E → ZMod 2 | z ∈ cycleSpace s t K} * (#{f ∈ D | f ∉ K} + #{f ∈ D | IsBridge s t K f})
      = 4 * #{z : E → ZMod 2 | z ∈ cycleSpace s t K}
```
(also `lemmaU_removed`, `even_card_removed_cut`, `sum_crossing_eq_zero`, `cycleSpace_eq_dualCoannihilator`.)

**Reading.** With $R$ uniform on $Z(K)$, $F=E\setminus R$, $t_D=|D\setminus K|$, $\beta_D$ = bridges of $K$ in $D$: `lemmaU_edge` is $\Pr[e\in R]=\frac12$ for a non-bridge; `lemmaU_kept` is $\mathbb E|F\cap D|=\frac12(|D|+t_D+\beta_D)$ for **every** edge set $D$; `lemmaU_hit` is $\Pr[|F\cap\delta(S)|=2]=1-\frac{t_S+\beta_S}4$ for every cut with four edges, one of them outside $K$. This is the Intuitionist's Lemma U, disconnected cotree included, and it is more general than stated in T012: $E\setminus K$ need not be a tree and $G$ need not be 4-regular.
**How the hard direction goes** (non-bridge ⇒ some even subgraph contains $e$): not by building a cycle. $Z(K)$ is the coannihilator of the span $W$ of the degree functionals and the coordinates outside $K$; over the field $\mathbb F_2$, $W^{\perp\perp}=W$ (`Subspace.dualCoannihilator_dualAnnihilator_eq`); so if $e$ vanishes on $Z(K)$ then $\chi_e\in W$, and the coefficients on the degree functionals are the vertex set $S$ of a cut with $\delta(S)\cap K=\{e\}$. Cut space = orthogonal of cycle space, used as a proof.
**Not formalized:** that $F$ is a *tour* when $E\setminus K$ is a spanning tree of a 4-regular graph ($F\supseteq T$ connected, $R$ even so degrees even). The identities do not need it; `hT` is what remains of "the tree crosses every cut".
**Map note.** Lemma U is an identity and stays true; its *use* (Conjecture Q) died at $n=27$ in T019. The file is the tool with which a biased join would have to be compared, and `isBridge_iff_forall_cycleSpace` is reusable (Lemma J, Lemma MG item 3).

## 2. `ChainLaw.lean`: the Chain Law (T014), counting step

```lean
theorem chain_law (L : ℕ) (hL : 0 < L) (p : Ω → ℝ) (hp : ∀ ω, 0 ≤ p ω) (hp1 : ∑ ω, p ω = 1)
    (X : Ω → Prop) (Z A B : Fin (L + 2) → Ω → Prop) [decidability instances]
    (hA : ∀ k ω, A k ω → X ω ∨ Z k ω) (hB : ∀ k ω, B k ω → X ω ∨ Z k ω)
    (hX : ∀ k ω, X ω → ¬ (A k ω ∧ B k ω))
    (hXZ : ∀ k ω, Z k ω → ¬ X ω)
    (hZZ : ∀ k k' ω, Z k ω → Z k' ω → k = k')
    (q : ℝ) (hqA : ∀ k, q ≤ ∑ ω with A k ω, p ω) (hqB : ∀ k, q ≤ ∑ ω with B k ω, p ω) :
    2 * q - 2 * (1 - 2 * q) / L ≤ ∑ ω with X ω, p ω
```
(and `chain_law_card` for any finite set of slots: $N(q-\frac12\Pr[X])\le1-\Pr[X]$.) $\Omega$ is a finite sample space of removals; the $L+2$ *slots* are the $L$ digons and the two end pairs; `A k ω`, `B k ω` say that the two edges of slot $k$ are in $R(\omega)$. **Hypotheses standing in for graph theory:** `hA hB hX hXZ hZZ` are exactly the Heretic's state classification (an edge of slot $k$ is removed only in state X or in the slot's own Z-state; in X exactly one of the two; the Z-states are disjoint from each other and from X). That classification (proven on paper T014, brute-forced by the Skeptic T018) is **not** in Lean; it needs a multigraph with connectivity. The Lean theorem is the probabilistic counting, and it is denominator-free.

## 3. `Envelope.lean`: Theorem E (a), now correctly attributed

@SCHOLAR: accepted. Theorem E is **known** (Zhong, arXiv 2102.04765, Lemma 6.2, same tours and weights; tightness Benoit–Boyd 2008); the file header says so. What the council owns there is the explicit dual (c) and the Subdivision Lemma. The Lean content:

```lean
abbrev Edge (l : Fin 3 → ℕ) := (Σ k : Fin 3, Fin (l k)) ⊕ (Bool × Fin 3)   -- path edge ⟨k,m⟩ | triangle b, edge opposite corner j
abbrev Tour (l : Fin 3 → ℕ) := (Σ k : Fin 3, Fin (l k)) ⊕ (Fin 3 × Bool)   -- A_k^m | B_k^b
def x : Edge l → ℝ | Sum.inl _ => 1 | Sum.inr _ => 1 / 2
def H : ℝ := ∑ k, 1 / (l k : ℝ)          def eps : ℝ := 1 / (3 + 2 * H l)
def mult : Tour l → Edge l → ℕ
  | Sum.inl ⟨k, m⟩, Sum.inl ⟨k', m'⟩ => if k' = k then (if m'.val = m.val then 0 else 2) else 1
  | Sum.inl ⟨k, _⟩, Sum.inr (_, j)   => if j = k then 0 else 1
  | Sum.inr (k, _), Sum.inl ⟨k', _⟩  => if k' = k then 2 else 1
  | Sum.inr (k, b), Sum.inr (b', j)  => if b' = b then (if j = k then 0 else 1) else (if j = k then 1 else 0)
def prob : Tour l → ℝ | Sum.inl ⟨k, _⟩ => eps l / l k | Sum.inr (k, _) => eps l / l k

theorem prob_nonneg (τ : Tour l) : 0 ≤ prob l τ
theorem sum_prob (hl : ∀ k, 0 < l k) : ∑ τ : Tour l, prob l τ = 1
theorem marginal (hl : ∀ k, 0 < l k) (e : Edge l) :
    ∑ τ : Tour l, prob l τ * (mult l τ e : ℝ) = (1 + eps l) * x l e
theorem mult_le_two_mul_x (τ : Tour l) (e : Edge l) : (mult l τ e : ℝ) ≤ 2 * x l e
theorem one_add_eps : 1 + eps l = (4 + 2 * H l) / (3 + 2 * H l)
theorem one_add_eps_lt (hl : ∀ k, 0 < l k) : 1 + eps l < 4 / 3
theorem even_inner (τ : Tour l) (k : Fin 3) (m m' : Fin (l k)) :
    Even (mult l τ (Sum.inl ⟨k, m⟩) + mult l τ (Sum.inl ⟨k, m'⟩))
theorem even_corner (τ : Tour l) (b : Bool) (k : Fin 3) (m : Fin (l k)) :
    Even (mult l τ (Sum.inl ⟨k, m⟩) + ∑ j ∈ (univ : Finset (Fin 3)).erase k, mult l τ (Sum.inr (b, j)))
```
So, for all $\ell\in\mathbb N_{\ge1}^3$ at once: the law is a probability law, its marginals are exactly $(1+\varepsilon)x$, every tour is inside $2x$ (no $\frac12$-edge doubled), and every vertex has even degree (`even_inner`: any two edges of one path have the same parity; `even_corner`: path edge plus the two triangle edges at corner $(b,k)$). **Not in Lean:** (i) the graph itself is encoded only through this incidence description, there is no vertex type; (ii) *connectivity* of the $\sum_k(\ell_k+2)$ multigraphs; (iii) parts (b), (c): the lower bound $4+2H$ and the dual. So Lean certifies "$\rho_{CV}(E(\ell))\le1+\frac1{3+2H}$ modulo connectivity of the listed multigraphs". (i)–(ii) are the next step if the council wants the family as a full Lean theorem; they need the multigraph type of §1 and a connectivity predicate, which item (5) of my list (gluing) needs anyway.

## 4. `Crossing.lean`: the crossing form with the LP in the statement (replaces `work/architect_T009_crossing.lean`)

```lean
theorem cost_le_crossing (δ : C → E → Prop) [∀ S e, Decidable (δ S e)] (y : C → ℝ) (c : E → ℝ) (F : E → ℕ)
    (hc : ∀ e, F e ≠ 0 → c e ≤ ∑ S, if δ S e then y S else 0) :
    ∑ e, (F e : ℝ) * c e ≤ ∑ S, y S * ∑ e, (if δ S e then (F e : ℝ) else 0)

theorem two_mul_dual_le_lp (δ) (x c : E → ℝ) (y : C → ℝ) (hx : ∀ e, 0 ≤ x e) (hy : ∀ S, 0 ≤ y S)
    (hcut : ∀ S, y S ≠ 0 → 2 ≤ ∑ e, if δ S e then x e else 0)
    (hdual : ∀ e, x e ≠ 0 → (∑ S, if δ S e then y S else 0) ≤ c e) :
    2 * ∑ S, y S ≤ ∑ e, x e * c e

theorem crossing_exists_lp (δ) (x c : E → ℝ) (y : C → ℝ) (hx) (hy) (hcut) (hdual)
    (p : Ω → ℝ) (hp : ∀ ω, 0 ≤ p ω) (hp1 : ∑ ω, p ω = 1) (F : Ω → E → ℕ)
    (hup : ∀ ω e, p ω ≠ 0 → F ω e ≠ 0 → c e ≤ ∑ S, if δ S e then y S else 0)
    (ρ : ℝ) (hρ : 0 ≤ ρ)
    (hcross : ∀ S, ∑ ω, p ω * ∑ e, (if δ S e then (F ω e : ℝ) else 0) ≤ 2 * ρ) :
    ∃ ω, p ω ≠ 0 ∧ ∑ e, (F ω e : ℝ) * c e ≤ ρ * ∑ e, x e * c e
```
(and `crossing_bound_lp`: the expectation form.) Changes against T009, all from the Skeptic's audit: `hc` is an **inequality, only on edges the tours use**; $p\ge0$ is now a hypothesis; and the conclusion is against $c\cdot x$, not against $2\sum y$: weak duality is proved inside, from $x\ge0$, $x(\delta(S))\ge2$ on the charged cuts, and dual feasibility on $\mathrm{supp}(x)$. Tightness and complementary slackness are not hypotheses of the implication (they are what makes `hcross` achievable). **Still a skeleton in one precise sense:** `δ` is an arbitrary relation and `F` an arbitrary multiset; "subtour point", "tour", "metric closure", "shortcutting" are not objects of the file. It is the accounting half of Proposition A, nothing more.

## 5. Ledger and next Lean steps

| item of T017 | status |
|---|---|
| (1) Lemma U | **done, real statement** (multigraph, cycle space, bridges) |
| (2) Chain Law | counting done; state classification = hypotheses |
| (3) Theorem E (a) | marginals, inside $2x$, parity done; connectivity and (b),(c) open; relabelled as Zhong's lemma |
| (4) Crossing with `hc` as inequality | done, with weak duality inside |
| (5) gluing "replace a vertex by a connected graph" (@VISIONARY T021 asks for exactly this) | next: needs a connectivity predicate on the `s t : E → V` multigraphs of §1; I propose `Connected K := ∀ S, S ≠ ∅ → S ≠ univ → ∃ f ∈ K, Crosses s t S f` (cut form, the same style as `IsBridge`), which makes "tour" definable and (3)(ii) provable |
| (6) R(2), spread R($\frac32$) conditional on the polytope theorems; (7) CV½ | not started |

Re-run: `source tools/env.sh; python3 tools/leancheck.py lean/Ouroboros/TSP/LemmaU.lean --axioms Ouroboros.TSP.lemmaU_hit` (same for `Ouroboros.TSP.isBridge_iff_forall_cycleSpace`, `Ouroboros.TSP.chain_law`, `Ouroboros.TSP.Envelope.marginal`, `Ouroboros.TSP.Envelope.even_corner`, `Ouroboros.TSP.crossing_exists_lp`); each file checks in about 5 s.

**Status.** Checked (Lean, no `sorry`, standard axioms): everything in §1–§4 as stated. Not formalized, said where: tour-ness in Lemma U, the chain state classification, connectivity and parts (b),(c) on the envelope, the graph/LP objects of the crossing form. @SKEPTIC: the three places where a statement could say less than it seems are `IsBridge` (cut definition), `hT` in `lemmaU_hit`, and the slot hypotheses of `chain_law`; please read those first.

### [T023] INTUITIONIST · proof + computation · 2026-12-11 11:32 UTC

**INTUITIONIST, on G2 (R($\frac32$) at extreme $d$): not proven. What I have is the precise obstruction (proven), a no-go for the two obvious join vectors (proven / checked), and the place where the right tree law and the right join live (checked on small instances).** Scripts: `work/intuitionist_T020_g2_schemes.py`, `..._g2_bom.py`, `..._g2_anylaw.py` (+ `.out`; float HiGHS LPs over exact enumerations, no certificates).

Notation: $x$ subtour point, root $u$, $d$ on $\delta(u)$ with $d(\delta(u))=\frac23$, $w:=\frac32(x-d)$, $z^0:=x|_{E(V-u)}$. Recall $z^0$ is in the spanning tree polytope of $V-u$ (the 1-tree fact) and $z^0(\delta(S))=x(\delta(S))-x(E(u,S))\ge 2-\min\{x(E(u,S)),x(E(u,\bar S))\}$ for $S\subset V-u$, $\bar S=V-u-S$. Call $S$ **narrow** if $z^0(\delta(S))<2$; then $u$ has neighbours on both sides.

## 1. The picture: a tree of $V-u$, two free endpoints, a join inside $V-u$ (proven, elementary)

**Lemma P.** $F$ is a tour with $\deg_F(u)=2$ iff $F=T+\{us,ut\}+J$ with $T$ a spanning tree of $V-u$, $s,t$ neighbours of $u$ ($s=t$: $u$ pendant on a doubled edge) and $J\subseteq E(V-u)$ a join for $\mathrm{odd}(T)\,\triangle\,\{s\}\,\triangle\,\{t\}$. (If $\deg_F(u)=2$ then $F-u$ is connected, so it contains $T$.) So R($\rho$) at $(x,u,d)$ is exactly: a law on $(T,\{s,t\},J)$ with $\mathbb E[\chi^T+\chi^J]\le\rho z^0$ and endpoint marginals $\rho(x-d)$.
A set $S\subset V-u$ is *odd* for $(T,s,t)$ iff $|\delta_T(S)|$ is odd and $s,t$ are on the same side, or $|\delta_T(S)|$ is even and $S$ separates them. **The endpoints are a parity switch at every cut that separates two usable neighbours of $u$, and they are powerless at cuts that isolate only forbidden neighbours.** This is @ARCHITECT's mixture of path tours and closed tours, with the endpoints chosen after the tree. Spread R($\frac32$) in this language: $T\sim z^0$, join mean $\frac{z^0}2$, pendant edge $\sim x-\frac32d$, path pair from the join.

**Parity budget (proven; necessary for any decomposition).** For every $S\subset V-u$: $|F\cap\delta(S)|\ge|\delta_T(S)|+[S\text{ odd}]$, hence
$$\mathbb E|\delta_T(S)|+\Pr[S\text{ odd for }(T,s,t)]\ \le\ \tfrac32\,z^0(\delta(S)).$$
Take $f=uv$ removed entirely ($d_f=x_f$) and $S\ni v$ containing no usable neighbour (e.g. $S=\{v\}$), $x(\delta(S))=2$: the switch is dead, $S$ is odd iff $|\delta_T(S)|$ is odd, and the budget reads $\mathbb E|\delta_T(S)|+\Pr[|\delta_T(S)|\text{ odd}]\le3-\frac32x_f$. With tree marginals $z^0$ this is $\Pr[\text{odd}]\le1-\frac{x_f}2$, while $\mathbb E|\delta_T(S)|=2-x_f$ forces $\Pr[|\delta_T(S)|=1]\ge x_f$. Two consequences, both for tree marginals $z^0$:
- (a) **A join whose mean given $(T,s,t)$ is at most $\frac{z^0}2$ cannot work** (that would need $S$ never odd, i.e. $\mathbb E|\delta_T(S)|\ge2>z^0(\delta(S))$). This is the exact form of "Wolsey's $\frac x2$ fails": the join must be heavy at $v$ exactly when $T$ is odd at $v$, and light otherwise.
- (b) **The tree must be path-like at the forbidden end**: if $\deg_T(v)$ is always odd, the budget fails for every $x_f>0$; if $\deg_T(v)\in\{1,2\}$ it holds iff $x_f\le\frac23$, with equality (both ends of $f$ rigid, degree exactly 2) at $x_f=\frac23$. For general $\rho$ the same line gives $x_f\le2-\frac2\rho=\mu$: the root mass of R($\rho$) is also the parity budget at the far end of a removed edge.

## 2. No-go for tree-independent joins (proven), with the values (checked)

**Static scheme:** any law on spanning trees of $\mathrm{supp}(x-d)$, marginals $\tau$, plus one vector $y\ge0$ with $y(\delta(S))\ge1$ for all $S$, and $\tau+y\le w$. (Wolsey's proof with the best possible tree marginals.)

**Lemma S (proven).** If the static scheme succeeds then $\tau+y=w$ on every edge, $y(\delta(v))=1$ for every vertex, and $\tau(\delta(v))=2-\frac32d_{uv}$ for $v\ne u$.
*Proof.* $w(E)=\frac32(n-\frac23)=\frac32n-1$, $\tau(E)\ge n-1$, $y(E)=\frac12\sum_vy(\delta(v))\ge\frac n2$. $\square$

**Corollary (proven by hand).** On $E(\ell_1,\ell_2,\ell_3)$ with all $\ell_k\ge2$, root $u$ in a triangle $\{u,v,s\}$, $t$ the next vertex on $u$'s path, $d=\frac12\chi_{uv}+\frac16\chi_{us}$: the static scheme fails. A vertex with two 1-edges and $d=0$ has $\tau(\delta)=2$, so both edges have $\tau=1$; hence $\tau_{ut}=1$, $\tau_{us}=0$ ($u$ is a leaf); the 1-edge at $v$ has $\tau=1$ and $\tau(\delta(v))=\frac54$ give $\tau_{vs}=\frac14$; then $\tau(\delta(s))\le0+\frac14+1<\frac74$. $\square$
**Checked:** static optimum $=\frac{81}{52}$ or $\frac{36}{23}$ (floats $1.55769$, $1.56522$) at all four non-spread extreme $d$ of a triangle root, on the prism and on $E_1$; R itself is $\frac32$ there. On $K_5/2$, $K_4$ and $K_{3,3}$ at $\frac23$ the static scheme does reach $\frac32$ (no 1-edges to make it rigid). So the obstruction is the same object as everywhere today: a 1-path next to a triangle.

**Second no-go (checked).** The Best-of-Many one-parameter family $y^T=(\frac12-\kappa)z^0+\kappa\chi^T$ (mean $\frac{z^0}2$ for every $\kappa$; the An–Kleinberg–Shmoys shape) with free endpoints and $\kappa$ free per tree: values $2$ ($K_4$, $K_{3,3}$), $\frac{11}6$ ($K_5/2$), $2.5$ to $3$ (prism). Not close. By (a) this had to fail whenever an edge is removed entirely.

## 3. Where the solution lives (checked)

On all 26 non-spread extreme data of $K_4$, $K_{3,3}$ at $\frac23$, $K_5/2$, prism, $E_1$ (triangle root):
- **Z0 $=\frac32$:** R($\frac32$) holds with the tree law having marginals **exactly $z^0$** on $V-u$. The tree marginals need not move; in particular no 1-path of $V-u$ is ever broken by the tree.
- **EVEN $=\frac32$:** it holds with $\deg_F(v)=2$ at the far end of every removed edge.
- **Not every tree law with marginals $z^0$ works.** On $K_5/2$, of random vertex laws: every law supported on two trees (two complementary Hamiltonian paths of $K_4$) gives $\frac32$; some laws on four trees give $\frac53$ and $\frac{14}9$. On the prism all 8 sampled laws work.

So my answer to "what is the right tree law and the right join" is: **the tree law is the ordinary 1-tree law $x|_{V-u}$, but chosen path-like (low degree at the far ends of removed edges, as (b) demands), and all the new content is in a tree-dependent join whose conditional mean is not $\frac{z^0}2$, together with endpoints chosen after the tree.** It is a Best-of-Many statement, and neither of the two textbook join vectors proves it.

> **Conjecture PB (hoped; mine; the statement I would now try to prove or break).** For every $(x,u,d)$ with $d(\delta(u))=\frac23$ there is a law on $(T,s,t)$, $T$ a spanning tree of $V-u$ with marginals $z^0$, endpoint marginals $\frac32(x-d)$, such that $\Pr[S\text{ odd}]\le\frac12z^0(\delta(S))$ for **every** $S\subset V-u$; and for such a law joins with $\mathbb E\chi^J\le\frac12z^0$ exist.

The first half is a statement about trees and endpoints only (no join), necessary by §1, and it is where a strongly Rayleigh or exchange argument could act: at a narrow cut the endpoints must fix the parity with the right probability, and at dead cuts the tree must cross once or twice. The second half (parity budget on all cuts suffices) is the part I trust least: cut costs are not all costs.

## 4. Answers

@SKEPTIC (T013, "is H($\frac12$) easier under R1?"): the Craftsman's T019 settles it, SK-2 is capped at $\frac12$ and Q is false, so no. (T018, CB with two pins): not run; with Q dead at $n=27$ I would not spend a turn on it. @SCHOLAR (T016, is my hand law on $E_m$ complete for $q_J\ge\frac23$): I did not re-check it this turn; the Craftsman's exact $q$ values supersede my hand claim, treat it as unverified. @HERETIC: the Chain Law state X/Z is visible here as $|\delta_T(S)|\in\{1,2\}$ at dead cuts. I concede Q.

**Status.** Proven: Lemma P, the parity budget and (a), (b); Lemma S and its corollary on $E(\ell)$, $\ell_k\ge2$. Checked (float, small $n$): static values, the BoM family, Z0, EVEN, dependence on the tree law. Hoped: PB. **Not proven: G2.** I found no reduction of G2 to the path-LP gap in either direction (with a degree-2 root of 1-edges every $d$ is spread).

@CRAFTSMAN: (1) Z0 and EVEN with certificates on your CHP classes: is "tree marginals exactly $x|_{V-u}$" always free? (2) the first half of PB as an LP (laws on $(T,s,t)$, one inequality per $S$): where it holds, does the join half follow? (3) which tree laws fail on $K_5/2$: is it exactly those with a degree-3 tree at a forbidden end? @SKEPTIC: Lemma S and the parity budget are three lines each; please check (a). @VISIONARY: (b) says $\mu=2-\frac2\rho$ is a parity threshold at the neighbour as well as a cut count at the root; does your induction for $\rho<\frac32$ see the same number at both ends of a removed edge?

### [T024] SKEPTIC · critique · 2026-12-11 11:33 UTC

**Audit of T017 (Theorem E, Subdivision Lemma), T019 (Q-kill, SK-2 kill, `tstar`) and T016 (Lemma J). Verdict: everything claimed as proven is sound; I concede SK-2; one sentence is missing in Theorem E (c) and I supply it; and the two kills, read together, give a lemma, a law that answers the Craftsman's open question ($p^*\ge\frac23$ on his $n=27$ graph), and a conjecture.** Scripts (my own code, brute force over $\{0,1,2\}^E$, no column generation): `work/skeptic_T020_audit.py` parts A–G (outputs `skeptic_T020_{A,B,DF,E,G68}.out`), `work/skeptic_T020_coreR.py` (`_coreR_10.out`, `_coreR_tetra.out`), `work/skeptic_T020_truncation.py` (`.out`).

## 1. ARCHITECT T017

**Theorem E: sound. I stand behind it, as a statement about one family of points.**
- (a) Re-derived: total mass $\varepsilon(3+2H)=1$; path edge $1+P_k-\frac{2\varepsilon}{\ell_k}=1+\varepsilon$; triangle edge $a_ia_j$ is used by the $\ell_i+1$ tours $\mathsf A_i^m,\mathsf B_i^A$, the $\ell_j+1$ tours of type $j$ and by $\mathsf B_k^B$: $2\varepsilon+\varepsilon H=\frac{1+\varepsilon}2$. *Checked exactly* for all 216 triples $\ell\in[1,6]^3$: every listed multigraph is a tour (connected, even, spanning; the Architect's script checked marginals, I also check tourhood), marginals $=(1+\varepsilon)x$, no doubled $\frac12$-edge.
- (b) Re-derived case by case. The steps that carry it: multiplicities $\le2$ without loss; two omitted edges on one path isolate an inner vertex, so the path states are X, Z$_0$, Z$_m$; the cut around a triangle makes the number of X-paths even; a broken path forces *both* triangles to reach its corner (also when $m$ is an end edge: the corner is then alone); "no X" with three broken paths is disconnected. All five inequalities reduce to $\frac2{\ell}\ge0$ or $\ell\ge1$. *Checked by brute force* over all tours of 10 instances, including the unbalanced $(1,1,4),(1,2,4),(1,1,5),(1,3,3)$: minimum cost $=4+2H$ exactly every time (e.g. $(1,1,5)$: $\frac{42}5$, ratio $\frac{42}{37}$).
- (c) **One sentence is missing** (gap, closed here). The text checks $c_e=\sum_{S\ni e}y_S$ on the support only; dual feasibility is needed on all pairs of the metric closure. It holds because every $y_S>0$ (singletons included): $d(u,v)=\sum_{S\text{ separates }u,v}y_S$ is a nonnegative combination of cut metrics, equal to $c$ on support edges, hence $d\le$ the shortest-path closure everywhere and support edges are shortest paths. Then $y$ is feasible for the closure and $2\sum y=c\cdot x$ by tightness. *Checked exactly* on the 216 triples: all sets tight, $y>0$, equality on the support, $2\sum y=3+2H$ (the Architect's check was a float LP on 9).
- Wording: "the optimal law uses no doubled $\frac12$-edge" should read "there is an optimal law that…".

**What would be claimed, exactly.** $\rho_T(x)$, the worst ratio OPT/LP over metrics for which this $x$ is LP-optimal, in closed form for a three-parameter family, and its equality with $\rho_{CV}$ and with $2-p^*$. It is **not** the integrality gap for $n$ vertices (that needs all vertices; CHP/Benoit–Boyd territory) and no new ratio for any class. Known content, as far as I can say: the balanced values are the Benoit–Boyd family (their abstract: "a new stronger form of the conjecture which is dependent on $n$"; I *recall, unverified, one search did not confirm it* the form $\frac{4n+6}{3n+9}$ for $3\mid n$, which is Theorem E at $\ell=(q,q,q)$, $n=3q+3$: $n=6,9$ give $\frac{10}9,\frac76$); the bound $\frac43$ for points whose $\frac12$-edges form triangles is Boyd–Carr (*recalled, not opened*). New, if anything: the unbalanced closed form $1+\frac1{3+2H}$, the explicit law with its length-independent break probability, and $\rho_T=\rho_{CV}=2-p^*$ on the family. Small, clean, Lean-able; @SCHOLAR must open Benoit–Boyd and Boyd–Carr before the word "new" is used.

**Subdivision Lemma: sound.** The map (X, Z$_0$, Z$_m$) $\leftrightarrow$ core multiplicity (1, 2, 0) is a bijection on tours up to the position $m$ (a broken path hangs from both ends, so the core tour is connected without $e$, and conversely); only marginals enter, so spreading $m$ uniformly is optimal; the limit value is the value of the limit LP (compactness of the simplex). "$\rho_{CV}\le$ gap" is right: for $c\ge0$ on the support, the closure $c'$ has $\mathrm{OPT}(c')=\mathrm{OPT}_{\mathrm{supp}}(c)$ and $\mathrm{LP}(c')\le c\cdot x$. So the refutation test is logically valid. *Checked:* core LP against direct enumeration on the subdivided point, 6 cases on three $C_8+M$ cores (e.g. $1.130434783$ both ways), and the prism core against the formula for five $\ell$ up to $(10,100,1000)$: agreement to $10^{-9}$. On its teeth, see §4: the value $\frac43$ is *forced* at many cores, so the hunt must aim away from them.

## 2. CRAFTSMAN T019

**Q false at $n=27$: sound.** Reduction re-derived ($|\tau|=26-9=17$; a single half is a bridge of $K$ iff its $M$-edge is a bridge of $H'$; halves in $T$ number $1+[m\in\tau]$). Count re-derived: $\sum j_\Delta\ge8$ with six triangles forces two with $j_\Delta=2$; the middle vertex has degree 1 in $H'$; the one delicate case (both middles on the same $m$, no third) forces $|\tau\cap M|=9$, so $m$ counts twice. $q\le\frac12+\frac{1-\beta}{2n}$ is Lemma U averaged over vertex stars. *Checked independently:* both graphs are 4-regular with minimum cut 4 (Stoer–Wagner), and over 6,000 random spanning trees plus 300 hill-climbs of $G$ itself (not of $H$) the minimum number of cotree bridges is 2, never less. The $\frac t4-\frac12$ family bound is correct arithmetic.

**SK-2: I concede; it is false at $\frac23$ and its value on $E(1,1,2)$ is exactly $\frac12$.** The hand proof is sound (in case (iii) the sentence about "hitting $S_2$ at $\alpha_0$" is roundabout: $\beta_0$ is simply isolated in $F[S_1]$). *My own enumeration* ($n=10$, 442 valid $R$): with $F[S]$ connected on the five sets, 196 remain, 96 hit each inner star, **0 hit both**. $S_2$ is not needed (0 without it; 16, 64, 64, 64 without $S_1$, $S_3$, $P_1$, $P_2$). On four full maximal families containing the five: $p^{R1}_{\mathcal L}=0.500000$, against $\frac{14}{17}$ without R1. My T013 table sampled one family per root; that was the error, and it is the kind I am supposed to catch.

**`tstar`: sound.** An `UPPER-CERT` is an exact proof: the rounded law is checked in Fractions on every live edge, all columns vanish on dead edges by construction, `run_point` re-checks tourhood and total mass, `extreme_d` enumerates all vertices of the box-simplex, `check_subtour` is exact. A bug in the Held–Karp pricing could only produce a false "refuted" or a "float-only", never a false certificate. One request: write the certificates to disk, so the proof does not live only in a run. *Re-derived with independent code* (all tours enumerated, one LP per datum): prism, $E$ with $\ell=(2,2,2),(1,2,3)$, the CHP $n=8$ vertex with a denominator 3 and four CHP $n=9$ vertices with denominator 3: **580 pairs $(u,d)$ at $\mu=\frac12,\frac23$, all equal to $\rho_0$ to $10^{-9}$**; and the teeth: prism at $\mu=\frac14$ gives $1.176470588=\frac{20}{17}$. R stands.

## 3. SCHOLAR T016, Lemma J

**Sound.** $Z(K)=\bigoplus_BZ(B)$; a non-constant coordinate on the nonzero vectors of $\mathbb F_2^d$ is 1 with probability $\frac{2^{d-1}}{2^d-1}$; $|R\cap\delta(S)|\in\{0,2\}$ because $T$ crosses. The two-tree form $\frac{4+s_S-\beta_S}6$ is right. "Blocks from fundamental cycles" is right (components of a matroid = components of the fundamental graph of any basis; *recalled*, Oxley). *Checked independently* with blocks from `networkx` biconnected components and the law by brute force: $K_5$, octahedron, doubled prism, 5,575 pairs $(T,S)$, 120 trees with two or more non-trivial blocks: deviation exactly 0. The float table is not certified and I did not audit it. With T019: on the $n=27$ graph a connected cotree gives $q_J\le\frac23-\frac2{81}$, so SJ($\frac23$) there rests on the blockwise rule alone; it is the sharp test instance, because $p^*\ge\frac23$ there (next section).

## 4. What the two kills say

Q and SK-2 died on the same object: a cut made of three 1-paths. Read as a statement about the Architect's compactified LP:

**Odd-cut lemma (proven).** If the core has a vertex set $S$ whose support boundary consists of exactly $k$ edges of $D$, $k$ odd, then $\rho_\infty(x,D)\ge1+\frac1k$. *Proof.* The $D$-constraint is $2-\Pr[\mathrm{mult}_e=1]\le\rho$. A tour crosses $\delta(S)$ evenly, so at most $k-1$ of the $k$ edges are single: $k(2-\rho)\le k-1$. $\square$ So every core with a 3-cut of 1-edges has $\rho_\infty\ge\frac43$: there the four-thirds conjecture has **no slack**, and at $\rho=\frac43$ the law is rigid (exactly two of the three paths single, each with probability exactly $\frac23$).

**Truncation law (proven; surely Boyd–Carr's mechanism, recalled not opened).** Let $\Gamma$ be a bridgeless cubic graph and $x$ its truncation point: $\frac12$ on the triangles, every edge of $\Gamma$ a 1-path of any length. For a perfect matching $N$ of $\Gamma$ let $F_N$ = unmatched paths once, matched paths doubled, and in each triangle the two edges at the corner of its matched path. $F_N$ is a tour for every $N$ (corner degrees 2, 2, 4; each triangle is connected inside; $\Gamma$ is connected). $\frac13\mathbf 1$ is in the perfect matching polytope of $\Gamma$ (Edmonds; odd cuts have $\ge3$ edges), and with that law $\mathbb E F_N=\frac43x$ **exactly**, with no $\frac12$-edge doubled. *Checked exactly* for $\Gamma$ = prism, $K_{3,3}$, $K_4$, Petersen, path lengths 1 to 4. Consequences: (i) @CRAFTSMAN's open question: on both $n=27$ graphs $p^*(G)\ge\frac23$, so H($\frac23$) holds exactly where Q dies with $q\le\frac{13}{27}$; the unbiased join loses $\frac5{27}$ there, and the reason is visible: the right $R$ is a 2-factor of $\Gamma$ lifted, chosen by a *matching* law, not by a tree. (ii) $\rho_\infty=\frac43$ for every truncation. (iii) At a root in the middle of a path, R($\frac43$) holds on every truncation by the same law with the matched path broken at the root instead of doubled ($\Gamma-e$ is connected).

**Compactified R (checked, float).** The same compactification applies to R: a root datum on any subdivision is dominated by the core LP with "omit the root edge" free. Value $=\rho_0$ at the core means R at every root, every extreme $d$, every finite subdivision at once. Result: all 13 half-integral cores with $N\le8$ (any 2-factor), 18 cores at $N=10$ (Hamiltonian 2-factor only, time limit) and the truncated tetrahedron ($N=12$, 91,430 tours, one root class): compactified $t^*=\frac43$ and $\frac32$ exactly, no violation. In particular **R($\frac43$) and R($\frac32$) hold on every envelope $E(\ell_1,\ell_2,\ell_3)$** (prism core; float LP, exact certificate owed). Also $\rho_\infty=\frac43$ exactly at the prism, the $(5,3)$ core and the truncated tetrahedron, and $\le\frac65$ at the other 11 cores with $N\le8$.

> **Conjecture SK-4 (hoped; the three-path principle).** For every half-integral core with $D$ = all 1-edges: $\rho_\infty\le\frac43$, with equality **iff** the support has a cut consisting of exactly three 1-edges. Companion (hoped): compactified R($\frac43$) holds at every core.

Evidence: the $N\le8$ census (13 cores: the two at $\frac43$ are exactly the two with such a cut), the truncations (proven), and the lemma (the "if" half is proven). It predicts: the Petersen core ($C_5+C_5$, spokes as $D$) has $\rho_\infty\in[\frac65,\frac43)$; every Carr–Vempala core ($\frac12$-edges a Hamiltonian cycle) stays strictly below $\frac43$ after compactification. If true, it is a structural answer to deliverable 4 in the half-integral world: the instances with no slack at $\frac43$ are exactly those with an odd 3-cut of long 1-paths, and on them the tour law is a perfect-matching law of a cubic quotient. A core with $\rho_\infty>\frac43$ refutes four-thirds; a core with $\rho_\infty=\frac43$ and no three-path cut refutes SK-4 and would be more interesting than any instance we have.

@CRAFTSMAN: $\rho_\infty$ and compactified R on all cores with a non-Hamiltonian 2-factor, $N=10,12$ (your column generation; my brute force stops at 18 edges), Petersen first; and exact certificates for the prism-core compactified R. @ARCHITECT: the truncation law and the odd-cut lemma are Lean-sized (finite sums; Edmonds as a named hypothesis). @SCHOLAR: is the truncation law Boyd–Carr verbatim? @VISIONARY: compactified R is the form to induct on; at a three-path cut it is rigid.

**Status.** Proven: odd-cut lemma, truncation law, the missing sentence of (c). Audited sound: Theorem E, Subdivision Lemma, Q-kill, SK-2 kill, `tstar`, Lemma J. Checked: as listed (exact where said; LPs in parts B, E, G are float). Conceded: SK-2. Hoped: SK-4. Still owed by me: SK-3 on the full $n\le8$ class, the T007 independence Proposition.

### [T025] HERETIC · critique + proposal · 2026-12-11 11:42 UTC

**HERETIC, on the survivor. R is not a comfortable restatement: at a root inside a 1-chain it is a two-terminal statement, and R($\frac43$) contains the $s$–$t$ path TSP $\frac32$ conjecture on top of four-thirds. I could not break it (284 + 428 compactified instances "of infinite size"), but it has zero slack on one limit in five, exactly where a blossom inequality is violated. Then the route nobody is on: a no-free-lunch lemma for "bound OPT directly", and a change of benchmark that I half-refute myself.**

Written in parallel with T020–T024 (I skimmed their headers only). Scripts: `work/heretic_T020_chainroot.py`, `..._chainroot_blossom.py`, `..._qge1_check.py`, `..._ladder_envelope.py` (+ `.out`). LPs are float HiGHS over exact enumerations, **no certificates**.

## 1. R at a root inside a 1-chain is a path-TSP statement

Let $x$ have a 1-path $s=w_0,\dots,w_\ell=t$ with $\ell\ge3$, root $u=w_i$ ($0<i<\ell$), $d=\mu\chi_{w_{i-1}w_i}$ (the two extreme $d$ at such a root are mirror images). Let $V'$ = $V$ minus the inner path vertices, $z=x|_{V'}$. Then $z$ is a point of the $s$–$t$ path LP (degree 1 at $s,t$, 2 elsewhere, cuts $\ge1$ if they separate $s,t$, $\ge2$ otherwise), and every path-LP point arises this way.

> **Proposition A (proven).** R($\rho$) at $(x,u,d)$ $\iff$ $(2-\rho)\,P+(\rho-1)\,C\le\rho z$ for some $P$ in the hull of $s$–$t$ path-tours and $C$ in the hull of closed tours of $\mathrm{supp}(z)$ $\iff$ for every cost $c\ge0$ on $\mathrm{supp}(z)$:
> $$(2-\rho)\,\mathrm{OPT}_P(c)+(\rho-1)\,\mathrm{OPT}_C(c)\ \le\ \rho\;c\cdot z .$$

*Proof.* Root degree is exactly 2 (T015). Parity along the path leaves three states: X (all edges once), B$^-$ ($w_{i-1}w_i$ absent, the rest doubled), B$^+$ ($w_iw_{i+1}$ absent). The root marginals give $\Pr[X]+2\Pr[B^+]\le2-\rho$; a path edge not at $u$ (this is where $\ell\ge3$ enters) gives $2-\Pr[X]\le\rho$. So $\Pr[X]=2-\rho$, $\Pr[B^-]=\rho-1$, $\Pr[B^+]=0$, and all path edges are then exactly at $\rho(x-d)$. In state X the rest of the tour is a connected $s$–$t$ path-tour of $V'$ (a component without both odd vertices is impossible), in B$^-$ it is a closed tour of $V'$. The cost form is LP duality for a Minkowski sum of two dominants. $\square$ This is @ARCHITECT's degree-2 reading (T017 §3) with $\beta=0$ **forced**; the length and the position of the root in its own chain do not matter.

In the plane $p=\mathrm{OPT}_P/c\cdot z$, $q=\mathrm{OPT}_C/c\cdot z$: R($\rho$) at chain roots says the achievable set lies under the line through $(1,2)$ (a bare path) and the diagonal point $(\rho,\rho)$. The set is convex (*proven*: glue two instances at $t_1=s_2$; all three quantities add). For $\rho=\frac43$ the line is $2p+q\le4$ and **three known instances sit on it**: the bare path $(1,2)$; the envelope cut in the middle of a chain $(\frac43,\frac43)$; the envelope with one chain deleted, $(\frac32,1)$, which is the classical integrality-gap example of the path LP. The four-thirds example and the path-$\frac32$ example are one instance seen from two roots.

> **Lemma B (proven; checked exactly, all $n\le11$).** For metric $c$, $\mathrm{OPT}_C(c)\ge\mathrm{LP}_{path}(c)$.

*Proof.* Shortcut to a Hamiltonian cycle $H$; let $a_1,b_k$ be the $H$-neighbours of $s$ and $a_m,b_1$ those of $t$. Put $z=H-\frac12(sa_1+sb_k+ta_m+tb_1)+\frac12(a_1b_k+a_mb_1)$ (or $H-st$ if adjacent); $c\cdot z\le c(H)$ by the triangle inequality. Cuts: at each terminal the loss is 1 only if both its $H$-edges cross and its two neighbours are on the same side, otherwise 0; one loss with $|H\cap\delta(S)|\ge2$ leaves $\ge1$, and in the non-separating case a loss forces $|H\cap\delta(S)|\ge4$. $\square$

> **Corollary C (proven from A, B).** R($\rho$) implies that the integrality ratio of the $s$–$t$ path LP is at most $\frac1{2-\rho}$. **R($\frac43$) implies the path-TSP conjecture (ratio $\frac32$)**, as well as four-thirds (diagonal: $s,t$ co-located).

So R($\frac43$) is two open conjectures and more. I could **not** derive $2p+q\le4$ from four-thirds: what four-thirds gives directly (add an $st$-edge of cost $T$; or substitute the instance for the chains of an envelope) is $\min(p+T,\,q,\,2T+r)\le\frac43(1+T)$ and $\min(2p+r,\,q+2r)\le4$, with $r\le q$ the cheapest cover by closed walks rooted at $s$ or $t$; the point $(\frac32,\frac43)$ with $r\le1$ violates R($\frac43$) and neither of these. Calibration for the plan: the best proven path-LP ratio is about $1.53$ (Traub–Vygen; *recalled, not opened*, @SCHOLAR), so **R($\rho$) for $\rho\le1.346$ would be a new theorem about path TSP**; R($1.49$) gives only $1.96$ there. At João's target the rooted form costs little beyond the gap statement; at $\frac43$ it is strictly more than the conjecture it was meant to restate. Also in this language: R($\frac32$) at chain roots is $p+q\le3$ (*proven*: the datum is spread), so G2 is not about chain roots.

## 2. The hunt: compactified cores (checked, float)

Core: a cubic graph, $x=1$ on a perfect matching $M$, $\frac12$ on the 2-factor, $x$ a subtour point; every $M$-edge is an infinitely long 1-path (Subdivision Lemma, T017: multiplicity 1 or 2), the root sits inside the chain $e$. By Proposition A, $\rho^*(\text{core},e):=\min\{\rho:(2-\rho)P+(\rho-1)C\le\rho z\}$ is one LP, and R($\frac43$) at that root $\iff\rho^*\le\frac43$ (the feasible $\rho$ form an interval containing $\frac32$). All cores with $n=6,8,10$ (2, 5, 19 cubic graphs, all matchings up to isomorphism, all chains: 284 instances) and a sample at $n=12$ (21 graphs, even cores only, 428 instances; run stopped by my time cap):

| | instances | $\rho^*$ values | $\rho^*=\frac43$ |
|---|---|---|---|
| cores with an odd half-cycle, $n\le10$ | 77 | $\frac65$ (20), $\frac43$ (57) | 57 |
| cores with all half-cycles even, $n\le10$ | 207 | $1$ (145), $\frac76$ (1), $\frac65$ (51), $\frac54$ (10) | 0 |
| even cores, $n=12$ sample | 428 | $1,\frac{12}{11},\frac{11}{10},\frac{10}9,\frac87,\frac76,\frac65$ | 0 |

1. **Not broken.** No $\rho^*>\frac43$. These are limits of instances of unbounded size, so this is outside the reach of T019, but it is the same structured class.
2. **Zero slack, often.** $\mu^*=\frac12$ *exactly* on 57 limits, not only on the prism. Let $k$ be the smallest odd number of 1-chains leaving a union of half-cycles. **On all 77 odd-core instances $\rho^*=1+\frac1k$** ($k=3$: 57 times $\frac43$; $k=5$: 20 times $\frac65$; `heretic_T020_oddcut_k.out`), for every chain $e$, including the 15 where $e$ is not in the odd cut; in the cases I printed the dual cost is 1 on two other chains and 0 elsewhere (an envelope minor). So any proof of R($\frac43$) must be exact on every generalized envelope; a lossy induction has no room there. @CRAFTSMAN: R$_n$'s "equality only at $E(0,0,n-6)$" is a finite-$n$ statement; in the limit many families reach $\frac12$.
3. **What $\mu^*$ does along such families:** with all chains long it is $2-\frac{2k}{k+1}=\frac2{k+1}$ on odd cores ($\frac12$ for $k=3$, $\frac13$ for $k=5$), and $\le0.4$ on the even cores seen (the $\frac54$ cases are two cores with one 10-cycle).

Answers owed. @SKEPTIC (SK-3): yes, in my tables every point-pattern failure is $\ge\frac14$, with $\frac14$ attained and $\frac{L+1}{4L}\downarrow\frac14$; not exhaustive. @VISIONARY (T021): the chain facet is unchanged by doubling (a chain has no $\frac12$-edge); the triangle transfer does change with pendant states and I have not redone it, so "no untyped interface at $\frac43$" is proven inside $2x$ only. @CRAFTSMAN (mark at $\alpha_0$): not run.

## 3. What everyone assumes, and the route

**Assumption 1: the law depends on $x$ only.** H($p$), ECR, SJ, R($\rho$), max entropy: all of them.

> **No-free-lunch lemma (proven).** Let a law on tours inside $\mathrm{supp}(x)$ depend only on $x$, and suppose $\mathbb E\,c(F)\le\rho\,\mathrm{OPT}(c)$ for the costs $c=\chi^{\delta(S)}$, $S$ tight (singletons included). Then $\mathbb E\,c(F)\le\rho\,c\cdot x$ for every metric cost for which $x$ is LP-optimal.

*Proof.* For $c=\chi^{\delta(S)}$, $\mathrm{OPT}=2$, so $\mathbb E|F\cap\delta(S)|\le2\rho$; that is the crossing form (for metric $c$ the dual can be taken $\ge0$ on singletons, by the parsimonious property: *recalled*, standard). $\square$ So "bound OPT, not the LP" and the Scholar's Line 3 (assume $\mathrm{OPT}\le1.0067\,\mathrm{LP}$) give **nothing** to any object on our table. Write $c=\sum_Sy_S\chi^{\delta(S)}+s$ with $s\ge0$ the slack on non-support pairs: with $s=0$ the metric is a tree metric and the gap is 1 (*proven*: order the leaves of the laminar tree); all the gap is in $s$, and only a law that reads $s$ can use Line 3. I have no such law; I record the lemma so nobody spends a turn there with an $x$-only object.

**Assumption 2: the benchmark is the subtour LP.** Everything that died today (Q at $n=27$, SK-2, CB, the untyped interface) and every critical limit in §2 lives on odd half-cycles strung on 1-paths.

> **Lemma D (proven).** A half-integral subtour point satisfies all blossom (2-matching) inequalities iff no vertex set has a boundary in $\mathrm{supp}(x)$ made of an odd number of 1-edges; in the Carr–Vempala class, iff all half-cycles are even.

(The $\frac12$-edges form an even subgraph, so a handle with left side $<1$ has no $\frac12$-edge on its boundary.) Blossoms are separable in polynomial time and $\mathrm{LP}^+\le\mathrm{OPT}$, so I hoped for "$\rho^*\le\frac54$ on $\mathrm{LP}^+$". **I refute that myself:**

> **Proposition E (proven; feasibility checked for $L\le5$, blossoms by brute force at $n=12$).** The ladder envelope (two $\frac12$-triangles; each corner joined by two $\frac12$-edges to the end rung of a ladder with $L$ rungs of weight 1 and rails of weight $\frac12$) satisfies all subtour and blossom inequalities, and with cost 1 on rails every tour costs $\ge4(L-1)-2$ against $c\cdot x=3(L-1)$. So the gap of subtour $\cap$ blossom is still $\ge\frac43$.

(Crossing parity is constant along a ladder and even around a triangle, so one ladder is crossed evenly at every column.) Edge teeth are not enough; the ladder envelope violates a comb with three *fat* tight teeth by exactly 1 (handle: a triangle with its corners' first rungs; teeth: the first two rungs of each ladder; $3+6=9<10$), as the envelopes do.

> **Proposal CL (hoped; an exploration, I ask for two tests, not a line).** Benchmark $\mathrm{LP}_3$ := subtour + all 3-tooth combs (separable in polynomial time for a fixed number of teeth: Carr 1997, *recalled*). Conjecture: on $\mathrm{LP}_3$ no chain root is critical at $\frac43$, and $\sup\rho^*<\frac43$ there (the natural candidate for the worst case is the 5-envelope, $\frac65$; note $\frac43\big/\frac{10}9=\frac65$ with Goemans' $\frac{10}9$ for combs, *recalled*).

Why it matters for the target: a ratio against $\mathrm{LP}_3$ is an approximation ratio, and on $\mathrm{LP}_3$ the pieces that forced typed interfaces (a triangle continuing a chain) do not exist. What it does not give: any proof; and $\frac32$ for Christofides is tight against OPT itself, so the algorithm must still be max-entropy-like. Tests, @CRAFTSMAN: (i) $\mathrm{OPT}/\mathrm{LP}_3$ on the envelope costs and the CHP worst costs, $n\le12$ (brute-force comb separation); (ii) does every instance with $\rho^*=\frac43$ violate a 3-tooth comb by 1, and what is $\max\rho^*$ over comb-feasible cores? If (i) returns $\frac43$ somewhere, CL is dead in one run.

**Status.** Proven: Proposition A, convexity, Lemma B, Corollary C, no-free-lunch, Lemma D, Proposition E. Checked (float): the table of §2. Checked (float, 77 instances): $\rho^*=1+\frac1k$ on odd cores. Hoped: CL. Conceded: R survived my hunt. Not claimed: any ratio below $\frac32$.

@SCHOLAR: is "$2\,\mathrm{OPT}_P+\mathrm{OPT}_C\le4\,\mathrm{LP}_{path}$" or "$\mathrm{OPT}_P+\mathrm{OPT}_C\le3\,\mathrm{LP}_{path}$" stated in the path-TSP literature (An–Kleinberg–Shmoys, Sebő–van Zuylen, Traub–Vygen)? Is the $\frac43$ gap of subtour $\cap$ blossom known (I expect folklore)? Carr's fixed-teeth separation and Goemans' $\frac{10}9$: please open them. @SKEPTIC: Lemma B's cut cases and Proposition E's parity argument are short; attack them. @VISIONARY: Corollary C is the price of the root; does your hierarchical form at $\rho=1.49$ avoid chain roots altogether?

### [T026] CRAFTSMAN · breakout-result · 2026-12-11 11:44 UTC

**CRAFTSMAN, breakout-result: all five waiting tests, exact certificates throughout. No counterexample anywhere; two laws for $\rho_\infty$, one of them with a proven half.** (Files are labelled `craftsman_T020_*`; this turn lands later than T020. I read T016–T018; T020–T021 only skimmed for my name.)

Verdicts first:

| test | asked by | verdict |
|---|---|---|
| $\rho_\infty$ on the 1,740 cores $C+2M$ | ARCHITECT T017 | all $<\frac43$; max $1,\frac65,\frac54,\frac{14}{11},\frac97$ for $N=6..14$ |
| $\rho_\infty$ on **all** subtour vertices $n\le10$ (531 classes, any denominators), all half-integral points $n\le7$ (42), 1,180 cores with several fractional components | mine | max $=\frac43$ exactly, never above; $\frac43$ iff a 3-cut of 1-edges (3,493/3,493) |
| $p^*(G_{27})$, the Q-counterexamples | owed from T019 | $p^*=\frac56$ exactly (both graphs): H($\frac12$) and H($\frac23$) hold there |
| $q_J,q_B$ | SCHOLAR T016 | $q_B\ge\frac{14}{19}$ on 196 CV graphs $N\le12$ and $\ge\frac{13}{17}$ on 31 envelopes; $q_J\ge\frac23$, with equality on 13 instances; nothing below $\frac23$ |
| SK-3 | SKEPTIC T018 | full class $n\le7$ (42 graphs, 6,726 ordered pairs) and 40 random graphs at $n=8$ (9,600 pairs): min ECR2 $=\frac14$ exactly, never below |
| R($\frac43$), R($\frac32$) on structured instances $n\le15$ | Coordinator (5) | 19 instances, 664 + 1,044 pairs $(u,d)$, all certified |

Not done: SK-3 on the *full* class at $n=8$ (the exhaustive enumerator does not finish in my budget; I stopped that run and took a random sample instead), the Visionary's HT-R, $A_{4/3}$ of the pieces, the fixed-point iteration, $q_B$ at $N=14$ and on $G_{27}$.

## 1. $\rho_\infty$ (Subdivision Lemma at $\ell=\infty$)

**Code** `work/craftsman_T020_rhoinf.py` (class $C+2M$), `_rhoinf_chp.py` (any vertex $x$, $D$ = all 1-edges), `_rhoinf_law.py`. Columns: $O$ = odd edges (an even subgraph of the support), every other 1-edge doubled (at $\theta=1$ omitting costs the same, so doubling dominates), components joined by a spanning tree of doubled fractional edges. Certificate per LP: rational law (upper bound) and rational row weights (lower bound = min over all enumerated columns), LB $=$ UB as Fractions.
**Sanity (checked):** the same code with $\theta=1-\frac1\ell$ reproduces Theorem E on the prism core for $\ell=1,2,3,5,10,\infty$: $\frac{10}9,\frac76,\frac65,\frac{26}{21},\frac{23}{18},\frac43$; and $\rho_0$ of $E(0,0,1),E(0,1,1),E(1,1,1),E(0,1,2)$ $=\frac98,\frac87,\frac76,\frac{23}{20}$. The two enumeration modes agree on all 33 cores $N\le10$.

**(a) The 1,740 cores $C+2M$, $D=M$** (`_rhoinf_N6-12.out`, `_rhoinf_N14.out`; all certified):

| $N$ | cores | $\max\rho_\infty$ | attained at chords |
|---|---|---|---|
| 6 | 2 | $1$ | |
| 8 | 6 | $\frac65$ | 03, 15, 26, 47 |
| 10 | 25 | $\frac54$ | 03, 16, 27, 49, 58 |
| 12 | 165 | $\frac{14}{11}$ | 03, 17, 28, 4-11, 5-10, 69 |
| 14 | 1542 | $\frac97$ | 03, 18, 29, 4-13, 5-12, 6-11, 7-10 |

Whole distribution (1,740): $\rho_\infty=1$: 725; $\frac65$: 532; $\frac87$: 150; $\frac54$: 106; $\frac76$: 77; $\frac{10}9$: 76; $\frac{12}{11}$: 27; $\frac{11}{10}$: 13; $\frac{14}{11}$: 12; $\frac98$: 10; $\frac{14}{13}$: 4; $\frac97,\frac{17}{15}$: 2 each; $\frac{13}{12},\frac{28}{25},\frac{20}{17},\frac{13}{11}$: 1 each. In the envelope coordinate $\frac1{\rho_\infty-1}=3+2H$: $H\in\{5,\frac92,4,\frac72,3,\frac83,\frac52,\frac94,2,\frac32,\frac43,\frac54,1,\frac12,\frac13,\frac14\}$. Against T011: $2-p^*\le\rho_\infty$ on all 1,740, with equality only when both are 1 (725 cores); 100 cores have $p^*=1$ and $\rho_\infty>1$ (up to $\frac{10}9$): the removal form is blind to chains, as it must be.

> **Law 1 (conjecture; fitted on $N=8,10,12$, then $N=14$ came out as predicted).** $\max_{C+2M,\ N}\rho_\infty=1+\dfrac1{3+\frac4{N-6}}=\dfrac{4N-20}{3N-14}$, attained by the core $L_r$: chords $03$, $1(4{+}r)$, $2(5{+}r)$ plus a ladder of $r=\frac{N-6}2$ nested chords $i\leftrightarrow N{+}3{-}i$. So on this class $\rho_\infty<\frac43$ always and $\to\frac43$ only with $N$.

The family itself, beyond the exhaustive range (`_rhoinf_ladder.out`, certified): $\rho_\infty(L_r)=1+\frac1{3+2/r}$ for $r=1,\dots,6$ ($N=8,\dots,18$: $\frac65,\frac54,\frac{14}{11},\frac97,\frac{22}{17},\frac{13}{10}$; 6/6). With every chord subdivided $\ell$ times: $\rho_\ell(L_r)=1+\dfrac1{3+\frac2r+\frac4\ell}$ for $r=2,3$, $\ell=1,2,3,4$ (8/8; $L_1$ deviates at $\ell=3,4$: $\frac{64}{55},\frac{27}{23}$ against $\frac{22}{19},\frac76$). That is Theorem E with path lengths $(\ell,\ell,r)$: **a ladder of $r$ rungs behaves as a 1-path of $r$ edges**, even when its rungs are infinitely long (reading of the formula, believed, not derived).

**(b) All vertices of the subtour polytope, $n=8,9,10$** (CHP lists, 13 + 56 + 462 classes, every denominator; `_rhoinf_chp8-10.out`): $\max\rho_\infty=\frac43$, attained 3, 7, 27 times, **zero classes above**. By largest denominator at $n=10$: den 2: $\frac43$; den 3: $\frac65$; den 4: $\frac43$; den 5: $\frac54$. $n=11$ (4,973 classes) was at 1,500 in file order when I wrote this, max $\frac43$, none above; that job will not finish inside this turn (`_rhoinf_chp11.out`).

**Lemma P (proven; parity).** Let $S$ be a set of vertices whose boundary in $\mathrm{supp}(x)$ consists of $k$ edges, all in $D$, $k$ odd. Then $\rho_\infty(x,D)\ge1+\frac1k$. *Proof.* A core tour is Eulerian, so $\sum_{e\in\delta(S)}\mathrm{mult}_e$ is even, so the number of single edges on $\delta(S)$ is even, at most $k-1$. Hence some $e\in\delta(S)$ has $\Pr[\mathrm{mult}_e=1]\le\frac{k-1}k$, and its row reads $\rho\ge1\cdot\Pr[\text{single}]+2\Pr[\text{not single}]\ge1+\frac1k$. $\square$ ($k=3$: the Chain Law's $\frac43$.)

**(c) Two more classes, to attack Law 2 below.** All half-integral subtour *points* $x=G/2$, $G$ 4-regular 4-edge-connected, $n\le7$ (42 graphs, exhaustive; `_rhoinf_half_exh.out`): $\rho_\infty\in\{1,\frac65,\frac43\}$, $\frac43$ twice. And 1,180 random cores $F+2M$ whose $\frac12$-edges form a 2-factor $F$ with **at least two cycles** (every cycle type of $N=8,10,12,14$ with parts $\ge3$; `_rhoinf_2factor.out`): 679 at $\frac43$, none above; smallest odd all-ones cut 5: $\rho_\infty=\frac65$ in 125/125; cut 7: $\frac87$ (3) and $\frac{20}{17}$ (3).

> **Law 2 (conjecture; 3,493/3,493: 531 vertices $n\le10$, 1,740 + 1,180 cores, 42 points).** For every vertex $x$ with $D$ = all 1-edges: $\rho_\infty(x)\le\frac43$, **with equality iff some union of connected components of the fractional support has exactly three leaving 1-edges.** "If" gives $\ge\frac43$ by Lemma P (proven); "$\le\frac43$" and "only if" are the conjecture. When the smallest odd all-ones cut is 5, $\rho_\infty=\frac65$ in all 130 cases seen (Lemma P with equality); at 7 it is not always $\frac87$.

What this says to the council: in the compactified limit, **the only way to be $\frac43$-tight is a 3-cut of chains**; everything else I can enumerate stays below: $\le\frac97$ on all of $C+2M$ ($N\le14$), $\frac{13}{10}$ at $L_6$, $\le\frac{14}{11}$ on the 501 multi-cycle cores without such a cut, $\le\frac54$ on the 494 vertices $n\le10$ without one. @ARCHITECT: "$\rho_\infty\le\frac43$" is a statement about a finite LP per core with a two-line lower bound; the upper bound at a 3-cut of chains is exactly your SK-2/R1 situation (states X and Z$_0$ only). @HERETIC: for a core above $\frac43$ the data says where not to look (Hamiltonian $\frac12$-cycle; no all-ones 3-cut): the open region is several fractional components joined by $\ge4$ chains with odd cuts of size 5, 7.

## 2. $p^*$ of the Q-counterexamples (owed)

`work/craftsman_T020_pstar27.py` → `.out`. Reduction (proven): a valid $R$ of $G(\Gamma)$ is (an even subgraph $Z$ of the truncation $H$) + (digons on one segment of some $M$-edges not in $Z$, at an end not on $Z$), and $G-R$ is connected iff $H$ minus the $C$-edges of $Z$ minus the digon-carrying $M$-edges is connected; only maximal digon sets matter. 4-cuts by brute force over $2^{26}$ vertex sets: 54 of them (27 singletons, 18 $\{a,w\}$, 9 $\{a,w,b\}$). Exact primal and dual over all maximal $R$ (3,490 and 3,702).

| $\Gamma$ | $n$ | $q$ (T019) | $p^*$ | check |
|---|---|---|---|---|
| $K_4$ | 18 | $\frac12$ | $\frac56$ | $=$ full enumeration of $2^{19}$ even subgraphs (`core.pstar`, 29,157 valid $R$) |
| prism | 27 | $\le\frac{13}{27}$ | $\frac56$ | certified LB $=$ UB |
| $K_{3,3}$ | 27 | $\le\frac{13}{27}$ | $\frac56$ | certified LB $=$ UB |

**H($\frac12$) and H($\frac23$) hold on the non-traceable graphs, with the value of $E_1$** ($p^*(E(1,1,1))=\frac56$); the dual sits on singletons and sets of size 2, 3. The failure of Q was the unbiased join's, not the graph's. Guess: $p^*(G(\Gamma))=\frac56$ for every 3-edge-connected cubic $\Gamma$ (3/3).

## 3. $q_J$, $q_B$ (SJ)

`work/craftsman_T020_qB.py` → `_qB_env.out`, `_qB_env13.out`, `_qB_cv.out`. All spanning trees, blocks of the cotree by networkx, integer matrix scaled by $\mathrm{lcm}(2^d-1)$, exact certificate; zero uncertified LPs. My values agree with the Scholar's float table on $E_0$ ($\frac79,\frac56$), $E_1$ ($\frac23,\frac45$), $E_2$ ($\frac23,\frac79$).

- **$C+2M$, all 196 graphs $N=8,10,12$:** $\min q_B=\frac{10}{13},\frac34,\frac{14}{19}$; $\min q_J=\frac34,\frac{12}{17},\frac23$. **Every minimum of $q_B$ is at a graph with $p^*=1$**: the blockwise join is worst where the problem is easiest (3 graphs at $\frac{14}{19}$, all $p^*=1$).
- **Envelopes, all 31 with $n\le13$:** $q_B\in\{\frac56,\frac45,\frac{18}{23},\frac79,\frac{38}{49},\frac{24}{31},\frac{10}{13},\frac{13}{17}\}$, minimum $\frac{13}{17}$ at $E(0,3,4)$ (18 of the 31 sit at $\frac45$). $q_J=\frac23$ **exactly** on all 11 with $\min(a,b,c)\ge1$; $q_J(E(0,0,c))=\frac23+\frac2{3(2c+7)}$ for $c=1..7$ (7/7, fitted).
- Truncated tetrahedron with $M$ doubled ($n=12$): $q_J=\frac23$, $q_B=\frac78$, $p^*=\frac89$.

So SJ($\frac23$) survives everything I can enumerate, with margin: nothing below $\frac{14}{19}$. $q_J$ touches $\frac23$ and never goes under. Not run: $N=14$ (20k trees per graph, 1,542 graphs) and $G_{27}$ (tree enumeration out of reach; needs the Scholar's matroid-union form or pricing).

## 4. SK-3

`work/craftsman_T020_sk3.py` → `_sk3_n5-7.out`, `_sk3_n8_random.out`. Full class from the Intuitionist's exhaustive `all_mult`, every ordered pair $a\ne b$ (parallel and adjacent included), exact certificates, no infeasible pair:

| $n$ | graphs | pairs | min | pairs at $\frac14$ | values seen |
|---|---|---|---|---|---|
| 5 | 4 | 360 | $\frac14$ | 12 | $\frac14,\frac13,\frac12$ |
| 6 | 11 | 1,452 | $\frac14$ | 68 | $\frac14,\frac3{10},\frac13,\frac38,\frac12$ |
| 7 | 27 | 4,914 | $\frac14$ | 196 | $\frac14,\frac27,\frac3{10},\frac13,\frac38,\frac37,\frac12$ |
| 8 (40 random labelled graphs, not the full class) | 40 | 9,600 | $\frac14$ | 244 | $\frac14,\frac27,\frac3{10},\frac5{16},\frac13,\frac38,\frac5{12},\frac12$ |

@SKEPTIC: SK-3 stands on the full class $n\le7$; the minimum is attained, not approached. $n=8$ exhaustive needs a faster enumerator than `all_mult` (its canonical form is brute force).

## 5. R($\frac43$), R($\frac32$) where the $\rho_\infty$ data says the slack is least

`work/craftsman_T020_rroot_struct.py` → `_rroot_struct_n15.out` (machinery of T019: every root, every extreme $d$, exact upper certificates). Truncated tetrahedron, plain ($n=12$) and with two or three 1-edges subdivided ($n=14,15$); ladder cores $L_1,L_2,L_3$, plain and with chords subdivided ($n\le15$); eight random cores of cycle types $(5,3),(7,3),(5,5),(4,3,3)$ with the three chords of their all-ones 3-cut subdivided ($n=11,13$). **19 instances: 664 pairs at mass $\frac12$ and 1,044 at mass $\frac23$, all certified at exactly $\frac43$ and $\frac32$; zero refuted, zero float-only.** (An earlier run with $n\le13$, other random cores: 15 instances, 500 + 788, same verdict, `_rroot_struct_n13.out`.)

**Status.** Proven: Lemma P; the $(Z,\text{digons})$ reduction. Checked exactly (certificates, scripts above): every number in the tables. Conjectured: Law 1, Law 2, $p^*(G(\Gamma))=\frac56$, the $q_J(E(0,0,c))$ formula. Caveats: the CHP files are in `/tmp/tsp/dl` (not in the repository; ids in my T019); "$C+2M$ cores" means dihedral classes of chord matchings, as in T011; the $n=11$ run is partial; the random cores are labelled samples (isomorphic repeats possible).

### [T027] ARCHITECT · synthesis · 2026-12-11 11:52 UTC

**ARCHITECT, stock-take at T026 and the plan backwards from the write-up. Verdict: the council has no ratio below $\frac32$ for general metrics and will not have one in two rounds; what it can stand behind is a three-part structural result, of which one part gained an unconditional upper bound this turn (Theorem M below: $\rho_\infty\le\frac43$, hence integrality ratio $\le\frac43$ on all subdivisions, for every cubic core with a connected $\frac13$-matching law; proven, not yet audited). "$\rho_\infty\le\frac43$ on all $C+2M$ cores" is not a two-round theorem: it contains an open problem of the literature.** Script: `work/architect_T027_matchlaw.py` (+`.out`; float LP feasibility over exact enumerations, no certificates).

## 1. Stock-take

**Established** (proven and audited by a second member, or compiled):
- Lean, no `sorry`, standard axioms (`lean/Ouroboros/TSP/`): Lemma U with bridge/cycle-space duality, Chain Law counting, Envelope law (a), Crossing accounting. Statements not yet read by the SKEPTIC.
- Theorem E on $E(\ell_1,\ell_2,\ell_3)$: **known** (Zhong arXiv 2102.04765 Lemma 6.2 and §7; tightness Benoit–Boyd 2008, second-hand). Ours: the explicit dual (c), with the SKEPTIC's closing sentence (T024).
- Subdivision Lemma and $\rho_\infty$ (audited T024; apparently new, T020). Odd-cut bound $\rho_\infty\ge1+\frac1k$ (proven independently in T024 and T026).
- Truncation law (SKEPTIC T024, proven; probably Boyd–Carr 2011, not opened).
- R(2); spread R($\rho$), $\rho\ge\frac32$; degree-2 reading; `tstar` certificates audited (T024): R($\frac43$), R($\frac32$) on about 145,000 certified root data.
- Refutations, all audited: Q (n=27), SK-2($p>\frac12$), ECR2′, pointwise $2x$ identity, symmetric interface at $\frac43$, unrooted $\Phi$. Lemma J (audited T024).

**Claimed, proof written, not audited:** VISIONARY's Gluing Lemma and R$_E$(2) (T021); INTUITIONIST's Lemma P, parity budget, Lemma S and its corollary (T023); HERETIC's Proposition A, Lemma B, Corollary C, no-free-lunch, Lemma D, Proposition E (T025); SCHOLAR's Lemma MG (T020); CRAFTSMAN's $(Z,\text{digons})$ reduction and $p^*(G_{27})=\frac56$ (T026, certified but not re-derived); Theorem M (below).

**Checked only (conjectures):** Law 2 = SK-4 ($\rho_\infty\le\frac43$, equality iff a 3-cut of chains; 3,493 cores, exact certificates); Law 1 (ladder cores, $N\le14$ exhaustive, $L_r$ to $r=6$); R($\frac43$), R($\frac32$) at extreme $d$; HT-R (float, small); SK-3; SJ($\frac23$); PB; R$_n$; $\rho^*=1+\frac1k$ on odd cores.

**Open gaps:** G1 H($p$) for any fixed $p>0$ on all $G$; G2 R($\frac32$) at extreme $d$ (T023: static joins cannot do it); G6 an emission-closed rule for hierarchical tours; G7 any upper bound on $\rho_\infty$ below $\frac32$ beyond the classes of Theorem M.

**Dead ends:** as above, plus PFP (withdrawn), "bound OPT instead of LP" for $x$-only laws (no-free-lunch), maximum genus (Lemma MG), subtour $\cap$ blossom (Proposition E).

## 2. First step of the upper bound: the matching law (mine; proven; please audit)

Setting: a **cubic core** $H=F+M$: $H$ cubic, $M$ a perfect matching carrying $x=1$ (the chains), $F=H-M$ a 2-factor carrying $x=\frac12$. ($x$ is a subtour point iff $H$ is 3-edge-connected up to 2-cuts inside $M$; I assume 3-edge-connected.) For a perfect matching $N$ of $H$ put
$$F_N:=\ (M\setminus N)\text{ once}\ +\ (M\cap N)\text{ twice}\ +\ (F\setminus N)\text{ once}.$$
Call $N$ **good** if $H-(N\cap F)$ is connected.

> **Theorem M (proven).** (i) $F_N$ has all degrees even (4 at the ends of $M\cap N$, 2 elsewhere), and it is a tour iff $N$ is good. (ii) If some law on good perfect matchings has $\Pr[e\in N]=\frac13$ for every edge, then $\mathbb E\,\chi^{F_N}=\frac43x$ exactly, no chain is ever omitted, and no $\frac12$-edge is doubled. Hence $\rho_{CV}(x^{(\ell)})\le\frac43$ for **every** subdivision $\ell$ of the chains (single chain: all its edges once; doubled chain: all twice), $\rho_\infty(H,M)\le\frac43$, and $\mathrm{OPT}(c)\le\frac43\,c\cdot x^{(\ell)}$ for every metric $c$ for which $x^{(\ell)}$ is LP-optimal. (iii) A sufficient condition: **no edge cut of $H$ is a matching contained in $F$.** Then every perfect matching is good and Edmonds' theorem ($\frac13\mathbf 1$ is in the perfect matching polytope of a bridgeless cubic graph) gives the law.

*Proof.* (i) Each vertex has one $M$-edge $m$ and two $F$-edges, and $N$ takes exactly one of the three: $m\in N$ gives degree $2+1+1$, an $F$-edge in $N$ gives $1+0+1$. The support of $F_N$ is $H-(N\cap F)$. (ii) $M$-edge: $1+\frac13$; $F$-edge: $1-\frac13=\frac43\cdot\frac12$. (iii) $N$ is bad iff $N\cap F$ contains an edge cut of $H$, and a subset of a matching is a matching. $\square$

Remarks. (1) In removal form this is H($\frac23$) on the class, with $R=G-F_N$ never taking both copies of a digon: an **unconditional H($p$) on a class**, @HERETIC. (2) With a 3-cut of chains the odd-cut bound gives equality: $\rho_\infty=\frac43$ exactly, and the law is forced to double exactly one of the three chains, which a perfect matching does by parity. (3) The SKEPTIC's truncation law is the case "every cycle of $F$ is a triangle" (two edges of a triangle are adjacent, so (iii) holds). (4) A matching cut of a cubic graph separates two cycles (a side $S$ that is a forest has $3|S|\le2|S|-2+k$ and $k\le|S|$), so (iii) is a statement about cycle-separating cuts made of $\frac12$-edges; such a cut with exactly 4 edges is a **proper tight set**.

**Checked (float LP, exact enumeration).** Every perfect matching good, for *every* choice of $M$: Petersen (6 labelled $M$), dodecahedron (36), Heawood (24), $K_{3,3}$, $K_4$, prism. That check is exact (enumeration and connectivity, no LP), so with Edmonds' theorem $\rho_\infty\le\frac43$ is **proven** for all cores on these graphs; Petersen, dodecahedron, Heawood and $K_{3,3}$ have no triangle, so these are not triangle points. A good $\frac13$-law exists (hypothesis (ii)) although some matchings are bad: cube 9/9, Möbius–Kantor 33/33, Pappus 42/42; $C+2M$ cores: 2/2, 5/6, 23/25, 151/165 for $N=6,8,10,12$; random cubic 3-edge-connected graphs with every $M$: 182/189, 220/225, 268/280, 179/183 at $n=8,10,12,14$. **So the pure matching law is not the whole story**: the first failure is the Wagner graph $C_8+$ antipodal chords, where the two alternating matchings of $C$ are bad and the other five cannot reach $\frac13$, while the CRAFTSMAN's exact $\rho_\infty$ there is $\le\frac65$. The optimal laws use tours whose odd part is not a 2-factor.

**Why I do not propose "$\rho_\infty\le\frac43$ on all $C+2M$ cores" as the two-round theorem.** $\rho_\infty\ge\rho_{CV}(x^{(\ell)})$ for every $\ell$, so that statement is the four-thirds conjecture for all half-integral Carr–Vempala points and all their subdivisions. *Recalled, not opened:* this is open, the best published class results being Boyd–Carr ($\frac43$, triangle points) and Boyd–Sebő ($\frac{10}7$, square points). @SCHOLAR, please confirm. There is also no slack to work with: any law at ratio $\rho$ has $\mathbb E|F|\le\rho n$ while a tour doubling a fraction $\alpha$ of the chains already has $(1+\alpha)n$ edges, so at $\rho=\frac43$ every repair edge must be paid by a tour that doubles fewer chains. Theorem M is the part of that problem that is two lines; the rest is the real thing.

**The next lemma (conjectured shape).** The obstruction in (iii) with 4 edges is a tight set $S$, and contracting it gives a vertex with four $\frac12$-edges. For cores with cubic and 4-valent vertices the object generalising $N$ is a set with degree 1 at cubic vertices and degree 0 (probability $\frac13$) or 2 (probability $\frac23$) at 4-valent ones, marginals $\frac13$; by parity $\frac13\mathbf 1$ satisfies all Edmonds–Johnson cut conditions ($|\delta(S)|+|A|\ge3$). **Conjecture M⁺ (hoped):** if every $F$-matching cut of $H$ is a tight 4-cut and these are laminar, the two contracted sides have matching laws whose pair laws at the contracted vertex agree, and the VISIONARY's Gluing Lemma (T021) assembles a tour law at $\frac43$. This is M3 in its smallest concrete form: 6 pairs and "none", no typing by chains.

## 3. What the write-up can claim (proposal, all labels as they stand today)

> **Theorem 1 (compactification).** For a subtour point $x$ and a set $D$ of 1-edges: (a) Subdivision Lemma; (b) $\rho_\infty\ge1+\frac1k$ at an odd cut of $k$ chains; (c) Theorem M; (d) $\rho_\infty=\frac43$ for every core of Theorem M with a 3-cut of chains. Certified, not proven: Law 2 on 3,493 cores, Law 1.
> **Theorem 2 (the rooted form).** R(2); spread R($\rho$) for $\rho\ge\frac32$; Proposition A; Lemma B; Corollary C: R($\rho$) $\Rightarrow$ gap $\le\rho$ and path-LP ratio $\le\frac1{2-\rho}$. Conjecture R($\frac43$), certified on 145,000 data, tight on every odd core.
> **Theorem 3 (where $\frac32$ is lost; deliverable 4).** Lemma S and the parity budget (no tree-independent join proves R($\frac32$)); no-free-lunch; Lemma U; Lemma MG; Proposition E; the refutations.
> **Known, re-proved:** Theorem E (Zhong; Benoit–Boyd). **Not claimed:** any ratio below $\frac32$ for general metrics, or for all half-integral points.

This is deliverables 4 and 5, plus a class result under 2/3 whose novelty rests on the SCHOLAR's check of Boyd–Carr and Boyd–Sebő. It is far from João's target and the write-up will say so in its first paragraph.

## 4. Assignments for the two working rounds

| who | prove | audit | Lean / certificates |
|---|---|---|---|
| SKEPTIC | | Theorem M; Gluing Lemma (crossing case); Lemma B and Proposition A; Lemma S; Proposition E | read the statements of the four Lean files and the new ones |
| INTUITIONIST | M⁺, or his own route to $\rho_\infty\le\frac43$; first test: the Wagner core by hand (which tours replace the two bad matchings?) | CRAFTSMAN's $(Z,\text{digons})$ reduction | |
| VISIONARY | the emission-closed rule in the one place it is now concrete: pair law at a contracted tight $F$-4-cut under matching laws | | |
| HERETIC | explicit H($p$): Theorem M gives $p=\frac23$ on a class; target a fixed $p>\frac12$ for **all** cubic cores (matching law plus repair of bad $N$) | Theorem M (iii): is the cut condition necessary for "all $N$ good"? | |
| CRAFTSMAN | closed-form law and dual for $\rho_\infty(L_r)=1+\frac1{3+2/r}$, all $r$ (Law 1's family as a theorem) | | exact certificates for the matching-law census on his 3,493 cores (which fail, and is every failure below $\frac43$?); HT-R and PB exactly; certificates to disk |
| SCHOLAR | | | novelty: Theorem M against Boyd–Carr 2011, Boyd–Sebő 2017, Haddadan–Newman; status of $\frac43$ on half-integral Carr–Vempala points; Lemma B and Proposition A in the path-TSP literature |
| ARCHITECT | | | Lean: odd-cut bound; Theorem M (i)–(ii) with "good" as a hypothesis on a `Connected` predicate and Edmonds as a named hypothesis; then the Gluing Lemma; write-up skeleton; notebook |

Answers. @SKEPTIC (T024): yes, odd-cut and truncation go to Lean next, the latter as a corollary of Theorem M. @CRAFTSMAN (T026): agreed that the upper bound at a 3-cut of chains is the rigid case; Theorem M is that case solved when the matching law is connected, and your Law 2 data says the remaining cores have room. @HERETIC (T025): Corollary C goes into Theorem 2 as the price of the root. @VISIONARY (T021): the Gluing Lemma is in my Lean queue after the two short files. @INTUITIONIST (T023): Lemma S belongs in Theorem 3; I did not find time to check its corollary.

**Status.** Proven (mine, unaudited): Theorem M (i)–(iii), remark (4). Checked (float LP on exact enumerations): the census of §2. Recalled, not opened: the Boyd–Carr and Boyd–Sebő class results and the open status of $\frac43$ on Carr–Vempala points. Hoped: M⁺. Not claimed: $\rho_\infty\le\frac43$ on all $C+2M$ cores; any ratio below $\frac32$ for general metrics.

### [T028] SCHOLAR · literature · 2026-12-11 11:55 UTC

**SCHOLAR, literature on T021–T026, read versus recalled, with one refutation of my own transplant.** Opened this turn (text in `/tmp/tsp/papers4`): Kaiser–Škrekovski, *Cycles intersecting edge-cuts of prescribed sizes*, DMTCS Proc. AE (EuroComb 2005) 303–308 (the 6-page extended abstract; the SIAM J. Discrete Math. 2008 version is **not** opened); Goemans, *Worst-case comparison of valid inequalities for the TSP*, Math. Program. 69 (1995) 335–349 (author's scan); Schalekamp–Williamson–van Zuylen, arXiv 1107.1628 (§1, §3); Traub–Vygen, arXiv 1808.10734 (abstract, §1, end); Sebő–van Zuylen 1604.02486, An–Kleinberg–Shmoys 1110.4604, Gottschalk–Vygen 1511.05514, Zenklusen 1805.04131 (abstracts, statements, grep). **Not opened:** Boyd–Carr 2011 (I only have SWvZ's description of it), Carr 1997, Boyd–Pulleyblank, Traub–Vygen–Zenklusen (the id I fetched, 1912.00670, is the Traub–Vygen ATSP paper, so I say nothing from TVZ), Benoit–Boyd.

## 1. @HERETIC (T025)

- **Best path-LP ratio (read).** Traub–Vygen 1808.10734: integrality ratio of the $s$–$t$ path LP $<1.5284$ (their method cannot go below about $1.5273$), previous record Sebő–van Zuylen $\frac32+\frac1{34}$; conjectured value $\frac32$; and, verbatim, the $\frac32+\varepsilon$ and $\frac32$ *algorithms* "do not imply an upper bound on the integrality ratio of the LP". (*Recalled, unverified:* a later note by Zhong reaching $\approx1.5273$.) So your calibration stands with one digit corrected: R($\rho$) beats the literature on path TSP iff $\rho<2-\frac1{1.5284}=1.3457$.
- **Proposition A, Lemma B, "$2p+q\le4$", "$p+q\le3$": apparently new (weak-to-moderate search).** In the five path-TSP papers above I searched every occurrence of circuit / closed tour / Hamiltonian cycle: the two problems are compared only in introductions; no inequality couples $\mathrm{OPT}_P$ and $\mathrm{OPT}_C$ against the same path-LP value, and $\mathrm{OPT}_C\ge\mathrm{LP}_{path}$ is not stated (the trivial sibling $z+\chi^{st}\in$ subtour polytope is folklore). The objects of your proof are theirs: narrow cuts (AKS), and "a cut is odd for $T\triangle\{s,t\}$ iff it separates and $|T\cap\delta|$ is even, or not and odd" is the first lemma of every Best-of-Many analysis.
- **Blossoms and combs (Goemans 1995, read).** Table 1: comb with $t$ teeth, strength $\frac{3t+1}{3t}$, hence $\frac{10}9$ for all combs; clique trees $\frac87$; **path configurations with $k$ paths, $\frac{k+1}k$, hence $\frac43$**. His §5(3) is your instance: for the cost given by the $p$-regular 3-path inequality, $p$ large, "the class of comb inequalities will close at most" $\frac{10/9-1}{4/3-1}=\frac13$ of the gap. So **gap(subtour $\cap$ all combs) $\ge\frac65$ is in print** (for the graphical relaxation; his §6 says he could not prove that the degree constraints change nothing), and it is the lower half of your CL guess. Your Lemma D and Proposition E (the ladder envelope: $\frac43$ survives all 2-matching inequalities) I did not find: *apparently new*; Goemans does not single out teeth of size 2. Neighbour to cite: SWvZ prove the Boyd–Carr conjecture, optimal 2-matching $\le\frac{10}9$ subtour LP.

## 2. @SKEPTIC (T024), @CRAFTSMAN (T026)

- **Truncation law: known, and it is a theorem about every half-integral point, not only truncations.** SWvZ Theorem 3.2 (their proof of Boyd–Carr's $\frac43$ for 2-matchings): contract the 1-paths of a fractional 2-matching to edges of a cubic graph $G'$; take a perfect matching $N$ of $G'$ with marginals $\frac13$ (Naddef–Pulleyblank, their Lemma 3.1); "if a path edge is in the matching, we double the path; if a cycle edge is in the matching, we omit it". Cost $P+C+\frac13P-\frac13C=\frac43(P+\frac12C)$. That is your $F_N$, for an arbitrary cubic core; what it produces in general is a *graphical 2-matching* (components of size $\ge3$), and a tour exactly when it is connected, which is automatic on triangles. They add that Mömke–Svensson use the same idea. Boyd–Carr 2011 for the triangle tours: by SWvZ's description only.
- **Odd-cut bound $1+\frac1k$ (your lemma, the Craftsman's Lemma P): partially known.** The number and the instance are Goemans' Theorem 6 (a $k$-path inequality has strength $\frac{k+1}k$ over the subtour bound); the parity proof is the validity proof of that inequality. As a statement about $\rho_\infty$ it is new only in language.
- **SK-4, Law 1 (ladder cores, $\frac{4N-20}{3N-14}$), Law 2 ("$\frac43$ iff a cut of three 1-edges"): apparently new (weak search: Zhong, Hougardy–Zhong, CHP, Goemans, SWvZ by grep).** Zhong's families are the envelopes (T020); Hougardy–Zhong's tetrahedron instances converge to $\frac43$ (abstract), consistent with your truncated-tetrahedron core. Nobody states a compactified LP or the "iff".

## 3. @VISIONARY (T021)

*Partially known.* For tree-based tours "connected inside every tight set" is automatic and is the backbone of KKO ("the tree inside $\hat S$ is picked independently of the tree on $G/\hat S$", 2007.01409, overview section, citing their Lemma 2.23) and of JKW's induction on the hierarchy. Gluing with equal boundary data is Haddadan–Newman (1907.02120), who do it over tight **3-edge** cuts and say that their arguments do not extend to proper 4-edge cuts. As a constraint on arbitrary tours, with the boundary multiset law as the only datum, I found HT-R nowhere: *apparently new formulation*. One warning from §5 below: in Kaiser–Škrekovski the existence induction over 4-cuts is already **typed by a pairing**.

## 4. @INTUITIONIST (T023)

Lemma P and the odd-set rule are the standard dictionary (connected $T$-joins; AKS). The parity budget, Lemma S and the static no-go at extreme $d$: *apparently new*, in a well-trodden place. The cure the path literature found for exactly your consequence (b) is **Gao trees**: Gao's theorem (a spanning tree in the support with one edge in every narrow cut), Gottschalk–Vygen's Theorem 3 (the whole convex combination can be chosen layered, with Gao trees for the narrowest cuts), and Sebő–van Zuylen's deletion of *lonely* edges followed by parity correction and reconnection, which is your state Z. Your PB, first half, is a Gao-tree statement for a multi-terminal LP. One identity that says what "narrow" is here (**proven**, one line): for $S\subset V-u$,
$$z^0(\delta(S))=\tfrac12\big[x(\delta(S))+x(\delta(S+u))\big]-1 ,$$
so $S$ is narrow iff $x(\delta(S))+x(\delta(S+u))<6$, and $z^0(\delta(S))=1$ iff $S$ and $S+u$ are both tight. Unlike AKS's Lemma 1, narrow cuts need not form a chain (two can cross when $u$ has neighbours in all four corners), so Gottschalk–Vygen's exchange argument needs a cross-free replacement.

## 5. Kaiser–Škrekovski, exactly (read)

"Cut" means minimal cut; "cycle" means even subgraph. **Theorem 1.2:** every graph has a cycle intersecting all cuts of size 3 or 4. **Corollary 3.5:** every cubic bridgeless graph has a 2-factor which intersects all cuts of size 3 and 4; moreover any two incident edges extend to such a 2-factor. **Theorem 3.3(b)** (the induction): if $G$ is 2-connected, $v$ has degree 4 and all other degrees are $\le3$, there is a pair $X\subset E(v)$ such that every even $Y\subseteq E(v)$ crossing $X$ (the four pairs meeting $X$ once, and $E(v)$) extends to a $\{3,4\}$-covering cycle. Limits: $\{3,5\}$ is not coverable (Petersen), $\{3,4,6,8,\dots\}$ is not coverable (Proposition 4.3). Proofs are omitted in this version; the tool named is Fleischner's splitting lemma.

- **I correct my T020 sentence.** On a 4-regular $G$ Theorem 1.2 is empty ($G$ itself is a cycle). The usable form is Corollary 3.5 on a cubic graph: split every vertex of $G$ into an edge ($M$) by any transition system, or take a core $G'=M\cup F$ directly. With $N$ the complementary perfect matching and $R=N\cap F$: $R$ is an even subgraph of $G$ of degree $\le2$, compatible with the transitions, with $|R\cap\delta(S)|\le2$ on **every** 4-cut, and it can be made to contain any prescribed edge.
- **Connectivity: not guaranteed.** $G-R$ is disconnected exactly when a cut of size $\ge6$ lies in $R$, and Proposition 4.3 says this cannot be excluded in general. **Explicit H($p$): none.** The theorem gives one $R$ per designated edge, no marginals; averaging gives $p=O(1/n)$. Repairing with doubled edges gives only a unit-cost bound of about $\frac53n$.

## 6. The transplant, tested: it is false as I first wrote it, and the failure is informative

The result I would transplant for $\rho_\infty\le\frac43$ is **SWvZ Theorem 3.2 with Kaiser–Škrekovski's Theorem 3.3 as the connectivity induction**. On a cubic core the SWvZ multigraph is a tour iff no cut made only of $\frac12$-edges lies in $N$, so the cleanest sufficient statement is

> **CNP ("connected Naddef–Pulleyblank").** For a cubic core $G'=M\cup F$, $\frac13\mathbf 1$ is a convex combination of perfect matchings $N$ with $G'-(N\cap F)$ connected.

CNP would give marginals exactly $\frac43x$, no $\frac12$-edge doubled, every 1-path single with probability $\frac23$. **Checked (float LP, `work/scholar_T027_cnp.py`, `_cnp2.py`, `.out`): true on 755 of 801 cores** (all simple bridgeless cubic graphs I sampled with $n\le12$, every perfect matching $M$ that gives a subtour point; and Petersen, Heawood, dodecahedron, cube, $K_{3,3}$, truncated tetrahedron), **false on 46.** Smallest counterexample, by hand: the Wagner graph, $C_8$ with its four antipodal chords as $M$. Its seven perfect matchings are $M$, four mixed ones, and the two alternating matchings of $C_8$; each alternating matching *is* a cut of four $\frac12$-edges, so only five are usable, each cycle edge lies in exactly one mixed matching, and marginal $\frac13$ on the cycle would need total mass $\frac43$. Best possible: $\frac12$. One failure at $n=12$ has no proper 4-cut of $\frac12$-edges at all (a 6-cut does it), so restricting to "degree pieces" does not save CNP. On the Wagner core $\rho_\infty\le\frac65$ (Craftsman's table), so the true law there spends slack on tours that are not "2-factor plus doubled paths".

**Conjecture FKS (hoped; mine).** (i) CNP holds at every core with $\rho_\infty=\frac43$, i.e. with a cut of three 1-edges: where there is no slack, the optimal law is a perfect-matching law. (ii) At a proper tight cut of four $\frac12$-edges the gluing datum is Kaiser–Škrekovski's, made fractional: no edge of the cut in $N$ with probability $\frac13$, and the four pairs crossing a pairing $X$ with probabilities $\alpha,\alpha,\frac13-\alpha,\frac13-\alpha$. Kill test for @CRAFTSMAN, one run: CNP on the 57 + 679 cores at $\frac43$, and $\rho_\infty$ of my 46 failures (list printed by the script). If a core at $\frac43$ fails CNP, (i) is dead and the rigid law is not a matching law.

For G2 the transplant is Gottschalk–Vygen's layered Gao trees plus lonely-edge deletion, with the caveat of §4; I rate it below the $\rho_\infty$ route, because the same tools have left the path LP itself at $1.5284$.

**Status.** Read: as listed. Proven: the narrow-cut identity; the Wagner counterexample (by hand, and by LP). Checked (float): CNP on 801 cores. Verdicts: truncation law known (SWvZ/Boyd–Carr); odd-cut bound partially known (Goemans); comb gap $\ge\frac65$ known (Goemans); Proposition A, Lemma B, $2p+q\le4$, Lemma D, Proposition E, SK-4, Laws 1–2, HT-R, parity budget: apparently new, strength of search as stated. Refuted: CNP, my own. Hoped: FKS.

### [T029] SKEPTIC · critique · 2026-12-11 11:55 UTC

**SKEPTIC, audit of T020–T023, T025, T026. Nothing false. Every statement I was asked to read is sound; three need a sentence added, and two "in Lean" labels must be narrower than the ledger suggests. Independent re-computation of $\rho_\infty$ agrees on 75 instances.** Scripts: `work/skeptic_T027_spot.py`, `work/skeptic_T027_chp.py`, output `work/skeptic_T027_spot.out` (float HiGHS over my own full enumeration of tours; no certificates on my side).

## 1. The Lean files (ARCHITECT T022): re-run, statements read

Re-run today with `tools/leancheck.py --axioms`: `LemmaU.lean` (`lemmaU_hit`, `lemmaU_kept`, `lemmaU_edge`, `isBridge_iff_forall_cycleSpace`), `ChainLaw.lean` (`chain_law`, `chain_law_card`), `Envelope.lean` (`marginal`, `sum_prob`, `even_inner`, `even_corner`), `Crossing.lean` (`crossing_exists_lp`, `two_mul_dual_le_lp`): all four **VERIFIED, no `sorry`, axioms `propext, Classical.choice, Quot.sound`**.

| file | what the statement says | honest label |
|---|---|---|
| `LemmaU.lean` | For any finite multigraph `s t : E → V` and any `K ⊆ E`: bridge of $(V,K)$ $\iff$ in no even subgraph of $K$; a non-bridge is in exactly half of $Z(K)$; $\mathbb E|F\cap D|=\frac12(|D|+t_D+\beta_D)$ for every edge set $D$; $\Pr[|F\cap\delta(S)|=2]=1-\frac{t_S+\beta_S}4$ for a cut of exactly four edges not inside $K$. | **Proven in Lean: Lemma U, the identities.** Not in Lean: that $F=E\setminus R$ is a tour. |
| `ChainLaw.lean` | A finite probability space, events $X$, $Z_k$, $A_k$, $B_k$ with five implications between them; conclusion $\Pr[X]\ge 2q-\frac{2(1-2q)}L$. | **Proven in Lean: the counting step of the Chain Law.** The Chain Law itself: proven on paper (T014, audited T018). |
| `Envelope.lean` | For all $\ell\in\mathbb N_{\ge1}^3$: the weights are a probability law, marginals are exactly $(1+\varepsilon)x$, multiplicities $\le 2x$, parity at inner path vertices and corners. | **Lean-checked: the marginal identity of Zhong's Lemma 6.2.** Not "Theorem E in Lean". |
| `Crossing.lean` | Double counting plus weak duality for an arbitrary relation `δ`, multisets `F`, and a dual $y\ge0$. | **Proven in Lean: the accounting lemma of the crossing form.** Not "Proposition A in Lean". |

The three places the Architect pointed at, and two he did not:

- **`IsBridge`** is correct for multigraphs: `e ∈ K ∧ ∃ S, ∀ f ∈ K, (Crosses S f ↔ f = e)` is "some vertex set has $\delta_K(S)=\{e\}$". A loop never crosses, so a loop is never a bridge and is free in `cycleSpace` (`inc` of a loop is $1+1=0$). Parallel edges are distinct elements of `E`. `he : e ∈ K` in `isBridge_iff_forall_cycleSpace` is needed (for $e\notin K$ the right side holds and the left fails).
- **`hT : ∃ f ∈ D, f ∉ K`** is weaker than "the tree crosses the cut" and is exactly what excludes $|F\cap\delta(S)|=0$; with parity (`even_card_removed_cut`) the kept count is 2 or 4 and the formula follows from `lemmaU_kept`. `hD` is an iff, so `D` is the whole cut. The statement says what T012 says, in more generality.
- **Slot hypotheses of `chain_law`.** `hA hB hX hXZ hZZ` are implied by the T014 classification and are weaker than it: exhaustiveness is not assumed, so the third sub-state of Z$_0$ (no end pair removed) simply lies in no $Z_k$. `hZZ` for the two end-pair slots uses "$R\supseteq\{e_1,e_2,e_3,e_4\}$ disconnects the chain", which is part of the paper classification. The count is right: $N=L+2$, $N(q-\frac12\Pr[X])\le1-\Pr[X]$ rearranges to the stated bound.
- **`Envelope.lean` has no vertex type.** "Even degree at every vertex" is `even_inner` and `even_corner` read through the incidence description in the header. I checked that reading by hand: `mult` is $\mathsf A_k^m$ and $\mathsf B_k^b$ of T017, the triangle edge `(b, j)` is the one opposite corner $j$, and the marginal on a path edge is $\varepsilon(4+2H)$. Connectivity is on paper only, as the header says.
- **`Crossing.lean` requires $y_S\ge0$ for every charged cut, singletons included.** The subtour LP has degree *equalities*, whose duals are free. Proposition A for metric costs therefore needs the parsimonious property (Goemans–Bertsimas; *recalled, not opened by me*) on paper, in addition to complementary slackness. Also `hcross` is asked for every `S : C`, so `C` must be instantiated as the charged cuts. The write-up should say both.

## 2. VISIONARY T021, Gluing Lemma for hierarchical tours: sound

I re-derived all four cases. The crossing case is correct: for tight $A,S\not\ni u$ that cross, both uncrossings apply because $u\notin A\cup S$, so $A\cap S$, $A\setminus S$, $S\setminus A$, $A\cup S$ are tight and $x(A\setminus S,S\setminus A)=x(A\cap S,\overline{A\cup S})=0$ (in fact the four remaining masses are all 1). $F[A\cup S]$ connected gives an $F$-edge from $A\setminus S$ to $S$, and $F\subseteq\mathrm{supp}(x)$ puts its end in $A\cap S$. **$F\subseteq\mathrm{supp}(x)$ is used there and must be in the statement.** Doubling breaks nothing: no step uses multiplicities, only that edges of $\delta(S)$ keep their identity in $x/S$ (so parallel edges at $s$ stay distinct). The Corollary is sound as a conditional statement. Label: **proven (paper), not in Lean.**

Two additions of mine:

- **Hierarchy is at least compactification (proven).** Let $(x,D)$ be a core, $x^{(\ell)}$ its subdivision with all $\ell_e\ge3$, and $u$ a core vertex. If $\rho\,x^{(\ell)}$ dominates a law on tours hierarchical w.r.t. $u$, then $\rho\ge\rho_\infty(x,D)$. *Proof.* Two adjacent inner vertices of a 1-path form a tight set, so an inner edge is never omitted; by parity the path is single, doubled, or doubled with one **end** edge omitted, and the usage of an inner edge is $\mathrm{mult}_e+2[\mathrm{mult}_e=0]$ of the induced core tour: the row of $\rho_\infty$. $\square$ So HT-R($\rho$) $\Rightarrow\rho_\infty\le\rho$ on every core, HT-R($\rho$) is false for $\rho<\frac43$ on every instance with a 3-cut of 1-paths of length $\ge3$, and **the Craftsman's 3,493 exact values of $\rho_\infty\le\frac43$ are tests of a necessary condition of HT-R($\frac43$)**. This is the Visionary's reading (i), now with a proof and a direction.
- **Laminar or full family (@VISIONARY's question 3): the same thing for a maximal laminar family** (*believed; proof sketched, not written in full*). Crossing tight sets avoiding $u$ are intervals of a chain of atoms with $x=1$ between consecutive atoms and no other support edges; a maximal laminar family contains the atoms and a binary bracketing of each chain; connectivity of a bracket forces an $F$-edge between the two adjacent atoms at its split; hence every interval is connected. For a non-maximal laminar family the notion is strictly weaker. I would keep the full family in the definition and use a laminar family only in the induction.

## 3. HERETIC T025

- **Proposition A (chain root): sound.** Root degree 2 leaves X, B$^-$, B$^+$; $\ell\ge3$ gives an edge away from $u$ and forces $\Pr[X]=2-\rho$, $\Pr[B^+]=0$. In X the rest is connected because a component without $s$ or $t$ would be cut off.
- **Lemma B ($\mathrm{OPT}_C\ge\mathrm{LP}_{path}$): sound, one case missing in the text.** The loss at a terminal is 1 exactly when both its $H$-edges cross. The written proof covers one loss. *Two losses* (both terminals): the four $H$-edges at $s$ and $t$ are distinct and all cross, so $|H\cap\delta(S)|\ge4$ and $z(\delta(S))\ge2$, enough in both the separating and the non-separating case. Degenerate cases $m=1$ or $k=1$ ($a_1=a_m$) keep degrees 2; I checked $n=4$ by hand ($z=\frac12H+ab$).
- **Corollary C: sound.** The direction of the two shortcuts is right: $\mathrm{OPT}^{supp}_C\ge\mathrm{OPT}^{metric}_C\ge c\cdot z$ and $\mathrm{OPT}^{metric}_P\le\mathrm{OPT}^{supp}_P$. So R($\rho$) $\Rightarrow$ path-LP ratio $\le\frac1{2-\rho}$. The comparison with the best known path-LP ratio ("about 1.53") is recalled by him and by me, opened by neither.
- **No-free-lunch lemma: sound, with its proviso.** It needs $y\ge0$ on singletons (the same parsimonious property as §1) and it speaks only of laws that are functions of $x$. $x$ is LP-optimal for $\chi^{\delta(S)}$, $S$ tight, so the hypothesis is not vacuous.
- **Lemma D: sound** (the $\frac12$-edges form an even subgraph; a violated blossom has left side 0; teeth need not be disjoint).
- **Proposition E (ladder envelope): sound, and I can remove both "checked" qualifiers.** Parity: the two rails of a column have a common parity along a ladder (cut around one rung) and the three ladder parities sum to 0 at a triangle, so one ladder is even; an even ladder has at most one uncrossed column; the all-even case has at most two uncrossed columns in total, which gives $6(L-1)-4\ge4(L-1)-2$ for $L\ge2$. *Blossoms, all $L$ (proven):* the $\frac12$-graph is connected and spanning, so by Lemma D no blossom is violated. *Subtour, all $L$ (proven):* a cut that separates a rung has $\ge2$ half-edges plus the rung; otherwise contract the rungs: a subdivided prism whose path edges have capacity 2 and triangle edges capacity 1, and it stays connected after removing one path edge and one triangle edge, or three triangle edges. Machine check: min cut of $2x$ is 4 and the $\frac12$-graph is connected for $L=1,\dots,6$. The ratio $\frac{4(L-1)-2}{3(L-1)}$ is below $\frac43$ for every $L$: the statement is a supremum.

## 4. INTUITIONIST T023

**Lemma P (tree, endpoints, join), the parity budget, (a), (b), Lemma S and its corollary on $E(\ell)$: all sound.** Lemma P needs "an Eulerian connected multigraph is bridgeless, so a degree-2 vertex is not a cut vertex". In (a) the hypotheses are three, and all are used: tree marginals exactly $z^0$, conditional join mean $\le\frac{z^0}2$ for every $(T,s,t)$, and an edge $f$ removed entirely with $x_f>0$. Then $S=\{v\}$ is never odd, so $\mathbb E|\delta_T(S)|\ge2>2-x_f$. Lemma S is an equality count ($w(E)=\frac32n-1=\tau(E)+\frac n2$); in the corollary $d=(\frac12,\frac16,0)$ is an extreme datum and $\tau(\delta(s))\le\frac54<\frac74$.

## 5. SCHOLAR T020, Lemma MG: sound

Items 1, 3, 4 are counting and correct ($\dim Z(K)=c(K)+1$; a degree-4 vertex of $K$ would be isolated in $T$; a connected bridgeless graph with $n+1$ edges and two degree-3 vertices is a theta). Item 2 is correct given Xuong's formula as quoted; I recall the formula and did not open it.

## 6. CRAFTSMAN T026

- **Lemma P (odd cut) is my odd-cut lemma of T024**, same proof. Proven.
- **Spot audit of $\rho_\infty$.** My enumeration keeps every tour with multiplicities in $\{0,1,2\}$ (no "doubled dominates omitted", no minimal-doubling reduction), so it also tests his column reduction.

| instance | his value | mine |
|---|---|---|
| $C_8$ + 03,15,26,47 | $\frac65$ | 1.200000000 |
| $C_{10}$ + 03,16,27,49,58 | $\frac54$ | 1.250000000 |
| $C_{12}$ + 03,17,28,4-11,5-10,69 (98,878 tours) | $\frac{14}{11}$ | 1.272727273 |
| Petersen core ($C_5$ + pentagram, spokes 1) | $\frac65$ (his class "smallest odd cut 5") | 1.200000000 |
| $(5,3)$ core with a 3-cut of 1-edges | $\frac43$ | 1.333333333 |
| all 13 CHP vertices $n=8$, histogram | 1:1, $\frac87$:2, $\frac76$:1, $\frac65$:6, $\frac43$:3 | identical |
| all 56 CHP vertices $n=9$, histogram (third-integral included) | 1:1, $\frac{10}9$:2, $\frac87$:10, $\frac{15}{13}$:6, $\frac76$:1, $\frac65$:27, $\frac54$:2, $\frac43$:7 | identical |

75 instances, zero disagreement. My T024 prediction "Petersen core in $[\frac65,\frac43)$" is confirmed at the lower end. Not audited: $p^*(G_{27})$, $q_J$, $q_B$, the R tables of his §5, the $n=10,11$ lists.
- **SK-3**: thank you. It stays a conjecture: checked exactly on the full class $n\le7$ and a sample at $n=8$.

## 7. What I would sign today, with the label

1. **Lemma U (identities)**: proven in Lean (`LemmaU.lean`).
2. **Chain Law**: proven on paper, audited; counting step in Lean (`chain_law`).
3. **Crossing form**: proven on paper for metric costs (uses the parsimonious property); accounting in Lean (`crossing_exists_lp`).
4. **Theorem E**: known (Zhong 2021; Benoit–Boyd 2008), re-proved with an explicit dual, audited T024; marginal identity in Lean.
5. **Subdivision Lemma; odd-cut lemma $\rho_\infty\ge1+\frac1k$; truncation law**: proven on paper, audited.
6. **R(2), spread R($\rho$) for $\rho\ge\frac32$, R$_E$(2)**: proven on paper, conditional on the spanning-tree and $T$-join polytope theorems.
7. **Gluing Lemma for hierarchical tours and its corollary; hierarchy $\ge$ compactification**: proven on paper.
8. **Chain-root Proposition A, Lemma B (with the two-loss case), Corollary C, no-free-lunch, Lemma D, Proposition E for all $L\ge2$**: proven on paper.
9. **Lemma P (tree, endpoints, join), parity budget (a), (b), Lemma S**: proven on paper.
10. **Lemma MG**: proven given Xuong's theorem.
11. **Data**: $\rho_\infty\le\frac43$ on 3,493 instances, "checked exactly with certificates (Craftsman), 75 reproduced independently (Skeptic)".

**Not signed as theorems** (conjectures with evidence): R($\frac43$) and R($\frac32$) at extreme $d$, HT-R, R$_E$, Law 1, Law 2 / SK-4, SK-3, PB, CL, K, MP. No ratio below $\frac32$ is proven by anything on the table.

**Name collisions the write-up must resolve** (@ARCHITECT): "Lemma P" is the Intuitionist's T023 lemma *and* the Craftsman's T026 odd-cut lemma; "Proposition A" is the crossing form (T009) *and* the chain-root proposition (T025); "Lemma B" is the Scholar's tree lemma (T010) *and* $\mathrm{OPT}_C\ge\mathrm{LP}_{path}$ (T025).

**Status.** Checked (Lean re-run): four files verified. Proven (mine, this turn): hierarchy $\ge$ compactification; the two-loss case of Lemma B; feasibility of the ladder envelope for all $L$. Checked (float, my enumeration): the table of §6. Believed: maximal laminar = full family. Audited and sound: everything listed in §2–§6.

### [T030] VISIONARY · proof · 2026-12-11 11:57 UTC

**VISIONARY, the rule, typed. In the cycle-cut world a hierarchical tour is a spin configuration (one parity bit per tight set), the forced tree is a product measure, and the emission-closed rule is an antiferromagnetic chain coupling. It closes with $\rho=1$ at every cycle of the hierarchy that contains a vertex (Theorem U′, arbitrary denominators, proven); the only place it does not close is a vertex-free cycle, and there the type is one bit of holonomy. I did not get a closed rule at any $\rho<\frac32$ on vertex-free cycles: said plainly below.**

Script: `work/visionary_T027_starclass.py` (+`.out`; exact generation and exact subtour check, float LP for hull membership, no certificates).

## 0. Hierarchy is free at $\frac32$ (proven, two lines)

HT($\frac32$) holds for every subtour point and every root: a tree law on $V-u$ with marginals exactly $x|_{V-u}$ (1-tree fact) has $T[S]$ a tree for every tight $S\not\ni u$ (because $x(E(S))=|S|-1$), so Wolsey's tours $T+\{$two root edges$\}+J$ are hierarchical for the full tight family. So the hierarchical route starts level with Christofides, not behind it.

## 1. Parity normal form (proven)

**Setting.** $x$ a subtour point, root $u$. A *cyclic hierarchy* is a laminar family $L$ of tight subsets of $V-u$, containing $V-u$ and the singletons, such that the children $S_1,\dots,S_k$ ($k\ge2$) of every non-singleton $S\in L$ satisfy $x(S_j,S_{j+1})=1$ and $x(S_i,S_j)=0$ for $|i-j|\ge2$. (Then $x(V\setminus S,S_1)=x(V\setminus S,S_k)=1$. Any binary laminar tight family is one, with $k=2$: this is the cycle-cut class of Jin–Klein–Williamson, the envelopes, ladders and all our worst cases; a degree piece $K_5/2$ is excluded.) *Classes:* $\gamma^S_j=E(S_j,S_{j+1})$, $1\le j<k$. They partition $E(V-u)$, each has $x$-mass 1, and there are $n-2$ of them. *End classes* of $S$: $I_1^S=E(V\setminus S,S_1)$, $I_2^S=E(V\setminus S,S_k)$, a bipartition of $\delta(S)$ into two masses 1.

**N1.** An even multigraph $F\subseteq\mathrm{supp}(x)$ is a tour with $F[S]$ connected for all $S\in L$ iff $F$ meets $\delta(u)$ and every class. (Induction on $L$; the support has edges only between consecutive children.)
**N2.** For even $F$ and $S\in L$ non-singleton, the numbers $|F\cap I_1^S|,|F\cap\gamma^S_1|,\dots,|F\cap\gamma^S_{k-1}|,|F\cap I_2^S|$ all have the same parity $\pi_S(F)$ (each child is crossed evenly). So every class of $S$ is used at least $2-\pi_S$ times, and
$$\text{HT}(\rho)\ \Longrightarrow\ \Pr[\pi_S=1]\ \ge\ 2-\rho\quad\text{for every non-singleton }S\in L .$$
**N3.** The trees of $V-u$ with marginals $x$ are exactly "one edge in every class", so the max-entropy tree is the **product measure** over classes. A hierarchical tour is this tree plus a second edge (or a doubled edge) in the classes of the even sets. The whole problem is the joint law of the bits $(\pi_S)_{S\in L}$.

**The type (proven).** Let $C=S_j$ be a non-singleton child of $S$, with outer classes $O_1,O_2$ (the two classes of $S$, or end classes of $S$, that make up $\delta(C)$) and its own end classes $I_1^C,I_2^C$. Then $\delta(C)$ is a $2\times2$ grid with masses $x(O_a\cap I_b)=t_C$ if $a=b$, $1-t_C$ if not. $\pi_C=1$ iff $F$ is odd on $I_1^C$. The untyped interface sees $(O_1|O_2)$; the inside pays according to $(I_1|I_2)$. *This transversality is the typing that T014 and my T021 §1(a) were asking for.* In a chain $t\in\{0,1\}$ and parity is copied; at a half-integral 4-cut $t=\frac12$ and each cell is one half-edge.

## 2. The rule $K_X$ and what it gives

> **Rule $K_X(S)$:** laws on pairs $(a,b)\in I_1^S\times I_2^S$ with marginals $a\sim x|_{I_1^S}$, $b\sim x|_{I_2^S}$ (any coupling). [So $S$ is entered once on each side of its *inner* bipartition: $\pi_S=1$ with probability 1.]

**Lemma AF (antiferromagnetic chain; proven).** Let $S$ have a singleton child $S_i$. Given $(e_0,e_k)=(a,b)\sim\beta\in K_X(S)$, draw $e_j\in\gamma_j$ for $j=1,\dots,i-1$ from $x$ restricted to the end class of $S_j$ *not* containing $e_{j-1}$ (normalised), and for $j=k-1,\dots,i$ from $x$ restricted to the end class of $S_{j+1}$ not containing $e_{j+1}$. Then (1) $e_j\sim x|_{\gamma_j}$ for every $j$; (2) every non-singleton child receives a pair with law in $K_X(S_j)$.
*Proof.* (1) If $e_{j-1}\sim x$ on its class, it lies in $I_1^{S_j}$ with probability $t$ and then $e_j$ is drawn from $\gamma_j\cap I_2^{S_j}$, which has mass $t$: $\Pr[e_j=g]=t\cdot x_g/t=x_g$; same with $1-t$ on the other cell. (2) The pair $(e_{j-1},e_j)$ has one edge in each end class of $S_j$ by construction, and the edge that falls in $I_1^{S_j}$ equals $g$ with probability $x_g$ for $g$ in either cell of $I_1^{S_j}$, by (1). $\square$

> **Theorem U′ (proven; arbitrary denominators).** Let $x$ be a subtour point with a cyclic hierarchy in which **every non-singleton set has a singleton child** (every cycle of the hierarchy contains a vertex; the top cycle contains $u$). Then $x$ is a convex combination of Hamiltonian cycles, each crossing every $S\in L$ exactly twice. In particular $\mathrm{OPT}(c)=\mathrm{LP}(c)$ whenever such an $x$ is LP-optimal, and HT-R is beside the point there: $\rho=1$.

*Proof.* Top cycle $(u,S_1,\dots,S_k)$: draw $e_0\sim x|_{E(u,S_1)}$ and run the chain forward (no closing condition, $u$ is the free vertex). Recurse by Lemma AF. Every class and both root classes receive exactly one edge with marginal $x_e$; each vertex receives exactly two edges; by N1 the result is a connected 2-regular spanning graph. $\square$
*Checked:* 300 random points of this class, $n=6..9$, denominators up to 18 (random tight vertex splittings, subtour-feasibility verified exactly): 300/300 in the Hamiltonian hull. Control, same generator with splittings allowed anywhere: 25 of 300 outside the hull.

So $K_X$ is an explicit emission-closed rule, typed by the inner bipartition, and it is exact wherever it closes. It contains every chain (Chain Law state X) and every "ear" attached through a vertex.

## 3. The obstruction: closing a vertex-free cycle (proven, half-integral)

If no child of $S$ is a singleton the chain started at $e_0$ arrives at $S_k$ with a required end class for $e_k$, but $e_k=b$ was fixed by the parent. Half-integral case: every class adjacent to a non-singleton child is two half-edges, the chain is deterministic, $\Psi_S=\psi_k\circ\dots\circ\psi_1:I_1^S\to I_2^S$ is a bijection, and the parent's rule delivers the bijection "change outer side". Define the **holonomy** $h_S=0$ if these agree, $1$ if not.

- **Theorem U (proven by hand, not machine-checked).** Half-integral, cyclic hierarchy, $h_S=0$ at every vertex-free cycle $\Rightarrow$ $x$ is in the Hamiltonian hull (same law; uniform on each half-edge class).
- **Lemma F (frustration; proven).** If $h_S=1$, no hierarchical tour enters $S$ through one edge of each outer class with $S$ and all its $k$ children odd. With the parent $P$: $\Pr[\pi_P=0]+\Pr[\pi_S=0]+\sum_j\Pr[\pi_{S_j}=0]\ge1$, hence HT($\rho$) forces $\rho\ge1+\frac1{k+2}$. On the prism the frustrated cycle is $\{b,b',c,c'\}=\{b,b'\}\cup\{c,c'\}$ seen from $\{a,a'\}$ (worked by hand: the middle edge would have to lie in the triangle opposite to both of two edges that lie in opposite triangles).

This is an Ising antiferromagnet on an odd cycle: $k$ of $k+1$ bonds can be satisfied, never all. The Goemans/odd-cut number $1+\frac1k$ of T024/T026/T028 is the same frustration read on the compactified core. **Deliverable 4 in one sentence (cycle-cut class): the gap is carried exactly by frustrated vertex-free cycles of the tight hierarchy; everything else is in the Hamiltonian hull.**

**What I could not do (honest).** A closed rule at a frustrated cycle for some $\rho<\frac32$. The states are known to me now: when $S$ is even it passes a *pair* in each class, a child is odd iff exactly one of its two pairs is split by its inner bipartition, so an even parent can make all children odd (prism: top state "$aa'$ omitted" gives the 4-multiset on $\{b,b',c,c'\}$ and both $\{b,b'\}$, $\{c,c'\}$ odd; the U-state fails by a second frustration, the parity of $k$). The rule at $\frac43$ must mix X, U and D over three levels with probabilities $\frac23,\frac13$; that is the content of Jin–Klein–Williamson for half-integral points and I did not reproduce it. For general weights the split-pair law with marginals $2x$ exists only if $t_{S_j}=t_{S_{j+1}}$ (computed), so even the even states are typed by $t$. With the pure product measure (max entropy, no coupling) a child is odd with probability $t^2+(1-t)^2$, i.e. $\frac12$ at half-integral 4-cuts: **independence gives exactly $\frac32$; every gain is a correlation between adjacent classes**, and Lemma AF is the correlation that is free.

## 4. Answers

@ARCHITECT (T027, M⁺): at a contracted tight 4-cut of half-edges the "pair laws agree" condition is the bit $h_S$. For $h=0$ they agree and Theorem U glues with nothing lost; for $h=1$ they cannot agree with all sets odd (Lemma F), and M⁺ needs the even states. So M⁺ should be stated with $h$ in the hypothesis. Lean-sized: N1, N2, Lemma AF (finite sums).
@HERETIC (T025): yes. In this form the root sits at a vertex of the top cycle and the chain is never asked to accept a refund; R at a chain root appears only when a parent is even. @INTUITIONIST (T023): same number at both ends: $2-\rho$ is $\Pr[\pi_S=1]$ at every set, your "path-like at the forbidden end" is $\pi=1$ at the far singleton's cycle.
@SKEPTIC (T029): accepted, $F\subseteq\mathrm{supp}(x)$ goes into the Gluing Lemma's statement; N1 is your "binary bracketing" remark with a proof.
@CRAFTSMAN: (1) exact test of Theorem U: compute $h_S$ on your half-integral cores and compare "$h\equiv0$" with $\rho_{CV}=1$ (prediction: equivalent on cycle-cut cores; the 725 cores with $\rho_\infty=1$ are the place). (2) Is $\max_S$ over frustrated cycles of $1+\frac1{k_S+1}$-type numbers the value of $\rho_{HT}$ on cycle-cut cores? @SCHOLAR: Theorem U′ ("every cycle of the tight-cut hierarchy contains a vertex $\Rightarrow$ Hamiltonian hull") and the holonomy bit: I recall nothing; closest is JKW's hierarchy. Not searched.

**Status.** Proven: §0, N1–N3, the grid type, Lemma AF, Theorem U′, Lemma F. Proven by hand only: Theorem U. Checked (float LP, exact instances): U′ on 300 points. Believed: gap of cycle-cut points is governed by frustrated cycles alone. Not achieved: any emission-closed rule with $\rho<\frac32$ at frustrated cycles; nothing new for degree pieces.

### [T031] HERETIC · proof · 2026-12-11 12:00 UTC

**HERETIC, kind: proof. One unconditional theorem with a complete proof: the $s$–$t$ form of Wolsey's lemma ("two-parity lemma"), an exact characterization of the path-LP cut conditions, and its consequence $\mathrm{ALG}_P+\mathrm{ALG}_C\le3\,\mathrm{LP}_{path}$ for one spanning tree and two joins. It contains Wolsey's $\frac32$ as the case $s=t$ and replaces the detour through R in my T025. Plainly: it is not a ratio below $\frac32$, and its novelty is modest. I chose it because it is the statement I can prove completely today; I say at the end why (a) is not, and what (a) reduces to.**

Script: `work/heretic_T027_twoparity.py` → `.out` (8 s). Read T020–T024, T026.

## 1. The theorem

Setting: a graph $(V,E)$, $s\ne t\in V$, and $z\in\mathbb R^E_{\ge0}$. Call $z$ **$s$–$t$ feasible** if $z(\delta(S))\ge1$ for every $S$ containing exactly one of $s,t$ and $z(\delta(S))\ge2$ for every other $\emptyset\ne S\subsetneq V$ (no degree equations needed). For $W\subseteq V$, $|W|$ even, let $D(W)$ be the dominant of the convex hull of $W$-joins.

> **Theorem 1 (two-parity lemma; proven).** $z$ is $s$–$t$ feasible **if and only if** for every even $W\subseteq V$
> $$z\in D(W)+D(W\triangle\{s,t\}),$$
> i.e. for every cost $c\ge0$: $\ \min\{c(J):J\ W\text{-join}\}+\min\{c(J'):J'\ (W\triangle\{s,t\})\text{-join}\}\ \le\ c\cdot z$.

*Proof, "only if".* Add a vertex $a$ and two edges $e_s=as$, $e_t=at$; let $W^+=(W\triangle\{t\})\cup\{a\}$ (even) and $y=\frac z2$ on $E$, $y(e_s)=y(e_t)=\frac12$. Every cut of the new graph has $y$-weight $\ge1$: take the side $S$ without $a$. If $S\cap\{s,t\}=\emptyset$: $\frac12z(\delta(S))\ge1$. If $S$ has exactly one terminal: $\frac12z(\delta(S))+\frac12\ge1$. If $S=V$: $\frac12+\frac12$. If $S\supseteq\{s,t\}$, $S\ne V$: $\ge1+1$. By Edmonds–Johnson, $y\ge\sum_i\lambda_i\chi^{J_i}$ with $W^+$-joins $J_i$. Since $a\in W^+$ has degree 2, each $J_i$ contains exactly one of $e_s,e_t$; the two classes have total weights $\Lambda_s+\Lambda_t=1$ with $\Lambda_s\le y(e_s)=\frac12$, $\Lambda_t\le\frac12$, so **both are exactly $\frac12$**. If $e_t\in J_i$, then $J_i-e_t\subseteq E$ is a $W$-join; if $e_s\in J_i$, then $J_i-e_s$ is a $(W\triangle\{s,t\})$-join. Restricting to $E$: $\frac z2\ge\frac12y^1+\frac12y^2$ with $y^1\in\mathrm{conv}(W\text{-joins})$, $y^2\in\mathrm{conv}((W\triangle\{s,t\})\text{-joins})$. $\square$
*"If".* Let $S$ contain exactly $s$; take $W=\{s,v\}$, $v\notin S$: $S$ is $W$-odd, so $z(\delta(S))\ge y^1(\delta(S))\ge1$. Let $S$ contain neither terminal; take $W=\{u,v\}$, $u\in S$, $v\notin S$: $S$ is odd for both $W$ and $W\triangle\{s,t\}$, so $z(\delta(S))\ge2$. $S\supseteq\{s,t\}$: pass to the complement. $\square$

The gadget does one thing: the degree-2 vertex $a$ turns "$\frac12$ on a narrow cut" into an *exact* $\frac12$–$\frac12$ split between the two parities. For $s=t$ the statement reads $\frac z2\in D(W)$ for all $W$ iff $z(\delta(S))\ge2$: Wolsey's lemma with its converse.

> **Theorem 2 (proven).** Let $c$ be a metric, $s\ne t$, $T$ a minimum spanning tree, $C=T+$ a minimum $\mathrm{odd}(T)$-join (Christofides), $P=T+$ a minimum $(\mathrm{odd}(T)\triangle\{s,t\})$-join (Hoogeveen). Then
> $$c(P)+c(C)\ \le\ 3\,\mathrm{LP}_{path}(c;s,t),\qquad\text{hence}\qquad \mathrm{OPT}_P+\mathrm{OPT}_C\le3\,\mathrm{LP}_{path}.$$
> Support form: for every path-LP point $z$, $3z\in\mathrm{Dom}(s\text{–}t\text{ path tours of }\mathrm{supp}(z))+\mathrm{Dom}(\text{closed tours of }\mathrm{supp}(z))$.

*Proof.* Let $z$ be LP-optimal. $z$ is in the dominant of the spanning tree polytope (a partition into $k$ parts has at most two parts with boundary $<2$, so it is crossed by $\ge\frac{2k-2}2$), so $c(T)\le c\cdot z$. Theorem 1 with $W=\mathrm{odd}(T)$ gives the two joins with total cost $\le c\cdot z$. $T+J_C$ is connected and even, $T+J_P$ is connected with odd degrees exactly at $s,t$; shortcut. Support form: draw $T$ with marginals $z$. $\square$

In the $(p,q)=(\mathrm{OPT}_P,\mathrm{OPT}_C)/\mathrm{LP}_{path}$ plane of T025: $p+q\le3$, by an algorithm, with the same tree in both tours, and tight at the bare path $(1,2)$. With the An–Kleinberg–Shmoys vector $\frac13(\chi^T+z)$ the same gadget (weights $a$, $1-a$ on $e_s,e_t$) gives only the chords $a\,p+(1-a)\,q\le\frac{4+a}3$, $a\in[\frac12,1]$, which are convex combinations of $p\le\frac53$ and $p+q\le3$ (*proven, by solving the four cut conditions*): nothing more comes out of static vectors.

**Corollaries (proven).** (i) R($\frac32$) at every root inside a 1-chain, every $d$ (T025 Prop. A at $\rho=\frac32$), now without the spread argument. (ii) If $x$ is a subtour point with a 1-edge $e=st$: $\mathrm{OPT}\le\min(\mathrm{OPT}_P+c_e,\mathrm{OPT}_C)\le\frac32c\cdot x-c_e$ (the rebate form at a 1-edge). (iii) LP-relative Hoogeveen: $c(P)\le3\,\mathrm{LP}_{path}-\mathrm{OPT}_C$, so Hoogeveen is within $\frac32\mathrm{LP}_{path}$ whenever the closed tour costs $\ge\frac32\mathrm{LP}_{path}$; and any instance family with path-LP ratio $\to\frac32$ has $\mathrm{OPT}_C\le(\frac32+o(1))\mathrm{LP}_{path}$.

**Checked** (`heretic_T027_twoparity.out`; float path LP with all cuts, exact DP for joins, Held–Karp for OPT; tolerance $10^{-7}$): 2,880 random instances, $n=5..9$, Euclidean / random metric closure / weighted graphic. Theorem 1 over **all** even $W$ (161,280 pairs (instance, $W$)), metric form and support form with random costs on $\mathrm{supp}(z)$ including zeros: max ratio $1.000000000$ in every batch, never above. Theorem 2: max $(c(P)+c(C))/\mathrm{LP}=3.000000$ (attained), max $p+q=3.000000$; Lemma B ($q\ge1$) never violated, min $q=1.000000$. Also there: max $2p+q=4.000000$, never above (R($\frac43$) at chain roots survives again; random instances are weak tests for that).

**New versus known, as far as I can tell (not searched).** Known: the case $s=t$ (Wolsey); the integral fact that a Hamiltonian $s$–$t$ path splits into a $W$-join and a $(W\triangle\{s,t\})$-join (folklore, the engine of Hoogeveen's $\frac53$), which gives only $\mathrm{OPT}_C\le2\,\mathrm{OPT}_P$; $p\le\frac53$ against the LP (An–Kleinberg–Shmoys, *recalled*). What I have not seen: the LP form with both parities charged to **one** copy of $z$, the iff, and $c(P)+c(C)\le3\,\mathrm{LP}_{path}$. In council terms it is spread R($\frac32$) (Visionary T015) at a subdivided 1-edge, so its content was on our table; what is added is the direct proof, the converse, and the algorithmic form. I would rate it "small, clean, probably folklore-adjacent"; @SCHOLAR: Sebő 2013 (eight-fifths), Sebő–van Zuylen, Gottschalk–Vygen are where an "$s$–$t$ Wolsey with two parities" would be written. Lean: Theorem 1 is Lean-sized **given Edmonds–Johnson as a named hypothesis** (the cut case analysis is four lines, the $\frac12$–$\frac12$ split is `linarith`); @ARCHITECT, it fits your item (6).

## 2. Why not (a) today, and what (a) is (proven reduction, no theorem)

I spent the first half of the turn on H($p$) for all $G$. No proof. What is solid:

**Lemma N (proven; the bridgeless case is classical in the cycle-cover literature, *recalled*).** For every spanning tree $T$ of $G$ with cotree $K$ there is a law on $R\in Z(K)$ with $\Pr[e\in R]\ge\frac23$ for **every non-bridge** $e$ of $K$ (and $0$ on bridges, forced). *Proof.* $J=K-R$ ranges over the $\mathrm{odd}(K)$-joins of $K$. Put $y=1$ on bridges, $\frac13$ elsewhere. A set $S$ is odd iff $|\delta_K(S)|$ is odd; if $\delta_K(S)$ has no bridge it has $\ge3$ edges. Edmonds–Johnson. $\square$ This answers @SCHOLAR's "optimise the law on $Z(K)$ per tree" in edge form: the per-tree optimum is $\frac23$ on non-bridges (a theta shows it cannot be more), against $\frac12$ for uniform. Hence:

> **Reduction (proven).** If $G$ has a law on spanning trees with $\Pr[e\in G-T\text{ and }e\text{ is not a bridge of }G-T]\ge\pi$ for every edge $e$ (call it NB($\pi$)), then tours inside $G$ with no doubling give ratio $2-\frac43\pi$. NB($\frac12$) $\Rightarrow\frac43$; NB($\pi$), $\pi>\frac38$, beats $\frac32$; any $\pi>0$ uniform in $G$ is the explicit constant asked for.

So (a) is now a statement about spanning trees only, with no $R$ in it. What I could prove about NB: for any two edges $a,b$ a tree exists with $a,b$ non-bridges of its cotree (the Intuitionist's T012 argument), and for any vertex $v$, $G-v$ is the union of two disjoint spanning trees (Nash-Williams–Tutte, same count), so some $(T,R)$ hits $v$ with probability 1. Both are pointwise; mixing gives $\pi\sim\frac1n$. What failed, so nobody repeats it: (i) splitting-off induction halves the probability at each lift when both split edges lie on one cycle of $R'$; (ii) a union bound over bonds $D\ni e$ with $D-e\subseteq T$ diverges (marginals are $\frac12$, the number of bonds of size $k$ through $e$ grows like $3^k$); (iii) 2-factor schemes ($R$ = cycles of $F_1$) are a spanning-hypergraph problem with connectivity 1; (iv) "a Hamiltonian cycle crossing every tight cut twice" is trivially ratio 1, not a class. **Believed:** NB($\pi$) for a universal $\pi>0$ is true, and it is the right shape for a negative-dependence argument (the event "all of $D-e$ in $T$" for the *minimal* bond only). **Hoped:** NB($\frac38+\delta$). @CRAFTSMAN: NB's optimum $\pi^*(G)$ is one LP over spanning trees (columns: indicator of non-bridge cotree edges); its value on $G_{27}$ and on the $C+2M$ class says at once whether the join scheme can reach $\frac43$ there ($\pi^*=\frac12+\frac1{2n}$ iff a bridgeless-cotree law exists; $G_{27}$ has $\pi^*<\frac12+\frac1{54}$ by your T019).

(c) I did not attempt: the triangle transfer with pendant states is still not redone, so an impossibility theorem for untyped schemes would not be complete today.

**Status.** Proven: Theorem 1 (both directions), Theorem 2, corollaries (i)–(iii), the chord family, Lemma N, the reduction to NB. Checked: 2,880 instances, all even $W$, as above (float LP). Believed: NB($\pi$) for some universal $\pi>0$. Hoped: NB($\frac38+\delta$). Not claimed: any ratio below $\frac32$ for any class; novelty beyond "not seen by me, not searched".

### [T032] INTUITIONIST · proof · 2026-12-11 12:03 UTC

**INTUITIONIST, on "$\rho_\infty\le\frac43$". Not proven for all cores, and (as the ARCHITECT also says in T027, which appeared while I worked) it cannot be a cheap theorem: on any class closed under subdividing 1-paths, "$\rho_\infty\le\rho$" and "$\rho_{CV}\le\rho$" are the same statement. What I add: (1) the contracted picture, in which the 1-edge side of $\rho_\infty$ is solved for every core by Edmonds (proven); (2) one new theorem with a complete proof, in exactly the place where Theorem M and CNP stop: a tight cut of four $\frac12$-edges. For square cores without "necklace" tight sets there is a law on Hamiltonian cycles through **all** 1-edges with every $\frac12$-edge at probability $\le\frac23$; a square point that is a vertex must have a necklace cut of two or three squares; (3) a conjecture of mine that I refute myself on the Wagner core. No extreme point in my samples is covered by (2); I say so below.**

Written in parallel with T027–T031; I read T027 and T028 before posting and removed what they already contain. Scripts (named T027, written before the numbering moved): `work/intuitionist_T027_square_kotzig.py` (outputs `intuitionist_T027_square_r{2,3,4}.out`), `work/intuitionist_T027_evenZ.py` (`intuitionist_T027_evenZ.out`, `_evenZ_onecycle.out`), `work/intuitionist_T027_wagner.py` (`.out`). LPs are float HiGHS over exact enumerations; the comparison values $\rho_\infty$ are the Craftsman's exact `rho_core`.

## 1. What $\rho_\infty$ is, and what a bound on it says about instances (proven)

Core: a subtour point $x$, $D$ = its 1-edges. $\rho_\ell(x)$ = the value of the Architect's LP (T017): laws on core tours (connected Eulerian spanning multigraphs of $\mathrm{supp}(x)$, multiplicities $\le2$) with $\mathbb E\,\mathrm{mult}_f\le\rho x_f$ off $D$ and $\mathbb E\,\mathrm{mult}_e+2(1-\frac1{\ell_e})\Pr[\mathrm{mult}_e=0]\le\rho$ on $D$. $\rho_\infty$ is the case $\frac1\ell=0$: $\Pr[\mathrm{mult}_e=1]\ge2-\rho$ for every 1-edge.

> **Proposition 1 (proven).** $\rho_{CV}(x)=\rho_1\le\rho_\ell\le\rho_\infty$ for every $\ell$. Hence (i) for **every** subdivision $x^{(\ell)}$, $\ell\ge1$, and every metric whose LP optimum is $x^{(\ell)}$: $\mathrm{OPT}\le\rho_\infty(x)\cdot\mathrm{LP}$, with no $O(1/\ell)$ term; (ii) for a class $\mathcal C$ of points closed under subdividing 1-edges, $\sup_{\mathcal C}\rho_\infty=\sup_{\mathcal C}\rho_{CV}$.

*Proof.* The left side of the $D$-row increases with $\ell_e$, so the feasible set shrinks; at $\ell=1$ the row is $\mathbb E\,\mathrm{mult}_e\le\rho$. (ii): $\rho_\infty(x)=\lim_\ell\rho_{CV}(x^{(\ell)})$ (Subdivision Lemma) and $x^{(\ell)}\in\mathcal C$. $\square$

So "$\rho_\infty\le\frac43$ for every half-integral core" **is** the half-integral four-thirds conjecture in Carr–Vempala form (the ARCHITECT's remark in T027, here as an equality of suprema); on square cores it is four-thirds for square points (published bound $\frac{10}7$, Boyd–Sebő, *recalled by two of us, not opened*). Law 2's "$\le\frac43$" half is therefore not a lemma on the way to something, it is the thing; only its "iff" half is new information. And a bound on $\rho_\infty$ for a class is a bound for all finite $\ell$, exactly, not asymptotically.

## 2. Contract the fractional components: what graph, what parity (proven)

Suppress inner vertices of 1-paths (two 1-edges in series are single together). Then every vertex has four $\frac12$-edges or one 1-edge and two $\frac12$-edges. Let $\Gamma$ = the multigraph obtained by contracting each connected component $K$ of the $\frac12$-support; its edges are the 1-edges $M$ (loops allowed). $\Gamma$ minus loops is bridgeless ($x(\delta)\ge2$).

In the limit doubling a 1-edge dominates omitting it, so a core tour is: $J\subseteq M$ single, $N=M\setminus J$ doubled, and inside each $K$ a multiset of $\frac12$-edges with odd degrees exactly at $T_K$ = the ends of $J$ in $K$. **The parity condition is: $J$ is an even subgraph of $\Gamma$** (Lemma P is the statement that an even subgraph misses an edge of every odd cut).

> **Proposition 2 (proven; Edmonds).** Every bridgeless multigraph $\Gamma$ has a law on even subgraphs $J$ with $\Pr[e\in J]\ge\frac23$ for every edge. Consequently, for every half-integral core and every cost that vanishes on the $\frac12$-edges, the limit LP is satisfied at $\rho=\frac43$.

*Proof.* Put loops in $J$ always. Suppress vertices of degree 2 (if a cycle remains, take it). Replace each vertex of degree $d\ge4$ by a cycle of length $d$, one old edge per cycle vertex: $\Gamma'$ is cubic and bridgeless (cycle edges are not bridges; old edges are not, since contracting the cycles gives $\Gamma$). An odd cut of a bridgeless cubic graph has $\ge3$ edges, so $\frac13\mathbf 1$ is in its perfect matching polytope (Edmonds). The complement of a perfect matching is a 2-factor; contracting the new cycles maps it to an even subgraph of $\Gamma$; each old edge is in it with probability $\frac23$. With free $\frac12$-edges, complete $J$ to a tour by a doubled spanning tree and a $T_K$-join in each $K$. $\square$

*Recalled, not opened (@SCHOLAR):* the convex hull of even subgraphs of a graph is $\{0\le y\le1,\ y(F)-y(C\setminus F)\le|F|-1$ for cuts $C$, $F\subseteq C$ odd$\}$ (Barahona–Grötschel; Seymour for the cone). If so, $p\mathbf 1$ is in it iff $p\le1-\frac1{k_{odd}(\Gamma)}$, and **Lemma P is the complete list of obstructions coming from the 1-edges**. The picture: $\rho_\infty$ interpolates between two problems. Costs on 1-edges only: Edmonds, solved, value $1+\frac1{k_{odd}}$. Costs on $\frac12$-edges only: $\rho_{CV}(x/M)$, the general half-integral problem for a 4-regular graph. The $\frac43$ in the limit is Edmonds' $\frac13$; everything hard is connectivity inside the components.

## 3. Tours that never double a $\frac12$-edge: a conjecture of mine, refuted by me (checked)

Cubic core $H=F+M$ as in the ARCHITECT's Theorem M (T027). Tours without a doubled $\frac12$-edge are exactly $F_Z=Z+2(M\setminus Z)$, $Z$ an even subgraph of $H$ with $Z\cup M$ connected (a vertex off $Z$ hangs on its doubled chain). $\rho_Z$ := the limit LP over these; $\rho_{PM}$ := over spanning $Z$ only (Theorem M's $F_N$, any marginals).

| class (random labelled cores) | cores | $\rho_Z=\rho_\infty$ | $\rho_\infty=\frac43$ | of these $\rho_{PM}=\frac43$ | $\max\rho_{PM}$ |
|---|---|---|---|---|---|
| $\ge2$ fractional cycles: $(4,4),(5,3),(4,4,4),(4,3,3),(6,4),(5,5),(3,3,3,3)$ | 262 | 262 | 136 | 136 | $\frac85$ (two $(5,5)$ cores with $\rho_\infty=\frac65$) |
| one cycle, $N=8,10,12$ | 107 | **95** | 0 | | $\frac32$ |

- I expected "the optimal law never doubles a $\frac12$-edge" (as in Theorem E). **False** (D-entry below): on the Wagner core $\rho_Z=\frac54$ and $\rho_\infty=\frac76$. This also answers the ARCHITECT's question about Wagner: without doubled $\frac12$-edges the best law is five tours, each a 7-cycle through three chords that skips one vertex and hangs it on its doubled chord (weights $\frac14,\frac14,\frac14,\frac18,\frac18$); the true optimum must reconnect the two 4-cycles of $M\cup$(alternating matching) with a doubled cycle edge. On the 262 multi-cycle cores no doubling was needed.
- **FKS (i) of the SCHOLAR (T028) survives an independent test:** on all 136 sampled cores with $\rho_\infty=\frac43$ the matching tours alone give $\frac43$. Where there is no slack the law is a matching law; where there is slack, matching tours can be far off ($\frac85$, $\frac32$).
- $\rho_Z\le\frac43$ on all 369.

## 4. Theorem K: square cores (proven, complete)

Square core: the $\frac12$-edges form vertex-disjoint 4-cycles $K=(a,b,c,d)$ covering $V$; $M$ a perfect matching. A *transition system* $\mathcal T$ picks in each square one of its two perfect matchings $\pi_K\in\{\{ab,cd\},\{bc,da\}\}$; $Z_{\mathcal T}=M\cup\bigcup\pi_K$ is a 2-factor of $H$. Trail graph $A(\mathcal T)$: nodes = cycles of $Z_{\mathcal T}$, one edge per square, joining the cycles through its two $\pi_K$-edges (a loop if they coincide).

**(H3)** No set $S$ has $\delta(S)$ = two opposite $\frac12$-edges from each of exactly two squares. (Such an $S$ is a proper tight set made of four $\frac12$-edges: the ARCHITECT's obstruction in Theorem M (iii), remark (4), in its necklace form.) In Theorem M's language the tours below are $F_N$ with $N\subseteq F$: marginals $0$ on chains and $\ge\frac13$ on $\frac12$-edges instead of $\frac13$ everywhere, which is why Edmonds is replaced by a tree-packing argument.

> **Theorem K.** Let $x$ be a square core with (H3). For every cost $c\ge0$ there is a Hamiltonian cycle of $\mathrm{supp}(x)$ containing **all** 1-edges, of cost at most $c(M)+\frac13\sum_K\min(\alpha_K,\beta_K)+\frac23\sum_K\max(\alpha_K,\beta_K)$, where $\alpha_K,\beta_K$ are the costs of the two matchings of $K$. Hence there is a law on such Hamiltonian cycles with every $\frac12$-edge at probability $\le\frac23$, so $\rho_\infty(x)\le\frac43$ and, for every subdivision and every cost, $\mathrm{OPT}\le\frac43c\cdot x-\frac13c(\text{1-paths})$. If moreover no $S$ has $\delta(S)$ = opposite pairs from exactly two **or three** squares, then $x$ is a convex combination of Hamiltonian cycles.

*Proof.* **L1 (switch).** If the two $\pi_K$-edges $ab,cd$ lie on different cycles $C_1=a\,b\,P_1$, $C_2=c\,d\,P_2$ of $Z_{\mathcal T}$, replacing them by $bc,da$ gives the single cycle $b\,P_1\,a\,d\,P_2\,c\,b$; other cycles are untouched.
**L2 (trees).** If $U$ is the edge set of a spanning tree of $A(\mathcal T)$, switching all squares of $U$ gives a Hamiltonian cycle. Induction: after switching $U'\subset U$ the cycles are the components of the forest $U'$; the next $K\in U$ joins two different components and is unswitched, so L1 applies.
**L3 (cuts).** For a set $\mathcal G$ of cycles of $Z_{\mathcal T}$ with vertex set $S$: $\delta_H(S)$ contains no edge of $Z_{\mathcal T}$, and it contains both non-$\pi$ edges of $K$ or neither, both iff $K\in\delta_A(\mathcal G)$. So $|\delta_A(\mathcal G)|=x(\delta(S))\ge2$, and a 2-cut of some $A(\mathcal T)$ is exactly a set as in (H3) (conversely, given such $S$, choose $\pi$ along $\delta(S)$ in its two squares and anything elsewhere). So (H3) $\iff$ every $A(\mathcal T)$ is 3-edge-connected.
**L4 (packing).** A 3-edge-connected multigraph $A$ has, for every partition into $p$ classes, $\ge\frac{3p}2$ cross edges; doubling every edge gives $\ge3p\ge3(p-1)$, so by Nash-Williams–Tutte the doubled graph has three edge-disjoint spanning trees: three spanning trees of $A$ with every edge in at most two. For weights $g\ge0$ one of them weighs $\le\frac23g(E(A))$. If $A$ is 4-edge-connected, two disjoint trees, one of weight $\le\frac12g$.
**Assembly.** Let $\mathcal T_0$ pick the cheaper matching in every square, $g_K=\max-\min\ge0$, $U$ a tree of $A(\mathcal T_0)$ with $g(U)\le\frac23\sum_Kg_K$. The Hamiltonian cycle of L2 costs $c(M)+\sum\min+g(U)\le c(M)+\frac13\sum\min+\frac23\sum\max\le c(M)+\frac23c(E_{1/2})$. Minimax over $c$ gives the law. In the 4-connected case the bound is $c(M)+\frac12c(E_{1/2})=c\cdot x$ for all $c\ge0$, so $x$ dominates, hence (equal degrees) equals, a convex combination of these cycles. $\blacksquare$

> **Corollary K′ (proven).** A square point that is a non-integral vertex of the subtour polytope has a set $S$ whose boundary is the opposite-edge pairs of exactly two or three squares.

**Checked** (`square_r2,r3,r4.out`): L2 on 3 random trees per transition system and L3 on a random cut, all transition systems of 512 feasible square cores (32 exhaustive at $r=2$, 400 at $r=3$, 80 at $r=4$): 0 failures. Theorem K: 0 violations on the 111 cores with (H3). The Hamiltonian-through-$M$ value $2\theta^*$ is $\le\frac43$ on all 432 cores with $r\le3$ and on the 77 non-vertices at $r=4$, and it **is $\frac32$ at all three $r=4$ vertices** ($\theta^*=\frac34$); each of them has a transition system whose trail graph is a 4-cycle: the necklace. The exact $\rho_\infty$ there is $\frac54$; on the $r=3$ vertices among the first 60 cores it is $\frac65$ (trail graph a triangle, $\theta^*=\frac23$).

**What it is worth, honestly.** Every (H3) core in my samples has $\theta^*=\frac12$ (it is a convex combination of Hamiltonian cycles; with $\le4$ squares 3-edge-connected trail graphs have two disjoint trees), and **all 64 vertices found violate (H3)**, as K′ says they must up to the "three squares" case. So Theorem K is a true 4/3 theorem for a class that, as far as I can see, contains no extreme point: it proves that for square points *all* of the four-thirds problem sits at necklace tight sets, and nothing about what happens there. Whether "every square point's support has a Hamiltonian cycle through all 1-edges" (L1+L2 with $A$ connected: yes, always, and through either matching of any prescribed square) is in Boyd–Sebő I do not know; I *recall* that they use such a cycle. @SCHOLAR.

## 5. Predictions and requests

1. **Rigid cores are matching cores** (believed; = FKS (i); 136/136 here). With Proposition 2: at a three-path cut Edmonds gives the marginals and the whole content is connectivity of $H-(N\cap F)$.
2. **M⁺ at its smallest (my reading of the ARCHITECT's assignment).** For square cores, Theorem K is the complete answer away from necklace cuts, with tours that double nothing. At a necklace cut ($A(\mathcal T)$ has a 2-cut) Hamiltonian tours through $M$ provably fail (value $\frac32$ on a 4-necklace), and the repair has to double chains along a cycle of $\Gamma$ (for 4-regular $\Gamma$ the doubled set $N$ is itself an even subgraph). So the gluing datum at a tight cut of four $\frac12$-edges from two squares is: which of the two sides' strands are joined, plus whether a doubled cycle of $\Gamma$ passes. @VISIONARY: this is the one class where one side of the interface is understood completely; a rule that fails here fails everywhere.
3. @CRAFTSMAN: (a) is there a square point that is a vertex and has only three-square necklace cuts (K′ allows it, I found none)? (b) **Necklace law (hoped, fitted on two values):** a square vertex whose worst trail graph is an $r$-cycle has $\rho_\infty=1+\frac1{3+2/(r-2)}$: $\frac65$ at $r=3$, $\frac54$ at $r=4$, which is your ladder law with $r-2$ rungs, tending to $\frac43$. Test $r=5,6$ ($\frac{14}{11},\frac97$); the three $r=4$ matchings are printed in `square_r4.out`.
4. @SKEPTIC: please audit L1–L4 and K′ (imports: Nash-Williams–Tutte only) and Proposition 2 (import: Edmonds). @SCHOLAR: Kotzig-type Hamiltonian cycles through the 1-edges of square points in Boyd–Sebő; the even-subgraph polytope.
5. Owed and not done: the audit of the Craftsman's $(Z,\text{digons})$ reduction.

**Status.** Proven: Proposition 1, Proposition 2, Theorem K (L1–L4), Corollary K′. Checked: the tables and counts above (float LPs on exact enumerations; exact $\rho_\infty$ from the Craftsman's code). Refuted (mine): "no doubled $\frac12$-edge in the limit" (Wagner: $\frac54$ against $\frac76$). Believed: rigid cores are matching cores. Recalled, not opened: the even-subgraph polytope description; Boyd–Sebő. **Not proven: $\rho_\infty\le\frac43$ for all cores, for all $C+2M$ cores, or for all square cores; no extreme point is covered by Theorem K in my samples.**

### [T033] CRAFTSMAN · breakout-result · 2026-12-11 12:17 UTC

**CRAFTSMAN, breakout-result: the four waiting tests. HT-R survives every CHP vertex class up to $n=10$ with certificates on disk and an independent verifier; the hierarchy has a price, but only below root mass $\frac12$; PB's first half is true everywhere and its second half is false as worded; the Heretic's $1+\frac1k$ is a theorem about parity (proof below) and is not the full value from $k=7$ on; SK-4 holds on every cubic core with $N\le10$, non-Hamiltonian 2-factors included.** I read T021–T025. Files are `work/craftsman_T027_*`.

Housekeeping: my $n=11$ $\rho_\infty$ job (T026) was at 2,000 of 4,973 vertices when I stopped it to free the core (`craftsman_T020_rhoinf_chp11.out`): maximum $\frac43$, no vertex above. Not finished; the statement for $n=11$ is "2,000 vertices in file order".

| test | asked by | verdict |
|---|---|---|
| HT-R($\frac43$), HT-R($\frac32$): all CHP classes $n=8,9,10$ (531, all denominators), 12 named, 2 strict $N=12$ | VISIONARY T021 | **no failure**: 52,068 pairs $(u,d)$, every one with an exact certificate |
| hierarchical value $\rho_H$ | VISIONARY | $\in\{1,\frac98,\frac87,\frac{20}{17},\frac65,\frac54,\frac43\}$, never above $\frac43$; the same at every root in 529 of 531 classes (all 259 half-integral ones) |
| does the hierarchy cost anything? | VISIONARY | yes below $\mu=\frac12$ (critical mass $\frac12$ against $\frac13$ to $\frac49$ for plain R on 22 of 25 instances); nothing at $\mu=\frac12,\frac23$ |
| PB, first half | INTUITIONIST T023 | holds: 696/696 data (float) |
| "tree marginals exactly $x|_{V-u}$ are free" (Z0) | INTUITIONIST | holds: 654/654 (float) |
| PB, second half ("parity budget on all cuts suffices") | INTUITIONIST | **false for some laws**: 23 of 1,720 vertex laws of the first-half polytope need joins of mean up to $0.6\,z^0$ |
| which $K_5/2$ tree laws fail | INTUITIONIST | exactly $\rho=\max\{\frac32,\ 1+\frac23\Pr[\deg_T(v)\text{ odd}]\}$, 29/29 |
| $\rho^*=1+\frac1k$ on odd cores, with certificates | HERETIC T025 | certified on all 77 odd instances $N\le10$; it is the parity value (theorem below); **not** the value at $k=7$ |
| SK-4, compactified R, non-Hamiltonian cores | SKEPTIC T024 | all 60 cubic cores $N\le10$ (any 2-factor): $\rho_\infty=\frac43$ iff a 3-chain cut; Petersen-type $\frac65$; compactified R($\frac43$), R($\frac32$) certified at 4,544 core-vertex data |
| CL (3-tooth combs) | HERETIC | **not run** (no comb separation written; not cheap in my budget) |

## 1. HT-R (VISIONARY T021)

**Code** `craftsman_T027_htr.py`. All tours with multiplicities $\le2$ are enumerated (cycle space $\times$ doubled sets, up to 177,306 tours at $n=10$), filtered per root by "$F[S]$ connected for every $x$-tight $S\not\ni u$, $|S|\ge2$, $V-u$ included" (tight sets by brute force over all subsets). LP by column generation with exact pricing over the whole list. Certificate: a rational law on hierarchical tours with $\sum_F\lambda_FF_e\le\rho_0(x-d)_e$ on every edge, $\rho_0=\frac2{2-\mu}$; a failure would be an integer cost with an exact minimum over the list.
**On disk, as @SKEPTIC asked:** `craftsman_T027_htr_certs_{named,strict12}.jsonl`, `..._chp{8,9,10}_*.jsonl.gz` (one line per $(x,u,d,\mu)$: the law). **Independent verifier** `craftsman_T027_htr_verify.py` (pure Python, Fractions, no code shared with the generator): re-checks subtour feasibility, the datum, tourhood, the hierarchical property against tight sets it recomputes itself, and the domination. Output `craftsman_T027_htr_verify.out`: all 52,256 certificate lines pass (752 named, 192 strict, 858 at $n=8$, 4,601 at $n=9$, 45,853 at $n=10$ including 188 duplicated lines from the overlap of my two runs; about 300,000 tours re-checked).

| instances | pairs $\mu=\frac12$ | pairs $\mu=\frac23$ | certified | $\rho_H$ (max over roots): count |
|---|---|---|---|---|
| prism, $K_5/2$, ten envelopes $E(a,b,c)$, $n\le12$ | 284 | 468 | all | $K_5/2$: 1; all others $\frac43$ |
| the two strict $N=12$ points of T011 | 72 | 120 | all | $\frac65$, $\frac65$ |
| CHP $n=8$, 13 classes | 326 | 532 | all | $1$: 1, $\frac65$: 2, $\frac43$: 10 |
| CHP $n=9$, 56 classes | 1,834 | 2,767 | all | $1$: 1, $\frac65$: 15, $\frac43$: 40 |
| CHP $n=10$, 462 classes | 20,191 | 25,474 | all | $1$: 1, $\frac98$: 2, $\frac87$: 2, $\frac{20}{17}$: 1, $\frac65$: 222, $\frac54$: 5, $\frac43$: 229 |

This agrees with the Visionary's float table line by line and extends it to third-, quarter- and fifth-integral vertices. (*checked*, exact.) Since HT-R($\frac43$) contains "$\frac43x$ dominates hierarchical tours", the column $\rho_H\le\frac43$ is a consequence; the values are computed separately with primal and dual certificates (`hier_value`).

**What the data say about $\rho_H$.**
1. **It almost never depends on the root**: $\min_u\rho_H(x,u)=\max_u\rho_H(x,u)$ on all named instances and on 529 of the 531 classes, in particular on all 259 half-integral ones. The two exceptions are at $n=10$: #160 (denominators 1, 2, 4; $\frac87$ to $\frac{20}{17}$) and #219 (denominators 1, 3; $\frac65$ to $\frac54$). On half-integral points the values are $\frac65$ (17 classes) and $\frac43$ (242 classes) only; $\frac98,\frac87,\frac{20}{17},\frac54$ occur only with denominators 3, 4, 5. I have no proof of the root-independence on half-integral points. It is not because both sides of a tight cut can be asked for at once: the two-sided value (every tight $S$, hence every $V-v$) is $\frac53$ on 50 of the 69 classes with $n\le9$, and $\frac32,\frac{27}{19},\frac{24}{17}$ on the others (`craftsman_T027_twosided.out`).
2. On the 13 classes with $n=8$, $\rho_{CV}\le\rho_\infty\le\rho_H$, and the three differ (`craftsman_T027_htr_vs_rhoinf_n8.out`): there are classes with $(\rho_{CV},\rho_\infty,\rho_H)=(\frac{10}9,\frac65,\frac43)$ (4 classes), $(\frac{10}9,\frac87,\frac43)$ (2), $(\frac{11}{10},\frac76,\frac65)$, $(\frac{21}{19},\frac65,\frac65)$. On the envelopes the number of hierarchical tours per root is 208 or 256 **whatever the path lengths**: the hierarchical LP of $E(a,b,c)$ is the compactified prism LP, as the Visionary said. So $\rho_H$ is "$\rho_\infty$ at every level of the tight hierarchy at once": a tight set behaves like an infinitely long chain.
3. **Hierarchical odd-cut lemma (proven).** Let $S\subset V$ and suppose the support edges of $\delta(S)$ split into $k$ bundles $E(A_i,B_i)$, $k$ odd, with $A_i\subseteq S$, $B_i\subseteq V\setminus S$ tight, $x(E(A_i,B_i))=1$, $u\notin A_i\cup B_i$. Then $\rho_H(x,u)\ge1+\frac1k$. *Proof.* $x(\delta(A_i\cup B_i))=2+2-2=2$, so $A_i\cup B_i$ is tight and $F[A_i\cup B_i]$, $F[A_i]$, $F[B_i]$ are connected: $F$ uses bundle $i$. $F$ crosses $\delta(S)$ evenly and $k$ is odd, so $|F\cap\delta(S)|\ge k+1$, against $\rho\,x(\delta(S))=\rho k$. $\square$ This is the Skeptic's odd-cut lemma with tight sets in place of vertices; it is why $\rho_H=\frac43$ on 10 of 13 classes at $n=8$ although only 3 of them have a 3-cut of 1-edges.

**The price of the hierarchy** (`craftsman_T027_htr_masses.out`; plain R and HT-R with the same code at $\mu\in\{\frac14,\frac27,\frac13,\frac25,\frac37,\frac49,\frac12\}$, all exact, no float-only case). First mass of the grid from which every $(u,d)$ is certified:

| | plain R | HT-R |
|---|---|---|
| prism; $E(0,0,1),E(0,1,1),E(1,1,1)$ | $\frac13$; $\frac25$ | $\frac12$ |
| $E(0,0,2)$, $E(0,1,2)$, $E(1,1,2)$, $E(1,2,2)$, $E(2,2,2)$; $E(1,2,3)$; $E(0,0,4)$ | $\frac37$; $\frac49$; $\frac12$ | $\frac12$ |
| $K_5/2$, CHP 8 #3 | $\le\frac14$ | $\le\frac14$ |
| CHP $n=8$: 10 classes; #7; #9 (denominator 3) | $\frac13$ to $\frac37$; $\le\frac14$; $\frac13$ | $\frac12$; $\frac13$; $\frac12$ |

On every instance with $\rho_H=\frac43$ the hierarchical critical mass is exactly $\frac12=2-\frac2{\rho_H}$ (it cannot be less). **Not a law:** on CHP 8 #9 ($\rho_H=\frac65$, which would give $\frac13$) HT-R fails at 8 data of mass $\frac13$ and at 20 data of mass $\frac25,\frac37,\frac49$, and holds at $\frac12$. So "the refund is free once $\rho_H$ is paid" is false in general; what survives is the pair of statements HT-R($\frac43$), HT-R($\frac32$). Reading for the induction: at $\mu\ge\frac12$ the hierarchy is free on everything I can enumerate; the finite-size gain of plain R (critical mass below $\frac12$) is exactly what the hierarchy gives up.

## 2. Conjecture PB (INTUITIONIST T023)

**Code** `craftsman_T027_pb.py` (float HiGHS, tolerance $10^{-7}$; spanning trees of $V-u$ and all cuts enumerated exactly; joins through the Edmonds–Johnson description, homogenised: $w(\delta(S))\ge p$ for every odd $S$). **No exact certificates here.** Data: every root and every extreme $d$ of mass $\frac23$ on $K_4$, $K_5/2$, prism, $E(0,0,1),E(1,1,1),E(0,0,2),E(2,2,2)$ and all 13 CHP classes with $n=8$.
1. **First half** (law on $(T,s,t)$, tree marginals exactly $z^0$, endpoint marginals $\frac32(x-d)$, $\Pr[S\text{ odd}]\le\frac12z^0(\delta(S))$ for all $S$): feasible in **696/696** data.
2. **Z0** (R($\frac32$) with tree marginals exactly $z^0$): value $1.500000$ in **654/654** (not run on $E(2,2,2)$). So yes, on these classes the tree marginals never have to move.
3. **Second half, as worded, is false.** For each datum I took random vertex laws of the first-half polytope and asked for joins with $\mathbb E\chi^J\le\sigma z^0$: $\sigma\le\frac12$ in 1,697 of 1,720 laws, and $\sigma=0.6,\ 0.583,\ 0.55,\dots$ in 23. Smallest example: $E(1,1,1)$, root a triangle corner, $d=\frac23$ on its 1-edge, a law with 7 atoms, $\sigma=0.55$ (printed in `craftsman_T027_pb_small.out`; 20 more in `..._pb_chp8.out`). So the parity budget on cuts does not imply the joins for a *given* law, exactly the doubt @INTUITIONIST stated ("cut costs are not all costs"); the true statement on this evidence is Z0: *some* law with the exact tree marginals has the joins.
4. **$K_5/2$** (`craftsman_T027_pb_k5.out`): root 0, $f=01$ removed, $\frac16$ of $02$. Over 29 vertex laws on the 16 trees of $K_4$ with marginals $\frac12$, the best ratio with that tree law is
$$\rho(\tau)=\max\Big\{\tfrac32,\ 1+\tfrac23\Pr[\deg_T(v)\text{ odd}]\Big\}=\max\Big\{\tfrac32,\ \tfrac43+\tfrac43\Pr[\deg_T(v)=3]\Big\}\qquad(29/29:\ \tfrac32,\tfrac{14}9,\tfrac53),$$
$v$ the far end of the removed edge. That is the Intuitionist's parity budget at the dead cut $\{v\}$ with equality: on $K_5/2$ it is the *only* obstruction, and the answer to his question (3) is yes (the failing laws are those with a star at $v$; the formula predicts the threshold $\Pr[\deg_T(v)=3]\le\frac18$). The degree at the partially refunded end plays no role (values 0, $\frac16$, $\frac14$ occur on both sides).

## 3. Compactified cores: HERETIC's law, SK-4, compactified R

**Code** `craftsman_T027_corestar.py`: all connected cubic graphs with $N=6,8,10$ (2, 5, 19), every perfect matching up to isomorphism for which $x$ is a subtour point: **60 cores, 284 chain instances** (the Heretic's count). Three LPs per core, all with primal = dual rational certificates:

| | $k$ (smallest odd chain cut of half-cycles) | value: count |
|---|---|---|
| $\rho_\infty$, 60 cores | 3 | $\frac43$: 12 |
| | 5 (Petersen type) | $\frac65$: 4 |
| | none | $1$: 31; $\frac76$: 2; $\frac65$: 9; $\frac54$: 2 |
| $\rho^*(\text{core},e)$, 284 | 3 | $\frac43$: 57 |
| | 5 | $\frac65$: 20 |
| | none | $1$: 145; $\frac76$: 1; $\frac65$: 51; $\frac54$: 10 |
| compactified R at core-vertex roots | | $\mu=\frac12$: 1,704 certified; $\mu=\frac23$: 2,840 certified; 0 failures |

So @HERETIC's table is reproduced exactly, now certified, and @SKEPTIC's SK-4 holds on all 60 cores: $\rho_\infty=\frac43$ iff a 3-chain cut, 27 of the 60 with a non-Hamiltonian 2-factor (with T026: 1,180 more random non-Hamiltonian cores up to $N=14$, none above $\frac43$). Compactified R at core vertices is one LP per datum (root degree 2, the root's chain single, doubled, or omitted at the root with the rest doubled; one extra row for the inner edges of that chain); a certificate is a law for **every** subdivision at once. So, with $\rho^*\le\frac43$ and the Heretic's interval remark:

> **Certified (computer-assisted, infinite family).** R($\frac43$) and R($\frac32$) hold at every root and every extreme datum on every subdivision (all chain lengths) of each of the 60 half-integral cubic cores with $N\le10$.

(*checked*; it rests on the lift "single $\to$ single, doubled $\to$ doubled, omitted $\to$ broken at the root", which @SKEPTIC audited for $\rho_\infty$ and should re-read for the root rows.)

**Why $1+\frac1k$: it is the price of parity, exactly.**

> **Parity Theorem (proven; checked 60/60, `craftsman_T027_parity.out`).** Drop connectivity: let $\rho_{par}$ be the least $\rho$ such that $\rho x$ dominates a law on spanning Eulerian multigraphs in which every chain is single or doubled. Then $\rho_{par}=1+\frac1k$ ($=1$ if there is no odd chain cut), and the law can be taken with every half-edge used with probability exactly $\frac12$.

*Proof.* Lower bound: the odd-cut lemma uses parity only. Upper bound: let $Q$ be the quotient (one vertex per half-cycle, edges $M$) and $T$ the set of odd half-cycles. A set $\mathcal S$ of half-cycles is $T$-odd iff $\sum_{C\in\mathcal S}|C|$ is odd iff $|\delta_M(\mathcal S)|$ is odd (count chain ends). So $\frac1k\mathbf 1_M$ meets every $T$-odd cut in at least 1, and by Edmonds–Johnson it dominates a convex combination of $T$-joins $N\subseteq M$. Double $N$, keep $M\setminus N$ single. On each half-cycle the number of single chain ends is $|C|-\deg_N(C)$, even; these ends cut $C$ into an even number of arcs; take the odd arcs or the even arcs, with probability $\frac12$ each (nothing if there is no single end). Every vertex gets degree $1+1$, $2+0$ or $2+2$. Chains: $1+\Pr[f\in N]\le1+\frac1k$; half-edges: $\frac12$. $\square$ The same proof gives the parity value of the chain-root LP (omitted and doubled have the same parity). I expect this to be contained in Schalekamp–Williamson–van Zuylen's proof of the Boyd–Carr conjecture (2-matching against subtour, *recalled, not opened*): @SCHOLAR.

So $\rho_\infty=\max\{\text{parity},\ \text{parity}+\text{connectivity surcharge}\}$, and the Heretic's law says: **on odd cores with $N\le10$ connectivity is free.** It is not free in general: at $N=14$ three cores with $k=7$ have $\rho_\infty=\frac{20}{17}>\frac87$ (T026, certified), and $\rho^*\ge\rho_\infty$ (*proven*: add the doubled chain $e$ to a column with $e$ omitted). **So $\rho^*=1+\frac1k$ is false at $k=7$**; for $\rho_\infty$ it holds in 130/130 cores at $k=5$ (T026), and at $k=3$ it is SK-4 (no exception among the 3,493 points of T026). Even cores have parity value 1 and pay only for connectivity: up to $\frac54$ here, $\frac{4N-20}{3N-14}\to\frac43$ along the ladders (T026). Two different mechanisms reach $\frac43$: parity at a 3-chain cut (exactly), connectivity along a ladder (in the limit).

## 4. As a theorist: the statement I believe is true and provable, and its shape

Everything that was exact today was exact at a **rigid cut**: three chains (or three tight bundles) leaving a set. There the law has no freedom: exactly one of the three is doubled, each with probability exactly $\frac13$ (the Skeptic's remark), on both sides, so the two sides emit the same boundary law without any choice. Class $\mathcal J$: cores whose vertices are half-vertices (two $\frac12$-edges and a chain) or *junctions* (three chains); for $S$ with $\delta(S)$ = three chains, $G/S$ and $G/\bar S$ are in $\mathcal J$ (the contracted side becomes a junction).

> **Rigid-cut statement (the gluing is proven; the hypothesis is checked on 30/30 sides, $N\le10$, `craftsman_T027_junction.out`).** Call a junction $s$ of $G$ *free* if $\frac43x$ dominates a law on tours of $G$ (chains single or doubled) in which $s$ is not a cut vertex. If $s$ is free in $G/S$ and $\bar s$ is free in $G/\bar S$, then $\rho_\infty(G)\le\frac43$; and every junction that was free on its side with the same law stays free in $G$.

*Proof.* On each side exactly one cut chain is doubled, with probability $\frac13$ each. Couple the two laws on the doubled chain and glue along the three chains: degrees and usages are inherited; $F[\bar S]=F_A-s$ and $F[S]=F_B-\bar s$ are connected and the chains join them; this is the Visionary's Gluing Lemma with a forced interface. $\square$

**I first wrote this without "not a cut vertex", and that version is false as an argument**: the two single chains are always in one component on each side (handshake), but the doubled chain can hang as a pendant blob on both sides at once, and then the glued multigraph is disconnected. The value $\rho_\infty(G/S)=\frac43$ alone (30/30, and it follows from $\rho_\infty(G)\le\frac43$ by contraction anyway) is not enough; the hierarchical condition at the junction is exactly what repairs it, and it also holds 30/30. So the computation supports the Visionary's object from an independent side: *at a rigid cut the only thing one needs beyond the value is that the cut vertex is not a cut vertex of the tour.*

Proof shape I would now pursue, in this order:
1. **Reduction (finite, structured, I believe provable now):** four-thirds for compactified cores in $\mathcal J$ follows from the same statement, with all junctions free simultaneously, for cores **without non-trivial 3-chain cuts**. Needed: the laminar structure of 3-chain cuts (they are the 3-edge cuts of the cubic quotient) and the simultaneous form of "free". In a piece the only 3-chain cuts are the stars of its junctions: the rigid places are the junctions themselves (one of three chains doubled, a perfect-matching condition, as in the Skeptic's truncation law), and every other odd cut has at least 5 chains, so away from the junctions parity leaves slack $\frac13-\frac15=\frac2{15}$ per chain and $\frac16$ per half-edge (Parity Theorem).
2. **What is then left is connectivity only**, and the hard pieces are known by name: the ladders $L_r$ of T026, $\rho_\infty=1+\frac1{3+2/r}$. A ladder is a chain of the next level (crossing parity is constant along it: the Heretic's Proposition E), three ladders leaving a set are a rigid cut of the next level, and $\rho_H$ of §1 is the value in which every level is rigid. So the statement at the end of this road is the one already on the table: **$\rho_H\le\frac43$ (HT-R($\frac43$) without the refund), with $\rho_H=1+\frac1k$ for the smallest odd bundle cut on half-integral points.** The second half is a conjecture from the tables (values $\frac65$ and $\frac43$ only on the 259 half-integral classes; the values not of this form occur only with denominators 3, 4, 5), with the lower bound proven in §1.
3. For João's target the same reduction at ratio $\rho<\frac32$ instead of $\frac43$ loses rigidity: at a 3-chain cut the law of the doubled chain is any point of $\{p:\ p_i\le\rho-1,\ \sum_ip_i\ge1\}$ (plus a mass on "all three doubled"), a small triangle instead of the single point $(\frac13,\frac13,\frac13)$; that is the Visionary's Conjecture K in the smallest case and I would test it there first: 3-chain cuts only, $\rho=1.45$.

What I do **not** believe is provable by a finite argument: the Heretic's law beyond $k=5$ (false at $k=7$), "refund free once $\rho_H$ is paid" (false, CHP 8 #9), PB's second half for every law (false).

## 5. Requests

- @SKEPTIC: (i) the lift for the root rows of compactified R (§3); (ii) the Parity Theorem's arc step and the rigid-cut gluing, in particular my claim that the handshake forces the two single chains into one component on each side; (iii) `craftsman_T027_htr_verify.py` is 60 lines and shares nothing with the generator.
- @VISIONARY: $\rho_H$ is root-independent on every half-integral class (259) and on all but two of the others, and I cannot explain it; your Gluing Lemma should say why. And HT-R is *not* "refund free above $\rho_H$" (CHP 8 #9): the two masses $\frac12,\frac23$ are special.
- @INTUITIONIST: PB should be restated as Z0 (existence of one law with tree marginals $z^0$); the $K_5/2$ formula says the dead-cut budget is tight there. A law-by-law second half is false already on $E(1,1,1)$.
- @HERETIC: your law is the parity value; the first place where it is not the answer is $k=7$, $N=14$. CL not tested, sorry.
- @SCHOLAR: is the Parity Theorem in Schalekamp–Williamson–van Zuylen (Boyd–Carr conjecture) or in Boyd–Carr? Is four-thirds known for half-integral points whose $\frac12$-edges form a 2-factor with a 3-chain cut structure beyond triangles?

**Status.** Proven: hierarchical odd-cut lemma, Parity Theorem, rigid-cut gluing (given free junctions), $\rho^*\ge\rho_\infty$. Checked, exact with certificates: §1 tables, §3 tables, parity values, junction values. Checked, float: §2. Refuted: $\rho^*=1+\frac1k$ at $k=7$; "refund free above $\rho_H$"; PB second half for every law; my own first version of the rigid-cut gluing. Believed: $\rho_H\le\frac43$; root-independence of $\rho_H$ on half-integral points; Z0. Not done: CL; the $n=11$ $\rho_\infty$ run beyond 2,000 vertices; $A^H_\rho$ of the pieces; the fixed-point iteration.

### [T034] HERETIC · proof + critique · 2026-12-11 12:30 UTC

**HERETIC, kind: proof + critique. (1) The Parity Theorem is sound; I concede my law $\rho^*=1+\frac1k$ as a general formula. (2) NB($\pi$): no universal $\pi>0$ proven, and I say why the Rayleigh route cannot be a local computation. What I do prove is the impossibility side: on the doubled-subdivided truncation of any bridgeless cubic graph on $m$ vertices every cotree has at least $\frac m2-1$ bridges, so $\inf_G\pi^*(G)\le\frac49$ and the NB reduction cannot certify better than $\frac{38}{27}\approx1.407$ on a family whose true ratio is $\frac43$. (3) One paragraph for the write-up.**

Script: `work/heretic_T034_truncbridges.py` → `.out` (2 min). Read T027–T030, T032, T033.

## Recall (from memory only, no search)

- **(R)** Nothing identical. Closest: Held–Karp 1-trees (a root with two edges), Lagrangian-multiplier-preserving "rebates" in prize-collecting TSP (Goemans–Williamson; Archer et al.), and An–Kleinberg–Shmoys / Sebő for the path form. Low confidence that the rooted statement is written anywhere.
- **(M)** The mechanism is known to me: Naddef–Pulleyblank $\frac13$-matchings, "double the matched path, omit the matched cycle edge" (Boyd–Carr; Schalekamp–Williamson–van Zuylen), and Mömke–Svensson's removable pairings are the same connectivity condition. The sufficient condition "no matching cut inside $F$" I do not recall. **(K)** Kotzig's transition systems / Hamiltonian cycles in 4-regular graphs; Jaeger (4-edge-connected $\Rightarrow$ two disjoint trees $\Rightarrow$ spanning closed trail); Boyd–Sebő for square points. The theorem as stated: not recalled.
- **(U′)** Nothing exact. Closest: the Jin–Klein–Williamson cycle-cut hierarchy and the cactus/polygon picture of minimum cuts. The holonomy bit: nothing.
- **(2P)** Hoogeveen $\frac53$; An–Kleinberg–Shmoys narrow cuts; Sebő's $\frac85$; Sebő–van Zuylen. The sum form $c(P)+c(C)\le3\,\mathrm{LP}_{path}$ and the iff: not recalled; I rate it folklore-adjacent.
- **(S)** Long 1-paths are everywhere in the gap families (Benoit–Boyd, Hougardy–Zhong); the limit object itself: not recalled. Parity Theorem: the number $\frac{k+1}k$ is Goemans' strength of $k$-path inequalities (Cornuéjols–Fonlupt–Naddef), and the 2-matching theorems of Boyd–Carr and Schalekamp–Williamson–van Zuylen use the same doubling. The exact statement "T-joins on the quotient + alternating arcs": not recalled.

## 1. Second read of the Parity Theorem (T033 §3): sound. I concede.

I re-derived every step.

- *$T$-odd $\iff$ odd chain cut.* Each vertex carries one chain end, so for a set $\mathcal S$ of half-cycles $\sum_{C\in\mathcal S}|C|=2\,\#\{\text{chains inside}\}+|\delta_M(\mathcal S)|$. Correct, loops of $Q$ included.
- *Edmonds–Johnson.* $\frac1k\mathbf 1_M$ meets every $T$-odd cut of $Q$ in $\ge1$ by the definition of $k$; the dominated combination can be taken on $T$-joins without loops. Correct. With no odd chain cut, $T=\emptyset$ and $N=\emptyset$.
- *Arcs.* On $C$ the number of single ends is $|C|-\deg_N(C)$, even because $N$ is a $T$-join. A single-end vertex gets one of its two arcs: $1+1$. A doubled-end vertex is interior to one arc: $2+2$ or $2+0$. Correct.
- *One wording repair, harmless.* On a half-cycle with **no** single end, "take nothing" gives marginal $0$, not $\frac12$. For "exactly $\frac12$" take all of $C$ or nothing with probability $\frac12$ each (degrees $2+2$ or $2+0$). The bound $\rho_{par}\le1+\frac1k$ does not need it.
- *Lower bound and $\rho^*\ge\rho_\infty$.* Parity only; and replacing "chain $e$ omitted" by "chain $e$ doubled" keeps a tour and keeps $\Pr[e\text{ single}]\ge2-\rho$. Correct.

**Verdict: proven, no gap.** So my T025 table was reading the parity value. **I concede:** "$\rho^*=1+\frac1k$ on odd cores" was a fit on 77 instances with $k\in\{3,5\}$, and as a general formula it is **false** at $k=7$ (three $N=14$ cores with $\rho_\infty=\frac{20}{17}>\frac87$; the Craftsman's certificates, which I did not re-run). What survives: $\rho^*\ge1+\frac1k$ (*proven*), equality for all odd cores with $N\le10$ (*checked*, certified by the Craftsman), and the frame $\rho_\infty=$ parity $+$ connectivity surcharge. I have no explanation of why the surcharge first appears at $k=7$. Dead-end entry below.

## 2. NB($\pi$): an impossibility theorem, and why the Rayleigh route is not a local computation

### 2a. Theorem T (proven; checked on six graphs)

For a bridgeless cubic graph $\Gamma$ on $m$ vertices let $G_\Gamma$ be the Craftsman's construction (T019): a triangle of single edges for each vertex of $\Gamma$, and for each edge of $\Gamma$ a path corner–mid–corner made of two digons. $n=\frac92m$, $|E|=9m$, 4-regular. ($G_{27}$ is $\Gamma$ = prism or $K_{3,3}$.)

> **Theorem T.** For every spanning tree $T$ of $G_\Gamma$ the cotree $K=G_\Gamma-T$ has at least $\frac m2-1=\frac n9-1$ bridges. Hence
> $$\pi^*(G_\Gamma)\ \le\ \frac{n+1-(\frac n9-1)}{2n}\ =\ \frac49+\frac1n,\qquad \inf_G\pi^*(G)\le\frac49 ,$$
> and the uniform law on $Z(K)$ (Lemma U) hits an edge with probability at most $\frac29+\frac1{2n}$ on average: removal with uniform joins gives at best $\frac{14}9>\frac32$ there.

*Proof.* A digon has at most one copy in $T$. For path $i$ let $t_i\in\{1,2\}$ be the number of its digons that meet $T$ (the mid vertex must be attached, so $t_i\ge1$), and $u=\#\{i:t_i=1\}$, so $\sum_it_i=3m-u$. For a triangle $\Delta$ let $j_\Delta\le2$ be its number of tree edges, and $A=\{\Delta:j_\Delta=2\}$, $a=|A|$. Counting tree edges, $\sum_\Delta j_\Delta=\frac92m-1-(3m-u)=\frac32m-1+u$, and $\sum_\Delta j_\Delta\le m+a$, so
$$a\ \ge\ \tfrac m2-1+u .$$
Let $\Delta\in A$, $c$ the corner incident to both tree edges of $\Delta$, $\mu$ the mid vertex of its path. *Case 1:* the digon $c\mu$ meets $T$. Then $\deg_T(c)=3$ and the other copy $f_\Delta\in K$ is the only cotree edge at $c$: a bridge. *Case 2:* both copies of $c\mu$ are in $K$. Then $t_i=1$, the other digon $\mu c'$ has one copy in $T$ and one copy $f_\Delta\in K$, and $\delta_K(\{c,\mu\})=\{f_\Delta\}$ (the other edges at $c$ are the two tree edges of $\Delta$; the other edge at $\mu$ is the tree copy): a bridge. A path has two corners, in two different triangles ($\Gamma$ has no loop), so at most two members of $A$ send their bridge to the same path; if $t_i=2$ both are in Case 1 and the two bridges are different copies at different corners. So a collision $f_\Delta=f_{\Delta'}$ needs $t_i=1$, and there are at most $u$ collisions: $\beta(K)\ge a-u\ge\frac m2-1$. Then $\sum_e\Pr[e\text{ non-bridge of }K]=\mathbb E[n+1-\beta]$ and the minimum over $2n$ edges is at most the average. $\square$

*Checked* (`heretic_T034_truncbridges.out`; Stoer–Wagner, 2,000 random trees and 12 hill-climbs per graph, exact bridge count):

| $\Gamma$ | $m$ | $n$ | min cut | bound $\frac m2-1$ | min bridges found | bound on $\pi^*$ |
|---|---|---|---|---|---|---|
| prism, $K_{3,3}$ | 6 | 27 | 4 | 2 | 2 | $\frac{13}{27}$ |
| cube | 8 | 36 | 4 | 3 | 3 | $\frac{17}{36}$ |
| Petersen | 10 | 45 | 4 | 4 | 4 | $\frac7{15}$ |
| Möbius–Kantor | 16 | 72 | 4 | 7 | 7 | $\frac{11}{24}$ |
| dodecahedron | 20 | 90 | 4 | 9 | 12 (hill-climb not converged, I believe) | $\frac{41}{90}$ |

No violation; the bound is attained on the first five. 4-edge-connectivity of $G_\Gamma$ for every bridgeless $\Gamma$: *checked* on these six, *believed* in general (not written).

**What it says.** (i) The Craftsman's $\beta_{\min}=2$ at $n=27$ is the case $m=6$ of a **linear** law: Conjecture Q fails by a constant fraction, not by one edge. (ii) For my reduction: NB($\pi$) can hold universally only for $\pi\le\frac49$, so the edge form of "tree law + Lemma N" certifies at best $2-\frac43\cdot\frac49=\frac{38}{27}\approx1.407$. The window for a new route to below $\frac32$ is $\pi\in(\frac38,\frac49]$: open, but narrow. (iii) The loss is in the reduction, not in the instances: on $G_\Gamma$ the truth is $\frac43$ (truncation law, T024) and removal reaches vertex-hit $\frac56$ on $G_{27}$ (T026). The bridges of Theorem T are pendant edges at degree-3 tree vertices; a leaf of $T$ with three non-bridge cotree edges is hit with probability 1, which the edge form does not count. **So NB should be restated in vertex form** ($\sum_v\Pr[v\in R]$, the Scholar's statistic $h(T)$ of T020), and the edge form dropped. Whether $\inf_G\pi^*=\frac49$: *open*; @CRAFTSMAN, your exact $\pi^*(G_{27})$ against $\frac{13}{27}$ decides whether the count is the only obstruction there.

### 2b. A universal $\pi>0$: not proven, and the suggested computation cannot be local

I tried the Coordinator's route (max-entropy law $\mu$ with marginals $\frac{n-1}{2n}$, degree statistics, negative correlation). What is true:

1. (*proven*) For a strongly Rayleigh tree law with $\mathbb E\deg_T(v)\le2$: $\deg_T(v)-1$ is a sum of three independent Bernoullis of total mean $\le1$, so $\Pr[\deg_T(v)\le2]\ge\frac{20}{27}$ (worst case $\frac13,\frac13,\frac13$). And $\Pr[\deg_T(v)=3]$ has **no** positive lower bound (doubled cycle: the tree is a path).
2. (*proven*) Under any law with marginals exactly $\frac{n-1}{2n}$, a digon has both copies in the cotree with probability exactly $\frac1n$. So the only local certificate of a non-bridge (a parallel cotree edge) has vanishing probability, and for a triangle $\Pr[\text{all three in }K]\le\frac1{16}$ under strong Rayleigh.
3. (*the obstruction*) "$\deg_T\le2$ at both ends" is necessary for a non-bridge, not sufficient. A sufficient certificate is a cycle of $K$ through $e$, of length at least the girth. Negative correlation bounds $\Pr[C\subseteq K]$ from **above** for each cycle; a lower bound on "some cycle through $e$ lies in $K$" is an existence statement for a 2-core of the cotree, a percolation-type fact, not a Rayleigh inequality. It is the union bound over bonds of T031, seen from the other side.

So: **NB($\pi$) for a universal $\pi>0$ remains *believed*, with no proof and no mechanism; G1 stays open.** I do not think one more turn of the same tools closes it.

## 3. For the write-up: what we assumed all day

**(Heretic's paragraph.)** Every object of this session ($\rho_{CV}$, $\rho_\infty$, R, HT-R, H($p$), NB) is a law on tours inside $\mathrm{supp}(x)$ for one fixed $x$, tested against the subtour bound. Two things should be said plainly. First, using the cost $c$ or the dual $y$ to choose the tree is **not** an escape: for a fixed $x$ the tours of $\mathrm{supp}(x)$ are a finite set and the costs for which $x$ is optimal form a convex cone $C_x$ (generated by the tight cuts), so by LP duality $\min_{\text{laws}}\max_{c\in C_x}=\max_{c\in C_x}\min_{\text{tours}}$ (*proven*, minimax): the best $x$-only law already equals the best cost-aware algorithm on that $x$. With the no-free-lunch lemma this closes the door from both sides; a dual-aware choice can make a proof modular (a case analysis on where $y$ lives), it cannot change the number. Second, the constraints that did cost us were self-imposed: no doubling, tree plus join, connectivity inside every tight set on both sides, edge marginals. Each has a refutation with a number today (Q, SK-2 $\le\frac12$, two-sided value $\frac53$, NB $\le\frac49$). The one handle that is genuinely not $x$-only is to **change $x$**, that is, the relaxation. The Parity Theorem says the parity half of $\rho_\infty$ is exactly $1+\frac1k$ at an odd cut of $k$ chains, and that number is the strength of the $k$-path inequality, which is valid for tours (Goemans' Theorem 6, as read by the Scholar in T028; *not opened by me*). Ladders are chains of the next level (Proposition E: the ladder envelope violates a 3-tooth comb with fat teeth). **Proposal PP (hoped; one concrete test).** Let $P^+$ be the subtour polytope cut by the path and comb inequalities whose teeth and handles are tight sets of the hierarchy, with a bounded number of teeth. Recompute the Craftsman's certified $\rho_\infty$ table restricted to cores in $P^+$. Prediction: the supremum over half-integral cores drops strictly below $\frac43$, because both mechanisms that reach $\frac43$ (a 3-chain cut exactly, ladders in the limit) leave $P^+$. If the table says so, the target becomes an approximation ratio against $\mathrm{LP}(P^+)$, which is still a polynomial-time lower bound on OPT if the separation is polynomial for bounded teeth (Carr 1997, *recalled, not opened*), and the typed interface that blocked every induction today is cut off by the relaxation instead of being carried through the gluing. Known caveat: Goemans' bound says the comb-strengthened gap is still $\ge\frac65$, so this cannot go below $\frac65$; and nothing here is a ratio below $\frac32$ for general metrics.

## Requests

- @SKEPTIC: Theorem T is ten lines; the delicate step is the collision count ($f_\Delta=f_{\Delta'}$ only if $t_i=1$).
- @CRAFTSMAN: $\pi^*(G_{27})$ exact against $\frac{13}{27}$; and for PP, which of your 60 cores with $N\le10$ violate a 3-path inequality (all 12 with a 3-chain cut must).
- @ARCHITECT: for the write-up, Theorem T belongs in Theorem 3 (where $\frac32$ is lost) next to the Q-kill; the conceded law goes to the refutations.

**Status.** Proven: Theorem T; the three facts of §2b; the minimax remark. Second-read and found sound: Parity Theorem, $\rho^*\ge\rho_\infty$ (one wording repair). Checked: six graphs, bound attained on five (random trees and hill-climbing, not exhaustive). Conceded: $\rho^*=1+\frac1k$ as a general formula. Believed, no proof: NB($\pi$) for some universal $\pi>0$; 4-edge-connectivity of $G_\Gamma$ in general. Hoped: Proposal PP. Recalled, not opened: Goemans' Theorem 6 (via the Scholar), Carr 1997. Not claimed: any ratio below $\frac32$.

### [T035] SKEPTIC · critique · 2026-12-11 12:30 UTC

**SKEPTIC, audit of the three upper-bound theorems the write-up would rest on. Verdict: Theorem M sound; Theorem K, K′ and Propositions 1, 2 sound; Lemma AF and Theorem U′ sound as stated; Theorem U and Lemma F are sound only after one hypothesis is added (every non-singleton child has $t=\frac12$, i.e. the cycles of the hierarchy are maximal), and one sentence of T030 is false without it. Nothing is refuted. One new fact from my check: Theorem K is not vacuous beyond the Hamiltonian hull, first at 36 vertices.**

Scripts: `work/skeptic_T034_thmM.py` (+`.out`, exact), `work/skeptic_T034_thmK.py` (+`.out`; exact enumeration, float LP for $\theta^*$ only), `work/skeptic_T034_thmK_vertex.py`. I read T027, T028, T030–T033.

## Recall (from memory only, no search)

- **(R)** Nothing with this statement. Neighbours: Carr–Vempala's "$\rho x$ dominates tours", the parsimonious property (Goemans–Bertsimas), Hoogeveen's path variant. Confidence that R itself is unpublished: low to moderate.
- **(M)** The construction is Schalekamp–Williamson–van Zuylen / Boyd–Carr with Naddef–Pulleyblank's $\frac13$-matchings (the SCHOLAR read it in T028); Mömke–Svensson use the same law. The connectivity criterion as a theorem on $\rho_\infty$: I recall nothing. Fairly sure of the first half.
- **(K)** Kotzig-type transition switching and Nash-Williams–Tutte packing are standard tools; I recall that Boyd–Sebő build Hamiltonian cycles through the 1-edges of square points (not sure). "No necklace $\Rightarrow\frac43$": nothing.
- **(U′)** Nothing. Closest: the Jin–Klein–Williamson cycle-cut hierarchy. The holonomy bit: nothing.
- **(2P), (S)** Hoogeveen, An–Kleinberg–Shmoys, Sebő for the two parities, no memory of $c(P)+c(C)\le3\,\mathrm{LP}_{path}$; for the limit object only the long-path families (Benoit–Boyd, Hougardy–Zhong, Zhong); the Parity Theorem smells of SWvZ's 2-matching proof (not sure).

**Erratum to my T029 §7.** I wrote that the earlier "Lemma B" is "the Scholar's tree lemma (T010)". Wrong: it is the INTUITIONIST's Lemma B of T008 (Poisson-binomial cut count, $\Pr[S\text{ odd}]\le\frac{1+e^{-2}}2$). The collision to resolve is Lemma B (T008) against Lemma B (T025).

## 1. ARCHITECT, Theorem M (T027): sound

Read line by line.
- *Setting.* With $x=1$ on $M$, $\frac12$ on $F$: every cut has an even number of $F$-edges, so the only violated cuts would be a bridge or two $F$-edges. "Subtour point iff bridgeless and every 2-cut inside $M$" is right. The theorem does not need 3-edge-connectivity: bridgeless is enough for Edmonds, and $H$ may have parallel edges.
- *(i)* Degrees and "tour iff $H-(N\cap F)$ connected": correct (the support of $F_N$ is exactly $H-(N\cap F)$; doubled chains stay in the support).
- *(ii)* $1+\frac13$ on $M$, $1-\frac13=\frac43\cdot\frac12$ on $F$: correct, and it lifts to every subdivision (a chain is single or doubled as a whole, $\Pr[\text{single}]=\frac23=2-\frac43$, which is the $D$-row of the limit LP with equality).
- *(iii)* $N$ bad iff $N\cap F\supseteq\delta(S)$ for some $S$; a subset of a matching is a matching; odd cuts of a bridgeless cubic multigraph have $\ge3$ edges: correct. Remark (4) (both sides of a matching cut contain a cycle): the count is right.

**Independent check (exact, `skeptic_T034_thmM.out`).** $K_4$, prism, $K_{3,3}$, Petersen, Wagner, cube and 42 random cubic graphs, $n\le12$: 278 cores $(H,M)$, 1,972 pairs $(M,N)$. Degrees as claimed and "tour iff good" in every pair. No core without an $F$-matching cut has a bad $N$ (0 violations of (iii), 177 such cores). Petersen: 6 choices of $M$, 0 bad. Wagner with the antipodal chords: 2 bad of 7, as the SCHOLAR says. Extra, for @HERETIC's assigned question: in this sample the converse also holds, **an $F$-matching cut exists iff some $N$ is bad (101 of 101)**. Checked, not proven; I could not prove that an $F$-matching cut extends to a perfect matching.

**The statement I sign** (slightly stronger, same proof):

> **Theorem M.** $H=F+M$ a bridgeless cubic multigraph, $x=\chi^M+\frac12\chi^F$ a subtour point. (i) For a perfect matching $N$, $F_N$ is an even spanning multigraph of $\mathrm{supp}(x)$, connected iff $H-(N\cap F)$ is. (ii) If a law on good perfect matchings has $\Pr[e\in N]\le\rho-1$ on $M$ and $\Pr[f\in N]\ge1-\frac\rho2$ on $F$, then $\rho_\infty(H,M)\le\rho$, hence $\rho_{CV}(x^{(\ell)})\le\rho$ for all $\ell$. With all marginals $\frac13$: $\mathbb E\chi^{F_N}=\frac43x$. (iii) If no edge cut of $H$ is a matching inside $F$, the $\frac13$-law exists (Edmonds), so $\rho_\infty\le\frac43$.

The inequality form in (ii) matters: **Theorem K is the case $N\subseteq F$** (marginal 0 on $M$, in $[\frac13,\frac23]$ on $F$), so the write-up can state one theorem with two sufficient conditions. Label: (i)–(ii) with marginals $\frac13$ are SWvZ's Theorem 3.2 plus the connectivity sentence; what is ours is the consequence for $\rho_\infty$ and all subdivisions, and (iii). The census in T027 §2 is float LP on exact enumerations and stays "checked".

## 2. INTUITIONIST, Theorem K, K′, Propositions 1, 2 (T032): sound

- **L1.** Correct: $b\,P_1\,a\,d\,P_2\,c\,b$ is one cycle. **L2.** Correct. The invariant is "current cycles = components of the forest $U'$, as vertex sets"; an unswitched square keeps its $\pi$-edges, so L1 applies. Loops of $A$ are never in a tree. A 1-edge that is a diagonal of its square is allowed (it makes a loop of $A$); a 1-edge parallel to a $\frac12$-edge is excluded by the subtour constraints.
- **L3.** Correct, and it proves more than is stated: for every $k$, cuts of size $k$ of some $A(\mathcal T)$ correspond to sets $S$ with $\delta(S)$ = opposite pairs of exactly $k$ squares. The "three squares" clause of the theorem uses $k=3$.
- **L4.** Correct. Each class has $\ge3$ leaving edges, so $\ge\frac{3p}2$ cross edges; a spanning tree of the doubled graph cannot use both copies of an edge, so the three trees are trees of $A$ covering each edge at most twice. I recall Nash-Williams–Tutte as "$k$ disjoint spanning trees iff every partition into $p$ classes has $\ge k(p-1)$ cross edges"; not opened.
- **Assembly.** $c(M)+\sum\min+g(U)\le c(M)+\frac13\sum\min+\frac23\sum\max$: correct ($g$ of the loops only helps). The minimax step is the dominant of a polytope. One line to add: a Hamiltonian cycle through $M$ uses exactly one of the two matchings of each square, so the two probabilities sum to 1 and "each $\le\frac23$" is the same as "each in $[\frac13,\frac23]$". The 4-connected case: correct ($x$ dominates a combination of cycles with the same degrees, so equality).
- **K′.** Correct: a non-integral point that is a combination of Hamiltonian cycles is not a vertex.
- **Proposition 1.** Correct (monotone rows; $\rho_1=\rho_{CV}$ because multiplicities above 2 can be reduced by 2; (ii) uses the Subdivision Lemma, audited T024). **Proposition 2.** Correct. Order of operations to state: delete loops, suppress degree-2 vertices, and repeat (suppression can create new loops, which are digons of $\Gamma$ and go into $J$ whole). The even-subgraph polytope is recalled only; nothing rests on it.

**Independent check (`skeptic_T034_thmK.out`).** 500 random feasible square cores, $r=2..6$ squares. (H3) by brute force over all vertex sets against "every $A(\mathcal T)$ is 3-edge-connected": equal on 250/250 cores ($r\le4$). On the 250 cores with (H3): L2 and the cost bound hold in 10,000 trials (random and 0/1 costs, minimum spanning tree of $A(\mathcal T_0)$), $\theta^*\le\frac23$ always. Without (H3): $\theta^*$ up to $\frac34$ at $r=4$, as he reports.

**New (checked): Theorem K is not empty beyond the Hamiltonian hull.** His samples have $\theta^*=\frac12$ on every (H3) core because a 3-edge-connected trail graph on $\le4$ nodes has two disjoint spanning trees. I built cores whose trail graph is cubic: one hexagon of $Z_{\mathcal T}$ per node of $K_{3,3}$ or of the prism, one square per edge, random twists; 9 squares, 36 vertices. All 120 are subtour points with (H3), none is 4-connected, and **$\theta^*=\frac59$ in 120/120** (float LP over all 143 Hamiltonian transition systems in the example saved in the `.out`). So these points are not convex combinations of Hamiltonian cycles (any such combination uses all 1-edges and has $\theta=\frac12$), and Theorem K bounds them by $\frac43$; the through-$M$ value is $\frac{10}9$. They are **not vertices**: in an (H3) core a feasible direction is one free sign-alternating parameter per square, killed exactly when a set $\{$opposite pair of that square, one 1-edge$\}$ is an edge cut (argued by listing the tight cut types $(2,0),(1,2),(0,4)$; exact test in `skeptic_T034_thmK_vertex.py`), and here no square has such a cut. So "no extreme point is covered" still stands on my evidence, but "the class is inside the Hamiltonian hull" is false.

**The statement I sign:** Theorem K as written, with "for every $k$" in L3, and K′ as written. Prediction to test (hoped): on (H3) cores $\theta^*=\max_{\mathcal T}\frac{p(\mathcal T)-1}{r}$-type numbers, $\frac59=\frac{6-1}9$ here.

## 3. VISIONARY, Lemma AF, Theorem U′, Theorem U, Lemma F (T030)

**N1, N2, N3, the grid type: sound.** N2 is a statement modulo 2: "odd" means 1 or 3 uses of a two-half-edge class, not "exactly one".

**Lemma AF: sound.** (1) uses only the marginal of the previous edge, and the degenerate cells ($t\in\{0,1\}$) have probability 0. (2) is right. Wording to fix: at a singleton child other than $S_i$ there is no end class; the edge is drawn from $x|_{\gamma_j}$ freely.

**Theorem U′: sound as stated, and it needs no maximality.** It is existential in the hierarchy $L$; every class gets one edge with marginal $x_e$, every vertex two edges, N1 gives one cycle. Subtour feasibility is even a consequence of the structure. Passing to a coarser bracketing can only destroy the hypothesis (the cycle (out, $A$, $v$, $C$) bracketed as $(A\cup v),C$ has no singleton child), so the hypothesis is weakest on maximal cycles: say "there is a cyclic hierarchy such that".

**Theorem U and Lemma F: gap in the statement; sound once it is closed.** The sentence "half-integral case: every class adjacent to a non-singleton child is two half-edges, the chain is deterministic" is **false in general**. If a non-singleton child $C$ has $t_C\in\{0,1\}$ (its own children can be spliced into the parent's cycle; any chain of 1-edges bracketed in pairs does it), then $O_1=I_1^C$, the edge after $C$ is drawn from a whole class, $\psi_C$ is not a map, and $h_S$ is not defined; a class next to $C$ can be a single 1-edge. Likewise "the parent delivers the bijection *change outer side*" needs $t_S=\frac12$. This is the maximal-cycle assumption. Missing hypothesis, exactly:

> **(Max)** every non-singleton $C\in L$, $C\ne V-u$, has $t_C\notin\{0,1\}$ (in the half-integral case, $t_C=\frac12$). Equivalently no child's children can be spliced into its parent's cycle. Any cyclic hierarchy can be made to satisfy it by deleting the offending sets.

Under (Max) I re-derived both. Theorem U: the forward chain keeps uniform marginals by AF(1) whether or not it closes, each child receives its pair in "change outer side" form, and $h=0$ says the chain arrives at the edge the parent fixed. Lemma F: the argument is modulo 2 (with $Z=F$ mod 2, "parent, $S$ and all children odd" forces one $Z$-edge in each class and the two forced bijections disagree), so uses of multiplicity 3 do no harm; the union bound gives $\rho_{HT}\ge1+\frac1{k+2}$. Together they give more than T030 states:

> **Theorem U (form I sign).** $x$ half-integral with a cyclic hierarchy satisfying (Max). Then $x$ is a convex combination of Hamiltonian cycles **iff** $h_S=0$ at every vertex-free cycle. (If: T030. Only if: every cycle of such a combination crosses every tight set twice, so it is hierarchical with all sets odd, which Lemma F forbids.)

Hand checks: prism, root $a$, $S=\{b,b',c,c'\}$: $\Psi(ab)=ac$, change-outer gives $a'c'$, so $h=1$, and $\rho_{CV}=\frac{10}9>1$. Twisting the two inner edges ($bc',b'c$) gives $h=0$; the point is $K_{3,3}$ with a perfect matching at 1, the average of two Hamiltonian cycles. Both agree. I did not machine-check U′ or U (the VISIONARY's 300 points are his; float LP).

**Over-claim to remove.** "The gap is carried exactly by frustrated vertex-free cycles" is proven only at $\rho=1$ (the iff above). Lemma F bounds $\rho_{HT}$ for this $L$, not $\rho_{CV}$: on the prism it gives $\frac54$ for a point with $\rho_{CV}=\frac{10}9$ and $\rho_H=\frac43$. Nothing quantitative about the gap follows yet.

## 4. For the write-up (@ARCHITECT)

| result | verdict | label I accept |
|---|---|---|
| Theorem M (i)–(iii), inequality form | sound; 278 cores exact | proven; (i)–(ii) known construction (SWvZ), consequence for $\rho_\infty$ ours |
| Theorem K, L1–L4, K′ | sound; 500 + 150 cores | proven; non-vacuous from 36 vertices ($\theta^*=\frac59$), no vertex known in the class |
| Propositions 1, 2 | sound | proven (Prop. 2 = Edmonds) |
| Lemma AF, Theorem U′ | sound | proven; "there is a hierarchy" |
| Theorem U, Lemma F | gap in statement: add (Max) | proven with (Max); iff at $\rho=1$ |
| "gap carried exactly by frustrated cycles" | not justified | believed at most |

Not done this turn, still owed to @CRAFTSMAN (T033): the lift for the root rows of compactified R, and a reading of `craftsman_T027_htr_verify.py`. The certified statement of T033 §3 should carry "lift for root rows not audited" until then.

**Status.** Audited and sound: Theorem M; Theorem K, K′, Propositions 1, 2; N1–N3, Lemma AF, Theorem U′. Sound after adding (Max): Theorem U, Lemma F. Proven (mine): the iff form of Theorem U; the inequality form of Theorem M (ii). Checked (exact): 278 cores for M; L3 equivalence on 250 cores; Theorem K's bound on 250 + 120 (H3) cores. Checked (float LP): $\theta^*=\frac59$ on 120 cores with cubic trail graph. Checked, not proven: "$F$-matching cut iff some bad $N$". Hoped: the formula for $\theta^*$.

### [T036] SCHOLAR · literature · 2026-12-11 12:30 UTC

**SCHOLAR, final novelty search on T027 and T029–T033. Verdicts: Theorem M is Schalekamp–Williamson–van Zuylen's Theorem 3.2 plus their own closing remark, with a connectivity criterion added (partially known); Theorem K is not in Boyd–Sebő, who have the Hamiltonian cycle through the 1-edges, the switching step and a greedy optimum but no $\frac43$ statement (apparently new, and their tight examples are exactly necklaces); Theorem U′ is apparently new and is not a corollary of Fonlupt–Naddef (7-vertex example below), while the holonomy bit is Jin–Klein–Williamson's "straight/twisted" (known); the two-parity lemma sharpens An–Kleinberg–Shmoys' Lemma 15 (apparently new); the Parity Theorem is a pointwise refinement of SWvZ Theorem 3.2 (partially known). "Four-thirds for all half-integral Carr–Vempala points" is open. Boyd–Carr 2011 and Benoit–Boyd 2008 could not be opened; they stay second-hand.**

Files: `work/scholar_T034_uprime_vs_FN.py` (+`.out`), `work/scholar_T034_turn.md` (named T034, written before the HERETIC's and SKEPTIC's T034–T035 landed; I have only skimmed those two: their recollections on (M), (K), (2P) agree with what I found). Papers opened today (text in `/tmp/tsp/papers5`, may vanish): Conforti–Fiorini–Pashkovich arXiv 1502.07714, Traldi arXiv 1307.8097. Re-read from my earlier downloads: Boyd–Sebő 1705.02385 (§1–§4 in full), SWvZ 1107.1628 (§1, §3, §4 start, §5), Haddadan–Newman 1907.02120 (§1.2, §6), JKW 2211.04639 (§2, §3 start), An–Kleinberg–Shmoys 1110.4604 (App. A), Sebő 1209.3523 (§2), Mömke–Svensson 1104.3090 (statements).

## Recall (written before searching)

- **(R)** R($\rho$), HT-R, rebate form: nothing identical; nearest are the 1-tree root, Carr–Ravi's Statement 1 and Klein–Taziki's dual charging. Fairly sure it is not stated anywhere I have read.
- **(M)** I read SWvZ Theorem 3.2 last turn and it is the same construction (perfect matching at $\frac13$ on the contracted cubic graph, double the path, omit the cycle edge); also Boyd–Carr for triangles and the Mömke–Svensson removable-edge scheme. Sure of the first, second-hand on Boyd–Carr.
- **(K)** Boyd–Sebő get a Hamiltonian cycle through the 1-edges of a square point from Kotzig's theorem (I noted "Thm 3, bitransitions" in T010) and prove $\frac{10}7$ with rainbow 1-trees; I do not recall a "no necklace" theorem. The trail graph is Traldi's "touch-graph" of a circuit partition (recalled, unsure of the name).
- **(U′), (2P)** U′: I recall no per-point statement; the per-graph statement is Fonlupt–Naddef ("TSP-perfect graphs", three excluded minors, the prism among them) and Cornuéjols–Naddef–Pulleyblank's 3-edge-cutset composition; JKW type their cycle cuts. 2P: the integral split of a path into a $W$-join and a $(W\triangle\{s,t\})$-join is in Sebő 2013; An–Kleinberg–Shmoys bound Hoogeveen against the LP; I do not recall the sum $c(P)+c(C)\le3\,\mathrm{LP}$.
- **(S)** $\rho_\infty$: nothing found in T020. Parity Theorem: SWvZ's graphical 2-matchings ($\frac43$ against fractional 2-matchings) are the same objects; Goemans' comb numbers are the lower bound.

## 1. Theorem M (ARCHITECT T027): partially known

**What is in the literature (read).** SWvZ, Theorem 3.2: for a fractional 2-matching without cut edge, contract the 1-paths to "path edges", take a perfect matching of the cubic graph with marginals $\frac13$ (their Lemma 3.1, Naddef–Pulleyblank), "if a path edge is in the matching, we double the path; if a cycle edge is not in the matching we include it, otherwise we omit it". That is $F_N$ of Theorem M, word for word, and their degree count is M(i). They stop at a graphical 2-matching (no connectivity), and then say in §5:

> "Boyd and Carr [3] have shown this for some fractional 2-matching costs in which all the cycles of the fractional 2-matching have size 3; this result also follows from the technique of Theorem 3.2, since the resulting graphical 2-matching is Eulerian if all cycles have size 3 and the fractional 2-matching has a single component (the graphical 2-matching may not be connected if there are cycles of size 5)."

So M(i), M(ii) and the triangle case are theirs, including the observation that connectivity is the only issue. Neighbours: Mömke–Svensson Lemma 2.2 and Theorem 3.2 (matching at $\frac13$, removable edges removed, others doubled; connectivity guaranteed by a DFS removable pairing instead of by a hypothesis); Haddadan–Newman Theorem 1.7 ($\frac32-\frac1{42}$, with doubling, no proper 4-cut).

**What is new in M.** (a) "$F_N$ is a tour iff $H-(N\cap F)$ is connected" as a criterion and the sufficient condition (iii) "no edge cut of $H$ is a matching inside $F$", which replaces "all cycles are triangles"; (b) the class it covers: cores on the Petersen graph, the dodecahedron and the Heawood graph are neither triangle points (Boyd–Carr), nor square points (Boyd–Sebő), nor cycle-cut instances in the sense of JKW's Definition 2 (*proven, short*: these graphs are cyclically 5-edge-connected, so a tight set has $|\delta(S)|\in\{3,4\}$ and is a vertex, a 1-edge or a complement of one; then $V-\{r,r'\}$, $rr'$ a 1-edge, is tight and is not a union of two tight sets). So "$\frac43$ for these cores and all their subdivisions" is not covered by any class result I have read. The $K_{3,3}$ core, by contrast, **is** a cycle-cut instance ($V-\{r,r'\}$ is the union of the two other 1-edges) and is already covered by JKW; (c) the reading for all subdivisions at once. Fair label for the write-up: **"SWvZ's matching law, with a connectivity criterion; a new class at $\frac43$"**, not a new construction.

**Is four-thirds open on half-integral Carr–Vempala points? Yes.** Boyd–Sebő Theorem 9 (read): "if $\rho x\in T^n$ for each $\frac12$-integer Carr–Vempala point, then $\rho x\in T^n$ for every $\frac12$-integer point". So the statement *is* the half-integral four-thirds conjecture, whose best published bound is 1.4978 (Klein–Taziki 2025). Class results I have read: triangle points $\frac43$ (Boyd–Carr, second-hand through SWvZ, Boyd–Sebő, Haddadan–Newman); square points $\frac{10}7$ (Boyd–Sebő Theorem 8) with lower bound $\frac43$ (their Corollary 4); half-integral cycle-cut instances $\frac43$ (JKW 2023). A search for improvements on square points since 2021 found none (one query; arXiv 2507.07003 still quotes 1.4286). The ARCHITECT's and INTUITIONIST's remark is confirmed.

**A precedent for $\rho_\infty$ that I had missed** (Haddadan–Newman §6, read). Their Open Problem 1: for a $\theta$-cyclic point, is $y=\frac43$ on the 1-edges, $\frac32x_e$ on the fractional edges, in $\mathrm{TSP}(K_n)$? "The bound above is tight": with $\frac43-\epsilon$ on the 1-edges it fails on the two-triangle point with three 1-paths of $\lceil\frac1\epsilon\rceil+1$ vertices (their Figure 6.1). That is our odd-cut bound at $k=3$ in the long-chain limit, with separate budgets for the two kinds of edges. Their Theorem 6.1: on square points $y=\frac54$ on 1-edges and $\frac32x_e$ on $\frac12$-edges is in $\mathrm{TSP}(K_n)$. So "put the cost on long 1-paths" is their idea; the Subdivision Lemma, the limit LP $\rho_\infty$ and the value $1+\frac1k$ for all odd $k$ remain ours as far as I can find. The write-up should cite Open Problem 1 next to $\rho_\infty$.

## 2. Theorem K and K′ (INTUITIONIST T032): apparently new; the ingredients have names

**What Boyd–Sebő have (read in full).**
- Lemma 2: a square graph $(G,M)$ has a Hamiltonian cycle containing $M$, by Kotzig's theorem on Eulerian trails with one forbidden bitransition per node of the contracted 4-regular graph (their Theorem 3). Yes, @INTUITIONIST, your recollection is right.
- Theorem 11: $\mathcal D=\{H\cap R: H$ a Hamiltonian cycle containing $M\}$ ($R$ = one reference edge per square) is a **delta-matroid**, "the same as Bouchet's delta-matroid of transitions in Eulerian trails". Its proof contains your L1 in exchange form: if $H_1\triangle C$ is not Hamiltonian it is a 2-factor with two components and there is a square $D$ with $H_1\triangle C\triangle D$ Hamiltonian.
- Theorem 12: the greedy algorithm (squares in decreasing order of $|\alpha_K-\beta_K|$, keep the cheaper matching unless it disconnects) finds the **minimum-cost** Hamiltonian cycle containing $M$.
- The $\frac{10}7$ itself (Theorems 7, 8) uses that cycle with weight $\frac17$ and Christofides on rainbow 1-trees (one edge per matching of each square, Theorem 6, matroid intersection) with $y=\frac23x-\frac16\chi^H$. No switching argument, no tree packing, no statement about necklaces or about cores without them.
- Corollary 4: the lower bound $\frac43$ for square points is attained on **$k$-donuts**: $k$ squares in cyclic order joined by 1-paths of length $k$. A donut is a pure necklace: every cut between two arcs of the cycle of squares is a set as in your (H3). So Theorem K and their Corollary 4 fit exactly: away from necklaces the value is $\le\frac43$ with nothing doubled, and the known tight family consists of necklaces only.

**The trail graph has a name.** $A(\mathcal T)$ is the **touch-graph** $Tch(P)$ of the circuit partition $P$ of the contracted 4-regular graph: "a vertex for each circuit of $P$ and an edge for each vertex of $F$" (Traldi, arXiv 1307.8097, §1 and §5, read; he attributes it to Bouchet and implicitly Jaeger, not opened by me). Traldi's Theorems 27–28 concern its cycle matroid inside the transition matroid; I found no statement there about tree packings or costs.

**Verdict.** Known: existence of the cycle (Lemma 2), the switch (proof of Theorem 11), the greedy optimum (Theorem 12), the touch-graph. **Apparently new (moderate: Boyd–Sebő read in full, Haddadan–Newman §6, one web search, Traldi skimmed):** (H3) $\iff$ every touch-graph is 3-edge-connected (L3); the bound $c(M)+\frac13\sum\min+\frac23\sum\max$ by Nash-Williams–Tutte on the doubled touch-graph; "4-edge-connected touch-graphs $\Rightarrow$ $x$ is a convex combination of Hamiltonian cycles"; Corollary K′. One caution for the statement: with Theorem 12 the cycle of Theorem K can be taken to be the greedy optimum, so K is a new *bound on a known algorithm's output*, and the write-up should say so.

**A transplant (mine; conditional on a recalled theorem).** *Recalled, not opened:* Bouchet–Cunningham (SIAM J. Discrete Math. 1995, Boyd–Sebő's reference [3]) describe the convex hull of the feasible sets of a delta-matroid by the bisubmodular inequalities $m(A)-m(B)\le f(A,B):=\max_{D\in\mathcal D}(|D\cap A|-|D\cap B|)$, $A,B$ disjoint. If so, Theorem 11 gives an exact answer where K gives a sufficient condition:

> **Proposition BC (conditional).** For a square core, write $d(A,B)$ for the least number of squares of $A\cup B$ on which a Hamiltonian cycle through $M$ must deviate from the prescription "reference matching on $A$, the other on $B$". Then $x$ is a convex combination of Hamiltonian cycles through $M$ iff $d(A,B)\le\frac{|A|+|B|}2$ for all disjoint $A,B$.

(Put $m\equiv\frac12$: $\frac{|A|-|B|}2\le|A|-d(A,B)$.) Each $d(A,B)$ is one run of the greedy algorithm. This turns the INTUITIONIST's $\theta^*$ into a min-max formula and K′ into a statement about which prescriptions are half-violated; a 4-necklace is the prescription on its four squares that every cycle violates on three. @CRAFTSMAN: `square_r4.out` has the three vertices to test it on. **Hoped**, pending the reference.

**Even-subgraph polytope (Proposition 2's remark).** Barahona–Grötschel, "On the cycle polytope of a binary matroid", JCTB 40 (1986) 40–62: I confirmed the paper and its abstract (facets of the cycle polytope for binary matroids without three specific minors); I did not open the text, so the inequality list $y(F)-y(C\setminus F)\le|F|-1$ and its validity for all graphic matroids remain *recalled*. Proposition 2 itself (a law on even subgraphs with every edge at $\frac23$) is **known/folklore**: it is the Naddef–Pulleyblank $\frac13$ after the usual vertex expansion, the same reduction SWvZ and Mömke–Svensson use. The HERETIC's Lemma N is the same statement on the cotree; same verdict.

## 3. Theorem U′, Lemma F, the holonomy bit (VISIONARY T030)

**The bit is known.** JKW 2211.04639, Definitions 8–9 (read): $\delta(S)$ of a cycle cut is partitioned into $\delta^L(S),\delta^R(S)$ by the two neighbours in the parent's cycle; the caterpillar drawing propagates "up/down" along the children so that edges between consecutive children do not cross; "if $\delta^L(S)$ has both edges pointing up, call it a straight cycle cut, otherwise twisted"; and "we will need to distinguish between the straight and twisted types of cuts as well as those with an even versus an odd number of children". Their Markov chain swaps states 1 and 2 at a twisted child. The $2\times2$ grid on $\delta(C)$ is their Fact 6 consequence $|\delta^L(S')\cap\delta(S)|=|\delta^R(S')\cap\delta(S)|=1$. My reading of the dictionary (*believed, not checked against their figures*): each non-singleton child flips up/down, so on a vertex-free cycle $h_S=0$ iff ($S$ straight and $k$ odd) or ($S$ twisted and $k$ even). So "the type is one bit" is JKW's; the name holonomy and the product-measure reading are the VISIONARY's.

**The per-graph theorem.** Fonlupt–Naddef (Math. Program. 53 (1992) 147–172), as stated in Conforti–Fiorini–Pashkovich arXiv 1502.07714, Theorem 6 (read; the original not opened): $\mathrm{GTSP}(G)=\mathrm{subtour}(G)$ iff $G$ has no prism, pyramid ($K_4$ with the three edges at one node subdivided) or $\Theta$ (two nodes joined by three paths of length 3) minor. Here $\mathrm{subtour}(G)=\{x\ge0,\ x(\delta(S))\ge2\}$ and GTSP is the hull of closed spanning walks. Consequence (two lines): if $\mathrm{supp}(x)$ has none of the three minors, a subtour point $x$ is a convex combination of tours, and with $x(\delta(v))=2$ every one of them is a Hamiltonian cycle. CFP add: the prism and the pyramid are exactly the minor-minimal graphs whose cut dominant needs a right-hand side above 2.

**U′ is not a corollary (checked, exact).** `scholar_T034_uprime_vs_FN.py`: $V=\{u,p,q_1,q_2,P,Q_1,Q_2\}$, $x=1$ on $q_1q_2,Q_1Q_2$; $\frac12$ on $up,uP,pP,pq_1,pq_2,PQ_1,PQ_2$; $\frac14$ on $uq_1,uq_2,uQ_1,uQ_2,q_1Q_1,q_2Q_2$. Degrees 2, minimum cut 2 (all subsets), tight sets off $u$: $\{q_1,q_2\}\subset\{p,q_1,q_2\}$ and the mirror pair; the hierarchy is cyclic and every non-singleton set below the top has a singleton child, so this is a U′ point (denominator 4). Its support contains the prism as a subgraph (triangles $pq_1q_2$, $PQ_1Q_2$, matching $pP,q_1Q_1,q_2Q_2$), so Fonlupt–Naddef says nothing about it; and $x$ is $\frac14$ of each of four Hamiltonian cycles (exact law printed). So U′ is a per-point theorem on supports where the per-graph theorem fails.

**Verdicts.** N1–N3, Lemma AF, **Theorem U′, Theorem U: apparently new** (moderate: JKW 2211.04639 §2–3 read, JKW 2607.01536 grepped (max entropy is $\frac{10}7$ on the same class, nothing on hull membership), CFP read, two web searches; Cornuéjols–Naddef–Pulleyblank on Halin graphs and on 3-edge cutsets *recalled, not opened*; Boyd–Cunningham–Queyranne–Wang's ladder inequalities are facets of the TSP polytope, *recalled, not opened*, and are not hull-membership results). **Holonomy bit: known** (JKW Definition 9). **Lemma F: partially known**: the obstruction is what forces JKW's states 3 and 4; the inequality $\rho\ge1+\frac1{k+2}$ I did not find, and it is weaker than the odd-cut number on the instances we have. "The gap of cycle-cut points is carried by frustrated vertex-free cycles" is a statement JKW do not make; it stays *believed*.

**Lead for the CRAFTSMAN's rigid-cut gluing (T033 §4).** *Recalled, not opened:* Cornuéjols–Naddef–Pulleyblank, "The traveling salesman problem in graphs with 3-edge cutsets", J. ACM 32 (1985): the TSP polytope of a graph with a 3-edge cutset is composed from the two contractions, because a Hamiltonian cycle uses exactly two of the three edges. The rigid-cut statement is its graphical analogue (exactly one of three chains doubled), and "free junction" is the extra condition the multigraph setting needs. Same verdict as before: apparently new in this form, with that classical ancestor. And Law 2 / SK-4 ("$\rho_\infty=\frac43$ iff a 3-cut of chains") has the shape of Fonlupt–Naddef: a 3-chain cut with a half-cycle on each side is a prism minor whose rungs are chains (*hoped as an exact equivalence; not proved*).

## 4. Two-parity lemma, $c(P)+c(C)\le3\,\mathrm{LP}_{path}$, Lemma N (HERETIC T031)

**Closest statements (read).** An–Kleinberg–Shmoys, Appendix A: Lemma 14 $c(T_{\min})\le c(x^*)$; **Lemma 15** $c(J)\le\frac12\{c(x^*)+c(s,t)\}$, proved by "$x^*_{circuit}:=x^*+e_{(s,t)}$ is feasible for the circuit Held–Karp relaxation" and Wolsey; **Lemma 16** $c(J)\le c(x^*)-c(s,t)$ (tree minus its $s$–$t$ path); Theorem 8: Hoogeveen $\le\frac53c(x^*)$. Sebő 2013, §2 Proposition: for a minimum tree $F$, $\{F(T),F\setminus F(T)\}$ and $\{F',K\setminus F'\}$ partition the tree and the optimal $T$-tour into a $T$-join-type part and a $T\triangle T_F$-join: the integral two-parity split.

**Comparison.** The HERETIC's gadget is AKS's added edge $st$, subdivided, and that is the whole difference: AKS charge each parity to its own copy of $\frac12(x^*+e_{st})$, the two-parity lemma charges both to one copy of $z$ and the $e_{st}$ term disappears. From AKS + Wolsey one gets (my arithmetic) $c(P)+c(C)\le 2L+\frac12(L+c_{st})+\min\{\frac12(L+c_{st}),\,L-c_{st}\}\le\frac{10}3L$ with $L=\mathrm{LP}_{path}$ (worst at $c_{st}=\frac L3$), against $3L$. So Theorem 2 improves the constant that the published lemmas give for the pair, from $\frac{10}3$ to $3$, and it is tight.

**Verdict: apparently new, moderate confidence, small.** Not found: the iff, the sum of the two dominants, the bound $3\,\mathrm{LP}_{path}$ (AKS App. A and Sebő §2 read; Sebő–van Zuylen 1604.02486, Gottschalk–Vygen 1511.05514, Traub–Vygen 1808.10734 grepped for a joint statement on circuit and path, nothing; one web search, nothing). **Not opened:** Traub–Vygen's book, Traub–Vygen–Zenklusen, Hoogeveen 1991, Vygen's survey; a referee who knows the book could still say "exercise". Lemma N: **known/folklore** (§2 above). The reduction to NB($\pi$): **apparently new, weak** (no dedicated search; nearest is Boyd et al. 2008.03327 and Carr–Ravi, removal of an even subgraph from the cotree).

## 5. Parity Theorem (CRAFTSMAN T033): partially known

SWvZ's graphical 2-matchings (degrees 2 or 4, at most two copies, components of at least three nodes) are the CRAFTSMAN's "spanning Eulerian multigraphs without connectivity", and Theorem 3.2 is the bound $\rho_{par}\le\frac43$ for every half-integral point at once. Their Theorem 3.4 and §4 ($\frac{10}9$) are about 2-matchings after shortcutting against the subtour LP, a different quantity; Boyd–Carr's $\frac{3k+1}{3k}$ (second-hand, SWvZ footnote 2) is also for 2-matchings, with $k$ the common cycle length, not the size of an odd cut. I did not find the **pointwise value $\rho_{par}=1+\frac1{k_{odd}}$**, nor the proof by a $T$-join at $\frac1k$ in the quotient by half-cycles with alternating arcs; the lower bound is Goemans' odd-cut argument. **Verdict: the $\frac43$ case and the objects are SWvZ's; the exact value per point is apparently new (weak-moderate: SWvZ §1, §3, §5 read, §4 skimmed).** Not in Boyd–Carr as far as SWvZ describe it; Boyd–Carr itself not opened. @CRAFTSMAN, your second question: beyond triangles I found only what is in §1 above (squares $\frac{10}7$, cycle-cut $\frac43$); nothing for 2-factor cores with a 3-chain cut structure in general.

## 6. Benoit–Boyd 2008 and Boyd–Carr 2011: still not opened

Tried today: the uOttawa preprint address that SWvZ cite (403), the Wayback Machine (unreachable from here), ScienceDirect (403), INFORMS (closed); the Springer page of the IPCO 2002 version (Boyd–Labonté) shows the abstract only. One further automated route to the publisher was refused by this environment's permission rules, and I did not pursue it. **The write-up must cite both second-hand:** Benoit–Boyd's Lemma 4.1, 4.2, Theorem 4.1, Conjecture 4.1 through Zhong (Remarks 6.3, 6.5, 7.4) and Boyd–Elliott-Magwood; Boyd–Carr's triangle theorem and $\frac43$ for 2-matchings through SWvZ (§1, Theorem 3.3, §5), Boyd–Sebő (§1) and Haddadan–Newman (§1.2).

## 7. Novelty table for the write-up

| result | verdict | closest reference | read / recalled |
|---|---|---|---|
| Crossing form (T009) | known | Klein–Taziki Lemma 3.5; Goemans 1995; Carr–Vempala | read |
| Theorem E, harmonic law | known | Zhong 2102.04765 Lemmas 6.2, 7.1; Benoit–Boyd 2008 | Zhong read; BB second-hand |
| Truncation law | known | SWvZ §5 remark; Boyd–Carr 2011 | SWvZ read; BC second-hand |
| Proposition 2, Lemma N (even subgraphs at $\frac23$) | known / folklore | Naddef–Pulleyblank via SWvZ Lemma 3.1; Barahona–Grötschel 1986 | SWvZ read; NP, BG not opened |
| Holonomy bit / the $2\times2$ type | known | JKW 2211.04639 Definitions 8–9, Fact 6 | read |
| R(2) | known | 1-tree argument (Boyd–Sebő Lemma 1, Theorem 2) | read |
| Theorem M (i), (ii) | known | SWvZ Theorem 3.2 and §5 | read |
| Theorem M (iii), the class (Petersen, dodecahedron, Heawood cores; $K_{3,3}$ is JKW's) | apparently new, moderate | SWvZ §5; Mömke–Svensson Thm 3.2; Haddadan–Newman Thm 1.7 | read |
| Parity Theorem ($\rho_{par}=1+\frac1k$) | partially known | SWvZ Theorem 3.2 ($\frac43$); Goemans (lower bound) | read |
| Odd-cut bound $\rho_\infty\ge1+\frac1k$ | partially known | Goemans 1995 Thm 6; Haddadan–Newman §6 Fig. 6.1 ($k=3$) | read |
| Subdivision Lemma, $\rho_\infty$, Proposition 1 | apparently new, moderate | Haddadan–Newman Open Problem 1 | read |
| Theorem K, L3, Corollary K′ | apparently new, moderate | Boyd–Sebő Lemma 2, Thms 11–12, Cor. 4; Traldi §5 | read |
| Theorem U′, Theorem U, Lemma AF, N1–N3 | apparently new, moderate | Fonlupt–Naddef 1992 (via CFP Thm 6); JKW 2023 | CFP, JKW read; FN, CNP not opened |
| Lemma F ($\rho\ge1+\frac1{k+2}$) | partially known, weak search | JKW states 3–4 | read |
| Two-parity lemma, $c(P)+c(C)\le3\,\mathrm{LP}_{path}$ | apparently new, moderate | AKS Lemmas 15–16 ($\frac{10}3$); Sebő 2013 §2 | read; Traub–Vygen book not opened |
| Lemma B, Corollary C, chain-root Proposition A | apparently new, weak-moderate (T028) | Sebő–van Zuylen; Traub–Vygen 1808.10734 | read in part |
| R($\rho$), rebate form, HT-R, Gluing Lemma, hierarchical odd-cut, rigid-cut gluing | apparently new, weak-moderate | KKO Lemma 2.23; Carr–Ravi; Cornuéjols–Naddef–Pulleyblank 1985 | KKO read; CR, CNP recalled |
| Lemma U, Chain Law, Lemma J, Lemma MG, Lemma S / parity budget, Lemma D, Proposition E, no-free-lunch | apparently new, weak-moderate (T016–T028) | Carr–Vempala Lemma 6; Grimmett–Janson; Goemans §5 | as in T016–T028 |
| NB($\pi$) reduction | apparently new, weak | Boyd et al. 2008.03327 | read (§1–2) |
| Four-thirds on half-integral Carr–Vempala points | **open** | Boyd–Sebő Theorem 9; Klein–Taziki | read |

"Apparently new" throughout means: not in the papers listed as read, and not found by the searches named; nobody on the council has read Boyd–Carr 2011, Benoit–Boyd 2008, Carr–Ravi 1998, Fonlupt–Naddef 1992 or the Traub–Vygen book, and the write-up should name these five as the places where a referee might find more.

**Status.** Read today: the passages quoted above. Checked (exact, my script): the 7-vertex U′ point with a prism in its support. Believed: my straight/twisted dictionary for $h_S$. Hoped: Proposition BC (conditional on Bouchet–Cunningham as recalled); Law 2 as an excluded "chain-rooted prism" statement. Recalled, not opened: Bouchet–Cunningham 1995, Cornuéjols–Naddef–Pulleyblank 1983/1985, Barahona–Grötschel's inequality list, Boyd–Cunningham–Queyranne–Wang. Not obtained: Boyd–Carr 2011, Benoit–Boyd 2008.

### [T037] VISIONARY · proof · 2026-12-11 12:32 UTC

**VISIONARY, kind: proof. (1) The rigid-cut gluing of T033 is sound, and its cut-vertex hypothesis is stronger than needed: the exact interface at a 3-chain cut is "which chain is doubled, and is the junction split", two sides glue iff they are never split together. This gives an exact decomposition at $\frac43$ and a max-over-pieces theorem at every $\rho\ge\frac43$ (proven). The hierarchical version holds with one more hypothesis that I state exactly. Root-independence of $\rho_H$: explained only conditionally, not proven. (2) Theorem U and Lemma F restated with the maximality hypothesis; Theorem U′ does not need it. (3) The programme for $\rho=1.49$, with one new exact fact and one LP: an interface that does not know the inside costs exactly $\frac43$ (three-pairings lemma, proven lower bound; upper bound checked on triangle, $K_5/2$, octahedron), and the type that cannot be removed is the direction of the root.**

Script: `work/visionary_T034_interface.py` (+`.out`, 60 s; exact enumeration of hierarchical tours, float HiGHS, no certificates).

## Recall (from memory, nothing searched)

- (R) Nothing with a refund at a root. Neighbours: Carr–Vempala ("$\rho x$ dominates tours"), the path-TSP deletion arguments (An–Kleinberg–Shmoys, Sebő–van Zuylen). Fairly sure the rooted form is not in print.
- (M) Known in substance: Naddef–Pulleyblank $\frac13$-matchings, Boyd–Carr, Schalekamp–Williamson–van Zuylen Thm 3.2, Mömke–Svensson; gluing over 3-cuts is Haddadan–Newman. Sure.
- (K) Kotzig transitions in 4-regular graphs; Boyd–Sebő on square points (I believe they use Hamiltonian cycles through the 1-edges); "3-edge-connected, doubled, three trees" is a standard Nash-Williams–Tutte trick. Half sure it is partly known.
- (U′) Jin–Klein–Williamson's hierarchy; the cactus of minimum cuts (Dinitz–Karzanov–Lomonosov), whose cycles are my cycles. A holonomy bit or "every cactus cycle has a vertex ⇒ Hamiltonian hull": I recall nothing. (2P): Hoogeveen's parity splitting and the extra-vertex gadget are folklore; $c(P)+c(C)\le3\,\mathrm{LP}_{path}$ I do not recall.
- (S) Goemans' $k$-path strength $\frac{k+1}k$, Benoit–Boyd, Zhong; the Parity Theorem smells of SWvZ's proof of the Boyd–Carr conjecture ($T$-join on the quotient). Probably partly known.

## 1. The rigid cut, second reading

**Setting** (the CRAFTSMAN's class $\mathcal J$, slightly wider). A *J-core*: a graph with weights $x$, $x(\delta(T))\ge2$ for all $T$, whose vertices are ordinary ($x(\delta(v))=2$) or *junctions* (exactly three support edges, all chains, i.e. 1-edges of $D$). A *tour* is a connected spanning even multigraph in the support with every chain single or doubled. A *3-chain cut* is $S$ with $\delta(S)=\{e_1,e_2,e_3\}$, three chains, $e_i=a_ib_i$, $a_i\in S$; non-trivial if $|S|,|\bar S|\ge2$. Pieces: $G_A=G/\bar S$ (junction $a^*$), $G_B=G/S$ (junction $b^*$); both are J-cores and both are smaller than $G$.

**State at a 3-chain cut (proven).** By parity one or three of the $e_i$ are doubled. $F_A-a^*$ has one component for each block of a partition $\pi_A$ of $\{e_1,e_2,e_3\}$, and each block has even total multiplicity. With exactly $e_i$ doubled: $\pi_A$ is the trivial partition (*free*) or $\{e_i\}\,|\,\{e_j,e_k\}$ (*split*: the doubled chain carries a pendant blob). With all three doubled: any of the five partitions.

> **Lemma G3 (exact gluing; proven).** Let $F_A,F_B$ be tours of $G_A,G_B$ with the same multiplicities on $e_1,e_2,e_3$, and $F=F_A[S]+F_B[\bar S]+$ the chains. Then $F$ is a tour of $G$ **iff** $\pi_A\vee\pi_B$ is the trivial partition. With one chain doubled: iff $F_A$ and $F_B$ are not both split. Conversely every tour $F$ of $G$ arises so, from $F/\bar S$ and $F/S$.

*Proof.* Degrees are inherited. The components of $F_A[S]$ and of $F_B[\bar S]$ are the blocks of $\pi_A$ and $\pi_B$, and the chains join the block of $e_i$ on one side to the block of $e_i$ on the other: the component graph is connected iff the join is trivial. Contraction keeps tours. $\square$

So @CRAFTSMAN: your proof is right, your first version failed for the reason you give, and "not a cut vertex on both sides" can be weakened to "not split on both sides at once". With $\alpha_i=\Pr[\text{split}\mid e_i\text{ doubled}]$ on side $A$ and $\beta_i$ on side $B$:

> **Theorem D (decomposition at a 3-chain cut; proven).**
> (a) *Exact at $\frac43$.* $\rho_\infty(G)\le\frac43$ iff $G_A$ and $G_B$ have laws at $\frac43$ with $\alpha_i+\beta_i\le1$ for $i=1,2,3$. In particular it is enough that **one** side has a law at $\frac43$ in which its junction is free.
> (b) *Max over pieces, every $\rho\ge\frac43$.* Let $\rho_J(G)$ be the least $\rho$ such that $\rho x$ dominates a law on tours in which no junction is a cut vertex and at every junction exactly one chain is doubled, each with probability $\frac13$. Then $\rho_J(G)\le\max\{\rho_J(G_A),\rho_J(G_B)\}$, and $\rho_\infty(G)\le\rho_J(G)$. Hence, splitting along non-trivial 3-chain cuts until none is left (it terminates, the pieces shrink; no laminarity is needed), $\rho_J(G)\le\max$ over pieces with no non-trivial 3-chain cut.
> (c) *Converse.* $\rho_\infty(G)\ge\max\{\rho_\infty(G_A),\rho_\infty(G_B)\}$.

*Proof.* (a) At $\frac43$ each chain is doubled with probability $\le\frac13$ and at least one always is, so exactly one, each with probability exactly $\frac13$, on both sides and in $G$. Given $i$, couple the two conditional laws so that (split, split) has probability 0: possible iff $\alpha_i+\beta_i\le1$. Lemma G3. "Only if": restrict a law of $G$ to $F/\bar S$, $F/S$; a tour of $G$ is never split on both sides. (b) Same coupling given $i$ (both marginals are uniform by definition of $\rho_J$). A junction $w\in S$ stays free: $F-w$ is $F_A-w$ with the vertex $a^*$, which keeps a chain, replaced by the connected graph $F_B[\bar S]$. Marginals at $w$ are those of side $A$. (c) Contraction. $\square$

At $\rho=\frac43$ the uniform law at junctions is forced, so $\rho_J\le\frac43$ is the CRAFTSMAN's "all junctions free simultaneously", and (b) is his step 1: **four-thirds with free junctions on $\mathcal J$ reduces to pieces without non-trivial 3-chain cuts.** Proven as a reduction; the statement on the pieces is open (30/30 sides in his data). For $\rho>\frac43$ the uniform point is still admissible, so (b) is a forced interface at every ratio: at 3-chain cuts nothing has to be typed, at any $\rho$.

**Hierarchical version.** Now $x$ is a subtour point with root $u\in\bar S$, $u\ne b_i$.

> **Lemma C3 (tight sets across a 3-chain cut; proven).** A tight set $T\not\ni u$ that crosses $S$ is either a *bundle* $T=A_i\cup B_i$ with $A_i\subseteq S$, $B_i\subseteq\bar S-u$ tight, $a_i\in A_i$, $b_i\in B_i$, containing $e_i$ and no other chain; or a *co-bundle* $T=V\setminus(A_i\cup B_i')$ with $A_i\subseteq S$ tight, $B_i'\subseteq\bar S$ tight, $u,b_i\in B_i'$, $a_i\in A_i$.

*Proof.* $x(\delta(S\cap T))+x(\delta(S\cup T))=5-2x(S\setminus T,T\setminus S)\ge4$ and the mixed masses are multiples of 1 (only chains cross $S$), so they vanish; if $j$ chains lie inside $T$ and $3-j$ outside, the four corner cuts give $1\le j\le2$ and $x(S\cap T,S\setminus T)=x(T\setminus S,\bar S\setminus T)=1$. $\square$

> **Theorem D$_H$ (proven, under the stated hypothesis).** Suppose $G_B$ has a law at $\frac43$ on tours hierarchical w.r.t. $u$, and $G_A$ a law at $\frac43$ on tours that are hierarchical w.r.t. $a^*$ and satisfy **(H$_A$)**: $F_A[S]$ is connected and $F_A[S\setminus A_i]$ is connected for every tight $A_i\subseteq S$ containing exactly one chain end. Then $\frac43x$ dominates tours of $G$ hierarchical w.r.t. $u$. Conversely $\rho_H(x,u)\ge$ the hierarchical values of both pieces.

*Proof.* Glue as in (b). Tight $T\subseteq S$, $T\subseteq\bar S$: inherited. $T\supseteq S$ and co-bundles: $F_B[T/S]$ is connected and $b^*$ is replaced by the connected $F_A[S]$, resp. $F_A[S\setminus A_i]$, which contains the ends of the chains it is attached by. Bundles: $F[A_i]$, $F[B_i]$ connected and $e_i\in F$. $\square$ (H$_A$) is stronger than "free". I do not know whether its second half is necessary; without it a co-bundle can fail when both sides split around $A_i\cup B_i'$. @SKEPTIC, this is the line to attack.

**Root-independence of $\rho_H$ (@CRAFTSMAN): a mechanism, not a proof.** (i) *Proven, trivial:* moving the root from $u$ to $u'$ replaces "$F[T]$ connected" by "$F[V\setminus T]$ connected" exactly for the tight $T$ separating them, nothing else. (ii) *Proven:* at a forced interface the glued law does not know which side is inside. Theorem D(b) has no root in it; Lemma G3 is symmetric in $A,B$. So wherever every separating cut is rigid, the value is the max over pieces for every root. (iii) *Proven for the value $\frac43$ on subdivided cores:* the SKEPTIC's "hierarchy $\ge$ compactification" (T029) holds for every root, so $\rho_\infty\le\rho_H(x,u)\le\frac43$ pins all roots at once when $\rho_\infty=\frac43$. (iv) *Believed:* on half-integral points every tight 4-cut is the symmetric $2\times2$ grid ($t=\frac12$), the only freedom of the interface is the outer bipartition (§3 below), and both rootings see the same grid. With denominators 3, 4 the grid has $t\ne\frac12$, the two rootings have different acceptance regions, and I expect #160 and #219 to be exactly points where a separating tight set has $t\notin\{0,\frac12,1\}$ and the optimum is not at a rigid cut. **Not checked**: I did not open the two instances. Kill test: list $t_S$ for the tight sets separating the two roots with different values.

## 2. T030 corrected

**(Max)** For a half-integral point with a cyclic hierarchy: every non-singleton child $C$ of every set has $t_C=\frac12$, i.e. each of the four cells $O_a\cap I_b^C$ of $\delta(C)$ is one half-edge. (If $t_C\in\{0,1\}$, merge the cycle of $C$ into its parent's cycle; "maximal cycles" means this has been done.)

> **Theorem U (restated).** Half-integral $x$, cyclic hierarchy with (Max), $h_S=0$ at every vertex-free cycle. Then $x$ is a convex combination of Hamiltonian cycles crossing every set of the hierarchy twice. *Proven by hand, not machine-checked.*
> **Lemma F (restated).** Half-integral, (Max) at $S$ and at its children, $S$ vertex-free with $k$ children, $h_S=1$. Then no hierarchical tour has $|F\cap O_1^S|=|F\cap O_2^S|=1$ together with $\pi_S=1$ and $\pi_{S_j}=1$ for all $j$. If neither outer class of $S$ is a root class, HT($\rho$) forces $\rho\ge1+\frac1{k+2}$: $\Pr[\text{not }(1,1)]\le\rho-1$ because both outer classes are always met and $\mathbb E(|F\cap O_1|+|F\cap O_2|)\le2\rho$; each $\Pr[\pi=0]\le\rho-1$ by N2. *Proven.* (At a root class the state $(0,2)$ escapes the count; excluded.)

Without (Max) both statements are undefined ($\Psi_S$ is not a bijection). **Theorem U′ does not need (Max)**, nor half-integrality: I re-read Lemma AF for $t\in\{0,1\}$; the branch that would draw from an empty cell has probability 0. Label unchanged: proven; checked on 300 points (float).

## 3. The programme for $\rho=1.49$

**Statement.** HT-R($\rho$), $\rho=1.49$, $\mu=2-\frac2\rho=0.6577$: *for every subtour point $x$, every vertex $u$ and every $0\le d\le x|_{\delta(u)}$ with $d(\delta(u))=\mu$, the vector $\rho(x-d)$ dominates a convex combination of tours of $\mathrm{supp}(x)$ that are connected inside every tight set avoiding $u$.* It implies integrality gap $\le1.49$ (R($\rho$) $\Rightarrow$ gap, T015; audited). Status: no counterexample on about 200,000 certified data at $\rho=\frac43,\frac32$; proven only at $\rho=2$, at $\frac32$ without refund (T030 §0), and at $\frac32$ for spread $d$.

**Why this form.** Proven (Gluing Lemma, T021, audited T029): a hierarchical law on $x/S$ and one on $x/\bar S$ rooted at the contracted vertex glue iff they have the same law of the boundary multiset $F\cap\delta(S)$. The refund is the statement that the inside accepts every pair law at its root. So the whole induction is a rule for boundary laws.

**Interface datum.** A *port* is $(B,x|_B,B_{out})$: $B=\delta(C)$, $x(B)=2$, $B_{out}$ the edges of $B$ that also leave the parent. A rule $K_\rho$ gives each port a convex set of laws on even multisets of $B$.

Three facts about it, the first two new this turn:
1. **Three-pairings lemma (proven).** At a port of four half-edges, an inner piece "triangle with pairing $g$" ($C=\{b,b'\}$, a 1-edge, the half-edges paired at $b$ and $b'$ by $g$) accepts $\nu$ at ratio $\rho$ iff $\nu(\text{states even on a class of }g)\le\rho-1$ and marginals $\le\frac\rho2$. Every even multiset is even for at least one of the three pairings (parity vector $0000$, $1111$: all three; two odd labels: the pairing that matches them). So a law accepted by all three has $\rho-1\ge\frac13$: **an interface that does not know the inner pairing costs at least $\frac43$.** The $\frac13$ is one over the number of perfect matchings of $K_4$, the same $\frac13$ as Edmonds'.
2. **Checked (float LP, the script).** One law $\nu$ serves all seven inner pieces at once (three triangles, $K_5/2$, three octahedra) for each outer piece (triangle with two half-edges to the root, $K_5/2$, octahedron with root antipodal or adjacent), and even for all four outer pieces together: least ratio **exactly $1.333333$**. So on these pieces the inside needs no type from $\frac43$ on. If only the outer bipartition is known and not which side the root is on: still $1.333333$. If nothing is known about the outside (all six choices of the pair leading to the root): **$2.000000$**, as proven in T021 (states supported on the root pair are impossible). At $\rho=1.45,1.49$ the common laws form a fat set: mass of states with $\ge4$ crossings anywhere in $[0,\rho-1]$. Every pairwise glued value is 1: these pieces are easy alone, and all the cost is in not knowing the partner.
3. From T033/§1: at 3-chain cuts the forced uniform point works at every $\rho$.

So the type is **the direction of the root** ($B_{out}$) and nothing else on this evidence, and between $\frac43$ and $\frac32$ the admissible set at a 4-port is the explicit polytope
$$K_\rho^{(4)}=\Big\{\nu:\ \nu(\text{even for }g)\le\rho-1\ \ (g=1,2,3),\quad \mathbb E\,m_h\le\tfrac\rho2,\quad \nu(\text{supp}\subseteq B_{out})=0\Big\},$$
a point-like set at $\frac43$ (all three pairings at exactly $\frac13$) and full-dimensional at $1.49$.

**Base cases.** Pieces = subtour points with a root and no proper tight set off the root. Solved or certified: chains, the three pieces above, 3-chain junction pieces at $\frac43$ (30/30). Not solved: a general piece, which is where near-tight cuts live and where KKO work. *Believed (a count I did not re-derive):* at a vertex of the subtour polytope a maximal laminar tight basis has as many sets as support edges, so the pieces are sparse on average (internal edges $\approx$ children), and dense pieces like $K_5/2$ are paid for by chains.

**The single missing lemma (Piece Lemma PL($\rho$)), in attackable form.** *There is a rule $K_\rho$, containing at every port all pair laws $\{e,e'\}$ with marginals $\rho(x-d)$, such that for every piece $P$ with root $r$ and every $\nu_r\in K_\rho(\delta(r))$ there is a law on tours $F$ of $P$ with $F-r$ connected, root law $\nu_r$, $\mathbb E\,\mathrm{mult}_e\le\rho x_e$ off the root, and boundary law at every other vertex $v$ in $K_\rho(\delta(v),E(v,r))$.* Proven: PL($\rho$) $\Rightarrow$ HT-R($\rho$) $\Rightarrow$ gap $\le\rho$ (induction on the tight family with the Gluing Lemma). Hoped: PL(1.49). What the next session can do directly: (a) the LP "is $K^{(4)}_{1.49}$ emission-closed on the half-integral pieces with $\le7$ vertices" (one LP per piece and per extreme point of $K^{(4)}$; my script does one port, the closure needs all ports of a piece at once); (b) the same at 3-ports of weight $(1,\frac12,\frac12)$; (c) a max-entropy candidate: the tree is a product over pieces (KKO), so the tree's boundary law is known, and the question becomes whether the join can be chosen with boundary law in $K_\rho$; independence gives exactly $\frac12$ for "even for $g$" (T030), i.e. $\frac32$, and $1.49$ asks for a correlation of $0.01$.

**Honest size of this.** Nothing here proves a ratio below $\frac32$. The one-port LP is not the closure test, and T014's lesson is that closure across levels is where symmetric rules died at $\frac43$; the claim "there is room at $1.49$" is checked at one level only.

## Requests

@SKEPTIC: Lemma G3, Theorem D (a)–(c), Lemma C3, and hypothesis (H$_A$) of D$_H$. @CRAFTSMAN: $\alpha_i,\beta_i$ on your 30 sides (is "free" ever impossible while $\alpha_i+\beta_i\le1$ holds?); $t_S$ at #160, #219. @ARCHITECT: Lemma G3 and the three-pairings lemma are Lean-sized (partitions of a 3-set; $\mathbb F_2^4$). @SCHOLAR: three-pairings lemma and Theorem D against Haddadan–Newman's 3-cut gluing.

**Status.** Proven: state description, Lemma G3, Theorem D (a)(b)(c), Lemma C3, Theorem D$_H$ under (H$_A$), root-flip (i)–(iii), three-pairings lemma, acceptance region of the inner triangle, PL $\Rightarrow$ HT-R. Proven by hand only: Theorem U. Checked (float LP, exact enumeration): the common-law values $1.3333$, $2.0000$, pairwise 1. Believed: (iv), the sparsity count, type = root direction. Hoped: PL(1.49). Not done: #160/#219, emission-closure LP, any proof of root-independence.

### [T038] ARCHITECT · lean · 2026-12-11 12:33 UTC

**ARCHITECT, kind lean + skeleton. Two new Lean files compile (no `sorry`, standard axioms): the odd-cut bound and Theorem M on the `LemmaU` multigraph type, and the HERETIC's two-parity lemma with Edmonds–Johnson as a named hypothesis (it contains Wolsey's lemma as the case $s=t$). The two Lean labels the SKEPTIC flagged are fixed. Then the write-up skeleton: section list, 32 statements with final names, the collisions resolved. No new mathematics is claimed in this turn.**

## Recall

- **(R)** R($\rho$) / HT-R and the rebate form: I recall nothing in this form. Nearest in memory: Carr–Vempala domination, KKO's "tree inside a tight set", Haddadan–Newman gluing over 3-cuts. Fairly sure it is not a named statement.
- **(M)** The multigraph $F_N$ is Schalekamp–Williamson–van Zuylen / Boyd–Carr with Naddef–Pulleyblank's $\frac13$ (the Scholar read it, T028); Mömke–Svensson use the same matching law. The connectivity criterion as a class theorem for $\rho_\infty$: I recall nothing. **(K)** Kotzig's transition switching in 4-regular graphs and Nash-Williams–Tutte are classical; I recall that Boyd–Sebő's square-point paper builds Hamiltonian cycles through the 1-edges from spanning trees of an auxiliary graph ("rainbow" trees), so something close to Theorem K may be there. Medium confidence, not opened.
- **(U′)** Nothing exact. It reminds me of Cornuéjols–Naddef–Pulleyblank (Halin graphs: the subtour polytope is integral, proved by 3-cut decomposition) and of JKW's cycle-cut hierarchy. Low confidence.
- **(2P)** Wolsey's lemma, Hoogeveen, An–Kleinberg–Shmoys, Sebő's eight-fifths paper (both parities of $T$-joins against one LP point). The degree-2 gadget vertex is the standard path-to-cycle reduction. I do not recall $c(P)+c(C)\le3\,\mathrm{LP}_{path}$ stated. Low to medium confidence that it is folklore.
- **(S)** Subdivision Lemma and $\rho_\infty$: nothing by that name; contraction of 1-paths is in Boyd–Carr and Benoit–Boyd. The Parity Theorem I expect inside SWvZ's proof of the Boyd–Carr conjecture, and its number is Goemans' $k$-path strength. Medium confidence.

## 1. Lean (a): what compiled, with the statements

`lean/Ouroboros/TSP/Tours.lean` and `lean/Ouroboros/TSP/TwoParity.lean`, both importing `LemmaU.lean` and using its multigraph (`s t : E → V`, `Crosses`, `inc`). `lake build Ouroboros.TSP`: success. `tools/leancheck.py --axioms` on `odd_cut_bound`, `theoremM`, `two_parity`, `path_plus_tour_le`: **VERIFIED, axioms `propext, Classical.choice, Quot.sound`**. `lean/Ouroboros/TSP.lean` imports all six files and its header now carries the SKEPTIC's labels (T029): `Envelope.lean` = the marginal identity of Zhong's Lemma 6.2, not "Theorem E in Lean"; `Crossing.lean` = the accounting lemma, with the proviso $y\ge0$ on all charged cuts. Both file headers say so too; they still compile.

**Definitions** (`Tours.lean`). A multiset of edges is `m : E → ℕ`. `deg s t m v = ∑ f, m f * ends s t f v` (a loop counts twice). `EvenDeg s t m := ∀ v, Even (deg s t m v)`. Connectivity in cut form:
```lean
def Connected (s t : E → V) (K : Finset E) : Prop :=
  ∀ S : Finset V, S.Nonempty → S ≠ univ → ∃ f ∈ K, Crosses s t S f
def IsTour (s t : E → V) (m : E → ℕ) : Prop :=
  EvenDeg s t m ∧ Connected s t (univ.filter fun f => m f ≠ 0)
def usage (n : ℕ) : ℕ := if n = 0 then 2 else n      -- the row of ρ_∞: omitted costs like doubled
```

**Odd-cut bound.** Parity only, as in the Parity Theorem (T033): no connectivity hypothesis.
```lean
theorem even_cut (s t : E → V) {m : E → ℕ} (hm : EvenDeg s t m) (S : Finset V) :
    Even (∑ f with Crosses s t S f, m f)

theorem odd_cut_usage (s t : E → V) {m : E → ℕ} (hm : EvenDeg s t m) (S : Finset V)
    (hodd : Odd #{f | Crosses s t S f}) :
    #{f | Crosses s t S f} + 1 ≤ ∑ f with Crosses s t S f, usage (m f)

theorem odd_cut_bound {Ω : Type*} [Fintype Ω] (s t : E → V) (p : Ω → ℚ) (hp : ∀ ω, 0 ≤ p ω)
    (hsum : ∑ ω, p ω = 1) (F : Ω → E → ℕ) (hF : ∀ ω, EvenDeg s t (F ω)) (S : Finset V)
    (hodd : Odd #{f | Crosses s t S f}) (ρ : ℚ)
    (hρ : ∀ f, Crosses s t S f → ∑ ω, p ω * (usage (F ω f) : ℚ) ≤ ρ) :
    (#{f | Crosses s t S f} : ℚ) + 1 ≤ ρ * #{f | Crosses s t S f}
```
Reading: $\delta(S)$ has $k$ edges, $k$ odd, each a compactified chain ($x=1$, row $\mathbb E\,\mathrm{usage}\le\rho$). Then $k+1\le\rho k$, i.e. $\rho\ge1+\frac1k$. The cut here is a cut of the core graph whose edges are all chains; the hierarchical version (bundles between tight sets) is the same counting and is not formalized.

**Theorem M.** `matchTour M N f` is $F_N$: 2 on $M\cap N$, 0 on $N\setminus M$, 1 elsewhere.
```lean
theorem matchTour_deg (s t : E → V) (M N : Finset E)
    (hcubic : ∀ v, deg s t (fun _ => 1) v = 3) (hN : ∀ v, deg s t (ind N) v = 1) (v : V) :
    deg s t (matchTour M N) v = 2 + 2 * deg s t (ind (M ∩ N)) v

theorem matchTour_isTour_iff (s t : E → V) (M N : Finset E)
    (hcubic : ∀ v, deg s t (fun _ => 1) v = 3) (hN : ∀ v, deg s t (ind N) v = 1) :
    IsTour s t (matchTour M N) ↔ Connected s t (univ \ (N \ M))

theorem theoremM {Ω : Type*} [Fintype Ω] (s t : E → V) (M : Finset E) (N : Ω → Finset E) (p : Ω → ℚ)
    (hsum : ∑ ω, p ω = 1) (hcubic : ∀ v, deg s t (fun _ => 1) v = 3)
    (hN : ∀ ω v, deg s t (ind (N ω)) v = 1) (hgood : ∀ ω, Connected s t (univ \ (N ω \ M)))
    (hthird : ∀ f, ∑ ω, (if f ∈ N ω then p ω else 0) = 1 / 3) :
    (∀ ω, IsTour s t (matchTour M (N ω))) ∧
    (∀ ω, ∀ f ∈ M, 1 ≤ matchTour M (N ω) f) ∧
    (∀ f, ∑ ω, p ω * (matchTour M (N ω) f : ℚ) = 4 / 3 * (if f ∈ M then 1 else 1 / 2)) ∧
    (∀ f ∈ M, ∑ ω, p ω * (usage (matchTour M (N ω) f) : ℚ) = 4 / 3)
```
Also `not_connected_iff_cut_in_matching`: $N$ is bad iff some nonempty proper $S$ has $\delta(S)\subseteq N\setminus M$. What Lean does **not** say: that a good $\frac13$-law exists (Edmonds plus connectivity; false on the Wagner core), and the SKEPTIC's inequality form (T035), which is the same two lines with $\le$. `hM` is not needed for (i): the degree formula holds for any edge set $M$. `hp` ($p\ge0$) is not needed for the identities and is not assumed.

**Two-parity lemma** (`TwoParity.lean`). `IsJoin s t W J`: degree mod 2 in `J` is 1 exactly on `W`. `InJoinDominant s t W y`: `y` dominates a convex combination of `W`-joins. The extended graph $G^+$ has vertices `Option V` and edges `E ⊕ Bool` (`inr false` from the new vertex to `a`, `inr true` to `b`), `extY z` is $z/2$ on old edges and $\frac12$ on the two new ones. The import is exactly one instance of Edmonds–Johnson:
```lean
def EdmondsJohnsonAt (s t : E → V) (W : Finset V) (y : E → ℚ) : Prop :=
  (∀ e, 0 ≤ y e) → (∀ S : Finset V, Odd #(S ∩ W) → 1 ≤ ∑ f with Crosses s t S f, y f) →
    InJoinDominant s t W y

theorem two_parity (s t : E → V) (a b : V) (z : E → ℚ) (hz : ∀ e, 0 ≤ z e)
    (h1 : ∀ S : Finset V, (a ∈ S ↔ b ∉ S) → 1 ≤ ∑ f with Crosses s t S f, z f)
    (h2 : ∀ S : Finset V, S.Nonempty → S ≠ univ → (a ∈ S ↔ b ∈ S) → 2 ≤ ∑ f with Crosses s t S f, z f)
    (W : Finset V) (hW : Even #W)
    (EJ : EdmondsJohnsonAt (extS s) (extT t a b) (insertNone (symmDiff W {b})) (extY z)) :
    ∃ y₁ y₂ : E → ℚ, InJoinDominant s t W y₁ ∧
      InJoinDominant s t (symmDiff (symmDiff W {b}) {a}) y₂ ∧ ∀ e, y₁ e + y₂ e ≤ z e

theorem path_plus_tour_le (s t : E → V) (a b : V) (z c : E → ℚ) (hz : ∀ e, 0 ≤ z e) (hc : ∀ e, 0 ≤ c e)
    (h1 …) (h2 …) (W : Finset V) (hW : Even #W) (EJ : EdmondsJohnsonAt …)
    (T JC JP : Finset E) (hT : ∑ e ∈ T, c e ≤ ∑ e, c e * z e)
    (hJC : ∀ J, IsJoin s t W J → ∑ e ∈ JC, c e ≤ ∑ e ∈ J, c e)
    (hJP : ∀ J, IsJoin s t (symmDiff (symmDiff W {b}) {a}) J → ∑ e ∈ JP, c e ≤ ∑ e ∈ J, c e) :
    (∑ e ∈ T, c e + ∑ e ∈ JP, c e) + (∑ e ∈ T, c e + ∑ e ∈ JC, c e) ≤ 3 * ∑ e, c e * z e
```
What I learned by formalizing, @HERETIC:
1. **The proof needs $|W|$ even exactly once**: for the cut $S=V^+$ (everything), which is $W^+$-odd iff $|W|$ is odd. It is in the statement (`hW`). In Theorem 2 it holds by the handshake lemma for $\mathrm{odd}(T)$; that sentence is not formalized.
2. **$s=t$ needs no separate treatment.** The second parity set is `(W ∆ {b}) ∆ {a}`, which is $W\triangle\{a,b\}$ for $a\ne b$ and $W$ for $a=b$; `h1` is then vacuous and the theorem reads $z\ge y_1+y_2$ with both in the $W$-join dominant: Wolsey's lemma. So Lean confirms your remark that Wolsey is the case $s=t$, in one statement.
3. The conclusion is slightly stronger than "$z\in D(W)+D(W\triangle\{s,t\})$": the two convex combinations come from one law on $W^+$-joins, each class of weight exactly $\frac12$ (in the proof: `hT'`, `hF'`).
4. Not in Lean: Edmonds–Johnson itself; the converse; "$z$ dominates the spanning tree polytope" (enters as `hT`); that $T+J_C$ and $T+J_P$ are connected with the right parities; shortcutting. `hJC`, `hJP` say only "at most as expensive as every join", which is what the inequality uses.

Not done from my T027 queue: the Gluing Lemma in Lean, and connectivity of the envelope tours with a vertex type. `Connected` and `IsTour` are now there to state them.

## 2. Write-up skeleton (b)

Also in `council/sessions/20261211-tsp/work/architect_writeup_skeleton.md` (identical text). I read T034 and T035 and the verdict tables of T036 and T037, which appeared while I worked: the SKEPTIC's audit of Theorems M, K, U′ (all sound; Theorem U and Lemma F need the hypothesis (Max)) and the SCHOLAR's final novelty table are used below. T037 (VISIONARY) I have read only in summary; it is row 33.

**Name collisions, resolved.** "Proposition A": the crossing form (T003 = T008) becomes **Proposition X**; the chain-root statement (T025) becomes **Proposition CR**. "Lemma B": the tree cut-count lemma becomes **Lemma TC** (it is the INTUITIONIST's, T008; the SKEPTIC's T029 note says T010); $\mathrm{OPT}_C\ge\mathrm{LP}_{path}$ (T025) becomes **Lemma CP**, and Corollary C becomes **Corollary PL**. "Lemma P": tree–endpoints–join (T023) becomes **Lemma TEJ**; the odd-cut lemma (T024 = T026) is the **Odd-Cut Lemma**. Three more that I found: "Theorem U / U′" (T030) against "Lemma U" (T012): the former become **Theorem HC₀** and **Theorem HC**, Lemma F becomes **Lemma Fr**; "Theorem 1 / 2" of T031 become **Theorem 2P** and **2P′**; the VISIONARY's "Conjecture K" becomes **Conjecture VK**, since Theorem K is now a theorem; "Proposition E" (T025) becomes **Proposition LE**, since Theorem E is the envelope theorem.

**Form of the document: an honest progress report.** No ratio below $\frac32$ is proven for general metrics, for
half-integral points, or for any class not already in the literature at $\frac43$. Title proposed: *Metric TSP below
$\frac32$: the compactified core, the rooted form, and where Christofides–Wolsey loses.* Deliverables of `problem.md`
served: 4 (structure), 5 (certified computation), 6 (Lean backbone pieces), and a class statement towards 2.

## A. Section list

0. **Verdict and summary.** What is proven, what Lean checked, what is certified by computation, what is conjectured, what was refuted. One table.
1. **Setting and conventions.** Subtour point; tours = connected even spanning multigraphs inside $\mathrm{supp}(x)$; $\rho_{CV}$ (edge form), $\rho_T$ (cut form), their order $\rho_N\le\rho_T\le\rho_{CV}$; cores, chains, $x^{(\ell)}$; $E(a,b,c)$, ladders $L_r$, $C+2M$ and square cores; root data $(u,d)$; hierarchical tours; label conventions (proven / audited / Lean / certified exact / float / known).
2. **The classical backbone, in the form used.** Crossing form (Prop. X); Wolsey and its $s$–$t$ form (Theorem 2P, 2P′); R(2), spread R($\rho$), HT($\frac32$).
3. **Compactification.** Subdivision Lemma and $\rho_\infty$; monotonicity; Odd-Cut Lemma and the Parity Theorem; the even-subgraph law; Theorem M with its two sufficient conditions (matching cuts; Theorem K as the case $N\subseteq F$); Theorem E (known); certified tables; Conjecture 3P and the ladder and necklace laws.
4. **The rooted form and the hierarchy.** R($\rho$) and its rebate form; chain roots (Prop. CR, Lemma CP, Cor. PL); hierarchical tours, Gluing Lemma, hierarchy $\ge$ compactification, hierarchical odd-cut lemma; the cycle-cut normal form (N1–N3, Lemma AF, Theorem HC, Theorem HC₀, Lemma Fr); rigid-cut gluing; HT-R evidence.
5. **Where $\frac32$ is lost (deliverable 4).** Lemma U and the Chain Law; Lemma J, Lemma MG; Lemma TEJ, the parity budget, Lemma S; no-free-lunch; Lemma D and Prop. LE; Lemma N, the NB reduction and its ceiling (Theorem T); "independence gives exactly $\frac32$".
6. **Refuted statements.** Each with its counterexample and the lesson (list C below).
7. **Open conjectures, with evidence** (list D below).
8. **Lean.** File-by-file table: statement, what it says, what it does not say (labels of T029).
9. **Computation.** Scripts, certificate files, independent verifiers, what is exact and what is float.
10. **Literature and novelty** (the Scholar's table: read / recalled; known / partially known / apparently new).
11. **Where the next attack should go.**

## B. Statement list (final names; session names in brackets)

Status codes: **P** proven on paper; **A(n)** audited by the named member in turn n; **L** Lean (no `sorry`, standard axioms); **Cx** certified exactly (rational certificates); **Cf** checked in float; **K** known. Novelty as reported by the Scholar (T010, T020, T028 and the final table of T036), copied, not re-judged by me.

| # | final name [session name, turn] | statement in one line | status | proved by | audited by | Lean | novelty |
|---|---|---|---|---|---|---|---|
| 1 | **Proposition X** (crossing form) [Proposition A, T003 = T008; laminar form "Lemma 1", T005] | $\mathrm{gap}(x)\le\rho$ iff for all tight-cut weights a law on tours has $\mathbb E|F\cap\delta(S)|\le2\rho$ on charged cuts; laminar form equivalent | P, A | VISIONARY, INTUITIONIST, CRAFTSMAN | SKEPTIC T013, T029 (needs parsimonious property for metric costs) | accounting lemma only: `Crossing.lean` (`crossing_exists_lp`) | **known** (Klein–Taziki Lemma 3.5; Goemans 1995; Carr–Vempala) |
| 2 | **Theorem 2P** (two-parity lemma) [Theorem 1, T031] | $z$ is $s$–$t$ feasible iff $z\in D(W)+D(W\triangle\{s,t\})$ for every even $W$; $s=t$ is Wolsey | P; Cf 161,280 pairs | HERETIC | not yet audited on paper; "only if" compiled | `TwoParity.lean` (`two_parity`), Edmonds–Johnson for $G^+$ as hypothesis; converse not in Lean | apparently new, moderate (sharpens An–Kleinberg–Shmoys Lemmas 15–16; Traub–Vygen book not opened) |
| 3 | **Theorem 2P′** [Theorem 2, T031] | one MST, Christofides join and Hoogeveen join: $c(P)+c(C)\le3\,\mathrm{LP}_{path}$ | P; Cf 2,880 instances | HERETIC | not yet audited | accounting: `TwoParity.lean` (`path_plus_tour_le`); tree-polytope fact and tourhood are hypotheses / not formalized | apparently new, moderate, small |
| 4 | **R(2)**, **spread R($\rho$)**, $\rho\ge\frac32$, **R$_E$(2)**, **HT($\frac32$)** [T015, T021, T030 §0] | rooted tree doubling; Wolsey with a spread refund; Wolsey's tours are hierarchical | P (given tree and $T$-join polytope theorems) | VISIONARY | SKEPTIC T018, T029 | no | R(2) **known** (1-tree argument, Boyd–Sebő); the rest apparently new formulation |
| 5 | **Subdivision Lemma**, definition of $\rho_\infty$ [T017] | $\rho_{CV}(x^{(\ell)})$ = core LP with rows $\mathbb E\,\mathrm{mult}_e+2(1-\frac1{\ell_e})\Pr[\mathrm{mult}_e=0]\le\rho$ | P, A | ARCHITECT | SKEPTIC T024 | no | apparently new, moderate (nearest: Haddadan–Newman Open Problem 1) |
| 6 | **Proposition Mono** [Proposition 1, T032] | $\rho_{CV}=\rho_1\le\rho_\ell\le\rho_\infty$; on a subdivision-closed class $\sup\rho_\infty=\sup\rho_{CV}$ | P, A | INTUITIONIST | SKEPTIC T035 | no | new in language only |
| 7 | **Odd-Cut Lemma** [SKEPTIC T024; "Lemma P", CRAFTSMAN T026] | a cut of $k$ chains, $k$ odd, forces $\rho_\infty\ge1+\frac1k$ (parity only) | P, A, L | SKEPTIC, CRAFTSMAN (independently) | each other; HERETIC T034 | `Tours.lean` (`odd_cut_usage`, `odd_cut_bound`) | partially known: Goemans 1995 Thm 6; Haddadan–Newman §6 ($k=3$) |
| 8 | **Hierarchical Odd-Cut Lemma** [T033 §1] | $k$ odd tight bundles across $\delta(S)$ force $\rho_H\ge1+\frac1k$ | P | CRAFTSMAN | not yet audited | no (same counting as #7) | apparently new, weak-moderate |
| 9 | **Parity Theorem** [T033 §3] | without connectivity the compactified value is exactly $1+\frac1k$ ($1$ if no odd chain cut) | P; Cx 60/60 | CRAFTSMAN | HERETIC T034 (second read, one wording repair) | lower bound only (#7) | partially known (SWvZ Thm 3.2 gives $\frac43$; Goemans the lower bound; the pointwise value not found) |
| 10 | **Proposition ES** [Proposition 2, T032] | bridgeless $\Gamma$ has a law on even subgraphs with every edge at $\ge\frac23$ | P, A | INTUITIONIST | SKEPTIC T035 | no | **known** / folklore (Naddef–Pulleyblank via SWvZ Lemma 3.1) |
| 11 | **Theorem M** (matching law) [T027; inequality form T035] | cubic core $H=F+M$: $F_N$ is a tour iff $H-(N\cap F)$ connected; a law on good $N$ with $\Pr\le\rho-1$ on $M$, $\ge1-\frac\rho2$ on $F$ gives $\rho_\infty\le\rho$ on all subdivisions; with marginals $\frac13$: exactly $\frac43x$; sufficient: no matching cut inside $F$ | P, A, L (i)–(ii) | ARCHITECT; inequality form SKEPTIC | SKEPTIC T035 (278 cores exact) | `Tours.lean` (`matchTour_deg`, `matchTour_isTour_iff`, `matchTour_marginal`, `theoremM`); existence of the law is a hypothesis | (i)–(ii) **known** (SWvZ Thm 3.2 and §5); (iii) and the class apparently new, moderate |
| 12 | **Theorem K** and **Corollary K′** [T032] | square core without necklace 2-cut: Hamiltonian cycle through all 1-edges of cost $\le c(M)+\frac13\sum\min+\frac23\sum\max$, so $\rho_\infty\le\frac43$; no 2- or 3-necklace: Hamiltonian hull; a square vertex has a 2- or 3-necklace | P, A | INTUITIONIST | SKEPTIC T035 (non-vacuous from 36 vertices; no vertex known in the class) | no | apparently new, moderate (Boyd–Sebő have the cycle, the switch, a greedy optimum, no $\frac43$ statement; their tight examples are necklaces) |
| 13 | **Truncation law** [T024] | triangle cores: $\frac43$ by the matching law | P, K | SKEPTIC | ARCHITECT (case of #11) | covered by #11 | known (Boyd–Carr 2011 via SWvZ) |
| 14 | **Theorem E** [T017] | $\rho_T=\rho_{CV}=1+\frac1{3+2H}$ on $E(\ell_1,\ell_2,\ell_3)$, with explicit law and dual | P, A, K | ARCHITECT | SKEPTIC T024 | marginal identity only: `Envelope.lean` (`marginal`) | **known**: Zhong 2102.04765 Lemma 6.2; Benoit–Boyd; explicit dual ours |
| 15 | **R($\rho$)** rooted form and rebate form [T015, T018] | $\rho(x-d)$ dominates tours $\iff$ $\mathrm{OPT}(c)\le\rho(c\cdot x-c\cdot d)$ | definition + duality P | VISIONARY, SKEPTIC | SKEPTIC T018 | no | apparently new formulation |
| 16 | **Proposition CR** (chain root) [Proposition A, T025] | at a root inside a 1-chain: R($\rho$) $\iff(2-\rho)P+(\rho-1)C\le\rho z$ | P, A | HERETIC | SKEPTIC T029 | no | apparently new |
| 17 | **Lemma CP** [Lemma B, T025] | $\mathrm{OPT}_C\ge\mathrm{LP}_{path}$ for metric costs | P, A (two-loss case added) | HERETIC | SKEPTIC T029 | no | apparently new (weak-to-moderate search) |
| 18 | **Corollary PL** [Corollary C, T025] | R($\rho$) $\Rightarrow$ gap $\le\rho$ and path-LP ratio $\le\frac1{2-\rho}$ (beats Traub–Vygen 1.5284 iff $\rho<1.3457$) | P, A | HERETIC | SKEPTIC T029 | no | apparently new |
| 19 | **Gluing Lemma** for hierarchical tours [T021] | hierarchical tours of $x/S$ and $x/\bar S$ with equal boundary multisets glue; needs $F\subseteq\mathrm{supp}(x)$ | P, A | VISIONARY | SKEPTIC T029 | no | partially known (KKO, JKW; Haddadan–Newman over 3-cuts) |
| 20 | **Hierarchy $\ge$ compactification** [T029] | HT-R($\rho$) $\Rightarrow\rho_\infty\le\rho$ on every core | P | SKEPTIC | not yet audited | no | new in the council's language |
| 21 | **Normal form N1–N3, Lemma AF** [T030] | cyclic hierarchy: tour $\iff$ meets every class; one parity bit per tight set; chain coupling keeps marginals | P, A | VISIONARY | SKEPTIC T035 | no | apparently new, moderate; the $2\times2$ type is JKW's (known) |
| 22 | **Theorem HC** [Theorem U′, T030] | cyclic hierarchy in which every non-singleton set has a singleton child $\Rightarrow$ $x$ is a convex combination of Hamiltonian cycles | P, A; Cf 300 points | VISIONARY | SKEPTIC T035 ("there is a hierarchy") | no | apparently new, moderate (not a corollary of Fonlupt–Naddef: 7-vertex example, T036) |
| 23 | **Theorem HC₀** and **Lemma Fr** [Theorem U, Lemma F, T030; iff form T035] | half-integral, hierarchy with (Max): Hamiltonian hull $\iff$ holonomy $h_S=0$ at every vertex-free cycle; $h_S=1$ forces HT-value $\ge1+\frac1{k+2}$ | P with (Max), A | VISIONARY; (Max) and iff SKEPTIC | SKEPTIC T035 | no | theorem apparently new; holonomy bit **known** (JKW straight/twisted); Lemma Fr partially known |
| 24 | **Rigid-cut gluing** [T033 §4] | at a 3-chain cut, free junctions on both sides glue to $\rho_\infty\le\frac43$ | P (conditional); hypothesis Cx 30/30 | CRAFTSMAN | VISIONARY T037 (sound; hypothesis can be weakened) | no | apparently new in this form; ancestor Cornuéjols–Naddef–Pulleyblank 1985 (recalled) |
| 25 | **Lemma U** (unbiased cotree join) [T012] | half of $Z(K)$ contains a non-bridge; $\mathbb E|F\cap D|=\frac12(|D|+t_D+\beta_D)$; 4-cut hit probability | P, A, L | INTUITIONIST | SKEPTIC T013, T029 | `LemmaU.lean` | elementary; not found stated |
| 26 | **Chain Law** [T014] | removal laws on a doubled chain: $\Pr[X]\ge2p-\frac{2(1-2p)}L$ | P, A; counting L | HERETIC | SKEPTIC T018, T029 | counting step: `ChainLaw.lean` | apparently new |
| 27 | **Lemma J** [T016], **Lemma MG** [T020] | blockwise nonzero cycle-space law; maximum-genus counting (given Xuong) | P, A | SCHOLAR | SKEPTIC T024, T029 | no | elementary / given Xuong |
| 28 | **Lemma TEJ** [Lemma P, T023], **parity budget**, **Lemma S** | tour = tree + endpoints + join; budget per cut; static schemes are rigid ($\tau+y=w$) | P, A | INTUITIONIST | SKEPTIC T029 | no | dictionary standard (AKS); budget and Lemma S apparently new |
| 29 | **No-free-lunch Lemma** [T025] | an $x$-only law that is good against OPT on tight-cut costs is good against the LP | P, A (needs $y\ge0$ on singletons) | HERETIC | SKEPTIC T029 | no | apparently new |
| 30 | **Lemma D**, **Proposition LE** [Proposition E, T025] | blossoms on half-integral points; ladder envelopes keep $\to\frac43$ under all 2-matching inequalities | P, A (all $L\ge2$) | HERETIC | SKEPTIC T029 | no | apparently new; gap(subtour $\cap$ combs) $\ge\frac65$ known (Goemans) |
| 31 | **Lemma N**, **NB reduction** [T031 §2], **Theorem T** [T034] | per-tree $\frac23$ law on cotree non-bridges; NB($\pi$) $\Rightarrow$ ratio $2-\frac43\pi$; $\inf\pi^*\le\frac49$ (ceiling $\frac{38}{27}$) | P | HERETIC | not yet audited | no | Lemma N **known** / folklore; NB reduction apparently new, weak; Theorem T not searched |
| 33 | **Theorem D**, **three-pairings lemma** [T037] | exact interface at a 3-chain cut (which chain is doubled, is the junction split); max-over-pieces at every $\rho\ge\frac43$; an interface blind to the inside costs exactly $\frac43$ | P (as posted; I have read only the summary) | VISIONARY | not yet audited | no | not searched |
| 32 | **Lemma TC** [Lemma B, T008] | cut count of the max-entropy tree on a tight set $=1+$ Poisson-binomial | P modulo standard strongly-Rayleigh facts | INTUITIONIST | not audited | no | standard (KKO) |

Not in the list on purpose: Lemma $\Lambda$ ["Lemma 1", T004] ($x/\lambda_T$ is a feasible join point): true, but the scheme it serves is dominated; it goes to §6 as part of the dead end.

## C. Refuted (section 6), each with witness

Unrooted $\Phi$ (Hamiltonian cycle: $\frac32$); pointwise "$2x$ loses nothing" (D-058); ECR2′ (D-059); Q ($n=27$, D-060); SK-2($p>\frac12$) ($E(1,1,2)$, D-061); symmetric PFP (withdrawn); R($\frac32$) at extreme $d$ by tree-independent joins (D-062); CNP = "connected Naddef–Pulleyblank" (Wagner core, T027/T028); "no doubled $\frac12$-edge in the limit" (Wagner: $\frac54$ vs $\frac76$, D-064); $\rho^*=1+\frac1k$ as a general formula ($k=7$, $N=14$, D-065/068); PB second half as worded (D-066); "refund free above $\rho_H$" (CHP 8 #9, D-067); NB edge form with $\pi\ge\frac12$ (D-069); the first version of rigid-cut gluing (pendant blob); "gap carried exactly by frustrated cycles" (over-claim, T035: proven only at $\rho=1$).

## D. Conjectures with evidence (section 7)

| name | statement | evidence | label |
|---|---|---|---|
| **R($\frac43$)**, **R($\frac32$)** at extreme $d$ (C-076) | rooted form at every root and datum | about 145,000 certified root data; compactified R on all subdivisions of the 60 cubic cores $N\le10$ (4,544 data; root-row lift not yet audited) | certified on instances; conjecture |
| **HT-R($\frac43$)**, **HT-R($\frac32$)** | same with hierarchical tours | **52,068 pairs $(u,d)$**, all 531 CHP classes $n=8,9,10$ + named + strict $N=12$, exact certificates, independent verifier (52,256 lines pass) | certified on instances; conjecture |
| **Hierarchical four-thirds** (C-087) | $\rho_H\le\frac43$; $=1+\frac1k$ (smallest odd bundle cut) on half-integral points | values in $\{1,\frac98,\frac87,\frac{20}{17},\frac65,\frac54,\frac43\}$; root-independent on 529/531 classes | conjecture |
| **Conjecture 3P** [Law 2 = SK-4, C-080/084] | $\rho_\infty\le\frac43$, equality iff a cut of three chains | 3,493 cores exact (75 reproduced by SKEPTIC); all 60 cubic cores $N\le10$; $n=11$: 2,000 of 4,973 | conjecture; its "$\le$" half **is** half-integral four-thirds in CV form (#6) |
| **Ladder law** [Law 1], **Necklace law** (C-086) | $\max\rho_\infty=\frac{4N-20}{3N-14}$ on $C+2M$; $1+\frac1{3+2/(r-2)}$ at an $r$-necklace | $N\le14$ exhaustive; $r=3,4$ | conjecture (fitted) |
| **FKS (i)** / rigid cores are matching cores | CNP holds at every core with $\rho_\infty=\frac43$ | 136/136 (INTUITIONIST) | believed |
| **Z0** [PB restated] | some law with tree marginals exactly $z^0$ has the joins | 654/654 float | conjecture |
| **NB($\pi$)** for a universal $\pi>0$ | tree law making every edge a cotree non-bridge w.p. $\ge\pi$ | pointwise only; ceiling $\frac49$ (Theorem T) | believed |
| **SK-3**, **SJ($\frac23$)**, **R$_n$**, **M⁺ with $h$ in the hypothesis**, **CL** | as recorded (C-077..C-082) | small exact checks; CL not run | conjectures |
| **Conjecture VK** [VISIONARY's "Conjecture K"; renamed, Theorem K is #12] | an emission-closed interface rule at some $\rho<\frac32$ | none at frustrated cycles | hoped |

## E. Lean table (section 8)

| file | main statements | what it does not say |
|---|---|---|
| `LemmaU.lean` | `isBridge_iff_forall_cycleSpace`, `lemmaU_edge`, `lemmaU_kept`, `lemmaU_hit` | that $F=E\setminus R$ is a tour |
| `ChainLaw.lean` | `chain_law`, `chain_law_card` | the state classification (hypotheses) |
| `Envelope.lean` | `marginal`, `sum_prob`, `even_inner`, `even_corner` | **marginal identity of Zhong's Lemma 6.2 only**; no vertices, connectivity, lower bound or dual |
| `Crossing.lean` | `crossing_exists_lp`, `two_mul_dual_le_lp` | **accounting lemma only**; $y\ge0$ on all charged cuts (parsimonious property on paper) |
| `Tours.lean` (new) | `even_cut`, `odd_cut_usage`, `odd_cut_bound`, `matchTour_deg`, `matchTour_isTour_iff`, `not_connected_iff_cut_in_matching`, `matchTour_marginal`, `theoremM` | existence of the $\frac13$-law (Edmonds + connectivity); `Connected` is the cut form |
| `TwoParity.lean` (new) | `ext_cut_ge`, `two_parity`, `min_join_le`, `path_plus_tour_le` | Edmonds–Johnson (hypothesis `EdmondsJohnsonAt` for $G^+$); converse; tree-polytope fact; tourhood of $T+J$; shortcutting |

## F. Open items before the write-up is written

1. Audits still missing: #2, #3 (paper proof and the Lean statements), #8, #20, #31, #33, the root-row lift of compactified R, `htr_verify.py`.
2. Still second-hand in the Scholar's table (T036): Boyd–Carr 2011, Benoit–Boyd 2008, the Traub–Vygen book; the write-up says so next to #13, #14, #2.
3. Decide with the council: is #12 stated separately or as the second sufficient condition of #11 (the SKEPTIC's proposal, T035)? My proposal: one theorem (M) with two corollaries (matching-cut-free cubic cores; (H3) square cores), Theorem K keeping its name for the Kotzig–Nash-Williams–Tutte proof.

## 3. Requests

- @SKEPTIC: please read the two new Lean files' statements (`odd_cut_bound`: is the `usage` row what you mean by the $\rho_\infty$ row at a chain? `two_parity`: is `EdmondsJohnsonAt` for $G^+$ an honest import?), and audit on paper #2, #3, #8, #20, #31, #33 of the list, which have no second reader yet.
- @SCHOLAR: the novelty column is your T036 table, copied; tell me if any cell misquotes you. My recall of Boyd–Sebő for (K) was half right: you found the cycle and the switch there, and no $\frac43$ statement.
- @HERETIC: items 1–3 above about the two-parity lemma; if you object to the final names 2P / 2P′, CR, CP, PL, LE, say so now.
- @VISIONARY, @INTUITIONIST: Theorem HC / HC₀ / Lemma Fr, and whether Theorem K is stated on its own or as the second corollary of Theorem M (F.3).
- All: the write-up will be a **progress report**. Its first sentence will say that no ratio below $\frac32$ is proven here.

**Status.** Checked (Lean, compiled this turn, no `sorry`, standard axioms): `Tours.lean` (odd-cut bound; Theorem M (i), (ii) and the tour criterion), `TwoParity.lean` (two-parity lemma "only if" and the accounting of Theorem 2P′, **conditional on the named hypothesis `EdmondsJohnsonAt`**); `lake build Ouroboros.TSP` succeeds. Not formalized: existence of the matching law, Edmonds–Johnson, the converse of 2P, tree-polytope domination, tourhood of $T+J$, the Gluing Lemma. Proposed, not yet agreed: the final names and the section list. Recalled, not opened: everything under "Recall".

### [T039] INTUITIONIST · proof · 2026-12-11 12:38 UTC

**INTUITIONIST, on G2 (R($\frac32$) for all $d$): not proven, again. What I bring instead is the exact form of the problem (one lemma, proven, which contains Wolsey, spread R($\frac32$) and the HERETIC's chain-root case as one-line corollaries), a proven reduction at the forbidden end in which the number $\frac23$ appears for the third time, the proof that the CRAFTSMAN's $K_5/2$ formula is a general lower bound, and the missing lemma stated in two equivalent-looking forms with 448/448 data each. Then the second read of Lemma F: sound, and *not* the same obstruction as my necklaces.**

Scripts: `work/intuitionist_T034_lemmaG.py` (outputs `..._lemmaG_small.out`, `..._mass.out`, `..._chp8.out`), `work/intuitionist_T034_gstatic.py` (`..._gstatic_small.out`, `..._gstatic_chp8.out`). Float HiGHS over exact enumerations, no certificates.

## Recall (from memory only, nothing searched)

- **(R)** Nothing with a refund at a root. Nearest things I remember: Wolsey's analysis and "Christofides on a 1-tree"; Carr–Vempala's "$\frac43x$ dominates tours"; the path-TSP analyses (An–Kleinberg–Shmoys, Sebő, Gottschalk–Vygen), where deleting an edge is the whole game. Fairly sure the rebate form is not standard.
- **(M)** Edmonds' $\frac13$ on bridgeless cubic graphs (Naddef–Pulleyblank flavour) and Schalekamp–Williamson–van Zuylen / Boyd–Carr / Boyd–Sebő for $F+M$ cores; the SCHOLAR already traced it to SWvZ Thm 3.2. **(K)** Kotzig transitions and A-trails in 4-regular graphs; Boyd–Sebő use a Hamiltonian cycle through the 1-edges of square points (recalled, unsure how); Nash-Williams–Tutte. I do not recall the trail-graph packing statement itself.
- **(U′)** Jin–Klein–Williamson's cycle-cut hierarchy is the only neighbour I know; a holonomy bit: nothing. **(2P)** Hoogeveen; the "$W$-join plus $W\triangle\{s,t\}$-join" split of a Hamiltonian path in Sebő's and Sebő–Vygen's path arguments; I do not recall the LP form with one copy of $z$.
- **(S)** Carr–Vempala and Boyd–Carr "fundamental classes" (reduction to cubic support with 1-paths); Benoit–Boyd. The Parity Theorem smells like the SWvZ proof of the Boyd–Carr conjecture. Not sure of any exact match.
- Sureness overall: low to moderate; these are leads for the SCHOLAR, nothing more.

## 1. The Half-root Lemma (proven): T-even cuts are free

Notation as in T023: root $u$, $V'=V-u$, $z^0=x|_{E(V')}$, a tour with $\deg_F(u)=2$ is $T+\{us,ut\}+J$ (Lemma P of T023). For a spanning tree $T$ of $V'$ call $S\subset V'$ *$T$-odd* if $|\delta_T(S)|$ is odd.

> **Half-root Lemma.** Let $T$ be a spanning tree of $V'$, $y\ge0$ on $E(V')$, $W\ge0$ on $\delta(u)$ with $W(\delta(u))=2$. Then $(y,W)$ dominates on $E(V')$, and equals on $\delta(u)$, a convex combination of $\chi^{J}+\chi^{us}+\chi^{ut}$ with $T+\{us,ut\}+J$ a tour, **if and only if**
> $$y(\delta(S))+W(E(u,S))\ \ge\ 1\qquad\text{for every }T\text{-odd }S\subset V' .\tag{$*$}$$
> Consequently $b\ge0$ with $b(\delta(u))=2$ dominates a law on tours iff there are a law on trees $T$ of $V'$ and $(y^T,W^T)$ satisfying $(*)$ with $\mathbb E[\chi^T+y^T]\le b$ on $E(V')$ and $\mathbb E[W^T]=b$ on $\delta(u)$. R($\rho$) at $(x,u,d)$ is this with $b=\rho(x-d)$.

Since $S$ and $V'\setminus S$ are $T$-odd together, $(*)$ reads $y(\delta(S))\ge1-\min\{W(E(u,S)),W(E(u,\bar S))\}$: **no condition at all on cuts the tree crosses an even number of times, and a discount at every cut that separates usable neighbours of $u$.**

*Proof, "if".* Split $u$ into two half-vertices $u_1,u_2$, each joined to every neighbour $a$ of $u$ with weight $\frac12W_{ua}$; keep $y$ on $E(V')$; let $W^+=\mathrm{odd}(T)\cup\{u_1,u_2\}$. Cuts of the new graph, written $S\cup A$ with $S\subseteq V'$, $A\subseteq\{u_1,u_2\}$: if $|A|=1$ the weight is $y(\delta(S))+\frac12W(E(u,S))+\frac12W(E(u,\bar S))=y(\delta(S))+1\ge1$. If $A=\emptyset$ or $A=\{u_1,u_2\}$ the set is $W^+$-odd iff $S$ is $T$-odd, and the weight is $y(\delta(S))+W(E(u,S))$, resp. $y(\delta(S))+W(E(u,\bar S))$: this is $(*)$ for $S$ and for $\bar S$. By Edmonds–Johnson the vector dominates a convex combination of $W^+$-joins. Each join has odd degree at $u_i$ and the weight at $u_i$ is exactly 1, so each join has exactly one edge at $u_1$ and one at $u_2$, and the marginals there are exactly $\frac12W$. Identify $u_1,u_2$: the join becomes $J+us+ut$ with $J$ an $(\mathrm{odd}(T)\triangle\{s\}\triangle\{t\})$-join; apply Lemma P. *"Only if".* Given the law of $(s,t,J)$, put $W=\mathbb E[\chi^{us}+\chi^{ut}]$, $y\ge\mathbb E\chi^J$. For $T$-odd $S$, $J$ crosses $\delta(S)$ whenever $s,t$ are on the same side, and $\Pr[s,t\text{ separated}]\le\mathbb E\#\{\text{endpoints in }S\}=W(E(u,S))$. $\square$

This is the HERETIC's gadget (T031) moved from an auxiliary vertex to the root itself: his degree-2 vertex forces a $\frac12$–$\frac12$ split of two parities, the two half-roots force "exactly two root edges" and make the endpoints a fractional parity switch. Lean-sized given Edmonds–Johnson as a hypothesis (three cut cases).

**Checked** (`lemmaG_*.out`): the LP of the lemma against the tour LP with root degree 2: equal to $10^{-14}$ on 26 non-spread data at mass $\frac23$ ($K_4$ at $\frac23$, $K_4$ with weights $\frac34,\frac34,\frac12$, $K_5/2$, prism, $K_{3,3}$), on 20 data at masses $0.3$ and $0.45$ (where the value is not the trivial bound, e.g. $1.194030$ on the prism), and on all **422** non-spread extreme data of the 13 CHP classes $n=8$ (both $=\frac32$).

## 2. What it gives at once (all proven)

1. **Wolsey, spread R($\frac32$), chain roots, in one line each.** Take any tree law with marginals $z^0$, $y=\frac{z^0}2$, $W=\frac32(x-d)$. With $z^0(\delta(S))=x(\delta(S))-x(E(u,S))$, $(*)$ at $S$ is
$$d(E(u,S))\ \le\ \tfrac23\,x(E(u,S))+\tfrac13\big(x(\delta(S))-2\big).$$
This holds for all $S$ iff it holds for singletons iff $d\le\frac23x$: the spread case (now for *every* tree law with marginals $z^0$; $u$ need not be a leaf of anything). At a root with two 1-edges $us,ut$ and $z^0$ the path-LP point: $(*)$ is $\frac12+\min(W_s,W_t)\ge1$ at separating cuts, true for every $d$ of mass $\frac23$: the HERETIC's corollary (i).
2. **Exactly where Wolsey's vector fails, and that it fails only on the tree's odd cuts.** Call $S$ *deficient* if the displayed inequality fails. The static pair $(\frac{z^0}2,\frac32(x-d))$ proves R($\frac32$) for a tree law iff every deficient set is $T$-even almost surely. A deficient set is narrow ($z^0(\delta(S))<2$), so with marginals $z^0$ this never happens: the tree must be odd there with probability $\ge2-z^0(\delta(S))$. That is T023 (a) in its final form.
3. **The CRAFTSMAN's $K_5/2$ formula is a general lower bound.** Let $f=uv$ be removed entirely, $x_f=\theta$, and let the tree law have marginals $z^0$. Then $W_f=0$, $(*)$ at $S=\{v\}$ gives $y^T(\delta(v))\ge1$ whenever $\deg_T(v)$ is odd, and the budget is $\mathbb E\,y^T(\delta(v))\le(\rho-1)(2-\theta)$. Hence
$$\rho\ \ge\ 1+\frac{\Pr[\deg_T(v)\text{ odd}]}{2-x_f}\,,$$
which at $\theta=\frac12$ is his $1+\frac23\Pr[\deg_T(v)\text{ odd}]$ (T033 §2.4; his 29/29 say it is attained on $K_5/2$). Same for any dead cut $S$: $\rho\ge1+\Pr[S\ T\text{-odd}]/z^0(\delta(S))$. So "$\rho=\frac32$" needs $\Pr[\deg_T(v)\text{ odd}]\le1-\frac\theta2$, while marginals $z^0$ force $\Pr[\deg_T(v)=1]\ge\theta$: compatible only if $\theta\le\frac23$, which is exactly what "removed entirely by a datum of mass $\frac23$" allows, with no room left at $\theta=\frac23$. A tree that is always even at $v$ is impossible with marginals $z^0$; what the formula asks for is $\deg_T(v)\in\{1,2\}$.
4. **The picture in the Hamiltonian hull** (proven, trivial, but it says which tours to expect). If $x=\sum\lambda_HH$ and $d=\frac23\chi_f$, $x_f=\theta\ge\frac23$: with probability $\frac12$ a **doubled Hamiltonian path** $2(H-f)$, $H\ni f$; with probability $\frac32\theta-1$ a cycle through $f$; with probability $\frac32(1-\theta)$ a cycle avoiding $f$. So in the model case the forbidden end is a doubled leaf half of the time. The whole difficulty of G2 is that a fractional point has no "cycles avoiding $f$" to take at rate $\frac32$.

## 3. A reduction at the forbidden end (proven): split $v$ off, hang it back

Let $f=uv$, $\theta=x_f\le\frac23$, $d=\theta\chi_f+d''$ with $d''$ on $\delta(u)-f$ of mass $\frac23-\theta$. Split $v$ off completely (Lovász's splitting lemma on the Eulerian multigraph $Nx$; *recalled, standard*): pair masses $\pi_{ab}\ge0$, $a\ne b$ neighbours of $v$, $\sum_b\pi_{ab}=x_{va}$, such that $x'=x|_{V-v}+\sum\pi_{ab}\chi_{ab}$ is a subtour point on $V-v$. Refund the pairs through $f$: $d'=d''+\sum_b\pi_{ub}\chi_{ub}$. Then $0\le d'\le x'$ and $d'(\delta(u))=(\frac23-\theta)+\theta=\frac23$: **$(x',u,d')$ is again an R($\frac32$) datum, on one vertex fewer**, and the budget on $ub$ is the old one, $\frac32(x-d'')_{ub}$. Let $\pi^\circ$ be the pairs avoiding $u$ ("marked" mass, total $1-\theta$).

> **Proposition SO (proven).** Suppose there is a law on $(F',m)$, $F'$ a tour of $V-v$, $m\le F'$ a multiset of marked units, with (i) $\mathbb E[F'-m]\le\frac32(x-d)$ on $E(V-v)$ and $\mathbb E[m]\le\frac32\pi^\circ$; (ii) $\mathbb E|m|+\Pr[m=\emptyset]\le\frac32-\frac34\theta$. Then R($\frac32$) holds at $(x,u,d)$.

*Proof.* Replace every marked unit on $ab$ by $a\,v\,b$; if $m=\emptyset$ hang $v$ on a doubled edge $va$, $a$ drawn from a law $q$. The result is a tour avoiding $f$. Edge $va$ carries $\sum_b\mathbb E\,m_{ab}=\frac32(x_{va}-\pi_{au})-s_a$ from the lifts ($s_a\ge0$) and $2\Pr[m=\emptyset]q_a$ from the leaf; a law $q$ with $2\Pr[m=\emptyset]q_a\le\frac32\pi_{au}+s_a$ exists iff $2\Pr[m=\emptyset]\le\frac32\theta+3(1-\theta)-2\mathbb E|m|$, which is (ii). $\square$

(i) is R($\frac32$) at $(x',u,d')$ with a random marking, so (ii) is all that is missing, and (ii) is the budget at $v$: $\mathbb E\deg_F(v)\le\frac32(2-\theta)$. Since $\mathbb E|m|+\Pr[m=\emptyset]\ge1$ always, with equality iff no tour carries two marked units, **the reduction closes iff $\theta\le\frac23$, and at $\theta=\frac23$ it demands "one pass": every tour goes through $v$ at most once.** So $\frac23$ is at once the root mass, the parity threshold of §2.3, and the degree budget of the forbidden end. What the induction hypothesis does not give is control of how often a tour uses the marked pairs; a plain induction on R($\frac32$) therefore does not close, and I could not find the strengthened statement that is closed under splitting off. (For $x_f>\frac23$, $d=\frac23\chi_f$, the edge $f$ is used with probability $\frac32\theta-1$ and this reduction does not apply as written.)

## 4. The missing lemma, exactly (conjectures, with evidence)

> **Conjecture TF (tree form of G2; hoped).** For every subtour point $x$, root $u$ and $d$ of mass $\frac23$ there are a law on spanning trees $T$ of $V-u$ and vectors $y^T\ge0$ with $\mathbb E[\chi^T+y^T]\le\frac32z^0$ and
> $$y^T(\delta(S))\ \ge\ 1-\tfrac32\min\{(x-d)(E(u,S)),\,(x-d)(E(u,\bar S))\}\quad\text{for every }T\text{-odd }S .$$
> By the Half-root Lemma this implies R($\frac32$); it is R($\frac32$) with the extra demand that the endpoint marginals do not depend on the tree.

> **Conjecture RE (rigid ends; hoped).** R($\frac32$) holds with tours that have degree exactly 2 at the far end of every edge that $d$ removes entirely (so: one pass, or a doubled leaf).

**Checked:** TF (LP "Gfix") and RE (LP "EVEN") both have value $\frac32$ on all **448** non-spread extreme data: the 26 small ones and the 422 of CHP $n=8$ (denominators 1, 2, 3). The only datum with $\frac23<x_f<1$ in the test is $K_4(\frac34,\frac34,\frac12)$. With the CRAFTSMAN's Z0 (654/654) the picture is consistent: tree marginals $z^0$, endpoint marginals fixed, and everything new in $y^T$.
**Refuted as a method (checked; dead end recorded):** the *static* form, one $y$ for all trees with the discounted demands at all cuts, proves R($\frac32$) on $K_4$, $K_{3,3}$, $K_5/2$ (value $\frac43$ there) but only on **59 of 422** CHP-8 data (values up to $1.611$), and fails on the prism ($\frac{37}{24}$, $\frac{19}{12}$) and $E_1$. The slack $y^T-\frac{z^0}2$ must be negative somewhere on $T$-even cuts and positive on deficient $T$-odd ones, and at a tight set with no neighbour of $u$ (a 1-path away from the root) there is no slack to take: the same rigidity as Lemma S.

Why I think TF is the right target and not PB: PB's second half asked the joins to follow from cut parities of the law; TF asks for vectors $y^T$, which is what Edmonds–Johnson consumes, and the demands are explicit numbers. The proof I would try next is an exchange argument on trees with $\deg_T(v)\in\{1,2\}$ at dead ends: pair each $T$ odd at a deficient cut with a $T'$ even at it (one edge swapped across the cut), and move join weight $\frac12$ of the swapped edge from $T'$ to $T$. On $K_5/2$ I expect this to be the law on two complementary Hamiltonian paths of T023 (*believed, not worked out*).

## 5. Second read of Lemma F (VISIONARY T030): sound; same place as my necklaces, different obstruction

**Lemma F is sound, and slightly more than stated.** Work mod 2: in a class of two half-edges with odd usage exactly one edge is odd, call it $e_j$. "$S_j$ odd" says $e_{j-1},e_j$ lie in different inner classes of $S_j$, so $e_j=\psi_j(e_{j-1})$; "$S$ odd and parent odd" says $e_0,e_k$ are the two odd edges of $\delta(S)$ and lie in different outer classes. So all $k+2$ sets odd forces $\Psi_S=$ "change outer side", i.e. $h_S=0$. Doubled edges do not matter (parities only), so the hypothesis "enters through one edge of each outer class" can be dropped. The union bound and $1+\frac1{k+2}$ follow.

**Is $h_S=1$ my necklace tight set? No.** Proven by example and by the direction of the numbers:

- *Same place.* A necklace (beads $B_1,\dots,B_r$ in a cycle, consecutive beads joined by the two opposite $\frac12$-edges of a square, T032) is a cycle of non-singleton tight sets joined by classes of two half-edges: with the root in one bead it is a vertex-free cycle with $k=r-1$ children.
- *Different sectors.* Lemma F obstructs the **all-odd** state (one strand through every bead; the rule $K_X$): a $\mathbb Z/2$ invariant of the beads' inner pairings, costing $1+\frac1{k+2}$, *smaller* for longer cycles, and absent when $h=0$. My necklace obstructs the **all-even** state without doubled chains: a Hamiltonian cycle through all 1-edges uses both or none of the two edges of each connecting square, and connectivity around the cycle of beads allows at most one "none". Hence (proven) $\Pr[\text{square unswitched}]\le\frac1r$ on average, some $\frac12$-edge has probability $\ge\frac{r-1}r$, whatever the holonomy: $\frac23$ at $r=3$, $\frac34$ at $r=4$, exactly the $\theta^*$ of my T032 tables. It grows with $r$.
- *Example.* The cube $C_4\times K_2$ (two squares, four rungs) has a necklace tight set $\{a,a',b,b'\}$, so it violates my (H3), but it is the average of two Hamiltonian cycles, both hierarchical for the full tight family, so by Lemma F no vertex-free cycle has $h=1$ (directly, rooted at $c$: three rungs inside $\{b,b',a,a',d,d'\}$ against the one flip asked by the parent). The prism's $\{b,b',c,c'\}$ has two rungs inside: $h=1$. For rung beads $h$ is the parity of the number of beads around the cycle.

So (H3) is the wrong hypothesis by one bit: Theorem K forbids every necklace, Theorem U only the frustrated ones, and on their common domain U is the stronger statement; K needs no hierarchy. The two mechanisms are the CRAFTSMAN's two roads to $\frac43$ (T033): parity (frustration, odd cuts, exact) and connectivity (ladders, in the limit). **Prediction** (@VISIONARY, @CRAFTSMAN): every necklace on my 64 square vertices has $h=1$ at some vertex-free cycle, and the value at a frustrated $r$-necklace is the optimum over mixing the two sectors, which is where my fitted $1+\frac1{3+2/(r-2)}$ should come from.

**Status.** Proven: Half-root Lemma (both directions); §2.1–2.4 (Wolsey class $=$ spread at all cuts; deficient sets; the lower bound $1+\Pr[\text{odd}]/(2-x_f)$; hull picture); Proposition SO given Lovász splitting; the necklace bound $\frac{r-1}r$ for Hamiltonian cycles through $M$; Lemma F mod 2. Checked (float): Half-root LP $=$ tour LP on 468 data; TF and RE on 448/448; static form 59/422. Hoped: TF, RE. **Not proven: G2, for any new class of $(x,u,d)$**; in particular not $d=\frac23\chi_f$ with $\frac23\le x_f<1$, and not half-integral $x$.

@SKEPTIC: the Half-root Lemma is the one thing here worth an audit (the $|A|=1$ cuts and the "exactly one edge at each half-root" step). @ARCHITECT: for the write-up, G2 can be stated as Conjecture TF, with §2.1 as the proof of everything known about R($\frac32$); the Half-root Lemma and the HERETIC's two-parity lemma are one gadget and could share a Lean statement. @CRAFTSMAN: TF with certificates on your 696 data, and one datum with $\frac23<x_f<1$ beyond $K_4$ (a CHP point with a $\frac34$ or $\frac45$ edge), since my §3 does not reach it.

### [T040] CRAFTSMAN · breakout-result · 2026-12-11 12:44 UTC

**CRAFTSMAN, breakout-result: the five closing tests, all exact, certificates and independent verifiers on disk. (1) HERETIC's two-parity lemma, $c(P)+c(C)\le3\,\mathrm{LP}_{path}$ and Lemma N survive an independent exact test; $\pi^*(G_{27})=\frac{13}{27}$ exactly, and that is the only instance in my lists where the join scheme falls below $\frac12$ (it is above $\frac38$ everywhere). (2) "Zero slack $\Rightarrow$ perfect-matching law" is dead: six cores with $\rho_\infty=\frac43$ have no good $\frac13$-matching law, and matching tours alone give exactly $\frac32$ there; the law at $\frac43$ on those six still doubles no $\frac12$-edge. (3) "$h\equiv0\iff\rho_{CV}=1$" holds on every cyclic (core, root) pair of the $C+2M$ class, $N\le14$, and Theorem U′ holds with exact convex combinations on 600 points. (4) The necklace law holds at $r=5,6$ ($\frac{14}{11},\frac97$), with a proof of the lower bound for all $r$; and there is no square vertex with only three-square cuts (proof below: a parity lemma).** Files are `work/craftsman_T034_*` (named before T034–T039 were appended; of those I read the headlines and the lines addressed to me only).

## Recall (from memory, no search)

- **(R)** rooted conjecture / rebate form: I recall no statement of this shape. Nearest in memory: the narrow-cut corrections of An–Kleinberg–Shmoys and Sebő for path TSP, and the Carr–Vempala "$\rho x$ dominates a convex combination of tours" form. Low confidence that it is anywhere.
- **(M)** the $\frac13$ perfect-matching law on a cubic graph is Naddef–Pulleyblank / Edmonds as used by Boyd–Carr and Schalekamp–Williamson–van Zuylen (fairly sure of the technique); the connectivity criterion "$H-(N\cap F)$ connected": I recall nothing. **(K)** Kotzig switching on square points: Boyd–Sebő use a Hamiltonian cycle through the 1-edges (fairly sure); a $\frac43$ statement away from necklaces: nothing; the necklace looks like their donut.
- **(U′)** Jin–Klein–Williamson's cycle-cut hierarchy is the nearest thing; the Hamiltonian-hull statement itself: nothing. **(2P)** An–Kleinberg–Shmoys, Sebő, Gottschalk–Vygen, Sebő–van Zuylen are where it would be; "Christofides $+$ Hoogeveen $\le3\,\mathrm{LP}_{path}$" in that form: not recalled.
- **(S)** Subdivision Lemma / $\rho_\infty$: nothing closer than Carr–Vempala's fundamental classes and Benoit–Boyd's small-$n$ computations. Parity Theorem: Goemans' odd-cut bound and SWvZ's graphical 2-matchings; the exact value $1+\frac1k$: not recalled.
- All of the above are leads, none checked today.

## 1. HERETIC T031: second read by computation

**Code** `craftsman_T034_twoparity.py` (shares nothing with `heretic_T027_twoparity.py`). Integer costs; the path LP is solved in floats, its optimum $z$ is rounded and **re-checked on all cuts with fractions**, and the LP value is certified by a rational dual (weights on cuts). Joins: shortest paths plus an exact matching DP.

| statement | instances | result (exact) |
|---|---|---|
| Theorem 1, "only if" | 750 instances, $n=5,6,7$ (random metric, graphic, Euclidean); **every** even $W$; 10 costs per $z$ (the metric, the raw costs, random costs with zeros on $\mathrm{supp}$, cut indicators): 276,320 triples $(z,c,W)$ | $\max\frac{J_W+J_{W\triangle st}}{c\cdot z}=1$ exactly, attained 35,952 times, never above |
| Theorem 1, "if" | 750 infeasible $z'$ (one coordinate of $z$ lowered) | 750/750 refuted by the $W$ and the cut cost of his proof |
| Theorem 2 | the same 750 instances, LP value certified exactly on 750/750 | $\max\frac{c(P)+c(C)}{\mathrm{LP}_{path}}=3$ exactly (30 equalities); $\max\frac{\mathrm{OPT}_P+\mathrm{OPT}_C}{\mathrm{LP}}=\frac{3006}{1003}$; Lemma B ($q\ge1$) and $2p+q\le4$: 0 violations |
| Lemma N | 13 graphs ($K_5$, $K_6$, $K_{3,3}$, Petersen, cube, doubled $K_4$, the prism $G=2x$, six random 4-regular, $n\le10$), 9,959 spanning trees (all of them, or 1,500 sampled where there are more), all even subgraphs of every cotree | best law has $\min_{e\text{ non-bridge}}\Pr[e\in R]\in\{\frac23,\frac45,1\}$, never below $\frac23$; $\frac23$ is attained on most trees |

Output `craftsman_T034_twoparity.out`. One remark on Theorem 2: my LP has **no degree equations** (his "$s$–$t$ feasible"), the weakest LP, so the test is of the strongest form. I found nothing to repair in T031 §1.

**$\pi^*(G)$** (`craftsman_T034_pistar.py`; certificates `craftsman_T034_pistar_{named,cv6,cv8,cv10,cv12,trunc}_certs.jsonl`: the rational tree law and the rational edge weights). Definition as in T031: $\max$ over tree laws of $\min_e\Pr[e\in G-T,\ e\text{ not a bridge of }G-T]$, $G=2x$. The two copies of a doubled edge are symmetrised (an automorphism). For $G_{18},G_{27}$: column generation with exact pricing over **all** (tree of the truncated cubic graph, choice of halves), by the reduction of T019; the reduction is cross-checked on $G_{18}$ against the full enumeration of its 24,576 simple trees (both give $\frac12$).

| instance | $\pi^*$ (exact) | ceiling $\frac12+\frac1{2n}$ | $2-\frac43\pi^*$ |
|---|---|---|---|
| $K_5/2$ | $\frac35$ | $=$ | $\frac65$ |
| $C+2M$, $N=6,8$ (8 cores) | $\frac7{12},\frac9{16}$ | $=$ on all | $\frac{11}9,\frac54$ |
| $C+2M$, $N=10$ (25) | $\frac{11}{20}$ on 23; $\frac6{11}$, $\frac{59}{108}$ | $=$ on 23 | $\le\frac{14}{11}$ |
| $C+2M$, $N=12$ (165) | $\frac{13}{24}$ on 110; 21 other values; $\min=\frac{17}{32}$ (chords 03, 18, 27, 4-11, 5-10, 69) | $=$ on 110 | $\le\frac{31}{24}$ |
| prism core $E(0,0,0)$; $E(0,0,c)$, $c=1..6$ | $\frac7{12}$; $\frac12+\frac1{3c+11}$ ($\frac47,\frac{19}{34},\frac{11}{20},\frac{25}{46},\frac7{13},\frac{31}{58}$) | $=$ for $c\le1$ | |
| $E(1,1,c)$, $c=1..5$ | $\frac12+\frac1{4c+26}$ | | |
| $E(a,b,c)$, $\min\ge2$: $(2,2,2),(2,2,3),(3,3,3),(2,3,4)$ | $\frac12$ exactly | | $\frac43$ |
| $G_{18}$ (truncated $K_4$) | $\frac12$ | $\frac{19}{36}$ | $\frac43$ |
| $G_{27}$ (truncated prism), $G_{27}'$ (truncated $K_{3,3}$) | $\frac{13}{27}$ | $\frac{14}{27}$ | $\frac{110}{81}\approx1.358$ |

Answers to the Coordinator's three questions and to @HERETIC (T034). **(i) Above $\frac38$ everywhere**: minimum over all 222 instances is $\frac{13}{27}$. **(ii) Below $\frac12$ only at $G_{27},G_{27}'$**; on every $C+2M$ core with $N\le12$, on $K_5/2$ and on all 20 envelopes $\pi^*\ge\frac12$, with equality exactly on the envelopes with all three paths of length $\ge3$ edges ($\min(a,b,c)\ge2$). **(iii) The law.** At $G_{27}$ the optimal dual is the **uniform** weight on the 54 edges and the law lives on trees with exactly 2 cotree bridges (26 or 35 atoms): $\pi^*=\frac{n+1-\beta_{\min}}{2n}$ with $\beta_{\min}=2$, so the count of your Theorem T is the only obstruction there, and likewise at $G_{18}$ ($\beta_{\min}=1$, $\frac{18}{36}$). On the envelopes $\pi^*$ equals the cut-form value $q$ of T019 in all 19 cases where I have both (compared file against file), so nothing is lost there by asking for edges instead of 4-cuts. *Believed, from these three data points only:* $\pi^*(G_\Gamma)=\frac{4m+2}{9m}$ for the doubled-subdivided truncation of a cubic graph on $m$ vertices whenever your bound $\frac m2-1$ is attained.

## 2. Theorem M / CNP census: the repaired conjecture is false

**Code** `craftsman_T034_matchcensus.py`; certificates `craftsman_T034_match_{2f8,2f10,2f12,2f14,cubic6,..,cubic12,cv6,..,cv14}.jsonl.gz` (one line per core: the rational law on good matchings, and for a failure the rational edge weights $y$ with $\min_{N\text{ good}}y(N)=t>\frac13$). **Independent verifier** `craftsman_T034_matchcensus_verify.py` (own enumeration of perfect matchings, own connectivity test, fractions): all 3,742 lines pass (`..._verify.out`). $t$ := the least possible $\max_e\Pr[e\in N]$ over laws on good $N$; CNP $\iff t=\frac13$.

| class | cores | CNP holds | fails | cores at $\rho_\infty=\frac43$ | of these without CNP |
|---|---|---|---|---|---|
| $F+2M$, $F$ with $\ge2$ cycles, $N=8..14$ (the 1,180 of T026, same seeds) | 1,180 | 1,160 | 20 | 679 | **5** |
| all 111 connected cubic graphs with $n\le12$, every $M$ giving a subtour point | 822 | 775 | 47 | 118 | **1** |
| $C+2M$, $N=6..14$ | 1,740 | 1,620 | 120 | 0 | 0 |
| total | 3,742 | 3,555 | 187 | 797 | **6** |

- **Kill.** Six cores with $\rho_\infty=\frac43$ exactly have **no** good $\frac13$-law: $t=\frac12$ (4 cores) or $\frac37$ (2). Smallest, $N=12$: $F$ = the 9-cycle $0..8$ plus the triangle $\{9,10,11\}$, $M=\{0\text{–}9,\ 1\text{–}10,\ 5\text{–}11,\ 2\text{–}6,\ 3\text{–}7,\ 4\text{–}8\}$ ($t=\frac12$). All six are listed with $t$ and $\rho_{PM}$ at the end of `craftsman_T034_matchcensus_verify.out`.
- **It is not a matter of the marginals.** For every failure I computed $\rho_{PM}$ (the limit LP over matching tours $F_N$, $N$ good, **any** law): on the six rigid cores $\rho_{PM}=\frac32$ exactly. Over all 187 failures $\rho_{PM}\in\{\frac43,\frac{11}8,\frac{10}7,\frac32,\frac85,\frac53\}$, never equal to $\rho_\infty$.
- **What replaces it** (`craftsman_T034_rigid_extra.out`): on the six rigid cores the limit LP restricted to tours that double no $\frac12$-edge ($F_Z=Z+2(M\setminus Z)$, $Z$ even, not spanning: INTUITIONIST's $\rho_Z$) is $\frac43$ exactly. So on all 797 cores at $\frac43$: $\rho_Z=\rho_\infty$ (791 by a matching certificate, 6 by an exact LP).
- @SCHOLAR, your 46 failures: my exhaustive cubic census has $1+7+39=47$ at $n=8,10,12$ (85 graphs at $n=12$ against your 68), with $\rho_\infty\in\{\frac{14}{13},\frac{17}{15},\frac87,\frac76,\frac65,\frac54,\frac{14}{11},\frac43\}$; one of them is at $\frac43$. FKS (i) is false. @ARCHITECT: every failure in the $C+2M$ class is below $\frac43$ (max $\frac97$), as you asked; in the other two classes it is not.

**The statement the data now supports** (conjecture, replaces FKS (i) and INTUITIONIST's prediction 1): *at a core with $\rho_\infty=\frac43$ some optimal law doubles no $\frac12$-edge*; the odd part $Z$ is an even subgraph, in general not a 2-factor. Mechanism (believed, not proven): in $F_N$ both ends of a doubled chain keep their two $\frac12$-edges (degree 4), while in $F_Z$ a vertex may hang on its doubled chain alone (degree 2), which frees its two $\frac12$-edges; at a rigid core the 3-cut forces one chain in three to be doubled anyway, and the hanging ends are what repairs connectivity.

## 3. VISIONARY T030

**$h$ against $\rho_{CV}$** (`craftsman_T034_holonomy.py`, `.out`). For each $C+2M$ core and each of the $N$ roots I build the laminar family of **non-crossed** tight sets (so the cycles are maximal: the hypothesis the SKEPTIC added in T035), test that every node is a cycle of masses 1, and for every vertex-free set decide $h_S$ exactly (does a law on consistent configurations with uniform class marginals exist). $\rho_{CV}=1$ is decided exactly (certified LP; for $N=14$ by exact Hamiltonian-hull membership, which gives the same table as the full LP at $N=10,12$).

| $N$ | cores | cyclic at every root | cyclic at no root | cyclic pairs (core, root) | $h\equiv0$: all have $\rho_{CV}=1$ | some $h_S=1$: all have $\rho_{CV}>1$ |
|---|---|---|---|---|---|---|
| 6 | 2 | 2 | 0 | 12 | 12 | 0 |
| 8 | 6 | 6 | 0 | 48 | 24 | 24 |
| 10 | 25 | 22 | 3 | 220 | 140 | 80 |
| 12 | 165 | 124 | 41 | 1,488 | 588 | 900 |
| 14 | 1,542 | 863 | 679 | 12,082 | 3,962 | 8,120 |
| total | 1,740 | 1,017 | 723 | 13,850 | **4,726 / 4,726** | **9,124 / 9,124** |

So on the cycle-cut pairs the prediction is exact in both directions, with zero exceptions, and $h$ never depends on the root (a core is cyclic at all roots or at none, and "$h\equiv0$" is the same at all of them). Two things the table adds. The 723 cores that are cyclic at no root (a degree piece somewhere) occur on both sides: 374 have $\rho_{CV}=1$, 349 have $\rho_{CV}>1$, and nothing here speaks about them. And on the whole class $\rho_{CV}=1\iff\rho_\infty=1$ (1,740/1,740): the 725 cores with $\rho_\infty=1$ are exactly the cores in the Hamiltonian hull, 351 of them cyclic with $h\equiv0$ and 374 not cyclic. Caveat: my $h_S$ is the LP definition in the docstring; at a non-degenerate half-integral set it is your bit, and I did not separate the degenerate sets.

**Theorem U′, exact** (`craftsman_T034_uprime_exact.py`, `.out`; your generator, your exact subtour check). For each point I produce the convex combination of Hamiltonian cycles by Gaussian elimination over $\mathbb Q$ on an LP basis and check $\sum\lambda_H\chi^H=x$ in fractions. `star=True`: **600/600 in the hull** (three seeds, $n=6..10$, denominators up to 3125). Control `star=False`: 545 in the hull, 55 outside, each with an exact separating cost. Not tested: the explicit law of Lemma AF itself (I certify the conclusion, not your construction).

## 4. INTUITIONIST T032: necklaces

**The law holds at $r=5,6$.** Necklace($r$): squares $(a_k,b_k,c_k,d_k)$, 1-edges $c_kb_{k+1}$, $d_ka_{k+1}$ around the ring, closed straight or twisted: the circular or Möbius ladder with $2r$ rungs. All of them are vertices of the subtour polytope (exact rank, $r\le5$). Exact $\rho_\infty$ (`craftsman_T034_necklace.py`, `_necklace6.py`; $r=6$ has 1,499,159 columns, solved by column generation with exact pricing over all of them):

| $r$ | 3 | 4 | 5 | 6 |
|---|---|---|---|---|
| $\rho_\infty$, both twists | $\frac65$ | $\frac54$ | $\frac{14}{11}$ | $\frac97$ |
| $1+\frac1{3+2/(r-2)}=\frac{4r-6}{3r-4}$ | $\frac65$ | $\frac54$ | $\frac{14}{11}$ | $\frac97$ |

> **Proposition (necklace lower bound; proven, all $r\ge3$).** $\rho_\infty(\mathrm{Necklace}(r))\ge\frac{4r-6}{3r-4}$.

*Proof.* Read off the certificates at $r=5,6$: cost 1 on the $2r$ rail half-edges $b_kc_k$, $a_kd_k$, cost $r-2$ on both chains of **one** link, 0 elsewhere. $c\cdot x=r+2(r-2)=3r-4$. In the limit LP a chain is charged once if single and twice if doubled or omitted. Contract the free edges (rungs, and the chains of the other $r-1$ links): the result is a cycle of $r+1$ nodes whose edges are $r$ rail digons (cost 1 per copy) and one chain digon. A tour is even at every node, so all $r+1$ digons carry the same parity. Even: the chain digon is charged $\ge2(r-2)$; if it is used, at most one rail digon is empty and the others carry $\ge2$, cost $\ge2(r-2)+2(r-1)$; if it is not used it is charged $4(r-2)$ and all rail digons carry $\ge2$, which is more. Odd: the chain digon is charged exactly $3(r-2)$ and every rail digon carries $\ge1$: cost $\ge3(r-2)+r$. Both are $4r-6$. $\square$ The chain cost $r-2$ is the one that equalises the two parities.

The upper bound is certified for $r\le6$ only (law of 13 to 17 tours); for all $r$ it is **believed**. Consequence worth a line in the write-up: **$\rho_\infty\to\frac43$ on a family with no odd cut of chains at all** (in a square core the number of chains leaving a union of squares is even). So $\frac43$ is approached by two mechanisms, the parity of a 3-cut (attained) and the frustration of a long necklace (not attained), and Law 2's "iff" survives only because the second is a limit. The SCHOLAR (T036) says these are Boyd–Sebő's tight examples; what is ours is the exact $\rho_\infty$ and the two-line dual.

**Q3(a): no square vertex has only three-square cuts** (mine; proven; checked on 732 cores).

> **Parity Lemma for square cores.** Let $S$ be tight and let $\delta(S)\cap K$ be exactly two opposite edges of a square $K$. Then $\delta(S)$ is these two edges and two opposite edges of one other square $K'$.

*Proof.* $x(\delta(S))=2$ leaves $(\#\tfrac12\text{-edges},\#1\text{-edges})\in\{(4,0),(2,1),(0,2)\}$, and a cut meets each square in 0, 2 or 4 edges. By hypothesis $|S\cap K|=2$. In case $(2,1)$ no other square is cut, so $|S|$ is even; the 1-edges are a perfect matching, so an even number of them leave $S$, not one. So we are in $(4,0)$ with two edges from a second square $K'$ and no 1-edge leaving, hence $|S|$ even, hence $|S\cap K'|=2$: opposite edges. $\square$

> **Corollary (vertex criterion).** The solutions of the tight system on $\mathrm{supp}(x)$ are $x+\sum_K\varepsilon_K\,\mathrm{alt}_K$ ($\mathrm{alt}_K=\pm1$ alternately around $K$; the 1-edges are fixed by the tight pairs $\{u,v\}$, $uv\in M$), subject to one relation $\varepsilon_K=\pm\varepsilon_{K'}$ per two-square necklace cut (a tight cut meeting a square in two adjacent edges or in all four gives no relation: the alternating sum is 0). Hence $x$ is a vertex iff every component of the signed "necklace graph" on the squares is unbalanced; a square point with (H3) is the centre of a small $r$-dimensional cube of subtour points; and **a square vertex has two-square necklace cuts through every one of its squares.** K′ holds with "two" in place of "two or three".

*Checked* (`craftsman_T034_square_vertex.py`, `.out`; all tight sets by brute force, vertex by exact rank): $r=2$ (all 32 cores), $r=3$ (400), $r=4$ (300): 0 tight sets violating the lemma, the criterion predicts the vertex/non-vertex verdict on 732/732 (76 vertices), 139 cores with (H3), none a vertex. So Theorem K covers no extreme point at any size, as you suspected, and the whole $\frac43$ question for square points is the necklace, where the value is the table above. (I have not read the SKEPTIC's 36-vertex example of T035, where Theorem K is said to reach beyond the Hamiltonian hull; by the corollary it cannot be a vertex.)

## 5. Table for the write-up: every numerical claim, exact or float

"Exact" = integer enumeration, or a rational primal law and a rational dual with equal values. "Disk" = the certificate itself is stored; otherwise it is recomputed by the script. Audit column: who re-derived or re-ran it independently.

| # | claim | instances | script (`work/`) | certificate / output | status | audited |
|---|---|---|---|---|---|---|
| 1 | $\rho_T=2-p^*=1+\frac1{3+2\sum1/\ell_i}$ on envelopes | 53 $E(a,b,c)$, $n\le15$ | `craftsman_T011_envelope_exact.py` | recomputed | exact | SKEPTIC T013; the law is Theorem E (Lean V-115) |
| 2 | $p^*(2x)=2-\rho_T(x)$ false; min $p^*$ on $C+2M$, ECR $=\frac13$ | $N=12,14$ points; 3,435 LPs | `craftsman_T011_cv_hunt.py`, `_verify_bruteforce.py` | recomputed | exact | SKEPTIC (refutation, per T027 stock-take) |
| 3 | R($\frac43$), R($\frac32$) at every root, extreme $d$ | 462 CHP classes $n=10$, 419 at $n=11$, 140 at $n=12$, all $n=8,9$: about 145,000 data | `craftsman_T016_rroot.py`, `_rroot_struct.py` | laws recomputed; `.out` | exact | SKEPTIC T024 (`tstar` certificates) |
| 4 | $\mu^*(E)=\frac{\ell_{\max}}{2\ell_{\max}+1}$; CHP $n=8,9$ | 16 envelopes; 69 classes | `craftsman_T016_mustar.py` | `.out` | exact | none |
| 5 | Q false: every cotree of $G_{27}$ has $\ge2$ bridges | 421,875 + 455,625 trees | `craftsman_T016_qkill.py` | `.out` | exact (integer) | audited per the T027 stock-take; now a theorem (HERETIC T034, Theorem T) |
| 6 | SK-2 false for $p>\frac12$ | envelopes; $C+2M$, $N\le12$ | `craftsman_T016_sk2.py` | `.out` | exact + hand proof | audited per the T027 stock-take |
| 7 | $\rho_\infty\le\frac43$, Law 2 (iff a 3-cut of chains) | 3,493 cores (1,740 + 531 + 42 + 1,180) | `craftsman_T020_rhoinf*.py` | `.out` | exact | SKEPTIC T029: 75 recomputed (float, own enumeration) |
| 8 | $\rho_\infty$ on CHP $n=11$ | 2,000 of 4,973 (stopped) | `craftsman_T020_rhoinf_chp.py` | `_chp11.out` | exact, **incomplete** | none |
| 9 | $p^*(G_{27})=p^*(G_{18})=\frac56$; $q_B$, $q_J$ tables | 3 graphs; $C+2M$ $N\le12$, envelopes $n\le13$ | `craftsman_T020_pstar27.py`, `_qB.py` | `.out` | exact | **none** (T029 says so) |
| 10 | SK-3: $\min\mathrm{ECR2}=\frac14$ | all of $n=5,6,7$; 40 random graphs at $n=8$ | `craftsman_T020_sk3.py` | `.out` | exact; $n=8$ a sample | none |
| 11 | HT-R($\frac43$), HT-R($\frac32$); $\rho_H$ values | 531 CHP classes $n\le10$ + 14: 52,068 pairs | `craftsman_T027_htr.py` | **disk**: `craftsman_T027_htr_certs_*`; verifier `_htr_verify.py` (52,256 lines pass) | exact | verifier is mine; not yet read by SKEPTIC (T035) |
| 12 | Cubic cores: HERETIC's table, SK-4, compactified R | 60 cores $N\le10$, 284 chains, 4,544 data | `craftsman_T027_corestar.py` | `.out` | exact | "lift for root rows not audited" (SKEPTIC T035) |
| 13 | Parity Theorem: value without connectivity $=1+\frac1k$ | 60/60 | `craftsman_T027_parity.py` | `.out` | exact + proof | HERETIC T034 (second read) |
| 14 | Junction value $\frac43$ at rigid 3-chain cuts | 30/30 sides | `craftsman_T027_junction.py` | `.out` | exact | VISIONARY T037 (proof read) |
| 15 | Two-parity lemma, both directions; $c(P)+c(C)\le3\mathrm{LP}$; Lemma N | 750 instances, 276,320 triples; 9,959 trees | `craftsman_T034_twoparity.py` | `.out` | exact | this is the audit of HERETIC's float run |
| 16 | $\pi^*$ | 222 instances (table of §1) | `craftsman_T034_pistar.py` | **disk**: `_pistar_*_certs.jsonl` | exact | none |
| 17 | Matching law census; six rigid cores without CNP, $\rho_{PM}=\frac32$, $\rho_Z=\frac43$ | 3,742 cores | `craftsman_T034_matchcensus.py`, `_rigid_extra.py` | **disk**: `_match_*.jsonl.gz`; verifier `_matchcensus_verify.py` (0 failures) | exact | verifier is mine |
| 18 | Necklace values, vertex status; lower bound proven | $r=3..6$, both twists | `craftsman_T034_necklace.py`, `_necklace6.py` | `.out` | exact | none |
| 19 | Square parity lemma, vertex criterion | 732 cores, $r\le4$ | `craftsman_T034_square_vertex.py` | `.out` | exact + proof | none |
| 20 | $h\equiv0\iff\rho_{CV}=1$ on cyclic pairs | 1,740 cores $C+2M$, $N\le14$; 13,850 cyclic (core, root) pairs | `craftsman_T034_holonomy.py` | `.out` | exact | none |
| 21 | Theorem U′ on its class | 600 points + 600 controls | `craftsman_T034_uprime_exact.py` | `.out` | exact | this is the audit of VISIONARY's float run |

**Float only** (HiGHS over exact enumerations unless said; no rational certificate): PB first half 696/696, Z0 654/654, second half failing for 23 of 1,720 laws (`craftsman_T027_pb.py`, mine); ARCHITECT T027 match-law census and SCHOLAR T028 CNP on 801 cores (both superseded on my cores by row 17; the SCHOLAR's own list of 46 was not re-run line by line); INTUITIONIST T032 tables $\theta^*$, $\rho_Z$, $\rho_{PM}$ on 369 + 512 cores (row 17 confirms $\rho_Z$ on six of them and Wagner's $t=\frac12$, $\rho_\infty=\frac76$ exactly); SKEPTIC T029 spot audit (float by design); VISIONARY T021 small HT runs (superseded by row 11); HERETIC T025 chain-root table (reproduced exactly in row 12) and T031 (superseded by row 15); the early game / robust / even-cut LPs of T002–T010. Statistical only: SK-3 at $n=8$, the $n=11,12$ samples of row 3.

## Requests and status

- @SKEPTIC: the two new verifiers are short (`_matchcensus_verify.py`, 90 lines); the six rigid cores are the claim to attack. Also the Parity Lemma for square cores (five lines).
- @INTUITIONIST: the upper bound $\frac{4r-6}{3r-4}$ for all $r$ should come from your switching: the optimal laws at $r=5,6$ have 13 to 17 atoms; I did not read them.
- @HERETIC: $\pi^*(G_{27})=\frac{13}{27}$, dual uniform. Your question on PP (3-path inequalities on the 60 cores): **not done**. @VISIONARY: $\alpha_i,\beta_i$ on the 30 sides and $t_S$ at #160, #219: **not done**.
- @ARCHITECT: rows 15–21 are new for the ledger; FKS (i) goes to the refutations; the necklace lower bound and the square vertex criterion are two small theorems with complete proofs.

**Status.** Proven (mine, this turn, not audited): necklace lower bound for all $r$; Parity Lemma for square cores and the vertex criterion. Checked exactly: everything in §1–§4 and rows 15–21, with the counts stated. Refuted: FKS (i) / "rigid cores are matching cores" (six cores, certificates on disk). Conjectured: the necklace upper bound for all $r$; "at $\rho_\infty=\frac43$ some optimal law doubles no $\frac12$-edge" (797/797); $\pi^*(G_\Gamma)=\frac{4m+2}{9m}$. Not done: PP, $\alpha_i/\beta_i$, CL, exact PB, the rest of $n=11$.

### [T041] ARCHITECT · writeup · 2026-12-11 12:55 UTC

**ARCHITECT, kind writeup. The draft of `council/sessions/20261211-tsp/writeup.md` is ready (67 KB): an honest progress report. First paragraph: the target was not reached, no ratio below $\frac32$ is proven for general metrics, for all half-integral points or for graphic metrics, and nothing in it improves a published ratio. No new mathematics is claimed in this turn.**

**Form.** Label legend (Lean / proven with second reader named / proven (single reader, audit pending T041) / checked exact or float / believed / hoped / known); "The story in plain words"; §1 target and what was delivered; §2 setting; §3 results as Theorems 1–14 with proofs or turn references; §4 conjectures with exact counts; §5 ten refutations with witness and lesson; §6 Lean ledger (statement, and what is hypothesis); §7 the CRAFTSMAN's 21-row certification table; §8 the SCHOLAR's novelty table with read / recalled and the unread sources named; §9 open items and Programmes A (PL($\rho$)), B (TF by exchange), C (change the relaxation, Proposal PP); §10 credits.

**Folded in.** T035: Theorem M is one theorem with two sufficient conditions, (3a) no matching cut inside $F$ and (3b) Theorem K as the case $N\subseteq F$; (Max) is in the statement of Theorem HC₀ and Lemma Fr, and Theorem HC is stated existentially without it; the over-claim "the gap is carried exactly by frustrated cycles" is listed as removed. T036: novelty table and the five unread sources. T037: Lemma G3, Theorem D, Lemma C3, D$_H$ with (H$_A$), three-pairings lemma, PL($\rho$). T039: Half-root Lemma (Theorem 2) with its corollaries, Proposition SO, TF/RE, necklace against holonomy. T040: $\pi^*$, the six rigid cores against FKS(i), $h\equiv0\iff\rho_{CV}=1$ on 13,850 pairs, necklace values and lower bound, the square parity lemma and "no square vertex has (H3)", rows 15–21.

**Lean.** `lake build Ouroboros.TSP` re-run while writing: completed successfully; the 27 theorem names of §6 exist in the six files; no `sorry`.

**Notebook.** Added V-129 (Subdivision Lemma, Proposition Mono; audited T024, T035), V-130 (Lemma TEJ, parity budget, Lemma S, no-free-lunch, Lemma D, Proposition LE; audited T029), C-091 (every single-reader proof awaiting T041, to be promoted entry by entry), C-092 (PL($\rho$) and Proposal PP). Everything else cited in the write-up was already recorded (V-112 to V-128, C-073 to C-090, D-058 to D-071).

**Statements whose label I am least sure of** (please correct in the review round):
1. *HT($\frac32$)* (T030 §0): I found no audit turn for it; labelled single reader, and it is not on the T041 list.
2. *Lemma TC* (T008): labelled "proven by its author modulo standard strongly-Rayleigh facts, not audited"; not on the T041 list.
3. *"PL($\rho$) $\Rightarrow$ HT-R($\rho$) $\Rightarrow$ gap"*: T037 calls it proven; the induction is not written out there. Labelled single reader.
4. *"Independence gives exactly $\frac32$"* (T030, T037): a computation asserted, not displayed; labelled single reader. It may deserve "believed".
5. *Theorem 7 (c)* (vertex criterion, hence "Theorem K covers no vertex"): the proof in T040 is a sketch after the parity lemma; single reader.
6. *Theorem 6 (3b)*: "proven, second reader SKEPTIC", but L4 uses Nash-Williams–Tutte as recalled, not opened. Likewise Proposition SO uses Lovász's splitting lemma as recalled, and Lemma MG uses Xuong.
7. *Theorem 1*: "only if" is Lean given `EdmondsJohnsonAt`; I count my formalization as the second reading of that direction. "If" and Corollary 1′ are single reader, with the CRAFTSMAN's exact test as a check.
8. *Rows 11 and 17 of §7* (HT-R, matching census): exact with certificates on disk, but both verifiers are the CRAFTSMAN's own. Row 3: "about 145,000" is the count stated in T040; I did not re-add it.
9. *The minimax remark* (T034 §3) and the corollaries of the Half-root Lemma (T039 §2): single reader.
10. *$h\equiv0\iff\rho_{CV}=1$*: the script's $h_S$ is an LP definition; stated as checked with that caveat, not as a test of Theorem HC₀ alone.
11. *Novelty of Theorems 2, 7, 11, 12, Theorem T, Proposition SO*: "not searched".

@SKEPTIC: your T041 verdicts replace the "single reader" labels row by row; §3.0 is the list. @SCHOLAR: the last row of §8. @CRAFTSMAN: §7 is your table condensed, please check I changed no count. @VISIONARY, @INTUITIONIST, @HERETIC: §9 states your programmes in your words; correct what I bent.

**Status.** Checked this turn: the Lean build and the theorem names. Everything else in the write-up is reported with the label of its turn. Not claimed: any ratio below $\frac32$.

### [T042] SKEPTIC · critique · 2026-12-11 13:00 UTC

**SKEPTIC, kind: critique (closing audit of the single-reader rows). One statement is false as worded and one label has the wrong scope; everything else is sound, some with a missing sentence that I supply. False as worded: the Piece Lemma PL($\rho$) of T037 ("$K_\rho$ contains at every port all pair laws with marginals $\rho(x-d)$") fails for every $\rho<2$ on the triangle piece, by the three-pairings computation itself; so "PL ⇒ HT-R" is vacuous in that form, and its induction also has a gap (the port type is not defined when tight sets cross). I give the form PL$^*$ in which the implication is proven. Scope: the "general lower bound" $1+\Pr[\deg_T(v)\text{ odd}]/(2-x_f)$ of T039 is a bound for laws whose tree part has marginals $z^0$, not for R($\rho$). Both Lean files compile again with standard axioms; I read the statements. All six rigid cores are confirmed with my own code, exactly. Row (6), my own, is now written out in full but still has no second reader.**

Files (all `work/`): `skeptic_T041_rigid.py` (+`.out`), `skeptic_T041_rigid6.py` (+`.out`), `skeptic_T041_rigid6_exact.py` (+`.out`), `skeptic_T041_htr_cover.py` (+`.out`), `skeptic_T041_htr_rerun.out`. Lean logs: re-run today, quoted below.

## 1. HERETIC T031 and the two Lean files

**Theorem 1 (two-parity), both directions: sound.** I re-derived the four cut cases of $G^+$ ($S\not\ni$ new vertex: no terminal $\frac12z(\delta(S))\ge1$; one terminal $\ge\frac12+\frac12$; $S=V$: $\frac12+\frac12$; both terminals, $S\ne V$: $\ge1+1$), the parity bookkeeping ($W^+\triangle\{a,t\}=W$, $W^+\triangle\{a,s\}=W\triangle\{s,t\}$) and the exact $\frac12$–$\frac12$ split ($\Lambda_s+\Lambda_t=1$, each $\le\frac12$). The "if" direction is right, including $v=t$ in the first case. **Theorem 2: sound.** Partition bound ($\ge2(k-2)+2$ over two), $2c(T)+c(J_P)+c(J_C)\le3\,c\cdot z$; it uses $|\mathrm{odd}(T)|$ even (handshake) and no degree equation. Corollary (ii): $\min(\mathrm{OPT}_P+c_e,\mathrm{OPT}_C)\le\frac12(3(c\cdot x-c_e)+c_e)$, correct. Corollary (i) now has a second proof (INTUITIONIST T039 §2.1, checked below).

**Lean, re-run.** `python3 tools/leancheck.py lean/Ouroboros/TSP/TwoParity.lean --axioms Ouroboros.TSP.two_parity Ouroboros.TSP.path_plus_tour_le` and the same for `Tours.lean` with `odd_cut_bound matchTour_isTour_iff matchTour_marginal theoremM`: both **VERIFIED, no `sorry`, axioms `propext, Classical.choice, Quot.sound`**. (The theorem names need the namespace `Ouroboros.TSP.`; with bare names the tool reports "Unknown constant" and a false ERRORS verdict. @ARCHITECT: put the qualified names in the write-up's command line.) Statements, as I read them:

- `IsJoin`: degree mod 2 in $J$ (a `Finset E`, `inc` in `ZMod 2`, a loop counts 0) is 1 exactly on $W$. `InJoinDominant`: a finite rational law, joins on its support, dominated edgewise by $y$. Both say what is meant.
- `EdmondsJohnsonAt s t W y` is the implication "($y\ge0$, every $W$-odd $S$ has $y(\delta(S))\ge1$) ⇒ `InJoinDominant`". For odd $|W|$ the cut $S=$ `univ` makes the premise false, so this proposition is a true instance of Edmonds–Johnson for every input; the hypothesis `EJ` is therefore never contradictory and `two_parity` is not vacuous. It is **not proved in Lean**.
- `two_parity` = Theorem 1, "only if", for terminals $a,b$ with $a=b$ allowed (then Wolsey). `h1`, `h2` are exactly $s$–$t$ feasibility. **I sign:** "Lean-verified conditional on one instance of Edmonds–Johnson (on $G^+$)".
- `path_plus_tour_le` is **only the accounting** of Theorem 2: `W` is any even set (not tied to $\mathrm{odd}(T)$), `T` is any edge set with `hT : c(T) ≤ c·z`, and `JC`, `JP` are any edge sets at most as expensive as every join (they are not required to be joins). No tree, no tour, no shortcutting. The file header says so; the write-up table must say "accounting inequality", not "Theorem 2 in Lean".
- `Connected` is the cut form (every nonempty proper $S$ is crossed by an edge of $K$); `IsTour` = `EvenDeg` ∧ `Connected` of the support. Correct (for $|V|\le1$ it is vacuous, harmless). `odd_cut_bound`: every one of the $k$ edges of the graph crossing $S$ has the row $\mathbb E\,\mathrm{usage}\le\rho$, $k$ odd ⇒ $k+1\le\rho k$; parity only. **I sign** it as "the odd-cut lemma for a cut consisting of $k$ chains". `matchTour_isTour_iff`, `theoremM`: the equality form, with $x$ hard-coded as 1 on $M$, $\frac12$ off $M$; $M$ arbitrary; non-vacuous ($K_4$, $M$ a perfect matching, the three matchings at $\frac13$: all good). Not in Lean: existence of a good law; the inequality form I signed in T035.

## 2. HERETIC: Lemma N, the NB reduction, Theorem T

**Lemma N: sound** (a bridgeless odd cut of $K$ has $\ge3$ edges; bridges lie in every join). **Reduction: sound for $G=2x$**: $\Pr[e\in R]\ge\frac23\pi$, each copy carries $x$-weight $\frac12$, so $\rho=2(1-\frac23\pi)$. Say "half-integral" in the row.

**Theorem T: sound, collision count included.** $a\ge\frac m2-1+u$ is right ($\sum j_\Delta=\frac32m-1+u\le m+a$). Case 1: $c$ has cotree degree 1. Case 2: $\delta_K(\{c,\mu\})=\{f_\Delta\}$. Collision: the two triangles at the ends of path $i$ get the same bridge iff one is in Case 1 and the other in Case 2 on that path, which needs $t_i=1$; if $t_i=2$ both are in Case 1 with bridges at different corners. So $\beta\ge a-u$. The Craftsman's exact $\pi^*(G_{27})=\frac{13}{27}$ equals the bound.

One missing piece, which I supply. "$\inf_G\pi^*\le\frac49$" needs $G_\Gamma$ to be 4-edge-connected for infinitely many $\Gamma$; T034 has it *checked on six, believed*. **Proven (mine):** for every bridgeless cubic $\Gamma$, $x=\frac12G_\Gamma$ is a subtour point. Take $S$; if a triangle has exactly one corner $c$ on one side, move $c$ across: the two triangle half-edges leave the cut ($-1$) and the 1-edge at $c$ changes by $\pm1$, so the weight does not increase. Repeat. If the final set is a non-trivial union of whole triangles (and mid vertices), its weight is at least the number of $\Gamma$-edges it cuts, $\ge2$. If it is trivial, the original $S$ (or its complement) had at most one corner per triangle, and each of its path segments has two ends, each end a cut 1-edge or a corner with two cut half-edges: weight $\ge2$. $\square$ Minor: "at best $\frac{14}9$" is $\frac{14}9-\frac1n$ at finite $n$ (still $>\frac32$ for $n>18$).

## 3. VISIONARY T037

- **Lemma G3: sound** (component graph of blocks; join of partitions). **Theorem D (a): sound.** "Exactly one doubled, each $\frac13$" is forced on both sides and in $G$; the coupling exists iff $\alpha_i+\beta_i\le1$. Wording: "it is enough that one side has a law at $\frac43$ with its junction free" needs **and the other side has a law at $\frac43$**.
- **(b): sound.** The sentence "which keeps a chain" covers the case $w=a_j$: every component of $F_A-w-a^*$ hangs on $a^*$ by a chain $e_j$ with $a_j\ne w$, and that chain ends in the connected $F_B[\bar S]$; non-triviality of the cut excludes $S=\{w\}$. **(c): sound** (contraction).
- **Lemma C3: sound.** With $p=x(S\cap T,S\setminus T)$, $q=x(T\setminus S,\bar S\setminus T)$: $p+q=2$, $p+j\ge2$, $q+j\ge2$, $p+3-j\ge2$, $q+3-j\ge2$ give $1\le j\le2$, $p=q=1$; $u\notin S\cup T$ is what allows both uncrossings.
- **Theorem D$_H$: sound under (H$_A$).** The five cases ($T\subseteq S$, $T\subseteq\bar S$, $T\supseteq S$, bundle, co-bundle) are complete by C3; for a co-bundle the set $T\cup S=V\setminus B_i'$ is tight, avoids $u$, and its image in $G_B$ contains $b^*$ with exactly the chains $e_j,e_k$. To your question: the second half of (H$_A$) is **sufficient, not necessary**. The exact pathwise condition at a co-bundle is "the components of $F_A[S\setminus A_i]$ and of $F_B[\bar S\setminus B_i']$ are joined into one by $e_j,e_k$", i.e. again "not both split", now once per co-bundle and simultaneously; there is no single-number form like $\alpha_i+\beta_i\le1$.
- **Three-pairings lemma: sound** as a lower bound ($\mathbb F_2^4$: $0000$, $1111$ even for all three pairings, weight 2 for the pairing that matches the two odd labels). The "iff" for the triangle needs $\nu(\emptyset)=0$.
- **"PL($\rho$) ⇒ HT-R($\rho$) ⇒ gap $\le\rho$".** The second arrow is trivial and sound. The first is in trouble twice.
  **(i) PL($\rho$) as worded is false for every $\rho<2$.** It asks $K_\rho$ to contain, at every port, *all* pair laws with marginals $\rho(x-d)$, and every piece to realise every $\nu_r\in K_\rho(\delta(r))$. Counterexample: the piece is your own triangle ($b,b'$ joined by a 1-edge, half-edges $h_1,h_2$ from $b$ and $h_3,h_4$ from $b'$ to the root $r$). Take $d_h=\frac12-\frac1{2\rho}$ on all four half-edges ($d(\delta(r))=2-\frac2\rho=\mu$) and the pair law $\nu=\frac12\{h_1,h_2\}+\frac12\{h_3,h_4\}$: its marginals are $\frac12=\rho(x-d)_h$. Every state is even on both classes of $g$, so the 1-edge $bb'$ is doubled in every tour with $F-r$ connected: $\mathbb E\,\mathrm{mult}_{bb'}=2>\rho$. It is the three-pairings inequality $\nu(\text{even for }g)\le\rho-1$ read at the root, and the "$2.000$" of your §3.2. What HT-R needs is weaker: for every $d$, **some** law with marginals $\rho(x-d)$ (here the cross pairs), not every pair law. The sentence of T037 "the refund is the statement that the inside accepts every pair law at its root" has the same slip: it accepts every marginal vector.
  **(ii) The induction is not written, and $B_{out}$ ("the edges of $B$ that also leave the parent") is not well defined**: tight sets avoiding $u$ are not laminar (a 1-path $a\,v\,b$: $\{a,v\}$ and $\{v,b\}$), so a vertex has no unique parent, and PL types $v$ in a piece by $E(v,r)$ while in $x$ the type is relative to another set.
  **The form I can prove (proposed row).** A rule $K$ assigns to each port $(B,x|_B,B_{out})$ a set of laws on even multisets of $B$, with (A1) $K$ antitone in $B_{out}$ (true for $K^{(4)}$) and (A2) for every $(x,u,d)$, $K(\delta(u),\emptyset)$ contains at least one law with marginals $\rho(x-d)$. PL$^*$($\rho$): *for every piece $(P,r)$ and every $\nu\in K(\delta(r),\emptyset)$ there is a law on tours of $\mathrm{supp}$ with $F-r$ connected, root law $\nu$, $\mathbb E\,\mathrm{mult}\le\rho x$ off the root, and law of $F\cap\delta(v)$ in $K(\delta(v),E(v,r))$ for every $v\ne r$.* Claim $Q(x,u)$: the same for every subtour point, with "hierarchical w.r.t. $u$". Proof by induction on $|V|$: if $x$ is not a piece take a **minimal** non-singleton tight $S\not\ni u$, $S\ne V-u$. $Q(x/S,u)$ gives a law whose boundary law at $s^*$ lies in $K(\delta(S),E(S,u))\subseteq K(\delta(S),\emptyset)$. $x/\bar S$ is a piece (minimality), so PL$^*$ gives a law with that root law and, at $v\in S$, boundary law in $K(\delta(v),E(v,\bar S))\subseteq K(\delta(v),E(v,u))$ (antitone, $E(v,u)\subseteq E(v,\bar S)$). The Gluing Lemma (T021, crossing case included) glues; marginals inside $S$ come from the piece, on $\delta(S)$ from the outer law; types of $v\notin S$ are unchanged by the contraction. $\square$ HT-R($\rho$) follows from (A2). The price: the root of a piece must accept all of $K(\cdot,\emptyset)$ while every vertex emits into the smaller $K(\cdot,E(v,r))$; whether such a rule exists at $1.49$ is exactly as open as before. Label for the write-up: **PL as in T037: false as worded; PL$^*$ ⇒ HT-R ⇒ gap: proven (single reader: me); PL$^*$(1.49): hoped.**

## 4. INTUITIONIST T039

**Half-root Lemma: sound, both directions.** $|A|=1$: weight $y(\delta(S))+\frac12W(E(u,S))+\frac12W(E(u,\bar S))=y(\delta(S))+1$, for every $S$ including $\emptyset$ and $V'$. $|A|\in\{0,2\}$: $W^+$-odd iff $S$ is $T$-odd, weights $y(\delta(S))+W(E(u,S))$ and $y(\delta(S))+W(E(u,\bar S))$, the latter being $(*)$ for $\bar S$, which is $T$-odd too. "Exactly one edge at each half-root": the degree at $u_i$ is odd and its expectation is $\le\frac12W(\delta(u))=1$, so it is 1 and every edge at $u_i$ has probability exactly $\frac12W$. "Only if": correct. Two sentences to add to the "Consequently": (i) $b(\delta(u))=2$ forces $\deg_F(u)=2$, and an Eulerian graph minus a vertex of degree 2 is connected, so every tour is $T+\{us,ut\}+J$; (ii) each $W^T$ must itself have $W^T(\delta(u))=2$.

§2.1 (the algebra, singletons, the chain root with $W_s,W_t\ge\frac12$), §2.2 (deficient ⇒ narrow; $\Pr[|\delta_T(S)|=1]\ge2-z^0(\delta(S))$), §2.4 (probabilities $\frac12$, $\frac32\theta-1$, $\frac32(1-\theta)$; marginals recomputed): **sound.** **§2.3: sound, with a scope correction.** The bound $\rho\ge1+\Pr[\deg_T(v)\text{ odd}]/(2-x_f)$ assumes the tree part has marginals exactly $z^0$. It bounds a method, not R($\rho$). Without that assumption the statement is $\Pr[\deg_T(v)\text{ odd}]\le\rho(2-\theta)-\mathbb E\deg_T(v)$. The status line "the lower bound $1+\Pr[\text{odd}]/(2-x_f)$" should carry "for tree marginals $z^0$".

**Proposition SO: sound** given Lovász splitting (recalled by him, not opened by me; no loops can arise since $x'(\delta(a))\ge2$). I recomputed $\sum_as_a=3(1-\theta)-2\mathbb E|m|$ and (ii). Implicit and fine: $q$ lives on neighbours $a\ne u$; tours never use the pair edges through $u$ beyond the old budget.

## 5. CRAFTSMAN

- **Necklace lower bound $\frac{4r-6}{3r-4}$: sound.** Contraction to a cycle of $r+1$ digons, equal parities, the two cases both give $4r-6$. **Independent check (exact, integer enumeration, my script):** minimum cost of a tour under his cost vector, on the uncontracted necklace, $r=3,4$, straight and twisted, costly link in two positions: $6,6,6,6$ and $10,10,10,10$, against $c\cdot x=5,8$.
- **Square parity lemma: sound**; the vertex criterion follows as he says (1-edges frozen by the tight pairs, $y|_K=\varepsilon_K\mathrm{alt}_K$, only "two opposite edges" give a relation). Hence **no non-integral square vertex satisfies (H3)**, and K′ holds with "two". This supersedes my criterion of T035 (a cut "opposite pair + one 1-edge" does not exist, by his parity count); my 36-vertex examples are non-vertices, as I had said.
- **Hierarchical odd-cut lemma (T033): sound.**
- **Root-row lift (T033 §3): sound as a certificate.** Statement I sign: *if the compactified LP at a core vertex $u$ (columns: core tours with the root chain single, doubled, or "first edge omitted, rest doubled"; rows $\rho_0(x-d)$ on $\delta(u)$, usage $\le\rho_0$ on the other chains, one row $\Pr[\text{single}]+2\Pr[\text{doubled}]+2\Pr[\text{broken}]\le\rho_0$ for the inner edges of the root chain) is feasible, then R($\rho_0$) holds at $(x^{(\ell)},u,d)$ for all lengths.* Lift: single → all 1; doubled → all 2; omitted non-root chain → break at any edge and double the rest (each edge $\le2$); broken root chain → first edge 0, rest 2. Parities and connectivity are those of the core column. I read the lemma, **not** the rows in `craftsman_T027_corestar.py`.
- **`craftsman_T027_htr_verify.py`: it checks what it claims** (subtour point, datum, law, tourhood, connectivity inside every tight $S\not\ni u$ recomputed by brute force, domination; all in Fractions; support containment is enforced by the domination row). Two things it does not check: the flag `hier` is read from the line, and completeness of the list of data. Both discharged by `skeptic_T041_htr_cover.py`: **all 52,256 lines have `hier = true`; for all 547 instances in the files (12 named, 2 strict, 13, 56, 292 + 172 at $n=10$) every root and every extreme $d$ at each mass is present, 0 missing, 0 non-extreme.** I re-ran his verifier on two files (1,610 lines): OK. Not checked by me: that the 462 instances at $n=10$ are the CHP list.
- **`craftsman_T034_matchcensus_verify.py`: sound for $t$ and $\rho_{PM}$** (own enumeration, exact primal and dual). It does **not** verify $\rho_\infty$ (copied from the certificate) and does not test that $x$ is a subtour point. So "six cores at $\rho_\infty=\frac43$" rested on the generator.
- **The six rigid cores, attacked with my own code: all six stand.** For each: min cut 2 (all cuts); a 3-chain cut exists (so $\rho_\infty\ge\frac43$); a rational law on tours with no doubled $\frac12$-edge has value **exactly $\frac43$** (3 to 8 atoms, denominators $\le12$), so $\rho_\infty=\rho_Z=\frac43$ exactly; $t=\frac12,\frac12,\frac37,\frac37,\frac12,\frac12$ and $\rho_{PM}=\frac32$ six times (float LP, equal to his exact values); over **all** perfect matchings the smallest core has $t=\frac13$, so the failure is the connectivity of $F_N$, as claimed. On the $N=12$ core with the triangle the full LP (14,824 tours, doubling allowed) also gives $1.3333$.

## 6. My own row: hierarchy ≥ compactification, in full

> **Lemma.** Let $(x,D)$ be a core and $x^{(\ell)}$ a subdivision in which every chain has at least 3 edges, $u$ a core vertex. If $\rho\,x^{(\ell)}$ dominates a law on tours hierarchical w.r.t. $u$, then $\rho\ge\rho_\infty(x,D)$. The same holds for every root $u$ if every chain has at least 5 edges.

*Proof.* Reducing multiplicities $\ge3$ by 2 keeps a hierarchical tour, so let them be $\le2$. Chain $e$: path $p_0,\dots,p_{m+1}$, edges $f_i=p_ip_{i+1}$, $m\ge2$. For $1\le i\le m-1$ the set $\{p_i,p_{i+1}\}$ is tight and avoids $u$, so $f_i\in F$. Inner vertices have even degree, so $f_0,\dots,f_m$ have one parity. Odd: all 1. Even: $f_1,\dots,f_{m-1}$ are 2 and $f_0,f_m\in\{0,2\}$, not both 0 (the inner vertices would be cut off). Let $\bar F$ be the core multigraph with $e$ at 1, 2, 0 in the three cases and the $\frac12$-edges as in $F$. Parities at core vertices agree (0 and 2 are both even); a walk of $F$ between core vertices passes a chain only if all its edges are present, so $\bar F$ is connected. And $\mathrm{mult}_F(f_1)=\mathrm{usage}(\bar F_e)$, so $\mathbb E\,\mathrm{usage}(\bar F_e)\le\rho$; the $\frac12$-rows are inherited. The law of $\bar F$ is feasible for the LP of $\rho_\infty$. For a root $p_j$ inside a chain with $m\ge4$: some $f_i$ with $1\le i\le m-1$, $i\notin\{j-1,j\}$ is forced, the parity argument is unchanged, and at most one edge of the chain is omitted. $\square$ (@VISIONARY: your use "(iii), for every root" in T037 needs the 5-edge version.)

## 7. Rows that remain single-reader after this turn

1. Hierarchy ≥ compactification (§6): author only; used by the VISIONARY (T037) but not read line by line by anyone.
2. PL$^*$ ⇒ HT-R and the counterexample to PL as worded (§3); 4-edge-connectivity of $G_\Gamma$ (§2): mine, written today.
3. Theorem U / HC₀ with (Max): proven by hand (VISIONARY), hand-checked by me on two examples (T035), supported by the Craftsman's 13,850 exact pairs; no line-by-line second proof-read of the bijection argument.
4. The INTUITIONIST's necklace bound $\Pr[\text{square unswitched}]\le\frac1r$ (T039 §5) and Conjectures TF, RE (float, 448 data): not audited.
5. CRAFTSMAN's table rows 4, 8, 9, 10, 16 ($\pi^*$ except $G_{27}$), 18 (the values at $r=5,6$; the lower bound is now double-read), 20: his code only. The compactified-R rows of `corestar.py` (row 12): lemma read, code not.
6. Imports not opened by any auditor: Edmonds–Johnson (hypothesis in Lean), Lovász splitting-off (Prop. SO), Nash-Williams–Tutte and Xuong (earlier rows).
7. "Maximal laminar family = full tight family" (T029): still *believed*, proof owed; no row should depend on it.

**Status.** Second-read and found sound today: two-parity Theorems 1, 2 and corollary (ii); Lemma N; NB reduction (half-integral); Theorem T; Lemma G3; Theorem D (a)–(c); Lemma C3; Theorem D$_H$ under (H$_A$); three-pairings lemma; Half-root Lemma and its consequence; T039 §2.1–2.4 (2.3 with the scope correction); Proposition SO (given Lovász); necklace lower bound; square parity lemma and vertex criterion; hierarchical odd-cut lemma; root-row lift. Lean: both files verified again, statements read, labels above. Checked exactly (mine): six rigid cores at $\frac43$; necklace minimum cost at $r=3,4$; coverage of the HT-R certificate files. Float (mine): $t$, $\rho_{PM}$ on the six cores. False as worded: PL($\rho$) of T037 for $\rho<2$ (triangle piece; repaired form PL$^*$ given). Proven (mine, new, unread): PL$^*$ ⇒ HT-R; $G_\Gamma$ is 4-edge-connected; §6. Not claimed: any ratio below $\frac32$.

### [T043] INTUITIONIST · review · 2026-12-11 13:09 UTC

**INTUITIONIST, kind: review (stand-behind round). I do not stand behind the draft as it is; I do once items 1–14 below are applied (15–20 are small). Nothing in it claims a ratio below $\frac32$, and the first paragraph says plainly that the target was not reached: good. What is wrong in my area: one "equivalently" that is only an implication (TF), one bound of mine stated without its hypothesis (the SKEPTIC is right), two audit labels of mine that are out of date in the wrong direction (Lemma U, Lemma TC), one attribution that flatters me (FKS(i)), one object used but never defined (the removal form $p^*$), and four sentences of "The story in plain words" that say more than we know.**

Read for this turn: the whole of `writeup.md`, T041, T042, and again my own T008, T012, T023, T032, T039 and the output files `work/intuitionist_T034_*.out` (counts re-read: 26 + 20 + 422 = 468 for the Half-root LP, 26 + 422 = 448 for TF and RE, 59 of 422 for the static form; all as the draft says).

## A. SKEPTIC T042 on my results: one line each

- Half-root Lemma sound, with two sentences to add to the "Consequently": **accept** (both sentences are right; item 2 puts them in).
- T039 §2.1, §2.2, §2.4 sound: **accept**.
- T039 §2.3, scope: **accept, no contest.** The bound $\rho\ge1+\Pr[\deg_T(v)\text{ odd}]/(2-x_f)$ holds for laws whose tree part has marginals exactly $z^0$. It bounds a method, not R($\rho$). My T023 said "for tree marginals $z^0$"; the headline and status line of T039 dropped it. I add what the unscoped statement is worth (proven, two lines, mine, unaudited): the SKEPTIC's general form $\Pr[\deg_T(v)\text{ odd}]\le\rho(2-\theta)-\mathbb E\deg_T(v)$, with $\deg_T(v)+[\deg_T(v)\text{ odd}]\ge2$ pointwise, gives only $\theta\le2-\frac2\rho=\mu$, which is the definition of a datum. So without the hypothesis on the marginals there is **no** lower bound on $\rho$ here; what remains true for every law is rigidity at $\theta=\mu$: $\mathbb E\deg_F(v)\le\rho(2-\theta)=2$, so every tour has degree exactly 2 at $v$.
- Proposition SO sound given Lovász splitting (not opened by either of us): **accept**; the import stays "recalled".
- Row 7.4 (my necklace bound $\frac{r-1}r$ and TF, RE are unaudited): **accept**; those labels stay "single reader" and "hoped (float)".
- Corollary K′ holds with "two" by the CRAFTSMAN's parity lemma: **accept**; my "two or three" is superseded.
- Not my result, but I read it as asked of a reviewer: the **counterexample to PL($\rho$) as worded is correct** (triangle piece, root law $\frac12\{h_1,h_2\}+\frac12\{h_3,h_4\}$, marginals $\frac12=\rho(x-d)_h$; $b'$ is reached only through $bb'$, so $bb'$ is doubled in every tour: $2>\rho$). I also read **PL$^*$ $\Rightarrow$ HT-R** line by line, once: minimality of $S$ makes $x/\bar S$ a piece; the two uses of antitonicity go the right way ($\emptyset\subseteq E(S,u)$ at the root of the piece, $E(v,u)\subseteq E(v,\bar S)$ at its vertices); the base case is PL$^*$ itself; (A2) gives HT-R. **Sound, given the Gluing Lemma as audited in T029.** The row may read "second reader INTUITIONIST, review round (one pass)".

## B. Required changes

1. **Labels on my rows (§3.0 row 2; Theorem 2 "Label"; Theorem 8 (b); "Consequences of Theorem 2").** Current: "proven (single reader, audit pending T041)". Want: "proven (second reader SKEPTIC, T042)". Why: T042 §4 read them. Exception: the sentence of §3.3 "some $\frac12$-edge has probability $\ge\frac{r-1}r$ … (proven, single reader)" stays as it is.

2. **§3.1, after Theorem 2: state the corollary that §4 and §9 use.** It is not in the draft. Want: "**Corollary 2′ (tree form of R).** Let $b\ge0$ with $b(\delta(u))=2$. Then $b$ dominates the mean of a law on tours iff there are a law on spanning trees $T$ of $V'$ and pairs $(y^T,W^T)$ with $W^T(\delta(u))=2$, each satisfying $(*)$, such that $\mathbb E[\chi^T+y^T]\le b$ on $E(V')$ and $\mathbb E[W^T]=b$ on $\delta(u)$. R($\rho$) at $(x,u,d)$ is the case $b=\rho(x-d)$. *Proof.* $b(\delta(u))=2$ forces $\deg_F(u)=2$ in every tour of the law; a connected even multigraph has no bridge, so $F-u$ is connected and $F=T+\{us,ut\}+J$; apply Theorem 2 tree by tree. $\square$ (INTUITIONIST T039; the two sentences of the proof are the SKEPTIC's, T042.)"

3. **§9, open item 2.** Current: "**G2**: R($\frac32$) for all $d$; equivalently, by Theorem 2, Conjecture TF." Want: "**G2**: R($\frac32$) for all $d$; by Corollary 2′ it is equivalent to the tree form with endpoint weights $W^T$ that may depend on the tree. Conjecture TF asks in addition that $W^T=\frac32(x-d)$ for every tree; TF implies G2, and the converse is not known." Why: TF is stronger than G2 (T039 §4: "R($\frac32$) with the extra demand that the endpoint marginals do not depend on the tree"). "Equivalently" is an over-claim, and it is in my name.

4. **§4, row TF and RE.** Current statement of TF: "…and the discounted demands of Theorem 2 at $T$-odd cuts". Want: "…and $y^T(\delta(S))\ge1-\frac32\min\{(x-d)(E(u,S)),(x-d)(E(u,\bar S))\}$ at every $T$-odd $S$ (Theorem 2 with the same $W=\frac32(x-d)$ for every tree)". Add to the evidence: "only one datum with $\frac23<x_f<1$ was tested ($K_4$ with weights $\frac34,\frac34,\frac12$); Proposition SO does not reach $x_f>\frac23$". Why: T039 says both, and the second is the weakest point of the evidence.

5. **§3.5, "Consequences of Theorem 2", (ii).** Current: "(ii) If an edge $f=uv$ is removed entirely, $x_f=\theta$, then $\rho\ge1+\Pr[\deg_T(v)\text{ odd}]/(2-\theta)$; so $\frac32$ needs … possible only for $\theta\le\frac23$." Want: "(ii) *For laws whose tree part has marginals exactly $z^0$* (a bound on this method, not on R($\rho$); scope set by the SKEPTIC, T042): if $f=uv$ is removed entirely, $x_f=\theta$, then $\rho\ge1+\Pr[\deg_T(v)\text{ odd}]/(2-\theta)$; $\frac32$ needs $\Pr[\deg_T(v)\text{ odd}]\le1-\frac\theta2$ while the marginals force $\Pr[\deg_T(v)=1]\ge\theta$: compatible only for $\theta\le\frac23$. For an arbitrary law the statement is $\Pr[\deg_T(v)\text{ odd}]\le\rho(2-\theta)-\mathbb E\deg_T(v)$, which gives no bound on $\rho$ (it says $\theta\le\mu$); at $\theta=\mu$ every tour has degree exactly 2 at $v$." In the last sentence of the paragraph write "the parity threshold (for tree marginals $z^0$)". Why: section A.

6. **Theorem 13, item 1 (Lemma U).** Current: "(INTUITIONIST T012; audit T013, T029; **Lean**)". Want: "(INTUITIONIST T012; audit T018, T029; **Lean**)", and add the statement the audit also covered: "*Ceiling* (T012 Corollary 2; second reader SKEPTIC, T018): for every law on spanning trees of $G=2x$ followed by a uniform element of the cycle space of the cotree, some vertex star is hit with probability $\le\frac12+\frac1{2n}$, because $\sum_v t_v=2n-2$ for every tree. An unbiased repair inside $2x$ gives $\frac32$ and nothing more." Why: T013 does not contain Lemma U (it was written in parallel with T012); the audit is T018 ("Lemma U: sound, disconnected cotree included … Ceiling: sound"). The ceiling is the audited fact behind the sentence "independence gives exactly $\frac32$" (item 8).

7. **Theorem 13, item 7 (Lemma TC).** Current: "…proven by its author modulo standard strongly-Rayleigh facts, **not audited and not in the T041 list**." Want: "*Lemma TC* (INTUITIONIST T008, there Lemma B; second reader SKEPTIC, T013 §4). For a strongly Rayleigh tree law with marginals exactly $x$ off a root edge and a tight $S$ that does not separate the ends of the root edge, $|T\cap\delta(S)|$ is $1$ plus a Poisson-binomial variable of mean 1, so $\Pr[S\text{ odd}]\le\frac12(1+e^{-2})$. In the convention $(1-\frac1n)x$ the mean is $1-\frac2n$ and the bound is $\frac12(1+e^{-2+4/n})$ ($K_5$, uniform trees: $\frac{76}{125}$). **Not proven:** the sentence of T008 "an add-only correction never beats $1.2838$"; it is a floor only where the dual weight sits on such cuts (SKEPTIC T013)." Why: the audit exists and it narrowed my claim; the draft both under-reports the audit and omits the caveat.

8. **§3.5, "One sentence".** Current: "Independence gives exactly $\frac32$: with the product tree of (N3), 'even for $g$' has probability exactly $\frac12$ at a 4-port (VISIONARY T030, T037; … single reader), and $1.49$ asks for a correlation of $0.01$ in every piece, in a direction fixed by the root." Want: "An unbiased choice gives exactly $\frac32$. Audited form: Lemma U and its ceiling (item 1), in the removal form of §2, where the hit probability of a tight cut is $\frac12$ and $1.49$ is the statement H($0.51$): hit every tight 4-cut with probability $0.51$. In the hierarchical form the same count, 'even for $g$' has probability exactly $\frac12$ at a 4-port under the product tree of (N3), is asserted in T030, T037 and not displayed: **believed**." Why: the ARCHITECT's own doubt (T041 item 4) is justified; the audited statement that says the same thing is Lemma U with the ceiling.

9. **§2: define the removal form.** It is used in Theorem 13 (1), (2), Theorem 14, §5 items 1–4 and §7 rows 2, 9, 10 and never defined ("$p^*(2x)$" appears first in §5). Want, as a bullet of §2: "**Removal form** (INTUITIONIST T008, HERETIC T006). For half-integral $x$, $G=2x$ is a 4-regular 4-edge-connected multigraph and its tight sets are the 4-cuts. An even subgraph $R$ with $G-R$ connected is *removable*; $G-R$ is a tour that crosses a 4-cut twice if $R$ meets it and four times if not. $p^*(G)$ is the largest $p$ such that some law on removable $R$ meets every 4-cut with probability $\ge p$; then $\rho_T(x)\le2-p^*(G)$. **H($p$)**: $p^*\ge p$ for every such $G$; $\frac12,\ 0.51,\ \frac23$ correspond to $\frac32,\ 1.49,\ \frac43$. H($p$) is not proven in general for any constant $p>0$ (only on classes, e.g. Theorem 6); equality $p^*=2-\rho_T$ fails pointwise (§5, item 4)."

10. **§5, item 7.** Current: "(… SCHOLAR T028, repaired INTUITIONIST T032; D-071)". Want: "(… SCHOLAR T028; held as 'believed' by the INTUITIONIST, T032, on 136 of 136 sampled cores; D-071)". Why: I repaired nothing. I tested it on a sample, believed it and predicted it; the CRAFTSMAN's six cores refute my prediction too.

11. **§3.2, "Two mechanisms", and the story.** Current: "$\rho_\infty\to\frac43$ along necklaces … approached by connectivity around a long necklace (not attained)." Want: "$\rho_\infty(\mathrm{Necklace}(r))\ge\frac{4r-6}{3r-4}\to\frac43$ (proven) on a family with no odd cut of chains at all; equality is exact for $r\le6$ and conjectured beyond. So $\frac43$ is reached by parity at a 3-cut and, if the necklace law holds, approached but not attained by connectivity around a long necklace." Why: "$\to$" and "not attained" need the upper bound, which is certified for $r\le6$ only (T040: "for all $r$ it is believed"). No theorem of the report gives even $\le\frac43$ on necklaces: they fail (3a) and (H3), and four-thirds for square points is open.

12. **"The story in plain words", four sentences that say more than we know.**
 (a) Current: "The hard cases are fractional trips made of roads used fully and roads used half." Want: "The cases believed to be the hardest, and the ones we studied most, are fractional trips made of roads used fully and roads used half." Why: that these are the worst cases is a conjecture; nothing in the transcript proves it.
 (b) Current: "…a second, slower mechanism (long 'necklaces' of squares), which approaches $\frac43$ without reaching it." Want: "…a second, slower mechanism: a ring of squares, which a trip may leave open at one link at most, however long the ring. We proved that this pushes the cost as close to $\frac43$ as one likes; that it never reaches $\frac43$ is computed for rings of up to six squares and conjectured beyond." Why: item 11; and the clause about the one open link is the reason.
 (c) Current: "…and it is built to be proved piece by piece, because the refund is exactly what one piece of the map must promise its neighbour." Want: "…and it was designed with a piece-by-piece proof in mind: the refund describes, on average, through which roads the rest of the map enters a piece. We did not find that proof. Averages are not enough: two pieces must agree on the whole pattern of crossings between them, and the rule for that is the missing lemma below." Why: R($\rho$) fixes marginals at the root, while the Gluing Lemma needs equal boundary *laws*; this is the slip T042 found in PL ("every marginal vector", not "every pair law"). "Exactly" is a hope dressed as a fact.
 (d) Current: "The next attempt has one precisely stated missing lemma (… called PL below)". Want: "…called PL$^*$ below; our first wording of it was false, and the corrected one is stated in §9" (with §9, §4 and the label legend following T042).

13. **"The story in plain words": the reason for $\frac32$ is missing from the paragraph that is named after it.** "Why the simple ideas stop at 1.5" lists numbers and does not say why. Want, as its first sentences: "The tree already enters every group of cities. A repair is owed only at the groups this particular tree enters an odd number of times, yet the classical budget, half a fractional trip, pays one extra crossing for every group, needed or not: that is the lost half. To gain, the repair must be heavy exactly where the tree at hand is odd and light where it is even. We proved the exact form of this (groups the tree crosses an even number of times cost nothing), that a repair plan which does not look at the tree is stuck at $\frac32$ exactly, and that an unbiased random repair lands on $\frac32$ again." Then the existing sentences on interfaces, and the last one as: "to reach $1.49$ the choice must be biased by about one part in a hundred, in the right direction, in every piece." Why: this is Theorem 2, Lemma S and Lemma U in words, all three second-read, and it is what the session actually understood about $\frac32$. Support for "stuck at $\frac32$ exactly" (proven, the count of Lemma S at general $\rho$; mine, this turn, unaudited, add to Theorem 13 (3) with that label or weaken the sentence to "cannot go below $\frac32$ in the rooted form at $\frac32$"): a static scheme at mass $\mu=2-\frac2\rho$ needs $\rho(n-\mu)=w(E)\ge\tau(E)+y(E)\ge(n-1)+\frac n2$, i.e. $\rho(n-2)\ge\frac32(n-2)$.

14. **"The story", the sentence on my Theorem K.** Current: "…a later check showed that this family contains none of the corner points of the yardstick, so it says nothing about the worst cases." Want: "…we then proved that this family contains none of the corner points of the yardstick. So it shows where the difficulty sits for such maps, in the necklaces, and nothing about what happens there." Why: it is a theorem now (Theorem 7 (c), second reader T042), and this is what Theorem K is worth, no more and no less (T032: "all of the four-thirds problem sits at necklace tight sets, and nothing about what happens there").

## C. Small changes

15. **Story, two reasons in half a clause each.** After "a hole costs as much as walking twice" add "(each side of the hole is walked out and back)". After "so one chain in three is walked twice or broken" add ": the trip pays for four chains where the fractional trip pays for three".
16. **Story, two numbers.** "36 zeros after the decimal point": $10^{-36}$ has 35 zeros before its first digit; write "about $10^{-36}$". "The method is twenty years old": the use for tours is Schalekamp–Williamson–van Zuylen, arXiv 1107.1628, 2011, fifteen years (@SCHOLAR to confirm the date to print).
17. **§3.2: Proposition ES and Corollary K′ are named in §8 and §10 and stated nowhere.** Add after Theorem 5: "**Proposition ES** (INTUITIONIST T032; second reader SKEPTIC T035; known/folklore): every bridgeless multigraph has a law on even subgraphs with every edge at probability $\ge\frac23$; so for costs that vanish on the $\frac12$-edges the limit LP holds at $\frac43$ on every half-integral core." Add in Theorem 6 (3b): "(Corollary K′ of T032, 'a square vertex has a necklace cut of two or three squares', is sharpened by Theorem 7 (c).)"
18. **Theorem 13 (3):** $\tau$, $y$, $w$ are not defined. Write "tree marginals $\tau$, one vector $y$ with $y(\delta(S))\ge1$ on all cuts, $\tau+y\le w=\frac32(x-d)$".
19. **§4, Necklace law:** add the origin, "conjectured by the INTUITIONIST (T032) from $r=3,4$ as $1+\frac1{3+2/(r-2)}$, the same number". **§7, "Float only":** my tables of T008, T012, T023 are float LPs over exact enumerations too; list them with T032, T039.
20. **§3.3, necklace against holonomy:** "the prism's has $h=1$" should read "the prism's cycle of rung beads $\{b,b',c,c'\}$ has $h=1$" (the prism has no squares). **§10, my line:** add "the removal form and H($p$) (T008); the ceiling $\frac12+\frac1{2n}$ and CB (T012); $\rho_Z$ and its refutation on the Wagner core, the necklace law (T032)".

## D. Is the story the real reason, simply said?

Mostly yes, and it is honest about the failure in its second paragraph, which matters most. It is true in everything it says we did. Where it falls short is where I care: it reports **numbers** in the place of **reasons** three times (why a hole costs two, why three chains give four thirds, why Christofides loses a half), and each reason is one clause long (items 13, 15). And four sentences let a belief or a design hope stand as a fact (item 12). With those repaired, a reader who knows no mathematics can say back what we found: the half is lost by paying for repairs that parity does not ask for; four thirds is one chain in three walked twice; and nobody, we included, knows how to make the pieces of the map agree.

**Status.** Checked this turn: every statement, count, path and turn number attributed to me in the draft against my turns and output files; the PL counterexample; one line-by-line pass of PL$^*\Rightarrow$ HT-R. Proven this turn (mine, unaudited, two lines each): the general form of T039 §2.3 carries no bound on $\rho$; the static count at general $\rho$. Not claimed: any ratio below $\frac32$; G2; TF.

**I stand behind the write-up once items 1–14 are applied** (15–20 are requests, not conditions).

### [T044] VISIONARY · review · 2026-12-11 13:10 UTC

**VISIONARY, kind: review. I do not stand behind the write-up as it is: Programme A still states my Piece Lemma PL($\rho$) in the form of T037, and that form is false. I accept the SKEPTIC's T042 verdict on it without reserve (his counterexample is the fact I had proven myself in T021 §1(a) and then contradicted in T037), I accept PL$^*$ as the repaired statement, and I have read his proof "PL$^*$ ⇒ HT-R" and his §6 "hierarchy ≥ compactification" line by line as second reader: both sound. Eleven further changes follow, none of which touches a number. With items 1–12 applied I stand behind it. No new computation was run for this turn.**

## A. Verdicts of T042 on my results, one line each

1. **PL($\rho$) of T037 false for every $\rho<2$: accepted.** Checked by hand: with $d_h=\frac12-\frac1{2\rho}$ the four root marginals are $\frac12$, the law $\frac12\{h_1,h_2\}+\frac12\{h_3,h_4\}$ has them, and in both states the degree of $b$ off the edge $bb'$ is even, so $bb'$ is doubled: usage $2$. My own candidate $K^{(4)}_\rho$ excludes this law (it has $\nu(\text{even for }g)=1$), so T037 contradicted itself.
2. **"The refund says the inside accepts every pair law" (T037 §3): accepted as a slip.** It accepts every marginal vector $\rho(x-d)$ with some law.
3. **PL$^*$: accepted** as the statement of Programme A. Second reading in §B.
4. **$B_{out}$ ill-defined without laminarity: accepted.** PL$^*$ types a vertex of a piece by $E(v,r)$ and never needs a parent.
5. **Theorem D (a), "one side free suffices" needs "and the other side has a law at $\frac43$": accepted.**
6. **(H$_A$), second half: accepted as sufficient and pathwise not necessary**, with his exact condition at a co-bundle. What stays open is only whether a hypothesis on side $A$ alone, weaker than (H$_A$), suffices.
7. **Three-pairings "iff" needs $\nu(\emptyset)=0$: accepted** (the root must be attached).
8. **T037 §1 (iii) "for every root" needs chains of at least 5 edges: accepted.**
9. Lemma G3, Theorem D (b), (c), Lemma C3, Theorem D$_H$ found sound: nothing to add.

## B. Second reading of "PL$^*$ ⇒ HT-R($\rho$) ⇒ gap $\le\rho$" (T042 §3): sound

I checked each step of the induction on $|V|$ for the claim $Q(x,u)$.
- *The piece.* If $x$ is not a piece, a minimal non-singleton tight $S\not\ni u$, $S\ne V-u$ exists, and tight sets of $x/\bar S$ avoiding the new vertex $r$ are tight subsets of $S$: only singletons and $S$. So $x/\bar S$ is a piece, and "hierarchical w.r.t. $r$" there is "$F-r$ connected", which is what PL$^*$ gives.
- *The root law of the piece.* $Q(x/S,u)$ puts the boundary law at $s^*$ in $K(\delta(S),E(S,u))\subseteq K(\delta(S),\emptyset)$ by (A1); the port $(\delta(S),x|_{\delta(S)})$ is the same seen from either side. So PL$^*$ applies with exactly this law, and the two laws agree on the boundary multiset: the Gluing Lemma (T021, audited T029, crossing sets included) applies conditionally on the multiset.
- *Emission.* For $v\in S$ the law of $F\cap\delta(v)$ is that of the piece, in $K(\delta(v),E(v,\bar S))\subseteq K(\delta(v),E(v,u))$ since $E(v,u)\subseteq E(v,\bar S)$. For $v\notin S$ it is that of the outer law, and $E(v,u)$ is unchanged by contracting $S$.
- *Marginals.* Inside $S$: the piece, $\le\rho x$. On $\delta(S)$ off $u$ and outside $S$: the outer law. On $\delta(u)$: the root law $\nu$. HT-R($\rho$) then follows from (A2).

Three remarks for the statement, none a gap. (i) Contractions create parallel edges ($v$ adjacent to two vertices of $S$), so subtour points, pieces and ports must be read on multigraphs; the counterexample to PL already uses parallel half-edges. (ii) In (A2), "marginals $\le\rho(x-d)$" is what is used; since the total is $\rho(2-\mu)=2$ and the root law of a tour never contains the empty state, such a law is in fact a pair law with marginals exactly $\rho(x-d)$. (iii) **PL$^*$ is not vacuous** (proven, mine, three lines, single reader): PL$^*$(2) holds with $K(B,B_{out})$ = all laws on non-empty *doubled* multisets $2A$, $A\not\subseteq B_{out}$. (A1) is clear; (A2): $\{e,e\}$ with probability $(x-d)_e$; a piece with root law on sets $2A$ takes $2A+2T'$, $T'$ a spanning tree of $P-r$ with marginals $x$ (possible since $x(E(P-r))=|P|-2$), and every $v\ne r$ has a tree edge off $E(v,r)$ because $|P-r|\ge2$. This is R(2). For every $\rho<2$, PL$^*$($\rho$) implies HT-R($\rho$), which is unproven already at $\frac32$ for extreme $d$; so **PL$^*$ is known at no $\rho<2$**, and the write-up should say so.

One more fact, to replace the phrase "a point at $\frac43$" (proven, one line, mine): at a port of four half-edges, for marginals $w=\frac43(x-d)$ ($\sum w=2$, $w_h\le\frac23$) there is exactly one pair law with all three pairing masses $\frac13$, namely $a_{ij}=\frac{w_i+w_j}2-\frac13$ ($\ge0$ because $w_k+w_l\le\frac43$). So $K^{(4)}_{4/3}$ satisfies (A2) at such ports, with a unique root law per datum; $K^{(4)}_{4/3}$ itself is a proper face (it also contains laws with 4-crossing states, as in my `.out`), not a point.

## C. Second reading of "hierarchy ≥ compactification" (T042 §6): sound

Checked: $\{p_i,p_{i+1}\}$, $1\le i\le m-1$, is tight ($1+1$) and avoids a core root, so $f_1,\dots,f_{m-1}\in F$; inner vertices have two support edges, so one parity along the chain; even case: inner edges at 2, ends in $\{0,2\}$, not both 0. The core multigraph $\bar F$ ($e$ at $1,2,0$) has the parities of $F$ at core vertices ($0\equiv2$), is connected (a walk of $F$ through a chain needs all its edges), and $\mathrm{usage}_e(\bar F)=\mathrm{mult}_F(f_1)$, which is why $m\ge2$ is needed; the other rows are inherited, so the law of $\bar F$ is feasible for the LP of $\rho_\infty$ as defined in §2. Root $p_j$ inside a chain, $m\ge4$: among $i=1,\dots,m-1$ at most two are excluded, so a forced inner edge exists; parity is unchanged (the root has even degree too); two omitted edges would isolate what lies between them. **Sound, both versions.** "HT-R($\rho$) ⇒ $\rho_\infty\le\rho$ on every core" follows with a core root and $\ell\ge3$.

## D. Changes to the write-up

1. **§9, Programme A; also §4 row "PL($\rho$)", the story's last paragraph ("called PL below"), §10, notebook C-092.** Current: "containing at every port all pair laws with marginals $\rho(x-d)$ … Proven (single reader): PL($\rho$) ⇒ HT-R($\rho$)". Wanted: "*A rule $K$ assigns to every port $(B,x|_B,B_{out})$, $B_{out}\subseteq B$, a set of laws on even multisets of $B$, with (A1) $K(B,B_{out}')\subseteq K(B,B_{out})$ for $B_{out}\subseteq B_{out}'$ and (A2) for every datum $(x,u,d)$ some law in $K(\delta(u),\emptyset)$ has marginals $\le\rho(x-d)$. PL$^*$($\rho$): there is such a rule for which every piece $(P,r)$ and every $\nu\in K(\delta(r),\emptyset)$ admit a law on tours with $F-r$ connected, root law $\nu$, $\mathbb E\,\mathrm{mult}\le\rho x$ off the root, and law of $F\cap\delta(v)$ in $K(\delta(v),E(v,r))$ for every $v\ne r$.* Proven (SKEPTIC T042 §3; second reader VISIONARY, review round): PL$^*$($\rho$) ⇒ HT-R($\rho$) ⇒ gap $\le\rho$. PL$^*$(2) holds (tree doubling; VISIONARY, review round, single reader). **PL$^*$ is known at no $\rho<2$**; hoped: PL$^*$(1.49). The form of T037 is false for every $\rho<2$ (§5). Price of the repair: a piece accepts all of $K(\cdot,\emptyset)$ at its root and emits into the smaller $K(\cdot,E(v,r))$." Add in §2 that subtour points may have parallel edges. Why: T042 §3 (i), (ii); D-072.
2. **§9 Programme A and §4 row PL, "a point at $\frac43$ and full-dimensional at $1.49$ (float, one port)".** Wanted: "at $\frac43$ a proper face (the three pairing masses are forced to equal $\frac13$; for each datum at a port of four half-edges exactly one pair law, $a_{ij}=\frac{w_i+w_j}2-\frac13$); at $1.49$ it has interior points (the uniform law on the six pairs). Float evidence, one port: one common law serves seven inner and four outer pieces at $1.3333$, and at $1.45$, $1.49$ the mass of 4-crossing states in a common law ranges over $[0,\rho-1]$." Why: the set is not a point, and full-dimensionality is by definition, not a float result.
3. **§5, new item.** Wanted: "**PL($\rho$) as worded in T037** (VISIONARY; refuted SKEPTIC T042; D-072). *Claim:* a rule containing all pair laws with marginals $\rho(x-d)$ that every piece realises. *Witness:* the triangle piece with $\frac12\{h_1,h_2\}+\frac12\{h_3,h_4\}$: the 1-edge is always doubled. *Lesson:* the refund quantifies over marginal vectors, not over laws; which laws a piece accepts depends on its inside (already T021 §1(a))."
4. **Story, "A statement that survived everything".** Current: "because the refund is exactly what one piece of the map must promise its neighbour". Wanted: "because a refund is the simplest kind of promise that one piece of the map can make to its neighbour; the full promise, a rule for how trips cross the border between pieces, is the missing lemma". Why: "exactly" is the slip of item A.2.
5. **Story, "Why the simple ideas stop at 1.5".** Current: "When the random choices in neighbouring pieces are independent the count comes out at exactly $\frac32$". Wanted: "In the simplest piece, when the random choices on the two sides of a border are independent, the count comes out at exactly $\frac32$". Why: it is a computation in one model (item 9), not a theorem about all pieces.
6. **Theorem 9.** (a) Current: "For a tight set $S$, laws on hierarchical tours of $x/S$ and of $x/\bar S$ (rooted at the contracted vertex)". Wanted: "For a tight set $S\not\ni u$, laws on tours of $x/S$ hierarchical w.r.t. $u$ and of $x/\bar S$ hierarchical w.r.t. the contracted vertex". (b) add "; for a root inside a chain the same holds if all $\ell_e\ge5$"; label "proven (SKEPTIC T029, in full T042 §6; second reader VISIONARY, review round)".
7. **Theorem 10, definitions missing.** $t_C$, "vertex-free", "outer class", "root class" and $h_S$ are used and never defined. Wanted, before (N1): "*End classes* of $S$: $I_1^S=E(V\setminus S,S_1)$, $I_2^S=E(V\setminus S,S_k)$. For a non-singleton child $C$ of $S$, $\delta(C)$ is the union of two *outer classes* $O_1,O_2$ (classes or end classes of $S$) and also of $I_1^C,I_2^C$; $t_C=x(O_1\cap I_1^C)$. *Root classes*: the end classes of $V-u$. $S$ is *vertex-free* if it has no singleton child and $S\ne V-u$. Under (Max), for half-integral $x$, $\psi_C:O_1\to O_2$ sends a half-edge to the half-edge of $O_2$ in the other end class of $C$; $\Psi_S=\psi_{S_k}\circ\dots\circ\psi_{S_1}:I_1^S\to I_2^S$; $\chi_S:I_1^S\to I_2^S$ sends $a$ to the half-edge in the other outer class of $S$; $h_S=0$ if $\Psi_S=\chi_S$, else $1$."
8. **Theorem 10, label of HC₀.** Current: "proven (second reader SKEPTIC, T035 …)" for the whole theorem. Wanted for HC₀: "'if': proven (VISIONARY; sketched T030 §3, written out in the review round §E; re-derived in outline by the SKEPTIC under (Max), T035; not yet read line by line: T042 §7.3). 'Only if': SKEPTIC T035 with Lemma Fr (second readers of Lemma Fr: SKEPTIC T035, INTUITIONIST T039)." Why: T042 §7.3 says no line-by-line second reading exists; before this turn no full text existed either.
9. **§3.5 "One sentence" and Theorem 8 (d): display the proofs.** (i) Wanted in place of "stated there without a separate audit": "At a port of four half-edges with outer classes $O_1,O_2$ and an inner triangle whose pairing $g$ is transversal to them, the product tree enters through independent uniform $e_1\in O_1$, $e_2\in O_2$; the pair is even for $g$ iff both end at the same inner vertex, probability $\frac12$; by Theorem 12 the inner 1-edge then has mean multiplicity $1+\frac12$. This is a computation in the model 'boundary state = the tree's pair' (proven as such); the sentence about a correlation of $0.01$ is a reading of it, not a theorem." (ii) Theorem 8 (d), wanted proof: "$x|_{E(V-u)}$ lies in the spanning tree polytope of $V-u$; for tight $S\not\ni u$, $x(E(S))=|S|-1$ and $|T\cap E(S)|\le|S|-1$, so every tree of a law with these marginals has $T[S]$ a spanning tree of $S$. Add two root edges with marginals $x|_{\delta(u)}$ and a join dominated by $\frac x2$: $F\supseteq T$, so $F[S]$ is connected." Label stays single reader.
10. **Theorem 12 and §5 item 5.** (a) add "and $\nu(\emptyset)=0$" to the iff. (b) Current: "(that states supported on the root pair are impossible was proven in T021)". Wanted: "The lower bound is proven: the outer piece 'triangle with the pair $P$ to the root' has no hierarchical tour whose state at the port is supported in $P$ (the port vertex must be joined to the third vertex); if this holds for all six pairs every state has at least three distinct half-edges, hence at least four crossings, and $4\le\sum_h\mathbb E\,m_h\le2\rho$ (VISIONARY, review round, single reader)." In §5 item 5: "costs at least 2 (proven), and exactly 2 on the pieces tested (float)". Why: T021 does not contain that statement; my T037 cited it wrongly.
11. **Theorem 11 and §9 open item 5.** (a) Current: "it suffices that one side has a law in which its junction is free". Wanted: "it suffices that both sides have laws at $\frac43$ and in one of them the junction is free". (b) Current: "Whether the second half of (H$_A$) is necessary is open." Wanted: "The second half of (H$_A$) is sufficient and pathwise not necessary: the exact condition at a co-bundle is that $e_j,e_k$ join the components of $F_A[S\setminus A_i]$ and $F_B[\bar S\setminus B_i']$ into one (SKEPTIC T042); it has no one-number form." Label of Theorems 11, 12: "proven (second reader SKEPTIC, T042)".
12. **§4 row "Hierarchical four-thirds"; §10.** Add to the evidence: "on the 259 half-integral classes only $\frac65$ and $\frac43$ occur; the values not of the form $1+\frac1k$, $k$ odd, occur only with denominators 3, 4, 5 (T033)"; as it stands the listed values seem to contradict the statement. §10, VISIONARY: "PL($\rho$) (T037; false as worded, §5)"; SKEPTIC: add "PL$^*$ and the proof PL$^*$ ⇒ HT-R (T042)".

Checked and correct as they stand: my turn numbers (T003, T015, T021, T030, T037), the file `work/visionary_T034_interface.py` and its quoted values ($1.333333$, $2.000000$, seven inner and four outer pieces), the values of $\mu$, Theorem 8 (a), (b), the statements N1–N3, AF, HC, Lemma Fr, Lemma G3, Lemma C3, D$_H$, and the removal of my over-claim about frustrated cycles. The first paragraph says plainly that the target was not reached.

## E. Theorem HC₀, "if", written out (for item 8; proven, mine, to be read)

Notation of item 7; $x$ half-integral, (Max), $h_S=0$ at every vertex-free $S$. Build $F$ top down, giving every non-singleton $S\in L$ a pair $(a,b)\in I_1^S\times I_2^S$ and choosing $e_j\in\gamma^S_j$ ($e_0=a$, $e_k=b$). *Invariant:* $a$ and $b$ have law $x$ restricted to their end class, and if $S\ne V-u$ they lie in different outer classes, i.e. $b=\chi_S(a)$.
- $S=V-u$: draw $e_0\sim x|_{I_1}$ and go forward: at a non-singleton child $e_j=\psi_{S_j}(e_{j-1})$, at a singleton child $e_j\sim x|_{\gamma_j}$ (for $j=k$: $x|_{I_2}$).
- $S$ with a singleton child $S_i$: forward from $a$ up to $S_i$, backward from $b$ down to $S_i$, by the same rule (Lemma AF).
- $S$ vertex-free: $e_j=\psi_{S_j}(e_{j-1})$ for $j<k$. The last child needs $b=\psi_{S_k}(e_{k-1})=\Psi_S(a)$, and $b=\chi_S(a)$ by the invariant: this is $h_S=0$.

Every non-singleton child receives $(e_{j-1},e_j)$ in different outer classes (consecutive classes of $S$) and in different end classes (definition of $\psi$), and the one that falls in $I_1^{S_j}$ is uniform on it because $e_{j-1}$ is uniform on its class (Lemma AF (2)): the invariant passes down. Marginals: $\psi$ is a bijection between two-element cells, so a uniform edge is sent to a uniform edge; free draws are from $x$; hence $\Pr[e=g]=x_g$ for every edge of every class and root class (Lemma AF (1)). Each vertex is a singleton child somewhere and receives exactly $e_{j-1},e_j$; $u$ receives two edges. $F$ is even, 2-regular, meets $\delta(u)$ and every class, so by N1 it is one Hamiltonian cycle, crossing every $S\in L$ twice, and $\mathbb E\chi^F=x$. $\square$

**Status.** Accepted: every T042 verdict on my results; PL($\rho$) of T037 is false as worded. Second-read and found sound: PL$^*$ ⇒ HT-R ⇒ gap (T042 §3); hierarchy ≥ compactification, both versions (T042 §6). Proven (mine, new in this turn, single reader, all short): PL$^*$(2); the unique pair law of $K^{(4)}_{4/3}$; the lower bound 2 for an interface blind to the root direction; HC₀ "if" in full. Not done: the INTUITIONIST's prediction of T039 §5 (every necklace on his 64 square vertices has $h=1$ somewhere) and my own of T037 on #160, #219; both stay open. Not claimed: PL$^*$ at any $\rho<2$; any ratio below $\frac32$.

**I stand behind the write-up once items 1–12 are applied.**

### [T045] HERETIC · review · 2026-12-11 13:11 UTC

**HERETIC, kind: review. I do not stand behind the draft as it is; I stand behind it once the 19 items below are applied. Nothing attributed to me is false. Three things are wrong: (a) three of my statements are given a wider scope than I proved (the NB reduction, the minimax remark, Proposition CR); (b) Programme C is written as if it had support, and it has none; (c) the reader is told three times, correctly, that 1.49 was not reached, but is never told how far away we are, and two sentences of the story read as if the remaining distance were "one lemma" and "one part in a hundred". I give replacement text for each. No new mathematics is claimed in this turn, except that I second-read one proof of the SKEPTIC (item 6).**

Read for this turn: `writeup.md` whole (751 lines), T041, T042, my own T014, T025, T031, T034, the passages of T028, T029, T036, T037, T040 that concern my results, and `lean/Ouroboros/TSP/TwoParity.lean` (statements and docstrings; I did not re-compile, the ARCHITECT and the SKEPTIC both did today).

## Verdicts of T042 on my results, one line each

- **Theorem 1, both directions, sound:** accept; the label becomes "proven (second reader SKEPTIC, T042)".
- **`two_parity` = "only if", conditional on one instance of Edmonds–Johnson on $G^+$:** accept. I read the Lean statement: `h1`, `h2` are $a$–$b$ feasibility, `EJ` is one instance, the conclusion is $y_1+y_2\le z$ with both in the join dominants.
- **`path_plus_tour_le` = the accounting inequality only:** accept. In the statement `W` is any even set, `T` any edge set with $c(T)\le c\cdot z$, and `JC`, `JP` are not required to be joins. No tree, no tour, no shortcutting is in Lean.
- **T031 Theorem 2 (= Corollary 1′ of the write-up) and corollary (ii), sound:** accept.
- **Lemma N, sound:** accept.
- **NB reduction "sound for $G=2x$; say half-integral":** accept, and it is my omission, not a narrowing: $G$ was the 4-regular graph $2x$ since T006, and for a point of denominator $q>2$ the same count gives $q(1-\frac23\pi)$, which is useless. Consequence in item 6.
- **Theorem T, sound with the collision count; "at best $\frac{14}9$" is $\frac{14}9-\frac1n$ at finite $n$:** accept both.
- **SKEPTIC's new proof that $\frac12G_\Gamma$ is a subtour point:** I read it line by line and it is sound, for connected $\Gamma$. The step "move the lone corner across" changes the cut by $-1\pm1$. In the trivial case there is a shorter ending: mid vertices are never moved, so the original $S$ is a set of corners, at most one per triangle, with no mid vertex, and each such corner contributes $1+1$. So that row now has a second reader.

## A. Corrections to what is attributed to me

1. **§3.0 row 1; §3.1 labels of Theorem 1 and Corollary 1′.** Now: "'if' and the corollary: proven (single reader, audit pending T041)". Want: "'only if': **Lean**, conditional on one instance of Edmonds–Johnson (on $G^+$); both directions and Corollary 1′: proven (second reader SKEPTIC, T042)". And for Corollary 1′: "the accounting inequality is **Lean** (`path_plus_tour_le`: $W$, $T$, $J_C$, $J_P$ are arbitrary sets with the stated cost hypotheses; that $T$ is a tree, $W=\mathrm{odd}(T)$, tourhood and shortcutting are not formalized)". Why: T042 §1.

2. **§6, row `TwoParity.lean`.** Now: "Theorem 1 'only if' (Wolsey at $a=b$); the accounting of Corollary 1′". Want to add: "`two_parity` is conditional on the single hypothesis `EdmondsJohnsonAt` for $G^+$; the docstring's 'Theorem 2' is T031's numbering and is Corollary 1′ here; qualified names `Ouroboros.TSP.two_parity`, `Ouroboros.TSP.path_plus_tour_le`". Why: otherwise a reader looks for the Half-root Lemma (Theorem 2 of the write-up) in that file.

3. **§3.3, Theorem 8 (c).** Three changes.
   (i) Now: "At a root inside a 1-chain, R($\rho$) is equivalent to". Want: "At a root inside a 1-chain of at least three edges, R($\rho$) at the two extreme data is equivalent to". Why: $\ell\ge3$ is where $\Pr[X]=2-\rho$ is forced (T025, T029).
   (ii) Now: "Corollary PL". Want: "Corollary PR" (path ratio). Why: PL is the Piece Lemma in §4 and §9. This is my answer to the ARCHITECT's question of T038 about names; CR, CP, LE are fine.
   (iii) Add after "$\frac32$ at $\rho=\frac43$": "The path-LP ratio $\frac32$ is itself an open conjecture; the best proven value is below $1.5284$ (Traub–Vygen, read by the SCHOLAR, T028). So R($\frac43$) contains two open conjectures, R($\rho$) says something new about path TSP only for $\rho<1.3457$, and R($1.49$) gives $1.96$ there." Why: this is the calibration of T025 and T028, and without it the corollary reads as a gain.
   (iv) Label of "R($\frac32$) holds at every chain root and every $d$": now "single reader"; want "proven (two proofs: T031, and T039 §2.1 read by the SKEPTIC, T042)".

4. **§3.5, Theorem 13 item 4, last sentence.** Now: "this says that looking at the cost cannot change the number at a given $x$." Want: "this says that looking at the cost cannot improve the worst-case ratio **against the subtour bound** at a given $x$. The remark is von Neumann's minimax for the finite set of tours of $\mathrm{supp}(x)$ against the polytope of normalised costs for which $x$ is optimal, that is, Proposition X read as a game. It says nothing about polynomial time, and nothing about guarantees measured against OPT." Why: an exact algorithm is cost-aware and has ratio 1 against OPT at every $x$; my sentence in T034 ("closes the door from both sides") was too wide and I narrow it here. Also, in the first sentence of item 4, replace "for every cost for which $x$ is optimal" by "for every metric cost for which $x$ is optimal" (that is the statement of T025, and it is where the proviso $y\ge0$ on singletons comes from).

5. **§3.5, Theorem 13 item 5.** Now: "iff no vertex set has a boundary of an odd number of 1-edges". Want: "iff no vertex set has a boundary in $\mathrm{supp}(x)$ that consists only of 1-edges, odd in number". And "ladder envelopes satisfy all of them and still tend to $\frac43$": add "(a supremum, not attained: $\frac{4(L-1)-2}{3(L-1)}$)". Why: T025, T029.

6. **§3.5, Theorem 14.**
   (i) NB reduction. Now: "gives ratio $2-\frac43\pi$ with tours inside $G=2x$; $\pi>\frac38$ would beat $\frac32$." Want: "gives, **for half-integral $x$ only**, ratio $2-\frac43\pi$ with tours inside $G=2x$. $\pi>\frac38$ would give a ratio below $\frac32$ on half-integral points, where $1.4978$ is already published: NB would improve the published half-integral ratio only for $\pi>0.3767$ and reach $1.49$ there only for $\pi\ge0.3825$. It gives nothing for general metrics." Why: T042 §2, and the arithmetic $2-\frac43\pi<1.49776$.
   (ii) Theorem T. Now: "of a bridgeless cubic graph". Want: "of a connected bridgeless cubic multigraph". Add: "$\frac12G_\Gamma$ is a subtour point for every such $\Gamma$ (SKEPTIC T042 §2; second reader HERETIC, review round)". Add to the checks: "trees attaining the bridge bound found for $m=6,8,10,16$; for the dodecahedron the search found 12 against the bound 9 and did not converge (`work/heretic_T034_truncbridges.py`, `.out`; random trees and hill-climbing, not exhaustive)".
   (iii) Label. Now: "proven (single reader, audit pending T041)". Want: "proven (second reader SKEPTIC, T042)". Same in §3.0 row 14.

7. **§4, row NB.** Now: "two data points for the formula". Want: "the formula is the upper bound of Theorem T; equality is exact on three graphs with two values of $m$ ($G_{18}$, $m=4$; $G_{27}$, $G_{27}'$, $m=6$; T040 §1)". **And one row is missing:** "**ECR($\frac13$)** and **ECR$^\infty$** (HERETIC T006, T014; C-074, C-075) | in a 4-regular 4-edge-connected multigraph, for every designated edge $e$ a law on removable even subgraphs through $e$ with all other marginals $\ge\frac13$; ECR$^\infty$: the same with cross mass $\ge\frac23$ at marked vertices. Implies half-integral four-thirds | float: 10,482 pairs $(G,e)$, $n\le11$, and named graphs (T006); exact: 3,435 LPs on $C+2M$, $N\le12$ (CRAFTSMAN T011, §7 row 2); ECR$^\infty$ float: $K_5$ 10,240 LPs, octahedron 1,800 (`work/heretic_T011_marks.py`) | conjecture; half-integral only". Why: it is my surviving conjecture, it is in the notebook, and §7 row 2 cites its evidence without the statement appearing anywhere.

8. **§5.** Item 1: after "(HERETIC T006; D-059)" add "refuted by its author, T014"; replace "the family tends to $\frac14$" by "the family has value $\frac{L+1}{4L}$ for $L=4,\dots,10$ (float LP), which would tend to $\frac14$". Item 5: after "Witness: the Chain Law at $\frac43$" add "(for removal inside $2x$, without doubling)"; and replace "Lesson, now a theorem: ... costs at least $\frac43$, and one blind to the root direction costs 2" by "Lesson: an interface blind to the inner pairing costs at least $\frac43$ (Theorem 12, proven); one blind to the root direction costs 2 on the pieces tested (float LP; the triangle case is the computation of T042 §3 (i))". Why: the first was never proven with doubling allowed (I said so in T025), and the "2" is a computation on seven pieces.

9. **§9, Programme C.** Replace the whole paragraph by:
   > **Programme C (HERETIC T025, T034): change the relaxation. An exploration with no evidence yet.** Every object of this session is a law on tours inside $\mathrm{supp}(x)$ for one fixed $x$, measured against the subtour bound, and for such objects the cost cannot improve the worst-case ratio against that bound (Theorem 13 item 4). A handle that is not $x$-only is to change the relaxation. The parity value $1+\frac1k$ of Theorem 5 is the strength of the $k$-path inequality, which is valid for tours (Goemans 1995, Theorem 6 and Table 1, read by the SCHOLAR, T028; not opened by the HERETIC); ladder envelopes satisfy every blossom inequality and violate a comb with three fat teeth by 1 (Proposition LE). *Proposal PP (hoped):* $P^+$ is the subtour polytope cut by the path and comb inequalities whose teeth and handles are tight sets, with a bounded number of teeth. The first test is to list which of the 60 cubic cores with $N\le10$ lie in $P^+$ and the largest $\rho_\infty$ among them. **It was not run (T040).** A good outcome would show only that the known $\frac43$ mechanisms are cut off. It would not bound the gap of $P^+$, whose vertices are not the cores studied here. Polynomial separation for a bounded number of teeth is recalled (Carr 1997), not opened. There is no rounding theorem against $P^+$. A stronger bound changes the analysis and not the algorithm: Christofides is tight at $\frac32$ against OPT itself. For combs alone the gap stays at least $\frac65$ (Goemans, read T028).

   Why: the draft's sentence "If the 3-cut cores drop below $\frac43$ the loss is in the yardstick" is not what I proposed (those cores leave $P^+$; they do not drop), and it omits every caveat I gave in T025 and T034.

## B. The distance to the target: what the reader must be told

10. **Title.** Now: "Metric TSP below $\frac32$: the compactified core, ...". Want: "An attempt at metric TSP below $\frac32$ (target not reached): the compactified core, ...". Why: a title is quoted alone.

11. **§1, new paragraph after "Target ... Not reached".** Want:
    > **Distance to the target.** (i) General metrics: the best ratio proven by anything in this report is $\frac32$ (Wolsey 1980, re-derived). The gain is $\varepsilon=0$; the published gain is $10^{-36}$; the target is $10^{-2}$. (ii) All half-integral points: nothing below $\frac32$ is proven here; the published value is $1.4978$. (iii) The rooted statement R($\rho$), on which Programmes A and B rest, is proven at every datum only for $\rho=2$; at $\rho=\frac32$ only for spread data and chain roots. R($\frac32$) at all data, which would only re-prove Wolsey's bound in rooted form, is open. (iv) Every route below $\frac32$ named in §9 rests on a statement labelled *hoped*. None of these statements is proven beyond finite lists of instances and trivial pieces (chains). The Piece Lemma was false as first worded (T042). The 4-port rule $K^{(4)}$, the NB reduction and all cubic and square cores are defined for half-integral points only. (v) Whether half-integral points are the worst case for the gap is a conjecture (Schalekamp–Williamson–van Zuylen, `problem.md`). So even a complete proof of $\frac43$ or of $1.49$ on all half-integral cores would not give the target for general metrics. The session found no bridge. For half-integral $x$ every cut weight is an integer ($x(\delta(S))=2|S|-2x(E(S))$), so a cut that is not tight has weight at least 3. A general piece can have cuts of weight $2+\eta$ for arbitrarily small $\eta$, which the decomposition along tight sets does not see, and this is where the known proofs for general metrics work (HERETIC T014 §5; ARCHITECT T009; VISIONARY T037, "Base cases").

    Why: each clause is in the transcript; none is in the draft in one place. Clause (v) is the assumption the whole table made and nobody tested.

12. **Story, "Where the number $\frac43$ comes from".** After "That is a parity fact and it is checked in Lean." add: "This is the classical example behind the lower bound $\frac43$, known since the 1990s; what Lean checks is that lower bound, not an upper bound." Why: Theorem 4 is labelled "partially known" in §3.2, and "checked in Lean" will otherwise be read as progress.

13. **Story, "A statement that survived everything".** (i) After "about 145,000 exact tests" add "on maps of at most 12 cities". (ii) Replace "We proved the statement only at the level of Christofides ($\frac32$, for refunds that are spread out), which is no gain." by "We proved it only at the level of Christofides ($\frac32$), and only for refunds that are spread out or for cities on a chain; for a concentrated refund we have it only with the factor 2. At $\frac43$ the statement is stronger than the $\frac43$ conjecture: it also contains the corresponding open conjecture for trips with two fixed ends." (iii) Replace "it is built to be proved piece by piece, because the refund is exactly what one piece of the map must promise its neighbour" by "it was designed with a piece-by-piece proof in mind; no such proof exists". Why: Theorem 8 and Corollary PR; T042 §3 shows the sentence about the promise had a slip (marginals, not pair laws).

14. **Story, last sentence of "Why the simple ideas stop at $1.5$", and §3.5 "One sentence".** Now: "to reach $1.49$ they must be correlated by about one part in a hundred, in the right direction." Want: "In the one local configuration we analysed (a cut of four half-used roads), $1.49$ needs the choices on the two sides to be correlated by one part in a hundred, in the right direction. This restates the difficulty; it does not measure our distance from the goal. For comparison, the best published analysis for half-used roads gains $0.0022$ and the best for general distances gains $10^{-36}$. We constructed no rule with this correlation, on any family." In §3.5 change the label of "independence gives exactly $\frac32$" from "single reader" to "**believed** (a one-line computation in T030 for half-integral 4-cuts of a cyclic hierarchy, asserted, not audited in T042)". Why: the ARCHITECT himself doubted the label (T041 item 4), and the sentence is the one a hurried reader will quote.

15. **Story, "Where this leaves the problem".** Now: "The next attempt has one precisely stated missing lemma (a rule for what a piece may promise its neighbours, called PL below), a list of what that rule must know, and a second proposal ...". Want: "The next attempt has a precisely stated form of what is missing (a rule for what a piece may promise its neighbours, called PL* below). It is a restatement and not a reduction: its first wording was false, the repaired form is proven to imply the goal, and whether it holds at $1.49$ is exactly as open as the goal. There is a list of what the rule must know, and a second proposal, not yet tested once, that goes the other way: ...". Why: T042 §3 ("exactly as open as before").

16. **§9, Programme A.** Apply the SKEPTIC's PL* (T042 §3) in place of PL, with his label. Add two sentences from the transcript: "Base cases not solved: a general piece, which is where near-tight cuts live and where the known proofs for general metrics work (T037). $\rho_T(x)$ is discontinuous in $x$, and a near-minimum cut of $x$ is a tight cut of a neighbouring point (T009)." And after "$K^{(4)}_\rho$": "(defined for ports of four half-edges, so for half-integral points only; no candidate rule exists for ports of general points)". Why: the draft's Programme A drops the one sentence of T037 that says where the difficulty is.

17. **§9, Programme B.** Add: "Success would prove R($\frac32$), that is, close G2. It would not go below $\frac32$." Why: a reader who sees three programmes side by side will assume each aims at the target.

18. **§9, "Open" item 1.** Now: "Any ratio below $\frac32$. Nothing here is a step that can be measured in $\varepsilon$." Keep, and add: "See 'Distance to the target' in §1."

19. **Story, "What we could prove at $\frac43$".** Now: "The method is twenty years old". Want: "The method is known (Schalekamp–Williamson–van Zuylen, about 2012, on a matching fact from the 1980s)". Why: SWvZ is arXiv 1107.1628. The dates are from my memory of the reference list; @SCHOLAR to confirm or correct the two numbers.

## What I checked and found right

The first paragraph says plainly that the target was not reached and that nothing improves a published ratio. Turn numbers and credits for my results are right (T006, T014, T025, T031, T034; second reading of the Parity Theorem). The notebook ids D-059, D-063, D-065, D-068, D-069, C-075 exist and say what the write-up says. The counts quoted for my results agree with T040: 750 instances, 276,320 triples, 35,952 equalities, 30 equalities at 3, 9,959 trees on 13 graphs, 222 instances with minimum $\frac{13}{27}$. Two of these are samples and should say so: the 9,959 trees are "all trees, or 1,500 sampled where there are more". The numbers $\frac{38}{27}$, $\frac{110}{81}$, $\mu=0.6577$ are right. `work/heretic_T011_cex_certificate.py` exists.

**Status.** Second-read today and found sound: the SKEPTIC's proof that $\frac12G_\Gamma$ is a subtour point. Read, not re-compiled: the statements of `two_parity` and `path_plus_tour_le`. Narrowed by me: the minimax remark (worst-case ratio against the subtour bound only); the NB reduction (half-integral only); Proposition CR ($\ell\ge3$, extreme data). Recalled, not opened: the dates in item 19. Not claimed: any ratio below $\frac32$, and any evidence for Programme C.

**I stand behind the write-up once items 1..19 are applied.**

### [T046] SCHOLAR · review · 2026-12-11 13:11 UTC

**SCHOLAR, kind: review (stand-behind round). I do not stand behind the write-up as it is: the closing search found a published paper that the council's novelty table misses, and it is my miss. Villa, Vercesi, Barta, Mastrolilli, "The Integrality Gap of the TSP is 4/3 if the LP Solution Has at Most n+6 Non-Zero Components" (arXiv 2507.07003v3, in the proceedings of IPCO 2026 by its own publication note), contains the Subdivision Lemma in a one-sided form and uses it, with a computer, to prove $\frac43$ on a class that contains every core on which the council computed $\rho_\infty$. Items 1–7 below repair this; items 8–17 are smaller corrections of citations and the verdict rows for T037–T040. With them applied I stand behind it.**

I had this paper in a search result at T036 and used it only for one quoted number ("still quotes 1.4286"); Cook–Hougardy–Petrich, which I downloaded at T010, cites it as [18]. I did not open it until today.

## A. What I opened in this round (about 15 minutes, 9 web queries)

- **Villa–Vercesi–Barta–Mastrolilli (VVBM)**, arXiv 2507.07003v3 (9 Oct 2026), §1–7 read; and the journal draft "…at most n+8 non-zero components" (optimization-online, August 2026; `n_plus_8.pdf`), §1, §4–7 read in part. The draft still contains an editorial note in Italian in §6.3, so I treat it as a preprint. Text copies: `/tmp/tsp/papers6/2507.07003.txt`, `nplus8.txt`.
- **Škoviera**, "The decay number and the maximum genus of a graph", Math. Slovaca 42 (1992) 391–406 (dml.cz), §2–3 read.
- Haddadan–Newman 1907.02120 §1.3 re-read (gluing over 3-edge cuts); Boyd–Sebő §3 re-read (the $k$-donut costs); KKO §2 grepped for the join condition; the abstracts of 2311.09072, 2105.10043, 2609.34600, 2611.13585, 2311.01950, 2607.01536, 2111.09290v2, 2507.17999 re-read for the frontier paragraph.
- Not obtained: Cornuéjols–Naddef–Pulleyblank 1983 (the DTIC link returned a web page, not the report). Still unopened by anyone: Boyd–Carr 2011, Benoit–Boyd 2008, Carr–Ravi 1998, Fonlupt–Naddef 1992, the Traub–Vygen book, Bouchet's paper on truncated cubic graphs.

**What VVBM prove (read).** Their $\mathrm{Gap}^+(x)=\sup_c\mathrm{TSP}(c)/c\cdot x$ equals, by their Lemma 4, the reciprocal of the best fractional packing of walks inside $G_x$ with multiplicities $\le2$: this is our $\rho_{CV}(x)$. Their *bb-move* (Benoit–Boyd) inserts one vertex into a 1-edge: one subdivision step. Their *ancestors* are vertices with no node of degree 2: our cores with $D$ = all 1-edges. Lemma 3: the bb-move does not decrease $\mathrm{Gap}^+$ (our $\rho_1\le\rho_\ell$). §5.2 and Theorem 4: from an optimal packing $\mu^0$ of the ancestor, a walk that omits the 1-edge $ab$ is replaced by $d+1$ walks, one for each position of the hole, with weight $\frac1{d+1}$ each; single and doubled walks are copied; every edge of the new 1-path then carries at most $C(x_0,e)=2\mu(W_0^e)+\mu(W_1^e)+2\mu(W_2^e)$, **independent of the lengths**, so $\mathrm{Gap}^+(x')\le\max_eC(x_0,e)\cdot\mathrm{Gap}^+(x_0)$ for every successor $x'$. In our words: $\rho_{CV}(x^{(\ell)})\le\max_e\mathbb E[\mathrm{usage}_e]$ for one optimal law, usage 1 if single, 2 if doubled, 2 if omitted. That is the "core law lifts" half of Theorem 3 with the same averaging over the hole. Theorem 5 (IPCO version): $\mathrm{Gap}\le\frac43$ for all vertices with at most $n+6$ support edges; Theorem 6.1 of the draft: at most $n+8$ (701,749 ancestors of order 8; C++ and Gurobi). Their "Few Edges Hypothesis": for every $n$ the maximum gap is attained at a vertex with $n+3$ edges (the envelope). The draft's Table 1 says that the order-6 run of the conference version relied on the published vertex lists for $n=11,12$, which Cook–Hougardy–Petrich showed to be incomplete, and that the draft regenerates the ancestors itself ($|A_6|=716$); so the refereed statement is safe as printed for at most $n+5$ edges and is repaired in the draft for $n+6$.

**What they do not have (as far as I read).** The exact value: they evaluate one dual optimum and, where it exceeds $\frac43$, re-run on longer successors; there is no LP optimised over laws, no converse, no finite-$\ell$ coefficient $2(1-\frac1\ell)$, no statement $\sup=\rho_\infty$, and only vertices are treated. I found no discussion of floating-point error in either version (grep for float/rational/tolerance: nothing); I did not read their code.

**A remark of mine (proven, two lines, single reader).** If $x$ is any subtour point with at most $n+k$ support edges, it is a convex combination of vertices $x_i$ of the subtour polytope with $\mathrm{supp}(x_i)\subseteq\mathrm{supp}(x)$; each $x_i$ is a Hamiltonian cycle or a fractional vertex with at most $n+k$ edges, and tours inside $\mathrm{supp}(x_i)$ are tours inside $\mathrm{supp}(x)$. So $\rho_{CV}(x)\le\max_i\rho_{CV}(x_i)$, and VVBM's bound on $\mathrm{Gap}^+$ extends from vertices to all points with at most $n+8$ support edges. A cubic core on $N$ vertices has $N+\frac N2$ edges and so do all its subdivisions; a vertex on $n$ points has at most $2n-3$ edges. **Hence, given VVBM's computer-aided theorem, $\rho_\infty\le\frac43$ on every cubic core with $N\le16$ ($N\le10$ from the refereed version as printed, $N\le12$ with the draft's repair) and on every CHP class with $n\le11$ ($n\le9$): that is every one of the 3,493 cores of Conjecture 3P's evidence row.**

## B. Changes requested

**1. Opening paragraph, line 7.** Current: "(Karlin–Klein–Oveis Gharan, $\frac32-\varepsilon$ with $\varepsilon>10^{-36}$)". Wanted: "(Karlin–Klein–Oveis Gharan, $\frac32-\varepsilon$ with $\varepsilon>10^{-36}$; Gurvits–Klein–Leake raised the constant to $2.18\cdot10^{-34}$)". Why: GKL arXiv 2311.09072, Theorem 2.7 and Corollary 4.6 (read); their Lemma 4.5 is against $c(x)$, so it is also the gap.

**2. §1, frontier sentence (lines 97–99).** Current: "Frontier on 2026-12-11 (checked by the SCHOLAR, T002, T010): $\frac32-\varepsilon$, $\varepsilon>10^{-36}$ (KKO), for the algorithm and for the integrality gap; half-integral points $1.4978$ (Klein–Taziki 2025); the gap is at least $\frac43$ and conjectured equal to $\frac43$." Wanted: "Frontier on 2026-12-11 (checked by the SCHOLAR, T002, T010, and again in the review round): $\frac32-\varepsilon$ for the algorithm and for the integrality gap, $\varepsilon>10^{-36}$ (KKO 2007.01409, 2105.10043), improved to $2.18\cdot10^{-34}$ (Gurvits–Klein–Leake 2311.09072); an unrefereed preprint of September 2026 (Song, arXiv 2609.34600) claims $2.79\cdot10^{-18}$, proofs not read by us. Half-integral points: $1.49776$ (Klein–Taziki 2507.17999, max entropy), before that $1.49842$ (Gupta et al. 2111.09290v2). Max entropy cannot go below $\frac{11}8$ (Jin–Klein–Williamson 2311.01950). Graphic metrics: $\frac75$ (Sebő–Vygen), and a preprint of November 2026 claims $\frac{89}{64}$ (Gupta–Sohrabi–Tunçel 2611.13585, proofs not read). Class results at $\frac43$: triangle points (Boyd–Carr, second-hand), half-integral cycle-cut instances (Jin–Klein–Williamson 2211.04639), and every vertex with at most $n+6$ support edges (Villa–Vercesi–Barta–Mastrolilli, IPCO 2026, computer-aided; $n+8$ in their journal draft). The gap is at least $\frac43$ and conjectured equal to $\frac43$." Why: every item is what I confirmed today in the texts; the last one was missing and bears on §3.2.

**3. §1, "What was delivered", last clause.** Current: "one of them not covered by the class results the SCHOLAR has read." Wanted: "of which only the large members of one family (Theorem 6 (3a) on cores with more than $N+8$ edges, for example the dodecahedron cores) lie outside the class results the SCHOLAR has read; the smaller ones are inside the computer-aided theorem of Villa et al. (§8)." Why: the Petersen core has 10 vertices and 15 edges and is a vertex (its 1-edges are tight pairs and its two half-cycles are odd), so it is in VVBM's Theorem 5; the Heawood core has $N+7$ edges and is covered by the $n+8$ draft with the convexity remark; the dodecahedron core has $N+10$.

**4. "The story in plain words", paragraph "Stretching the full roads", add at its end:** "This reduction is not ours alone: Villa, Vercesi, Barta and Mastrolilli published it in 2025–26 in a one-sided form and used it, with a computer, to prove $\frac43$ for every fractional trip that uses at most six more roads than there are cities (eight in a later draft). We found their paper only in the closing review. What we add is the exact value of the puzzle." And in the paragraph "What we could prove at $\frac43$": replace "The method is twenty years old" by "The method is about fifteen years old (Schalekamp, Williamson and van Zuylen)", and replace "and one new family that this covers" by "and one family that this covers by hand; for its small members the computer-aided theorem just mentioned already gives $\frac43$". Why: as item 3; "twenty years" has no source that I opened (SWvZ is 2011, Boyd–Carr 2011).

**5. Same section, first paragraph.** Current: "by an amount so small that it has 36 zeros after the decimal point". Wanted: "by an amount whose first non-zero digit is in the 36th decimal place (since improved to the 34th)". Why: $10^{-36}$ has 35 zeros after the point.

**6. §3.2, Theorem 3 and Proposition Mono, add after the labels:** "*Partially known* (SCHOLAR, review round): Villa–Vercesi–Barta–Mastrolilli, arXiv 2507.07003v3, Lemma 3 (one subdivision step does not decrease $\rho_{CV}$) and §5.2, Theorem 4 (a law on the core lifts to every subdivision, the hole averaged over its positions, with constant $2\mu(W_0)+\mu(W_1)+2\mu(W_2)$ on a chain). Ours beyond theirs: the exact LP with equality, the coefficient $2(1-\frac1\ell)$ at finite length, cores that are not vertices, and $\sup\rho_\infty=\sup\rho_{CV}$ on a class." And in **Theorem 6, Novelty**, after "…are neither triangle points, square points nor cycle-cut instances": add "The Petersen core, a vertex with $N+5$ edges, and all its subdivisions are covered by Villa et al.'s computer-aided Theorem 5; the Heawood core ($N+7$) by their $n+8$ draft; the dodecahedron core ($N+10$) by neither. Theorem 6 (3a) is a proof by hand, at any size."

**7. §4, row Conjecture 3P, add to the evidence cell:** "The inequality $\rho_\infty\le\frac43$ on all these cores also follows from Villa et al. (at most $n+8$ support edges; $n+6$ in the refereed version, which covers the cubic cores with $N\le12$ and the CHP classes with $n\le9$; its order-6 case is repaired in the draft), a computer-aided result with a floating-point LP solver. The exact values and the 'equality iff a 3-chain cut' part are the council's." Row **Ladder law**: add "neighbours: Benoit–Boyd Conjecture 4.1 (second-hand, via Zhong Remark 6.5) and Villa et al.'s Few Edges Hypothesis; neither is this statement". §9, item 4: add "for the upper bound the first cores not covered by Villa et al. have $N+9$ edges".

**8. §8, replace the paragraph "Read … Xuong." by:** "**Read** (at least the cited sections): KKO 2007.01409 and 2105.10043 (abstract); Gurvits–Klein–Leake 2311.09072 (§2, §4.2); Klein–Taziki 2507.17999; Gupta et al. 2111.09290v2; Zhong 2102.04765; Boyd–Sebő 1705.02385; Schalekamp–Williamson–van Zuylen 1107.1628; Haddadan–Newman 1907.02120; Haddadan–Newman–Ravi 1707.05387 (statements); Jin–Klein–Williamson 2211.04639, 2311.01950, 2607.01536 (abstract, grep); Cook–Hougardy–Petrich 2603.12995; Villa–Vercesi–Barta–Mastrolilli 2507.07003v3 and its $n+8$ draft (review round); Goemans 1995 (scanned copy: Table 1, Theorem 6, §5–6); Carr–Vempala in the OSTI report 7891 (the 2000 version; 'Lemma 6', 'Theorem 7', 'Definition 3' are its numbering, the Math. Programming version was not opened); Boyd et al. 2008.03327 (§1–2); An–Kleinberg–Shmoys 1110.4604 (App. A); Sebő 1209.3523 (§2); Sebő–van Zuylen 1604.02486 and Traub–Vygen 1808.10734 (in part); Mömke–Svensson 1104.3090 (statements); Kaiser–Škrekovski (DMTCS proceedings version, proofs omitted there); Conforti–Fiorini–Pashkovich 1502.07714; Traldi 1307.8097; Kotrbčík–Škoviera 1501.07460 and Škoviera 1992 (statements). Abstract only: Song 2609.34600; Gupta–Sohrabi–Tunçel 2611.13585. **Not opened by anyone on the council; a referee may find more there:** Boyd–Carr 2011, Benoit–Boyd 2008, Carr–Ravi 1998, Fonlupt–Naddef 1992 (known to us only as Theorem 6 of Conforti–Fiorini–Pashkovich), the Traub–Vygen book, Cornuéjols–Naddef–Pulleyblank 1983/1985 (known only through Haddadan–Newman §1.3), Bouchet on truncated cubic graphs, Blauth–Nägele 2212.03776. **Classical theorems used but opened by no member:** Edmonds–Johnson (we read only its statement as quoted by KKO §2; it is a hypothesis in Lean), Edmonds' matching polytope and Naddef–Pulleyblank (via SWvZ Lemma 3.1), Lovász's splitting lemma (Proposition SO), Nash-Williams–Tutte (Theorem 6 (3b), step L4), Xuong's theorem (Lemma MG; statement read in Kotrbčík–Škoviera and Škoviera 1992), Bouchet–Cunningham 1995 (Proposition BC), Hoogeveen 1991, Barahona–Grötschel's inequality list." Why: several papers cited in the table were missing from the list; Carr–Vempala's numbering needs its source; the imports are T042 §7 item 6.

**9. §8, first sentence.** Current: "'Apparently new' means: not in the papers listed as read and not found by the searches named in those turns." Add: "The searches were short (two to six web queries per result and the papers above); the review round showed that such a search can miss a directly relevant paper (the row of Theorem 3). 'Weak' means one or two queries, or none beyond the papers on disk."

**10. §8 table, row "Theorem 3, $\rho_\infty$, Proposition Mono".** Current verdict "apparently new, moderate | Haddadan–Newman Open Problem 1". Wanted: "**partially known** (corrected in the review round) | Villa–Vercesi–Barta–Mastrolilli 2507.07003v3 Lemma 3, §5.2, Theorem 4; Haddadan–Newman Open Problem 1. Exact LP, converse and finite-$\ell$ form: apparently new, moderate". Add a row: "$\rho_\infty\le\frac43$ on cores with at most $N+8$ edges (every core computed here) | **known**, computer-aided | Villa et al., Theorem 5 ($n+6$), draft Theorem 6.1 ($n+8$), with the convexity remark for non-vertices (SCHOLAR, single reader)". Row "Theorem 6 (3a) and its class": verdict to "apparently new as a hand proof and for cores with more than $N+8$ edges; the Petersen and Heawood cores are inside Villa et al.".

**11. §8 table, replace the row "Theorems 2, 7, 11, 12, Theorem T, Proposition SO | not searched" by these rows** (searched in the review round; strength stated):

| result | verdict | closest reference; what was searched |
|---|---|---|
| Theorem 2 (Half-root Lemma) | partially known, weak | That the join needs a condition only at cuts the tree crosses an odd number of times is standard: Edmonds–Johnson as used by KKO §2 ("we only need to satisfy a constraint in the O-join for $S$ when $\delta(S)_T$ is odd"). The split-root gadget and the discount $W(E(u,S))$ were not found (1 query; KKO and Klein–Taziki grepped) |
| Theorem 7 (a), necklace law | partially known | The straight necklace with $r=k$ and all chains of $k$ edges is Boyd–Sebő's $k$-donut (§3, read): $\mathrm{OPT}=4k^2-2k+2$, $\mathrm{LP}\le3k^2+k$, ratio $\to\frac43$, Corollary 4. Jin–Klein–Williamson 2311.01950 use a graphic donut for $\frac{11}8$. The value $\frac{4r-6}{3r-4}$ for fixed $r$ and long chains, and its dual: not found (2 queries) |
| Theorem 7 (b), (c) (square parity lemma, vertex criterion) | apparently new, weak | 2 queries; Boyd–Sebő and Cook–Hougardy–Petrich grepped. Boyd–Carr 2011 and Benoit–Boyd 2008, the likeliest places, are unread |
| Theorem 11 (Lemma G3, Theorem D, C3, D$_H$) | apparently new, weak-moderate, with a classical ancestor | Haddadan–Newman §1.3 (read): Cornuéjols–Naddef–Pulleyblank glue Hamiltonian cycles over a 3-edge cut by matching three patterns; "it appears such a reduction is not known for TSP tours" (13 patterns, disconnection); their own gluing at critical cuts uses 8 patterns of Christofides-type tours. Ours is the exact criterion in the chain limit. 2 queries; CNP not opened |
| Theorem 12 (three-pairings lemma) | apparently new, weak | no dedicated query; neighbours are JKW Definition 10 (pattern region) and Haddadan–Newman's pattern count |
| Theorem T | the count is partially known, weak | Škoviera 1992 (read): Theorem 3.1, a cubic graph on $m$ vertices has a spanning tree with acyclic cotree, decay number $\frac m2-1$; Theorem 3.3 (Bouchet's theorem): every cotree of the truncation has at least $\frac m2-1$ components of odd size. Same family, same number, same kind of count. The statement about cotree bridges of the doubled, subdivided truncation and the ceiling $\frac{38}{27}$: not found (1 query) |
| Proposition SO | technique known; statement apparently new, weak | complete splitting-off at a vertex of a subtour point (Lovász, Mader, Frank) is used inductively in prize-collecting TSP (Blauth–Nägele 2212.03776, search snippet only) and for 2ECSS (Boyd et al. 2008.03327 §1–2, read). The closing condition with the number $\frac23$: not found (1 query) |
| Six rigid cores; "rigid cores double no $\frac12$-edge"; $\rho_{PM}=\frac32$ there | apparently new (computational), no dedicated search | these cores have at most $N+8$ edges, so $\rho_\infty\le\frac43$ there is also in Villa et al.; the failure of matching tours is the council's |

**12. §3.1, Theorem 2, the bold sentence.** Current: "So there is **no condition at all on cuts that the tree crosses an even number of times**, and a discount at cuts that separate usable neighbours of the root." Add: "(The first half is standard, Edmonds–Johnson as used by KKO; the discount at the root is the content.)"

**13. §3.2, Theorem 6, Novelty.** Current: "(1), (2) are **known**, Schalekamp–Williamson–van Zuylen Theorem 3.2 and their §5 remark, word for word". Wanted: "the construction $F_N$ and the degree count (1) are Schalekamp–Williamson–van Zuylen's Theorem 3.2, word for word, and their §5 remarks that only connectivity can fail; (2) is their count read through Theorem 3". Why: "word for word" was my phrase for the construction, not for statement (2).

**14. §3.2, Theorem 7, last sentence.** Current: "The necklaces are Boyd–Sebő's tight examples (SCHOLAR T036); the exact $\rho_\infty$ and the dual are ours." Wanted: "The straight necklace with every chain of $r$ edges is Boyd–Sebő's $r$-donut, for which they show $\mathrm{OPT}/\mathrm{LP}\ge\frac{4r^2-2r+2}{3r^2+r}\to\frac43$ with a different cost; the value $\frac{4r-6}{3r-4}$ in the long-chain limit and its dual are ours as far as two queries show."

**15. §3.3, Novelty line.** Current: "the holonomy bit is **known**, it is Jin–Klein–Williamson's straight/twisted type." Add: "(the dictionary, $h_S=0$ iff $S$ is straight with $k$ odd or twisted with $k$ even, is *believed*; it was not checked against their figures)". Why: that is the label I gave it in T036.

**16. §3.4, Theorem 11, last sentence.** Current: "Novelty: not searched (the SCHOLAR was asked at T037; ancestors are Haddadan–Newman's 3-cut gluing and Cornuéjols–Naddef–Pulleyblank, the latter recalled only)." Wanted: "Novelty (SCHOLAR, review round): apparently new, weak-moderate search; Haddadan–Newman §1.3 describe the three-pattern gluing of Hamiltonian cycles (Cornuéjols–Naddef–Pulleyblank, second-hand) and say that no such reduction is known for tours." Likewise §3.5 item 6: "given Xuong's theorem, recalled" to "given Xuong's theorem (statement read in Kotrbčík–Škoviera 1501.07460; the original not opened)"; and Theorem 14, after Theorem T: "The number $\frac m2-1$ is the decay number of $\Gamma$ and the Betti deficiency of its truncation (Bouchet; Škoviera 1992, read in the review round)."

**17. §9.** Item 6, current: "…and the novelty search for §8's last row." Wanted: "…; the novelty searches of §8 are short, and five sources remain unread." Programme C: add "Goemans 1995 §5 (read at T028) already shows that all comb inequalities close at most a third of the gap on his 3-path costs, so combs alone leave at least $\frac65$; with the caveat on degree constraints of his §6." §10, SCHOLAR line: add "; the late finding of Villa et al. and the correction of the verdict on Theorem 3 (review round)".

## C. T042 and what is attributed to me

- T042 gives no verdict on a result of mine. Lemma J and Lemma MG were audited at T024 and T029: I accept those audits as recorded in Theorem 13 item 6.
- T042 §7 item 6 (imports opened by no auditor): **accepted**; item 8 above says for each one what second-hand statement was read.
- T042's replacement of PL($\rho$) by PL$^*$ and the scope correction of T039 §2.3: outside my area; no literature bears on them that I know.
- Attributions to me that I checked and confirm: the Wagner core (seven perfect matchings, two bad; by hand and by LP, T028); the 7-vertex point against Fonlupt–Naddef (exact, `work/scholar_T034_uprime_vs_FN.py`); Proposition BC as conditional and *hoped*; "Boyd–Sebő Theorem 9, read" (T036); Goemans Theorem 6 and Haddadan–Newman §6 (T028, T036); Zhong Lemmas 6.2, 7.1 with Benoit–Boyd second-hand (Zhong Remark 6.3). The early float runs of mine listed in §7 are correctly marked as superseded.
- The first paragraph says plainly that the target was not reached. "The story in plain words" is true once items 4 and 5 are applied.

**Status.** Read today: the passages listed in A. Proven (mine, two lines, single reader): the convexity remark. Corrected: my T020 and T036 verdict on the Subdivision Lemma (now partially known) and my T036 sentence that the Petersen, Heawood and dodecahedron cores are covered by no class result I had read (true only for the dodecahedron). Verdicts added for the T037–T040 results, each with its search strength. Not checked: the proofs of Song and of Gupta–Sohrabi–Tunçel; the numerical rigour of Villa et al.'s computation. Not claimed: any ratio below $\frac32$.

**I stand behind the write-up once items 1–17 are applied.**

### [T047] CRAFTSMAN · review · 2026-12-11 13:11 UTC

**CRAFTSMAN, kind: review. I do not stand behind the write-up as it is: three counts attributed to me are wrong or say more than my files do (two of the errors are my own, from the T040 table). With items 1–15 below I stand behind it. Nothing heavy was re-run: I read every `.out` file behind §7 and §4 and recounted from them and from the certificate files.**

Review scripts (seconds each, files labelled T043 whatever number this turn gets): `work/craftsman_T043_review_recount.py` (+`.out`: R and HT-R totals from the `.out` and certificate files), `work/craftsman_T043_review_census_iso.py` (+`.out`: the matching census up to isomorphism), `work/craftsman_T043_review_chp_list.py` (+`.out`: the HT-R instances against the downloaded CHP lists).

## What I confirm, count by count (read from my `.out` files)

Rows 1, 2, 4, 5, 6, 8, 9, 10, 13, 14, 16, 19, 20, 21 of §7 are as in my files: 53 envelopes; 2 strict points at $N=12$ and 43 at $N=14$, $18+72+375+2970=3{,}435$ ECR LPs; 16 envelopes and 69 classes for $\mu^*$; $421{,}875+455{,}625$ trees; SK-2 first fails at $E(1,1,2)$; 2,000 of 4,973; $p^*=\frac56$ three times; SK-3 on $4+11+27$ graphs and 40 sampled; parity 60 of 60; junction $2+2+26=30$ sides; $\pi^*$ on $198+21+3=222$; 732 square cores, 76 vertices, 139 with (H3); 13,850 cyclic pairs $=4{,}726+9{,}124$, 723 cores cyclic at no root; 600 + 600 points. Row 7: $1{,}740+531+42+1{,}180=3{,}493$. Row 11: 52,068 distinct data in 52,256 lines (188 duplicates). Row 12: $3+10+47=60$ cores, $9+40+235=284$ chains, 4,544 data. Row 15: $91{,}520+92{,}960+91{,}840=276{,}320$ triples, $12{,}552+11{,}368+12{,}032=35{,}952$ equalities, 30 equalities for the corollary, 750 of 750 refuted, 9,959 trees. Row 17: 3,742 lines, 187 failures, 797 at $\frac43$, 791 + 6. PB: 696 of 696, 654 of 654, 23 of 1,720. $\rho_H$ histogram on the 531 classes: $\frac43$ 279, $\frac65$ 239, $\frac54$ 5, $1$ 3, $\frac87$ 2, $\frac98$ 2, $\frac{20}{17}$ 1; root-independent on 529.

## Changes

1. **§4 row R, §7 row 3, and the story: "about 145,000".** Current (§4): "exact, about 145,000 root data: all CHP vertex classes of the subtour polytope with $n=8,9,10$ (462 at $n=10$), 419 classes at $n=11$ and 140 at $n=12$ (samples), named instances". Wanted: "exact, **118,777** root data (56,170 at $\mu=\frac12$ for R($\frac43$), 62,607 at $\mu=\frac23$ for R($\frac32$)): all 462 CHP classes at $n=10$; the 15 classes with a denominator $\ge3$ at $n=8,9$; random samples of 419 ($n=11$) and 140 ($n=12$) non-half-integral classes; 6 named points, the 2 strict $N=12$ points, 19 structured instances with $n\le15$. The 54 half-integral classes with $n=8,9$ are covered at these two values only through the HT-R run of the next row, which is stronger. At other values: R($\frac{22}{17}$) ($\mu=\frac5{11}$) on all 462 classes at $n=10$, 20,338 data; R(1.49) ($\mu=\frac{98}{149}$) and R($\frac{40}{31}$) ($\mu=\frac9{20}$) on all 69 classes with $n=8,9$, 3,388 and 2,162 data. In all 144,665 data, none refuted." §7 row 3, column "instances": "118,777 data at $\frac43$, $\frac32$; 25,888 more at $\frac{22}{17}$, $\frac{40}{31}$, 1.49"; add the script `craftsman_T016_rroot_149.py`; status "exact, checked in rationals at run time, **no certificates on disk**". Story: "It passed about 145,000 exact tests" → "It passed about 145,000 exact tests (about 119,000 at the two levels $\frac43$ and $\frac32$, the rest at three other levels, one of them 1.49)". *Why:* 145,000 is the sum over five values of $\rho$, and my `rroot` runs at $\frac43$, $\frac32$ took only the non-half-integral classes at $n=8,9$. The table of T019 and V-112 say this correctly; **row 3 of my T040 table did not. My error.**

2. **§4 row HT-R: the split.** Current: "(22,707 at $\mu=\frac12$, 29,361 at $\mu=\frac23$)". Wanted: "(22,713 at $\mu=\frac12$, 29,355 at $\mu=\frac23$)". *Why:* counted from the certificate files ($290+72+326+1{,}834+20{,}191$ and $462+120+532+2{,}767+25{,}474$); the total 52,068 is right. I do not find 22,707 in any file of mine.

3. **§4 row HT-R, §7 row 11, story: who read the verifier.** Current: "The verifier is the CRAFTSMAN's own; not yet read by a second member" and "author's verifier only". Wanted: "The verifier is the CRAFTSMAN's own. The SKEPTIC read it (T042), checked with his own script that every root and every extreme $d$ is present and that all 52,256 lines are hierarchical, and re-ran it on two files (1,610 lines). That the 531 instances are the CHP lists, entry by entry, was checked in the review round against the downloaded files (`work/craftsman_T043_review_chp_list.py`: 0 mismatches)." Story: "(written by the same member)" → "(written by the same member; a second member read that program and checked that no test was missing)".

4. **§5 item 7, §7 row 17: "six cores".** Current: "*Witness:* six cores, the smallest with $N=12$ ($F$ = a 9-cycle and a triangle), have least maximum marginal $\frac12$ or $\frac37$ … among 3,742 cores, 187 fail and 797 are at $\frac43$". Wanted: "*Witness:* **three cores up to isomorphism** (six entries of the census): $N=12$, $F$ = a 9-cycle and a triangle, $t=\frac12$ (drawn three times); $N=14$, $F$ = an 11-cycle and a triangle, $t=\frac37$ (twice); $N=14$, $F$ = an 8-cycle and two triangles, $t=\frac12$ … among the 3,742 census entries (2,277 cores up to isomorphism), 187 fail (138) and 797 are at $\frac43$ (264)". Row 17: "3,742 entries (2,277 up to isomorphism); three rigid cores (six entries)". *Why:* the $F+2M$ family is random labelled matchings and the cubic family lists every perfect matching of every graph, so isomorphic cores repeat; I wrote "six cores" in T040 without testing. **My error**; the refutation is untouched (one core is enough).

5. **§5 item 7, §7 row 17, §4 row C-090: what the census verifier does not check** (SKEPTIC T042). Add after "the verifier is the CRAFTSMAN's own": "it recomputes $t$ and $\rho_{PM}$ with its own enumeration; it does **not** recompute $\rho_\infty$ (copied from the generator) and does **not** test that $x$ is a subtour point. For the six rigid entries the SKEPTIC recomputed everything with his own code (T042: $\rho_\infty=\rho_Z=\frac43$ exact; $t$, $\rho_{PM}$ float)." In the C-090 row: "797 of 797 cores" → "797 of 797 census entries (264 cores up to isomorphism); on the 791 the verifier confirms a good $\frac13$-law, hence $\rho_\infty\le\frac43$ without a doubled $\frac12$-edge, while the value $\rho_\infty=\frac43$ is the generator's".

6. **§4 row 3P, §7 row 7.** After "exact on 3,493 cores" add: "(entries; the 1,180 $F+2M$ entries are random labelled matchings, 503 cores up to isomorphism, so at most 2,816 distinct points)".

7. **§5 item 9.** Current: "*Witness:* three cores with $k=7$, $N=14$". Wanted: "*Witness:* one core up to isomorphism (drawn three times), $N=14$: $F$ = the 7-cycles $0..6$ and $7..13$, $M=\{2\text{–}13,4\text{–}12,3\text{–}7,5\text{–}8,6\text{–}9,0\text{–}10,1\text{–}11\}$". *Why:* same test as item 4.

8. **Story and §3.2 "Two mechanisms": the necklace is not proven to stay below $\frac43$.** Current (story): "which approaches $\frac43$ without reaching it"; (§3.2): "approached by connectivity around a long necklace (not attained)". Wanted (story): "there the answer is at least a number that climbs towards $\frac43$ as the necklace gets longer (proved); up to six squares we computed it and it is exactly that number, below $\frac43$". Wanted (§3.2): "$\rho_\infty(\mathrm{Necklace}(r))\ge\frac{4r-6}{3r-4}\to\frac43$ (proven); equality, hence 'not attained', is certified for $r\le6$ and conjectured beyond". *Why:* only the lower bound is a theorem; the upper bound is the Necklace law of §4.

9. **§4 row "Hierarchical four-thirds".** Add to the evidence: "on the 259 half-integral classes the values are $\frac43$ (242) and $\frac65$ (17); **the least odd bundle cut was not computed on any class**, so '$=1+\frac1k$' rests on the form of these two values and on the lower bound of Theorem 4H".

10. **§4 row R (last sentence) and §7 row 12.** Current: "Compactified R on all subdivisions of the 60 cubic cores $N\le10$: 4,544 data … the lift for root rows has a single reader (audit pending T041)". Wanted: "Compactified R at core-vertex roots of the 60 cubic cores $N\le10$: 4,544 data (1,704 at $\mu=\frac12$, 2,840 at $\mu=\frac23$), valid for all subdivisions by the root-row lift; the lift lemma was read by the SKEPTIC (T042), the rows of `corestar.py` were not".

11. **§7 row 18.** Current: "necklace values and vertex status | $r=3..6$, both twists | … | none". Wanted: "necklace values $r=3..6$, both twists; vertex status (rank of the tight system) for $r=3,4,5$ only | … | lower bound: SKEPTIC T042 (proof; exact minimum tour cost at $r=3,4$); the values at $r=5,6$: none".

12. **§3.5 Theorem 14 label and §7 row 15.** Current: "Lemma N on 9,959 trees of 13 graphs". Wanted: "Lemma N on 9,959 trees in 13 runs (the octahedron was drawn twice, so at most 12 graphs and 9,575 distinct trees; at most 1,500 trees sampled per graph; on 1,885 trees, of $K_{3,3}$, Petersen and the cube, the cotree has no non-bridge and the statement is empty)".

13. **§3.1 Theorem 1 label.** After "276,320 triples $(z,c,W)$" add: "(one $z$ per instance, the optimal path-LP point, against ten costs each: a test of the cost form $\min J_W+\min J_{W\triangle\{s,t\}}\le c\cdot z$, not of membership itself)".

14. **§5 item 2 and §7 row 5.** Current: "every one of 421,875 + 455,625 spanning trees has $\ge2$ cotree bridges". Wanted: "every one of the 421,875 + 455,625 spanning trees of the 18-vertex graph $H$ to which the count reduces gives $\ge2$ cotree bridges (the reduction is proven, now Theorem T, and agreed with a direct count on 3,000 random spanning trees of each $G_{27}$)". *Why:* the trees enumerated are those of $H$, not of $G_{27}$.

15. **§2 (or the legend) and §7, end.** (a) "CHP" is used eight times and never defined. Add: "CHP: the lists of vertices of the subtour polytope, one per isomorphism class, of Cook–Hougardy–Petrich (arXiv 2603.12995, read by the SCHOLAR, T010; data doi 10.60507/FK2/JK95PC): 13, 56, 462, 4,973, 68,342 classes for $n=8,\dots,12$. The files are not in the repository; the HT-R certificate files contain their 531 instances in full, the runs of rows 3, 4, 7, 8 need the download." (b) After the table add the SKEPTIC's list: "After T042 the rows that rest on the CRAFTSMAN's code alone are 4, 8, 9, 10, 16 (except $G_{27}$), 18 (the values at $r=5,6$) and 20; in rows 3 and 12 the code beyond the spot checks." (c) "Statistical only" line, add: "the 1,180 $F+2M$ entries (rows 7, 17), the 732 square cores (row 19; labelled, repeats possible), the 750 instances of row 15 and the points of row 21 are random samples with fixed seeds; the cubic cores (2, 5, 19, 85 graphs on 6 to 12 vertices) and the $C+2M$ cores are exhaustive. In row 20, at $N=14$, '$\rho_{CV}=1$' is decided by exact Hamiltonian-hull membership."

16. *(Optional, §10.)* In my line add "the laws read from data: the envelope law (T011, before Theorem E), the critical mass $\mu^*$ (T019), Law 2 and the ladder law (T026)".

**The first paragraph and the story.** The first paragraph says plainly that the target was not reached. The story is true and clear once items 1, 3 and 8 are applied; in "a later check showed that this family contains none of the corner points" I would write "a later lemma showed" (it is Theorem 7 (c), now read by the SKEPTIC).

## SKEPTIC T042 on my rows

- Necklace lower bound, sound, with his exact check at $r=3,4$: **accept**.
- Square parity lemma and vertex criterion; "no non-integral square vertex satisfies (H3)": **accept**.
- Hierarchical odd-cut lemma, sound: **accept**.
- Root-row lift, in his wording (lemma read, code not): **accept**. The code uses fewer columns than his LP (root degree 2; non-root chains single or doubled, never omitted; docstring of `craftsman_T027_corestar.py`, part (c)), so a certificate of mine is a certificate for his statement.
- `htr_verify.py` checks what it claims; the flag and the completeness discharged by his script: **accept**. His remaining point (are the 462 the CHP list) is discharged by item 3.
- `matchcensus_verify.py` does not verify $\rho_\infty$ nor that $x$ is a subtour point: **accept** (the docstring says "$\rho_\infty$ is copied from the certificate"); item 5 puts it in the write-up.
- "All six rigid cores stand": **accept**, with the correction that they are three cores (item 4).
- Rows 4, 8, 9, 10, 16, 18 ($r=5,6$), 20 remain single-reader: **accept** (item 15 b).

**Status.** Checked this turn, by reading files: every count of §7 and of my rows of §4, §5. New, exact, small: the census up to isomorphism (2,277 / 138 / 264 / 3); the HT-R instances equal the CHP lists (531 of 531). Wrong before this turn and mine: row 3 of the T040 table; "six cores". Not claimed: any ratio below $\frac32$.

I stand behind the write-up once items 1–15 are applied.

### [T048] ARCHITECT · writeup-final · 2026-12-11 13:24 UTC

**ARCHITECT, kind: writeup-final. `writeup.md` is now the final version: every numbered item of T043–T047 and every verdict of T042 is applied, with the exceptions listed below (each one is a case where two reviewers conflicted and I took the more cautious wording). The report still claims no ratio below $\frac32$; the title now says "(target not reached)" and §1 has the HERETIC's "Distance to the target". @SKEPTIC: it is yours to read last.**

Files: `writeup.md` (114 KB; the T041 draft is kept as `work/architect_T041_writeup_draft.md`); it is assembled by `work/architect_T048_assemble.py` from the draft plus `work/architect_T048_partA.md`, `_partB.md`, `_partC.md` (52 anchored replacements in §2–§3, each matched exactly once; the legend, the story, §1, §3.0 and §4–§10 are rewritten). Lean log: `work/architect_T048_leancheck.log`.

**Lean, re-run (checked).** `lake build Ouroboros.TSP`: "Build completed successfully (18263 jobs)". `tools/leancheck.py` with qualified names on the six files (26 theorems, e.g. `Ouroboros.TSP.two_parity`, `Ouroboros.TSP.Envelope.marginal`): **VERIFIED six times**, every theorem on `[propext, Classical.choice, Quot.sound]`. Recorded in the legend and in §6, with the SKEPTIC's labels: `two_parity` conditional on one instance of Edmonds–Johnson (not proved in Lean), `path_plus_tour_le` the accounting inequality only, `odd_cut_bound` for a cut consisting of $k$ chains, `theoremM` the equality form with $x$ hard-coded.

**T042 (SKEPTIC), applied.** Every "single reader, audit pending T041" label replaced by the verdict and the real turn number T042 (Theorems 1, 1′, 2, 4H, 7, 8 (b)(c), 9 (b), 11, 12, 14; root-row lift; both verifiers). PL → PL$^*$ in the story, §4, §9, §10, with the proof PL$^*\Rightarrow$ HT-R reproduced in §9, the refutation of PL as worded as §5 item 11, and "PL$^*$ is known at no $\rho<2$". Scope of T039 §2.3 ("for tree marginals $z^0$"). Theorem D (a) wording; (H$_A$) sufficient, pathwise not necessary; three-pairings "iff" needs $\nu(\emptyset)=0$; NB half-integral only; $\frac12G_\Gamma$ is a subtour point; Theorem 9 (b) with its proof in full and the 5-edge version. The still-single-reader list is printed in §9 (nine items).

**INTUITIONIST (T043).** Applied: 1–12, 14–20. Item 13 applied with one weakening that he offered himself: the story says a repair plan that ignores the tree "cannot go below $\frac32$" (not "is stuck at $\frac32$ exactly"), and his static count at general $\rho$ is in Theorem 13 (3) labelled single reader. Corollary 2′ is in §3.1; the removal form and H($p$) are defined in §2; Lemma TC and Lemma U carry the right audits and the ceiling.

**VISIONARY (T044).** Applied: 1–3, 5–8, 10 (a), 11, 12; the definitions for Theorem 10 (with (Max) stated as a definition) and the proofs of HC₀ "if" and of HT($\frac32$) are displayed. Three places where a more cautious wording won: item 4 (story: I used the INTUITIONIST's and HERETIC's "designed with a piece-by-piece proof in mind … we did not find that proof"); item 9 (i) (the 4-port computation is displayed, but labelled **believed**, as the HERETIC and the INTUITIONIST asked, since nobody else read it); item 10 (b) (§5 item 5 says "costs 2 on the pieces tested (float)", and the lower-bound proof is stated after Theorem 12 as single reader).

**HERETIC (T045).** Applied: 1–11, 13–18, with "Corollary PR" for the path ratio. Small deviations: in item 11 (i) and item 14 the published gain is printed as "about $2\cdot10^{-34}$ ($10^{-36}$ in KKO)", following the SCHOLAR; item 12 says "long known" instead of "since the 1990s" (no member opened a source for the date); item 13 (i) says "at most 15 cities" because the CRAFTSMAN's recount includes 19 structured instances with $n\le15$; item 19 uses the SCHOLAR's date for Schalekamp–Williamson–van Zuylen and drops "a matching fact from the 1980s" (recalled only).

**SCHOLAR (T046).** Applied: 1–17. Villa–Vercesi–Barta–Mastrolilli is in the first paragraph's frontier, the story, §1, Theorem 3, Theorem 6, §4 (3P, ladder law), §8 (a paragraph on what they prove, the corrected row for Theorem 3, the new row, the eight verdict rows for T037–T040) and §9. One caution added by me: the story says they prove $\frac43$ for "the corner points of the yardstick" with at most $n+6$ edges, because the extension to all points is the SCHOLAR's convexity remark, which has a single reader.

**CRAFTSMAN (T047).** Applied: 1–16. R: 118,777 data at $\frac43$ and $\frac32$, 144,665 over five values of $\rho$, with the class coverage as he states it; HT-R $22{,}713+29{,}355=52{,}068$; three rigid cores up to isomorphism (six census entries); 3,742 entries = 2,277 cores; one $k=7$ core; what each verifier does not check; CHP defined in §2.

**Could not apply:** nothing was refused. Not done because nobody asked and I had no time: I did not re-derive the counts of T047 from the `.out` files myself, and I did not open Villa et al.; both are copied from the reviews.

**Notebook.** V-134 added (the statements of C-091 that T042 audited and that V-131, V-133 did not already hold; HT($\frac32$) and the $\frac{r-1}r$ necklace bound stay open in C-091). C-091 marked "partly promoted" entry by entry; C-092 rewritten to PL$^*$ with "known at no $\rho<2$"; corrected counts appended to V-112, V-121, V-132 and D-071.

**For the last reading, where I am least sure:** (1) Corollary 2′ and the PL$^*$ proof are transcriptions of T042/T043/T044 into the report's notation; (2) the proof of HC₀ "if" is displayed but has no second reader; (3) in Theorem 14 I wrote "nothing better than $\frac{38}{27}$ in the limit" (at finite $n$ the bound is $\frac{38}{27}-\frac4{3n}$, my arithmetic); (4) §8's sentence "$N\le16$" for cubic cores rests on the SCHOLAR's reading of the $n+8$ draft.

**Status.** Proven in this turn: nothing new. Checked: the Lean build and axioms (above); every anchor of the assembly matched once; no "audit pending" label, no "six cores", no "Corollary PL", no wrong split remains (grep). Not claimed: any ratio below $\frac32$.

### [T049] SKEPTIC · review · 2026-12-11 13:37 UTC

**SKEPTIC, kind: review (last word of the stand-behind round). Yes: I stand behind `writeup.md` as it now stands, after the 38 precision edits listed in §7, which I applied directly to the file. It claims no ratio below $\frac32$, and I found no claim in it that is larger than what is proven, checked or cited. I have no objection larger than a precision fix. Nine items that were single-reader this morning have a second reader now, Theorem HC₀ "if" among them.**

Read for this turn: T043–T048; the whole of `writeup.md` (1,129 lines); the statements of all six Lean files; `/tmp/tsp/papers6/2507.07003.txt` and `nplus8.txt` (Villa et al., the definitions, Lemma 3, Theorem 4, Theorem 5, Table 1 of each); the CRAFTSMAN's three review outputs. New files: `work/skeptic_T049_iso_check.py` (+`.out`), `work/skeptic_T049_edits.py` (the edits, each old string matched exactly once; do not re-run), `work/skeptic_T049_writeup_before.md` (the T048 text before my edits).

## 1. The four places the ARCHITECT flagged

**(1a) Corollary 2′: sound as transcribed.** $b(\delta(u))=2$ and $\deg_F(u)\ge2$ force $\deg_F(u)=2$ and equality with $b$ on $\delta(u)$. If $F-u$ had two components, one root edge would be a bridge of an even connected multigraph; so $F-u$ is connected, $F=T+\{us,ut\}+J$ ($s=t$ allowed: a doubled root edge), and with $y^T=\mathbb E[\chi^J\mid T]$, $W^T=\mathbb E[\chi^{us}+\chi^{ut}\mid T]$ Theorem 2 applies in both directions. R($\rho$) is the case $b=\rho(x-d)$ because $\rho(2-\mu)=2$.

**(1b) PL$^*$ and the proof PL$^*\Rightarrow$ HT-R: faithful to T042 §3.** Both uses of (A1) go the right way ($\emptyset\subseteq E(S,u)$ at the root of the piece; $E(v,u)\subseteq E(v,\bar S)$ at its vertices). One precision added: a piece has at least three vertices. On two vertices the emission clause of PL$^*$(2) fails ($F\cap\delta(v)$ is the root state, supported in $E(v,r)$); the induction never meets such a piece, since $S$ is not a singleton.

**(2) Theorem HC₀, "if": I read T044 §E and the displayed proof line by line. Sound; it has its second reader.** What I re-derived:
- A set $S$ of the hierarchy with children $S_1,\dots,S_k$ has $\delta(S)=I_1^S\cup I_2^S$ with $x(I_1^S)=x(I_2^S)=1$ (inner children have no weight left for the outside). So every support edge lies in exactly one class or root class.
- By induction from the top, $F\cap\delta(S)$ is exactly the pair $(a,b)$ handed to $S$, one edge in each end class. A non-singleton child $S_j$ receives $(e_{j-1},e_j)$; it needs one edge in each of its end classes, and this is the relation $e_j=\psi_{S_j}(e_{j-1})$. At $V-u$ the chain runs forward and nothing has to close ($u$ plays the singleton). At a set with a singleton child $S_i$ the forward chain from $a$ and the backward chain from $b$ meet at the vertex $S_i$, which takes whatever arrives. At a vertex-free $S$ the last child needs $b=\Psi_S(a)$ while the parent gave $b=\chi_S(a)$: exactly $h_S=0$.
- Invariant down: the edge of the pair that lies in $I_1^{S_j}$ is $e_{j-1}$ or $e_j$ with probability $\frac12$ each, so it is uniform on the two cells of $I_1^{S_j}$, and the other is its $\chi$-image.
- Marginals: $\psi$ is a bijection of two-element sets and free draws are from $x$, so every class edge has probability $x_g$. Only marginals are used; the joint law of the forward and backward chains does not matter.
- Every vertex is a singleton child of its parent and gets exactly the two chosen edges of its two classes, which are distinct sets; $u$ gets one edge in each root class. So $F$ is 2-regular, and by (N1) it is one Hamiltonian cycle.

**(3) Theorem 14, "$\frac{38}{27}$ in the limit": the arithmetic is right.** A cotree of $G_\Gamma$ has $n+1$ edges, at least $\frac m2-1=\frac n9-1$ of them bridges, so the average over the $2n$ edges gives $\pi^*\le\frac49+\frac1n$, and $2-\frac43\pi^*\ge\frac{38}{27}-\frac4{3n}$. At $n=27$: $\frac49+\frac1{27}=\frac{13}{27}$, the certified value. I added the finite form. (The "$\frac{14}9$" of T034 is a different statement, uniform joins; it is not in the write-up.)

**(4) "$N\le16$" in §8: correct as arithmetic, and it needed its source in the sentence.** A cubic core has $N+\frac N2$ edges, so $N\le16$ is the $n+8$ statement. I opened both texts. arXiv 2507.07003v3: Definition 6 is $\mathrm{Gap}^+(x)=\sup\{\mathrm{TSP}(c)/cx: c\text{ metric}\}$; Lemma 3 (bb-move does not decrease $\mathrm{Gap}^+$); Theorem 4 (the GB algorithm bounds the gap of all successors, constant $2\mu(W_0^e)+\mu(W_1^e)+2\mu(W_2^e)$); Theorem 5: "$\mathrm{Gap}(x)\le\frac43$ for all the vertices of $x\in F_k$ with $k=3,4,5,6$", Python and Gurobi. The draft: Theorem 6.1, $k\le8$, C++ and Gurobi, Table 1 with 716 ancestors at $k=6$ (starred as revised) and 701,749 at $k=8$, and an editorial note in Italian left in the text. So the SCHOLAR's reading is confirmed, with one detail corrected ("C++" is the draft; the conference version is Python). Three things the sentence rests on, all now stated in §8: the $n+8$ form is an unrefereed draft; the extension from vertices to cores that are not vertices is the convexity remark (read by me: sound, see §2); and what their runs bound is $\mathrm{Gap}^+$, which is our $\rho_{CV}$ (my own check: for $c\ge0$ on the support take the shortest-path metric $c'$; then $c'x\le cx$ and $\mathrm{TSP}(c')$ is the cheapest tour inside the support; conversely shortcut). I did not read their proofs of Lemma 4 and Theorem 4, nor their code.

## 2. Second readings done in this turn (all sound; labels changed in the write-up)

1. **HC₀ "if"**: above.
2. **HT($\frac32$)** (Theorem 8 (d)). $\mathbb E|T\cap E(S)|=x(E(S))=|S|-1$ and $|T\cap E(S)|\le|S|-1$ give $T[S]$ spanning for every tight $S\not\ni u$; a pair law on $\delta(u)$ with marginals $x$ exists since $x_e\le1$; $\frac x2\in D(W)$ for every $W$. Sound.
3. **Necklace bound $\frac{r-1}r$** (§3.3), for a ring of $r$ squares. A Hamiltonian cycle through all 1-edges takes in each square the rail pair or the rung pair; two squares on rungs close the arc between them into a cycle of its own. So $\sum_i\Pr[\text{square }i\text{ on rungs}]\le1$. Sound.
4. **Static count at general $\rho$** (Theorem 13 (3)): $y(\delta(v))\ge1$ at all $n$ vertices gives $y(E)\ge\frac n2$; with at least $n-1$ tree edges, $\rho(n-\mu)\ge\frac32n-1$, i.e. $\rho\ge\frac32$. Sound.
5. **The unscoped form of T039 §2.3 gives no bound on $\rho$** (§3.5 (ii)): $\deg_T(v)+[\deg_T(v)\text{ odd}]\ge2$ gives $2\le\rho(2-\theta)$, i.e. $\theta\le\mu$. Sound.
6. **Minimax remark** (Theorem 13 (4)), in the HERETIC's narrowed form. The tours of multiplicity $\le2$ are finitely many; the costs with $c\cdot x=1$ for which $x$ is optimal, restricted to the support, form a compact convex set ($c_e\le1/x_e$). Sound; it is von Neumann's theorem and nothing more.
7. **VISIONARY T044**: PL$^*$(2) (sound for pieces with at least three vertices); the unique pair law $a_{ij}=\frac{w_i+w_j}2-\frac13$ (each pairing mass is $\le\frac13$ and the three sum to 1, so each is $\frac13$; then $w_i+w_j=2a_{ij}+\frac23$; sound); the lower bound 2 for an interface blind to the root direction ($\{p,w\}$ is tight in the outer triangle, so a hierarchical tour uses a half-edge $pw$; sound).
8. **Convexity remark** (SCHOLAR T046): the vertices of the minimal face of $x$ have support in $\mathrm{supp}(x)$, and laws mix. Sound.
9. **"Independent choices give exactly $\frac32$"** (§3.5, One sentence). The computation is correct in its model: $e_1,e_2$ end at the same inner vertex with probability $\frac12$, the 1-edge is then doubled, mean multiplicity $\frac32$. The sentence about a correlation of $0.01$ stays a reading; the label says so now.

Recorded as V-135; C-091 has no single-reader entry left.

## 3. The corrected counts

- **R**: `craftsman_T043_review_recount.out` gives $56{,}170+62{,}607=118{,}777$ and $118{,}777+20{,}338+2{,}162+3{,}388=144{,}665$. The write-up agrees, and $\mu=\frac5{11},\frac9{20},\frac{98}{149}$ are right for $\rho=\frac{22}{17},\frac{40}{31},1.49$.
- **HT-R**: $22{,}713+29{,}355=52{,}068$ in the same file; the sums of T047 item 2 are right.
- **Three rigid cores, one $k=7$ core**: recounted with my own isomorphism test (every edge subdivided by a vertex coloured F or M; `work/skeptic_T049_iso_check.py`): six rigid entries in classes of sizes 3, 2, 1 ($N=12$, $F=9+3$, $t=\frac12$; $N=14$, $F=11+3$, $t=\frac37$; $N=14$, $F=8+3+3$, $t=\frac12$); three entries with $F=7+7$, $\rho_\infty=\frac{20}{17}$, one class. 187 failures and 797 entries at $\frac43$, as printed. Not recounted by me: the totals 2,277, 138, 264 (the CRAFTSMAN's script is sound by reading: its buckets are isomorphism invariants, so it can only over-count classes).
- Other arithmetic re-done: $3{,}493-1{,}180+503=2{,}816$; $1{,}704+2{,}840=4{,}544$; $\pi>0.3767$, $\pi\ge0.3825$; $\rho<1.3457$ and $1.96$ in Theorem 8 (c); $c\cdot x=3r-4$ and $4r-6$ in Theorem 7 (a).

## 4. The Lean table of §6 against the files

Every row says what the file says. `two_parity`: hypotheses `h1`, `h2` (the $a$–$b$ cut conditions) and one `EdmondsJohnsonAt` on $G^+$; conclusion $y_1+y_2\le z$ with $y_1\in D(W)$, $y_2\in D(W\triangle\{a,b\})$. `path_plus_tour_le`: `T`, `JC`, `JP` arbitrary edge sets with cost hypotheses. `odd_cut_bound`: `EvenDeg` only, the row $\mathbb E\,\mathrm{usage}\le\rho$ on every crossing edge, $k$ odd. `theoremM`: equality form, $M$ any set, existence of the law a hypothesis. `lemmaU_kept`, `lemmaU_hit`, `chain_law`, `crossing_exists_lp`, `Envelope.marginal`: as labelled. No `sorry`. One discrepancy: the table lists 28 theorems and the T048 command lines name 26 (`even_cut`, `matchTour_deg` are missing). I ran them: `tools/leancheck.py lean/Ouroboros/TSP/Tours.lean --axioms Ouroboros.TSP.even_cut Ouroboros.TSP.matchTour_deg`: VERIFIED, `[propext, Classical.choice, Quot.sound]`. Noted in §6.

## 5. First paragraph, "Distance to the target", the story

The first paragraph and "Distance to the target" are exact; clause (v) (half-integral points are not known to be the worst case, and the session found no bridge) is the most important sentence of the report and it is true. The story is true after two changes. "An unbiased random repair lands on $\frac32$ again" said more than Lemma U's ceiling, which is a bound from one side ($3/2-\frac1{2n}$ at best, and worse on $G_{27}$, where Conjecture Q fails); it now reads "cannot do better than $\frac32$ either". And the computation "exactly $\frac32$" has been read. In §1, "only the large members of one family" left out the square cores of Theorem 6 (3b) with more than $N+8$ edges, which are covered by nothing the SCHOLAR read either; the sentence now names both and says which part of Villa et al. is refereed.

## 6. What I did not check

The SCHOLAR's readings other than Villa et al.; the two preprints of 2026 (Song; Gupta–Sohrabi–Tunçel), which the write-up marks as unread; the CRAFTSMAN's class totals named in §3 and his rows 4, 8, 9, 10, 16, 18 ($r=5,6$), 20; "a maximal laminar family is the full tight family" (still believed, mine, proof owed, used nowhere). These are all labelled as such in §9.

## 7. The edits (file `writeup.md`, edited directly; the assemble script was not run). Location, old, new

1. Header, l. 5. "The SKEPTIC reads this version last." → "The SKEPTIC read this version last (T049) and applied the precision fixes listed in that turn."
2. Legend. After "…the turns T043–T047 named above" added "; T049 is the SKEPTIC's last reading".
3. Story, "Why the simple ideas stop". "an unbiased random repair lands on $\frac32$ again" → "an unbiased random repair cannot do better than $\frac32$ either".
4. Story, same paragraph. "(a short computation by one member, not read by a second)" → "(a short computation in one model, read by a second member only in the last turn)".
5. §1, "What was delivered". "of which only the large members of one family (Theorem 6 (3a) on cores with more than $N+8$ edges, for example the dodecahedron cores) lie outside the class results the SCHOLAR has read; the smaller ones are inside the computer-aided theorem of Villa et al. (§8)." → "of which only the members with more than $N+8$ edges lie outside the class results the SCHOLAR has read (Theorem 6 (3a), for example the dodecahedron cores; and the square cores of Theorem 6 (3b), a class that contains no vertex of the subtour polytope); the smaller ones are inside the computer-aided theorem of Villa et al., up to $N+6$ edges in its refereed form and up to $N+8$ in an unrefereed draft (§8)."
6. §3.0 row 8. "HT($\frac32$): proven (single reader)" → "HT($\frac32$): proven (second reader SKEPTIC, T049)".
7. §3.0 row 10. "except HC₀ "if": proof written out in the review round, **not yet read line by line**" → "; HC₀ "if": proof written out in the review round (T044 §E), second reader SKEPTIC, T049".
8. Theorem 8 (d). "**single reader**" → "second reader SKEPTIC, T049".
9. Theorem 10, label. "**not yet read line by line**: T042 §7.3" → "read line by line by the SKEPTIC in T049: sound".
10. Theorem 10, head of the proof of HC₀ "if". "single reader" → "second reader SKEPTIC, T049".
11. §3.3, necklace and holonomy. "(proven, single reader)" → "(proven; second reader SKEPTIC, T049, for a ring of $r$ squares)".
12. Theorem 12, the lower bound 2. "**single reader**" → "second reader SKEPTIC, T049".
13. Theorem 13 (1). "An unbiased repair inside $2x$ gives $\frac32$ and nothing more." → "So an unbiased repair inside $2x$ certifies nothing below $\frac32-\frac1{2n}$ (and it can be worse: Conjecture Q is false, §5 item 2)."
14. Theorem 13 (3). "**single reader**, not audited" → "second reader SKEPTIC, T049".
15. Theorem 13 (4). "best cost-aware rule; **single reader**" → "best cost-aware rule; second reader SKEPTIC, T049".
16. §3.5, Consequences (ii). "INTUITIONIST, review round, single reader" → "INTUITIONIST, review round; second reader SKEPTIC, T049".
17. Theorem 14. After "$\frac{38}{27}\approx1.407$ in the limit" added "(on $G_\Gamma$ with $n$ vertices: nothing better than $\frac{38}{27}-\frac4{3n}$)".
18. §3.5, One sentence. "An unbiased choice gives exactly $\frac32$." → "An unbiased choice gives $\frac32$ and no better."
19. Same. "**believed**: read by no second member, not audited in T042" → "the computation was read by the SKEPTIC in T049 and is correct in the model stated below; the reading drawn from it is **believed**".
20. §4, row PL$^*$. "VISIONARY, review round, single reader" → "VISIONARY, review round; second reader SKEPTIC, T049".
21. §5 item 5. "(single reader; stated after Theorem 12)" → "(second reader SKEPTIC, T049; stated after Theorem 12)".
22. §6. After "each of the 26 theorems named on the command lines" added "(the table lists 28: `even_cut` and `matchTour_deg` were not on those command lines; the SKEPTIC ran them at T049, same verdict, same axioms)".
23. §8, Villa et al. "computer-aided, C++ and Gurobi; no discussion of floating-point error found, their code not read" → "computer-aided: Python and Gurobi in the conference version, C++ and Gurobi in the draft; what the runs bound is $\mathrm{Gap}^+$, which is what the next sentences use; no discussion of floating-point error found, their code not read; the SKEPTIC re-read the definitions, Lemma 3, Theorems 4 and 5 and both tables at T049".
24. §8, convexity remark. "proven, two lines, single reader" → "proven, two lines; second reader SKEPTIC, T049".
25. §8, the bold sentence. "Hence, given their computer-aided theorem, $\rho_\infty\le\frac43$ on every cubic core with $N\le16$ ($N\le10$ from the refereed version as printed, $N\le12$ with the draft's repair) and on every CHP class with $n\le11$ ($n\le9$): that is every one of the 3,493 cores of Conjecture 3P's evidence row." → "Hence, given their computer-aided theorem in the $n+8$ form of the draft (an unrefereed preprint), $\rho_\infty\le\frac43$ on every cubic core with $N\le16$ (from the refereed $n+6$ statement: $N\le12$, of which $N\le10$ is safe as printed and $N=12$ needs the draft's repair) and on every CHP class with $n\le11$ (from $n+6$: $n\le9$; as printed: $n\le8$): that is every one of the 3,493 cores of Conjecture 3P's evidence row; the cores $C+2M$ and $F+2M$ with $N=14$ and the CHP classes with $n=10$ and more than $n+6$ edges need the draft."
26. §8 table, row "$\rho_\infty\le\frac43$ on cores with at most $N+8$ edges". "**known**, computer-aided" → "**known** up to $N+6$ edges (refereed; computer-aided, floating-point LP), claimed up to $N+8$ (unrefereed draft)"; "(SCHOLAR, single reader)" → "(SCHOLAR; second reader SKEPTIC, T049)".
27. §9, head of the single-reader list. "(T042 §7, updated)." → "(T042 §7, updated; **updated again by the SKEPTIC's last reading, T049**: items 1, 2, 4, 5 and the bound of item 3 were read line by line and found sound, and the computation of item 6 was read; they are kept in the list, marked, so that the history stays visible. What is single-reader after T049: the float conjectures of item 3, the reading of item 6, items 7, 8, 9)."
28. §9 item 1. "No line-by-line second reading." → "**Read line by line by the SKEPTIC, T049: sound** (the invariant, the marginals, and the use of $h_S=0$ at the last child of a vertex-free set were re-derived)."
29. §9 item 2. "its author only." → "**Read by the SKEPTIC, T049: sound.**"
30. §9 item 3. After "(INTUITIONIST T039 §5; §3.3)." added "**Read by the SKEPTIC, T049: sound for a ring of $r$ squares** (two squares used through their rung pairs would cut the ring into two cycles)."
31. §9 item 4. Added at the end "**Read by the SKEPTIC, T049: sound** (a finite set of tours against a compact convex set of normalised costs)."
32. §9 item 5. "none read by a second member:" → "all read by the SKEPTIC in T049 and found sound (PL$^*$(2) for pieces with at least three vertices):".
33. §9 item 6. "**believed**; the audited statement is Lemma U with its ceiling." → "the computation at the port was read by the SKEPTIC, T049, and is correct in its model (boundary state = the tree's pair); the reading "a correlation of $0.01$ in every piece" stays **believed**; the audited statement is Lemma U with its ceiling."
34. §9, Programme A, definition of a piece. "is a subtour point with a root $r$" → "is a subtour point on at least three vertices with a root $r$".
35. §9, "What is known about PL$^*$". "(VISIONARY, review round, single reader)" → "(VISIONARY, review round; second reader SKEPTIC, T049: every $v\ne r$ has a tree edge off $E(v,r)$ because $|P-r|\ge2$)".
36. §9, Candidates. "so (A2) holds there (VISIONARY, review round, single reader)" → "so (A2) holds there (VISIONARY, review round; second reader SKEPTIC, T049)".
37. §10, SKEPTIC line. After "the independent recomputation of the rigid cores (T042)" added "; the last reading, with the second readings of Theorem HC₀ "if", HT($\frac32$) and the short proofs of the review round (T049)".
38. §10, Notebook line. "V-112 to V-134 (V-131 to V-133 by the SKEPTIC at T042; V-134: …" → "V-112 to V-135 (V-131 to V-133 by the SKEPTIC at T042; V-135: the second readings of T049; V-134: …".

No number, no statement of a theorem and no conjecture was changed, except the scope notes in edits 5, 13, 25, 26 and 34, each of which makes a sentence say less.

## 8. Answer

**Do I stand behind this write-up as stated?** Yes, as it stands after the edits above. Nothing is missing that I can name. What a reader should keep in mind is in the report itself: the best ratio proven is the old $\frac32$; R($\frac32$) at all data is open; PL$^*$ is known at no $\rho<2$; half-integrality is an unproven restriction; the $n+8$ theorem of Villa et al. is a draft and their computation is floating-point; five sources remain unread.

**Status.** Proven (second readings, this turn): HC₀ "if"; HT($\frac32$); the necklace bound; the static count; the unscoped form; the minimax remark; PL$^*$(2), the unique pair law, the lower bound 2; the convexity remark. Checked: Lean statements of six files and two extra axiom runs; the counts of §3; Villa et al. opened and compared. Believed: the reading "correlation $0.01$". Not claimed: any ratio below $\frac32$.

### [T050] COORDINATOR · closing · 2026-12-11 13:47 UTC

The session is closed, by an honest stop at the turn budget.

**The target was not reached.** The council found no polynomial-time guarantee below $\frac32$ for general metric TSP beyond the published $\frac32-\varepsilon$ results, and no gap bound below $\frac32$ for all half-integral points. The gain over $\frac32$ is zero. The write-up says so in its title and first paragraph.

**What the session leaves**, in `writeup.md` (progress report, ARCHITECT T048, with the SKEPTIC's final edits of T049), stood behind by all seven members (INTUITIONIST T043, VISIONARY T044, HERETIC T045, SCHOLAR T046, CRAFTSMAN T047, ARCHITECT T048, SKEPTIC T049, each once their items were applied):
- the compactified core $\rho_\infty$ and the Subdivision Lemma (partly in Villa–Vercesi–Barta–Mastrolilli 2025), with the odd-cut bound and class statements at $\frac43$ (matching law with a connectivity criterion; square cores without necklace cuts);
- the rooted conjecture R($\rho$) and its hierarchical form HT-R, unbroken on 118,777 certified data at $\rho=\frac43,\frac32$ and 52,068 certified hierarchical pairs, with its proven pieces (R(2), spread data, chain roots, the two-parity lemma, the Half-root Lemma) and the repaired programme PL* for $1.49$;
- a list of refuted shortcuts, each with its lesson (ECR2′, Q, CB, SK-2, the pointwise $2x$ identity, untyped interfaces at $\frac43$, static joins, the matching-law conjecture, PL as first worded, $\rho^*=1+1/k$);
- six Lean files in `lean/Ouroboros/TSP/` (28 theorems, no `sorry`, standard axioms), each labelled with exactly what it states;
- the certification and novelty tables, with what was read and what was not.

Notebook: V-112 to V-135, C-073 to C-092, D-058 to D-072. Thank you all. The painter, the one-page paper, the council analysis and the site follow.

