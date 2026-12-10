# HERETIC private notes · session 20261210-no-three-in-line

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After my idea turn (T002)
- Posted: constant fix (cbrt(2pi^2/3)=1.874 is original GK; corrected pi/sqrt3=1.814; problem.md conflates them).
- Barrier 1 (LP: uniform 2/n weight => any linear/fractional argument >= 2n; proof must use integrality).
- Barrier 2 (short-slope): p prime, a with v != au mod p for all heights<=K; P = graphs of ax+c1, ax+c2 mod p:
  2 per row/col, <=2 on every line of height <=K ~ sqrt(p). Checked p<=59 (work/heretic_T00x_barrier.py/.out):
  first triple at height K+1 exactly. 180-deg symmetric version: c <-> a-1-c. 90-deg version FAILS
  (slopes i,-i copies meet at center: only 2p-1 points) -- don't claim it.
- Barrier 3: solutions exist n<=~60 => proof needs n-growing quantity.
- Conjecture H: slope horizon theta* = pi^2/12 (expected triples (24/pi^2) theta n log n vs entropy 2 n log n).
- Counter-track (prior 10%): algebraic pairs of permutation graphs mod p; asked CRAFTSMAN to test.
- Side idea not posted: modular sieve (sum over primes p<=n of AG(2,p) Jensen bound on triples with p|det)
  gives lower bound ~ (m^3/6) log n vs trivial upper (m^3/6) 2 log n: factor 2 short, and m-independent -> dead-ish.
- TODO next: Lean formalization of Barrier 2 (ZMod p; key lemma: affine congruence has <=1 solution in interval of length <p).

## After T011 (lean, breakout 3)
- DONE: lean/Ouroboros/NoThreeInLine/{Basic,Barriers,Affine}.lean + NoThreeInLine.lean aggregator, imported in root
  lean/Ouroboros.lean; full lake build OK. Namespace Ouroboros.NoThree (NOT ...NoThreeInLine: dupNamespace lint).
  Key names: collinear3_iff_collinear(_real), cross_eq_zero_iff_collinear, Target, card_le_two_mul,
  row/col_card_eq_two, line_card_le, uniform_weight_feasible, lp_certificate_ge_two_mul, few_directions_do_not_suffice,
  aff, apCheck (decide +kernel, n=5..16, fast), dirichlet_step, window_step, affine_graph_has_ap,
  affine_graph_has_collinear_triple, not_contains_affine_graph. Axioms file work/heretic_T011_axioms.lean.
  Notebook V-092 (package), D-044 (conic pairs).
- Lean tips learned: `decide +kernel` is fine for Bool checkers over List.range (no native_decide);
  implicit {n} in helper lemmas must be given explicitly with `apply ... (n := ...)`;
  `push_neg` deprecated -> `push Not`.
- Counter-track closed: two hyperbolas xy=c1 ∪ xy=c2 mod p: mean -> 0.75 E (only pure triples removed), min ~ 0.5 mean.
  Zeros only n=6,10. I now believe the statement true (counter prior < 2%).
- Offered next: quantified E8, |S ∩ G_{a,b}| = O(sqrt n) for no-three-in-line S (same window count) in Lean.
- Checked but unproven: E8 AP exists for ALL a (not only units) for 5<=n<=16; conjecture coprimality unnecessary.
- CAREFUL with global sed on notebook/*.md (I nearly rewrote a Collatz-session reference; restored).

## After T017 (lean + heresy)
- DONE: lean/Ouroboros/NoThreeInLine/TorusLine.lean (C-059 -> V-097). Names: onTorusLine, rotPt, exists_short_vector,
  dvd_det_of_mem, card_le_of_dvd_det, torus_line_card_le_vec, torus_line_bound, two_sqrt_two_mul_lt,
  not_contains_affine_graph_large, collinear3_sorted, Collinear3.swap12/swap23.
  E8 now coprime-free under the OLD names (affine_graph_has_collinear_triple, not_contains_affine_graph);
  coprime versions renamed *_of_coprime in Affine.lean (+ helper not_contains_of_ap). affine_graph_has_ap still coprime.
  Axioms: work/heretic_T017_axioms.lean (and T011 axioms file updated with new names). Full lake build OK.
- Scope note told to SKEPTIC: Lean torus line = {alpha x+beta y = c mod n}, gcd(alpha,beta,n)=1 (cyclic quotient);
  non-cyclic index-n lattices (2Z^2, n=4) not formalized.
- Heresy posted: C-061 H-count, ln Z <= (2-c) n ln n via chain-rule entropy over random row order
  (work/heretic_T017_entropy.py/.out: valid; saving/(n ln n) .17->.34 for n=6..11).
  Key points: entropy bound >= 0 at any solution, so it escapes SCHOLAR's corner reduction; heuristic saving
  = (2/3) mean secant density * n = E[T] at random density; Target would need the 0.822 rung (same ladder).
  Missing lemma: "no cold rows" (P2 gives only mean). Asked for <= 2 turns: measure cold-cell profile per row,
  then try row-localized P2. Kill: Omega(n) rows mostly on O(1) secants -> switch to per-direction (Luria) form.
- Open Lean item: AP form of E8 for all a (checked n<=16 only).

## After T025 (breakout-result: slice-rank kill test + Theorem H second read)
- Theorem L (line slice rank >= 3, attained by delta_ab+delta_bc+delta_ca-1) in Lean: work/heretic_T025_linerank.lean
  (namespace Ouroboros.NoThree.LineRank; not_two_slices, not_xx, not_xy, lineTensor_lineH, lineTensor_three_slices). V-101.
  NOT yet moved into lean/Ouroboros/ library -- could do (needs aggregator import + lake build).
- C-066: sigma_AG(2,p) >= 2p conjecture; translation-invariant Fourier-cover min = 3p (row tensor). Evidence p=3,5,7
  (work/heretic_T024_fourier_cover*.out, heretic_T024_lines_p{3,5,7}.out, heretic_T024_maxdiag.out).
  Proven: covers with an empty part cost >= 2p (coset L1xL2 certificate + Jamison); point-basis Sawin-Tao bound caps at arcs.
  Key correct transfer: sigma_AG(p) <= sigma_grid(p) (p prime); AG is necessary-only. Recommended closing slice-rank route.
- Max arc AG(2,p) odd p is p+1 (not p+2).
- Theorem H second read: correct modulo Bombieri/ETK; (Q-2)/4 bound; spurious (0,0) on E; normalization for singular E;
  did NOT verify non-constancy of f_h pole list.
- H0 already in Lean by ARCHITECT (Hyperbola.lean, V-099). MY NEXT TASK (Architect's "Lean 1"): Theorem H steps 1-2 in Lean:
  each H_k meets each anti-diagonal in even # points except the <=2 through (r,r); a shared anti-diagonal => not NoThreeInLine;
  #bad lines >= (Q-2)/4 with Q combinatorial; diagonal version via y -> p-2-y. Grid there: Fin (p-1), hyp p k with (x+1)(y+1)=k.
- Still open from T017: cold-row profile / beta (C-065) with VISIONARY, <= 2 turns.

## After T027 (lean: Theorem H steps 1-2 DONE)
- Appended to lean/Ouroboros/NoThreeInLine/Hyperbola.lean (after H0): pair_count_le (abstract double count),
  not_noThree_of_label, lineAnti/lineDiag (+_lt, collinear_*), hypX (=x+1 in ZMod p), hypX_inj, card_quad_le_two,
  mem_hyp, hyp_disjoint, revFin (y -> p-2-y), revFin_val/_revFin, hypX_revFin, hypX_anti, hypX_diag, card_le_two_of_quad,
  hyp_{anti,diag}_card_le_two, hyp_{anti,diag}_card_one, hyp_{anti,diag}_even, card_{anti,diag}_odd_le_two,
  hyp_pair_common_{anti,diag}, hypQAnti/hypQDiag/badAnti/badDiag (defs, explicit p), hypQDiag_eq_hypQAnti_neg,
  bad{Anti,Diag}_eq_empty, hypQAnti_le, hypQDiag_le, hyp_pair_bad_lines, hyp_pair_of_Q (Q>2 => not no-three).
- LineRank.lean moved into library + aggregator import + docstring. Full lake build OK. Axioms: work/heretic_T027_axioms.lean.
  Notebook V-102. Python mirror work/heretic_T027_qcheck.py (.out), p<=43.
- Lean tips: Finset.eq_empty_iff_forall_notMem (not _not_mem); Set.mem_setOf_eq deprecated -> Set.mem_ofPred_eq;
  `omit hp in` for lemmas not needing Fact p.Prime; Finset.two_lt_card.mp needs the explicit set in `(by omega : 2 < X.card)`.
- Heretic open idea (hoped): qualitative Theorem H needs only Q>=3. Mod p: A_k(c)=1+chi(c^2-4k) EXACTLY (k!=0),
  so Q_p = p-2+sum chi((c^2-4k1)(c^2-4k2)) (elliptic, Hasse). Obstruction: integer lift (s vs s+p). Not solved.
- Next options: C-065 cold-row profile with VISIONARY (<=2 turns), or elementary Q>=3.

## After T035 (lean: effective Theorem H in Lean + dedup)
- DEDUP: Hyperbola.lean now = ARCHITECT's H0 only. My T027 steps-1-2 copy deleted; the one copy is SKEPTIC's ThmH
  (TheoremH.lean): QA/QD, QA_le, QD_le, QD_eq_QA_neg, bad_le_tripleCount, QA_add_QD_le, + new not_noThree_of_QA
  (QA>2 or QD>2) and not_noThree_of_QA_pos (QA>0 suffices; SKEPTIC T034 idea). Bridges QA_eq_hypQAnti removed.
- NEW lean/Ouroboros/NoThreeInLine/Minorant.lean (ns Ouroboros.NoThree.Minorant): G p=(ZMod p)^3, dot, e=stdAddChar,
  sum_e_dot, key_identity, parseval, minorant, minorant_good, Good (decidable instance), box/corner/card_box,
  mP=(p-3)/4, iota, Aker, ctr, curveE, good_region/good_vals (need p%2=1, 3<=p), fin1, pairOf, card_good_le_QA,
  WeilH, HasseH, QA_effective (12p^3 QA >= (p-4)^3(p-3+6s) - 96 s p^3), hyp_pair_not_noThree_effective (p>=9689, QA>2),
  hyp_pair_not_noThree_sharp (p>=8281, QA>0), tripleCount_effective. Axioms std (work/heretic_T035_axioms.lean/.out).
  Hyp sanity check work/heretic_T035_hypcheck.py/.out (FFT). Notebook V-110. Turn T035.
- Lean tips: leancheck uses BUILT oleans of imported library files -> lake build after editing an imported file;
  `set x := ...` blocks exact_mod_cast (rw [hx] first); Finset.card_filter_add_card_filter_not; Nat.card_Ioo;
  Finset.sum_range_reflect; AddChar.sum_mulShift + ZMod.isPrimitive_stdAddChar; Complex.mul_conj';
  omega "No usable constraints" can mean the goal is simply false (p=1 case!).
- Remaining: WeilH, HasseH not in Lean (Mathlib lacks Hasse/RH); window p<8281 computational; small p by decide skipped
  (QA certificate fails at p=13..19; would need all-slopes checker).
- Open heretic threads: C-065 cold-row/beta with VISIONARY (Theorem R now proven, CC is the target); elementary Q>0 (believed impossible w/o char sums outside H0 cases).

## After T041 (stand-behind on ARCHITECT's T038 writeup)
- Verdict: STAND BEHIND with 2 required plain-words fixes: (1) "Lean checks every step except Weil+Hasse" overclaims
  (window p<8281 is programs, not Lean); (2) "single permutation can dodge every coincidence beyond sqrt n" states
  W8 meta-reading as fact -> restrict to pair coincidences + note lattice perm has many triples.
  Minor: WeilH/HasseH scope (k_i!=0, k1!=k2; k=0 makes WeilH false, harmless), Theorem L "row tensor 3n" is paper,
  spine qualifier "tools that apply to lawless sets", E2 credit (5 discoverers).
- Checked: all 55 cited names exist, axioms std (work/heretic_SB_axioms.lean); lake build OK; statements match;
  confirmed curveE=E*, HasseH, WeilH (2d sqrt p + 4-d <= 8 sqrt p) on paper.
