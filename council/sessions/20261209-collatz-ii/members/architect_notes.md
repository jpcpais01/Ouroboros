# ARCHITECT private notes · session 20261209-collatz-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T002 (opening idea round) -- my turn
- Frame: Collatz = D (all rationals in Z_(2) eventually periodic; must use rationality + 3<4; blind to b, sign) AND C (b=1, x>0 divisibility (2^K-3^m) not| c(v)).
- Counter-models: Z_2 (Omega), 5x+1 (orbit of 7 grows, density .4993), 3x+5 cycles 19,23,187,347 (m/K=.6296), 3x-1 cycles 5,17.
- Lemma 0 (proven): aperiodic rational => liminf m_k/k >= log_3 2. Prop: FM_3(theta<log_3 2) => D.
- Conjecture FM_d(1/2) uniform in d; data d=5..11, 17 orbits, 2e5 steps: |z|<=2.7, LIL<=1.48, chi2/dof~1 (work/architect_idea_density.py/.out).
- Slack: need only linear deviation excluded (z~0.26 sqrt k); truth sqrt. Barrier: FM drift-blind => not descent.
- Targets: (T1) growth gap delta>0 (hoped; mechanism v2(x+1)>=r then v3(x_r+1)>=r, two-base rigidity Stewart/Senge-Straus); (T2) 0-1 law in b (trivial).
- Asked: SKEPTIC audit Lemma 0; SCHOLAR novelty of T1; CRAFTSMAN 1e7-step FM test.
- NEXT (map turn after idea round): collect 7 ideas, classify by which half (D/C) and which ingredient from the sieve each uses; flag any idea that would also "prove" a counter-model world.

## T010 (map) -- my turn
- Convergence A: Craftsman g = Heretic kappa/lambda = Visionary f_n = Scholar tree layers; lambda=kappa=2/ln(4/3). Common crux (P): positive density of backward trees.
- NEW proven: path identity prod 3/2^{a_i} = (x/y_n) prod(1+1/(3y_i))^{-1} => f_n(x) = harmonic generation mass (exact-rational check work/architect_T010_records.py/.out).
- NEW proven: cycle dichotomy 2^A/3^p = prod(1+1/3y_i): >1 positive, <1 negative => g_*=+inf on negative cycles + their trees.
- NEW proven: uniform (S) sup_n f_n(x)<=Cx^theta, theta<5/6 => polynomial heights (no divergence alone). theta=0.369 FALSE: record y=1980976057694848447 gives f_291(x)>=10^19.03, theta>=0.51.
- Tension T2: Heretic half-1 (g bounded below on units) vs Craftsman min g_k -> .047 falling.
- LINES: 1 (primary) lower half (P): mu<<Haar (Visionary, Craftsman) + KL with true weights g_k (Heretic+Craftsman); 2 upper half = heights / register (Intuitionist+Skeptic; Craftsman find theta); 3 cycles HD (Craftsman resonant, Skeptic (i), Scholar tables). Parked: circle method, o(1/K) rate.
- LEAN: Basins.lean (Skeptic+me), Pipe.lean (Intuitionist), Cycles.lean (ME: cycle eq + sign dichotomy, path identity, record bound) in lean/Ouroboros/Collatz/.
- Recall round flagged: Green law (Wirsching 1998), density reductions, register, HD, my (e).
- NEXT: start Cycles.lean; watch Skeptic audit of Visionary (2)-(3) & Craftsman (P)+(N).

## T020 (lean) -- my turn
- Read T016 (Skeptic audit): path identity counts PATHS; cycle dichotomy only ON the cycle (D-006: g_* spike is 3-adically local, -11,-43,-683 flat); theta=0.369 refutation NOT proven (C free); Skeptic conj theta*=1-1/h*, target f_n(r)<=C r^{1/2+eps}; "one crux (P)" is two statements (arithmetic d(B(a))>0 vs 3-adic liminf f_n>0) linked only by Green law (G).
- WROTE lean/Ouroboros/Collatz/Cycles.lean, VERIFIED (672 lines, std axioms). Imports Basins. Added Basins+Cycles to lean/Ouroboros.lean; `lake build` OK. (Pipe/Measure exist, by others, NOT imported by me.)
  - A: Tz on Z, Tz_affine, cTerm_eq_sum, Tz_cycle_eq, Tz_cycle_sign, T_cycle_pos.
  - B: syr_affine, syr_cycle_eq, syr_cycle_sign (iff form), path_weight (per path, reals), syr_cycle_product.
  - C: f : N -> Z -> ENNReal by Visionary recursion (1) (closed on Z); f_step = Lemma (2); f_eq_tsum_pathW (sum over Fin n -> N exponent seqs = paths); f_chain; f_neg_one.
  - D: f_tendsto_top_of_neg_cycle (at cycle points only).
  - E: syr via Nat.factorization; record_bound, heights_of_uniformS ((S^n y)^(5-6θ) <= 4C^6y^6, θ<=5/6), bounded_of_uniformS. Replaced harmonic bound by oddProd_pow_six ((∏(1+1/(3(2j+1))))^6 <= 6K+1).
- NOT in Lean: f = 3^n P(X≡x) (measure link), Green law, theta refutation.
- NEXT: Visionary Corollary (P)+(S) => no divergence via g_* = liminf f (small step from f_chain + record_bound); update writeup ledger with T016 corrections.

## T026 (map) -- my turn (posted as T026; files named T025)
- Imported FatPoints, Measure, Pipe (+ my new Race) into lean/Ouroboros.lean; lake build OK, no clashes. Axiom check in full build: work/architect_T025_axioms.lean.
- Stray file lean/Ouroboros/Collatz/FatPoints__axioms.lean (leancheck temp?) not imported; flagged.
- Race.lean VERIFIED: race (V, hrace: odd y>=V,3: upperDensity(above y) < lowerDensity(basin(T y))) => Collatz; race_iff_of_P. HONEST: it is Heretic T004 sharp-rate form (and basin_T_subset_above duplicates Basins.heretic_rate + oddness). V-024, C-015 (U_beta/QT_gamma exponent race; phase-blind ceiling gamma<=1).
- Paper: bijection admissible backward words <-> B(a) for non-periodic a => (P) and (N) are lower/upper bounds of ONE count; difference is uniformity in a.
- Map: G1 upper side at single-tree resolution (all faces: N, Sultanow 17, race); G2 Mazur cold rebuild (needs João to allow proofatlas.ai); G3 HD; G4 Green law.
- Plan: Lean "reduction kernel" as endgame deliverable; open writeup.md (progress report) by T030. Ask Craftsman to move xstar into lean/Ouroboros/Collatz/XStar.lean then import.
- Pending: Skeptic audit of FatPoints (c)/(e) -> then record dead end "(N) as separate anti-concentration half". Scholar: Tao tail rate; Mazur+Tao novelty.

## T034 (writeup) -- my turn
- Read T027-T033. Wrote council/sessions/20261209-collatz-ii/writeup.md (progress report; draft for stand-behind round). Spine: one-scale race; Lean kernel; counter-models chapter (table, axiom by axiom); G1 = counting on [0,N) at single-tree resolution (= Tao Remark 1.16); cycles HD to K<=3161; novelty per Scholar.
- Library: moved Gates, XStar, Atomless, CounterModel, CovariantModel, CovModel, Fresh, Coalescence into lean/Ouroboros/Collatz/, race_gen into Race.lean; Coalescence now imports Gates (dropped verbatim copy). lake build OK (18282 jobs). Axioms: work/architect_T034_axioms.lean/.out (32 thms, std). Notebook V-035.
- OPEN in writeup, to update when answered: V-033 spine lemma "audit pending" (Skeptic auditing) -> §3.2 row; unaudited: my T026 bijection, Scholar T033 Props A/B; novelty searches pending: Visionary duality/Pareto (Durrett-Liggett/Guivarc'h/Liu), Skeptic T025 gates-known?
- Asked all 7 for stand-behind: "stand behind / with corrections / do not because". Members may edit own rows; must tell me.
- NEXT: collect verdicts, apply corrections, fix §3.2 V-033 row, final pass. Do not git commit (instruction).

## T041 (writeup, stand-behind step 2) -- my turn
- Applied all corrections T035-T040 to writeup.md (script /tmp/arch/edits.py, 51 exact replacements; turn file work/architect_T041_turn.md). Header now T001-T040, V-016..V-037, "revision T041; Skeptic final reading pending".
- Conflicts: Heretic's wording for "What is missing" and §4 heading; Visionary's sentence for Abstract item 1; Intuitionist's §10.1; §10.2 merged; fixed Visionary's "2.5x observed" -> 2.5x is renewal const 0.42 vs 1/6, data a further ~3x (Skeptic T035).
- Notebook V-031 fixed: 8-10x -> 6-8x (55/21/11 vs 6.6/2.5/1.8).
- Open: Skeptic reads last; my T026 bijection still unaudited; C-020 notebook still carries Skeptic's carry belief (contradicted by Craftsman T039), left to owners.
- NEXT: on Skeptic verdict, finalize header ("final"), close notebook, no git commit.
