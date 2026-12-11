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

