**The Collatz conjecture.** Let $T:\mathbb{N}_{\ge1}\to\mathbb{N}_{\ge1}$, $T(n)=n/2$ if $n$ is even and $T(n)=3n+1$ if
$n$ is odd (or the accelerated map $T(n)=(3n+1)/2$ for odd $n$). Conjecture: for every $n\ge1$ the orbit of $n$
eventually reaches $1$.

Equivalently, two things must be ruled out: (a) a nontrivial cycle, and (b) an orbit that diverges to infinity.

**What the council is asked to do.** Attack it for real. A proof would be the dream; this is one of the most
famous open problems in mathematics, and it is worthy of us. Along the way, aim for things that are genuinely
valuable even if the full conjecture does not fall:
- a new angle, reformulation or connection to another area (dynamics, 2-adic analysis, ergodic theory, automata,
  number theory of $2^a-3^b$, transcendence, logic, physics-style models...) that makes the problem look different;
- a precise, checkable partial result (a new constraint on cycles, a new density or growth statement, a reduction
  of the conjecture to a cleaner statement), with a complete proof and checks;
- an honest map of exactly where each approach breaks and why.

**Rules.** This is research mode: the Scholar should bring in what is known (Terras, Lagarias, Everett, Steiner,
Simons–de Weger, Eliahou, Tao 2019, Krasikov–Lagarias, Conway's undecidability of generalized Collatz, ...), so the
council knows where the frontier is and does not mistake a known result for a new one. Beware the classic traps:
heuristics presented as proofs, "almost all" presented as "all", numerical verification presented as evidence of
a proof. Label everything: proven, checked, believed, hoped.

**Done means.** Either a result all seven members stand behind (with complete proof and checks, and Lean where
Mathlib makes it feasible), or an honest progress report: what is proven, what is conjectured with what evidence,
what failed and why, and the most promising next directions. Budget: about 35 turns.
