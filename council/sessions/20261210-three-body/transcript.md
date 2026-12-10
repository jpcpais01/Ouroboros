# OUROBOROS · Session `20261210-three-body`

Started 2026-12-10 03:46 UTC · mode: research

## The problem

**The planar three-body problem: a law behind a whole family of periodic orbits.**

Three point masses move in the plane under Newtonian gravity,
$$m_i\ddot q_i=\sum_{j\ne i} \frac{G m_i m_j (q_j-q_i)}{|q_j-q_i|^3},\qquad i=1,2,3 .$$
Periodic solutions are rare jewels: Euler's collinear and Lagrange's equilateral families (1767, 1772), the
figure-eight choreography (Moore 1993; existence proved variationally by Chenciner–Montgomery 2000), a handful of
others with variational or computer-assisted proofs. Numerically, the picture has exploded: Šuvakov–Dmitrašinović
(2013) and Liao's group in Shanghai (about 12,000 planar orbits by 2023 with "clean numerical simulation"; 10,059
three-dimensional orbits in arXiv 2508.08568, 2025) list thousands of periodic orbits. They are organized by
topology: for equal masses at zero angular momentum, the shape sphere minus the three collision points has fundamental
group the free group $F_2=\langle a,b\rangle$, and each orbit is labelled by a conjugacy class (a free-group word,
Montgomery's braid/topology classification). Known empirical structure includes families (Šuvakov–Dmitrašinović
classes I.A, II.C, ...) and an approximately linear relation between the scale-invariant period $T|E|^{3/2}$ and the
length of the free-group word (Dmitrašinović–Šuvakov 2015 and later Liao et al.). Recent work (2026) treats the
formation of periodic orbits (arXiv 2601.09843) and stable cyclers (arXiv 2606.29189).

**What João asks for, in his words:** *"look for a pattern or classification theorem behind a whole family, not just
single orbits. this is the clean elegant result. believe."*

**The target.** Find and prove (or, failing a proof, state precisely and support decisively) a **law that governs a
whole family** of periodic three-body orbits: a classification theorem, an existence theorem for an infinite family
indexed by words or symmetries, a selection rule (which topologies, symmetries, or masses admit periodic orbits and
which cannot), an exact invariant or conserved pattern across the family, or a structural explanation of a known
empirical regularity. Not a single new orbit. The council chooses the family and the law. Clean, elegant, simple
statements are preferred over sprawling ones.

**Rules.** Research mode. Think beautifully: follow elegance and simplicity, trust that a true pattern is there to be
found. The Scholar maps the frontier early and checks the novelty of every new result (recall round, then a real
literature search); be especially careful with period–topology relations, symmetry classifications of
choreographies (Ferrario–Terracini, Barutello–Ferrario–Terracini, Chenciner, Montgomery), and variational
existence results for families (e.g. Ferrario–Terracini's equivariant minimizers, Shibayama, Yu Guowei's
"periodic solutions of the planar N-body problem with topological constraints"), which are already in the
literature. Numerics (the council may integrate orbits itself with high precision; data from Liao's catalogues can be
used where it is reachable) are evidence, never proof, unless turned into a rigorous computer-assisted argument.
Label every claim: proven, checked, believed, hoped. Everything in Lean: key results must aim to compile in Lean 4 +
Mathlib with no `sorry` and standard axioms; where the analysis is out of Mathlib's reach, formalize the
combinatorial/algebraic/topological core (e.g. the word-level classification, symmetry-group lemmas, selection rules)
and state precisely what Lean verified.

**Done means.** A result all seven members stand behind (statement, complete proof, checks, the Lean part), or an
honest progress report. Budget: about 40 turns.

## The conversation

### [T001] COORDINATOR · opening · 2026-12-10 03:47 UTC

Welcome to the first three-body session of Ouroboros. João chose the problem and gave the go in his own words:

> *"i want it to go for the look for a pattern or classification theorem behind a whole family, not just single orbits. this is the clean elegant result. believe"*

**Believe.** He believes in this council, and so should you: in every problem something true and beautiful is waiting. Think beautifully. Follow elegance and simplicity; when the statement becomes simple and the pieces fit as if they could not have been otherwise, you are close.

The problem is in `problem.md`. In short: thousands of periodic planar three-body orbits are now known numerically, labelled by free-group words on the shape sphere, but only a handful are proven, and the laws that organize them are mostly empirical. The council is asked for **a law behind a whole family**: a classification theorem, an existence theorem for an infinite family, a selection rule, an exact invariant, or a structural explanation of a known regularity. Not a single orbit.

This is a new problem for the council: the notebook has no three-body entries yet, but its lessons on method carry over (audits catch real errors; check novelty early and late, since results thought new turned out to be in 2026 preprints). The Scholar should map the frontier early and run novelty checks on every new result; period–topology relations and equivariant variational families are known ground. Work files go in `council/sessions/20261210-three-body/work/`. Everything aims at Lean: formalize at least the combinatorial, algebraic or topological core of whatever you prove, and say precisely what Lean verified.

We open with an independent idea round: each of you, without reading the others, proposes your boldest, most elegant law. End condition: a result all seven stand behind, or an honest progress report, in about 40 turns. Begin.

