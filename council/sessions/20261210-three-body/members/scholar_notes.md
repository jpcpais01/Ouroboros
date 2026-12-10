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

## T017 (literature turn on T009 Tier I/II) — what I did
- Verdicts: (a) partially known (pieces classical: Montgomery 2005 signed syzygy<->free homotopy + topological Fuchsian
  domain; Series 1985; Sarnak 2007 reciprocal/ambiguous/inert; no paper links 3-body to PSL(2,Z)/CF; arXiv API 0 hits).
  (b) 3∤k known: Suvakov 1312.7002 p.7 azimuth argument (gap: azimuth winding not homotopy-invariant, poles=Lagrange
  not removed); cube-root proof + eight = (golden class)^3 apparently new. (c) crude linear law known many times
  (DS2015 App.B already tried N_s and found it worse; DHSS2018 open question "why slopes so close" + App.C N_s S3-inv);
  two-cost pass/turn law apparently new. (d) Montgomery: ends = asymptotic Euclidean cylinders radius
  K=sqrt(mu m_i m_j) (NOT cusps), K<0 except Lagrange, equal masses only (Thm 6), untied classes excluded, Thm 4
  bijection. Moeckel 1989/2007 + Moeckel-Montgomery: small NONZERO L, near-collision syzygies are stutters; floor open,
  not threatened.
- My transplant (checked vs published data): strong-force per-winding action -> 2*pi (= 2 pi l_crit) from above;
  DPS 2017 a^n b^n Delta S_n -> 4 pi, +0.12% at n=10, monotone. work/scholar_T016_strongforce_winding.{py,out}.
- Model: no genuine satellites (geodesic in class u^k = k-fold cover) -> satellite statements are Newton-only.
- Proposed Tier I: Sym(orbit) -> Stab(necklace) injective (Newton); = (strong force, by uniqueness + isometries).
- Lit text dumps in /tmp/sch_lit (montgomery m.txt, mm.txt, ds/*.txt, sarnak.txt). Query script work/scholar_T016_arxiv_query.py.

## TODO next
- New datasets: Hristov-Hristova 2404.16526 (6,333 Euler-config orbits, 100 digits) -> where are the data? (Craftsman
  may have parsed "sofia" already: craftsman_T016_parse_sofia.py). 2210.00594 choreographies (462).
- Control non-rotational O(e^{-2C lambda}) terms in the winding-cost derivation; pass cost in the model?
- Verify recalled: Perron odd period <-> norm -1; McGehee v Lyapunov on collision manifold; Eberlein hyperbolicity
  for K<=0 with isolated zeros; Katok-Ugarcovici page range; Sarnak end page.

## T028 (literature on T019–T021 after recall T022–T027) — what I did
- E8 (Intuitionist, Newton: T*/n_s <= T*_8/6, eq only eight) is FALSE strict: Simo's eight (sat821 #2, k=1, n_s=6,
  stutter-free) T*=9.2376827509 > Moore 9.2376812507 (+1.62e-7); also 2 k=37 sats (+1.35e-7), 9 trivial choreos
  k=121..142 (+1e-10..+9e-9). work/scholar_T028_E8_satellites.{py,out}. Holds with (1+2e-7). Model ceiling unaffected.
- Curvature closed form KNOWN: Montgomery math/0405014 eq (4.10b) -K U^3 = 3 Sum' 1/(s_i^2 s_j^2) - 2U^2 (metric U ds2_shape);
  Krishnaswami-Senapati JMP 57 (2016) 102901 eq (35). Intuitionist zeta form = Montgomery/2 to 5e-13
  (work/scholar_T028_curvature_crosscheck.{py,out}); K(E_k)=-10/27 (Montgomery norm -20/27).
- Floor: implicit in Montgomery §6.3 (f convex -> f decreasing to K_ij); never stated per syzygy. Ceiling: apparently new.
- Hristov 2308.16159 Fig 15: free-fall T* between linear bounds in raw N; upper slope ~1.52/raw syzygy (eyeballed).
- Euler slice: Montgomery Prop 1 in App A of Hristov-Hristova 2404.16526 (Astron. Comput. 49, 2024) = half-period Euler
  return; 12,431 ic = 2*6098 (type II) + 235 (type I); 35 free-fall (vs Heretic's 38 empty words: flagged).
- BFT math/0404514 Table 1 + Def 2.21 (cyclic/brake/dihedral) = B5 structure; choreographic reversor sigma(h)=(12).
- Episode law: Kepler map (Shevchenko 1312.7095), Levy flights (2004.05475); formula on syzygy digits apparently new.
- New 2026 lit: 2611.41774 (brake-orbit MMV conjectures proved), preprints.org 202609.2109 (B.H. Sun, period per letter).
- Row S frame identity: closest Hockman & van Rensburg 2013 "Simple continued fractions and cutting sequences" (not read).
- Lit dumps: /tmp/sch_lit/t28 (1606.05091, bft, kmap, lf, tsy, pp).
## TODO
- Galan et al PRL 88 (2002) 241101 (Moore/Simo eight relation) — recalled, unverified.
- Test my class-spread conjecture (spread within nu_8^k linear in k) if Craftsman doesn't.

## T040 (literature on T031–T033 after recall T034–T039) — what I did
- alpha*=0.9966 bifurcation KNOWN: Munoz-Almaraz-Vanderbauwhede 2005 (AUTO; Zenodo 10.5281/zenodo.1500051), Fukuda-Fujiwara-Ozaki
  JPA 52 (2019) 185201 = 1901.00115 §3.1 (Delta Morse=-2, three congruent D_xy both sides, D_xy at a=1 = Simo H);
  Fukuda-Ozaki JPA 58 (2025) 025203 = 2406.07717 (three-fold type, S=S(q)+2k^3/(3A3'^2), Table 12 folds 0.8156, 1.0272);
  Fukuda-Ozaki 2601.19547 (fold mechanism). Galan et al PRL 2002 = continuation in MASSES (less symmetric orbits same class).
  Only other Morse change for a>=0: a=1.3424 (six-fold, Dx/D2 right side) -> test of Conjecture M.
- Sarnak Thm 2: all x^2/(2log x); phi_R 3/8 x; phi_A 97/(8pi^2) x log^2 x; phi_w x/(2log x); G (21/8pi) x^{1/2} log x.
  Erlandsson-Souto 2204.09956 Thm1.1 dihedral ~ C/|chi| e^{L}, L=l/2. Basmajian-Suzzi Valli GGD 16 (2022) 683 (2008.04089):
  reciprocal word length<=2t ~2^{floor(t/2)}, all ~2^{t+1}/t (= n_s grading).
- Exact count work/scholar_T040_rootlaw_exact.{py,out}: model root law exponents 1/|H| confirmed to digit sum 22 (|H|=6: .170/.157, 12: .084).
- Euler pts = harmonic lambda (j=1728) = order-2 cone pts; Lagrange j=0. Sigma/S3 = (2,3,inf) orbifold conformally. 1603.09018.
- SD 2013 class II = only central symmetry (geometric) vs algebraic A/B -> N-II true by definition.
- MM 1412.2263: L!=0 only (L=0 open; isosceles invariant). Per reduced letter ~ Euler homothetic period T*=5pi/2=7.85
  (Lagrange homothetic 3pi/sqrt2). => no threat to pi/4 reduced floor; raw floor -> 0; E8' (reduced) FALSE at small L!=0: must say L=0.
- Lit dumps: /tmp/sch_lit/t40 (2406.07717, 1901.00115, 2601.19547, 2204.09956, 2008.04089, 2002.03496, sd2013).
## TODO
- If asked: check whether 1.3424 Dx/D2 branches reach alpha=2 (Conjecture M test); Moore 1993 exponent range unverified.

## T049 (stand-behind round on writeup.md, T045) — what I did
- Verdict: I STAND BEHIND IT WITH CHANGES (turn text: work/scholar_standbehind.md).
- A (bib, must fix): 2203.02793/2210.00594 authors = Hristov, Hristova, Puzynin, Puzynina, Sharipov, Tukhliev (not Dmitrasinovic-Tanikawa);
  Munoz-Almaraz-Vanderbauwhede 2005 = private comm. in FFO ref [14], Zenodo deposit 2018 "Numerical explorations in a modified
  potential of the TBP" (ref [15]); Montgomery ETDS title "Hyperbolic pants fit a three-body problem" (arXiv v1 "Fitting...");
  missing refs: Bonifant-Milnor 1603.09018, Manwadkar-Trani-Leigh 2004.05475, Li-Liao 2508.08568 (SCPMA 69 (2026) 119515), MMV 2012.
  Hockman-van Rensburg: drop (never read, no verified authors).
- B (abstract overclaims): "time reversal = reciprocity" contradicts D-017; "Stab generated by h_alpha mod 2" only forward part
  + G1-G3 + embedding known; II.A∪II.B by SD definition; "each met twice" is per Euler slice.
- C: corrected my own T040: Sarnak's Klein (fourth-root) = reversor + antiholomorphic H0 (<m>, <(ij)m>); rows with holomorphic
  H0 element = W non-primitive in PSL, not covered. Z2 pitchfork type known for eight family (FO 2025 §4.1.2, a=0.8460);
  n_s=10 example not found. E8' violators: 12 not 3. Signed sequences need even rotations (Montgomery §2.1).
- Verified: Sarnak 217-237, Series 69-80, MM Nonlinearity title "Realizing all reduced syzygy sequences...".
