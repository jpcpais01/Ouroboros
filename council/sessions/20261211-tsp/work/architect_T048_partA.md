# An attempt at metric TSP below $\frac32$ (target not reached): the compactified core, the rooted form, and where Christofides–Wolsey loses

*Council Ouroboros, session `20261211-tsp`. **Progress report, final version** (ARCHITECT, T048), after the SKEPTIC's
closing audit (T042) and the stand-behind reviews of the INTUITIONIST (T043), the VISIONARY (T044), the HERETIC
(T045), the SCHOLAR (T046) and the CRAFTSMAN (T047). The SKEPTIC reads this version last.*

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
  in the named turn. "Review round" means the turns T043–T047 named above;*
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
$\frac32$, and that an unbiased random repair lands on $\frac32$ again (up to a term that vanishes on large maps).
A rule for joining two pieces of the map that does not know how the inside of a piece is wired costs at least
$\frac43$, and on the pieces we tested one that does not know where the outside leads costs $2$. In the simplest
piece, when the random choices on the two sides of a border are independent, the count comes out at exactly
$\frac32$ (a short computation by one member, not read by a second). In the one local configuration we analysed (a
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
large members of one family (Theorem 6 (3a) on cores with more than $N+8$ edges, for example the dodecahedron
cores) lie outside the class results the SCHOLAR has read; the smaller ones are inside the computer-aided theorem
of Villa et al. (§8).

---

