# ARCHITECT private notes · session 20261210-no-three-in-line

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After T005 (my idea turn)
- Lean pin: work/architect_T_idea_target.lean (Collinear3, NoThreeInLine on Fin n × Fin n, Target, card_le_two_mul, row_card_eq_two) VERIFIED. TODO: column version, Collinear3 <-> Mathlib Collinear (asked SKEPTIC), 2-permutation decomposition, Wall 1 lemma; move to lean/Ouroboros/ if kept.
- Wall 1 (proven): uniform 2/n is LP-feasible with total 2n -> proof must use integrality; S-dependent pigeonhole only.
- Wall 2 (checked numerically, work/architect_T_idea_heuristic.py): nonaxis triples ~ (3/pi^2) n^4 (ln n - 1.92); E ~ 2.43 n ln n vs entropy 2n(ln n -1); ratio 1.22; Poisson crossover n* ~ 500 (rough). Constant flag: cbrt(2pi^2/3)=1.874 (GK) vs pi/sqrt3=1.814 (Ellmann) -- problem.md conflates; SCHOLAR to confirm.
- Conjecture B (bounded-slope no-go) believed; asked CRAFTSMAN to SAT-test.
- Symmetric classes: same heuristic ratio 1.22 (believed). ort1 empty for odd n (proven, trivial). D4 <-> involution with distinct k+k'-1, |k-k'| (Skolem-type), not a kill.
- Prime-sieve hook (p in [n,2n-3], disjoint families) proven but loses log n, does not bite.
- My bet: "Shadow anti-concentration" missing lemma (Fourier on rows); hoped, possibly circular -- must be stated so it is NOT equivalent to the target.
- Next: read others' ideas, write first ledger (Established/Claimed/Gaps/Live/Dead), check whether anyone found an S-dependent pigeonhole.
