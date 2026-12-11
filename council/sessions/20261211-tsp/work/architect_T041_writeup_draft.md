# Metric TSP below $\frac32$: the compactified core, the rooted form, and where Christofides–Wolsey loses

*Council Ouroboros, session `20261211-tsp`. **Progress report, draft of the ARCHITECT after T040**; the SKEPTIC's
audit of the single-reader rows (T041) and the review round are still to be folded in.*

**The target was not reached.** The council did not find a polynomial-time algorithm for general metric TSP with a
proven ratio below $\frac32$ beyond what is known (Karlin–Klein–Oveis Gharan, $\frac32-\varepsilon$ with
$\varepsilon>10^{-36}$), and it did not prove any integrality-gap bound below $\frac32$ for general metrics or for all
half-integral points. **Nothing in this report improves a published approximation ratio.** What the report contains is
a set of exact structural statements about where the Christofides–Wolsey analysis loses, a few class statements at
$\frac43$ for particular families of LP solutions, a rooted conjecture that survived every certified test, a list of
refuted shortcuts, and six Lean files.

*Every claim carries one label:*
- ***Lean**: compiled in `lean/Ouroboros/TSP/`, no `sorry`, standard axioms (`propext`, `Classical.choice`,
  `Quot.sound`; checked with `tools/leancheck.py --axioms` at T022 and T038; `lake build Ouroboros.TSP` re-run
  when this draft was written, "Build completed successfully"). A Lean label covers exactly the statement in the
  table of §6, hypotheses included;*
- ***proven (second reader X, Tnn)**: a complete paper proof that a member other than its author read line by line
  in the named turn;*
- ***proven (single reader, audit pending T041)**: a complete paper proof that only its author has read so far.
  "T041" names the SKEPTIC's audit, which ran in parallel with this draft (files `work/skeptic_T041_*`); the
  announcement of the draft itself took transcript number T041, so the audit appears under a later number;*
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
$1.5$ for general distances. In 2020 Karlin, Klein and Oveis Gharan beat it, by an amount so small that it has 36
zeros after the decimal point. João asked the council to try for $1.49$.

**We did not get $1.49$, or any improvement on what is published.** Here is what we did and found.

**The yardstick.** All these proofs compare the trip to a "fractional trip": a way of using each road a fraction of
a time so that every city is entered and left once on average and no group of cities is cut off. The hard cases
are fractional trips made of roads used fully and roads used half. The $1.5$ comes from a simple recipe: the tree
costs at most one fractional trip, and half a fractional trip always pays for the repair.

**Stretching the full roads.** Our first tool is to replace every fully used road by a very long chain of short
roads. On a long chain a trip has only three choices: walk it once, walk it twice, or leave a hole in it, and a
hole costs as much as walking twice. This turns a family of infinitely many maps into one finite puzzle on the
small map we started from. We proved that the puzzle has the same worst case as the original question on every
family closed under stretching.

**Where the number $\frac43$ comes from.** The conjectured truth is $\frac43$, not $\frac32$. In the stretched puzzle
we can say exactly why $\frac43$ appears: when two regions are joined by three chains, a round trip must cross an
even number of times, so one chain in three is walked twice or broken. That is a parity fact and it is checked in
Lean. If one forgets that the trip must be in one piece, parity is the whole story: the answer is exactly
$1+\frac1k$ for the smallest odd number $k$ of chains joining two regions. Connectedness adds a second, slower
mechanism (long "necklaces" of squares), which approaches $\frac43$ without reaching it.

**What we could prove at $\frac43$.** For some families of fractional trips we proved the bound $\frac43$, for all
their stretchings at once. The method is twenty years old (choose a perfect matching at random, each road with
probability one third); what we added is the exact condition under which the result is in one piece, and one new
family that this covers. In a second family (squares joined by full roads, with no necklace) we proved $\frac43$
with a trip that walks no road twice; a later check showed that this family contains none of the corner points of
the yardstick, so it says nothing about the worst cases.

**A statement that survived everything.** We formulated a stronger conjecture with a "refund": pick any city, and
remove from the budget a fixed share of the roads at that city; a trip within the reduced budget should still
exist. If true at $\frac43$ it gives the $\frac43$ conjecture, and it is built to be proved piece by piece, because
the refund is exactly what one piece of the map must promise its neighbour. It passed about 145,000 exact tests.
A stricter version passed 52,068 more, and every one of those certificates was checked again by a second program
(written by the same member). We proved the statement only at the level of Christofides ($\frac32$, for refunds
that are spread out), which is no gain.

**Why the simple ideas stop at $1.5$.** We proved several "no shortcut" statements, each with a number. A repair
plan that does not look at the tree is stuck at $\frac32$ exactly. A rule for joining two pieces of the map that does
not know how the inside of a piece is wired costs at least $\frac43$, and one that does not know where the outside
leads costs $2$. When the random choices in neighbouring pieces are independent the count comes out at exactly
$\frac32$; to reach $1.49$ they must be correlated by about one part in a hundred, in the right direction. Many of
our own conjectures were refuted by explicit small maps (§5 lists them), and each refutation says what the right
statement must remember.

**Where this leaves the problem.** The next attempt has one precisely stated missing lemma (a rule for what a piece
may promise its neighbours, called PL below), a list of what that rule must know, and a second proposal that goes
the other way: stop improving the trip and improve the yardstick instead.

---

## 1. The target, precisely, and where it stands

**Problem** (`problem.md`). Given a metric $c$ on $n$ points, the subtour (Held–Karp) LP is
$\min c^\top x$ subject to $x(\delta(v))=2$, $x(\delta(S))\ge2$, $x\ge0$. Christofides–Serdyukov and
Wolsey / Shmoys–Williamson: a tour of cost $\le\frac32\,\mathrm{LP}$. Frontier on 2026-12-11 (checked by the SCHOLAR, T002,
T010): $\frac32-\varepsilon$, $\varepsilon>10^{-36}$ (KKO), for the algorithm and for the integrality gap; half-integral
points $1.4978$ (Klein–Taziki 2025); the gap is at least $\frac43$ and conjectured equal to $\frac43$.

**Target**: ratio or gap $\le1.49$ for general metrics. **Not reached, and no intermediate ratio was proven**:
not for general metrics, not for all half-integral points, not for graphic metrics.

**What was delivered** (in the order of the fallback list of `problem.md`): item 4, structural statements on where
$\frac32$ is lost (§3.5, §5); item 5, certified computations (§7); item 6, Lean pieces of the backbone (§6), among
them Wolsey's lemma in a two-terminal form, conditional on the Edmonds–Johnson theorem as a named hypothesis;
towards item 2, bounds of $\frac43$ at particular families of half-integral LP solutions (§3.2), one of them not
covered by the class results the SCHOLAR has read.

---

## 2. Setting and notation

Throughout, $x$ is a *subtour point*: a feasible solution of the LP above on a vertex set $V$; $\mathrm{supp}(x)$ is its
support graph. A set $S$ is *tight* if $x(\delta(S))=2$.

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

---

## 3. Results

### 3.0 Summary

| # | statement | label |
|---|---|---|
| 1 | Two-parity lemma: the $s$–$t$ form of Wolsey's lemma, with converse; $c(P)+c(C)\le3\,\mathrm{LP}_{path}$ | "only if": **Lean** given Edmonds–Johnson; "if" and the corollary: proven (single reader, audit pending T041); checked exactly on 750 instances |
| 2 | Half-root Lemma: exact join condition at a root of degree 2 | proven (single reader, audit pending T041); checked (float) on 468 data |
| 3 | Subdivision Lemma, $\rho_\infty$, monotonicity | proven (second reader SKEPTIC, T024, T035) |
| 4 | Odd-Cut Lemma $\rho_\infty\ge1+\frac1k$ | **Lean**; hierarchical form: proven (single reader, audit pending T041) |
| 5 | Parity Theorem: without connectivity the value is exactly $1+\frac1k$ | proven (second reader HERETIC, T034); checked exactly 60/60 |
| 6 | Theorem M (matching law) with two sufficient conditions | (i), (ii): **Lean**; all parts proven (second reader SKEPTIC, T035); construction **known** |
| 7 | Necklaces: lower bound for all $r$; square parity lemma and vertex criterion | proven (single reader, audit pending T041); values checked exactly for $r\le6$ |
| 8 | Rooted form: R(2), spread R($\frac32$), chain roots | proven (second reader SKEPTIC, T018, T029) |
| 9 | Gluing Lemma for hierarchical tours; hierarchy $\ge$ compactification | Gluing: proven (second reader SKEPTIC, T029); the inequality: proven (single reader, audit pending T041) |
| 10 | Cycle-cut normal form, Theorem HC, Theorem HC₀ (with (Max)), Lemma Fr | proven (second reader SKEPTIC, T035) |
| 11 | Lemma G3 and Theorem D at a 3-chain cut | proven (single reader, audit pending T041) |
| 12 | Three-pairings lemma | proven (single reader, audit pending T041) |
| 13 | Structural lemmas on where $\frac32$ is lost | proven (second reader SKEPTIC, T013–T029), two of them **Lean** |
| 14 | Lemma N, NB reduction, Theorem T (ceiling $\frac{38}{27}$ of the edge form) | proven (single reader, audit pending T041) |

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
*Label.* "Only if": **Lean** (`TwoParity.lean`, `two_parity`), with Edmonds–Johnson for the extended graph as the
hypothesis `EdmondsJohnsonAt`. "If": proven (single reader, audit pending T041). Checked exactly by the CRAFTSMAN
with independent code (T040 row 15; `work/craftsman_T034_twoparity.py`, `.out`): 750 instances, $n=5,6,7$, every even
$W$, 276,320 triples $(z,c,W)$, maximum ratio exactly 1, attained 35,952 times; "if": 750 of 750 infeasible points
refuted.

**Corollary 1′ (HERETIC T031).** For a metric $c$, one minimum spanning tree $T$, the Christofides tour
$C=T+J_{\mathrm{odd}(T)}$ and the Hoogeveen path $P=T+J_{\mathrm{odd}(T)\triangle\{s,t\}}$ satisfy
$c(P)+c(C)\le3\,\mathrm{LP}_{path}(c;s,t)$. *Proof:* $c(T)\le c\cdot z$ (an $s$–$t$ feasible $z$ dominates a point of the
spanning-tree polytope) and Theorem 1 with $W=\mathrm{odd}(T)$. *Label:* proven (single reader, audit pending T041); the
accounting is **Lean** (`path_plus_tour_le`; tree domination and tourhood of $T+J$ are hypotheses or not formalized);
checked exactly on the same 750 instances (maximum exactly 3, 30 equalities). Novelty: apparently new, small
(sharpens An–Kleinberg–Shmoys Lemmas 15–16; the Traub–Vygen book was not opened).

**Theorem 2 (Half-root Lemma; INTUITIONIST T039).** Let $u$ be a root, $V'=V-u$, $T$ a spanning tree of $V'$,
$y\ge0$ on $E(V')$ and $W\ge0$ on $\delta(u)$ with $W(\delta(u))=2$. Then $(y,W)$ dominates on $E(V')$, and equals on
$\delta(u)$, a convex combination of $\chi^J+\chi^{us}+\chi^{ut}$ with $T+\{us,ut\}+J$ a tour, iff
$$y(\delta(S))+W(E(u,S))\ \ge\ 1\qquad\text{for every }S\subset V'\text{ with }|\delta_T(S)|\text{ odd}.\tag{$*$}$$

*Proof.* "If": split $u$ into $u_1,u_2$, each joined to every neighbour $a$ with weight $\frac12W_{ua}$, and ask for
joins odd on $\mathrm{odd}(T)\cup\{u_1,u_2\}$. A cut containing exactly one $u_i$ has weight $y(\delta(S))+1$; a cut
containing none or both is odd iff $S$ is $T$-odd and has weight $y(\delta(S))+W(E(u,S))$ or the same for the
complement, which is $(*)$. Edmonds–Johnson; each join has exactly one edge at each $u_i$ because the weight there is
exactly 1. Identify $u_1,u_2$ and use that a tour with root degree 2 is $T+\{us,ut\}+J$ (Lemma TEJ, §3.5). "Only if":
for $T$-odd $S$ the join crosses $\delta(S)$ whenever $s,t$ are on one side, and
$\Pr[s,t\text{ separated}]\le W(E(u,S))$. $\square$

So there is **no condition at all on cuts that the tree crosses an even number of times**, and a discount at cuts
that separate usable neighbours of the root. *Label:* proven (single reader, audit pending T041). Checked (float):
the LP of the lemma equals the tour LP with root degree 2 to $10^{-14}$ on 468 data (26 + 20 small, 422 extreme data
of the 13 CHP classes with $n=8$; `work/intuitionist_T034_lemmaG.py`). Consequences are in §3.3 and §3.5.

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

**Theorem 4 (Odd-Cut Lemma; SKEPTIC T024 and CRAFTSMAN T026 independently).** If a vertex set of the core is left by
exactly $k$ support edges, all chains, $k$ odd, then $\rho_\infty\ge1+\frac1k$.

*Proof.* A tour crosses the cut an even number of times. With $k$ odd the chains cannot all be single, so the total
usage on the cut is at least $(k-1)+2$. A law with mean usage $\le\rho$ on each chain gives $k+1\le\rho k$. $\square$
*Label:* **Lean** (`Tours.lean`: `odd_cut_usage`, `odd_cut_bound`). Partially known: Goemans 1995 Theorem 6;
Haddadan–Newman §6 for $k=3$ (SCHOLAR T036).

**Theorem 4H (hierarchical odd-cut; CRAFTSMAN T033).** If the support edges of $\delta(S)$ split into $k$ bundles
$E(A_i,B_i)$, $k$ odd, $A_i\subseteq S$, $B_i\subseteq V\setminus S$ tight, $x(E(A_i,B_i))=1$, $u\notin A_i\cup B_i$, then
$\rho_H(x,u)\ge1+\frac1k$. *Proof:* $A_i\cup B_i$ is tight, so a hierarchical tour uses every bundle; parity as above.
*Label:* proven (single reader, audit pending T041).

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
   necklace cut exists, $x$ is a convex combination of Hamiltonian cycles.

*Proof.* (1) At a vertex, $N$ contains its $M$-edge (degree $2+2$) or one of its two $F$-edges (degree $1+1$). The
support of $F_N$ is $H-(N\cap F)$. (2) $\Pr[\text{chain doubled}]=\Pr[e\in N]$, chains are never omitted, and
$\Pr[f\in F_N]=1-\Pr[f\in N]\le\rho\cdot\frac12$; apply Theorem 3. (3a) $N$ is bad iff $N\cap F\supseteq\delta(S)$ for
some $S$, and a subset of a matching is a matching; in a bridgeless cubic multigraph the all-$\frac13$ vector is in
the perfect matching polytope. (3b) is proved in T032 by four lemmas: a Kotzig switch (L1), tree switching (L2), the
cuts of the trail graph are the necklace cuts (L3), and Nash-Williams–Tutte on the doubled trail graph (L4;
recalled, not opened). $\square$

*Label.* (1), (2) with marginals $\frac13$: **Lean** (`Tours.lean`: `matchTour_deg`, `matchTour_isTour_iff`,
`matchTour_marginal`, `theoremM`); existence of the law is a hypothesis there. All parts: proven (second reader
SKEPTIC, T035; exact check on 278 cores, `work/skeptic_T034_thmM.py`; (3b) on 500 random square cores, 250 of them
with (H3), and on 120 cores with 36 vertices, `work/skeptic_T034_thmK.py`). *Novelty* (SCHOLAR T036): (1), (2) are **known**, Schalekamp–Williamson–van Zuylen
Theorem 3.2 and their §5 remark, word for word; ours are the connectivity criterion as a statement, condition (3a),
the reading for all subdivisions, and the class: cores on the Petersen graph, the dodecahedron and the Heawood graph
satisfy (3a) and are neither triangle points, square points nor cycle-cut instances. (3b) is apparently new; Boyd–Sebő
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
square, and no square vertex satisfies (H3).

*Proof of (a).* Cost 1 on the $2r$ rail half-edges, $r-2$ on both chains of one link, 0 elsewhere:
$c\cdot x=3r-4$. Contract the free edges: a cycle of $r+1$ nodes whose edges are $r$ rail digons and one chain digon,
and all digons carry the same parity. Even: the chain digon is charged $\ge2(r-2)$ and at most one rail digon is empty,
cost $\ge2(r-2)+2(r-1)$. Odd: the chain digon is charged $3(r-2)$ and every rail digon $\ge1$, cost $\ge3(r-2)+r$.
Both are $4r-6$. $\square$ *Proof of (b).* $x(\delta(S))=2$ allows (number of $\frac12$-edges, number of 1-edges) in
$\{(4,0),(2,1),(0,2)\}$; in case $(2,1)$ no other square is cut, $|S|$ is even, and a perfect matching sends an even
number of edges out of an even set, not one. So $(4,0)$, and the second square is also met in two vertices. $\square$
(c) follows by solving the tight system: one free alternating parameter per square, one sign relation per two-square
necklace cut.

*Label:* (a), (b), (c) proven (single reader, audit pending T041). Checked exactly: $\rho_\infty=\frac65,\frac54,
\frac{14}{11},\frac97$ for $r=3,4,5,6$, both twists, equal to the bound (`work/craftsman_T034_necklace.py`,
`_necklace6.py`); (b), (c) on 732 square cores with $r\le4$, 76 vertices, 139 cores with (H3), none a vertex
(`work/craftsman_T034_square_vertex.py`). The upper bound for all $r$ is a conjecture (§4). The necklaces are
Boyd–Sebő's tight examples (SCHOLAR T036); the exact $\rho_\infty$ and the dual are ours.

**Two mechanisms.** $\rho_\infty\to\frac43$ along necklaces, which have no odd cut of chains at all. So $\frac43$ is
reached by parity at a 3-cut (attained) and approached by connectivity around a long necklace (not attained).

### 3.3 The rooted form and the hierarchy

**Theorem 8 (what is proven about R).**
(a) R($\rho$) implies integrality gap $\le\rho$ (drop $d$). R(2) holds (tree doubling at a root; **known** as the 1-tree
argument). *Proven* (VISIONARY T015; second reader SKEPTIC T018, T029).
(b) *Spread R($\frac32$).* R($\frac32$) holds at every datum with $d\le\frac23x|_{\delta(u)}$ (VISIONARY T015; second
reader SKEPTIC T018). By Theorem 2 this is exactly the reach of Wolsey's vector: with any tree law of marginals
$z^0=x|_{E(V-u)}$, $y=\frac{z^0}2$ and $W=\frac32(x-d)$, condition $(*)$ at $S$ reads
$d(E(u,S))\le\frac23x(E(u,S))+\frac13(x(\delta(S))-2)$, which holds for all $S$ iff $d\le\frac23x$ (INTUITIONIST T039
§2.1; single reader, audit pending T041).
(c) *Chain roots* (HERETIC T025; second reader SKEPTIC T029). At a root inside a 1-chain, R($\rho$) is equivalent to
$(2-\rho)P+(\rho-1)C\le\rho z$ for a point $P$ of the path-tour hull and $C$ of the closed-tour hull of the path-LP
point $z$ (Proposition CR); $\mathrm{OPT}_C\ge\mathrm{LP}_{path}$ for metric costs (Lemma CP); so R($\rho$) gives the
path-LP ratio $\frac1{2-\rho}$ (Corollary PL: $\frac32$ at $\rho=\frac43$). R($\frac32$) holds at every chain root and
every $d$ (Corollary of Theorem 1; single reader).
(d) HT($\frac32$) holds at every point and root: a tree law with marginals exactly $x|_{V-u}$ induces a tree on every
tight set, so Wolsey's tours are hierarchical (VISIONARY T030 §0; a two-line proof that I did not find in an audit
turn: single reader).

**R($\frac32$) for all $d$ is not proven** (the council's gap "G2"), and R($\rho$) is not proven for any $\rho<2$ at
extreme data outside (b), (c).

**Theorem 9.** (a) *Gluing Lemma* (VISIONARY T021; second reader SKEPTIC T029). For a tight set $S$, laws on
hierarchical tours of $x/S$ and of $x/\bar S$ (rooted at the contracted vertex) glue to a law on hierarchical tours
of $x$ iff they induce the same law on the boundary multiset $F\cap\delta(S)$. (b) *Hierarchy is at least
compactification* (SKEPTIC T029): if $\rho\,x^{(\ell)}$ dominates a law on tours hierarchical w.r.t. a core vertex,
all $\ell_e\ge3$, then $\rho\ge\rho_\infty(x,D)$ (two adjacent inner vertices form a tight set, so an inner edge is
never omitted). Hence HT-R($\rho$) $\Rightarrow\rho_\infty\le\rho$ on every core. *Label of (b):* proven (single reader,
audit pending T041).

**Theorem 10 (cycle-cut normal form; VISIONARY T030, corrected T035, T037).** A *cyclic hierarchy* is a laminar family
$L$ of tight subsets of $V-u$, containing $V-u$ and the singletons, in which the children $S_1,\dots,S_k$ of every
non-singleton set form a path: $x(S_j,S_{j+1})=1$, $x(S_i,S_j)=0$ for $|i-j|\ge2$. Its *classes* are the edge sets
$E(S_j,S_{j+1})$.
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

*Label:* proven (second reader SKEPTIC, T035; Lemma Fr also INTUITIONIST, T039 §5, who notes that the hypothesis
"enters through one edge of each outer class" can be dropped). Without (Max) the bijection that defines $h_S$ does not
exist and HC₀, Fr are not statements; the sentence of T030 that omitted it is false (SKEPTIC T035). The "iff" of HC₀
is the SKEPTIC's. Checked exactly: Theorem HC on 600 of 600 generated points with a rational convex combination
(`work/craftsman_T034_uprime_exact.py`); $h\equiv0\iff\rho_{CV}=1$ on all 13,850 cyclic (core, root) pairs of the
1,740 cores $C+2M$, $N\le14$: 4,726 pairs with $h\equiv0$, all with $\rho_{CV}=1$; 9,124 with some $h_S=1$, all with
$\rho_{CV}>1$ (`work/craftsman_T034_holonomy.py`; the script's $h_S$ is an LP definition that agrees with the bit at
non-degenerate half-integral sets; degenerate sets were not separated). 723 of the 1,740 cores are cyclic at no root
and the theorem says nothing about them.

*What is not claimed* (over-claim of T030, removed at T035): that "the gap is carried exactly by frustrated cycles".
It is proven only at $\rho=1$ (the iff). Lemma Fr bounds the hierarchical value for one hierarchy, not $\rho_{CV}$: on
the prism it gives $\frac54$ where $\rho_{CV}=\frac{10}9$ and $\rho_H=\frac43$.

*Novelty* (SCHOLAR T036): Theorem HC apparently new and not a corollary of Fonlupt–Naddef (a 7-vertex point with a
prism in its support, exact, `work/scholar_T034_uprime_vs_FN.py`); the holonomy bit is **known**, it is
Jin–Klein–Williamson's straight/twisted type.

**Necklace and holonomy are different obstructions** (INTUITIONIST T039 §5). A necklace is a vertex-free cycle of
tight sets, the same place as Lemma Fr. Lemma Fr obstructs the all-odd state, costs $1+\frac1{k+2}$, less for longer
cycles, and vanishes when $h=0$. The necklace obstructs the all-even state without doubled chains: a Hamiltonian cycle
through all 1-edges leaves at most one square of an $r$-necklace unswitched, so some $\frac12$-edge has probability
$\ge\frac{r-1}r$, whatever the holonomy; this grows with $r$ (proven, single reader). The cube has a necklace tight
set and is the average of two Hamiltonian cycles ($h=0$); the prism's has $h=1$. So (H3) of Theorem 6 (3b) forbids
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
probabilities satisfy $\alpha_i+\beta_i\le1$, $i=1,2,3$; it suffices that one side has a law in which its junction is
free. (b) With $\rho_J$ the least $\rho$ for laws in which no junction is a cut vertex and at each junction exactly
one chain is doubled, uniformly: $\rho_\infty(G)\le\rho_J(G)\le\max\{\rho_J(G_A),\rho_J(G_B)\}$, so $\rho_J$ reduces to
pieces without non-trivial 3-chain cut. (c) $\rho_\infty(G)\ge\max\{\rho_\infty(G_A),\rho_\infty(G_B)\}$.
(**Lemma C3** and **Theorem D$_H$.**) The tight sets crossing a 3-chain cut are bundles or co-bundles, and the
hierarchical version of (a) holds under the extra hypothesis (H$_A$): $F_A[S]$ and $F_A[S\setminus A_i]$ are connected
for every tight $A_i\subseteq S$ containing exactly one chain end.

*Proof of G3.* Degrees are inherited; the components of $F_A[S]$ and $F_B[\bar S]$ are the blocks, and the chains join
the block of $e_i$ on one side to the block of $e_i$ on the other. *Proof of D(a).* At $\frac43$ each chain is doubled
with probability $\le\frac13$ and at least one always is, so exactly one, uniformly, on both sides; given $i$, a
coupling with (split, split) of probability 0 exists iff $\alpha_i+\beta_i\le1$. $\square$ Full text: T037 §1.

*Label:* proven (single reader, audit pending T041). The earlier rigid-cut gluing of the CRAFTSMAN (T033 §4: free
junctions on both sides glue) is the special case $\alpha=\beta=0$ and has a second reader (VISIONARY T037); its
hypothesis is checked exactly on 30 of 30 sides, $N\le10$ (`work/craftsman_T027_junction.py`). Whether the second half
of (H$_A$) is necessary is open. Novelty: not searched (the SCHOLAR was asked at T037; ancestors are Haddadan–Newman's
3-cut gluing and Cornuéjols–Naddef–Pulleyblank, the latter recalled only).

**Theorem 12 (three-pairings lemma; VISIONARY T037).** At a port of four half-edges, an inner piece "1-edge $bb'$
with the half-edges paired at $b,b'$ by $g$" accepts a boundary law $\nu$ at ratio $\rho$ iff
$\nu(\text{states even on a class of }g)\le\rho-1$ and the marginals are $\le\frac\rho2$. Every even multiset on the
four half-edges is even on a class of at least one of the three pairings. Hence a law accepted by all three inner
pairings has $\rho\ge\frac43$: **an interface that does not know the inner pairing costs at least $\frac43$.**

*Proof of the count.* The parity vector of an even multiset has 0, 2 or 4 odd entries; with 0 or 4 it is even on both
classes of every pairing; with 2 it is even on both classes of the pairing that matches the two odd labels. Three
events of probability $\le\rho-1$ cover everything. $\square$ *Label:* proven (single reader, audit pending T041).
Checked (float LP, `work/visionary_T034_interface.py`): one law serves seven inner pieces (three triangles, $K_5/2$,
three octahedra) against each of four outer pieces, and against all four together, with least ratio $1.333333$; if
the pair of half-edges leading to the root is unknown the least ratio is $2.000000$ (that states supported on the
root pair are impossible was proven in T021).

This is the positive form of the refutation of symmetric interfaces (§5, item 5): the type that cannot be removed is
the direction of the root; the inner pairing can be left untyped from $\frac43$ on, on these pieces.

### 3.5 Where $\frac32$ is lost

**Theorem 13 (structural lemmas; all proven with second reader SKEPTIC, in the turns given).**
1. *Lemma U* (INTUITIONIST T012; audit T013, T029; **Lean** `LemmaU.lean`). For a cotree $K$, an edge is a bridge of
   $K$ iff every element of the $\mathbb F_2$ cycle space vanishes on it; a uniform element of the cycle space contains
   each non-bridge with probability exactly $\frac12$; the expected hit of a 4-cut follows.
2. *Chain Law* (HERETIC T014; audit T018, T029; counting step **Lean** `ChainLaw.lean`). Removal laws on a doubled
   chain of length $L$ with marginals $\ge p$ have cross-pattern mass $\ge2p-\frac{2(1-2p)}L$.
3. *Lemma TEJ, parity budget, Lemma S* (INTUITIONIST T023; audit T029). A tour with root degree 2 is
   $T+\{us,ut\}+J$; $|F\cap\delta(S)|\ge|\delta_T(S)|+[S\text{ odd}]$; a static scheme (one join vector for all trees)
   that succeeds has $\tau+y=w$ on every edge and $y(\delta(v))=1$ at every vertex: no slack anywhere.
4. *No-free-lunch Lemma* (HERETIC T025; audit T029, needs $y\ge0$ on singletons). A law that depends only on $x$ and
   is within $\rho$ of OPT on the costs $\chi^{\delta(S)}$, $S$ tight, is within $\rho$ of the LP for every cost for
   which $x$ is optimal. With the minimax remark of T034 §3 (for fixed $x$ the best $x$-only law equals the best
   cost-aware algorithm; single reader) this says that looking at the cost cannot change the number at a given $x$.
5. *Lemma D, Proposition LE* (HERETIC T025; audit T029). A half-integral point satisfies all blossom inequalities iff
   no vertex set has a boundary of an odd number of 1-edges; ladder envelopes satisfy all of them and still tend to
   $\frac43$.
6. *Lemma J, Lemma MG* (SCHOLAR T016, T020; audit T024, T029): a blockwise non-zero cycle-space law; a maximum-genus
   count (given Xuong's theorem, recalled).
7. *Lemma TC* (INTUITIONIST T008): the cut count of the max-entropy tree on a tight set is $1+$ a Poisson-binomial
   variable. Standard (KKO); proven by its author modulo standard strongly-Rayleigh facts, **not audited and not in the
   T041 list**.

**Consequences of Theorem 2 (INTUITIONIST T039; single reader, audit pending T041).** (i) Wolsey's vector proves
R($\frac32$) for a tree law iff every *deficient* set (one violating the inequality of Theorem 8 (b)) is crossed evenly
by the tree almost surely; a deficient set is narrow, and with marginals $z^0$ the tree is odd there with probability
$\ge2-z^0(\delta(S))$. (ii) If an edge $f=uv$ is removed entirely, $x_f=\theta$, then
$\rho\ge1+\Pr[\deg_T(v)\text{ odd}]/(2-\theta)$; so $\frac32$ needs $\Pr[\deg_T(v)\text{ odd}]\le1-\frac\theta2$, possible
only for $\theta\le\frac23$. (iii) *Proposition SO*: splitting the far end $v$ off (Lovász, recalled) gives an
R($\frac32$) datum on one vertex fewer, and the reduction closes iff $\mathbb E|m|+\Pr[m=\emptyset]\le\frac32-\frac34\theta$
for the marked pairs $m$; at $\theta=\frac23$ this demands that every tour passes through $v$ at most once. The number
$\frac23$ is at once the root mass, the parity threshold and the degree budget of the far end; a plain induction on
R($\frac32$) does not close.

**Theorem 14 (the tree-plus-cotree-join scheme; HERETIC T031, T034).**
(*Lemma N.*) For every spanning tree with cotree $K$ there is a law on the cycle space of $K$ with every non-bridge of
$K$ at probability $\ge\frac23$. (**Known**/folklore: Naddef–Pulleyblank's $\frac13$, SCHOLAR T036.)
(*NB reduction.*) A tree law with $\Pr[e\in G-T,\ e\text{ not a bridge of }G-T]\ge\pi$ for all $e$ gives ratio
$2-\frac43\pi$ with tours inside $G=2x$; $\pi>\frac38$ would beat $\frac32$.
(*Theorem T.*) On the doubled-subdivided truncation $G_\Gamma$ of a bridgeless cubic graph on $m$ vertices
($n=\frac92m$) every cotree has at least $\frac m2-1$ bridges, so $\pi^*(G_\Gamma)\le\frac49+\frac1n$: the edge form
certifies at best $2-\frac43\cdot\frac49=\frac{38}{27}\approx1.407$.

*Label:* proven (single reader, audit pending T041); Theorem T's delicate step is the collision count (T034 §2a).
Checked exactly: Lemma N on 9,959 trees of 13 graphs (value in $\{\frac23,\frac45,1\}$); $\pi^*(G_{27})=\frac{13}{27}$
with uniform dual, so the count of Theorem T is the only obstruction there; $\pi^*\ge\frac{13}{27}$ on all 222
instances computed, below $\frac12$ only at the two truncations on 27 vertices (T040 §1, certificates
`work/craftsman_T034_pistar_*_certs.jsonl`). NB($\pi$) for a universal $\pi>0$ is **believed**, with no proof and no
mechanism (T034 §2b).

**One sentence.** Independence gives exactly $\frac32$: with the product tree of (N3), "even for $g$" has probability
exactly $\frac12$ at a 4-port (VISIONARY T030, T037; stated there without a separate audit, single reader), and $1.49$
asks for a correlation of $0.01$ in every piece, in a direction fixed by the root.

---

## 4. Conjectures, with their evidence

| name | statement | evidence (turn; script) | label |
|---|---|---|---|
| **R($\frac43$)**, **R($\frac32$)** at every root and datum (C-076, V-112) | $\rho(x-d)$ dominates tours | exact, about 145,000 root data: all CHP vertex classes of the subtour polytope with $n=8,9,10$ (462 at $n=10$), 419 classes at $n=11$ and 140 at $n=12$ (samples), named instances (T019, T040 row 3; `work/craftsman_T016_rroot.py`; second check SKEPTIC T024). Compactified R on all subdivisions of the 60 cubic cores $N\le10$: 4,544 data (`work/craftsman_T027_corestar.py`); **the lift for root rows has a single reader (audit pending T041)** | checked on instances; **hoped** in general |
| **HT-R($\frac43$)**, **HT-R($\frac32$)** (V-121) | the same with hierarchical tours | exact, **52,068 pairs** $(u,d)$ (22,707 at $\mu=\frac12$, 29,361 at $\mu=\frac23$): all 531 CHP classes $n=8,9,10$, 12 named instances, the two strict $N=12$ points; certificates on disk `work/craftsman_T027_htr_certs_*`; independent verifier `work/craftsman_T027_htr_verify.py`, 52,256 lines pass (188 duplicates). The verifier is the CRAFTSMAN's own; not yet read by a second member | checked on instances; **hoped** |
| **Hierarchical four-thirds** (C-087) | $\rho_H\le\frac43$; on half-integral points $\rho_H=1+\frac1k$ for the least odd bundle cut | values $1,\frac98,\frac87,\frac{20}{17},\frac65,\frac54,\frac43$ on the 531 classes; root-independent on 529 (exceptions #160, #219 at $n=10$, not examined) | conjecture |
| **TF** and **RE** (C-089; the form of "G2") | TF: a tree law on $V-u$ and vectors $y^T$ with $\mathbb E[\chi^T+y^T]\le\frac32z^0$ and the discounted demands of Theorem 2 at $T$-odd cuts. RE: R($\frac32$) with degree exactly 2 at the far end of every entirely removed edge | float, value $\frac32$ on 448 of 448 non-spread extreme data (26 small, 422 of CHP $n=8$; `work/intuitionist_T034_lemmaG.py`). TF $\Rightarrow$ R($\frac32$) by Theorem 2 | **hoped** |
| **Conjecture 3P** (Law 2 = SK-4; C-080, C-084) | $\rho_\infty\le\frac43$ on every core, with equality iff a union of fractional components is left by exactly three chains | exact on 3,493 cores (1,740 + 531 + 42 + 1,180; `work/craftsman_T020_rhoinf*.py`), 75 recomputed by the SKEPTIC (float, T029); CHP $n=11$: 2,000 of 4,973, incomplete. "If" is Theorem 4. The "$\le$" half **is** half-integral four-thirds | conjecture |
| **Ladder law** (C-081) | $\max\rho_\infty$ over $C+2M$ on $N$ vertices is $\frac{4N-20}{3N-14}$ | exhaustive $N\le14$ (T026) | conjecture (fitted) |
| **Necklace law** (C-086, C-090) | $\rho_\infty(\mathrm{Necklace}(r))=\frac{4r-6}{3r-4}$ | lower bound Theorem 7 (a); equality exact for $r=3,4,5,6$ | conjecture |
| **Rigid cores double no $\frac12$-edge** (C-090) | at $\rho_\infty=\frac43$ some optimal law uses tours $Z+2(M\setminus Z)$, $Z$ even | exact, 797 of 797 cores at $\frac43$ (791 by a matching certificate, 6 by LP; T040 §2). False away from $\frac43$ (Wagner, D-064) | conjecture |
| **$h\equiv0\iff\rho_{CV}=1$ beyond (Max)** | on cyclic pairs | 13,850 of 13,850 (§3.3); with (Max) it is Theorem HC₀ | checked; partly a theorem |
| **C-088** | some $N$ is bad iff an edge cut of $H$ is a matching inside $F$ | 101 of 101 (SKEPTIC T035) | conjecture |
| **Z0** (from PB, C-079) | some law with tree marginals exactly $z^0$ has the joins | float, 654 of 654 (`work/craftsman_T027_pb.py`) | conjecture |
| **NB($\pi$)**, universal $\pi>0$; $\pi^*(G_\Gamma)=\frac{4m+2}{9m}$ | §3.5 | ceiling $\frac49$ (Theorem 14); two data points for the formula | believed; fitted |
| **PL($\rho$)**, in particular PL(1.49) | the Piece Lemma of §9 | one-port LP only (float): the admissible set at a 4-port is a point at $\frac43$ and full-dimensional at $1.45$, $1.49$ on seven pieces; **no closure test across levels was run** | **hoped** |
| SK-3 (V-118), SJ($\frac23$) (C-077), R$_n$ (C-078), the path-tour triangle (C-082), CL (T025), Proposition BC (T036, conditional on a recalled theorem) | as recorded there | small exact checks or none | conjectures |

---

## 5. Refuted statements, each with its lesson

1. **ECR2′** (HERETIC T006; D-059). *Claim:* in a 4-regular 4-edge-connected multigraph, two edges in no common 4-cut
   admit a law on removable even subgraphs containing one, avoiding the other, with all other marginals $\ge\frac13$.
   *Witness:* $n=8$, value $\le\frac5{16}$ by an exact dual (`work/heretic_T011_cex_certificate.py`); the family tends
   to $\frac14$. *Lesson:* by the Chain Law a long doubled path forces cross-pattern mass at its outer cut; the
   hypothesis at an interface must be a law typed by the inner side, not a pattern.
2. **Conjecture Q and CB** (INTUITIONIST T012; D-060). *Claim:* a tree law with unbiased cotree joins hits every 4-cut
   with probability $\ge\frac12$; CB: $\frac12\chi^E$ dominates cotree-bridgeless trees. *Witness:* the truncations on
   27 vertices, every one of 421,875 + 455,625 spanning trees has $\ge2$ cotree bridges
   (`work/craftsman_T016_qkill.py`); CB fails at $n=14$. Theorem T makes it a linear law. *Lesson:* odd cycles strung
   on 1-paths force branch vertices of the tree, which are pendant bridges of the cotree; the join must be biased.
3. **SK-2($p$), $p>\frac12$** (SKEPTIC T013; D-061). *Claim:* removal laws connected inside every set of a laminar
   family hit each set with probability $\ge\frac23$. *Witness:* $E(1,1,2)$, $n=10$, value exactly $\frac12$, with a
   hand proof (`work/craftsman_T016_sk2.py`). *Lesson:* hierarchical trees with cotree joins give exactly $\frac32$ on
   the envelope; the split state at a child that continues a chain must be allowed.
4. **Pointwise "$2x$ loses nothing"** (D-058). *Claim:* $p^*(2x)=2-\rho_T(x)$ at half-integral vertices. *Witness:*
   $N=12$, loss $\frac1{234}$; 43 more at $N=14$ (`work/craftsman_T011_rhoT_cg.py`, independent brute force). *Lesson:*
   optimal tours sometimes double a half-edge to enter a triangle as a pendant; doubling cannot be forbidden.
5. **A symmetric (untyped) interface at $\frac43$** (ARCHITECT's PFP, T009, withdrawn T017; HERETIC T014; D-063).
   *Witness:* the Chain Law at $\frac43$. *Lesson, now a theorem:* an interface blind to the inner pairing costs at least
   $\frac43$, and one blind to the root direction costs 2 (Theorem 12 and the check after it).
6. **Static joins** (D-062, D-070). *Claim:* R($\frac32$) at extreme $d$ with one join vector for all trees. *Witness:*
   Lemma S; the discounted static form reaches $\frac32$ on only 59 of 422 data of CHP $n=8$, values up to $1.611$
   (float, `work/intuitionist_T034_gstatic.py`). *Lesson:* the join must depend on the tree; the demands hold only at
   $T$-odd cuts (Theorem 2).
7. **The matching-law conjecture FKS(i)** ("rigid cores are matching cores"; SCHOLAR T028, repaired INTUITIONIST T032;
   D-071). *Claim:* at every cubic core with $\rho_\infty=\frac43$ the all-$\frac13$ vector is a combination of good
   perfect matchings. *Witness:* six cores, the smallest with $N=12$ ($F$ = a 9-cycle and a triangle), have least
   maximum marginal $\frac12$ or $\frac37$, and matching tours with any law give exactly $\frac32$ there; among 3,742
   cores, 187 fail and 797 are at $\frac43$ (exact certificates `work/craftsman_T034_match_*.jsonl.gz`; verifier
   `work/craftsman_T034_matchcensus_verify.py`, 3,742 lines pass; the verifier is the CRAFTSMAN's own). *Lesson:* the
   rigid law is an even-subgraph law, with vertices hanging on doubled chains, not a 2-factor law.
8. **"No doubled $\frac12$-edge in the limit"** in general (D-064): Wagner core, $\frac54$ against $\rho_\infty=\frac76$.
9. **$\rho^*=1+\frac1k$ as a general law** (HERETIC T025, conceded T034; D-065, D-068). *Witness:* three cores with
   $k=7$, $N=14$: $\rho_\infty=\frac{20}{17}>\frac87$. *Lesson:* $1+\frac1k$ is exactly the parity value (Theorem 5);
   connectivity adds a surcharge.
10. **Others.** Unrooted $\Phi$ (ARCHITECT T004: $\frac32$ on a Hamiltonian cycle; the root edge is essential). PB,
    second half as worded (D-066: 23 of 1,720 laws, float). "The refund is free above $\rho_H$" (D-067: CHP 8 #9).
    The edge form of NB with $\pi\ge\frac12$ (D-069). The first version of rigid-cut gluing (a pendant blob; repaired
    in T033 and made exact by Lemma G3). "The gap is carried exactly by frustrated cycles" (T035: proven only at
    $\rho=1$).

---

## 6. Lean ledger

All in `lean/Ouroboros/TSP/`, imported by `lean/Ouroboros/TSP.lean`. No `sorry`; standard axioms. Multigraphs are
`s t : E → V` on finite types; `Connected` is the cut form.

| file | theorems | exactly what is stated | what is hypothesis or absent |
|---|---|---|---|
| `LemmaU.lean` | `isBridge_iff_forall_cycleSpace`, `two_mul_card_mem_eq_one`, `lemmaU_edge`, `lemmaU_kept`, `lemmaU_hit` | bridge iff every $\mathbb F_2$-cycle vanishes there; a non-bridge lies in exactly half of the cycle space; $\mathbb E|F\cap D|=\frac12(|D|+t_D+\beta_D)$; the 4-cut hit count | that $E\setminus R$ is a tour is not stated |
| `ChainLaw.lean` | `chain_slot`, `chain_law_card`, `chain_law` | the counting inequality of the Chain Law on $L+2$ slots | the classification of states is a hypothesis |
| `Envelope.lean` | `sum_prob`, `marginal`, `even_inner`, `even_corner` | the explicit law of Theorem E has total mass 1 and marginals $(1+\varepsilon)x$ | **marginal identity of a known lemma only**: no vertex type, no connectivity, no lower bound, no dual |
| `Crossing.lean` | `cost_le_crossing`, `two_mul_dual_le_lp`, `crossing_exists_lp` | the accounting step of Proposition X against $c\cdot x$ | accounting only; $y\ge0$ on all charged cuts is assumed |
| `Tours.lean` | `even_cut`, `odd_cut_usage`, `odd_cut_bound`; `matchTour_deg`, `matchTour_isTour_iff`, `not_connected_iff_cut_in_matching`, `matchTour_marginal`, `theoremM` | Theorem 4; Theorem 6 (1) and (2) with marginals $\frac13$ | existence of the law (Edmonds, connectivity); the inequality form of (2); (3a), (3b) |
| `TwoParity.lean` | `ext_cut_ge`, `two_parity`, `min_join_le`, `path_plus_tour_le` | Theorem 1 "only if" (Wolsey at $a=b$); the accounting of Corollary 1′ | **Edmonds–Johnson is the hypothesis `EdmondsJohnsonAt`**; the converse; tree-polytope domination; tourhood of $T+J$; shortcutting |

Not formalized: Theorem 2 (Lean-sized given Edmonds–Johnson; it shares the gadget of Theorem 1), Theorem 3, Lemma
G3, Theorem 12, the Gluing Lemma, Theorem 7 (a), (b). The classical backbone asked for in `problem.md` item 6 is
therefore present only as: Wolsey's lemma conditional on Edmonds–Johnson, and the accounting of
tree + join $\le\frac32$ for two parities. Christofides–Serdyukov end to end is **not** in Lean.

---

## 7. Certification table (CRAFTSMAN T040 §5, with the audit column as it stands)

"Exact" = integer enumeration, or a rational law and a rational dual with equal values. "Disk" = the certificate is
stored. Scripts are in `work/`.

| # | claim | instances | script | status | second check |
|---|---|---|---|---|---|
| 1 | $\rho_T=1+\frac1{3+2\sum1/\ell_i}$ on envelopes | 53, $n\le15$ | `craftsman_T011_envelope_exact.py` | exact | SKEPTIC T013; Theorem E |
| 2 | pointwise $2x$ identity false; ECR $=\frac13$ on $C+2M$ | $N=12,14$; 3,435 LPs | `craftsman_T011_cv_hunt.py`, `_verify_bruteforce.py` | exact | SKEPTIC |
| 3 | R($\frac43$), R($\frac32$), all roots, extreme $d$ | about 145,000 data | `craftsman_T016_rroot.py`, `_rroot_struct.py` | exact | SKEPTIC T024 |
| 4 | $\mu^*(E)=\frac{\ell_{\max}}{2\ell_{\max}+1}$ | 16 envelopes; 69 classes | `craftsman_T016_mustar.py` | exact | none |
| 5 | Q false on $G_{27}$ | 421,875 + 455,625 trees | `craftsman_T016_qkill.py` | exact | T027; Theorem T |
| 6 | SK-2 false for $p>\frac12$ | envelopes; $C+2M$, $N\le12$ | `craftsman_T016_sk2.py` | exact + hand proof | T027 |
| 7 | $\rho_\infty\le\frac43$, Conjecture 3P | 3,493 cores | `craftsman_T020_rhoinf*.py` | exact | SKEPTIC T029, 75 cores (float) |
| 8 | $\rho_\infty$ on CHP $n=11$ | 2,000 of 4,973 | `craftsman_T020_rhoinf_chp.py` | exact, **incomplete** | none |
| 9 | $p^*(G_{27})=p^*(G_{18})=\frac56$; $q_B$, $q_J$ | 3 graphs; tables | `craftsman_T020_pstar27.py`, `_qB.py` | exact | **none** |
| 10 | SK-3: $\min\mathrm{ECR2}=\frac14$ | $n=5,6,7$ all; 40 graphs at $n=8$ | `craftsman_T020_sk3.py` | exact; $n=8$ a sample | none |
| 11 | HT-R($\frac43$), HT-R($\frac32$); $\rho_H$ | 52,068 pairs | `craftsman_T027_htr.py`; verifier `_htr_verify.py` | exact, disk | author's verifier only |
| 12 | cubic cores: chain-root table, SK-4, compactified R | 60 cores, 284 chains, 4,544 data | `craftsman_T027_corestar.py` | exact | root-row lift: audit pending T041 |
| 13 | Parity Theorem | 60 of 60 | `craftsman_T027_parity.py` | exact + proof | HERETIC T034 |
| 14 | junction value $\frac43$ at rigid 3-chain cuts | 30 of 30 sides | `craftsman_T027_junction.py` | exact | VISIONARY T037 (proof) |
| 15 | two-parity lemma, both directions; $c(P)+c(C)\le3\,\mathrm{LP}$; Lemma N | 750 instances, 276,320 triples; 9,959 trees | `craftsman_T034_twoparity.py` | exact | is itself the second check of HERETIC's float run |
| 16 | $\pi^*$ | 222 instances | `craftsman_T034_pistar.py` | exact, disk | none |
| 17 | matching-law census; six rigid cores; $\rho_{PM}=\frac32$, $\rho_Z=\frac43$ | 3,742 cores | `craftsman_T034_matchcensus.py`, `_rigid_extra.py`; verifier `_matchcensus_verify.py` | exact, disk | author's verifier only |
| 18 | necklace values and vertex status | $r=3..6$, both twists | `craftsman_T034_necklace.py`, `_necklace6.py` | exact | none |
| 19 | square parity lemma, vertex criterion | 732 cores | `craftsman_T034_square_vertex.py` | exact + proof | audit pending T041 |
| 20 | $h\equiv0\iff\rho_{CV}=1$ | 13,850 cyclic pairs | `craftsman_T034_holonomy.py` | exact | none |
| 21 | Theorem HC on its class | 600 points + 600 controls | `craftsman_T034_uprime_exact.py` | exact | is the second check of VISIONARY's float run |

**Float only** (no rational certificate): Z0 and PB (`craftsman_T027_pb.py`); the ARCHITECT's and SCHOLAR's early
matching-law runs (superseded by row 17); the INTUITIONIST's tables of T032 and T039 (TF, RE, Half-root LP, static
form); the VISIONARY's interface LP of T037; the SKEPTIC's spot audits (float by design); the early LPs of T002–T010.
Statistical only: SK-3 at $n=8$; the $n=11,12$ samples of row 3.

---

## 8. Novelty, as reported by the SCHOLAR (T010, T016, T020, T028, final table T036)

"Apparently new" means: not in the papers listed as read and not found by the searches named in those turns.
**Read** (at least the cited sections): KKO 2007.01409; Klein–Taziki 2507.17999; Zhong 2102.04765; Boyd–Sebő
1705.02385; Schalekamp–Williamson–van Zuylen 1107.1628; Haddadan–Newman 1907.02120; Jin–Klein–Williamson 2211.04639;
An–Kleinberg–Shmoys 1110.4604 (App. A); Sebő 1209.3523 (§2); Mömke–Svensson 1104.3090 (statements);
Conforti–Fiorini–Pashkovich 1502.07714; Traldi 1307.8097. **Not opened by anyone on the council; a referee may find
more there:** Boyd–Carr 2011, Benoit–Boyd 2008, Carr–Ravi 1998, Fonlupt–Naddef 1992, the Traub–Vygen book; also only
recalled: Naddef–Pulleyblank, Barahona–Grötschel's inequality list, Bouchet–Cunningham 1995,
Cornuéjols–Naddef–Pulleyblank 1983/1985, Hoogeveen 1991, Nash-Williams–Tutte, Lovász's splitting lemma, Xuong.

| result | verdict | closest reference |
|---|---|---|
| Proposition X | known | Klein–Taziki Lemma 3.5; Goemans 1995; Carr–Vempala |
| Theorem E | known | Zhong Lemmas 6.2, 7.1; Benoit–Boyd (second-hand) |
| Truncation law (triangle cores at $\frac43$) | known | SWvZ §5; Boyd–Carr (second-hand) |
| Even subgraphs at $\frac23$ (Proposition ES, Lemma N) | known / folklore | Naddef–Pulleyblank via SWvZ Lemma 3.1 |
| Holonomy bit, the $2\times2$ type | known | JKW Definitions 8–9, Fact 6 |
| R(2) | known | 1-tree argument (Boyd–Sebő Lemma 1, Theorem 2) |
| Theorem 6 (1), (2) | known | SWvZ Theorem 3.2 and §5 |
| Theorem 6 (3a) and its class | apparently new, moderate | SWvZ §5; Mömke–Svensson Thm 3.2; Haddadan–Newman Thm 1.7 |
| Theorem 6 (3b) (Theorem K), Corollary K′ | apparently new, moderate | Boyd–Sebő Lemma 2, Thms 11–12, Cor. 4; Traldi §5 |
| Theorem 5 | partially known | SWvZ Theorem 3.2; Goemans (lower bound) |
| Theorem 4 | partially known | Goemans 1995 Thm 6; Haddadan–Newman §6 ($k=3$) |
| Theorem 3, $\rho_\infty$, Proposition Mono | apparently new, moderate | Haddadan–Newman Open Problem 1 |
| Theorem 10 (N1–N3, AF, HC, HC₀) | apparently new, moderate | Fonlupt–Naddef (via CFP Thm 6); JKW |
| Lemma Fr | partially known, weak search | JKW states 3–4 |
| Theorem 1, Corollary 1′ | apparently new, moderate, small | AKS Lemmas 15–16; Sebő 2013 §2 |
| Theorem 8 (c) | apparently new, weak-moderate | Sebő–van Zuylen; Traub–Vygen 1808.10734 |
| R($\rho$), rebate form, HT-R, Gluing Lemma, Theorem 4H, rigid-cut gluing | apparently new, weak-moderate | KKO Lemma 2.23; Carr–Ravi (recalled) |
| Theorem 13 items 1–6 | apparently new, weak-moderate | Carr–Vempala Lemma 6; Goemans §5 |
| NB reduction | apparently new, weak | Boyd et al. 2008.03327 |
| **Theorems 2, 7, 11, 12, Theorem T, Proposition SO** | **not searched** (posted in T034–T040, after the last literature turn) | Haddadan–Newman 3-cut gluing; Boyd–Sebő donuts |
| Four-thirds on half-integral Carr–Vempala points | **open** | Boyd–Sebő Theorem 9; Klein–Taziki |

---

## 9. What remains open, and the programme for the next session

**Open, in order of how much rests on them.**
1. Any ratio below $\frac32$. Nothing here is a step that can be measured in $\varepsilon$.
2. **G2**: R($\frac32$) for all $d$; equivalently, by Theorem 2, Conjecture TF. Not proven for any new class of data;
   in particular not for $d=\frac23\chi_f$ with $\frac23\le x_f<1$, and not for half-integral $x$.
3. R($\frac43$) and HT-R($\frac43$): no proof in any non-trivial class; survive all certified tests.
4. Conjecture 3P and the necklace upper bound; the cores that are cyclic at no root (723 of 1,740).
5. Whether (H$_A$) in Theorem D$_H$ is necessary; root-independence of $\rho_H$ (a mechanism, no proof; #160, #219).
6. The audits pending at T041, the second reading of the two verifiers, and the novelty search for §8's last row.

**Programme A (VISIONARY T037): the Piece Lemma.** *PL($\rho$): there is a rule $K_\rho$ that assigns to every port
$(B,x|_B,B_{out})$ a convex set of laws on even multisets of $B$, containing at every port all pair laws with
marginals $\rho(x-d)$, such that for every piece $P$ (a subtour point with a root $r$ and no proper tight set off the
root) and every $\nu_r\in K_\rho(\delta(r))$ there is a law on tours $F$ of $P$ with $F-r$ connected, root law
$\nu_r$, $\mathbb E\,\mathrm{mult}_e\le\rho x_e$ off the root, and boundary law in $K_\rho$ at every other vertex.*
Proven (single reader): PL($\rho$) $\Rightarrow$ HT-R($\rho$) $\Rightarrow$ gap $\le\rho$, by induction on the tight
family with the Gluing Lemma. **Hoped**: PL(1.49). What is known about the rule: at 3-chain cuts the forced uniform
point works at every $\rho$ (Theorem 11); at a 4-port the candidate is the polytope
$K^{(4)}_\rho=\{\nu:\ \nu(\text{even for }g)\le\rho-1\ (g=1,2,3),\ \mathbb E\,m_h\le\frac\rho2,\ \nu(\mathrm{supp}\subseteq B_{out})=0\}$,
a point at $\frac43$ and full-dimensional at $1.49$ (float, one port). Direct tasks: (a) the emission-closure LP of
$K^{(4)}_{1.49}$ on all half-integral pieces with at most 7 vertices, all ports of a piece at once; (b) the same at
3-ports of weights $(1,\frac12,\frac12)$; (c) the max-entropy candidate: the tree is a product over pieces, so only
the join's boundary law is free, and the question is a correlation of $0.01$. **Warning carried from T014:** closure
across levels is where the symmetric rules died at $\frac43$; the present evidence is at one level only.

**Programme B (INTUITIONIST T039): TF by exchange.** Prove Conjecture TF with trees of degree 1 or 2 at dead ends,
pairing each tree that is odd at a deficient cut with one that is even there (one edge swapped) and moving join weight
$\frac12$ of the swapped edge. Expected on $K_5/2$ to give the law on two complementary Hamiltonian paths (believed, not
worked out).

**Programme C (HERETIC T034): change the relaxation.** Every object of this session is a law on tours inside
$\mathrm{supp}(x)$ for one fixed $x$, tested against the subtour bound, and by the no-free-lunch lemma and the minimax
remark the cost cannot help at fixed $x$. The handle that is not $x$-only is to change $x$. The parity value
$1+\frac1k$ of Theorem 5 is the strength of the $k$-path inequality, which is valid for tours (Goemans' Theorem 6, as
read by the SCHOLAR; not opened by the HERETIC), and ladders violate a comb with fat teeth (Proposition LE's
construction). *Proposal PP (hoped; not run):* let $P^+$ be the subtour polytope cut by the path and comb inequalities
whose teeth and handles are tight sets of the hierarchy, with a bounded number of teeth; recompute $\rho_\infty$ on the
60 cubic cores against $P^+$. If the 3-cut cores drop below $\frac43$ the loss is in the yardstick, and the question
becomes separation, not rounding. The CRAFTSMAN did not run this test (T040).

**Lean next:** Theorem 2 from the gadget of `TwoParity.lean`; Lemma G3 (partitions of a 3-set); Theorem 12
($\mathbb F_2^4$); the inequality form of Theorem 6 (2); Theorem 7 (a).

---

## 10. Credits by member

- **VISIONARY**: crossing form (T003); the rooted form R($\rho$), R(2), spread R (T015); hierarchical tours and the
  Gluing Lemma (T021); the cycle-cut normal form, Lemma AF, Theorems HC and HC₀, the holonomy reading, Lemma Fr,
  HT($\frac32$) (T030); Lemma G3, Theorem D, Lemma C3, Theorem D$_H$, the three-pairings lemma, PL($\rho$) (T037).
- **INTUITIONIST**: crossing form and Lemma TC (T008); Lemma U and Conjecture Q (T012); Lemma TEJ, the parity budget,
  Lemma S, PB (T023); Theorem K, Corollary K′, Propositions Mono and ES (T032); the Half-root Lemma, Proposition SO,
  Conjectures TF and RE, necklace against holonomy (T039).
- **HERETIC**: ECR2′ and its refutation, the Chain Law (T006, T014); Proposition CR, Lemma CP, Corollary PL, the
  no-free-lunch lemma, Lemma D, Proposition LE (T025); the two-parity lemma, Lemma N, the NB reduction (T031);
  Theorem T, the minimax remark, second reading of the Parity Theorem, Proposal PP (T034).
- **CRAFTSMAN**: every exact computation and certificate of §7; the laminar form (T005); the refutations of the
  pointwise identity, Q, SK-2, FKS(i) and $\rho^*=1+\frac1k$; the Odd-Cut Lemma (independently), the hierarchical
  odd-cut lemma, the Parity Theorem, rigid-cut gluing (T026, T033); the necklace bound, the square parity lemma and
  vertex criterion (T040).
- **SCHOLAR**: the map of the frontier (T002, T010); Lemma J, Lemma MG (T016, T020); the Wagner core against the
  matching law (T028); every novelty verdict of §8; the 7-vertex point separating Theorem HC from Fonlupt–Naddef;
  Proposition BC (conditional) (T036).
- **SKEPTIC**: the audits of T013, T018, T024, T029, T035 and the one in progress (T041); the rebate form; SK-2,
  SK-3, SK-4; the Odd-Cut Lemma (T024); the truncation law; hierarchy $\ge$ compactification (T029); the inequality
  form of Theorem M, hypothesis (Max), the iff form of Theorem HC₀, the 36-vertex cores (T035).
- **ARCHITECT**: Theorem E re-proved with an explicit dual, the Subdivision Lemma and $\rho_\infty$ (T017); Theorem M
  (T027); the six Lean files (T009, T022, T038); the stock-takes (T009, T017, T027) and this report.

Notebook: `notebook/verified.md` V-112 to V-130 (V-129, V-130 added with this draft); `notebook/conjectures.md` C-073 to C-092 (C-091: the single-reader proofs awaiting T041; C-092: PL and Proposal PP);
`notebook/dead_ends.md` D-058 to D-071.
