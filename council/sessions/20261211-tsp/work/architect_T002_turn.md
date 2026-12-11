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
