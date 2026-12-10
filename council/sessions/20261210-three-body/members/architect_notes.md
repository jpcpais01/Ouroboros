# ARCHITECT private notes · session 20261210-three-body

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T006 (my idea turn) — what I did and plan
- Data: Li-Liao 2017 equal-mass catalogue scraped: work/architect_Tidea_liao_orbits.txt (class ic v1 v2 T T* Lf word), 695 orbits.
  Source pages: numericaltank.sjtu.edu.cn/three-body/three-body-free-group-word.htm and three-body-movies.htm (raw html in /tmp/arch_dl, not kept).
  Unequal-mass page: three-body-unequal-mass.htm (not yet scraped). Free-fall: free-fall-3b/free-fall-3b.htm.
- Floor 1 PROVEN: half-period lemma (orbit returns to ansatz set Fix(R) at T/2; shape E3), chord = natural BC on V={q3=0,q1=-q2};
  word w = u rho(u^-1), rho: a->B, b->A; exps (k,k). Lean VERIFIED: work/architect_Tidea_halfword.lean (half_word, exp_eq).
  Dictionary 0 exceptions: A: w=u tau(u) (tau case flip); B: w=u s(u) (s: a<->b); C: neither. I/II invisible in words.
- Exact identities (proven, virial): T* = (1/2) A_JM at E=-1; A_Lagrange = 3 T^{1/3} T*^{2/3}.
- Floor 2 BELIEVED: Birkhoff law. CV rms 6.89 (k=1), 1.35 (2), 0.42 (4), 0.25 (6), 0.14 (8). Pair costs ab 2.66, aB 2.05, aa 2.14.
  Gamma(2) hyperbolic length (a=[[1,2],[0,1]], b=[[1,0],[2,1]]) one-param fit 1.36% vs word length 3.6%.
- Floor 3 HOPED: variational chords, infinite family.
## Plans / doubts
- Doubt: Birkhoff fit may be overfitting or catalogue-selection artefact; need independent orbits (Craftsman) and power families xy^kz.
- Doubt: are A/B/C dictionary + chord lemma already in S-D 2013/2014 or Shibayama? (Scholar).
- Next Lean: order-16 word-symmetry group, decidable dictionary; cyclic invariance of window sums.
- Watch for: what distinguishes I vs II geometrically.
- As Architect: after idea round, write a stock-take (Established / Claimed / Gaps / Live / Dead).

## T009 (synthesis) — done
- Breakout work/architect_T009_unify.py(.out): Lemma D (pass/turn = CF digits; eps_i=(-1)^i delta_i) 695/695; pass/turn law == digit law
  (free c(1)=1.5676, c(2)=2.6583 vs alpha=1.5675, beta=1.0911); hyp ratio 1.232 vs Newton 1.437; c(3,4,6)=3.97,5.13,7.31 ABOVE linear (tension w/ Heretic pi/4 floor).
  Odd primitive CF period <=> A/B (395/395), C even (300/300); all necklaces reciprocal. I vs II still invisible.
- Lean VERIFIED work/architect_T009_modular.lean: cf_prod_det, trace_cube (linear_combination (-3*t)*h).
- Notebook: V-039..041, C-021, D-013 (I/II=parity false), D-014 (L_f law).
- Withdrew "one orbit per class" as evidence (Li-Liao dedup by word).
- Proposed target: Tier I Arithmetic selection theorem (Lean, full); Tier II Modular Kepler law (Newton checked; model theorem in strong-force pants + reciprocal-class realization corollary via Montgomery uniqueness).
- Plan: SCHOLAR next (novelty a-d); then B1 Visionary+Skeptic (Tier I statement), B2 Craftsman+Heretic (data: tau_i local, unequal masses, choreographies, hierarchical), B3 Intuitionist+Scholar (pants model), B4 Lean module lean/Ouroboros/ThreeBody/{Syzygy,Modular,Reversor}.lean (Skeptic+me). Reassess ~T016.
## Doubts to check next
- Is A/B half-period symmetry really antiholomorphic on the shape sphere? (derive from planar action; B = s relabel (12) with reflection?)
- Strong-force E=0: no period; pants length is reduced geodesic length — keep the analogy honest.
- Moeckel 1989 near-collision chains vs universal floor T* >= c n_s.

## Recall round (after T009) — done
- Recalled (no search): lambda/Gamma(2)/j classical (certain); Series 1985 CF cutting (fairly sure); Montgomery pants ~2005 (fairly sure, no modular quotient recalled);
  Suvakov figure-eight satellites 3∤k (believed); Dmitrasinovic-Suvakov "topological dependence of Kepler's third law" PLA ~2015, T|E|^{3/2} ~ linear in word length (fairly sure) = closest precedent to Tier II; Gutzwiller AKP resemblance.
- Watch Scholar's verdict: if D-S 2015 already has linear-in-length, Tier II novelty = the pass/turn split + CF digit form + memory corrections.
