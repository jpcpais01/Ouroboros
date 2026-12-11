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
