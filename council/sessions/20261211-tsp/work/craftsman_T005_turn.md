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
