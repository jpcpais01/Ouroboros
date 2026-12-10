# CRAFTSMAN private notes · session 20261210-three-body

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T004 (opening idea) — what I did
- DATA: Li-Liao 2017 full catalogue parsed from arXiv:1705.00527v4 supplement -> work/data/liliao2017.json
  (695 rows; 684 words with len==Lf; 11 broken by page breaks: I.A155, I.B111,112,134,135, II.C119,143,144,281,282,298 -- fix later by hand from work/data/liliao2017_arxiv1705.00527v4.txt).
  Raw pdf in /tmp/dl1 (not kept). Šuvakov site 500. Liao site: 3D supplementary-A/B txt reachable. github sjtu-liao blocked.
  Li et al 2018 unequal masses (arXiv 1709.04775) and free-fall (1805.07980) likely have similar tables -> test K there.
- Selection rules (checked 684): all words RS-invariant; e_a=e_b; Lf even. Stabilizers by class (I.A/II.A {1,C,RS,RCS}; I.B/II.B {1,S,R,RS}; II.C {1,RS}).
- Comb in T*/Lf: peaks 2.4915 (butterfly/8), 2.467, 2.298. 4/5 defect family: 2.49153±2.7e-5 (20 orbits).
- Conjecture K: T* = Birkhoff sum of local roof function on word. Run model f(1..5)=1.28,4.65,7.42,9.97,12.33 rel rms 0.25%; run-pair 0.14%.
- T* = (1/2) l_JM |E|^{1/2} = A|E|^{1/2}/3 (virial). Proven (2 lines).
- Syzygy count script has endpoint off-by-one (33/54 odd counts) -- FIX if reused.

## Plans / next
1. Fix syzygy counting; compute the per-letter time decomposition along actual orbits: time between consecutive
   "letter events" (needs the Montgomery word extraction from the shape curve) -> direct measurement of phi, not fit.
2. Measure defect costs delta for (3,4) family; test prediction T*/Lf = phi(u) + delta/Lf.
3. Get Li 2018 unequal-mass tables; see whether f(k) vary smoothly with m3.
4. Strong-force model (Montgomery pants): numerically compute closed geodesics for short words, test additivity there (where a proof is realistic).
5. Lean: RS-invariant cyclic word => e_a=e_b, even length; Birkhoff-sum limit lemma.

## Recall round on T009 (Tier I / Tier II)
- Recalled (no search): Series LR/CF coding; Sarnak reciprocal geodesics; Montgomery hyperbolic pants; Moeckel–Montgomery realize all syzygy sequences (floor threat); Šuvakov figure-eight satellites; Dmitrašinović–Šuvakov topological Kepler law per letter (T|E|^{3/2} ∝ L_f) = our dead-end per-letter form; no per-digit law recalled.
- My B2 tasks (T009): (i) per-syzygy return times by local pattern, (ii) Li-Liao 2018 unequal masses alpha(m),beta(m), (iii) choreography catalogue vs Theorem C, (iv) hierarchical long-turn-run family for large digits.
