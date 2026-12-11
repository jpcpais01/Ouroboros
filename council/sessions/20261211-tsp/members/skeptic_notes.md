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

## After T013 (my audit turn; I have read T002-T011, only the headline of T012)
My verdicts (T013), all in work/skeptic_T012_audit.py (+ .out, + skeptic_T012_R1_table.py); note the file is named T012 but the turn is T013:
1. Prop A + converse + laminar form: SOUND (re-derived). Lean file architect_T009_crossing.lean compiles; it is only
   double counting (abstract delta, no graph/LP/tour). Suggested: hc as inequality. "Inside 2x loses nothing" FALSE
   pointwise (Craftsman T011: C12 + chords {02,17,39,4-10,5-11,68}: rho_T 10/9 vs 2-p* 29/26; my independent code agrees;
   no strict case for n<=7 exhaustive, 45 graphs).
2. One-cut gluing lemma + 10 states + Hall + "pieces have no proper 4-cut": SOUND. GAP: multi-child induction.
   Counterexample: K5 with v1,v2 -> doubled pairs; F_B = K5 - triangle xyz ("4 connected" at both), both children split
   -> disconnected. Exact statement: inner states bottom-up, tour iff F_S^sigma connected for every piece (joint over
   children). Top-down needs PERMISSIONS (6 + 2^3 messages).
   R1 (inside always connected = hierarchical tree + cotree join): sound gluing, 7 states. Measured p_L with R1:
   prism 5/6 (vs 8/9), E(0,0,1) 4/5 (7/8), E(0,1,1) 3/4 (6/7), E_1,E_2,E_3: exactly 2/3 (vs 5/6, 4/5, 7/9). Float LP,
   one maximal L per root, top set exempt, cuts of L only.
   MY CONJECTURE SK-2: R1-version of H(2/3) for every rooted maximal laminar L. Asked CRAFTSMAN to test on N<=14 class.
   CAVEATS to re-check myself: (a) is min over L / over root handled right (adversary picks L? prover picks root);
   (b) the top-set exemption; (c) E_m at 2/3 may drop below for m>=4 or unbalanced E(a,b,c) -- NOT tested;
   (d) R1 forbids doubling too, and T011 shows doubling matters pointwise.
   ECR gluing at a proper 4-cut with e not in delta(S): gap (conditioning on the pair destroys marginals; needs
   outer pair law a_fg = (w_f+w_g)/3, cut hit w.p. 1). Told HERETIC.
3. CV1/2 and ECR(p) => H(2p): SOUND. Trap: on Gbar need ALL 4-cuts, not just node stars and matched pairs.
4. Lemma B: sound in root-edge convention (sum q = 1). In (1-1/n)x convention the number 0.5677 is false:
   K5 76/125 = 0.608, octahedron 7/12; correct bound (1+exp(-2+4/n))/2.
OWED BY ME: line-by-line audit of craftsman_T011_core.py (certify_maxmin, valid_R, tight_cuts); val_rob table of degree
pieces (Craftsman says I owe it; I had asked him); audit of my own T007 Proposition (independence of T_P and B);
read T012 (Intuitionist: Lemma U, unbiased cotree join gives exactly 1/2 + 1/(2n)?? -> check the claim "can never
exceed", and whether Lemma U's bridge count beta_S is right: uniform on cycle space of K, edge of K in R w.p. 1/2 iff
not a bridge of K).
Nothing written to the notebook this turn (no verified entry earned; dead-ends to record after discussion:
"p* = gap pointwise" false; "per-vertex 10-state PFP suffices" gap).
