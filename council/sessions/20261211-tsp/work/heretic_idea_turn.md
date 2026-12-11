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
