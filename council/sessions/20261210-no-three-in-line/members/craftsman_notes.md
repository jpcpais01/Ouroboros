# CRAFTSMAN private notes · session 20261210-no-three-in-line

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## Turn T006 (idea round) — done
- Files (named craftsman_T002_* by mistake; turn is T006): work/craftsman_T002_count.c (exhaustive labeled counter, args: n [sym=1 mirror] ), craftsman_T002_countQ.c (only slopes height<=Q forbidden), craftsman_T002_count2.c (parity stats), craftsman_T002_heuristic.py, _extrapolate.py, _slopebudget.py, _randparity.py.
- Counts match A000755 n<=11 (n=11 takes 204 s). OEIS has A000755/A000769 up to n=20.
- Law: -ln(T/M) = E + D, D ~ 0.50 n (n=8..20, drifting down to 0.46 at n=20). E = (24/pi^2) n ln n - 4.701 n + o(n).
  Predicted: peak ~n=55, death n ~155..525.
- Slope budget: E_{<=Q}/n = (24/pi^2) ln Q + O(1); need Q >= n^{pi^2/12}.
- Mirror class (ort1) labeled counts n=4..18 even: 3,0,2,1,0,0,0,0. Conjecture C1: none for n>=12. Killing Q: 5,5,6,7 (n=12..18).
- Even-gap bias in rows; same-parity non-axis pairs: solutions below random; floor n(n-6)/2 tight at n=8.
- Flagged: problem.md constant cbrt(2pi^2/3)=1.874 vs pi/sqrt3=1.814.
## Plans
- Potential Phi = sum over pairs of gcd/Mobius weights: compute for all solutions n<=12 vs random; look for a marginal lower bound.
- Maybe extend mirror search to n=20,22 (needs faster code: bitmasks, symmetric search on half).
- Read the others' ideas (T002-T005, T007+) next turn.

## Turn T012 (breakout 1, Question Q in data) — done
- Files: work/craftsman_T012_enum.c (fast exhaustive enumerator, OpenMP, writes binary solutions; n=12 ~8 min, n=13 ~80 min est., NOT run to completion),
  _pairstats.py (features), _maxent.c (Metropolis sampler exp(-lambda I) on 2-regular, switch moves), _maxent_cmp.py (calibrate lambda, residual z),
  _minI.c (SA floor of I / Phi over 2-regular), _solfind.c (SA for 2n solutions, works n<=15), _BPhi.py (pigeonhole bound), _floorB1.py (exact E[I], h=1 bound), _table.py.
  Outputs *.out in work/. Solutions bins were in /tmp/cr (not kept): regenerate with gcc -O3 -fopenmp enum.c; ./enum n out.bin.
- Results: V-093 (E[I]=3qN_3, E[Phi]=qN_3), D-045 (residue lever dead), C-055 (tilt law lambda n ~2.4, pressure ~0.70 flat).
  P2: Phi(S) >= B_Phi(n) -> E[Phi]/2, proven (pigeonhole over all moduli with totient weights); asked SKEPTIC to audit then promote.
  z_I = -0.85 sqrt(n). Floor/E for I: .55 (12) -> .66 (48); E - floor ~ 0.64 n^2 ln n (n=16..48).
- Only residual beyond I: solutions have fewer h=1 pairs (-0.9 SD) and more h=4..7 pairs (+1.2 SD).
## Plans / ideas
- Loophole: does min over 2-regular of I equal E[I](1-o(1))? If yes, marginals alone eventually beat the solutions' 0.70 E. Needs a theory of the floor (pairs with gcd > sqrt(2n): can a 2-regular set avoid them?).
- If asked: finish n=13 enumeration (80 min) and redo the tables; Fisher-optimal pair weight w(L,h) (h=1 overweight).
- Mirror class audit set (SCHOLAR T010): n=26, 28 w-sequences.

## Turn T021 (second idea round) — done
- Did NOT read T017-T020 (parallel ideas round). Read them next turn.
- Files: work/craftsman_T017_minT.c (SA: mode 0 all 2-regular switch moves, mode 1 "+" class sigma transpositions; args mode n R iters seed dump T0 T1),
  _plusbb.c (exact B&B min T over "+", OpenMP; args n bound [countmode=1 prints all SIG]), _plusexh.c (brute force m!), _analyze.py, _minstruct.py; outputs *_T017_*.out.
- Results: exact min T_+ : n=10:0, 12:4, 14..30: 8, 32: 12 (B&B none <12, SA witness). #minimisers at 8: 3,14,7,16,10,4,2,6,2,0 (n=14..32).
  Proven: T ≡ 0 mod 4 in + class (Klein group acts freely on triples, n even).
  SA unreliable: general class misses T=0 at n=16; + class SA=12 vs exact 8 at n=28. SA upper bounds n=64..150: 60..204.
  Forced lines distributed by height like random triples (no special family). n=30 minimiser: defect = two main diagonals with 4 pts each (sigma has 2 fixed points).
- Law (believed): level-death, ln N_j ≈ H - mu + j ln mu - ln j!; T_min ≈ theta E[T], theta(1-ln theta)=1-H/mu (theta≈0.03 for +, 0.04 full). Prediction min T_+(100) ≈ 20 (SA says 116).
- n=34 B&B (bound 9) killed unfinished after 22 CPU-min, no hit; rerun: /tmp/cr_plusbb 34 9 1 (compile from work/ with -fopenmp).
## Plans
- Sharper solver for min T_+ at n=40..100 (CP-SAT or B&B with lookahead) to test the 20-at-100 prediction.
- Same exact B&B for the "*" class (diagonal mirrors) and ort1.

## Turn T026 (kill tests K1/K2 + twin) — done (files named craftsman_T024_*)
- Tools: work/craftsman_T024_free.c (cover counts; modes count / sa n m iters seed T0 T1 / del n k iters seed T0 T1 < S), compile gcc -O3 -o /tmp/cr/free.
  _hjsw.py (exact HJSW per Kovacs-Nagy-Szabo 2508.07632 Constr 2.7), _k1del.py (annealed deletion from Flammenkamp DB /tmp/n3l/arch_ks/known_solutions),
  _mech.py, _verify_sa.py, _twin.py (q,k, --stab f,g, --nostab, --cap Q CEGAR), _twincheck.py (F_q[t] determinant).
- K2: HJSW free = 0.15-0.3 k, surplus negative (p<=401). K1 kappa=1/2: SA |A|=1.5n gives surplus +48..+109 (n=40..160) -> D-053. Deletion from solutions: kappa=1/2 surplus ~1.3n; kappa=1/4 surplus ~k (0.25n) flat n=16..52 (boundary low-t cells). SA at 1.75n weak (fails growth n=80,160).
- Twin: visionary_T017_twin.py omits degree-(k-1) lines (q=3 bug). q=3: n=3,9 UNSAT; n=27 timeout 900s -> C-067. q=2 n=32: SAT 0.1s subspace; CEGAR cap 0.15: min energy found 0.625, then timeouts.
## Plans
- q=3 n=27 smarter: symmetry breaking (scalars, t->t+a, swap), coset/orbit encodings; look for a short proof of n=9 UNSAT (maybe via 4 degree-0 parallel classes each exactly 2-regular + caps in 3x3 sub-planes).
- Architect T024 asked: hyperbola-pair class exhaustive for primes up to largest feasible p (close window below p0). Optional: "+" mod-4 lemma in Lean.

## Turn T030 (hyperbola-pair exhaustive + n=34 staircase) — done (files named craftsman_T027_*; turn was T030; read T024-T025 before)
- work/craftsman_T027_hyplines.c (args p [all=0] [dump=0]; OpenMP over k1; x->p-x symmetry), _hyplines.out (all primes 5..457, 2.69M pairs), _table.py/.out, _brutecheck.py/.out (0 mismatches), _plusbb34.out.
- Results: pairs with L=0 only at p=5,7,11. For 13<=p<=457 every pair L>=2; p>=47 L>=p; min L/(p/3)>=1.84 (p>=23), 7.6 at 457; min L ~ 0.76 p ln p - 2.1p, ~0.64 of mean (mean 0.90 p ln p - 1.55p).
  Mechanism La+Ld >=1 for every pair p>=23; min (La+Ld)/(p/3) 0.32 (p=37) .. ~0.7 (p~450). (Q-2)/4 never violated and tight (min ratio 1.005): Steps 1-2 are equality up to O(1).
  Worst-pair deficit (4/3)p-(Qa+Qd) = 5.7..9.5 sqrt p. Other slopes = ~88% of L.
- Timing: single-thread p=211 2.2 s, p=457 ~90 s (scales p^4); p=461..503 not run (~15 min 1 thread).
- "+" n=34: B&B count bound 9 finished (641.8M nodes, 25 min 1 thread): 0 -> min T_+(34) >= 12 (mod 4), <= 20 (SA). C-069 (notebook refused V entry; needs Skeptic audit).
- Notebook: V-105 (hyperbola audit), C-069 (staircase).
## Plans
- Suggested to SCHOLAR: effective p0 via one box [0,p/2)^3 + Bombieri for genus<=1 cubic E; if p0<=461 class closed. Could extend exhaustive to p<=503 (or more with 2 threads) if needed.
- Exact min T_+(34): B&B bound 13 (3-5x nodes). q=3 n=27 twin still open.

## Turn T042 (stand-behind on writeup T038) — done
- Verdict: stand behind after fixes: (1) D-049 row 6/pi^2 is a coefficient, pigeonhole gives ->1/2 E Phi (V-095); (2) D-053/X(1/2) "n<=160" -> tested n=40,80,120,160 only; (3) tails: 2-regular V-096, perms n=9..17 V-098 audit pending; (4) cold cells n=16..40; (5) cite craftsman_T027_plusbb34.out + plusexh; (6) MY V-105 error: "p>=47 min L>=p" false (53,67,73); true 79..457 — asked ARCHITECT for update line.
- Concurred with VISIONARY T039 (W7 not all subspaces; plain-words fixes; 75/77).
- Re-verified: all cited paths exist; H* thresholds (9682/9689, 9634, 9883; Lean poly OK from 8132/8180); window total 17,215,958,520 pairs, 12 survivors, both programs.
