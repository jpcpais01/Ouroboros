# SKEPTIC private notes · session 20261210-collatz-iii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T002 (my opening idea)
- Proposed NT (natural-density Tao) via (TF) twisted Fourier decay sup_theta |E e(xi F_n/3^n + theta|a|)| << n^-A, + Markov renewal for overshoot. Tao Rem 1.16 says "plausibly attainable ... we do not pursue". Evidence n<=8: sup_theta within 1.02-1.12x of M0 for n>=5 (work/skeptic_T00x_twisted.py/.out).
- Conjecture L: T-invariant-above-y sets have natural = log densities (upper and lower). 0-1 statement, no rates.
- Points made: G1 == divergence (N_iff); race needs only lower densities (race_gen with delta=lowerDensity), so Følner is not the race's obstruction; race self-referential at least counterexample (above(y_min) = bad set ⊇ B(Ty)); exponent race dead (gamma<=1<=beta).
- NT does NOT give no-divergence even with (P): basin points dip low before merging. Watch that nobody sells NT as G1.
- LITERATURE ALARM: arXiv 2611.39424 Petojevic-Tamura (Dec 2026) says "Natural-density almost-boundedness ... established by Mazur [28]"; Prop 13.29 natural=log for invariant sets; Leen [23]. Could not read bibliography (fetch truncated). Scholar must check. If known, NT target moves.
- Proxy: proofatlas.ai still 403.
- TODO next turns: audit others' ideas with the planted-divergent-orbit test; check (TF) step 1 against Tao's Prop 1.17 proof (where twist could align phases); read Tao §6-7 for the triangle argument.

## T009 (audit of T003-T008)
- Theorem R (Intuitionist): sound mod Prop 1.11 + LD step of Lemma A. GAP found: partial block of log average (weight ~(alpha-1)/alpha) not covered by Prop 1.11 -> repair alpha->1, rates lost (Theorem C rate, G1 (log z)^-c). Tao re-anchors chains because his event is monotone; nu_x is chain-dependent. Rate restoration needs alpha-explicit Prop 1.11. C-021.
- (2) sandwich checked x=2^10 (work/skeptic_T009_eq2.out); atoms x*atom~17-37 (lemmaA.out).
- S1 inequality V-039 (unconditional w/ f_n). f_n(1) to n=28: .5738, local slope n^-0.12; level is lazy SRW (.255,.49,.255), ~7%/step absorption at 0. n^-1/2 NOT visible; rate is pure citation.
- Pipe ceiling T^k a<3^m proven (V-041) -> Heretic transfer edge case gone. Transfer sound mod UI. R + transfer => natural RP mod UI (C-022). UI is the crux.
- Entrance-trace V-040 exact.
- NT withdrawn (Mazur v2 claims it). Redirect: UI*.
- TODO: watch that nobody claims rates from R/C; check LD lemma when Intuitionist writes it; check Mazur's (P)/Leen ref for natural-density existence of invariant sets; audit Craftsman Lemma F and Architect (H)/Lemma A(class-2) (not done this turn).

## T010 (recap) / T017 (audit of T011-T015)
- Lemma A unconditional, corrected to K_alpha x^{-c0} (T013's 1/((alpha-1)ln x) prefactor overclaims; Chernoff term lacks it). V-047. Checks: skeptic_T016_lemmaA/count.
- I WAS WRONG in T010 that rates are lost: subsequence Y_J=x^{alpha^J} + existence gives (1') with rate. V-048. Rated M/R/FE0 mod Tao.
- Prop N sound mod Mazur 3.1 (x0 existential, two-point set likely {x^a,x^{a^2}}); step-1 off-by-one fix (first value <= y0). Rates transfer to natural density exactly. V-049.
- craftsman_T01x_barrier.lean no longer compiles (merged into Feeder.lean). logRate trap (log b at b<=1 -> 0) caught; current uses log(b+2). V-050.
- Heretic (UI') reduction sound; averaging-over-m constant C=b/(b-a). (LA) open (C-027).
- Main chain table in T017 sec.7. Not audited yet: Prop E + ends dictionary (T013 sec.3), F' data, LA table.
- TODO: audit Prop E; keep pressure on (D); push Lean of Lemma A(c) and Prop1.11->hfeed.

## T019 (audit of T016-T018)
- Prop Z Lean VERIFIED (use fully qualified names Ouroboros.Collatz.ZeroOne.* for --axioms). (iii)=>(ii) needs no density existence (s/X can't jump gap).
- S1 -> 3x-1: f_n identical (conjugacy x->-x; 24/24 exact, skeptic_T019_fn). V-052. R/M/C/PropN/E transfer to 3x-1 only BELIEVED (GGM, Mazur for 3x-1 unexamined).
- 3x+5 shift-1 "independence" is empirical (.4296 vs .4335); only no balanced merge is proven.
- Twin no-go: correct for 0-1 law / full Collatz; OVERREACH for (D). Twin-safe class form: D_cl = aperiodic classes null = (Prop E) G1 on forward orbits. Annotated D-014, C-029.
- {T_x=inf} NOT null for fixed x; Architect right. My own T017 slip ("null by (1.18)" in rated M) conceded; fix = + d_log(above x) (=hA), rates unchanged. Prop E repaired (V-053), ends need cemetery. Corollary: sum_G d_log G = 1.
- V-044 citation fixed -> Feeder.lean (re-ran axioms).
- TODO: get text of Tao (1.18) (need a URL via WebSearch first); watch D_cl/G1 framing on the board; Lemma A(c) Lean; check Architect's D' if it is pushed.

## T025 (audit of T020-T023; files named skeptic_T024_*)
- Surgery Lean re-run VERIFIED; robustness list correct. Added: FE/F' robust (m-indexed); C-016/C-019 (z-indexed), exit gates V-057, PFI, Barina verification NOT robust. 0-1 law broken by cycle fake only.
- Computation: shifted-root fake (min B_T(a)>V, trunk above checked values) => (D) unprovable from robust+finite computation: PROVEN. G1 at threshold eta only refuted for eta <~ d B_T(a), a>V.
- Verification bound is 2^71 (Barina 2025 J Supercomput 81:810), not 2^68. Confinement class bound numerically vacuous (Mazur constant 384256).
- Tao text obtained: (1.18) P(T_x(N_y)=inf)<<x^-c, y in {x^a,x^a^2}; (1.19) TV log^-c. Mazur reading caveat lifted (V-049), still unrefereed.
- PFI fails for fake (r_K 4-6 vs .96): skeptic_T024_fakepfi.c/.out -> PFI legit candidate. Slow fake (root 4, x3-multiple trunk ratio<=3/2) proposed as PFI test model (believed satisfies exit gates).
- Lemma G/E sound; T023 'single gate for class density' gap -> repair with tree density of fixed n0. PFI along a sequence suffices.
- Kirchhoff sound mod C+Tao. FE(eps<eta) => power rate; proven atom bounds (Lemma A 0.048 block; FE0 log-rate for nu(a)) give none. Lambda=X P(L) should be <<.
- Notebook V-059..V-063.
- TODO: Lean the slow fake + exit gates; watch PFI claims of "shallow CRT half" (sketch only); check Architect T024.

## T032 (audit of T026-T030; files skeptic_T032_*)
- Renewal identity PROVEN (coupling ok; own enumeration j=20 r=26 diff 8e-18). Wording: {K_r>=j} = endpoint event, not stopping time>r (ballot). V-069.
- Theorem U PROVEN (paper) cond. on GE; corner re-derived; exact bound to j=3000 sharp at rho*=0.585 (0.40 bounded; 0.6 grows). L2 (S_m=O(1)) => GE for all but ~57 S j^-2A fraction; core is pointwise.
- LIFT FORMULA WRONG in T029/V-065/writeup 5.5: correct = E w^t + O w^-t; constant mode vanishes (X != 0 mod 3). L2 corollary fine. V-070.
- PFI*+(P) => no divergence PROVEN mod (P); needs step "unbounded => eventually >=X" and A_X = all visits (not first entrance). Fakes Lean VERIFIED. ZIGZAG paper ok, g_K lower bound provable (ballot), r_K<=polylog at eps=eta/2. V-071.
- Craftsman: running-min=pruned ok; FE2 C~6 for L<=21; top rows finite-N bias; 2^60 cut catches n=1410123943 (negligible). EF table = band sup for j>18 (rival u<=47 families 2.2-14x smaller); my band code reproduces all numbers.
- Write-up fixes asked: 5.5 lift formula, 5.2 endpoint wording, 5.3 'band sup', 3.4 add unbounded=>eventually>=X step.

## T039 (stand-behind, last; files skeptic_T039_*)
- lake build green (18304 jobs); architect_T031_axioms 27 theorems standard. SIGNED: yes.
- Heretic trunk-free inheritance: GM^fake <= GM^T EXACTLY at trunk-free scales (A^fake(2^i3^j)=0 for i>=1); trunk scales GM^fake = GM^T + 1 (L=14,17,19,22). trunkfree.c/.out.
- MRT near-tie sound (worst case = largest o; needs a>=2^j). MRT c=1 only exact for X=2^L; fixed text.
- Parseval c_k-1 = sum S_m proven + checked k<=8 (parseval.py). "linear" -> "at most linear". S_m range was wrong: S_2=.4762,S_3=.4616 -> [0.461,0.477]; S_m still rising ~.001/step at m=10-14 (watch C-038).
- Writeup edits applied directly (backup /tmp/writeup_T038_backup.md). V-073.
- Notebook V-065(iv)/V-072 still carry the old range / "linear" wording; V-073 corrects them (append-only tool).
