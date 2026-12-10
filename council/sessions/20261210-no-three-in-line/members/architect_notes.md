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

## After T024 (stock-take, synthesis)
- LEAN: Hyperbola.lean (H0: hyp_pair_of_squares, hyp_pair_of_neg_squares, hyp_pair_same_char_three_mod_four; reusable diagPt/antiPt, hyp p k = filter (x+1)(y+1)=k on Fin (p-1)) and Extension.lean (X ladder) moved INTO lean/Ouroboros/NoThreeInLine/, aggregator updated, lake build OK, standard axioms (work/architect_T024_axioms.lean). Notebook V-099 (H0), V-100 (X ladder), C-065 (saturation exponent beta), D-052 (energy split as reduction).
- Energy check work/architect_T024_energy.py/.out: Z solutions E/m^3 ~1.25x random (~2/n), hyperbola pairs random-level, affine pairs ~0.16. Known_solutions copy at /tmp/n3l/arch_ks/known_solutions (re-download if gone).
- SPINE (believed): every forcing tool reaches theta=1/2 of log-scales (P2, mod-q, adelic, E4/Minkowski sqrt(2n)); GK needs pi^2/12=0.822; W7 twin => the extra must be archimedean.
- Wall list: E2, E3, E4/F3, pair-stats, B5, T016+F2, W6 (Scholar single modulus), W7 (Visionary twin). Naming: Scholar's 'W6' and Visionary's 'W6' clash -> I renamed Visionary's to W7.
- Verdicts: Theorem H = restricted theorem to finish (Lean H0 done; steps 1-2 to Heretic; Theorem H with named hypothesis QEquidist to Skeptic; effective Weil const to Scholar; Craftsman bridge small p). Slice rank alive pending AG(2,p) (low prior). H-count + X = one direction C-065 (beta>0 consolation; beta>1 Target). Twin: wall+lab, split dead. Staircase: evidence. S = growing-gap theorem (never a stepping stone).
- GAP to state in writeup: H/E8/H0 all use a law/symmetry of each half; nothing transports to lawless sets.
- Plan: Phase 3 T025-T036 finish algebraic-candidates-die; Phase 4 T037-T045 writeup (I draft from ~T030). Writeup spine in T024 §5.
- TODO: V-097 text in verified.md still says 'awaiting second reader and Lean' (stale; Heretic T017 did both) -- mention in writeup; check K1/K2 + q=3 SAT + AG(2,p) results next turn; start writeup.md skeleton.

## After T033 (stock-take 2 + writeup draft 1)
- writeup.md CREATED (progress report): plain-words page first (João), §1 problem/Lean Target, §2 algebraic candidates die (E8, torus line, H0, H steps, H in Lean mod QEquidist, H* C-071), §2.4 transport gap, §3 walls table + one-number spine + portrait (6 necessary conditions), §4 reformulations, §5 evidence, §6 dead ends, §7 Lean table, §8 next attacks. PENDING markers: H* (Skeptic 2nd read of T032 §C; Craftsman independent window 461..9697; Heretic Lean), Lemma P audit, Theorem R 2nd reader, C-069 B&B audit, final Lean audit, acknowledgements/file index.
- DECISIONS: W8 adopted (D-057); spine reworded = cross pairs between the two permutations + must use something char-2 lacks (order or 3-AP collinearity); 'archimedean' retracted. Slice rank closed D-056 (cite GR on >=4-point lines). C-065 H-count half superseded by C-068; C-063(b) n/log n dropped.
- H* acceptance for Lean: hypotheses WeilH+HasseH about the curve, minorant proved in Lean; fallback = explicit Q_A lower bound as named hypothesis (must be labelled weaker).
- Target estimate <1% in remaining turns. Priorities: (1) H* audit/window/Lean; (2) INTUITIONIST lattice-doubling lemma (Kloosterman); (3) VISIONARY C-067 n=9 by hand; (4) SKEPTIC audits (Lemma P, Theorem R, C-069). Members review their writeup sections from T040; Skeptic final Lean audit T043; I finalize T044-45.
- TODO next turn: fill PENDING markers from T034+ results; update Lean table with H* file name; check plain-words page against members' objections; add file index + acknowledgements; notebook final pass (V-097 stale text; promote C-071 if Skeptic passes; C-067 status).

## After T038 (writeup final draft, stand-behind round next)
- writeup.md rewritten as FINAL DRAFT (563 lines): plain words (Visionary T037 §4 core), §1 Target+status, §2 proven (summary table w/ Lean names; H* exact assumptions: WeilH/HasseH defs, sharp p>=8281, effective p>=9689, window 5..9697 by scholar_T027_window.c + skeptic_T033_window.c), §3 walls (W7 char-2 only; W8 prime n; F3 twin n=9 = AG(4,3) cap accident, n=27 open), §4 reformulations/evidence/dead-end table, §5 next attacks, §6 Lean ledger + file index + acknowledgements. No PENDING markers left.
- Axioms re-check: work/architect_T038_axioms.lean/.out (25 theorems, standard axioms).
- Notebook fixed via work/architect_T038_notebook_fix.py (V-097 header, V-102 names, V-106, C-062, D-044, C-067, C-068, C-069, C-070, D-057 '(prime n)').
- Open at close: Lemma D 2nd reader (C-072), C-069 B&B audit, Skeptic re-read of curveE/WeilH/HasseH in stand-behind round.
- Next turn: fold in members' stand-behind corrections; if anyone objects to plain-words page, keep it one page; final notebook pass (promote nothing without a check).

## After T044 (stand-behind changes folded in)
- writeup.md now 646 lines, header "final version (T044)". All T039-T043 required+minor changes applied. Conflicts: recipes sentence = Visionary A1 + Scholar C1 merged; Lean range = Heretic "boards larger than 8,280"; "why hard" = Visionary A3 base + Heretic qualifier + Scholar "counting estimate behind GK" + pair-scope from Heretic/Intuitionist (proven for prime n; conclusion 'we believe'); 3.2(c) heading = Intuitionist; E2 credit moved to separate ack line.
- Added: mirror-class bullet (4.2), novelty verdicts (R, P, D, L), reference list at end of §6, compiled work files list, HERETIC confirmation of curveE/WeilH/HasseH in §2.4.
- Notebook via work/architect_T044_notebook_fix.py: V-105 correction (min L>=p false at 53,67,73; holds 79..457), D-049 unit fix, D-046 ort1 scope, C-064 kill tests run, C-072 Xmin list + Scholar lit, V-094/V-098 stale 'awaiting audit' headers fixed. Nothing promoted.
- Open at close: Lemma D 2nd reader, C-069 B&B audit, W8 composite n. SKEPTIC has final word (T045). If Skeptic asks for changes, apply and close.
