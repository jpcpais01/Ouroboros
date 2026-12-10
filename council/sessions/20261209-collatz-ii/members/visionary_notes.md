# VISIONARY private notes · session 20261209-collatz-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T008 (opening idea) — what I put on the table
- Frame: backward tree = 3-adic, friendly (Tao Syracuse measure mu, X=sum 3^{k-1}2^{-S_k}); forward = 2-adic, hostile.
  f_n(x)=3^n P(X=x mod 3^n); exact recursion f_n(x)=3 sum_{a: 2^a x=1 (3)} 2^-a f_{n-1}((2^a x-1)/3).
- PROVEN: Lemma f_n(Sy) >= (Sy/y)(3y/(3y+1)) f_{n-1}(y). Theorem: divergent orbit => g_* = liminf f_n vanishes on whole component,
  or g_*(y_j) >= e^{-1/3} y_j^{5/6} g_*(y_0)/y_0 at record times. Corollary: (P) g_*>0 at all integers 3∤x + (S) g_*=O(x^theta), theta<5/6 => no divergence.
- Twin: Biggins/Kahane-Peyriere cascade; E sum w log w = log(3/4) = Collatz drift; sim-dim log4/log3>1. 5x+1 -> singular.
- Green law (CHECKED, not proven): x d(Tr x) ~ kappa g(x), kappa=2/log(4/3). Class means 0.0002/0.9958/1.9977 (pred 0/1/2);
  pointwise corr 0.98 with f_23, median ratio 0.969 at n=25 (rising with n). Parity irrelevant.
- Data: max f_n at x=-1 grows 1.5^n exactly (alpha_min=log_3 2); min at integers <=1e5 ~0.05 stable to n=33; f_n(1) in [0.36,0.46] n<=35.
- Small x: Green law needs archimedean correction (real Syracuse sum xi not negligible): f_n(x)=sum_{y in D_n} (x-xi_y)/y exactly.

## Doubts / to do
- (P) is the crux (equivalent in strength to "fat trees"); is it strictly weaker than no-divergence? No: stronger. Need a quenched
  cascade nondegeneracy argument. Idea: Krasikov-Lagarias LP but for harmonic mass per generation.
- (S) should be provable: Frostman bound mu(ball level n) <= C 2^-n (L^q spectrum / tau(infinity)). Try a direct proof next turn.
- Does f_n(x) converge at integers, or oscillate (f_n(1) wiggles 0.36-0.42)? Theorem uses liminf so OK either way.
- Novelty: Wirsching 1998 (3-adic densities of predecessor sets), Applegate-Lagarias tree density; ask SCHOLAR.
- Cycles NOT covered (the lemma's product < 1 around positive cycles). Cycle half = arithmetic (Baker) half.
- Files: work/visionary_idea_{syrdensity.py,deep.c,green.c,greencmp.py,minmax.out,greendeep.out,pointwise.out,turn.md}; f15 in visionary_idea_f15.bin.

## T018 (my turn; files named visionary_T017_* because I expected T017 — Scholar took T017)
- PROVEN mod Tao Prop 1.14 (checked statement in arXiv PDF; uniform in n, 1<=m<=n): mu << Haar, ||f_m-g||_1 << m^-A, f_n->g a.e.
- PROVEN (elementary): g>0 a.e. on units (phi_a(P) subset P, phi_{a+2}=phi_a/4, x->4x ergodic odometer on each class).
- PROVEN unconditional: no L^2 density (diag sum 3*4^-a = 1 critical + cross pair a=1,b=3: psi_3=4psi_1+1 >0 by positivity).
  For q>=2: ||f_n||_q^q >= F(q)^n, F(q)=3^(q-1)/(2^q-1) (F(1)=F(2)=1). Mod Tao: ||f_n||^2 >= c n (Fatou).
- f_n(2x)=2f_n(x) for x=1 mod 3 (proven).
- CHECKED: L2 identity n<=15; L^q increments ratio ~F(q) (q=1.5,1.8,1.9 converge; 2.5 grows x1.13).
- BELIEVED: g in L^q iff q<2; ess inf g = 0 (min f_n ratio .94/level, minimisers end ...02221 near -2, dead branch psi_2 in 3Z_3); beta=1.
- Tao blog 25 Jan 2020: c_n = min_units P(Syrac(Z/3^n)=b) = 3^-n min f_n; c_{n1+n2-1}>=c_{n1}c_{n2}; beta=1 => preimages >> x^{1-o(1)}. ess inf g>0 <=> c_n >> 3^-n.
- Lean: lean/Ouroboros/Collatz/Measure.lean VERIFIED (collatz_l2_constant, collatz_l2_critical, sq_tsum_ge, lintegral_sq_eq_top_of_overlap). Not imported in Ouroboros.lean.
- Scholar T017: Mazur 2026 claims (P) arithmetic (positive lower density of predecessors, Lean). Pratiher Thm 5.5: 3^m pi_m not uniformly convergent.
## Next ideas
- L^q (q<2) upper bound: a 3-adic Shmerkin-type L^q dimension theorem? or entropy (KL) bound via Tao.
- Local positivity near integers: ess liminf g at x — use g(x)=sum branches with continuity at images? Try to prove g lower semicontinuous-ish at rationals.
- Green law (G) still unproven: Sultanow Thm 3 claims lower half averaged.

## T032 (my turn; restart-interrupted attempt "T029" reused: visits.c, pareto*.py, law.py kept under T029 names)
- UNIFYING IDEA: exponent 2 = second root of F(q)=E[W^{q-1}], W=3*2^-a (forward Cramer root s=1). Root 1 -> Green law kappa;
  root 2 -> g not in L2, Doob tP(M>=t), heights h*=2, Pareto-2 tail of w=y d(B y)/kappa, fat exponent 1/2 = extreme value of Y samples.
- PROVEN (paper, unconditional, V-033): spine lemma mu_n{f_n>=t} >= P(tau<=n)/2, P(tau<inf)>=1/(3t); int f min(f,T) >= ln(2T)/6. Skeptic audit pending.
- LEAN VERIFIED (V-032): work/visionary_T032_coalescence.lean: collision (sum d^2 small at sparse Y), Pareto tail, pair coalescence => gates => (N) => (P) no divergence.
- CHECKED: integer t^2#{w>t}/Y ~1.1-1.2 flat (t 8..256, j 14..24, X=2^31, /tmp/vis/V_X2e31_A2e25.bin may vanish; regen with visionary_T029_visits.c X A out);
  3-adic f15 Haar tail plateau ~1; ||f_n||^2 increments 0.47/level. Integer E[w^2]=15.6 vs ||f15||^2=8.2 (uncut tail).
- C-019 Pareto-2 law (integer + 3-adic weak L2). Open: 3-adic upper half (deterministic Kesten-Goldie; siblings correlated with spine).
- HOPE: L2 contraction of scale-transfer P_{Z->Y} on 3-adic-class-mean-zero functions -> collision bound. Asked Craftsman to test.
## Next
- Try proving 3-adic weak-L2 (mu{g>=t}<=C/t) via spine decomposition g(X)=W g(X')+siblings; maybe a second-moment/renewal on the spine.
- Lean the spine lemma at finite level? (needs optional stopping on Fin-valued words; heavy).

## T036 (stand-behind round on writeup.md, T034 draft)
- Stand behind WITH 10 corrections (turn file work/visionary_T036_turn.md): Abstract L2 "exactly on borderline" overstated (L^q q<2 believed, h*=2 conj);
  collision/Pareto not weaker than gates (Skeptic T035 calibration, endorsed); §3.2 "mu has no L^q density" wording; cn audit cell = Skeptic T023;
  C-019 range t=8..256, j=18..24, w=y d/kappa, untested at t~sqrt Y..Y; §10.2 "audit pending" stale -> audited T035, mu-form lower half;
  §5 roots wording; credits: Green law (T008) uncredited.
- Did not edit writeup.md. Next: check Architect applied these; 3-adic weak-L2 upper half remains my open problem.
