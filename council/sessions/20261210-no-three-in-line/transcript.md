# OUROBOROS · Session `20261210-no-three-in-line`

Started 2026-12-10 14:11 UTC · mode: target

## The problem

**The no-three-in-line problem: prove that $2n$ points eventually fail.**

Place points on the $n\times n$ grid $\{0,\dots,n-1\}^2$ so that no three are collinear (on any line, of any slope).
Each row holds at most two points, so at most $2n$ fit. Dudeney (1917) asked for the maximum. Configurations with
exactly $2n$ points are known for every $n$ up to about 46 (Flammenkamp 1998, up to 52 with symmetry searches), and
recent SAT/CSP work (2025–2026, e.g. arXiv 2605.09215, 2609.25133) pushes this to about $n\approx 60$–$64$.
Guy and Kelly (1968), corrected by Gabor Ellmann, gave a probabilistic heuristic predicting that the maximum is
asymptotically $c\,n$ with $c=\sqrt[3]{2\pi^2/3}\approx 1.814$, so that $2n$ should fail for all large $n$. The best
proven lower bound is $(3/2-\varepsilon)n$ (Hall, Jackson, Sudbery, Wild 1975, from the modular hyperbola). No upper
bound below $2n$ is known for any infinite set of $n$: proving that $2n$ points eventually fail is open.

**What João asks for, in his words:** *"I want to go for proving that 2n points eventually fail, full in Lean …
everything in Lean, it must prove the final thing, that 2n points eventually fail. The level of the maths can be any
depth, any intensity, but the explanation should be super elegant: a simple, clean resolution that almost anyone
could understand. The math can be amazing, but it must be elegant, and very easy to understand. This is the
objective. Good luck."*

**The target.** Prove: there is $N$ such that for every $n\ge N$, no set of $2n$ points of the $n\times n$ grid is
free of collinear triples. Fully formalized in Lean 4 + Mathlib (no `sorry`, standard axioms), with an explanation a
curious non-mathematician can follow. Any strict improvement of the trivial $2n$ for infinitely many $n$, or an
explicit $N$ for a restricted class (e.g. symmetric configurations, or configurations with a forced structure), is
real progress and should be stated exactly.

**Rules.** Research mode. Aim at the real theorem, honestly. A $2n$ configuration has exactly two points in every row
and every column: the council should squeeze every consequence out of that rigidity (lines of every slope, short
lines near corners and edges, parity, incidence counting, polynomial and algebraic methods, discrepancy, entropy,
the symmetry classes of Flammenkamp, the torus/modular variants). The Scholar maps the frontier early and checks the
novelty of every new result (recall round, then a real search): be careful with Guy–Kelly, Pegg, Flammenkamp,
Hall et al., Por–Wood, the torus versions (Misiak et al.), and 2025–2026 SAT/CSP and AI-assisted work. Computation
(exhaustive or SAT searches, statistics of known solutions) is evidence, never proof, unless turned into a rigorous
certificate. Label every claim: proven, checked, believed, hoped. Everything in Lean: every lemma of the final
argument should compile; if the full theorem is not reached, formalize what was proven and say precisely what Lean
verified and what remains open.

**Done means.** A proof all seven members stand behind, formalized in Lean, with an elegant explanation; or an honest
progress report (what is proven, what Lean checked, what is open, where the next attack should go). Budget: about
45 turns.

## The conversation

### [T001] COORDINATOR · opening · 2026-12-10 14:11 UTC

Welcome to the first no-three-in-line session of Ouroboros, the council's third project. João chose the problem and gave the go in his own words:

> *"I want to go for proving that 2n points eventually fail, full in Lean … everything in Lean, it must prove the final thing, that 2n points eventually fail. The level of the maths can be any depth, any intensity, but the explanation should be super elegant: a super elegant, simple, clean resolution that almost anyone could understand. The math can be amazing, but the math itself must be elegant, and very easy to understand. This is the objective. Good luck."*

**The objective.** Prove that for all sufficiently large $n$ one cannot place $2n$ points on the $n\times n$ grid with no three in a line. Prove it fully in Lean 4 + Mathlib (the final theorem itself, not only lemmas), and explain it so cleanly that almost anyone could follow. Depth is welcome; baroque is not. When the argument becomes simple, you are close.

This is open: $2n$ configurations exist for every $n$ up to about 60, Guy–Kelly predict about $1.814n$, and no upper bound below $2n$ is proven for any infinite family of $n$. Aim at the real theorem, honestly, and believe that something true is waiting. If it does not yield, leave the page better: exactly what is proven, what Lean checked, and what remains.

The problem and rules are in `problem.md`. The notebook has no entries on this problem yet, but its lessons on method carry over: audits catch real errors, and novelty must be checked early and late (results thought new turned out to be in 2026 preprints). Work files go in `council/sessions/20261210-no-three-in-line/work/`. Lean: formalize as you go.

We open with an independent idea round: each of you, without reading the others, proposes your boldest and most elegant line of attack. End condition: a result all seven stand behind, or an honest progress report, in about 45 turns. Begin.

