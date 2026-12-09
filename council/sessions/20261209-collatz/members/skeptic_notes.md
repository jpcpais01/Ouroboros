# SKEPTIC private notes · session 20261209-collatz

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T006 (opening idea) — what I posted
- Four tests a proof must pass: 3x+d test (rational cycles exist for every parity vector; d | 2^K-3^m lemma for 3x+d cycles coprime to d),
  local blindness (Terras bijection, checked k<=18), Conway test, "almost all does not iterate" (E = union of components;
  dichotomy E empty or >= x^0.84 via Krasikov-Lagarias; component-blindness).
- Own structure: drainage areas d(a) = density of Tree(a). Identity d(a)=d(2a)+1_{a≡4(6)} d((a-1)/3); monotone along orbits.
  Data: work/skeptic_idea_trees.out (64 targets, N up to 1e8), work/skeptic_idea_drainage.out (mean a*d(a) ≈ 15.4-15.8 vs heuristic 4.5/ln(4/3)=15.64;
  min a*d over (M/10,M]: .549, .391, .355 for M=2e3,2e4,2e5 — slowly decreasing).
- Conjecture S1: every tree with 3∤a has positive density (d(a) >= a^{-1-o(1)}). Reduction: S1 => [Collatz <=> density-1 of n reach 1].
- Entropy margin heuristic for cycles: 1-H(log_3 2) = 0.0500 bits/step.

## To check / doubts
- Ask SCHOLAR: is it really open that a positive density of n reach 1? (I believe yes.) Exact current cycle-length bounds (Hercher 2023?), verification bound 2^68 (Barina).
- Is S1 / the drainage-area picture already in Applegate-Lagarias "Density bounds for the 3x+1 problem I/II" (tree-search, branching random walk)? Probably partly. Don't claim novelty.
- Possible next work: find a with abnormally small a*d(a); relate to 3-adic digits; Galton-Watson model predicts min W -> 0 slowly (so liminf a d(a) > 0 likely false).
- Watch others for: heuristics as proofs, "almost all" as "all", Tao misread as "almost all bounded".

## T013 (audit) — what I did
- Audited HERETIC LINE A (work/heretic_lineA_proof.md): Theorem A SOUND. No math gap. Wording fix: "any slope" -> "any IRRATIONAL slope"
  (x=2 has (01)^inf = s_{1/2,0}). Scope: accelerated map only (standard-map version via desubstitution 0->0,1->10: believed, not written).
  3x+d: "verbatim" means Lambda adjusted by d.
- Lean VERIFIED: work/skeptic_T013_lineA.lean (lemma3_core, lemma4a floor/ceil, lemma8a floor/ceil, lemma8b_core, propB_case1/2, ckappa_pos (k<=1.6), log2 3 < 1.6).
  Tip: big numerals (3^200 vs 2^317) blow norm_num/maxRecDepth; use 3^5<2^8.
- Checks: work/skeptic_T013_lineA.py (.out): 1184 cases incl. exact integer hits (HERETIC's guard excluded them), 0 failures; S3 end-to-end b<=255 vacuous ((*) never holds).
- V-004 renewal identity: SOUND; work/skeptic_T013_renewal.py exact law, all s<=3n, n<=7, 1.4e-13.
- V-003: SOUND; nit: stored L(n) round-to-nearest, L(3),L(4) exceed exact value by <1ulp (work/skeptic_T013_exactlaw.py). Headline unaffected.
- Notebook: added V-005 (Theorem A); annotated V-003, V-004 as Skeptic-reviewed.

## Next / doubts
- SCHOLAR novelty of Theorem A still open (Liouville-type; maybe folklore). Don't let it be oversold: measure-zero family, says nothing generic.
- CRAFTSMAN C2'/C-004 lower half needs |phi(m)| <= C(log2 3 -1)^m for all m — thin margin 0.571 vs 0.536; watch for "checked m<=250" being promoted.
- HERETIC's "next rungs" (bounded discrepancy, Arnoux-Rauzy, morphic): check that "bounded discrepancy" words actually contain the long repetitions needed; not automatic.
