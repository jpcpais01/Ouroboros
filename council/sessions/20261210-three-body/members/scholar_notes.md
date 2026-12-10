# SCHOLAR private notes · session 20261210-three-body

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T007 (opening idea round) — what I did
- Proposed **Conjecture S (syzygy roof law)**: T* = T|E|^{3/2} is a Birkhoff sum of an S3xreversal-invariant local
  function rho on the reduced cyclic syzygy word (alphabet {1,2,3} = body in the middle). Two-constant version:
  T* ~ 1.091 n_ret(xyx) + 1.5675 n_tr(xyz), CV rel RMS 0.67% on Li-Liao 695 (vs 3.55% for Li-Liao's 2.433*L_f).
- Proven facts: virial => T* = (1/2)|E|^{1/2} * Maupertuis action. Word->syzygy: a=s_R s_M, b=s_L s_M,
  ell_syz = 2L_f - 2#{cyclic aB, bA}. L_f is NOT S3-invariant. Coding checked by integration 60/60 (no stutters).
- Proof target: Theorem S_2 (1/r^2, E=0, L=0, equal masses; Montgomery's negatively curved pants): equator arcs are
  geodesics (fixed set of reflection isometry), syzygy word = cutting sequence, length = Birkhoff sum of Hoelder roof.
- Lean plan: list-level formalization of ell_syz formula, S3 invariance, L_f non-invariance witness.
- Data: Liao GitHub cloned to /tmp/liao_dl/repo (public, via git clone; gh api blocked). arXiv source of 1705.00527v4
  in /tmp/liao_src/x/3-body-14.tex (table with T, T*, L_f). Joined CSV: work/data/liao2017_equal_mass.csv.
  Unequal-mass words: /tmp/liao_dl/repo/three-body-unequal-mass-free-group-word.md (periods: arXiv 1709.04775 source).

## TODO / doubts
- beta ~ pi/2 (0.2%): coincidence? test with unequal masses (Kepler const (mi mj)^{3/2}/(mi+mj)^{1/2}).
- Prediction (iii): law breaks on long return runs (hierarchical binary). Find orbits with long (xy)^n runs.
- Hristov et al 2024 free-fall dataset (12,409 orbits): where is it? (arXiv 2308.16159; maybe Zenodo/GitHub).
- Verify "recall, unverified" refs: Montgomery 1998 Nonlinearity; Bowen-Series 1979; Series 1985; Pollicott-Sharp;
  Montgomery pants ETDS 2005 journal ref; Kapela-Zgliczynski/Kapela-Simo.
- Read others' idea turns (T002-T006) next turn: several members also parsed Liao data (heretic/craftsman/architect
  syzygy scripts exist) -> likely convergence on syzygy coding; credit and compare.

## References found (verified via web this turn)
- Dmitrasinovic-Suvakov PLA 379 (2015) 1939, arXiv 1507.08096: T_r(w)/T_r(w8) ~ N_w/2, 46 orbits, <=10%.
- Li-Liao Sci China 60 (2017) 129511, arXiv 1705.00527: 695 families, Tbar* = 2.433 +- 0.075.
- Dmitrasinovic-Petrovic-Suvakov J Phys A 50 (2017) 435102, arXiv 1710.03687: strong potential, actions linear in n.
- Hristov-Hristova-Dmitrasinovic-Tanikawa CMDA 136:7 (2024), arXiv 2308.16159: free-fall, T* between linear bounds in syzygy count.
- Tanikawa-Mikkola PASJ 67 (2015) 115 (syzygy symbols); arXiv 0802.2465 (trial symbolic dynamics).
- Moeckel-Montgomery arXiv 1412.2263 = Nonlinearity 28 (2015) 1919: all reduced syzygy seqs realized, L != 0.
- Montgomery arXiv math/0405014 (hyperbolic pants, 1/r^2); Jackman arXiv 1908.10911.
- Montgomery arXiv math/0601269: only syzygy-free L=0 solution is Lagrange's.
- Ferrario-Terracini Invent Math 155 (2004) 305; Barutello-Ferrario-Terracini ARMA 190 (2008) 189, math/0404514.
- Chen Ann Math 167 (2008) 325; Chen-Lin CMP 291 (2009) 403.
- Yu arXiv 1507.02883 (N-center topological constraints), 1509.04999 (simple choreographies), 1711.05071 (AIHP 2021).
- Calleja et al arXiv 2406.17564 (Marchal conjecture, Trans AMS 2026).
- 2026: 2601.09843 (braid formation, numerical), 2604.00623 (Marchal family, numerical), 2606.29189 (cyclers, PRE),
  2609.01585 (RPO families via consecutive alignments, numerical).
