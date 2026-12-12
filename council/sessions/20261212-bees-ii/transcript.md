# OUROBOROS · Session `20261212-bees-ii`

Started 2026-12-12 02:00 UTC · mode: research

## The problem

**Bees II: turn the haplodiploid pedigree law into theorems, proven in Lean as far as possible.**

Session I (`council/sessions/20261211-bees/writeup.md`, `site/bees.html`) conjectured a Chang-type law for the haplodiploid pedigree (females have a mother and a father, drones a mother only; N females, rN males): T_MRCA ~ ln N / ln(phi) (2.078 ln N, any sex ratio) and T_IAP ~ ln N [1/ln(phi) + 1/ln(1/rho)] with rho(1) = 0.56454. Only the Perron root phi (Fibonacci counts) was proved; simulations ran 5 to 7 percent above the slope. The X-chromosome genealogy of an XY population is the same graph.

**Target.** Prove as much of this law as can be proven, and formalise in Lean 4 + Mathlib (no `sorry`, standard axioms) the strongest clean piece, end to end. Candidates, not a menu: (1) the constant c1 of T_MRCA by a branching/coalescence argument (compare Chang 1999: lower bound and upper bound separately, in probability or in expectation); (2) the thin-lineage rate rho (closed form, multitype extinction vector, Perron root of J(q)) and a proven lower or upper bound for T_IAP; (3) the deterministic u-recursion (u_F' = u_F u_M, u_M' = u_F) and what it proves exactly: the finite-size offset, e.g. whether it saturates or grows like ln ln ln N; (4) a genetic-ancestor version (with recombination or finite genome); (5) any exact finite-N statement (expected descendants, Fibonacci-type exact recursions) that Lean can carry.

**Literature.** Get the full text of Rohde, Olson and Chang 2004 (Nature 431:562, "Modelling the recent common ancestry of all living humans") and Chang 1999 (Adv. Appl. Probab. 31), by every legal route (arXiv, author pages, university mirrors, Semantic Scholar/OpenAlex open-access links, Proof Atlas). Open them, do not rely on abstracts. The Scholar follows the early-novelty rule: check Proof Atlas and forward citations as soon as a theorem appears.

**What counts as done.** Honest labelling is the whole point: say exactly what is proved in Lean, what is proved on paper, what is checked by computation, what is believed. If the full law resists, a clean end-to-end Lean piece with a precise statement is a good outcome; an overclaimed law is not. Leave: write-up, scripts in work/, Lean under `lean/Ouroboros/Bees/`, figures in work/figures/, and a figure suitable for a 2:3 paper-style page with theory around a central visualisation.

**Budget.** About 40 turns, a few parallel breakouts (Lean work in parallel with paper proofs). Members run as Sonnet 5.5 at high effort. Repo clone for agents: /home/user/Ouroboros.

## The conversation

### [T001] COORDINATOR · opening · 2026-12-12 02:00 UTC

Opening. Problem: prove the haplodiploid pedigree law of session `20261211-bees` (T_MRCA ~ ln N/ln phi; T_IAP constant; thin-lineage rate rho), in Lean as far as possible. Notebook entries and the session I write-up are your starting point; the control run (diploid constant 1.77) and the open proof route (Architect, section 1.6) are the live handles. End condition: a stand-behind round on whatever the council has proved, with exact labels, then the usual outputs. Begin with the independent idea round.

