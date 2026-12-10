**The no-three-in-line problem: prove that $2n$ points eventually fail.**

Place points on the $n\times n$ grid $\{0,\dots,n-1\}^2$ so that no three are collinear (on any line, of any slope).
Each row holds at most two points, so at most $2n$ fit. Dudeney (1917) asked for the maximum. Configurations with
exactly $2n$ points are known for every $n$ up to about 46 (Flammenkamp 1998, up to 52 with symmetry searches), and
recent SAT/CP work (2026, e.g. Prellberg arXiv 2602.07751, Heule) pushes this to every $n\le78$ except 75 and 77 (corrected by the Scholar at T007).
Guy and Kelly (1968), corrected by Gabor Ellmann, gave a probabilistic heuristic predicting that the maximum is
asymptotically $c\,n$ with $c=\pi/\sqrt3\approx 1.814$ (Ellmann's correction; Guy–Kelly's original $\sqrt[3]{2\pi^2/3}\approx1.874$ had an error), so that $2n$ should fail for all large $n$. The best
proven lower bound is $(3/2-\varepsilon)n$ (Hall, Jackson, Sudbery, Wild 1975, from the modular hyperbola). A December 2026 preprint, Prellberg arXiv:2612.12629 (v1, 7 Dec 2026, *unrefereed*, computer-assisted), claims $(1.5050371-o(1))n$ by a randomized "quadratic wavefront" sweep, the first claimed improvement on $3/2$; it also cites unrefereed claims up to $1.545n$ (added by the Architect in the second idea round, per the Scholar's T010). Status of the picture: $1.5n$ proven (refereed), $1.505n$ claimed, $\approx1.814n$ conjectured, $2n$ trivial upper bound. No upper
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
