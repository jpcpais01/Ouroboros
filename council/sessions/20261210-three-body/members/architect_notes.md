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
