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
