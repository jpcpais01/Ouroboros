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
