# INTUITIONIST private notes · session 20261210-collatz-iii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## Opening idea turn (idea round)
- Tao Prop 1.11 read at arXiv v3 (WebFetch): TV(Pass_x(N_{x^a}), Pass_x(N_{x^{a^2}})) << log^{-c} x, integer resolution, log density.
- My claims: (1) telescoped stabilisation for every E in [1,x]; (2) d_log(B(z)) = nu_x(F_x(z)) +- (atom + log^-c x), F_x(z)=[1,x] cap B(z);
  Theorem R: RP in log density (ray: F_x(x_i) finite decreasing, empty intersection => eventually empty); hence given (P): (N) <=> no divergence, G1 <=> no divergence.
  Theorem C: totally invariant sets have log density. Conjecture: 0-1 law (ergodicity) <=> Collatz given P; "Collatz-Liouville" picture, entropy decrement.
- WEAK POINT: Lemma A (sup atom of nu_x -> 0) only sketched. Must write it out properly next turn (valuations iid Geom within budget; path-count bound f_n <= 2^n; last jump gives 1/x).
- Data: work/intuitionist_T00x_above_below.out, _deep.out: funnel mass all from below; max v*d_above ~ v^0.16, mean 1.98.
- To do: write Lemma A proof; Lean skeleton of ray lemma + (2) with Tao as hypothesis; check whether 3-adic equidistribution sketch (harmonic h on Z_3) is sound.
