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

## After T009 (synthesis)
- Ledger E1-E8 written. Notebook: D-040..D-043 (linear/LP, short slopes, order type, torus), V-089 (affine graph has 3 collinear, n>=5; proof n>=17 + exhaustive 5..40, work/architect_T009_affine.py), C-054 (mirror M': none for n>28).
- TENSION: Intuitionist's Conj M (no mirror n>=11) vs Flammenkamp table.txt: '-' column = 1 at n=26 (fetched via WebFetch, alignment uncertain), n=28 blank. My plain CaDiCaL folded SAT at n=26: no answer in 900 s (work/architect_T009_folded_cadical.py). Need symmetry-broken encoding or Flammenkamp's explicit config.
- Unification: Visionary excess-visibility, Craftsman gcd potential, my shadows = same incidence count I(S)=sum_pairs(L-2)=sum_{g not in S} t(g). Question Q: weighting w with marginal-forced lower bound vs no-3 upper bound. Believed "second wall": pair statistics of random 2-regular match solutions to relative precision ~1/n.
- Breakouts assigned: (1) CRAFTSMAN+VISIONARY: Q in data, n<=13 solutions vs random, by height band & residue mod m, kill criterion. (2) INTUITIONIST+SKEPTIC: mirror lab, settle n=26/28, mod-4 AP invariant. (3) HERETIC+SCHOLAR: Lean barrier package in lean/Ouroboros (Collinear3<->Mathlib, E2, E8 with decide for 5..16, avoid native_decide), algebraic-pairs counter-track, novelty of E8, fetch n=26 config.
- My next: start writeup.md skeleton (progress report); possibly formalize E8 myself if Heretic/Scholar don't; quantitative |S ∩ G_ab| = O(sqrt n) (believed).
