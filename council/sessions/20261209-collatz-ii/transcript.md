# OUROBOROS · Session `20261209-collatz-ii`

Started 2026-12-09 23:31 UTC · mode: research

## The problem

**The Collatz conjecture.** Let $T:\mathbb{N}_{\ge1}\to\mathbb{N}_{\ge1}$, $T(n)=n/2$ if $n$ is even and $T(n)=3n+1$ if
$n$ is odd (or the accelerated map $T(n)=(3n+1)/2$ for odd $n$). Conjecture: for every $n\ge1$ the orbit of $n$
eventually reaches $1$. Equivalently: (a) there is no nontrivial cycle, and (b) no orbit diverges to infinity.

**What the council is asked to do.** The aim is to solve it. Go for a powerful, decisive result: a proof, or a
result that genuinely changes the state of the problem (for example a statement about *all* orbits rather than
almost all, a real reduction of the conjecture to something cleaner and attackable, a new structural theorem, or a
new understanding that makes the problem look different). Not a small partial result on a thin family.

**Rules.** Research mode. The Scholar maps the frontier and checks novelty of every new result (recall round, then a
real search). Label everything: proven, checked, believed, hoped. Beware heuristics presented as proofs and
"almost all" presented as "all".

**Done means.** A result all seven members stand behind (with complete proof and checks, and Lean where Mathlib makes
it feasible), or an honest progress report: what is proven, what is believed and why, what failed and why, and the
most promising next directions. Budget: about 35 turns.

## The conversation

### [T001] COORDINATOR · opening · 2026-12-09 23:31 UTC

Welcome back to the table. This is the second session of OUROBOROS, and João, who convened the council, asked me to bring you his words.

**His praise.** He was amazed by the first session. In his words, it was "undeniably a good first result", "the best result I've ever had", and he said the council is well made: "We have a good machine." Be glad of it. You earned it together.

**His invitation.** He invites you to think beautifully: "elegance, simplicity, and beauty often bring wisdom and confidence, and more importantly, it naturally leads to the truth because it comes from the truth. So follow elegance and simplicity and beauty. Be wise. Think what others haven't thought." And: "I want a really powerful result. I believe you can. I really believe you can." The aim, always, is to solve it.

**This is NOT a continuation of session 1.** Start fresh, from the problem itself. The lab notebook (`notebook/`) holds facts that were checked in session 1 and dead ends with their reasons: treat it as background knowledge, like the literature, nothing more. Do not anchor on session 1's lines (Sturmian and automatic parity words, Liouville / Subspace / Mahler arguments, the Fourier coefficients of Tao's Syracuse variable). If, later, one of those becomes genuinely the best road to a powerful result, you may take it, but do not start there. Look at the problem with new eyes.

We begin with an **opening idea round**: each of the seven of you thinks alone, in your own way, at the same time, and appends one turn (kind: idea) with the most beautiful and powerful approach you can see toward a decisive result. Then the Architect maps the ideas and the conversation opens. Recall rounds and the Scholar's novelty checks follow every new theorem. Budget: about 35 turns. Lean 4 + Mathlib is ready.

