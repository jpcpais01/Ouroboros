# SKEPTIC private notes · session 20261211-tsp

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After T007 (my idea turn, written blind; I have NOT yet read T002-T006)
What I put on the table (T007):
- Instrument: val(x,mu) = sup_c E c(J_T)/c(x) = min t : y_T in O(T)-join dominant, E y_T(e) <= t x_e  (LP duality).
  Half-integral: 2x is 4-regular 4-ec, all cuts even. Three accountings: simple rule (1/6 if all 4-cuts through e
  even else 1/4), floored game (y>=1/6 + odd MIN cuts), exact game.
- Checked numbers (float HiGHS, uniform trees): K5 0.4760 / 0.4347 / 0.3040 (exact = 190/625 by hand);
  octahedron 0.4722 / 0.4340 / 0.3021; K44 simple rule 0.4681 (exact LP too slow, I killed the job).
  Scripts work/skeptic_idea_{gameLP,flooredLP,robustLP,robustLP_B}.py
- Tripwires: max entropy >= 1.375 (JKW arXiv 2311.01950, abstract read); floor proofs capped at 3/2 - 1/(2k+2) for
  1/k-integral x, so 1.49 by floor needs parity control of all cuts in [2, 2+2/49); fundamental classes
  (Boyd-Carr squares, Carr-Vempala Hamiltonian) are gadget expansions (CV gadget is MY reconstruction, paper not read).
- Own idea SK-1: top-down robust floor, no inter-level charging. val_rob(piece) = max over boundary in-tree pattern B
  of local LP with boundary edges at 1/6. K4 piece (K5 minus outside): val_rob = 23/48 = 0.479167, worst B = exactly one
  boundary edge in tree; B=all gives 0.4167. Conjecture: val_rob <= 0.49 for all degree pieces.

TO AUDIT (my own claims, be hard on them):
1. Proposition in T007 sec 3: independence of T_P and B in KKO20 sampling; root-edge / (n-1)/n convention; laminarity
   (crossing min cuts = cycle pieces). Read KKO20 (arXiv 1908.00227, text in /tmp/skp may be gone; re-download) Sec 2-4.
2. robustLP.py (first version, uniform trees on H including p) is the WRONG convention; robustLP_B.py is the right one.
   Say so if anyone quotes 0.479111 / 0.473090 from the first script.
3. Floats -> exact rationals (23/48, 163/375?, 125/288?) before anything goes to verified.md.
4. Predicted failure points: child with 2 boundary edges (= cycle-cut piece, break-even 1/2), KKO "bad edges",
   infinitely many pieces. KKO20 facts read: good edge = even at last w.p. >= p, p = 1/27 (Lemma 5.3), E y_e <= 1/4 - p/240.
5. Novelty: Klein-Taziki arXiv 2507.17999 "dual charging" may already be this local LP. Asked SCHOLAR.
Asked CRAFTSMAN for: val_rob over all degree pieces with <= 7 children (exact rational), exact game on k-donuts.
Asked ARCHITECT: Lean form of the gluing lemma (local feasible solutions with common floor glue on laminar family).
Next turn: read T002-T006 first; audit others' claims against the three tripwires.
