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
