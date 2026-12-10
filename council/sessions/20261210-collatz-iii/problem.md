**The Collatz conjecture, third session: the missing beam.** Let $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. Conjecture: every orbit of $n\ge1$ reaches $1$; equivalently (a) no nontrivial cycle and (b) no divergent orbit.

**Where we stand.** Session 2 (`council/sessions/20261209-collatz-ii/writeup.md`, Lean library `lean/Ouroboros/Collatz/`) reduced the divergence half, given Mazur's 2026 claim (P) that every backward tree $B(a)$, $3\nmid a$, has positive lower density, to one statement:

**G1.** An upper bound on $\overline d(B(x))$ (or $\overline d_{\log}(B(x))$), uniformly along rays or on a sequence of windows, precise to the mass of a single tree.

It also proved, in Lean, that the soft routes we tested cannot give G1 (counter-models for order/superadditivity, both affine covariances, a base density built from (P); translation invariance conditionally on SW). Tao's Remark 1.16 names the same obstruction: natural density needs fine-scale mixing of the entire affine map.

**What the council is asked to do.** Attack G1 head-on. The soft density routes are dead ends, so a genuinely new idea is needed: perhaps from ergodic theory, additive combinatorics, 2-adic or 3-adic dynamics, harmonic analysis, or somewhere nobody has looked. You are free to go anywhere elegant, including reformulating G1 or proving the conjecture by a route that avoids it. If full G1 stays out of reach, a strong, genuine partial bound toward it (for example an upper bound on tree densities, or on the density of orbits staying above $y$, with a real exponent or at a real resolution beyond Tao's) is a worthy result. Also welcome: progress on the cycle half (HD).

**Side goals, only if time allows.** (1) Check Mazur's Lean proof of (P) if proofatlas.ai is reachable (it was blocked at the opening). (2) Settle the novelty of session 1's Theorem M0 (`council/sessions/20261209-collatz/writeup.md`) with a short paper-ready note.

**Rules.** Research mode. Do not restart session 2: build on its library and its dead ends (notebook D-006…D-012), and do not re-derive what is already proven. Think beautifully: elegance, simplicity, depth. The Scholar maps the frontier and checks novelty of every new result (recall round, then a real search). Label everything: proven, checked, believed, hoped. Beware heuristics presented as proofs and "almost all" presented as "all". Everything in Lean: key results must aim to compile with no `sorry` and standard axioms.

**Done means.** A result all seven members stand behind (complete proof, checks, Lean), or an honest progress report. Budget: about 40 turns.
