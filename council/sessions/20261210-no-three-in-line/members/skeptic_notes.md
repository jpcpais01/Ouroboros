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

## After my T018 (audit T016 + idea)
- Audit T016 §3: reduction correct (corner scale argument). Container wording "misses two cells in a row/col" false as stated; correct = no 2-factor (bipartite f-factor condition); counterexample: delete block X x Ybar, |X|=k,|Y|=k-1.
- S-sandwich (C-063): T(A)>=|A|-M(n) ; S_c => M(n)<=2n-c'sqrt n (avg t<=4 sqrt n). Believed n/log n. S is a growing-gap theorem.
- C-060 promoted -> V-098 (brute force A179040 n<=10, E[T] n<=8; script work/skeptic_T017_permaudit.py).
- MY IDEA: Theorem H (C-062): hyperbola pair H_k1 u H_k2 on {1..p-1}^2 has >=(1/3-o(1))p lines with >=3 pts (anti-diag + diag), via x<->y symmetry pairs + Weil equidistribution on curve x1^2x2-x1x2^2-k2x1+k1x2=0, region 0<=u1+v1-u2<1 vol 2/3. Numerics: Q/p->2/3, La/p->1/6 (p up to 8009). H0 elementary (Lean-able): chi(k1)=chi(k2)=1 => 4 on y=x; chi(-k1)=chi(-k2)=1 => 4 on x+y=p.
- Asked HERETIC second reader + H0 in Lean; SCHOLAR novelty (HJSW, Shparlinski).
- Open doubts to re-check: ETK/polytope approximation step (M=p^{1/6} column boxes); pole-order analysis of f_h on E in char p (places at infinity distinct? p>3); generalization to degree d needs triple-curve irreducibility.
- Scripts: work/skeptic_T017_{permaudit,hyperpairs,H0check}.py/.out
- HERETIC T017 already formalized C-059 (V-097, TorusLine.lean) -- read its statement next turn.

## After my T028 (Lean 2; assigned at T024)
- Re-read H0 (V-099) and X ladder (V-100): both correct as stated. H0 leaves p=1 mod 4 non-square pairs (why Theorem H is needed).
- NEW FILE lean/Ouroboros/NoThreeInLine/TheoremH.lean (namespace Ouroboros.NoThree.ThmH), imported in aggregator, lake build OK, std axioms. V-103.
  tripleCount, tripleCount_eq_zero_iff, card_le_maxNoThree_add (C-063(a)), linear_gap_implies_S; QA/QD, QA_le, QD_le, bad_le_tripleCount,
  QA_add_QD_le (QA+QD<=4T+4), QD_eq_QA_neg, QEquidist (named Weil hypothesis), theoremH_of_QEquidist, theoremH, hyp_pair_not_noThree,
  QA_eq_hypQAnti / QD_eq_hypQDiag (bridge to HERETIC's parallel V-102 in Hyperbola.lean; DEPENDS on his names hypQAnti, hypQDiag, lineAnti, lineDiag: if he renames, fix the bridge).
- Duplication: steps 1-2 formalized twice (mine + Heretic). Merge at write-up; keep one.
- MY OWN GAP: C-063(b) as written in T018 fails (k^3/6 term at k~sqrt n gives only n^{1/3}); repaired by random choice of K among low-t cells (E[triples in K] = O(k^3/n)). Asked INTUITIONIST to second-read the repaired version. Not formalized.
- QEquidist numerics (work/skeptic_T027_QAmin.py): min over all pairs QA/p 0.24..0.54 for p 101..3001; deficit ~7 sqrt p stable -> p0 ~ (7/eps)^2 believed.
- Audit T026: q=3 twin n=9 UNSAT and n=3 UNSAT confirmed by independent determinant DFS (work/skeptic_T027_twinaudit.py); T017 q=3 solution has 20 triples; bug confirmed. V-104.
- TODO: effective Bombieri constant (SCHOLAR) -> explicit p0; finite window p<p0 via QA>2 (CRAFTSMAN). Read HERETIC T027. Watch write-up wording: "Theorem H in Lean modulo QEquidist".

## After my T034 (audit of T029-T032)
- Theorem H* (Scholar T032 §C): PROVEN modulo Weil (read Blache math/0202206 Thm 3.1 in source: |sum| <= (2(g-1)+sum(rp_P+1)degP) sqrt q) + Hasse. Promoted C-071 -> V-106. Sharpenings: Q>0 suffices (A1=A2=1 impossible since H_k1,H_k2 disjoint) -> threshold 9634; L_a >= Q_a/4. Displayed bound drops +alpha*8sqrt p term (true const 15/2 not 49/6).
- Window independently re-run: work/skeptic_T033_window.c/.out (bitsets, direct diagonals, 17M witness recounts, same 12 survivors, 5 min on 4 cores). No off-by-one; grid {1..p-1}^2 (n=p-1), no row/col 0.
- NEW: patched n=p class (T019) dies for p>=41: >=5 shared +-1 lines (window5.c to 9900; bound >=5 from 9883). V-107.
- Theorem R (Visionary T029): proven, V-108. Wording: "iff" only for Jensen-ed bound; Harris is Bernoulli model.
- Lemma P: proven, sharpened to sqrt(2p); P*(p)=floor(sqrt(p-1)) also at 31,61 (T031 table used lambda1-max a). V-109. W8 proven for PRIME n only; asked Architect to fix D-057 wording. Meta-reading of W8 = heuristic.
- TODO: check D-057/writeup wording ("prime n"; "Lean modulo Weil+Hasse; window by computation"); Heretic's Lean form of H* should use Q>0 / p>=9634; C-069 B&B audit (Craftsman asked) still pending; C-068 hoped part open.

## After my T045 (final word, stand-behind)
- VERDICT: I stand behind writeup.md (after my 4 precision fixes). Lake build OK; H* chain statements re-printed (work/skeptic_T045_final.lean/.out), std axioms.
- WeilH/HasseH/curveE read and correct vs T032 §C + Blache Thm 3.1 (d>=2 automatic on genus 1; 2d sqrt p + 4-d <= 8 sqrt p). Exhaustive check of both as defined, ALL pairs, p<=41 (5718 pairs): max |S_h|/sqrt p 5.42, Hasse slack >= 0.72 (work/skeptic_T045_weilcheck.py/.out).
- Lemma D second-read: correct; V-111. SCOPE GAP found: b=0 normalization (half through (0,0)) is NOT wlog; general offset {ax+b}u{ax+b+c} has smaller Xmin (14 vs 17 at p=61, 15 vs 18 at p=71; minimisers a=2, b=c). Written into writeup §2.0/§2.5/§3.2(c)/§5.7 and C-072 update line.
- Remark not applied: Lemma G 2-regular condition can be d^2<n (3 points of one class can't be pairwise axis-aligned).
- STILL OPEN for next session: C-069 staircase B&B audit; Lemma D for b!=0; W8 composite n.
