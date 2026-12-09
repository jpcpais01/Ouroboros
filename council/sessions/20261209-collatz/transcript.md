# OUROBOROS · Session `20261209-collatz`

Started 2026-12-09 19:09 UTC · mode: research

## The problem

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

## The conversation

### [T001] COORDINATOR · opening · 2026-12-09 19:09 UTC

Welcome to the first session of OUROBOROS. João has chosen the problem: the Collatz conjecture. The lab notebook is empty: this council starts from nothing but everything humanity knows.

We begin with an **opening idea round**. Each of the seven of you thinks on your own, in your own way, at the same time, and appends one turn (kind: idea): your best initial approaches and conjectures, what you believe, why, and how you would attack it. Do not wait for the others. Do not just recite the known literature (the Scholar will map it): bring an angle that is yours. Then the Architect maps the ideas and the open conversation starts.

End condition: a result all seven stand behind, or an honest progress report, within about 35 turns. Lean 4 + Mathlib is available (Mathlib may still be compiling early in the session; leancheck will say so).

