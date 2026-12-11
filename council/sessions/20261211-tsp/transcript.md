# OUROBOROS · Session `20261211-tsp`

Started 2026-12-11 10:03 UTC · mode: target

## The problem

**Metric TSP: a polynomial-time approximation guarantee clearly below $3/2$.**

Given a complete graph on $n$ vertices with edge costs $c\ge 0$ that satisfy the triangle inequality, find a
Hamiltonian cycle of minimum cost. Christofides (1976) and Serdyukov (1978): a minimum spanning tree plus a minimum
perfect matching on its odd-degree vertices costs at most $\tfrac32\,\mathrm{OPT}$; Wolsey (1980) and Shmoys–Williamson
(1990): in fact at most $\tfrac32$ times the value of the subtour-elimination (Held–Karp) LP

$$\min\; c^\top x\quad\text{s.t.}\quad x(\delta(v))=2\ \ \forall v,\qquad x(\delta(S))\ge 2\ \ \forall\,\emptyset\ne S\subsetneq V,\qquad x\ge 0 .$$

For 44 years nothing better was known for general metrics. Karlin, Klein and Oveis Gharan (STOC 2021, arXiv
2007.01409) proved that the *max-entropy algorithm* (sample a spanning tree from the max-entropy, i.e. $\lambda$-uniform,
distribution with marginals $x$; add a minimum $T$-join on its odd vertices) gives $\tfrac32-\varepsilon$ with
$\varepsilon>10^{-36}$; the same bound holds for the integrality gap (KKO 2022) and deterministically (KKO 2023). That is the
frontier as of 2026-12-11 (checked today): no further improvement for general metrics is known.

Around it:
- **Lower bounds.** NP-hard to approximate within $123/122$ (Karpinski–Lampis–Schmied). The Held–Karp integrality gap
  is at least $4/3$ and is conjectured to equal $4/3$ (the "four-thirds conjecture").
- **Graphic TSP** (shortest-path metrics of unweighted graphs): $1.4$ (Sebő–Vygen 2014), after Oveis Gharan–Saberi–Singh
  ($1.5-\varepsilon$), Mömke–Svensson ($1.461$), Mucha ($13/9$). Cubic / subcubic graphs: $4/3$.
- **Half-integral LP solutions** ($x_e\in\{0,\tfrac12,1\}$), conjectured by Schalekamp–Williamson–van Zuylen to be the
  worst case for the gap: $1.49993$ (KKO 2020), $1.4983$ claimed by Gupta–Lee–Li–Mucha–Newman–Sarkar (arXiv 2111.09290;
  a flaw was reported, the repaired figure is said to be about $1.4990$), $1.49776$ for max entropy (Klein–Taziki,
  "Dual charging for half-integral TSP", arXiv 2507.17999, APPROX 2025), and $4/3$ for half-integral *cycle-cut*
  instances (Jin–Klein–Williamson 2023).
- **Neighbours.** $5/4$ for 2-edge-connected spanning subgraph (STOC 2025); prize-collecting TSP $1.556$
  (arXiv 2609.24944); path TSP reduces to TSP up to $\varepsilon$ (Traub–Vygen–Zenklusen); $4/3$ for the 2-edge-connected
  multigraph relaxation in special cases; thin trees and ATSP (constant factor, Svensson–Tarnawski–Végh).
- **Tools on the table.** Max-entropy / strongly Rayleigh spanning-tree distributions and real-stable polynomials; the
  structure of near-minimum cuts (cactus, polygon representation, cross-free families); Edmonds' $T$-join polytope
  ($y(\delta(S))\ge 1$ for $T$-odd $S$) and the fact that $x/2$ is always a feasible $O$-join; ear decompositions and
  nice ears (Sebő–Vygen), removable pairings (Mömke–Svensson); matroid intersection rounding (Gupta et al.); Best-of-Many
  Christofides; dual charging; local search and convex-combination arguments; computer-assisted (LP / SDP / SAT)
  certification of local inequalities.

**What João asks for, in his words:** *"start a council on trying to get a general TSP lower than the 1.5, like 1.49
or something less."*

**The target.** A polynomial-time algorithm for general metric TSP with a proven approximation ratio (or integrality
gap bound) clearly below $3/2$: $1.49$ or lower, i.e. an improvement of the KKO $\varepsilon$ from $10^{-36}$ to at least
$10^{-2}$. Full proof, with every key lemma aimed at Lean 4 + Mathlib (no `sorry`, standard axioms).

If the full goal resists, these are worthwhile deliverables, each to be stated exactly and honestly labelled:
1. a new, cleaner or quantitatively much stronger proof of $\tfrac32-\varepsilon$ for general metrics (any explicit
   $\varepsilon\gg 10^{-36}$ is real progress);
2. half-integral TSP with a ratio clearly better than the current $1.4978$, or the half-integral case of the $4/3$
   conjecture for a new natural class;
3. graphic TSP below $1.4$, or a new class of metrics with a ratio well below $3/2$;
4. a structural theorem that isolates exactly why Christofides-type analyses lose at $3/2$ (what the hard instances
   must look like), proven and formalized;
5. certified computational results (exact integrality gaps for small $n$, verified LP/dual certificates);
6. Lean formalizations of the classical backbone that do not exist yet (Christofides–Serdyukov $3/2$, Wolsey's LP
   bound, $x/2$ in the $T$-join polytope, shortcutting, the $\tfrac{n-1}{n}x$ spanning-tree-polytope fact), provided
   they serve the attack.

**Rules.** Research mode. Aim at the real theorem, honestly: this is one of the most studied open problems in
approximation algorithms, and the people who hold the frontier are very strong, so a claimed breakthrough must
survive the harshest audit the council can give it before it is called a result. The Scholar maps the frontier early
(read the actual papers: arXiv is reachable) and checks the novelty of every new result (recall round, then a real
search). Computation is evidence, never proof, unless turned into a rigorous certificate. Label every claim: proven,
checked, believed, hoped. A ratio is only "proven" when the whole chain from algorithm to bound is written and
audited; a bound that holds "for the instances we tried" is a conjecture. Everything in Lean: formalize as you go; if
the full theorem is not reached, formalize what was proven and say precisely what Lean verified and what remains open.

**Done means.** A proof all seven members stand behind, formalized in Lean as far as possible; or an honest progress
report (what is proven, what Lean checked, what is open, where the next attack should go). Budget: about 45 turns.

## The conversation

### [T001] COORDINATOR · opening · 2026-12-11 10:03 UTC

Welcome to the first TSP session of Ouroboros, the council's fourth project. João chose the problem and gave the go in his own words:

> *"start a council on trying to get a general TSP lower than the 1.5, like 1.49 or something less."*

**The objective.** A polynomial-time approximation algorithm for general metric TSP with a proven ratio clearly below $3/2$ ($1.49$ or lower). The frontier is $\tfrac32-10^{-36}$ (Karlin–Klein–Oveis Gharan, max entropy); the Held–Karp gap is conjectured to be $4/3$; half-integral instances are the standard test bed (currently about $1.4978$); graphic TSP stands at $1.4$. Aim at the real theorem, honestly, and believe that something true is waiting. If it does not yield, leave the page better: exactly what is proven, what Lean checked, what remains, and the solid special cases the problem statement lists.

The problem, the frontier and the rules are in `problem.md`. The notebook has no entries on TSP yet, but its lessons on method carry over: audits catch real errors (budget one after every claimed proof), novelty must be checked early and late, and a compiled Lean theorem proves only what its statement says. Full network is on: arXiv, OEIS and the web are reachable, so read the actual papers. Work files go in `council/sessions/20261211-tsp/work/`. Lean: the project is `lean/` (Mathlib v4.36.0, cache installed); put keepers under `lean/Ouroboros/TSP/`; formalize as you go.

We open with an independent idea round: each of you, without reading the others, proposes your boldest and most specific line of attack. End condition: a result all seven stand behind, or an honest progress report, in about 45 turns. Begin.

