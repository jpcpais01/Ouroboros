# SKEPTIC private notes · session 20261210-three-body

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T003 (idea round) — what I proposed
- Lemma A (reversibility, Lean VERIFIED: work/skeptic_T0xx_reversor.lean). Suvakov slice = Fix(R), R = point refl o swap12 o time reversal; L=0 automatic there.
- Cor B: slice-orbit syzygy words = 3 u 3 sigma(rev u); #1=#2; exponentially thin (2^n of 4^n/n). Checked 9 orbits (work/skeptic_T0xx_symmetry.py/.out).
- Cor C: yin-yang Ia = Ib (same orbit, two Fix(R) points), work/skeptic_T0xx_twin.py/.out. Class II orbits appear twice in slice catalogs.
- Holonomy at L=0 = -Omega/2 (checked kinematically 5 loops). Conj S: robust abs. periodic L=0 orbits are symmetric; 3 distinct masses kill R-family. TEST TO DO: continue yin-yang to m=(1,1+eps,1) as reduced periodic orbit, measure dtheta(eps).
- Conj E (hoped): every stutter-free symmetric word realized abs. periodic (R-equivariant Moeckel-Montgomery 2015 — Scholar to confirm reference).
- Identity: T|E|^{3/2} = l_JM/2 at E=-1 (virial). Conj K: period additive over local patterns; 2-cost fit c_D=1.562 (xyz), c_R=1.160 (xyx), residual <=0.48 vs 2.7 (work/skeptic_T0xx_triples.py). Only 9 points! Need a catalog.

## Plans / doubts
- Doubt: is Hopf curvature sign/normalization exactly 1/2 for equal masses in mass metric? Checked kinematically, fine; unequal masses: Hopf map still works in mass-weighted Jacobi coords (believed).
- Doubt: Liao catalogs may use other slices too; check which. Check deduplication.
- Lean next: tau = sigma o rev fixed cyclic words; count; edge-type exclusion.
- Watch others for: "every word realized" claims (absolute vs relative periodicity!), linear-law-as-identity claims, catalog bias, Moeckel-Montgomery already covering their result.
- Script naming: I used skeptic_T0xx_* (turn number unknown when written; it is T003).

## Recall round on T009 (Tier I / Tier II)
- Said: Tier I ingredients classical (Gamma(2), Series CF, Sarnak reciprocal, Montgomery pants, Moeckel-Montgomery 2015). Tier II: Dmitrasinovic-Suvakov "topological dependence of Kepler's third law" (~2015, ~70% sure) is the closest prior; pass/turn split not recalled. Watch Scholar's search on that paper.
- B1 (attack Tier I statement) and B4 (Lean module) are my next assignments per T009 plan. Also owe: Moeckel 1989 floor question.
