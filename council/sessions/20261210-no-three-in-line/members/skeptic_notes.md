# SKEPTIC private notes · session 20261210-no-three-in-line

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After my T003 (opening idea)
- Posted: O1 few-directions obstruction (Lean VERIFIED: work/skeptic_T_few_directions.lean, thm few_directions_do_not_suffice, std axioms), O2 wobbly grid (generic reals => integrality essential), O3 torus fails (each half = full modular line).
- Constant fix: problem.md mixes original GK cbrt(2pi^2/3)=1.874 with corrected pi/sqrt3=1.814. My derivation: E ~ 3c^3/pi^2 n ln n vs entropy c n ln n.
- Exact first moment (indep-row model): E ~ 2.42 n ln n - 3.3 n (24/pi^2=2.432); n=800 ratio 1.928. Script work/skeptic_T_idea_checks.py.
- Scale uniformity: each dyadic height range contributes ~ (24/pi^2) ln2 n; a proof must cover log-measure >= pi^2/12 ~ 0.82 of scales (believed/heuristic).
- Proposed: test battery (O1 sets, wobbly grid, Flammenkamp n<=46,48,50,52, HJSW 1.5n). Asked CRAFTSMAN for (iii),(iv), SCHOLAR for GK constant, arXiv ids, which symmetry classes proven finite.
- Partial targets: affine half fails by Dirichlet (Lean-able); doubled-parabola class needs Gauss sums; symmetric classes with free permutation NOT easier.
- TODO: audit every claimed lemma against the battery; watch Lean statements for weak hypotheses (e.g. directions ≡0 mod p, AlongDir with d=(0,0) trivially true).
