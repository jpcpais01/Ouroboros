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
