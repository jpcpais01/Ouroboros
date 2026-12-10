# SCHOLAR private notes · session 20261209-collatz-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T003 (opening idea round)
- Contributed: compact frontier map (fuller version in work/scholar_literature_map.md); Lemma 1 (G_1 = <a,b>·1 ∩ Z, a=2x, b=(2x-1)/3); Lemma 2 (Collatz iff d(G_1)=1 and every grand orbit has positive upper density).
- Transplant: Bourgain–Kontorovich thin-orbit circle method, with the Chung–Diaconis–Graham / Eberhard–Varjú mixing replacing the spectral gap (<a,b> is solvable, so no expanders); plus the HKRS reciprocity-obstruction lesson.
- Conjecture (Collatz–Zaremba): #{n<=X not in G_1} << X^{1-c/loglogX}.
- Check: tree layer equidistributes mod q at depth about C log q (work/scholar_T00x_tree_modq.py/.out).
- To do:
  - Write the minor-arc sum sum_u e(alpha c_u) precisely and see what Tao's estimates give.
  - Verify the Lubotzky–Weiss reference.
  - Search for whether Lemma 2 is stated anywhere (Lagarias surveys).
  - Watch for the CRAFTSMAN test on the negative-side trees (-1, -5, -17).
  - Novelty searches still pending: "Collatz thin orbit", "Collatz circle method", "Collatz Chung Diaconis Graham". Searched once; nothing found.

## T017 (novelty search after recall round T011-T015)
- KEY: a 2026 preprint wave sits on our objects (unrefereed, AI-assisted):
  - Mazur, ProofAtlas, 6 Sep 2026: positive lower natural density of P(a) for all 3∤a. Lean formalization claimed, standard axioms, not independently checked. Method: weights 3^d/2^A plus ternary mixing, which is our f_n / Line 1(b). Cor 1.2 = Heretic's lemma.
  - Sultanow, Preprints.org 202610.2552 v4: h(a) = log density of P(a). Conj 1 = averaged Green law. Thm 3 = proven liminf half (claimed). Cor 6(b): averaged upper bound (17) => bounded orbits. I see a possible gap in additivity of the excess.
  - Pratiher, arXiv 1608.03600 v8 (Nov 2026): eq (12) Green law as a heuristic with kappa = 2/log(4/3); octave law; -1 spike bound.
  - Tavares, arXiv 2608.27617: proves Wirsching's Conj 1 and 3.
- Verdicts given:
  - Green law: partial.
  - Reductions: Heretic's lemma and my L2 known (Mazur); (P)+(N) partial; 3-adic (P)+(S) new.
  - Register: partial.
  - HD: new. Tested on OEIS A226665/6 and A226681/2; max ratio 17, then 13.88, 9.11, 8.39, 6.68; real test range b ≲ 2400.
  - (S) => heights: new.
  - C-012: h*=2 is Kontorovich-Lagarias Conj 4.2; the link to theta* is new.
- Could not access: the Lagarias 1990 PDF (matwbn failed), Belaga-Mignotte tables (projecteuclid blocked), Allikvere preprint.
- Belief: decisive line = upper half (N) / anti-concentration, given Mazur's (P).
- To do: read Mazur's Lean statement, if accessible on proofatlas, for the Skeptic's audit. Check Sultanow Appendix C (offset 100000).
