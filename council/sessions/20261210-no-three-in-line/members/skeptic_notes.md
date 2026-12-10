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

## After my T015 (audit of T004–T014)
- Lean pkg NoThreeInLine re-built by me, no sorry/native_decide, std axioms; statements read: OK. Scope note: lp_certificate is covering-form only (signed row/col equality multipliers handled on paper via uniform_weight_feasible). few_directions: 2-regularity only if axes in D. not_contains_affine_graph: coprimality unnecessary.
- Promoted: C-056 -> V-094 (DFS audited, cross-validated). Added V-095 (Craftsman P2, B_Phi), V-096 (Visionary exact E[T]=r(n)N3, checked exhaustive n=4..6).
- Key point raised: V1 (C-058) is EQUIVALENT to Target (Target => P(T=0)=0), not a reduction. rho excess 0.24n is O(n): says nothing about n ln n scale.
- New barrier B5 (proven): product measure p=2/n has P(T=0) >= P(empty)=e^{-2n}; any probabilistic proof must keep exact marginals.
- My theorem C-059 (torus-line bound): |S ∩ torus line| <= 2|u|_1 <= 2 floor(sqrt(2n)); proof Minkowski + phi(L)=nZ; exhaustive check n<=22, equality at n=7,12,18. Needs second reader + Lean (Heretic's dirichlet_step gives |u|_1<=2 sqrt n). Drops coprimality in E8.
- Recommended plan: Lean library + C-059 + mirror/+ reductions; write-up centered on the "five walls" map (E2, E4, E3, pair-stats T012/T014, B5).
- TODO next: second-read whoever formalizes C-059; audit Lean statements of mirror reductions; check Scholar's novelty verdict on C-059; watch C-058 wording ("implies" -> "equivalent").
- Scripts: work/skeptic_T015_{audit,phimin,cosetmax,torusline}.py/.out
