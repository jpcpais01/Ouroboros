# An attempt at metric TSP below $\frac32$ (target not reached): the compactified core, the rooted form, and where Christofides–Wolsey loses

*Council Ouroboros, session `20261211-tsp`. **Progress report, final version** (ARCHITECT, T048), after the SKEPTIC's
closing audit (T042) and the stand-behind reviews of the INTUITIONIST (T043), the VISIONARY (T044), the HERETIC
(T045), the SCHOLAR (T046) and the CRAFTSMAN (T047). The SKEPTIC read this version last (T049) and applied the precision fixes listed in that turn.*

**The target was not reached.** The council did not find a polynomial-time algorithm for general metric TSP with a
proven ratio below $\frac32$ beyond what is known (Karlin–Klein–Oveis Gharan, $\frac32-\varepsilon$ with
$\varepsilon>10^{-36}$; Gurvits–Klein–Leake raised the constant to $2.18\cdot10^{-34}$), and it did not prove any
integrality-gap bound below $\frac32$ for general metrics or for all half-integral points. **Nothing in this report
improves a published approximation ratio.** What the report contains is a set of exact structural statements about
where the Christofides–Wolsey analysis loses, a few class statements at $\frac43$ for particular families of LP
solutions, a rooted conjecture that survived every certified test, a list of refuted shortcuts, and six Lean files.

*Every claim carries one label:*
- ***Lean**: compiled in `lean/Ouroboros/TSP/`, no `sorry`, standard axioms (`propext`, `Classical.choice`,
  `Quot.sound`). Re-run for this version (T048): `lake build Ouroboros.TSP`, "Build completed successfully", and
  `tools/leancheck.py --axioms` with qualified names on the main theorems of all six files, verdict VERIFIED six
  times (§6). A Lean label covers exactly the statement in the table of §6, hypotheses included;*
- ***proven (second reader X, Tnn)**: a complete paper proof that a member other than its author read line by line
  in the named turn. "Review round" means the turns T043–T047 named above; T049 is the SKEPTIC's last reading;*
- ***proven (single reader)**: a complete paper proof that only its author has read. The list of what is still in
  this state is printed in §9. (The draft of this report carried the label "audit pending T041"; that audit is the
  SKEPTIC's turn **T042**, files `work/skeptic_T041_*`, and every such label has been replaced by its verdict.)*
- ***checked**: a computation, with the script named; "exact" means integer enumeration or rational primal and dual
  certificates, "float" means a floating-point LP over an exact enumeration;*
- ***believed** or **hoped**; **known** marks a statement found in the literature by the SCHOLAR.*

*Paths are relative to `council/sessions/20261211-tsp/` unless they start with `lean/` or `notebook/`. "Tnn" is a
turn of `transcript.md`. Scripts named `x_Tnn_*` were sometimes written before the turn number was known; the name
on disk is the one given here.*

---

## The story in plain words

A salesman must visit a list of cities and come home, and wants the shortest round trip. Finding the best trip
exactly is believed to be out of reach for large lists, so the question is how close a fast method can provably
get. In 1976 Christofides (and independently Serdyukov) gave a method that is never worse than one and a half times
the best trip: build the cheapest network that connects all cities (a tree), then add the cheapest set of extra
roads that repairs the cities where an odd number of roads meet. For 44 years nobody could beat the factor
$1.5$ for general distances. In 2020 Karlin, Klein and Oveis Gharan beat it, by an amount whose first non-zero digit
is in the 36th decimal place (since improved to the 34th). João asked the council to try for $1.49$.

**We did not get $1.49$, or any improvement on what is published.** The best factor proved by anything in this
report is the old $1.5$. Here is what we did and found.

**The yardstick.** All these proofs compare the trip to a "fractional trip": a way of using each road a fraction of
a time so that every city is entered and left once on average and no group of cities is cut off. The cases believed
to be the hardest, and the ones we studied most, are fractional trips made of roads used fully and roads used half.
The $1.5$ comes from a simple recipe: the tree costs at most one fractional trip, and half a fractional trip always
pays for the repair.

**Stretching the full roads.** Our first tool is to replace every fully used road by a very long chain of short
roads. On a long chain a trip has only three choices: walk it once, walk it twice, or leave a hole in it, and a
hole costs as much as walking twice (each side of the hole is walked out and back). This turns a family of
infinitely many maps into one finite puzzle on the small map we started from. We proved that the puzzle has the same
worst case as the original question on every family closed under stretching. This reduction is not ours alone:
Villa, Vercesi, Barta and Mastrolilli published it in 2025–26 in a one-sided form and used it, with a computer, to
prove $\frac43$ for the basic fractional trips (the corner points of the yardstick) that use at most six more roads
than there are cities (eight in a later draft). We found their paper only in the closing review. What we add is the
exact value of the puzzle.

**Where the number $\frac43$ comes from.** The conjectured truth is $\frac43$, not $\frac32$. In the stretched puzzle
we can say exactly why $\frac43$ appears: when two regions are joined by three chains, a round trip must cross an
even number of times, so one chain in three is walked twice or broken: the trip pays for four chains where the
fractional trip pays for three. That is a parity fact and it is checked in Lean. This is the classical example
behind the lower bound $\frac43$, long known; what Lean checks is that lower bound, not an upper bound. If one
forgets that the trip must be in one piece, parity is the whole story: the answer is exactly $1+\frac1k$ for the
smallest odd number $k$ of chains joining two regions. Connectedness adds a second, slower mechanism: a ring of
squares, which a trip may leave open at one link at most, however long the ring. We proved that the answer there is
at least a number that climbs towards $\frac43$ as the ring gets longer. For rings of up to six squares we computed
the answer, and it is exactly that number, below $\frac43$; that this continues for longer rings is conjectured.

**What we could prove at $\frac43$.** For some families of fractional trips we proved the bound $\frac43$, for all
their stretchings at once. The method is about fifteen years old (Schalekamp, Williamson and van Zuylen: choose a
perfect matching at random, each road with probability one third); what we added is the exact condition under which
the result is in one piece, and one family that this covers by hand; for its small members the computer-aided
theorem just mentioned already gives $\frac43$. In a second family (squares joined by full roads, with no necklace)
we proved $\frac43$ with a trip that walks no road twice; we then proved that this family contains none of the
corner points of the yardstick. So it shows where the difficulty sits for such maps, in the necklaces, and nothing
about what happens there.

**A statement that survived everything.** We formulated a stronger conjecture with a "refund": pick any city, and
remove from the budget a fixed share of the roads at that city; a trip within the reduced budget should still
exist. If true at $\frac43$ it gives the $\frac43$ conjecture, and it was designed with a piece-by-piece proof in
mind: the refund describes, on average, through which roads the rest of the map enters a piece. We did not find that
proof. Averages are not enough: two pieces must agree on the whole pattern of crossings between them, and the rule
for that is the missing lemma below. The statement passed about 145,000 exact tests on small maps of at most 15
cities (about 119,000 at the two levels $\frac43$ and $\frac32$, the rest at three other levels, one of them $1.49$).
A stricter version passed 52,068 more, and every one of those certificates was checked again by a second program
(written by the same member; a second member read that program and checked that no test was missing). We proved the
statement only at the level of Christofides ($\frac32$), and only for refunds that are spread out or for cities on a
chain; for a concentrated refund we have it only with the factor 2. At $\frac43$ the statement is stronger than the
$\frac43$ conjecture: it also contains the corresponding open conjecture for trips with two fixed ends.

**Why the simple ideas stop at $1.5$.** The tree already enters every group of cities. A repair is owed only at the
groups this particular tree enters an odd number of times, yet the classical budget, half a fractional trip, pays
one extra crossing for every group, needed or not: that is the lost half. To gain, the repair must be heavy exactly
where the tree at hand is odd and light where it is even. We proved the exact form of this (groups the tree crosses
an even number of times cost nothing), that a repair plan which does not look at the tree cannot go below
$\frac32$, and that an unbiased random repair cannot do better than $\frac32$ either (up to a term that vanishes on large maps).
A rule for joining two pieces of the map that does not know how the inside of a piece is wired costs at least
$\frac43$, and on the pieces we tested one that does not know where the outside leads costs $2$. In the simplest
piece, when the random choices on the two sides of a border are independent, the count comes out at exactly
$\frac32$ (a short computation in one model, read by a second member only in the last turn). In the one local configuration we analysed (a
cut of four half-used roads), $1.49$ needs the choices on the two sides to be correlated by one part in a hundred,
in the right direction. This restates the difficulty; it does not measure our distance from the goal. For
comparison, the best published analysis for half-used roads gains $0.0022$ and the best for general distances gains
about $10^{-34}$. We constructed no rule with this correlation, on any family. Many of our own conjectures were
refuted by explicit small maps (§5 lists them), and each refutation says what the right statement must remember.

**Where this leaves the problem.** The next attempt has a precisely stated form of what is missing (a rule for what
a piece may promise its neighbours, called PL$^*$ below). It is a restatement and not a reduction: its first wording
was false, the repaired form is proven to imply the goal, and whether it holds at $1.49$ is exactly as open as the
goal. There is a list of what the rule must know, and a second proposal, not yet tested once, that goes the other
way: stop improving the trip and improve the yardstick instead.

---

## 1. The target, precisely, and where it stands

**Problem** (`problem.md`). Given a metric $c$ on $n$ points, the subtour (Held–Karp) LP is
$\min c^\top x$ subject to $x(\delta(v))=2$, $x(\delta(S))\ge2$, $x\ge0$. Christofides–Serdyukov and
Wolsey / Shmoys–Williamson: a tour of cost $\le\frac32\,\mathrm{LP}$.

**Frontier on 2026-12-11** (checked by the SCHOLAR, T002, T010, and again in the review round): $\frac32-\varepsilon$
for the algorithm and for the integrality gap, $\varepsilon>10^{-36}$ (KKO 2007.01409, 2105.10043), improved to
$2.18\cdot10^{-34}$ (Gurvits–Klein–Leake 2311.09072); an unrefereed preprint of September 2026 (Song, arXiv
2609.34600) claims $2.79\cdot10^{-18}$, proofs not read by us. Half-integral points: $1.49776$ (Klein–Taziki
2507.17999, max entropy), before that $1.49842$ (Gupta et al. 2111.09290v2). Max entropy cannot go below $\frac{11}8$
(Jin–Klein–Williamson 2311.01950). Graphic metrics: $\frac75$ (Sebő–Vygen), and a preprint of November 2026 claims
$\frac{89}{64}$ (Gupta–Sohrabi–Tunçel 2611.13585, proofs not read). Class results at $\frac43$: triangle points
(Boyd–Carr, second-hand), half-integral cycle-cut instances (Jin–Klein–Williamson 2211.04639), and every vertex with
at most $n+6$ support edges (Villa–Vercesi–Barta–Mastrolilli, IPCO 2026, computer-aided; $n+8$ in their journal
draft). The gap is at least $\frac43$ and conjectured equal to $\frac43$.

**Target**: ratio or gap $\le1.49$ for general metrics. **Not reached, and no intermediate ratio was proven**:
not for general metrics, not for all half-integral points, not for graphic metrics.

**Distance to the target.**
(i) *General metrics.* The best ratio proven by anything in this report is $\frac32$ (Wolsey 1980, re-derived). The
gain is $\varepsilon=0$; the published gain is about $2\cdot10^{-34}$ ($10^{-36}$ in KKO); the target is $10^{-2}$.
(ii) *All half-integral points.* Nothing below $\frac32$ is proven here; the published value is $1.4978$.
(iii) The rooted statement R($\rho$), on which Programmes A and B of §9 rest, is proven at every datum only for
$\rho=2$; at $\rho=\frac32$ only for spread data and chain roots. R($\frac32$) at all data, which would only re-prove
Wolsey's bound in rooted form, is open.
(iv) Every route below $\frac32$ named in §9 rests on a statement labelled *hoped*. None of these statements is
proven beyond finite lists of instances and trivial pieces (chains). The Piece Lemma was false as first worded
(T042). The 4-port rule $K^{(4)}$, the NB reduction and all cubic and square cores are defined for half-integral
points only.
(v) Whether half-integral points are the worst case for the gap is a conjecture (Schalekamp–Williamson–van Zuylen,
`problem.md`). So even a complete proof of $\frac43$ or of $1.49$ on all half-integral cores would not give the
target for general metrics. The session found no bridge. For half-integral $x$ every cut weight is an integer
($x(\delta(S))=2|S|-2x(E(S))$), so a cut that is not tight has weight at least 3. A general piece can have cuts of
weight $2+\eta$ for arbitrarily small $\eta$, which the decomposition along tight sets does not see, and this is
where the known proofs for general metrics work (HERETIC T014 §5; ARCHITECT T009; VISIONARY T037, "Base cases").

**What was delivered** (in the order of the fallback list of `problem.md`): item 4, structural statements on where
$\frac32$ is lost (§3.5, §5); item 5, certified computations (§7); item 6, Lean pieces of the backbone (§6), among
them Wolsey's lemma in a two-terminal form, conditional on the Edmonds–Johnson theorem as a named hypothesis;
towards item 2, bounds of $\frac43$ at particular families of half-integral LP solutions (§3.2), of which only the
members with more than $N+8$ edges lie outside the class results the SCHOLAR has read (Theorem 6 (3a), for example
the dodecahedron cores; and the square cores of Theorem 6 (3b), a class that contains no vertex of the subtour
polytope); the smaller ones are inside the computer-aided theorem of Villa et al., up to $N+6$ edges in its
refereed form and up to $N+8$ in an unrefereed draft (§8).

---

## 2. Setting and notation

Throughout, $x$ is a *subtour point*: a feasible solution of the LP above on a vertex set $V$; $\mathrm{supp}(x)$ is its
support graph. A set $S$ is *tight* if $x(\delta(S))=2$. Subtour points are read on multigraphs: parallel edges are
allowed (contractions of tight sets create them).

- **Tours.** A *tour* of $x$ is a connected spanning multigraph with all degrees even whose edges lie in
  $\mathrm{supp}(x)$; an edge may be used twice (never more: two copies can be removed). For a metric cost a tour
  shortcuts to a Hamiltonian cycle of no greater cost. A *law* is a probability distribution on tours.
- **Pointwise values.** $\rho_{CV}(x)$ is the least $\rho$ such that $\rho x$ dominates the mean of a law on tours
  (the Carr–Vempala edge form). $\rho_T(x)$ is the largest ratio $\mathrm{OPT}(c)/c^\top x$ over costs for which $x$ is
  LP-optimal (equivalently the crossing form, Proposition X of §3.1). $\rho_T\le\rho_{CV}$, and the integrality gap is
  $\sup_x\rho_T(x)$.
- **Cores and chains.** A *core* is a pair $(x,D)$, $D$ a set of 1-edges of $x$ ("chains"). The subdivision
  $x^{(\ell)}$ replaces each $e\in D$ by a path of $\ell_e\ge1$ edges of weight 1. A *cubic core* is $H=F+M$: a
  bridgeless cubic multigraph, $x=1$ on a perfect matching $M=D$ and $\frac12$ on the 2-factor $F$. $C+2M$ denotes a
  cubic core whose $F$ is one Hamiltonian cycle $C$ on $N$ vertices. A *square core* has $F$ a union of 4-cycles.
  $E(a,b,c)$ is the envelope: two $\frac12$-triangles joined by three 1-paths with $a,b,c$ inner vertices.
- **Limit value.** $\rho_\infty(x,D)$ is the value of the finite LP of Theorem 3 with all $\ell_e=\infty$: a law on core
  tours with $\mathbb E\,\mathrm{mult}_f\le\rho x_f$ off $D$ and $\mathbb E[\mathrm{usage}_e]\le\rho$ on $D$, where a chain
  has usage 1 if single, 2 if doubled, 2 if omitted.
- **Root data.** $(x,u,d)$ with $u\in V$, $0\le d\le x|_{\delta(u)}$, $d(\delta(u))=\mu$. **R($\rho$)**: for every
  datum with $\mu=2-\frac2\rho$, the vector $\rho(x-d)$ dominates the mean of a law on tours. By LP duality this is the
  *rebate form* $\mathrm{OPT}(c)\le\rho\,(c\cdot x-c\cdot d)$ for all $c\ge0$ (VISIONARY T015, SKEPTIC T018).
  $\mu=\frac12$ at $\rho=\frac43$, $\frac23$ at $\frac32$, $0.6577$ at $1.49$. A datum is *extreme* if $d$ is a vertex of
  its polytope.
- **Hierarchical tours.** A tour $F$ is *hierarchical w.r.t. $u$* if $F[S]$ is connected for every tight $S\not\ni u$.
  $\rho_H(x,u)$ is $\rho_{CV}$ restricted to such tours; **HT($\rho$)** says $\rho_H\le\rho$ everywhere;
  **HT-R($\rho$)** is R($\rho$) with hierarchical tours.
- **Joins.** For $W\subseteq V$ even, a $W$-join is an edge set with odd degree exactly on $W$; $D(W)$ is the dominant
  of their convex hull. *Edmonds–Johnson*: $y\in D(W)$ iff $y\ge0$ and $y(\delta(S))\ge1$ for every $S$ with $|S\cap W|$
  odd. It is used as a cited theorem on paper and as a named hypothesis in Lean.
- **Removal form** (INTUITIONIST T008, HERETIC T006). For half-integral $x$, $G=2x$ is a 4-regular 4-edge-connected
  multigraph and its tight sets are the 4-cuts. An even subgraph $R$ with $G-R$ connected is *removable*; $G-R$ is a
  tour that crosses a 4-cut twice if $R$ meets it and four times if not. $p^*(G)$ is the largest $p$ such that some
  law on removable $R$ meets every 4-cut with probability $\ge p$; then $\rho_T(x)\le2-p^*(G)$. **H($p$)**:
  $p^*\ge p$ for every such $G$; $\frac12,\ 0.51,\ \frac23$ correspond to $\frac32,\ 1.49,\ \frac43$. H($p$) is
  not proven in general for any constant $p>0$ (only on classes, e.g. Theorem 6); equality $p^*=2-\rho_T$ fails
  pointwise (§5, item 4).
- **CHP.** The lists of vertices of the subtour polytope, one per isomorphism class, of Cook–Hougardy–Petrich
  (arXiv 2603.12995, read by the SCHOLAR, T010; data doi 10.60507/FK2/JK95PC): 13, 56, 462, 4,973, 68,342 classes
  for $n=8,\dots,12$. The files are not in the repository; the HT-R certificate files contain their 531 instances
  with $n\le10$ in full, the runs of §7 rows 3, 4, 7, 8 need the download.

---

## 3. Results

### 3.0 Summary

| # | statement | label |
|---|---|---|
| 1 | Two-parity lemma: the $s$–$t$ form of Wolsey's lemma, with converse; $c(P)+c(C)\le3\,\mathrm{LP}_{path}$ | "only if": **Lean**, conditional on one instance of Edmonds–Johnson (on $G^+$); both directions and Corollary 1′: proven (second reader SKEPTIC, T042); cost form checked exactly on 750 instances |
| 2 | Half-root Lemma: exact join condition at a root of degree 2; Corollary 2′ (tree form of R) | proven (second reader SKEPTIC, T042); checked (float) on 468 data |
| 3 | Subdivision Lemma, $\rho_\infty$, monotonicity | proven (second reader SKEPTIC, T024, T035); **partially known** (Villa et al., found in the review round) |
| 4 | Odd-Cut Lemma $\rho_\infty\ge1+\frac1k$ | **Lean** (for a cut consisting of $k$ chains); hierarchical form: proven (second reader SKEPTIC, T042) |
| 5 | Parity Theorem: without connectivity the value is exactly $1+\frac1k$ | proven (second reader HERETIC, T034); checked exactly 60/60 |
| 6 | Theorem M (matching law) with two sufficient conditions | (1), (2) in the equality form: **Lean**; all parts proven (second reader SKEPTIC, T035); construction **known** |
| 7 | Necklaces: lower bound for all $r$; square parity lemma and vertex criterion | proven (second reader SKEPTIC, T042); values checked exactly for $r\le6$ |
| 8 | Rooted form: R(2), spread R($\frac32$), chain roots | proven (second reader SKEPTIC, T018, T029, T042); HT($\frac32$): proven (second reader SKEPTIC, T049) |
| 9 | Gluing Lemma for hierarchical tours; hierarchy $\ge$ compactification | Gluing: proven (second reader SKEPTIC, T029); the inequality: proven (SKEPTIC T029, in full T042 §6; second reader VISIONARY, review round) |
| 10 | Cycle-cut normal form, Theorem HC, Theorem HC₀ (with (Max)), Lemma Fr | proven (second reader SKEPTIC, T035); HC₀ "if": proof written out in the review round (T044 §E), second reader SKEPTIC, T049 |
| 11 | Lemma G3 and Theorem D at a 3-chain cut | proven (second reader SKEPTIC, T042) |
| 12 | Three-pairings lemma | proven (second reader SKEPTIC, T042), as a lower bound |
| 13 | Structural lemmas on where $\frac32$ is lost | proven (second reader SKEPTIC, T013–T029), two of them **Lean** |
| 14 | Lemma N, NB reduction (half-integral only), Theorem T (ceiling $\frac{38}{27}$ of the edge form) | proven (second reader SKEPTIC, T042) |

Known results re-proved on the way: Proposition X (crossing form) and Theorem E (the envelope value); see §3.1, §3.2.

### 3.1 The classical backbone, in the form used

**Proposition X (crossing form; known).** $\rho_T(x)\le\rho$ iff for every non-negative weighting $y$ of tight cuts
there is a law on tours with $\mathbb E\sum_Sy_S|F\cap\delta(S)|\le2\rho\sum_Sy_S$; one may restrict to laminar
families. *Proven* (VISIONARY T003, INTUITIONIST T008, CRAFTSMAN T005; second reader SKEPTIC T013, T029, who notes
that metric costs need the parsimonious property). Known: Klein–Taziki Lemma 3.5, Goemans 1995, Carr–Vempala
(SCHOLAR T010). The accounting step is **Lean** (`Crossing.lean`).

**Theorem 1 (two-parity lemma; HERETIC T031).** Let $s\ne t$ and $z\ge0$. Call $z$ *$s$–$t$ feasible* if
$z(\delta(S))\ge1$ when $S$ contains exactly one of $s,t$ and $z(\delta(S))\ge2$ for all other $\emptyset\ne S\subsetneq V$.
Then $z$ is $s$–$t$ feasible iff $z\in D(W)+D(W\triangle\{s,t\})$ for every even $W$.

*Proof.* "Only if". Add a vertex $a$ with edges $as$, $at$, put $y=\frac z2$ on $E$ and $\frac12$ on the two new
edges, $W^+=(W\triangle\{t\})\cup\{a\}$. Every cut has $y$-weight $\ge1$ (four cases according to the side without $a$:
no terminal $\frac12\cdot2$; one terminal $\frac12+\frac12$; all of $V$: $\frac12+\frac12$; both terminals, not all:
$\ge1+1$). By Edmonds–Johnson $y$ dominates a convex combination of $W^+$-joins. Each uses exactly one new edge, and
each new edge has weight $\frac12$, so the two kinds have total weight exactly $\frac12$ each; removing the new edge
leaves a $W$-join or a $(W\triangle\{s,t\})$-join. "If". For $S$ containing exactly $s$ take $W=\{s,v\}$, $v\notin S$;
for $S$ containing neither take $W=\{u,v\}$ with $u\in S\not\ni v$: $S$ is odd for both parities. $\square$

For $s=t$ this is Wolsey's lemma ($\frac z2\in D(W)$ iff $z(\delta(S))\ge2$) with its converse.
*Label.* "Only if": **Lean** (`TwoParity.lean`, `two_parity`), conditional on one instance of Edmonds–Johnson (on the
extended graph $G^+$: the hypothesis `EdmondsJohnsonAt`, not proved in Lean). Both directions: proven (second reader
SKEPTIC, T042, who re-derived the four cut cases, the parity bookkeeping and the exact $\frac12$–$\frac12$ split).
Checked exactly by the CRAFTSMAN
with independent code (T040 row 15; `work/craftsman_T034_twoparity.py`, `.out`): 750 instances, $n=5,6,7$, every even
$W$, 276,320 triples $(z,c,W)$ (one $z$ per instance, the optimal path-LP point, against ten costs each: a test of the
cost form $\min J_W+\min J_{W\triangle\{s,t\}}\le c\cdot z$, not of membership itself), maximum ratio exactly 1, attained 35,952 times; "if": 750 of 750 infeasible points
refuted.

**Corollary 1′ (HERETIC T031).** For a metric $c$, one minimum spanning tree $T$, the Christofides tour
$C=T+J_{\mathrm{odd}(T)}$ and the Hoogeveen path $P=T+J_{\mathrm{odd}(T)\triangle\{s,t\}}$ satisfy
$c(P)+c(C)\le3\,\mathrm{LP}_{path}(c;s,t)$. *Proof:* $c(T)\le c\cdot z$ (an $s$–$t$ feasible $z$ dominates a point of the
spanning-tree polytope) and Theorem 1 with $W=\mathrm{odd}(T)$. *Label:* proven (second reader SKEPTIC, T042); the accounting
inequality is **Lean** (`path_plus_tour_le`: $W$, $T$, $J_C$, $J_P$ are arbitrary sets with the stated cost
hypotheses; that $T$ is a tree, $W=\mathrm{odd}(T)$, tourhood and shortcutting are not formalized);
checked exactly on the same 750 instances (maximum exactly 3, 30 equalities). Novelty: apparently new, small
(sharpens An–Kleinberg–Shmoys Lemmas 15–16; the Traub–Vygen book was not opened).

**Theorem 2 (Half-root Lemma; INTUITIONIST T039).** Let $u$ be a root, $V'=V-u$, $T$ a spanning tree of $V'$,
$y\ge0$ on $E(V')$ and $W\ge0$ on $\delta(u)$ with $W(\delta(u))=2$. Then $(y,W)$ dominates on $E(V')$, and equals on
$\delta(u)$, a convex combination of $\chi^J+\chi^{us}+\chi^{ut}$ with $T+\{us,ut\}+J$ a tour, iff
$$y(\delta(S))+W(E(u,S))\ \ge\ 1\qquad\text{for every }S\subset V'\text{ with }|\delta_T(S)|\text{ odd}.\tag{$*$}$$

*Proof.* "If": split $u$ into $u_1,u_2$, each joined to every neighbour $a$ with weight $\frac12W_{ua}$, and ask for
joins odd on $\mathrm{odd}(T)\cup\{u_1,u_2\}$. A cut containing exactly one $u_i$ has weight $y(\delta(S))+1$; a cut
containing none or both is odd iff $S$ is $T$-odd and has weight $y(\delta(S))+W(E(u,S))$ or the same for the
complement, which is $(*)$. Edmonds–Johnson; each join has exactly one edge at each $u_i$ (the degree there is odd and its mean is at most
$\frac12W(\delta(u))=1$), and every edge at $u_i$ has probability exactly $\frac12W$. Identify $u_1,u_2$ and use that a tour with root degree 2 is $T+\{us,ut\}+J$ (Lemma TEJ, §3.5). "Only if":
for $T$-odd $S$ the join crosses $\delta(S)$ whenever $s,t$ are on one side, and
$\Pr[s,t\text{ separated}]\le W(E(u,S))$. $\square$

So there is **no condition at all on cuts that the tree crosses an even number of times**, and a discount at cuts
that separate usable neighbours of the root. (The first half is standard, Edmonds–Johnson as used by KKO; the
discount at the root is the content.) *Label:* proven (second reader SKEPTIC, T042, both directions). Checked (float):
the LP of the lemma equals the tour LP with root degree 2 to $10^{-14}$ on 468 data (26 + 20 small, 422 extreme data
of the 13 CHP classes with $n=8$; `work/intuitionist_T034_lemmaG.py`). Consequences are in §3.3 and §3.5.

**Corollary 2′ (tree form of R).** Let $b\ge0$ with $b(\delta(u))=2$. Then $b$ dominates the mean of a law on tours
iff there are a law on spanning trees $T$ of $V'$ and pairs $(y^T,W^T)$ with $W^T(\delta(u))=2$, each satisfying
$(*)$, such that $\mathbb E[\chi^T+y^T]\le b$ on $E(V')$ and $\mathbb E[W^T]=b$ on $\delta(u)$. R($\rho$) at $(x,u,d)$
is the case $b=\rho(x-d)$. *Proof.* $b(\delta(u))=2$ forces $\deg_F(u)=2$ in every tour of the law; a connected even
multigraph has no bridge, so $F-u$ is connected and $F=T+\{us,ut\}+J$; apply Theorem 2 tree by tree. $\square$
(INTUITIONIST T039; the two sentences of the proof are the SKEPTIC's, T042. *Label:* proven, second reader SKEPTIC,
T042.)

### 3.2 Compactification

**Theorem 3 (Subdivision Lemma; ARCHITECT T017).** For a core $(x,D)$ and lengths $\ell$, $\rho_{CV}(x^{(\ell)})$ is the
value of the LP on the core: minimise $\rho$ over laws on core tours with $\mathbb E\,\mathrm{mult}_f\le\rho x_f$ for
$f\notin D$ and
$$\mathbb E\,\mathrm{mult}_e+2\big(1-\tfrac1{\ell_e}\big)\Pr[\mathrm{mult}_e=0]\ \le\ \rho\qquad(e\in D).$$

*Proof.* Inner vertices of a 1-path have degree 2 in the support, so the multiplicities along the path have one
parity: all 1, or each 0 or 2; connectivity allows at most one 0. A path is single, doubled, or doubled with one edge
omitted. The last state induces $\mathrm{mult}_e=0$ in the core, the two halves hanging on the ends of $e$; averaging
over the position of the hole (which changes nothing else) gives each path edge mean multiplicity $2(1-\frac1{\ell_e})$.
Conversely a core law lifts. $\square$ *Label:* proven (second reader SKEPTIC, T024).

**Proposition Mono (INTUITIONIST T032).** $\rho_{CV}=\rho_1\le\rho_\ell\le\rho_\infty$, and on a class of points closed
under subdivision $\sup\rho_\infty=\sup\rho_{CV}$. *Label:* proven (second reader SKEPTIC, T035). Consequence, used as
a planning fact: "$\rho_\infty\le\frac43$ on all half-integral cores" **is** the half-integral four-thirds conjecture
in Carr–Vempala form (Boyd–Sebő Theorem 9, read by the SCHOLAR, T036), which is open.

*Partially known* (SCHOLAR, review round, T046): Villa–Vercesi–Barta–Mastrolilli, arXiv 2507.07003v3, Lemma 3 (one
subdivision step does not decrease $\rho_{CV}$) and §5.2, Theorem 4 (a law on the core lifts to every subdivision,
the hole averaged over its positions, with constant $2\mu(W_0)+\mu(W_1)+2\mu(W_2)$ on a chain). Ours beyond theirs:
the exact LP with equality, the coefficient $2(1-\frac1\ell)$ at finite length, cores that are not vertices, and
$\sup\rho_\infty=\sup\rho_{CV}$ on a class. The council found their paper only in the closing review (§8).

**Theorem 4 (Odd-Cut Lemma; SKEPTIC T024 and CRAFTSMAN T026 independently).** If a vertex set of the core is left by
exactly $k$ support edges, all chains, $k$ odd, then $\rho_\infty\ge1+\frac1k$.

*Proof.* A tour crosses the cut an even number of times. With $k$ odd the chains cannot all be single, so the total
usage on the cut is at least $(k-1)+2$. A law with mean usage $\le\rho$ on each chain gives $k+1\le\rho k$. $\square$
*Label:* **Lean** (`Tours.lean`: `odd_cut_usage`, `odd_cut_bound`; what is stated is the lemma for a cut consisting
of $k$ chains, each with the row $\mathbb E\,\mathrm{usage}\le\rho$; parity only). Partially known: Goemans 1995 Theorem 6;
Haddadan–Newman §6 for $k=3$ (SCHOLAR T036).

**Theorem 4H (hierarchical odd-cut; CRAFTSMAN T033).** If the support edges of $\delta(S)$ split into $k$ bundles
$E(A_i,B_i)$, $k$ odd, $A_i\subseteq S$, $B_i\subseteq V\setminus S$ tight, $x(E(A_i,B_i))=1$, $u\notin A_i\cup B_i$, then
$\rho_H(x,u)\ge1+\frac1k$. *Proof:* $A_i\cup B_i$ is tight, so a hierarchical tour uses every bundle; parity as above.
*Label:* proven (second reader SKEPTIC, T042).

**Theorem 5 (Parity Theorem; CRAFTSMAN T033).** On a cubic core, let $\rho_{par}$ be the least $\rho$ such that
$\rho x$ dominates a law on spanning even multigraphs (connectivity dropped) in which every chain is single or
doubled. Then $\rho_{par}=1+\frac1k$, $k$ the least odd number of chains leaving a union of cycles of $F$ ($\rho_{par}=1$
if there is none).

*Proof.* Lower bound: Theorem 4 uses parity only. Upper bound: in the quotient (one vertex per cycle of $F$, edges
$M$) the set $T$ of odd cycles is such that a union of cycles is $T$-odd iff it is left by an odd number of chains;
so $\frac1k\mathbf 1_M$ dominates a combination of $T$-joins $N\subseteq M$ (Edmonds–Johnson). Double $N$; on each
cycle the single chain ends cut it into an even number of arcs; take alternate arcs, each choice with probability
$\frac12$. $\square$ *Label:* proven (second reader HERETIC, T034, one wording repair); checked exactly on 60 of 60 cubic
cores with $N\le10$ (`work/craftsman_T027_parity.py`). Partially known: the bound $\frac43$ and the objects are
Schalekamp–Williamson–van Zuylen's Theorem 3.2; the pointwise value was not found (SCHOLAR T036).

So $\frac43$ is the parity value of a 3-cut of chains, and $\rho^*=1+\frac1k$ is exactly what remains when connectivity
is forgotten. With connectivity the value can be larger (§5, item 9).

**Proposition ES** (INTUITIONIST T032; second reader SKEPTIC T035; **known**/folklore). Every bridgeless multigraph has
a law on even subgraphs with every edge at probability $\ge\frac23$; so for costs that vanish on the $\frac12$-edges
the limit LP holds at $\frac43$ on every half-integral core.

**Theorem 6 (Theorem M, the matching law; ARCHITECT T027, inequality form SKEPTIC T035).** Let $H=F+M$ be a cubic
core. For a perfect matching $N$ of $H$ put $F_N=(M\setminus N)+2(M\cap N)+(F\setminus N)$.
1. $F_N$ is an even spanning multigraph of $\mathrm{supp}(x)$ with degrees 2 or 4, and it is a tour iff
   $H-(N\cap F)$ is connected ("$N$ is good").
2. If a law on good $N$ has $\Pr[e\in N]\le\rho-1$ on $M$ and $\Pr[f\in N]\ge1-\frac\rho2$ on $F$, then
   $\rho_\infty(H,M)\le\rho$, hence $\rho_{CV}(x^{(\ell)})\le\rho$ for every subdivision. With all marginals $\frac13$:
   $\mathbb E\chi^{F_N}=\frac43x$ exactly and no chain is omitted.
3. **Two sufficient conditions for $\rho_\infty\le\frac43$.**
   (a) *No edge cut of $H$ is a matching contained in $F$.* Then every $N$ is good and Edmonds' theorem gives the
   $\frac13$ law.
   (b) *(Theorem K; INTUITIONIST T032.) $H$ is a square core with (H3): no set $S$ whose boundary consists of the
   opposite-edge pairs of exactly two squares.* Then for every $c\ge0$ there is a Hamiltonian cycle through all
   1-edges of cost $\le c(M)+\frac13\sum_K\min+\frac23\sum_K\max$ (over the two matchings of each square $K$); this is
   the case $N\subseteq F$ of part 2, with marginal 0 on $M$ and in $[\frac13,\frac23]$ on $F$. If also no three-square
   necklace cut exists, $x$ is a convex combination of Hamiltonian cycles. (Corollary K′ of T032, "a square vertex
   has a necklace cut of two or three squares", is sharpened by Theorem 7 (c): "two".)

*Proof.* (1) At a vertex, $N$ contains its $M$-edge (degree $2+2$) or one of its two $F$-edges (degree $1+1$). The
support of $F_N$ is $H-(N\cap F)$. (2) $\Pr[\text{chain doubled}]=\Pr[e\in N]$, chains are never omitted, and
$\Pr[f\in F_N]=1-\Pr[f\in N]\le\rho\cdot\frac12$; apply Theorem 3. (3a) $N$ is bad iff $N\cap F\supseteq\delta(S)$ for
some $S$, and a subset of a matching is a matching; in a bridgeless cubic multigraph the all-$\frac13$ vector is in
the perfect matching polytope. (3b) is proved in T032 by four lemmas: a Kotzig switch (L1), tree switching (L2), the
cuts of the trail graph are the necklace cuts (L3), and Nash-Williams–Tutte on the doubled trail graph (L4;
recalled, not opened). $\square$

*Label.* (1), (2) with marginals $\frac13$, in the equality form with $x$ hard-coded as 1 on $M$ and $\frac12$ off
$M$: **Lean** (`Tours.lean`: `matchTour_deg`, `matchTour_isTour_iff`,
`matchTour_marginal`, `theoremM`); existence of the law is a hypothesis there. All parts: proven (second reader
SKEPTIC, T035; exact check on 278 cores, `work/skeptic_T034_thmM.py`; (3b) on 500 random square cores, 250 of them
with (H3), and on 120 cores with 36 vertices, `work/skeptic_T034_thmK.py`). *Novelty* (SCHOLAR T036, T046): the construction $F_N$ and the degree count (1) are **known**: they are
Schalekamp–Williamson–van Zuylen's Theorem 3.2, word for word, and their §5 remarks that only connectivity can fail;
(2) is their count read through Theorem 3. Ours are the connectivity criterion as a statement, condition (3a),
the reading for all subdivisions, and the class: cores on the Petersen graph, the dodecahedron and the Heawood graph
satisfy (3a) and are neither triangle points, square points nor cycle-cut instances. The Petersen core, a vertex
with $N+5$ edges, and all its subdivisions are covered by Villa et al.'s computer-aided Theorem 5; the Heawood core
($N+7$) by their $n+8$ draft; the dodecahedron core ($N+10$) by neither. Theorem 6 (3a) is a proof by hand, at any
size. (3b) is apparently new; Boyd–Sebő
have the cycle, the switch and a greedy optimum, without a $\frac43$ statement.

*What Theorem 6 does not give.* Condition (3a) fails already on the Wagner core ($C_8$ plus antipodal chords; two of
its seven matchings are bad, SCHOLAR T028). Condition (3b) holds at **no vertex** of the subtour polytope (Theorem 7
(c)), so its class contains no extreme point; it is not empty beyond the Hamiltonian hull (120 cores on 36 vertices
with through-$M$ value $\frac{10}9$, SKEPTIC T035, float).

**Theorem E (known; re-proved).** $\rho_T=\rho_{CV}=1+\frac1{3+2H}$, $H=\sum_k\frac1{\ell_k}$, on the envelope with paths
of $\ell_k$ edges, with an explicit law and an explicit dual (ARCHITECT T017; second reader SKEPTIC T024; exact check
on 53 envelopes, `work/craftsman_T011_envelope_exact.py`). **Known**: Zhong arXiv 2102.04765 Lemma 6.2; Benoit–Boyd
2008 for tightness (second-hand). Only the marginal identity of the law is **Lean** (`Envelope.lean`).

**Theorem 7 (necklaces; CRAFTSMAN T040).** Necklace($r$): $r$ squares in a ring, consecutive squares joined by two
chains, closed straight or twisted.
(a) $\rho_\infty(\mathrm{Necklace}(r))\ge\frac{4r-6}{3r-4}$ for all $r\ge3$.
(b) *Parity lemma for square cores.* If $S$ is tight and meets a square $K$ in exactly two opposite edges, then
$\delta(S)$ is these two edges and two opposite edges of one other square.
(c) *Vertex criterion.* A square point is a vertex of the subtour polytope iff every component of the signed
"necklace graph" on its squares is unbalanced; hence a square vertex has a two-square necklace cut through every
square, and no (non-integral) square vertex satisfies (H3).

*Proof of (a).* Cost 1 on the $2r$ rail half-edges, $r-2$ on both chains of one link, 0 elsewhere:
$c\cdot x=3r-4$. Contract the free edges: a cycle of $r+1$ nodes whose edges are $r$ rail digons and one chain digon,
and all digons carry the same parity. Even: the chain digon is charged $\ge2(r-2)$ and at most one rail digon is empty,
cost $\ge2(r-2)+2(r-1)$. Odd: the chain digon is charged $3(r-2)$ and every rail digon $\ge1$, cost $\ge3(r-2)+r$.
Both are $4r-6$. $\square$ *Proof of (b).* $x(\delta(S))=2$ allows (number of $\frac12$-edges, number of 1-edges) in
$\{(4,0),(2,1),(0,2)\}$; in case $(2,1)$ no other square is cut, $|S|$ is even, and a perfect matching sends an even
number of edges out of an even set, not one. So $(4,0)$, and the second square is also met in two vertices. $\square$
(c) follows by solving the tight system: one free alternating parameter per square, one sign relation per two-square
necklace cut.

*Label:* (a), (b), (c) proven (second reader SKEPTIC, T042; for (a) he also recomputed, by integer enumeration on the
uncontracted necklace, the minimum cost of a tour under this cost vector for $r=3,4$, straight and twisted, costly
link in two positions: $6$ and $10$ against $c\cdot x=5$ and $8$; `work/skeptic_T041_rigid.py`). Checked exactly: $\rho_\infty=\frac65,\frac54,
\frac{14}{11},\frac97$ for $r=3,4,5,6$, both twists, equal to the bound (`work/craftsman_T034_necklace.py`,
`_necklace6.py`); (b), (c) on 732 square cores with $r\le4$, 76 vertices, 139 cores with (H3), none a vertex
(`work/craftsman_T034_square_vertex.py`). The upper bound for all $r$ is a conjecture (§4). The straight
necklace with every chain of $r$ edges is Boyd–Sebő's $r$-donut, for which they show
$\mathrm{OPT}/\mathrm{LP}\ge\frac{4r^2-2r+2}{3r^2+r}\to\frac43$ with a different cost; the value $\frac{4r-6}{3r-4}$
in the long-chain limit and its dual are ours as far as two queries show (SCHOLAR T046).

**Two mechanisms.** $\rho_\infty(\mathrm{Necklace}(r))\ge\frac{4r-6}{3r-4}\to\frac43$ (proven) on a family with no odd
cut of chains at all; equality, hence "not attained", is certified for $r\le6$ and conjectured beyond. So $\frac43$
is reached by parity at a 3-cut and, if the necklace law holds, approached but not attained by connectivity around a
long necklace. No theorem of this report gives even $\le\frac43$ on necklaces: they fail (3a) and (H3), and
four-thirds for square points is open.

### 3.3 The rooted form and the hierarchy

**Theorem 8 (what is proven about R).**
(a) R($\rho$) implies integrality gap $\le\rho$ (drop $d$). R(2) holds (tree doubling at a root; **known** as the 1-tree
argument). *Proven* (VISIONARY T015; second reader SKEPTIC T018, T029).
(b) *Spread R($\frac32$).* R($\frac32$) holds at every datum with $d\le\frac23x|_{\delta(u)}$ (VISIONARY T015; second
reader SKEPTIC T018). By Theorem 2 this is exactly the reach of Wolsey's vector: with any tree law of marginals
$z^0=x|_{E(V-u)}$, $y=\frac{z^0}2$ and $W=\frac32(x-d)$, condition $(*)$ at $S$ reads
$d(E(u,S))\le\frac23x(E(u,S))+\frac13(x(\delta(S))-2)$, which holds for all $S$ iff $d\le\frac23x$ (INTUITIONIST T039 §2.1; second reader SKEPTIC, T042).
(c) *Chain roots* (HERETIC T025; second reader SKEPTIC T029). At a root inside a 1-chain of at least three edges, R($\rho$) at the two extreme data is equivalent to
$(2-\rho)P+(\rho-1)C\le\rho z$ for a point $P$ of the path-tour hull and $C$ of the closed-tour hull of the path-LP
point $z$ (Proposition CR); $\mathrm{OPT}_C\ge\mathrm{LP}_{path}$ for metric costs (Lemma CP); so R($\rho$) gives the
path-LP ratio $\frac1{2-\rho}$ (Corollary PR, "path ratio": $\frac32$ at $\rho=\frac43$). The path-LP ratio $\frac32$
is itself an open conjecture; the best proven value is below $1.5284$ (Traub–Vygen, read by the SCHOLAR, T028). So
R($\frac43$) contains two open conjectures, R($\rho$) says something new about path TSP only for $\rho<1.3457$, and
R($1.49$) gives $1.96$ there. R($\frac32$) holds at every chain root and every $d$ (proven, two proofs: the corollary
of Theorem 1, T031, and T039 §2.1; both read by the SKEPTIC, T042).
(d) HT($\frac32$) holds at every point and root (VISIONARY T030 §0; proof displayed in the review round, T044;
second reader SKEPTIC, T049). *Proof.* $x|_{E(V-u)}$ lies in the spanning tree polytope of $V-u$; for tight $S\not\ni u$,
$x(E(S))=|S|-1$ and $|T\cap E(S)|\le|S|-1$, so every tree of a law with these marginals has $T[S]$ a spanning tree of
$S$. Add two root edges with marginals $x|_{\delta(u)}$ and a join dominated by $\frac x2$: $F\supseteq T$, so $F[S]$
is connected. $\square$

**R($\frac32$) for all $d$ is not proven** (the council's gap "G2"), and R($\rho$) is not proven for any $\rho<2$ at
extreme data outside (b), (c).

**Theorem 9.** (a) *Gluing Lemma* (VISIONARY T021; second reader SKEPTIC T029). For a tight set $S\not\ni u$,
laws on tours of $x/S$ hierarchical w.r.t. $u$ and of $x/\bar S$ hierarchical w.r.t. the contracted vertex glue to a
law on tours of $x$ hierarchical w.r.t. $u$ iff they induce the same law on the boundary multiset $F\cap\delta(S)$. (b) *Hierarchy is at least
compactification* (SKEPTIC T029): if $\rho\,x^{(\ell)}$ dominates a law on tours hierarchical w.r.t. a core vertex,
all $\ell_e\ge3$, then $\rho\ge\rho_\infty(x,D)$; for a root inside a chain the same holds if all $\ell_e\ge5$. Hence
HT-R($\rho$) $\Rightarrow\rho_\infty\le\rho$ on every core.

*Proof of (b)* (SKEPTIC T042 §6). Reducing multiplicities $\ge3$ by 2 keeps a hierarchical tour, so let them be
$\le2$. A chain $e$ is a path $p_0,\dots,p_{m+1}$ with edges $f_i=p_ip_{i+1}$, $m\ge2$. For $1\le i\le m-1$ the set
$\{p_i,p_{i+1}\}$ is tight and avoids $u$, so $f_i\in F$. Inner vertices have even degree, so $f_0,\dots,f_m$ have
one parity. Odd: all 1. Even: $f_1,\dots,f_{m-1}$ are 2 and $f_0,f_m\in\{0,2\}$, not both 0 (the inner vertices would
be cut off). Let $\bar F$ be the core multigraph with $e$ at 1, 2, 0 in the three cases and the other edges as in
$F$. Parities at core vertices agree (0 and 2 are both even); a walk of $F$ between core vertices passes a chain only
if all its edges are present, so $\bar F$ is connected. And $\mathrm{mult}_F(f_1)=\mathrm{usage}_e(\bar F)$, so
$\mathbb E\,\mathrm{usage}_e(\bar F)\le\rho$; the other rows are inherited. The law of $\bar F$ is feasible for the LP
of $\rho_\infty$. For a root $p_j$ inside a chain with $m\ge4$: some $f_i$ with $1\le i\le m-1$, $i\notin\{j-1,j\}$ is
forced, the parity argument is unchanged, and at most one edge of the chain is omitted. $\square$

*Label of (b):* proven (SKEPTIC T029, in full T042 §6; second reader VISIONARY, review round, both versions).

**Theorem 10 (cycle-cut normal form; VISIONARY T030, corrected T035, T037).** A *cyclic hierarchy* is a laminar family
$L$ of tight subsets of $V-u$, containing $V-u$ and the singletons, in which the children $S_1,\dots,S_k$ of every
non-singleton set form a path: $x(S_j,S_{j+1})=1$, $x(S_i,S_j)=0$ for $|i-j|\ge2$. Its *classes* are the edge sets
$E(S_j,S_{j+1})$.

*Definitions* (VISIONARY, review round). *End classes* of $S$: $I_1^S=E(V\setminus S,S_1)$,
$I_2^S=E(V\setminus S,S_k)$. For a non-singleton child $C$ of $S$, $\delta(C)$ is the union of two *outer classes*
$O_1,O_2$ (classes or end classes of $S$) and also of $I_1^C,I_2^C$; $t_C=x(O_1\cap I_1^C)$. *Root classes*: the end
classes of $V-u$. $S$ is *vertex-free* if it has no singleton child and $S\ne V-u$. **(Max)**: $x$ is half-integral
and $t_C=\frac12$ for every non-singleton $C\ne V-u$, i.e. each of the four cells $O_i\cap I_j^C$ is one half-edge.
Under (Max), $\psi_C:O_1\to O_2$ sends a half-edge to the half-edge of $O_2$ in the other end class of $C$;
$\Psi_S=\psi_{S_k}\circ\dots\circ\psi_{S_1}:I_1^S\to I_2^S$; $\chi_S:I_1^S\to I_2^S$ sends $a$ to the half-edge in the
other outer class of $S$; the *holonomy* is $h_S=0$ if $\Psi_S=\chi_S$, else $1$.

(N1) An even $F\subseteq\mathrm{supp}(x)$ is a hierarchical tour for $L$ iff it meets $\delta(u)$ and every class.
(N2) For even $F$ all classes and end classes of a set $S$ are used with one parity $\pi_S(F)$ (a statement modulo 2).
(N3) The trees of $V-u$ with marginals $x$ are "one edge in every class".
(Lemma AF) At a set with a singleton child, a chain coupling keeps all class marginals equal to $x$ and hands every
non-singleton child a pair with the correct marginals.
(**Theorem HC**, session name U′.) If *there is* a cyclic hierarchy in which every non-singleton set has a singleton
child, then $x$ is a convex combination of Hamiltonian cycles, each crossing every set of the hierarchy twice.
Arbitrary denominators; no maximality hypothesis.
(**Theorem HC₀**, session name U; needs **(Max)**.) Let $x$ be half-integral with a cyclic hierarchy in which every
non-singleton set $C\ne V-u$ has $t_C=\frac12$ (each of the four cells of $\delta(C)$ is one half-edge). Then $x$ is a
convex combination of Hamiltonian cycles **iff** the holonomy $h_S$ vanishes at every vertex-free cycle.
(**Lemma Fr**, session name F; needs (Max) at $S$ and its children.) If $S$ is vertex-free with $k$ children, $h_S=1$,
and neither outer class of $S$ is a root class, then hierarchical tours for $L$ need $\rho\ge1+\frac1{k+2}$.

*Label:* (N1)–(N3), Lemma AF, Theorem HC, Lemma Fr: proven (second reader SKEPTIC, T035; Lemma Fr also INTUITIONIST,
T039 §5, who notes that the hypothesis "enters through one edge of each outer class" can be dropped). Theorem HC₀,
"if": proven (VISIONARY; sketched T030 §3, written out in the review round, T044 §E, reproduced below; re-derived
in outline by the SKEPTIC under (Max), T035; read line by line by the SKEPTIC in T049: sound). "Only if": SKEPTIC T035 with
Lemma Fr. Without (Max) the bijection that defines $h_S$ does not
exist and HC₀, Fr are not statements; the sentence of T030 that omitted it is false (SKEPTIC T035). The "iff" of HC₀
is the SKEPTIC's. Checked exactly: Theorem HC on 600 of 600 generated points with a rational convex combination
(`work/craftsman_T034_uprime_exact.py`); $h\equiv0\iff\rho_{CV}=1$ on all 13,850 cyclic (core, root) pairs of the
1,740 cores $C+2M$, $N\le14$: 4,726 pairs with $h\equiv0$, all with $\rho_{CV}=1$; 9,124 with some $h_S=1$, all with
$\rho_{CV}>1$ (`work/craftsman_T034_holonomy.py`; the script's $h_S$ is an LP definition that agrees with the bit at
non-degenerate half-integral sets; degenerate sets were not separated). 723 of the 1,740 cores are cyclic at no root
and the theorem says nothing about them.

*Proof of HC₀, "if"* (VISIONARY T044 §E; second reader SKEPTIC, T049). Let $h_S=0$ at every vertex-free $S$. Build $F$ top down,
giving every non-singleton $S\in L$ a pair $(a,b)\in I_1^S\times I_2^S$ and choosing one edge $e_j$ in the $j$-th
class of $S$ ($e_0=a$, $e_k=b$). *Invariant:* $a$ and $b$ have law $x$ restricted to their end class, and if
$S\ne V-u$ they lie in different outer classes, i.e. $b=\chi_S(a)$. For $S=V-u$: draw $e_0\sim x|_{I_1}$ and go
forward; at a non-singleton child $e_j=\psi_{S_j}(e_{j-1})$, at a singleton child $e_j$ is drawn from $x$ on its
class. For $S$ with a singleton child $S_i$: forward from $a$ up to $S_i$, backward from $b$ down to $S_i$, by the
same rule (Lemma AF). For $S$ vertex-free: $e_j=\psi_{S_j}(e_{j-1})$ for $j<k$; the last child needs
$b=\psi_{S_k}(e_{k-1})=\Psi_S(a)$, and $b=\chi_S(a)$ by the invariant: this is $h_S=0$. Every non-singleton child
receives $(e_{j-1},e_j)$ in different outer classes (consecutive classes of $S$) and in different end classes
(definition of $\psi$), and the one in $I_1^{S_j}$ is uniform on it because $e_{j-1}$ is uniform on its class: the
invariant passes down. Marginals: $\psi$ is a bijection between two-element cells, so a uniform edge is sent to a
uniform edge, and free draws are from $x$; hence $\Pr[e=g]=x_g$ for every edge of every class and root class. Each
vertex is a singleton child somewhere and receives exactly $e_{j-1},e_j$; $u$ receives two edges. $F$ is even,
2-regular, meets $\delta(u)$ and every class, so by (N1) it is one Hamiltonian cycle, crossing every $S\in L$ twice,
and $\mathbb E\chi^F=x$. $\square$

*What is not claimed* (over-claim of T030, removed at T035): that "the gap is carried exactly by frustrated cycles".
It is proven only at $\rho=1$ (the iff). Lemma Fr bounds the hierarchical value for one hierarchy, not $\rho_{CV}$: on
the prism it gives $\frac54$ where $\rho_{CV}=\frac{10}9$ and $\rho_H=\frac43$.

*Novelty* (SCHOLAR T036): Theorem HC apparently new and not a corollary of Fonlupt–Naddef (a 7-vertex point with a
prism in its support, exact, `work/scholar_T034_uprime_vs_FN.py`); the holonomy bit is **known**, it is
Jin–Klein–Williamson's straight/twisted type (the dictionary, $h_S=0$ iff $S$ is straight with $k$ odd or twisted
with $k$ even, is *believed*; it was not checked against their figures).

**Necklace and holonomy are different obstructions** (INTUITIONIST T039 §5). A necklace is a vertex-free cycle of
tight sets, the same place as Lemma Fr. Lemma Fr obstructs the all-odd state, costs $1+\frac1{k+2}$, less for longer
cycles, and vanishes when $h=0$. The necklace obstructs the all-even state without doubled chains: a Hamiltonian cycle
through all 1-edges leaves at most one square of an $r$-necklace unswitched, so some $\frac12$-edge has probability
$\ge\frac{r-1}r$, whatever the holonomy; this grows with $r$ (proven; second reader SKEPTIC, T049, for a ring of $r$ squares). The cube has a necklace tight
set and is the average of two Hamiltonian cycles ($h=0$); the prism's cycle of rung beads $\{b,b',c,c'\}$ has $h=1$
(the prism has no squares). So (H3) of Theorem 6 (3b) forbids
every necklace where Theorem HC₀ forbids only the frustrated ones.

### 3.4 Interfaces: the 3-chain cut and the 4-port

Setting (VISIONARY T037, widening the CRAFTSMAN's T033): a *J-core* has ordinary vertices and *junctions* (three
support edges, all chains). A *3-chain cut* is $S$ with $\delta(S)=\{e_1,e_2,e_3\}$, three chains; the pieces are
$G_A=G/\bar S$ and $G_B=G/S$, with junctions $a^*$, $b^*$. In a tour, one or three of the $e_i$ are doubled, and
$F_A-a^*$ has one component per block of a partition $\pi_A$ of $\{e_1,e_2,e_3\}$; with exactly $e_i$ doubled, $\pi_A$
is trivial (*free*) or $\{e_i\}\,|\,\{e_j,e_k\}$ (*split*).

**Theorem 11.**
(**Lemma G3.**) Tours $F_A$, $F_B$ with equal multiplicities on the cut glue to a tour of $G$ iff $\pi_A\vee\pi_B$ is
trivial; with one chain doubled, iff they are not both split. Every tour of $G$ arises so.
(**Theorem D.**) (a) $\rho_\infty(G)\le\frac43$ iff $G_A$, $G_B$ have laws at $\frac43$ whose conditional split
probabilities satisfy $\alpha_i+\beta_i\le1$, $i=1,2,3$; it suffices that both sides have laws at $\frac43$ and in one of them the junction is free. (b) With $\rho_J$ the least $\rho$ for laws in which no junction is a cut vertex and at each junction exactly
one chain is doubled, uniformly: $\rho_\infty(G)\le\rho_J(G)\le\max\{\rho_J(G_A),\rho_J(G_B)\}$, so $\rho_J$ reduces to
pieces without non-trivial 3-chain cut. (c) $\rho_\infty(G)\ge\max\{\rho_\infty(G_A),\rho_\infty(G_B)\}$.
(**Lemma C3** and **Theorem D$_H$.**) The tight sets crossing a 3-chain cut are bundles or co-bundles, and the
hierarchical version of (a) holds under the extra hypothesis (H$_A$): $F_A[S]$ and $F_A[S\setminus A_i]$ are connected
for every tight $A_i\subseteq S$ containing exactly one chain end.

*Proof of G3.* Degrees are inherited; the components of $F_A[S]$ and $F_B[\bar S]$ are the blocks, and the chains join
the block of $e_i$ on one side to the block of $e_i$ on the other. *Proof of D(a).* At $\frac43$ each chain is doubled
with probability $\le\frac13$ and at least one always is, so exactly one, uniformly, on both sides; given $i$, a
coupling with (split, split) of probability 0 exists iff $\alpha_i+\beta_i\le1$. $\square$ Full text: T037 §1.

*Label:* proven (second reader SKEPTIC, T042: G3, D (a)–(c), C3, and D$_H$ under (H$_A$), whose five cases
$T\subseteq S$, $T\subseteq\bar S$, $T\supseteq S$, bundle, co-bundle are complete by C3). The earlier rigid-cut gluing of the CRAFTSMAN (T033 §4: free
junctions on both sides glue) is the special case $\alpha=\beta=0$ and has a second reader (VISIONARY T037); its
hypothesis is checked exactly on 30 of 30 sides, $N\le10$ (`work/craftsman_T027_junction.py`). The second half
of (H$_A$) is sufficient and pathwise not necessary: the exact condition at a co-bundle is that $e_j,e_k$ join the
components of $F_A[S\setminus A_i]$ and $F_B[\bar S\setminus B_i']$ into one (SKEPTIC T042); it has no one-number form
like $\alpha_i+\beta_i\le1$. Novelty (SCHOLAR, review round): apparently new, weak-moderate search; Haddadan–Newman
§1.3 describe the three-pattern gluing of Hamiltonian cycles (Cornuéjols–Naddef–Pulleyblank, second-hand) and say
that no such reduction is known for tours.

**Theorem 12 (three-pairings lemma; VISIONARY T037).** At a port of four half-edges, an inner piece "1-edge $bb'$
with the half-edges paired at $b,b'$ by $g$" accepts a boundary law $\nu$ at ratio $\rho$ iff $\nu(\emptyset)=0$,
$\nu(\text{states even on a class of }g)\le\rho-1$ and the marginals are $\le\frac\rho2$. Every even multiset on the
four half-edges is even on a class of at least one of the three pairings. Hence a law accepted by all three inner
pairings has $\rho\ge\frac43$: **an interface that does not know the inner pairing costs at least $\frac43$.**

*Proof of the count.* The parity vector of an even multiset has 0, 2 or 4 odd entries; with 0 or 4 it is even on both
classes of every pairing; with 2 it is even on both classes of the pairing that matches the two odd labels. Three
events of probability $\le\rho-1$ cover everything. $\square$ *Label:* proven (second reader SKEPTIC, T042), as a lower bound; the "iff"
for the triangle needs $\nu(\emptyset)=0$ (the root must be attached). Checked (float LP, `work/visionary_T034_interface.py`): one law serves seven inner pieces (three triangles, $K_5/2$,
three octahedra) against each of four outer pieces, and against all four together, with least ratio $1.333333$; if
the pair of half-edges leading to the root is unknown the least ratio is $2.000000$. The lower bound 2 has a
proof: the outer piece "triangle with the pair $P$ to the root" has no hierarchical tour whose state at the port is
supported in $P$ (the port vertex must be joined to the third vertex); if this holds for all six pairs every state
has at least three distinct half-edges, hence at least four crossings, and $4\le\sum_h\mathbb E\,m_h\le2\rho$
(VISIONARY, review round; second reader SKEPTIC, T049; the draft cited T021 for it, which does not contain the statement).

This is the positive form of the refutation of symmetric interfaces (§5, item 5): the type that cannot be removed is
the direction of the root; the inner pairing can be left untyped from $\frac43$ on, on these pieces.

### 3.5 Where $\frac32$ is lost

**Theorem 13 (structural lemmas; all proven with second reader SKEPTIC, in the turns given).**
1. *Lemma U* (INTUITIONIST T012; audit T018, T029; **Lean** `LemmaU.lean`). For a cotree $K$, an edge is a bridge of
   $K$ iff every element of the $\mathbb F_2$ cycle space vanishes on it; a uniform element of the cycle space contains
   each non-bridge with probability exactly $\frac12$; the expected hit of a 4-cut follows. *Ceiling* (T012
   Corollary 2; second reader SKEPTIC, T018): for every law on spanning trees of $G=2x$ followed by a uniform element
   of the cycle space of the cotree, some vertex star is hit with probability $\le\frac12+\frac1{2n}$, because
   $\sum_vt_v=2n-2$ for every tree. So an unbiased repair inside $2x$ certifies nothing below $\frac32-\frac1{2n}$
   (and it can be worse: Conjecture Q is false, §5 item 2).
2. *Chain Law* (HERETIC T014; audit T018, T029; counting step **Lean** `ChainLaw.lean`). Removal laws on a doubled
   chain of length $L$ with marginals $\ge p$ have cross-pattern mass $\ge2p-\frac{2(1-2p)}L$.
3. *Lemma TEJ, parity budget, Lemma S* (INTUITIONIST T023; audit T029). A tour with root degree 2 is
   $T+\{us,ut\}+J$; $|F\cap\delta(S)|\ge|\delta_T(S)|+[S\text{ odd}]$; a static scheme at $\frac32$ (tree marginals $\tau$,
   one vector $y$ for all trees with $y(\delta(S))\ge1$ on all cuts, $\tau+y\le w=\frac32(x-d)$) that succeeds has
   $\tau+y=w$ on every edge and $y(\delta(v))=1$ at every vertex: no slack anywhere. At general $\rho$ the same count
   shows that a static scheme cannot go below $\frac32$: at mass $\mu=2-\frac2\rho$ it needs
   $\rho(n-\mu)=w(E)\ge\tau(E)+y(E)\ge(n-1)+\frac n2$, that is $\rho(n-2)\ge\frac32(n-2)$ (INTUITIONIST, review
   round; second reader SKEPTIC, T049).
4. *No-free-lunch Lemma* (HERETIC T025; audit T029, needs $y\ge0$ on singletons). A law that depends only on $x$ and
   is within $\rho$ of OPT on the costs $\chi^{\delta(S)}$, $S$ tight, is within $\rho$ of the LP for every metric
   cost for which $x$ is optimal. With the minimax remark of T034 §3 (for fixed $x$ the best $x$-only law equals the
   best cost-aware rule; second reader SKEPTIC, T049) this says that looking at the cost cannot improve the worst-case ratio
   **against the subtour bound** at a given $x$. The remark is von Neumann's minimax for the finite set of tours of
   $\mathrm{supp}(x)$ against the polytope of normalised costs for which $x$ is optimal, that is, Proposition X read
   as a game. It says nothing about polynomial time, and nothing about guarantees measured against OPT (narrowed by
   its author, T045).
5. *Lemma D, Proposition LE* (HERETIC T025; audit T029). A half-integral point satisfies all blossom inequalities iff
   no vertex set has a boundary in $\mathrm{supp}(x)$ that consists only of 1-edges, odd in number; ladder envelopes
   satisfy all of them and still tend to $\frac43$ (a supremum, not attained: $\frac{4(L-1)-2}{3(L-1)}$).
6. *Lemma J, Lemma MG* (SCHOLAR T016, T020; audit T024, T029): a blockwise non-zero cycle-space law; a maximum-genus
   count (given Xuong's theorem; statement read in Kotrbčík–Škoviera 1501.07460, the original not opened).
7. *Lemma TC* (INTUITIONIST T008, there Lemma B; second reader SKEPTIC, T013 §4). For a strongly Rayleigh tree law
   with marginals exactly $x$ off a root edge and a tight $S$ that does not separate the ends of the root edge,
   $|T\cap\delta(S)|$ is $1$ plus a Poisson-binomial variable of mean 1, so
   $\Pr[S\text{ odd}]\le\frac12(1+e^{-2})$. In the convention $(1-\frac1n)x$ the mean is $1-\frac2n$ and the bound is
   $\frac12(1+e^{-2+4/n})$ ($K_5$, uniform trees: $\frac{76}{125}$). Standard (KKO). **Not proven:** the sentence of
   T008 "an add-only correction never beats $1.2838$"; it is a floor only where the dual weight sits on such cuts
   (SKEPTIC T013).

**Consequences of Theorem 2 (INTUITIONIST T039; second reader SKEPTIC, T042, who set the scope of (ii)).** (i) Wolsey's vector proves
R($\frac32$) for a tree law iff every *deficient* set (one violating the inequality of Theorem 8 (b)) is crossed evenly
by the tree almost surely; a deficient set is narrow, and with marginals $z^0$ the tree is odd there with probability
$\ge2-z^0(\delta(S))$. (ii) *For laws whose tree part has marginals exactly $z^0$* (a bound on this method, not on
R($\rho$); scope set by the SKEPTIC, T042): if $f=uv$ is removed entirely, $x_f=\theta$, then
$\rho\ge1+\Pr[\deg_T(v)\text{ odd}]/(2-\theta)$; $\frac32$ needs $\Pr[\deg_T(v)\text{ odd}]\le1-\frac\theta2$ while the
marginals force $\Pr[\deg_T(v)=1]\ge\theta$: compatible only for $\theta\le\frac23$. For an arbitrary law the statement
is $\Pr[\deg_T(v)\text{ odd}]\le\rho(2-\theta)-\mathbb E\deg_T(v)$, which gives no bound on $\rho$ (it says
$\theta\le\mu$; INTUITIONIST, review round; second reader SKEPTIC, T049); at $\theta=\mu$ every tour has degree exactly 2 at $v$. (iii) *Proposition SO* (sound given Lovász's splitting-off lemma, which neither the author nor the auditor
opened): splitting the far end $v$ off gives an
R($\frac32$) datum on one vertex fewer, and the reduction closes iff $\mathbb E|m|+\Pr[m=\emptyset]\le\frac32-\frac34\theta$
for the marked pairs $m$; at $\theta=\frac23$ this demands that every tour passes through $v$ at most once. The number
$\frac23$ is at once the root mass, the parity threshold (for tree marginals $z^0$) and the degree budget of the far
end; a plain induction on
R($\frac32$) does not close.

**Theorem 14 (the tree-plus-cotree-join scheme; HERETIC T031, T034).**
(*Lemma N.*) For every spanning tree with cotree $K$ there is a law on the cycle space of $K$ with every non-bridge of
$K$ at probability $\ge\frac23$. (**Known**/folklore: Naddef–Pulleyblank's $\frac13$, SCHOLAR T036.)
(*NB reduction.*) A tree law with $\Pr[e\in G-T,\ e\text{ not a bridge of }G-T]\ge\pi$ for all $e$ gives,
**for half-integral $x$ only**, ratio $2-\frac43\pi$ with tours inside $G=2x$. $\pi>\frac38$ would give a ratio below
$\frac32$ on half-integral points, where $1.4978$ is already published: NB would improve the published half-integral
ratio only for $\pi>0.3767$ and reach $1.49$ there only for $\pi\ge0.3825$. It gives nothing for general metrics (for
a point of denominator $q>2$ the same count gives $q(1-\frac23\pi)$, which is useless).
(*Theorem T.*) On the doubled-subdivided truncation $G_\Gamma$ of a connected bridgeless cubic multigraph $\Gamma$ on
$m$ vertices ($n=\frac92m$) every cotree has at least $\frac m2-1$ bridges, so $\pi^*(G_\Gamma)\le\frac49+\frac1n$.
$\frac12G_\Gamma$ is a subtour point for every such $\Gamma$ (SKEPTIC T042 §2; second reader HERETIC, review round),
so the family is infinite and the edge form certifies nothing better than
$2-\frac43\cdot\frac49=\frac{38}{27}\approx1.407$ in the limit (on $G_\Gamma$ with $n$ vertices: nothing better than
$\frac{38}{27}-\frac4{3n}$). The number $\frac m2-1$ is the decay number of
$\Gamma$ and the Betti deficiency of its truncation (Bouchet; Škoviera 1992, read in the review round).

*Label:* proven (second reader SKEPTIC, T042, the collision count of Theorem T included: T034 §2a). Checked
exactly: Lemma N on 9,959 trees in 13 runs (the octahedron was drawn twice, so at most 12 graphs and 9,575 distinct
trees; at most 1,500 trees sampled per graph; on 1,885 trees, of $K_{3,3}$, Petersen and the cube, the cotree has no
non-bridge and the statement is empty; value in $\{\frac23,\frac45,1\}$). Trees attaining the bridge bound of
Theorem T were found for $m=6,8,10,16$; for the dodecahedron the search found 12 against the bound 9 and did not
converge (`work/heretic_T034_truncbridges.py`, `.out`; random trees and hill-climbing, not exhaustive). Further: $\pi^*(G_{27})=\frac{13}{27}$
with uniform dual, so the count of Theorem T is the only obstruction there; $\pi^*\ge\frac{13}{27}$ on all 222
instances computed, below $\frac12$ only at the two truncations on 27 vertices (T040 §1, certificates
`work/craftsman_T034_pistar_*_certs.jsonl`). NB($\pi$) for a universal $\pi>0$ is **believed**, with no proof and no
mechanism (T034 §2b).

**One sentence.** An unbiased choice gives $\frac32$ and no better. *Audited form:* Lemma U and its ceiling (Theorem 13,
item 1), in the removal form of §2, where the hit probability of a tight cut is $\frac12$ and $1.49$ is the statement
H($0.51$): hit every tight 4-cut with probability $0.51$. *Hierarchical form* (VISIONARY T030, T037; displayed in the
review round; the computation was read by the SKEPTIC in T049 and is correct in the model stated below; the reading
drawn from it is **believed**): at a port of four half-edges with outer
classes $O_1,O_2$ and an inner triangle whose pairing $g$ is transversal to them, the product tree of (N3) enters
through independent uniform $e_1\in O_1$, $e_2\in O_2$; the pair is even for $g$ iff both end at the same inner
vertex, probability $\frac12$; by Theorem 12 the inner 1-edge then has mean multiplicity $1+\frac12$. This is a
computation in the model "boundary state = the tree's pair", for half-integral 4-cuts of a cyclic hierarchy. The
sentence "$1.49$ asks for a correlation of $0.01$ in every piece, in a direction fixed by the root" is a reading of
it, not a theorem, and it does not measure the distance to the target (§1).

---

## 4. Conjectures, with their evidence

| name | statement | evidence (turn; script) | label |
|---|---|---|---|
| **R($\frac43$)**, **R($\frac32$)** at every root and datum (C-076, V-112) | $\rho(x-d)$ dominates tours | exact, **118,777** root data (56,170 at $\mu=\frac12$ for R($\frac43$), 62,607 at $\mu=\frac23$ for R($\frac32$)): all 462 CHP classes at $n=10$; the 15 classes with a denominator $\ge3$ at $n=8,9$; random samples of 419 ($n=11$) and 140 ($n=12$) non-half-integral classes; 6 named points, the 2 strict $N=12$ points, 19 structured instances with $n\le15$. The 54 half-integral classes with $n=8,9$ are covered at these two values only through the HT-R run of the next row, which is stronger. At other values: R($\frac{22}{17}$) ($\mu=\frac5{11}$) on all 462 classes at $n=10$, 20,338 data; R(1.49) ($\mu=\frac{98}{149}$) and R($\frac{40}{31}$) ($\mu=\frac9{20}$) on all 69 classes with $n=8,9$, 3,388 and 2,162 data. In all **144,665** data over five values of $\rho$, none refuted (T019, T040 row 3; `work/craftsman_T016_rroot.py`, `_rroot_149.py`; second check SKEPTIC T024). Compactified R at core-vertex roots of the 60 cubic cores $N\le10$: 4,544 data (1,704 at $\mu=\frac12$, 2,840 at $\mu=\frac23$), valid for all subdivisions by the root-row lift (`work/craftsman_T027_corestar.py`); the lift lemma was read by the SKEPTIC (T042), the rows of `corestar.py` were not | checked on instances; **hoped** in general |
| **HT-R($\frac43$)**, **HT-R($\frac32$)** (V-121) | the same with hierarchical tours | exact, **52,068 pairs** $(u,d)$ (22,713 at $\mu=\frac12$, 29,355 at $\mu=\frac23$): all 531 CHP classes $n=8,9,10$, 12 named instances, the two strict $N=12$ points; certificates on disk `work/craftsman_T027_htr_certs_*`; independent verifier `work/craftsman_T027_htr_verify.py`, 52,256 lines pass (188 duplicates). The verifier is the CRAFTSMAN's own. The SKEPTIC read it (T042), checked with his own script that every root and every extreme $d$ is present and that all 52,256 lines are hierarchical, and re-ran it on two files (1,610 lines). That the 531 instances are the CHP lists, entry by entry, was checked in the review round against the downloaded files (`work/craftsman_T043_review_chp_list.py`: 0 mismatches) | checked on instances; **hoped** |
| **Hierarchical four-thirds** (C-087) | $\rho_H\le\frac43$; on half-integral points $\rho_H=1+\frac1k$ for the least odd bundle cut | values $1,\frac98,\frac87,\frac{20}{17},\frac65,\frac54,\frac43$ on the 531 classes; on the 259 half-integral classes only $\frac43$ (242) and $\frac65$ (17) occur, and the values not of the form $1+\frac1k$, $k$ odd, occur only with denominators 3, 4, 5 (T033). **The least odd bundle cut was not computed on any class**, so "$=1+\frac1k$" rests on the form of these two values and on the lower bound of Theorem 4H. Root-independent on 529 classes (exceptions #160, #219 at $n=10$, not examined) | conjecture |
| **TF** and **RE** (C-089) | TF: a tree law on $V-u$ and vectors $y^T$ with $\mathbb E[\chi^T+y^T]\le\frac32z^0$ and $y^T(\delta(S))\ge1-\frac32\min\{(x-d)(E(u,S)),(x-d)(E(u,\bar S))\}$ at every $T$-odd $S$ (Theorem 2 with the same $W=\frac32(x-d)$ for every tree). RE: R($\frac32$) with degree exactly 2 at the far end of every entirely removed edge | float, value $\frac32$ on 448 of 448 non-spread extreme data (26 small, 422 of CHP $n=8$; `work/intuitionist_T034_lemmaG.py`). Only one datum with $\frac23<x_f<1$ was tested ($K_4$ with weights $\frac34,\frac34,\frac12$); Proposition SO does not reach $x_f>\frac23$. TF $\Rightarrow$ R($\frac32$) by Theorem 2; the converse is not known (§9, item 2) | **hoped** (float) |
| **Conjecture 3P** (Law 2 = SK-4; C-080, C-084) | $\rho_\infty\le\frac43$ on every core, with equality iff a union of fractional components is left by exactly three chains | exact on 3,493 cores (entries: 1,740 + 531 + 42 + 1,180; the 1,180 $F+2M$ entries are random labelled matchings, 503 cores up to isomorphism, so at most 2,816 distinct points; `work/craftsman_T020_rhoinf*.py`), 75 recomputed by the SKEPTIC (float, T029); CHP $n=11$: 2,000 of 4,973, incomplete. "If" is Theorem 4. The inequality $\rho_\infty\le\frac43$ on all these cores also follows from Villa et al. (at most $n+8$ support edges; $n+6$ in the refereed version, which covers the cubic cores with $N\le12$ and the CHP classes with $n\le9$; its order-6 case is repaired in the draft), a computer-aided result with a floating-point LP solver. The exact values and the "equality iff a 3-chain cut" part are the council's. The "$\le$" half in general **is** half-integral four-thirds | conjecture |
| **Ladder law** (C-081) | $\max\rho_\infty$ over $C+2M$ on $N$ vertices is $\frac{4N-20}{3N-14}$ | exhaustive $N\le14$ (T026). Neighbours: Benoit–Boyd Conjecture 4.1 (second-hand, via Zhong Remark 6.5) and Villa et al.'s Few Edges Hypothesis; neither is this statement | conjecture (fitted) |
| **Necklace law** (C-086, C-090) | $\rho_\infty(\mathrm{Necklace}(r))=\frac{4r-6}{3r-4}$ | lower bound Theorem 7 (a); equality exact for $r=3,4,5,6$; conjectured by the INTUITIONIST (T032) from $r=3,4$ as $1+\frac1{3+2/(r-2)}$, the same number | conjecture |
| **Rigid cores double no $\frac12$-edge** (C-090) | at $\rho_\infty=\frac43$ some optimal law uses tours $Z+2(M\setminus Z)$, $Z$ even | exact, 797 of 797 census entries (264 cores up to isomorphism): 791 by a matching certificate, 6 by LP (T040 §2). On the 791 the verifier confirms a good $\frac13$-law, hence $\rho_\infty\le\frac43$ without a doubled $\frac12$-edge, while the value $\rho_\infty=\frac43$ is the generator's. False away from $\frac43$ (Wagner, D-064) | conjecture |
| **$h\equiv0\iff\rho_{CV}=1$ beyond (Max)** | on cyclic pairs | 13,850 of 13,850 (§3.3); with (Max) it is Theorem HC₀ | checked; partly a theorem |
| **C-088** | some $N$ is bad iff an edge cut of $H$ is a matching inside $F$ | 101 of 101 (SKEPTIC T035) | conjecture |
| **Z0** (from PB, C-079) | some law with tree marginals exactly $z^0$ has the joins | float, 654 of 654 (`work/craftsman_T027_pb.py`) | conjecture |
| **NB($\pi$)**, universal $\pi>0$ (half-integral only); $\pi^*(G_\Gamma)=\frac{4m+2}{9m}$ | §3.5 | ceiling $\frac49$ (Theorem 14). The formula is the upper bound of Theorem T; equality is exact on three graphs with two values of $m$ ($G_{18}$, $m=4$; $G_{27}$, $G_{27}'$, $m=6$; T040 §1) | believed; fitted |
| **ECR($\frac13$)** and **ECR$^\infty$** (HERETIC T006, T014; C-074, C-075) | in a 4-regular 4-edge-connected multigraph, for every designated edge $e$ a law on removable even subgraphs through $e$ with all other marginals $\ge\frac13$; ECR$^\infty$: the same with cross mass $\ge\frac23$ at marked vertices. Implies half-integral four-thirds | float: 10,482 pairs $(G,e)$, $n\le11$, and named graphs (T006); exact: 3,435 LPs on $C+2M$, $N\le12$ (CRAFTSMAN T011, §7 row 2); ECR$^\infty$ float: $K_5$ 10,240 LPs, octahedron 1,800 (`work/heretic_T011_marks.py`) | conjecture; half-integral only |
| **PL$^*$($\rho$)**, in particular PL$^*$(1.49) (C-092) | the Piece Lemma of §9, in the SKEPTIC's corrected form | PL$^*$(2) holds (tree doubling; VISIONARY, review round; second reader SKEPTIC, T049). **PL$^*$ is known at no $\rho<2$.** One-port LP only (float): at $\frac43$ the candidate set at a 4-port is a proper face (the three pairing masses are forced to equal $\frac13$; for each datum exactly one pair law), at $1.49$ it has interior points; one common law serves seven inner and four outer pieces at $1.3333$. **No closure test across levels was run.** The first wording, PL($\rho$) of T037, is false for every $\rho<2$ (§5, item 11) | **hoped** |
| SK-3 (V-118), SJ($\frac23$) (C-077), R$_n$ (C-078), the path-tour triangle (C-082), CL (T025), Proposition BC (T036, conditional on a recalled theorem) | as recorded there | small exact checks or none | conjectures |

---

## 5. Refuted statements, each with its lesson

1. **ECR2′** (HERETIC T006; refuted by its author, T014; D-059). *Claim:* in a 4-regular 4-edge-connected multigraph,
   two edges in no common 4-cut admit a law on removable even subgraphs containing one, avoiding the other, with all
   other marginals $\ge\frac13$. *Witness:* $n=8$, value $\le\frac5{16}$ by an exact dual
   (`work/heretic_T011_cex_certificate.py`); the family has value $\frac{L+1}{4L}$ for $L=4,\dots,10$ (float LP),
   which would tend to $\frac14$. *Lesson:* by the Chain Law a long doubled path forces cross-pattern mass at its
   outer cut; the hypothesis at an interface must be a law typed by the inner side, not a pattern.
2. **Conjecture Q and CB** (INTUITIONIST T012; D-060). *Claim:* a tree law with unbiased cotree joins hits every 4-cut
   with probability $\ge\frac12$; CB: $\frac12\chi^E$ dominates cotree-bridgeless trees. *Witness:* the truncations on
   27 vertices: every one of the 421,875 + 455,625 spanning trees of the 18-vertex graph $H$ to which the count
   reduces gives $\ge2$ cotree bridges (the reduction is proven, now Theorem T, and agreed with a direct count on
   3,000 random spanning trees of each $G_{27}$; `work/craftsman_T016_qkill.py`); CB fails at $n=14$. Theorem T makes
   it a linear law. *Lesson:* odd cycles strung on 1-paths force branch vertices of the tree, which are pendant
   bridges of the cotree; the join must be biased.
3. **SK-2($p$), $p>\frac12$** (SKEPTIC T013; D-061). *Claim:* removal laws connected inside every set of a laminar
   family hit each set with probability $\ge\frac23$. *Witness:* $E(1,1,2)$, $n=10$, value exactly $\frac12$, with a
   hand proof (`work/craftsman_T016_sk2.py`). *Lesson:* hierarchical trees with cotree joins give exactly $\frac32$ on
   the envelope; the split state at a child that continues a chain must be allowed.
4. **Pointwise "$2x$ loses nothing"** (D-058). *Claim:* $p^*(2x)=2-\rho_T(x)$ at half-integral vertices (removal form
   of §2). *Witness:* $N=12$, loss $\frac1{234}$; 43 more at $N=14$ (`work/craftsman_T011_rhoT_cg.py`, independent
   brute force). *Lesson:* optimal tours sometimes double a half-edge to enter a triangle as a pendant; doubling
   cannot be forbidden.
5. **A symmetric (untyped) interface at $\frac43$** (ARCHITECT's PFP, T009, withdrawn T017; HERETIC T014; D-063).
   *Witness:* the Chain Law at $\frac43$ (for removal inside $2x$, without doubling). *Lesson:* an interface blind to
   the inner pairing costs at least $\frac43$ (Theorem 12, proven); one blind to the root direction costs 2 on the
   pieces tested (float LP; the triangle case is the computation of T042 §3 (i)). That it costs at least 2 has a proof
   by the VISIONARY written in the review round (second reader SKEPTIC, T049; stated after Theorem 12).
6. **Static joins** (D-062, D-070). *Claim:* R($\frac32$) at extreme $d$ with one join vector for all trees. *Witness:*
   Lemma S; the discounted static form reaches $\frac32$ on only 59 of 422 data of CHP $n=8$, values up to $1.611$
   (float, `work/intuitionist_T034_gstatic.py`). *Lesson:* the join must depend on the tree; the demands hold only at
   $T$-odd cuts (Theorem 2).
7. **The matching-law conjecture FKS(i)** ("rigid cores are matching cores"; SCHOLAR T028; held as "believed" by the
   INTUITIONIST, T032, on 136 of 136 sampled cores; D-071). *Claim:* at every cubic core with $\rho_\infty=\frac43$ the
   all-$\frac13$ vector is a combination of good perfect matchings. *Witness:* **three cores up to isomorphism** (six
   entries of the census): $N=12$, $F$ = a 9-cycle and a triangle, $t=\frac12$ (drawn three times); $N=14$, $F$ = an
   11-cycle and a triangle, $t=\frac37$ (twice); $N=14$, $F$ = an 8-cycle and two triangles, $t=\frac12$. Here $t$ is
   the least maximum marginal of a law on good perfect matchings, and matching tours with any law give exactly
   $\frac32$ there. Among the 3,742 census entries (2,277 cores up to isomorphism), 187 fail (138) and 797 are at
   $\frac43$ (264) (exact certificates `work/craftsman_T034_match_*.jsonl.gz`; verifier
   `work/craftsman_T034_matchcensus_verify.py`, 3,742 lines pass; count up to isomorphism
   `work/craftsman_T043_review_census_iso.py`). The verifier is the CRAFTSMAN's own; it recomputes $t$ and $\rho_{PM}$
   with its own enumeration; it does **not** recompute $\rho_\infty$ (copied from the generator) and does **not** test
   that $x$ is a subtour point. For the six rigid entries the SKEPTIC recomputed everything with his own code (T042:
   $\rho_\infty=\rho_Z=\frac43$ exact; $t$, $\rho_{PM}$ float). *Lesson:* the rigid law is an even-subgraph law, with
   vertices hanging on doubled chains, not a 2-factor law.
8. **"No doubled $\frac12$-edge in the limit"** in general (D-064): Wagner core, $\frac54$ against $\rho_\infty=\frac76$.
9. **$\rho^*=1+\frac1k$ as a general law** (HERETIC T025, conceded T034; D-065, D-068). *Witness:* one core up to
   isomorphism (drawn three times), $k=7$, $N=14$: $F$ = the 7-cycles $0..6$ and $7..13$,
   $M=\{2\text{–}13,4\text{–}12,3\text{–}7,5\text{–}8,6\text{–}9,0\text{–}10,1\text{–}11\}$;
   $\rho_\infty=\frac{20}{17}>\frac87$. *Lesson:* $1+\frac1k$ is exactly the parity value (Theorem 5); connectivity adds
   a surcharge.
10. **Others.** Unrooted $\Phi$ (ARCHITECT T004: $\frac32$ on a Hamiltonian cycle; the root edge is essential). PB,
    second half as worded (D-066: 23 of 1,720 laws, float). "The refund is free above $\rho_H$" (D-067: CHP 8 #9).
    The edge form of NB with $\pi\ge\frac12$ (D-069). The first version of rigid-cut gluing (a pendant blob; repaired
    in T033 and made exact by Lemma G3). "The gap is carried exactly by frustrated cycles" (T035: proven only at
    $\rho=1$). "An add-only correction never beats $1.2838$" (INTUITIONIST T008; not proven, a floor only where the
    dual weight sits on the cuts of Lemma TC, SKEPTIC T013). The unscoped lower bound of T039 §2.3 (it bounds laws
    with tree marginals $z^0$, not R($\rho$); T042).
11. **PL($\rho$) as worded in T037** (VISIONARY; refuted SKEPTIC T042, read by the INTUITIONIST and the VISIONARY in
    the review round; D-072). *Claim:* a rule containing, at every port, all pair laws with marginals $\rho(x-d)$,
    every one of which every piece realises at its root. *Witness, for every $\rho<2$:* the triangle piece ($b,b'$
    joined by a 1-edge, half-edges $h_1,h_2$ from $b$ and $h_3,h_4$ from $b'$ to the root $r$), with
    $d_h=\frac12-\frac1{2\rho}$ on the four half-edges and the pair law $\frac12\{h_1,h_2\}+\frac12\{h_3,h_4\}$. Its
    marginals are $\frac12=\rho(x-d)_h$; in both states $b'$ (or $b$) is reached only through $bb'$, so the 1-edge is
    doubled in every tour with $F-r$ connected: mean multiplicity $2>\rho$. It is the three-pairings inequality
    $\nu(\text{even for }g)\le\rho-1$ read at the root. *Lesson:* the refund quantifies over marginal vectors, not over
    laws; which laws a piece accepts depends on its inside (already T021 §1(a)). The repaired statement is PL$^*$ (§9).

---

## 6. Lean ledger

All in `lean/Ouroboros/TSP/`, imported by `lean/Ouroboros/TSP.lean`. No `sorry`; standard axioms. Multigraphs are
`s t : E → V` on finite types; `Connected` is the cut form (every non-empty proper $S$ is crossed by an edge);
`IsTour` is `EvenDeg` and `Connected` of the support.

**Verdict of the re-run for this version** (T048, log `work/architect_T048_leancheck.log`): `lake build
Ouroboros.TSP`: "Build completed successfully (18263 jobs)". Then, file by file,
`python3 tools/leancheck.py lean/Ouroboros/TSP/<File>.lean --axioms <qualified names>` on the theorems of the table
below: **VERIFIED six times** (compiles with no errors and no `sorry`), and each of the 26 theorems named on the command lines (the table lists 28: `even_cut` and `matchTour_deg` were not on
those command lines; the SKEPTIC ran them at T049, same verdict, same axioms) depends on
exactly `[propext, Classical.choice, Quot.sound]`. The names must be qualified: `Ouroboros.TSP.two_parity`,
`Ouroboros.TSP.path_plus_tour_le`, `Ouroboros.TSP.odd_cut_bound`, `Ouroboros.TSP.theoremM`,
`Ouroboros.TSP.lemmaU_hit`, `Ouroboros.TSP.chain_law`, `Ouroboros.TSP.crossing_exists_lp`, and, for the envelope
file, `Ouroboros.TSP.Envelope.marginal`. With bare names the tool answers "Unknown constant" and a false ERRORS
verdict (SKEPTIC T042). The SKEPTIC re-ran `TwoParity.lean` and `Tours.lean` independently at T042 and read their
statements; the labels in the third and fourth columns are his where he gave one.

| file | theorems | exactly what is stated | what is hypothesis or absent |
|---|---|---|---|
| `LemmaU.lean` | `isBridge_iff_forall_cycleSpace`, `two_mul_card_mem_eq_one`, `lemmaU_edge`, `lemmaU_kept`, `lemmaU_hit` | bridge iff every $\mathbb F_2$-cycle vanishes there; a non-bridge lies in exactly half of the cycle space; $\mathbb E\vert F\cap D\vert=\frac12(\vert D\vert+t_D+\beta_D)$; the 4-cut hit count | that $E\setminus R$ is a tour is not stated; the ceiling $\frac12+\frac1{2n}$ is not formalized |
| `ChainLaw.lean` | `chain_slot`, `chain_law_card`, `chain_law` | the counting inequality of the Chain Law on $L+2$ slots | the classification of states is a hypothesis |
| `Envelope.lean` | `sum_prob`, `marginal`, `even_inner`, `even_corner` | the explicit law of Theorem E has total mass 1 and marginals $(1+\varepsilon)x$ | **marginal identity of a known lemma only**: no vertex type, no connectivity, no lower bound, no dual |
| `Crossing.lean` | `cost_le_crossing`, `two_mul_dual_le_lp`, `crossing_bound_lp`, `crossing_exists_lp` | the accounting step of Proposition X against $c\cdot x$ | accounting only; $y\ge0$ on all charged cuts is assumed |
| `Tours.lean` | `even_cut`, `odd_cut_usage`, `odd_cut_bound`; `matchTour_deg`, `matchTour_isTour_iff`, `not_connected_iff_cut_in_matching`, `matchTour_marginal`, `theoremM` | `odd_cut_bound`: **the odd-cut lemma for a cut consisting of $k$ chains** (every one of the $k$ edges crossing $S$ has the row $\mathbb E\,\mathrm{usage}\le\rho$, $k$ odd $\Rightarrow k+1\le\rho k$; parity only). `matchTour_isTour_iff`, `theoremM`: Theorem 6 (1) and (2) in the **equality form**, with $x$ hard-coded as 1 on $M$ and $\frac12$ off $M$, $M$ arbitrary; non-vacuous ($K_4$) | existence of a good law (Edmonds, connectivity); the inequality form of (2); (3a), (3b); Theorem 4H |
| `TwoParity.lean` | `ext_cut_ge`, `two_parity`, `min_join_le`, `path_plus_tour_le` | `two_parity`: Theorem 1 "only if" for terminals $a,b$ ($a=b$ allowed: Wolsey), **conditional on the single hypothesis `EdmondsJohnsonAt` for $G^+$**; `path_plus_tour_le`: **the accounting inequality only** of Corollary 1′ (`W` any even set, `T` any edge set with $c(T)\le c\cdot z$, `JC`, `JP` any edge sets at most as expensive as every join) | **Edmonds–Johnson is not proved in Lean** (the hypothesis is a true instance for every input, never contradictory, so `two_parity` is not vacuous; SKEPTIC T042); the converse; that $T$ is a tree and $W=\mathrm{odd}(T)$; tree-polytope domination; tourhood of $T+J$; shortcutting |

Reading note: the docstring of `TwoParity.lean` calls the path-plus-tour statement "Theorem 2"; that is the numbering
of T031 and is Corollary 1′ here. The Half-root Lemma (Theorem 2 of this report) is not in Lean.

Not formalized: Theorem 2 (Lean-sized given Edmonds–Johnson; it shares the gadget of Theorem 1), Theorem 3, Lemma
G3, Theorem 12, the Gluing Lemma, Theorem 7 (a), (b). The classical backbone asked for in `problem.md` item 6 is
therefore present only as: Wolsey's lemma conditional on Edmonds–Johnson, and the accounting of
tree + join $\le\frac32$ for two parities. Christofides–Serdyukov end to end is **not** in Lean.

---

## 7. Certification table (CRAFTSMAN T040 §5, counts corrected by him in T047, audit column after T042)

"Exact" = integer enumeration, or a rational law and a rational dual with equal values. "Disk" = the certificate is
stored. Scripts are in `work/`. **CHP** is defined in §2. "Entries" are lines of a census; isomorphic cores can
repeat, and the count up to isomorphism is given where it was computed.

| # | claim | instances | script | status | second check |
|---|---|---|---|---|---|
| 1 | $\rho_T=1+\frac1{3+2\sum1/\ell_i}$ on envelopes | 53, $n\le15$ | `craftsman_T011_envelope_exact.py` | exact | SKEPTIC T013; Theorem E |
| 2 | pointwise $2x$ identity false; ECR $=\frac13$ on $C+2M$ | $N=12,14$; 3,435 LPs | `craftsman_T011_cv_hunt.py`, `_verify_bruteforce.py` | exact | SKEPTIC |
| 3 | R($\frac43$), R($\frac32$), all roots, extreme $d$ | 118,777 data at $\frac43$, $\frac32$; 25,888 more at $\frac{22}{17}$, $\frac{40}{31}$, 1.49 (144,665 in all; coverage as in §4) | `craftsman_T016_rroot.py`, `_rroot_struct.py`, `_rroot_149.py` | exact, checked in rationals at run time, **no certificates on disk** | SKEPTIC T024 (spot checks) |
| 4 | $\mu^*(E)=\frac{\ell_{\max}}{2\ell_{\max}+1}$ | 16 envelopes; 69 classes | `craftsman_T016_mustar.py` | exact | none |
| 5 | Q false on $G_{27}$ | 421,875 + 455,625 spanning trees of the 18-vertex graph $H$ to which the count reduces; 3,000 random trees of each $G_{27}$ directly | `craftsman_T016_qkill.py` | exact | T027; Theorem T (proof, SKEPTIC T042) |
| 6 | SK-2 false for $p>\frac12$ | envelopes; $C+2M$, $N\le12$ | `craftsman_T016_sk2.py` | exact + hand proof | T027 |
| 7 | $\rho_\infty\le\frac43$, Conjecture 3P | 3,493 entries (at most 2,816 distinct points) | `craftsman_T020_rhoinf*.py` | exact | SKEPTIC T029, 75 cores (float); the inequality also by Villa et al. (§8) |
| 8 | $\rho_\infty$ on CHP $n=11$ | 2,000 of 4,973 | `craftsman_T020_rhoinf_chp.py` | exact, **incomplete** | none |
| 9 | $p^*(G_{27})=p^*(G_{18})=\frac56$; $q_B$, $q_J$ | 3 graphs; tables | `craftsman_T020_pstar27.py`, `_qB.py` | exact | **none** |
| 10 | SK-3: $\min\mathrm{ECR2}=\frac14$ | $n=5,6,7$ all; 40 graphs at $n=8$ | `craftsman_T020_sk3.py` | exact; $n=8$ a sample | none |
| 11 | HT-R($\frac43$), HT-R($\frac32$); $\rho_H$ | 52,068 pairs (22,713 + 29,355) | `craftsman_T027_htr.py`; verifier `_htr_verify.py` | exact, disk | verifier read by the SKEPTIC (T042): completeness and the flag `hier` checked with his own script on all 52,256 lines, verifier re-run on 1,610 lines; instances = CHP lists, 531 of 531 (`craftsman_T043_review_chp_list.py`) |
| 12 | cubic cores: chain-root table, SK-4, compactified R at core-vertex roots | 60 cores, 284 chains, 4,544 data (1,704 + 2,840) | `craftsman_T027_corestar.py` | exact | root-row lift: lemma read by the SKEPTIC (T042), the code not |
| 13 | Parity Theorem | 60 of 60 | `craftsman_T027_parity.py` | exact + proof | HERETIC T034 |
| 14 | junction value $\frac43$ at rigid 3-chain cuts | 30 of 30 sides | `craftsman_T027_junction.py` | exact | VISIONARY T037 (proof) |
| 15 | two-parity lemma, both directions, cost form; $c(P)+c(C)\le3\,\mathrm{LP}$; Lemma N | 750 instances, 276,320 triples; Lemma N: 9,959 trees in 13 runs (at most 12 graphs, 9,575 distinct trees, at most 1,500 sampled per graph) | `craftsman_T034_twoparity.py` | exact | is itself the second check of HERETIC's float run; proofs SKEPTIC T042 |
| 16 | $\pi^*$ | 222 instances | `craftsman_T034_pistar.py` | exact, disk | none, except $G_{27}$ (equals the bound of Theorem T) |
| 17 | matching-law census; rigid cores; $\rho_{PM}=\frac32$, $\rho_Z=\frac43$ | 3,742 entries (2,277 up to isomorphism); three rigid cores (six entries) | `craftsman_T034_matchcensus.py`, `_rigid_extra.py`; verifier `_matchcensus_verify.py`; `craftsman_T043_review_census_iso.py` | exact, disk | verifier (author's) recomputes $t$, $\rho_{PM}$, not $\rho_\infty$, not subtour feasibility; the six rigid entries recomputed by the SKEPTIC with his own code (T042; `skeptic_T041_rigid6_exact.py`) |
| 18 | necklace values $r=3..6$, both twists; vertex status (rank of the tight system) for $r=3,4,5$ only | 8 necklaces | `craftsman_T034_necklace.py`, `_necklace6.py` | exact | lower bound: SKEPTIC T042 (proof; exact minimum tour cost at $r=3,4$, `skeptic_T041_rigid.py`); the values at $r=5,6$: none |
| 19 | square parity lemma, vertex criterion | 732 cores | `craftsman_T034_square_vertex.py` | exact + proof | SKEPTIC T042 (proof) |
| 20 | $h\equiv0\iff\rho_{CV}=1$ | 13,850 cyclic pairs | `craftsman_T034_holonomy.py` | exact | none |
| 21 | Theorem HC on its class | 600 points + 600 controls | `craftsman_T034_uprime_exact.py` | exact | is the second check of VISIONARY's float run |

After T042 the rows that rest on the CRAFTSMAN's code alone are 4, 8, 9, 10, 16 (except $G_{27}$), 18 (the values at
$r=5,6$) and 20; in rows 3 and 12 the code beyond the spot checks.

**Float only** (no rational certificate): Z0 and PB (`craftsman_T027_pb.py`); the ARCHITECT's and SCHOLAR's early
matching-law runs (superseded by row 17); the INTUITIONIST's tables of T008, T012, T023, T032 and T039 (float LPs
over exact enumerations: TF, RE, Half-root LP, static form); the VISIONARY's interface LP of T037; the HERETIC's
runs of T006, T011 (ECR) and the bridge search of T034; the SKEPTIC's spot audits (float by design); the early LPs
of T002–T010.

**Statistical only**: SK-3 at $n=8$; the $n=11,12$ samples of row 3; the 1,180 $F+2M$ entries (rows 7, 17), the 732
square cores (row 19; labelled, repeats possible), the 750 instances of row 15 and the points of row 21 are random
samples with fixed seeds. The cubic cores (2, 5, 19, 85 graphs on 6 to 12 vertices) and the $C+2M$ cores are
exhaustive. In row 20, at $N=14$, "$\rho_{CV}=1$" is decided by exact Hamiltonian-hull membership.

---

## 8. Novelty, as reported by the SCHOLAR (T010, T016, T020, T028, T036, corrected in the review round T046)

"Apparently new" means: not in the papers listed as read and not found by the searches named in those turns. The
searches were short (two to six web queries per result and the papers below); the review round showed that such a
search can miss a directly relevant paper (the row of Theorem 3). "Weak" means one or two queries, or none beyond
the papers on disk.

**Read** (at least the cited sections): KKO 2007.01409 and 2105.10043 (abstract); Gurvits–Klein–Leake 2311.09072
(§2, §4.2); Klein–Taziki 2507.17999; Gupta et al. 2111.09290v2; Zhong 2102.04765; Boyd–Sebő 1705.02385;
Schalekamp–Williamson–van Zuylen 1107.1628; Haddadan–Newman 1907.02120; Haddadan–Newman–Ravi 1707.05387
(statements); Jin–Klein–Williamson 2211.04639, 2311.01950, 2607.01536 (abstract, grep); Cook–Hougardy–Petrich
2603.12995; Villa–Vercesi–Barta–Mastrolilli 2507.07003v3 and its $n+8$ draft (review round); Goemans 1995 (scanned
copy: Table 1, Theorem 6, §5–6); Carr–Vempala in the OSTI report 7891 (the 2000 version; "Lemma 6", "Theorem 7",
"Definition 3" are its numbering, the Math. Programming version was not opened); Boyd et al. 2008.03327 (§1–2);
An–Kleinberg–Shmoys 1110.4604 (App. A); Sebő 1209.3523 (§2); Sebő–van Zuylen 1604.02486 and Traub–Vygen 1808.10734
(in part); Mömke–Svensson 1104.3090 (statements); Kaiser–Škrekovski (DMTCS proceedings version, proofs omitted
there); Conforti–Fiorini–Pashkovich 1502.07714; Traldi 1307.8097; Kotrbčík–Škoviera 1501.07460 and Škoviera 1992
(statements). Abstract only: Song 2609.34600; Gupta–Sohrabi–Tunçel 2611.13585.

**Not opened by anyone on the council; a referee may find more there:** Boyd–Carr 2011, Benoit–Boyd 2008, Carr–Ravi
1998, Fonlupt–Naddef 1992 (known to us only as Theorem 6 of Conforti–Fiorini–Pashkovich), the Traub–Vygen book,
Cornuéjols–Naddef–Pulleyblank 1983/1985 (known only through Haddadan–Newman §1.3), Bouchet on truncated cubic
graphs, Blauth–Nägele 2212.03776.

**Classical theorems used but opened by no member:** Edmonds–Johnson (we read only its statement as quoted by KKO
§2; it is a hypothesis in Lean), Edmonds' matching polytope and Naddef–Pulleyblank (via SWvZ Lemma 3.1), Lovász's
splitting lemma (Proposition SO), Nash-Williams–Tutte (Theorem 6 (3b), step L4), Xuong's theorem (Lemma MG;
statement read in Kotrbčík–Škoviera and Škoviera 1992), Bouchet–Cunningham 1995 (Proposition BC), Hoogeveen 1991,
Barahona–Grötschel's inequality list.

**What Villa et al. prove, in our words** (SCHOLAR T046, read). Their $\mathrm{Gap}^+(x)$ is our $\rho_{CV}(x)$; their
bb-move is one subdivision step; their ancestors are vertices with no node of degree 2, our cores with $D$ = all
1-edges. Lemma 3: a subdivision step does not decrease $\rho_{CV}$. §5.2 and Theorem 4: a law on the core lifts to
every subdivision, the hole averaged over its positions, so $\rho_{CV}(x^{(\ell)})\le\max_e\mathbb E[\mathrm{usage}_e]$
for one optimal law. Theorem 5: gap $\le\frac43$ at all vertices with at most $n+6$ support edges ($n+8$ in the
draft; computer-aided: Python and Gurobi in the conference version, C++ and Gurobi in the draft; what the runs
bound is $\mathrm{Gap}^+$, which is what the next sentences use; no discussion of floating-point error found,
their code not read; the SKEPTIC re-read the definitions, Lemma 3, Theorems 4 and 5 and both tables at T049). They do
not have: the LP optimised over laws, the converse, the finite-$\ell$ coefficient, $\sup=\rho_\infty$, non-vertices.
*Convexity remark* (SCHOLAR T046; proven, two lines; second reader SKEPTIC, T049): a subtour point with at most $n+k$ support
edges is a convex combination of vertices with support inside its own, so their bound extends from vertices to all
such points. A cubic core on $N$ vertices has $N+\frac N2$ edges, and each of its subdivisions,
on $n$ vertices, has $n+\frac N2$. **Hence, given their computer-aided theorem in the $n+8$ form of the draft (an unrefereed preprint), $\rho_\infty\le\frac43$ on every cubic core with $N\le16$
(from the refereed $n+6$ statement: $N\le12$, of which $N\le10$ is safe as printed and $N=12$ needs the draft's
repair) and on every CHP class with $n\le11$ (from $n+6$: $n\le9$; as printed: $n\le8$): that is every one of the
3,493 cores of Conjecture 3P's evidence row; the cores $C+2M$ and $F+2M$ with $N=14$ and the CHP classes with
$n=10$ and more than $n+6$ edges need the draft.**

| result | verdict | closest reference; what was searched |
|---|---|---|
| Proposition X | known | Klein–Taziki Lemma 3.5; Goemans 1995; Carr–Vempala |
| Theorem E | known | Zhong Lemmas 6.2, 7.1; Benoit–Boyd (second-hand) |
| Truncation law (triangle cores at $\frac43$) | known | SWvZ §5; Boyd–Carr (second-hand) |
| Even subgraphs at $\frac23$ (Proposition ES, Lemma N) | known / folklore | Naddef–Pulleyblank via SWvZ Lemma 3.1 |
| Holonomy bit, the $2\times2$ type | known (dictionary believed) | JKW Definitions 8–9, Fact 6 |
| R(2) | known | 1-tree argument (Boyd–Sebő Lemma 1, Theorem 2) |
| Theorem 6 (1), (2) | known | SWvZ Theorem 3.2 and §5 |
| $\rho_\infty\le\frac43$ on cores with at most $N+8$ edges (every core computed here) | **known** up to $N+6$ edges (refereed; computer-aided, floating-point LP), claimed up to $N+8$ (unrefereed draft) | Villa et al., Theorem 5 ($n+6$), draft Theorem 6.1 ($n+8$), with the convexity remark for non-vertices (SCHOLAR; second reader SKEPTIC, T049) |
| Theorem 3, $\rho_\infty$, Proposition Mono | **partially known** (corrected in the review round) | Villa–Vercesi–Barta–Mastrolilli 2507.07003v3 Lemma 3, §5.2, Theorem 4; Haddadan–Newman Open Problem 1. Exact LP, converse and finite-$\ell$ form: apparently new, moderate |
| Theorem 6 (3a) and its class | apparently new as a hand proof and for cores with more than $N+8$ edges; the Petersen and Heawood cores are inside Villa et al. | SWvZ §5; Mömke–Svensson Thm 3.2; Haddadan–Newman Thm 1.7 |
| Theorem 6 (3b) (Theorem K), Corollary K′ | apparently new, moderate | Boyd–Sebő Lemma 2, Thms 11–12, Cor. 4; Traldi §5 |
| Theorem 5 | partially known | SWvZ Theorem 3.2; Goemans (lower bound) |
| Theorem 4 | partially known | Goemans 1995 Thm 6; Haddadan–Newman §6 ($k=3$) |
| Theorem 10 (N1–N3, AF, HC, HC₀) | apparently new, moderate | Fonlupt–Naddef (via CFP Thm 6); JKW |
| Lemma Fr | partially known, weak search | JKW states 3–4 |
| Theorem 1, Corollary 1′ | apparently new, moderate, small | AKS Lemmas 15–16; Sebő 2013 §2 |
| Theorem 8 (c) | apparently new, weak-moderate | Sebő–van Zuylen; Traub–Vygen 1808.10734 |
| R($\rho$), rebate form, HT-R, Gluing Lemma, Theorem 4H, rigid-cut gluing | apparently new, weak-moderate | KKO Lemma 2.23; Carr–Ravi (recalled) |
| Theorem 13 items 1–6 | apparently new, weak-moderate | Carr–Vempala Lemma 6; Goemans §5 |
| NB reduction | apparently new, weak | Boyd et al. 2008.03327 |
| Theorem 2 (Half-root Lemma) | partially known, weak | That the join needs a condition only at cuts the tree crosses an odd number of times is standard: Edmonds–Johnson as used by KKO §2 ("we only need to satisfy a constraint in the O-join for $S$ when $\delta(S)_T$ is odd"). The split-root gadget and the discount $W(E(u,S))$ were not found (1 query; KKO and Klein–Taziki grepped) |
| Theorem 7 (a), necklace law | partially known | The straight necklace with $r=k$ and all chains of $k$ edges is Boyd–Sebő's $k$-donut (§3, read): $\mathrm{OPT}=4k^2-2k+2$, $\mathrm{LP}\le3k^2+k$, ratio $\to\frac43$, Corollary 4. Jin–Klein–Williamson 2311.01950 use a graphic donut for $\frac{11}8$. The value $\frac{4r-6}{3r-4}$ for fixed $r$ and long chains, and its dual: not found (2 queries) |
| Theorem 7 (b), (c) (square parity lemma, vertex criterion) | apparently new, weak | 2 queries; Boyd–Sebő and Cook–Hougardy–Petrich grepped. Boyd–Carr 2011 and Benoit–Boyd 2008, the likeliest places, are unread |
| Theorem 11 (Lemma G3, Theorem D, C3, D$_H$) | apparently new, weak-moderate, with a classical ancestor | Haddadan–Newman §1.3 (read): Cornuéjols–Naddef–Pulleyblank glue Hamiltonian cycles over a 3-edge cut by matching three patterns; "it appears such a reduction is not known for TSP tours" (13 patterns, disconnection); their own gluing at critical cuts uses 8 patterns of Christofides-type tours. Ours is the exact criterion in the chain limit. 2 queries; CNP not opened |
| Theorem 12 (three-pairings lemma) | apparently new, weak | no dedicated query; neighbours are JKW Definition 10 (pattern region) and Haddadan–Newman's pattern count |
| Theorem T | the count is partially known, weak | Škoviera 1992 (read): Theorem 3.1, a cubic graph on $m$ vertices has a spanning tree with acyclic cotree, decay number $\frac m2-1$; Theorem 3.3 (Bouchet's theorem): every cotree of the truncation has at least $\frac m2-1$ components of odd size. Same family, same number, same kind of count. The statement about cotree bridges of the doubled, subdivided truncation and the ceiling $\frac{38}{27}$: not found (1 query) |
| Proposition SO | technique known; statement apparently new, weak | complete splitting-off at a vertex of a subtour point (Lovász, Mader, Frank) is used inductively in prize-collecting TSP (Blauth–Nägele 2212.03776, search snippet only) and for 2ECSS (Boyd et al. 2008.03327 §1–2, read). The closing condition with the number $\frac23$: not found (1 query) |
| Three rigid cores (six census entries); "rigid cores double no $\frac12$-edge"; $\rho_{PM}=\frac32$ there | apparently new (computational), no dedicated search | these cores have at most $N+8$ edges, so $\rho_\infty\le\frac43$ there is also in Villa et al.; the failure of matching tours is the council's |
| PL$^*$, its implication, the refutation of PL | not searched | written in T042 and the review round |
| Four-thirds on half-integral Carr–Vempala points | **open** | Boyd–Sebő Theorem 9; Klein–Taziki |

---

## 9. What remains open, and the programme for the next session

**Open, in order of how much rests on them.**
1. Any ratio below $\frac32$. Nothing here is a step that can be measured in $\varepsilon$. See "Distance to the
   target" in §1.
2. **G2**: R($\frac32$) for all $d$; by Corollary 2′ it is equivalent to the tree form with endpoint weights $W^T$
   that may depend on the tree. Conjecture TF asks in addition that $W^T=\frac32(x-d)$ for every tree; TF implies G2,
   and the converse is not known. Not proven for any new class of data; in particular not for $d=\frac23\chi_f$ with
   $\frac23\le x_f<1$, and not for half-integral $x$.
3. R($\frac43$) and HT-R($\frac43$): no proof in any non-trivial class; survive all certified tests.
4. Conjecture 3P and the necklace upper bound; for the upper bound the first cores not covered by Villa et al. have
   $N+9$ edges; the cores that are cyclic at no root (723 of 1,740).
5. Whether a hypothesis on side $A$ alone, weaker than (H$_A$), suffices in Theorem D$_H$ ((H$_A$) itself is
   sufficient and pathwise not necessary, §3.4); root-independence of $\rho_H$ (a mechanism, no proof; #160, #219).
6. The second readings listed next; the novelty searches of §8 are short, and five sources remain unread.

**Still single-reader after T042 and the review round** (T042 §7, updated; **updated again by the SKEPTIC's last
reading, T049**: items 1, 2, 4, 5 and the bound of item 3 were read line by line and found sound, and the computation
of item 6 was read; they are kept in the list, marked, so that the history stays visible. What is single-reader after
T049: the float conjectures of item 3, the reading of item 6, items 7, 8, 9). No statement labelled "second reader" in
§3 depends on an item of this list, except where the text says so.
1. *Theorem HC₀, "if"* (Theorem 10): the bijection argument was written out in full only in the review round, by
   its author (VISIONARY T044 §E); the SKEPTIC re-derived it in outline under (Max) and hand-checked two examples
   (T035); 13,850 exact pairs support it. **Read line by line by the SKEPTIC, T049: sound** (the invariant, the
   marginals, and the use of $h_S=0$ at the last child of a vertex-free set were re-derived).
2. *HT($\frac32$)* (Theorem 8 (d)): two-line proof displayed in §3.3. **Read by the SKEPTIC, T049: sound.**
3. *The necklace bound* "some $\frac12$-edge has probability $\ge\frac{r-1}r$" (INTUITIONIST T039 §5; §3.3). **Read by the SKEPTIC,
   T049: sound for a ring of $r$ squares** (two squares used through their rung pairs would cut the ring into two
   cycles). The conjectures TF and RE are float only (448 data).
4. *The minimax remark* (HERETIC T034 §3; Theorem 13 item 4), narrowed by its author in the review round. **Read by
   the SKEPTIC, T049: sound** (a finite set of tours against a compact convex set of normalised costs).
5. *Written in the review round, each by its author, each a few lines; all read by the SKEPTIC in T049 and found
   sound (PL$^*$(2) for pieces with at least three vertices):* PL$^*$(2), the
   unique pair law of $K^{(4)}_{4/3}$ per datum, and the lower bound 2 for an interface blind to the root direction
   (VISIONARY T044); "the unscoped form of T039 §2.3 carries no bound on $\rho$" and the static count at general
   $\rho$ (INTUITIONIST T043); the convexity remark that extends Villa et al. from vertices to points (SCHOLAR T046).
6. *"An independent choice gives exactly $\frac32$" in the hierarchical form* (§3.5, "One sentence"): the computation
   at the port was read by the SKEPTIC, T049, and is correct in its model (boundary state = the tree's pair); the
   reading "a correlation of $0.01$ in every piece" stays **believed**; the audited statement is Lemma U with its
   ceiling.
7. *Computations that rest on the CRAFTSMAN's code alone:* §7 rows 4, 8, 9, 10, 16 (except $G_{27}$), 18 (the values
   at $r=5,6$), 20; in rows 3 and 12 the code beyond the spot checks; the generator's value $\rho_\infty=\frac43$ on
   791 census entries (row 17).
8. *Imports opened by no member:* Edmonds–Johnson (a hypothesis in Lean), Edmonds' matching polytope and
   Naddef–Pulleyblank, Lovász's splitting-off (Proposition SO), Nash-Williams–Tutte (Theorem 6 (3b)), Xuong
   (Lemma MG).
9. *"A maximal laminar family is the full tight family"* (T029): still **believed**, proof owed; no row depends on
   it.

Read twice but not by the auditor of the session: PL$^*\Rightarrow$ HT-R (author SKEPTIC T042; readers INTUITIONIST,
one pass, and VISIONARY, line by line, review round); hierarchy $\ge$ compactification in full (author SKEPTIC T042
§6; reader VISIONARY); "$\frac12G_\Gamma$ is a subtour point" (author SKEPTIC T042 §2; reader HERETIC).

**Programme A (VISIONARY T037, corrected by the SKEPTIC T042): the Piece Lemma PL$^*$.** Subtour points, pieces and
ports are read on multigraphs (contractions create parallel edges). A *piece* $(P,r)$ is a subtour point on at least
three vertices with a root $r$ and no tight set avoiding $r$ other than singletons and $V-r$. A *port* is a triple $(B,x|_B,B_{out})$ with
$B_{out}\subseteq B$.

*A rule $K$ assigns to every port $(B,x|_B,B_{out})$ a set of laws on even multisets of $B$, with*
*(A1) $K(B,B_{out}')\subseteq K(B,B_{out})$ for $B_{out}\subseteq B_{out}'$ (antitone), and*
*(A2) for every datum $(x,u,d)$ some law in $K(\delta(u),\emptyset)$ has marginals $\le\rho(x-d)$.*
***PL$^*$($\rho$):** there is such a rule for which every piece $(P,r)$ and every $\nu\in K(\delta(r),\emptyset)$ admit
a law on tours with $F-r$ connected, root law $\nu$, $\mathbb E\,\mathrm{mult}\le\rho x$ off the root, and law of
$F\cap\delta(v)$ in $K(\delta(v),E(v,r))$ for every $v\ne r$.*

**Proven** (SKEPTIC T042 §3; readers INTUITIONIST, one pass, and VISIONARY, review round): PL$^*$($\rho$)
$\Rightarrow$ HT-R($\rho$) $\Rightarrow$ gap $\le\rho$. *Proof.* Claim $Q(x,u)$: for every subtour point, root $u$ and
$\nu\in K(\delta(u),\emptyset)$ there is a law on tours hierarchical w.r.t. $u$ with root law $\nu$, mean
multiplicity $\le\rho x$ off the root, and law of $F\cap\delta(v)$ in $K(\delta(v),E(v,u))$ at every $v\ne u$.
Induction on $|V|$. If $x$ is not a piece, take a **minimal** non-singleton tight $S\not\ni u$, $S\ne V-u$.
$Q(x/S,u)$ gives a law whose boundary law at the contracted vertex lies in
$K(\delta(S),E(S,u))\subseteq K(\delta(S),\emptyset)$ by (A1). By minimality $x/\bar S$ is a piece, so PL$^*$ gives a
law with exactly that root law and, at $v\in S$, boundary law in $K(\delta(v),E(v,\bar S))\subseteq K(\delta(v),E(v,u))$
(antitone, since $E(v,u)\subseteq E(v,\bar S)$). The two laws agree on the boundary multiset, so the Gluing Lemma
(Theorem 9 (a), crossing sets included) glues them; marginals inside $S$ come from the piece, on $\delta(S)$ and
outside from the outer law; the types $E(v,u)$ of $v\notin S$ are unchanged by the contraction. If $x$ is a piece
the claim is PL$^*$ itself. HT-R($\rho$) follows from (A2) (a law with marginals $\le\rho(x-d)$, total 2 and no empty
state is a pair law with marginals exactly $\rho(x-d)$). $\square$

**What is known about PL$^*$.** PL$^*$(2) holds: take $K(B,B_{out})$ = all laws on non-empty doubled multisets $2A$,
$A\not\subseteq B_{out}$, and tours $2A+2T'$ with $T'$ a spanning tree of $P-r$; this is R(2) (VISIONARY, review
round; second reader SKEPTIC, T049: every $v\ne r$ has a tree edge off $E(v,r)$ because $|P-r|\ge2$). For every $\rho<2$, PL$^*$($\rho$) implies HT-R($\rho$), which is unproven already at $\frac32$
for extreme $d$. **So PL$^*$ is known at no $\rho<2$. Hoped: PL$^*$(1.49).** The form of T037 is false for every
$\rho<2$ (§5, item 11). Price of the repair: a piece must accept all of $K(\cdot,\emptyset)$ at its root and emit
into the smaller $K(\cdot,E(v,r))$; whether such a rule exists at $1.49$ is exactly as open as before.

*Candidates.* At 3-chain cuts the forced uniform point works at every $\rho$ (Theorem 11). At a port of four
half-edges the candidate is the polytope
$K^{(4)}_\rho=\{\nu:\ \nu(\text{even for }g)\le\rho-1\ (g=1,2,3),\ \mathbb E\,m_h\le\frac\rho2,\ \nu(\mathrm{supp}\subseteq B_{out})=0\}$
(antitone in $B_{out}$; defined for ports of four half-edges, so for half-integral points only; **no candidate rule
exists for ports of general points**). At $\frac43$ it is a proper face: the three pairing masses are forced to equal
$\frac13$, and for each datum, with $w=\frac43(x-d)$, there is exactly one pair law, $a_{ij}=\frac{w_i+w_j}2-\frac13$
($\ge0$ because $w_k+w_l\le\frac43$), so (A2) holds there (VISIONARY, review round; second reader SKEPTIC, T049); at $1.49$ it has
interior points (the uniform law on the six pairs). Float evidence, one port
(`work/visionary_T034_interface.py`): one common law serves seven inner and four outer pieces at $1.3333$, and at
$1.45$, $1.49$ the mass of 4-crossing states in a common law ranges over $[0,\rho-1]$.

*Base cases not solved:* a general piece, which is where near-tight cuts live and where the known proofs for general
metrics work (T037). $\rho_T(x)$ is discontinuous in $x$, and a near-minimum cut of $x$ is a tight cut of a
neighbouring point (T009).

*Direct tasks:* (a) the emission-closure LP of $K^{(4)}_{1.49}$ on all half-integral pieces with at most 7 vertices,
all ports of a piece at once; (b) the same at 3-ports of weights $(1,\frac12,\frac12)$; (c) the max-entropy
candidate: the tree is a product over pieces, so only the join's boundary law is free. **Warning carried from
T014:** closure across levels is where the symmetric rules died at $\frac43$; the present evidence is at one level
only.

**Programme B (INTUITIONIST T039): TF by exchange.** Prove Conjecture TF with trees of degree 1 or 2 at dead ends,
pairing each tree that is odd at a deficient cut with one that is even there (one edge swapped) and moving join weight
$\frac12$ of the swapped edge. Expected on $K_5/2$ to give the law on two complementary Hamiltonian paths (believed, not
worked out). Success would prove R($\frac32$), that is, close G2. **It would not go below $\frac32$.**

**Programme C (HERETIC T025, T034): change the relaxation. An exploration with no evidence yet.** Every object of
this session is a law on tours inside $\mathrm{supp}(x)$ for one fixed $x$, measured against the subtour bound, and
for such objects the cost cannot improve the worst-case ratio against that bound (Theorem 13 item 4). A handle that
is not $x$-only is to change the relaxation. The parity value $1+\frac1k$ of Theorem 5 is the strength of the
$k$-path inequality, which is valid for tours (Goemans 1995, Theorem 6 and Table 1, read by the SCHOLAR, T028; not
opened by the HERETIC); ladder envelopes satisfy every blossom inequality and violate a comb with three fat teeth by
1 (Proposition LE). *Proposal PP (hoped):* $P^+$ is the subtour polytope cut by the path and comb inequalities whose
teeth and handles are tight sets, with a bounded number of teeth. The first test is to list which of the 60 cubic
cores with $N\le10$ lie in $P^+$ and the largest $\rho_\infty$ among them. **It was not run (T040).** A good outcome
would show only that the known $\frac43$ mechanisms are cut off. It would not bound the gap of $P^+$, whose vertices
are not the cores studied here. Polynomial separation for a bounded number of teeth is recalled (Carr 1997), not
opened. There is no rounding theorem against $P^+$. A stronger bound changes the analysis and not the algorithm:
Christofides is tight at $\frac32$ against OPT itself. For combs alone the gap stays at least $\frac65$: Goemans 1995
§5 (read at T028) already shows that all comb inequalities close at most a third of the gap on his 3-path costs,
with the caveat on degree constraints of his §6.

**Lean next:** Theorem 2 from the gadget of `TwoParity.lean`; Lemma G3 (partitions of a 3-set); Theorem 12
($\mathbb F_2^4$); the inequality form of Theorem 6 (2); Theorem 7 (a).

---

## 10. Credits by member

- **VISIONARY**: crossing form (T003); the rooted form R($\rho$), R(2), spread R (T015); hierarchical tours and the
  Gluing Lemma (T021); the cycle-cut normal form, Lemma AF, Theorems HC and HC₀, the holonomy reading, Lemma Fr,
  HT($\frac32$) (T030); Lemma G3, Theorem D, Lemma C3, Theorem D$_H$, the three-pairings lemma, PL($\rho$) (T037;
  false as worded, §5); PL$^*$(2), the pair law of $K^{(4)}_{4/3}$, HC₀ "if" in full, second readings of
  PL$^*\Rightarrow$ HT-R and of hierarchy $\ge$ compactification (T044).
- **INTUITIONIST**: crossing form, Lemma TC, the removal form and H($p$) (T008); Lemma U, the ceiling
  $\frac12+\frac1{2n}$, Conjectures Q and CB (T012); Lemma TEJ, the parity budget, Lemma S, PB (T023); Theorem K,
  Corollary K′, Propositions Mono and ES, $\rho_Z$ and its refutation on the Wagner core, the necklace law (T032); the
  Half-root Lemma and Corollary 2′, Proposition SO, Conjectures TF and RE, necklace against holonomy (T039); the
  reasons in the story, a reading of PL$^*\Rightarrow$ HT-R (T043).
- **HERETIC**: ECR, ECR2′ and its refutation, the Chain Law (T006, T014); Proposition CR, Lemma CP, Corollary PR, the
  no-free-lunch lemma, Lemma D, Proposition LE (T025); the two-parity lemma, Lemma N, the NB reduction (T031);
  Theorem T, the minimax remark, second reading of the Parity Theorem, Proposal PP (T034); "Distance to the target",
  second reading of "$\frac12G_\Gamma$ is a subtour point" (T045).
- **CRAFTSMAN**: every exact computation and certificate of §7; the laminar form (T005); the laws read from data: the
  envelope law (T011, before Theorem E), the critical mass $\mu^*$ (T019), Law 2 and the ladder law (T026); the
  refutations of the pointwise identity, Q, SK-2, FKS(i) and $\rho^*=1+\frac1k$; the Odd-Cut Lemma (independently),
  the hierarchical odd-cut lemma, the Parity Theorem, rigid-cut gluing (T026, T033); the necklace bound, the square
  parity lemma and vertex criterion (T040); the recount of every table and the census up to isomorphism (T047).
- **SCHOLAR**: the map of the frontier (T002, T010); Lemma J, Lemma MG (T016, T020); the Wagner core against the
  matching law (T028); every novelty verdict of §8; the 7-vertex point separating Theorem HC from Fonlupt–Naddef;
  Proposition BC (conditional) (T036); the late finding of Villa et al. and the correction of the verdict on
  Theorem 3, the convexity remark (T046).
- **SKEPTIC**: the audits of T013, T018, T024, T029, T035 and the closing audit T042; the rebate form; SK-2,
  SK-3, SK-4; the Odd-Cut Lemma (T024); the truncation law; hierarchy $\ge$ compactification (T029, in full T042);
  the inequality form of Theorem M, hypothesis (Max), the iff form of Theorem HC₀, the 36-vertex cores (T035); the
  refutation of PL as worded, PL$^*$ and the proof PL$^*\Rightarrow$ HT-R, "$\frac12G_\Gamma$ is a subtour point",
  the independent recomputation of the rigid cores (T042); the last reading, with the second readings of Theorem
  HC₀ "if", HT($\frac32$) and the short proofs of the review round (T049).
- **ARCHITECT**: Theorem E re-proved with an explicit dual, the Subdivision Lemma and $\rho_\infty$ (T017); Theorem M
  (T027); the six Lean files (T009, T022, T038); the stock-takes (T009, T017, T027) and this report (T041, T048).

Notebook: `notebook/verified.md` V-112 to V-135 (V-131 to V-133 by the SKEPTIC at T042; V-135: the second readings of
T049; V-134: the statements of
C-091 promoted after the audit; V-112, V-121, V-132 carry the corrected counts); `notebook/conjectures.md` C-073 to
C-092 (C-091: status of the formerly single-reader proofs, entry by entry after T042; C-092: PL$^*$ and Proposal
PP); `notebook/dead_ends.md` D-058 to D-072 (D-072: PL as worded in T037).
