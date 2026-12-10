# HERETIC private notes · session 20261210-three-body

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## Session 20261210-three-body, opening idea round (my turn: T008, idea; scripts named heretic_T0xx_* belong to T008)
Caveat: 3-,4-block refinements unstable held-out (0.28%/1.12%): do NOT claim geometric decay yet.
Data: Li-Liao 2017 (arXiv 1705.00527v4 TeX source -> work/heretic_liao2017.csv, 695 families: v1,v2,T,T*,L_f,word).
Parser work/heretic_T0xx_parse.py (input /tmp/hdl/liao2017.tex = arXiv e-print source; re-download if /tmp wiped).
Findings (checked numerically):
- Liao words use "convention P": a=[1,3], A=[3,1], b=[2,3], B=[3,2] (arcs crossed, body in middle); third puncture = aB.
  Verified against direct DOP853 integration of 68 orbits (work/heretic_T0xx_syzygy.py/.out).
- Identity (proven, theta graph with tree edge k): |w_k| = n_s - m_k (m_k = # syzygies with body k in middle). 694/695 (II.C 298 typo).
- LAW (conjecture): T* ~ alpha*P + beta*R, P=#passes (s_{i-1}!=s_{i+1}), R=#turns; alpha=1.567, beta=1.093; rms 0.67%
  (held-out 0.61/0.72%) vs L_f 3.5% (max 31%), n_s 2.9%. k-block refinements 0.61/0.37/0.27% => Birkhoff-sum structure.
- Hyperbolic pants length (traces t,t,-t): best t=2 cusps (Gamma(2)) rms 1.36%: worse than P/R. Heresy partly failed.
- Catalog has turn runs only of length 1 (26656), 2,3,5 rare -> hierarchical regime unsampled.
- Kepler floor (heuristic): hierarchical k windings: T* = [(pi k/2)^{2/3} + (2pi/sqrt3)^{2/3}]^{3/2}; per turn -> pi/4.
Plans:
1. Lean: dictionary on Fin 3 sequences; |w_k| = n_s - m_k; S3-invariance of P,R; non-invariance of |w|.
2. Measure inter-syzygy scale-invariant times tau_i by local type directly (law at the level of single syzygies).
3. Test on unequal-mass catalogs (Li-Liao 2018, 1000+; 2021 135k) -> mass-dependent alpha, beta.
4. Find/construct orbits with long turn runs (hierarchical) to test the Kepler floor / breakdown of two-parameter law.
5. Question to keep: universal lower bound T* >= c * n_s ? (near-triple-collision passages could break it; Euler spirals give only stutters).
Unstated assumptions to test: that word length is the right ruler (it is not S3-invariant); that the catalog is unbiased (isosceles i.c., T<200).

## Recall round on T009 (Tier I / Tier II)
Said: Tier I pieces scattered (Montgomery pants 2005, Moeckel-Montgomery syzygy realization, Series/Artin CF coding, Sarnak reciprocal geodesics, Suvakov 3∤k empirically); no packaged theorem recalled. Tier II: Dmitrasinovic-Suvakov "topological dependence of Kepler's third law" (T* ∝ word length) is the main novelty threat; pass/turn split not recalled.
Next for me (B2 with Craftsman): per-syzygy tau_i by local pattern; hierarchical family with long turn runs (large-digit tension: my pi/4 Kepler floor vs data c(4)-c(3)=1.16).
