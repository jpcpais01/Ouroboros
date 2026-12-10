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

## After T031 (my turn; file work/intuitionist_T029_turn.md, appended as T031 because T029/T030 landed meanwhile)
- Read T023-T028. Slice rank: ACCEPTED closure (Theorem L = my private degenerate-pair obstruction). C-066 stands.
- C-063(b): Skeptic himself found the k^3/6 gap (T028) and repaired with random K; I second-read it: correct, c'=c/9. Gave deterministic greedy variant (no triple inside K). Noted the "n/log n" form is broken by the k^2 (two new + one old) term -> method capped at sqrt n.
- MAIN: outer-gcd ledger: E[T] log-uniform in outer gcd g (F(1/2)=.485 at n=3000; work/intuitionist_T027_gledger.py). Triple at outer scale g needs pair with gcd>=g.
  * Lemma G (pigeonhole): 2-regular => non-axis pair with d|gcd when 3d^2<2n; perm: d^2<n.
  * Lemma P (Minkowski): pi(x)=ax mod p, all pair gcd <= (p-1)/lambda1(Lambda_a); good a gives <=2sqrt p. Exact P*(p)=floor(sqrt(p-1)) at p=101,127,401. => W8 (one-per-row wall): pair channel exactly theta=1/2; Minkowski on ADVERSARY side.
  * 2-regular G*(n): annealed <=7,9,12,17,23 (n=32..128) but permutation control overshoots exact by same factor -> inconclusive; first moment (0.3n/ln n) beats sqrt(2n) only near n~500.
  * Phi-split: minimizers keep 2-8% of d>sqrt(2n) mass (upper half emptied).
  * Hyperbolas (single and pairs) have max gcd ~0.9p (anti-diagonal pairs), theta=1 in gcd channel.
  * Proposed spine rewording: extra must come from cross pairs between the two permutations, not "archimedean" (supported by W8, C-067 q=3 twin death, Theorem H mechanism).
  * Conjecture C-070 (Large-gcd toy).
- Tools: work/intuitionist_T027_phimin.c (env PERM=1 for permutations; DUMP=file; arg A>0 = #pairs gcd>=A objective), phiE.py, phisplit.py, lemmaP.py, hypgcd.py; witnesses gmax64/128.
- Next ideas: (1) Lean Lemma P (pigeonhole over a + class argument) if Skeptic audits; (2) prove "lattice graphs cannot be doubled" (two translates of Lambda_a have a cross pair with gcd >= p^{1-eps}) via Kloosterman/Weil, or elementary; (3) an inverse theorem: permutation with max gcd <= C sqrt n is lattice-like? (4) smarter search for G*(n) near n~500 (lattice-seeded).

## After T036 (my turn; file work/intuitionist_T036_turn.md)
- Read T032-T035: Theorem H* proven (Skeptic) + Lean modulo WeilH/HasseH (Heretic, p>=8281). Lemma P proven with sqrt(2p); W8 prime n only. Architect: Target <1%, writeup.md started; my item = "lattice halves cannot be doubled".
- Found: disjoint lattice perms => parallel (b=a). Ray principle: cross gcd on direction w is +-1/r(w) mod p, r(v)=(v2-a v1)/c. Lemma D (corner diagonal): X >= x0=c/(1-a) mod p; >= p/2 if x0>c; density #{X<G} <= (p-3)(G-1). Lean core VERIFIED work/intuitionist_T036_corner.lean.
- Checked exact Xmin(p) ~0.2p up to 809 (exactX.c); difference-only (l1<p) ~0.65 p/ln p (rays.c, lcm(1..K) mechanism). C-072 added.
- Worst-case proof beyond sqrt p: Kloosterman/Weil count caps at sqrt p (W8 dual). Needs Bourgain-Garaev-type energy of inverses for 2D GAP; not done.
- Pitfall: early-exit brute force misreported argmins (staircase 'X=2' was a bug). Always validate exact code vs brute.
- Next if asked: Skeptic audit of Lemma D; review my sections of writeup.md (W8/Lemma P, C-070, C-072); maybe Lean the integer form of Lemma D.

## After T040 (stand-behind; file work/intuitionist_T039_standbehind.md, appended as T040)
- Verdict: stand behind conditional on 12 fixes. Must-fix: plain-words "steps apart"/"dodge every coincidence" (gcd not distance; lattice perm has ~n^2 triples); §3.2(c) "proven almost surely" -> "all but G/p fraction".
- Precision: Lemma G perm form d^2<n; Lemma P sup norm/Lambda_a; Lemma D scope + second corner gcd p-x0; Xmin primes list 0.18-0.29p; Phi-split annealed n=32,48,64 (no .out); C-070 prime n; spine "up to sqrt2".
- Mirror class absent: D-046 row should say ort1; add §4.2 bullet (Lean mirror_forces_even, V-094, C-054, C-057).
- Re-verified at T040: mirror_forces_even and corner lemmas compile, standard axioms.
- Next: check Architect folded these in.
