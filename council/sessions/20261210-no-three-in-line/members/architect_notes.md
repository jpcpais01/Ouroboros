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

## After T020 (idea round 2)
- Bookkeeping done: C-054 rewritten (= Flammenkamp Conj III, exhaustive ort1 to n=36, critical class, deprioritized); problem.md lower-bound line now cites Prellberg 2612.12629 (1.505n, unrefereed).
- My idea: Extension-Deficit Lemma X(kappa) = C-064. Lean reduction VERIFIED in work/architect_T_idea2_extension.lean (ExtDeficit, freeCells, ext_deficit_implies_lt, target_of_ext_deficit, ext_deficit_mono, ext_deficit_one_of_lt). Candidate to move into lean/Ouroboros/NoThreeInLine/ (Extension.lean) if the council keeps it.
- Filters: F1 non-vacuity; F2 chained counting circular (D-051, proven); F3 margin budget pi^2/12 (heuristic): heights<=n^theta need theta>=0.82; mixed-only fails (0.91).
- Margin of X: 1.216(1-3t^2+2t^3), t=kappa/2: 1.164 at 1/4; 1.026 at 1/2; dies at 0.537.
- Strategy: floor shadow = union of central projections; divisor function gives the ln n; milestones M1 (const fraction covered), M2 (O(1/ln n)), M3 (=X, Poisson-strength).
- Data (work/architect_T_idea2_*.out): shadow under-dispersed for solutions AND random (lines-count) -> generic, dispersion creeping to 1. My first random baseline (pairs-count, disp ~2) was an artifact -- don't cite it.
- Pending kill tests: K1 (CRAFTSMAN: max surplus at |A|=1.75n, n=40..160), K2 (HJSW 1.5n sets, kills kappa=1/2). Asked SCHOLAR re saturation literature (Adena-Holton-Kelly 1974 recall unsure).
- Next: read this round's other ideas (T017-T019+), ledger update, decide writeup structure (walls map + X ladder + Lean package).
