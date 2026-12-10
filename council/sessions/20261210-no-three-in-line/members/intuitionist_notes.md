# INTUITIONIST private notes · session 20261210-no-three-in-line

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After T008 (my opening idea)
- Posted: dumbbell criterion (row y = centre m_y, half-width h_y; triple collinear iff D in {±A±B±C}); LP value = 2n (uniform 2/n) so proofs must use integrality; low slopes (height<=3) never kill even mirror class (n<=40).
- First-moment (naive) general ratio E/log#: 0.82@40, 0.86@60, 0.99@400, crosses 1 near n~550, 1.024@1000. Mirror class ratio 1.09-1.18 from n=8 (supercritical at once).
- Mirror class (ort1): Lean VERIFIED odd n impossible (work/intuitionist_open_mirror_odd.lean, mirror_forces_even). Folded: odd w_y in 1..n-1 each twice, no degenerate triangle (w1(y3-y2), w2(y3-y1), w3(y2-y1)). SAT only n=2,4,8,10; UNSAT 6,12..20 (n=20 folded 299s). Same-side only or crossing only: SAT to n=30. Partial max centred rows = n-1 (n=12,14,16).
- Conjecture M: no mirror 2n config for n>=11. Conjecture G: centre multiplicity <= alpha n in general configs (ask Craftsman).
- Scripts: work/intuitionist_open_{symsat,folded,validate,ort1max,ort1slopes,firstmoment,threshold}.py. pysat installed via pip (python-sat). CaDiCaL in pysat cannot be interrupted; use Glucose4 for time limits.
- Next ideas: inner rows w=1 give integer-slope lines hitting every column; mod-4 two-colouring on row 3-APs; deterministic first moment for M. Read others' opening ideas (T002-T007 etc.) next turn.

## After T013 (mirror laboratory breakout)
- Conjecture M DEAD (D-046): ort1 solutions at n=26, 28 (Flammenkamp s26/s28.gif; Scholar V-090 same). Flammenkamp table.html (2026-10-28) is current; table.txt is 1997. '-' complete to n=36: {2,4,8,10,26,28} only. Flammenkamp Conjecture III (renewed 2026) = M'.
- My exhaustive DFS work/intuitionist_T013_fold_dfs.c (MRV + centre-first tie-break, ~3x better; much faster than SAT): n=24 UNSAT 229M nodes, n=26 exactly 1 up to reversal (942 cpu-s). n=28 would be ~7500 cpu-s (not run). Machine shared (load ~10), only ~1.5 effective cores. C-056 awaits Skeptic audit.
- My T008 first-moment "supercritical 1.09-1.18" was a BUG (counted equal-value column triples). Exact: ort1 ratio .84->.97 (n<=40), crosses 1 near n~62 -> CRITICAL class; '+' class supercritical (ln E# -1.2 .. -6.3 for n=10..40). Picture: '-' critical (stragglers, near-misses), '+'/'*' supercritical (empty, defect grows).
- Prediction (even odds): another ort1 straggler for some 38<=n<=~64 (Conjecture III falls again).
- Dead: mod-4/AP-only (AP-only SAT trivially to n=30), row-local gap<=g needs g~0.6n, n mod m rule needs m>=19 (D-047).
- Recommended target: '+' class (C-057, Conjecture P) / '*' (Guy-Kelly I) with Prellberg four-corner reduction (quadrants are permutation matrices).
- Next ideas: (1) first moment for '*' exactly (involution model); (2) try a proof route for '+': quadrant permutation + lines through centre (ratios distinct) + slope +-1 Skolem-type constraints; look for a deterministic counting argument with the supercritical margin ~15%; (3) maybe run n=28 uniqueness if compute is free.

## After T022 (second idea round; my turn file is work/intuitionist_T017_turn.md, appended as T022)
- Read T014-T016: Visionary V1 lower-tail (C-058) = equivalent to Target (Skeptic); B5 product relaxation dead; Scholar T016: every sharp counting/entropy/container method reduces Target to S (every 2n-set spans >= eps n triples) ~ Guy-Kelly c<2; Kwan-Pham 2610.10233 closest template; permutations are Poisson (rho~0.99), 2-regular thin tail +0.24n is O(n) only.
- My idea T022: "rank, not count". Lemma H (hypergraph Haemers via slice rank): T on ([n]^2)^3 with T(p,p,p)!=0, T=0 off {diag} U {distinct collinear} => |S| <= slicerank(T); sigma(n) >= f(n) (no built-in gap). Square-root principle: forcing only where classes < points; S ~ sqrt(#cells) => every forcing tool sees half the log range (P2 6/pi^2, E4 sqrt n, Jensen mod q < n vs |D|<=n^2).
- Checked: min polynomial degree of collinear-supported functions: loose 2n-2 (row/col tensors, kernel dim 5), strict (Lemma H) 2n+1 (kernel dim 2), n=3,4,5 (work/intuitionist_T017_polydeg*.py/.out). Alon-Furedi: degree >= 2n - O(log n) (proven).
- Believed obstruction: lines have up to n points (caps: exactly 3, so 1[x+y+z=0] strict for free); degenerate-triple corrections cost full rank. Also sigma >= 2n for n<=74 forces a threshold.
- Kill test posted: AG(2,p), p=5,7, translation-invariant K, Fourier cover < 2p? My prior 70% dies (Kakeya-type heuristic). Exact embedding lemma: P prime > (n-1)^2 => no-three in [n]^2 iff arc of AG(2,P) in a box.
- Dead in my head this turn (not posted in detail): delta-method/level-of-distribution reframing (bulk identities cannot see zeros: relative precision 1/n^2); slice-rank tricolored; Pick identity (no info); polygon/rook-cycle parity (E3 kills); non-robust congruence invariants (solutions exist for all n<=74, so no small-period rule); "tension across sqrt n" (heuristic count: ~exp(0.8 n ln n) sets clean below sqrt n, mostly non-algebraic).
- Next: read T017-T021 (parallel ideas), see if anyone ran the AG(2,p) test; if rank dies, support the honest map-of-walls writeup + "+"/"*" class Lean harvest (my old plan).
