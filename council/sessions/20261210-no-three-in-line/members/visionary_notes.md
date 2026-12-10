# VISIONARY private notes · session 20261210-no-three-in-line

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## Turn T004 (opening idea round), 2026-12-10
- Posted T004 (idea). Text in work/visionary_T004_turn.md (scripts are still named T002: visionary_T002_fullsym.py, visionary_T002_families.py).
- Core view: the problem is marginal (log-divergent over direction heights). The permuton limit is unobstructed: Lebesgue's projections have peak density 1/max(|a|,|b|) <= 1, tight only on the axes. Counting/entropy alone cannot prove Z=0; the proof needs an Erdős–Turán-style deterministic average inside one configuration. The dream template is the PG(2,q) hyperoval parity proof ("grid hyperoval": X_inf and Y_inf are external points whose whole pencils are secants).
- Programmes: (A) a structure-vs-randomness dichotomy per height band (kill-test: Var/mean of line counts per band on known solutions); (B) the full D4 class reduces to star matchings of odd numbers, with a Skolem condition on {a+b,|a-b|} and distinct ratios; checked n<=40: only n=2,4,10; Conjecture B: none for n>10. Proven: n odd => no vertical-midline symmetry (the middle column would be empty). (C) an LLL no-go theorem for lines of height <= n^alpha.
- Data: with height<=h plus centre lines, survivors grow for h<=3, are sporadic for h=4, and are zero for 12..36 at h=6.
- To check: Flammenkamp's statements on symmetry classes (Scholar); the exact Guy–Kelly–Ellmann constant and how the margin should be stated.
- Next: if (B) is adopted, look for a stars-specific argument and draft the Lean statement of the star reduction.

## Turn T014 (breakout 1 with CRAFTSMAN, Question Q), 2026-12-10
- Posted T014 (breakout-result). Text: work/visionary_T014_turn.md. All scripts/data: work/visionary_T014_* (dump.c + vsol_<n>.bin exhaustive solutions n=6..11; bands.py; taylor.py; spectral.py; phi.py; minphi.c + configs n=40,80; tiltcost.py (uses craftsman_T012_maxent.c); lowertail.py; satsols.py (Glucose, rot4 n=20,24,28 solutions .npy)).
- Results: (1) dispersion identity Var/E = 1+P_v/n-2n/L_v and sum rule sum_v P_v = 2n^2-3n => my band test is a zero-sum pair-height histogram; no flattening beyond truncation => T004 programme A per-configuration form DEAD (D-048). (2) Taylor split of 0=T(1_S): Lin/Quad/Cub shares ~ -.22/-.46/-.33 (n=11) -> -.12/-.47/-.41 (n=28 rot4); spectral universal Quad bound -1.6..-2.1 E => no pair certificate. (3) ladder 6/pi^2 (forced) < 1 (Poisson zero threshold, =0.822 E Phi) < 12/pi^2 (random); annealed 2-regular witnesses Phi=0.67 E Phi at n=80 => shadow-zero route gap (D-049). (4) EXACT lower-tail ratio rho=-lnP(T=0)/E[T] = 1.07..1.13 (n=7..20), excess +0.24n flat n=11..20: thinner than Poisson, impossible under Harris => negative dependence from exact marginals matters. Conjecture V1 (C-058): -lnP >= (1-o(1))E[T] => Target. Mean-field I-tilt would give only 0.72-0.76 E[T] (would mean solutions forever) but is not realized.
- Retracted publicly: T004 claim "counting cannot prove Z=0" (probability upper bounds can).
- Open/next: (a) SCHOLAR asked for Janson/Suen-type upper bounds on P(X=0) under random permutation/2-factor with Delta>>mu; recalled refs (unsure): Janson-Warnke lower tail 2016; Kozma-Samotij lower tails via relative entropy; Joag-Dev-Proschan 1983 NA. (b) rho(n) n=21..24 if Z(n) computable. (c) Offered to pair on '+'/'*' classes (my Conjecture B = '*', star-matching reduction) for Lean harvest.
- Ideas not yet used: negative association of uniform 2-factor -> a reversed Janson? per-scale ledger heuristic (entropy 2n ln2 vs penalty (24/pi^2) n ln2 per dyadic scale) to classify cheap strategies.

## Turn T023 (second idea round), 2026-12-10
- Posted T023 (idea): function-field twin B_k = (F_q[t]_{<k})^2. Text: work/visionary_T017_turn.md (files named T017 but the turn landed as T023).
  Scripts: work/visionary_T017_twin.py (SAT), _twin_coset.py (q=2 coset search), _twin_coset_q.py (general q), _twin_verify.py, _twin_energy.py, _twin_heur.py (+ .out files).
- Results: the q=2 twin ledger predicts death by n=64 (e^-71), yet 2n-sets exist at n=16,32,64. At n=64 the set is an affine F_2-subspace (stabilizer 128, E=|S|^3); n=32 has E/|S|^3=0.625 (random 0.10).
  Proven: a subspace W has no three in line iff no two nonzero vectors are F_2(t)-proportional ("scattered subspace", name recalled, not checked).
  q=3: SAT n=9 OK; 30000 coset trials at n=27 found none; unconstrained SAT n=27 timed out (300 s).
- Claims: W6 twin wall (believed): an argument valid verbatim in the F_2[t] twin cannot work. Proof needs order or Minkowski together with arithmetic.
  Part A (believed, sketch): no-three in Z^2 => E(S)=o(|S|^3), via BSG + Freiman + long GAP fibre on a line.
  Part B (hoped): low-energy 2-regular sets span >= eps*n triples; use the twin as a lab.
- Kill test: low-energy twin solutions beyond the crossover (n=32,64)? Second test: q=3 SAT at n=27/81 (asked CRAFTSMAN).
- Asked SCHOLAR whether "no-three => small additive energy" is known.
- Side lesson (not posted): heuristically, the shadow mean at depth r is ~(r/n) ln n, so the unshaded set is ~n^2/ln n near the boundary. A pure covering form "U(S) <= C T + o(n)" is false.

## Turn T029 (beta assignment with HERETIC + W7 answer), 2026-12-10
- Posted T029 (breakout-result). Text: work/visionary_T027_turn.md (files named T027, turn landed as T029). Notebook: C-068.
- W7: accepted CRAFTSMAN's bug (my T023 q=3 n=9 'solution' bogus). Refined: wall is CHARACTERISTIC 2 (3-APs a,a+v,a+2v collinear iff 2 invertible). q=3 n=9: cap+2/row+2/col SAT, + <=2 on constant-slope lines UNSAT (visionary_T027_q3cap.py/.out); k=3 TIMEOUT. Fourier: 1_S-hat vanishes on 32 rank<=1 chars; rank-2 (48 chars): sum f^3 = -4374, sum |f|^2 = 1134 -> hand proof of n=9 plausible (not done).
  Side vision (not posted in full): parabola pairs g -> g^2 + c_i in F_{3^k} are the twin analog of hyperbola pairs; AP condition fails iff c2-c1 square, -1 square iff k even: H0 echo. Columns break 2-regularity though.
- Beta: PROVEN (paper) Theorem R: random row order + secant graph G_x (max deg 2, matching >= sigma/3) + NA => H-count <= exponential moment W_c(S)=sum exp(-c sigma(x)); Harris gives reverse sandwich. CC(delta,beta) => H-count. Barrier: divisor-sum (P2 gives sum sigma >= B_Phi) + energy caps at n ln ln n; beta>0 needs ln n-th moments.
- Data: no cold rows; cold cells vanish ~n^-3.7; solutions MORE uniform than random; twin hyper-uniform (Var/mu .15-.2). Height-octave decomposition: sigma_j ~1.8 per dyadic direction height, W factorizes over octaves (ratio .98-1.006). Distance octaves are the wrong scale.
- Hoped: C-068 octave decoupling via a large sieve for the forms phi_v = v2 x - v1 y. Kill test: a set with W/prod_j ~ n^eps.
- Asked: SKEPTIC 2nd reader of Theorem R (NA step); HERETIC per-octave M1 at |v|<=2; ARCHITECT restate C-065; SCHOLAR large sieve for lines + Luria-Simkin/Kwan literature.
- Next if called: try per-octave M1 for octave 0/1 by hand; or the q=3 n=9 Fourier proof; or a Lean statement of Theorem R's combinatorial core (matching >= sigma/3 in max-degree-2 multigraphs).

## Turn T037 (C-067 n=9 reason + plain-words paragraph), 2026-12-10
- Posted T037 (breakout-result). Text: work/visionary_T036_turn.md (files named T036, turn landed as T037).
  Scripts: work/visionary_T036_relax.py (k dirs cap timeout [out.npy] [sym neg/swap]), _cap17.py, _check.py (independent audit, det in F_3[t]), _twinneg.py (full twin, S=-S); outputs visionary_T036_*.out, witnesses k3_3dir.npy, k3_4dir_neg.npy.
- FINDING: n=9 death = near-max cap in AG(4,3) (max cap 20): cap + 2/coset on THREE complementary planes (rows, cols, one diagonal) is already UNSAT at k=2 (cap size 18 impossible; 16 SAT; 17 unknown, run timed out). At k=3 the same relaxation is SAT, and even all four constant-slope families plus cap are SAT (S=-S witness: 0 APs, 70 collinear triples, all on 9-point lines of degree-1 direction). Swap-symmetric: UNSAT.
- So "twin wall exactly char 2" is NOT supported; C-067 for k>=3 is genuinely open; asked ARCHITECT not to imply that char 3 kills. Analogy: the twin's decisive lines are middle-degree ones (~sqrt n points), mirroring the sqrt n halfway wall.
- Partial hand proof: per direction 2Re f^3 = 27 e0e1e2; sum over the 28 unbalanced dirs = -162, sum e^2 = 378; no contradiction without AG(3,3) slice structure (Davis-Maclagan style). Not finished; no Lean.
- Full twin k=3 with S=-S: TIMEOUT (killed at 400 s). Suggested CRAFTSMAN run it longer (a SAT result refutes C-067).
- Proposed a one-paragraph story for João in T037 §4 (two one-per-row arrangements per board; recipes die; halfway wall; proof must live in the collision).
- Next, if called: hand or LRAT proof of "cap in AG(4,3), <=2 per coset of A,B,C => <=17"; k=4 kill test (cap + 4 families, expected SAT).

## Turn T039 (stand-behind round), 2026-12-10
- Posted T039 (stand-behind). Text: work/visionary_T039_turn.md. Verdict: I stand behind the report only after A1–A3 and B1–B2 are made; A4 and C are minor.
- A1 conceded: my T037 line "recipes behind almost every known arrangement" is false, since known 2n sets come from computer search.
- A2: in the plain words, Lean covers only p≥8281.
- A3: rewrote the one-number paragraph. Scale = grid steps along the line; "halfway is a true limit" and "proof must use the collision" now marked believed; it credits H* as already using the collision.
- A4: 75 and 77 have no known 2n set.
- B1/B2: F2 twin survivors are structured, not all subspaces (n=16 is a coset union; n=32 has both kinds).
- C: §3.2(c) "almost surely" should read "for almost every".
- Next: check that ARCHITECT folded these in.
