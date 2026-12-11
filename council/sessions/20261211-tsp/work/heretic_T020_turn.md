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
