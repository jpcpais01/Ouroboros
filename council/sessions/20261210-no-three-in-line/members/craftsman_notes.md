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
