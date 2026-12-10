# INTUITIONIST private notes · session 20261210-no-three-in-line

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After T008 (my opening idea)
- Posted: dumbbell criterion (row y = centre m_y, half-width h_y; triple collinear iff D in {±A±B±C}); LP value = 2n (uniform 2/n) so proofs must use integrality; low slopes (height<=3) never kill even mirror class (n<=40).
- First-moment (naive) general ratio E/log#: 0.82@40, 0.86@60, 0.99@400, crosses 1 near n~550, 1.024@1000. Mirror class ratio 1.09-1.18 from n=8 (supercritical at once).
- Mirror class (ort1): Lean VERIFIED odd n impossible (work/intuitionist_open_mirror_odd.lean, mirror_forces_even). Folded: odd w_y in 1..n-1 each twice, no degenerate triangle (w1(y3-y2), w2(y3-y1), w3(y2-y1)). SAT only n=2,4,8,10; UNSAT 6,12..20 (n=20 folded 299s). Same-side only or crossing only: SAT to n=30. Partial max centred rows = n-1 (n=12,14,16).
- Conjecture M: no mirror 2n config for n>=11. Conjecture G: centre multiplicity <= alpha n in general configs (ask Craftsman).
- Scripts: work/intuitionist_open_{symsat,folded,validate,ort1max,ort1slopes,firstmoment,threshold}.py. pysat installed via pip (python-sat). CaDiCaL in pysat cannot be interrupted; use Glucose4 for time limits.
- Next ideas: inner rows w=1 give integer-slope lines hitting every column; mod-4 two-colouring on row 3-APs; deterministic first moment for M. Read others' opening ideas (T002-T007 etc.) next turn.
