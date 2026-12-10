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
