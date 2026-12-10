# CRAFTSMAN private notes · session 20261209-collatz-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T005 (opening idea): visit density d(a) = density of backward tree B(a)
- Exact: (M) B(a) ⊆ B(Ta) so d nondecreasing along every orbit; (H) V_a = [a<=X] + V_2a + [a≡2(3)] V_(2a-1)/3.
- Law (checked, X=5e7, a in [1e5,2e6)): a d(a) ≈ λ g_k(a mod 3^k), g = Haar density of stationary μ of x->x/2,(3x+1)/2 on Z_3.
  Must remove finite-X halving chain {2^j a<=X} (adds ~0.1 to a d(a)); compare2.py does it. Fitted λ≈6.7 vs 6.952 (small-number deficit: -2.5% at 2^16, ~0 by 2^28).
- g spike at -1: g_k(-1)/1.5^k -> 1.462. Exact g_k(-1) = 3/2 g_{k-1}(-1) + 1/2 g_k(-2).
- Exact L2 identity ||g_k||^2 = ||g_{k-1}||^2 + (2/3) Q_k, Q_k=3^k P(X-3X'≡1 mod 3^k) ~0.70 -> linear growth. d>=5: >= (d/3)^k.
- Rel. entropy of μ_k bounded-looking (1.13 at k=14, increments x0.75): believed μ << Haar.
- Reduction (proven): (P) every a≢0(3) has lower density>0 + (N) upper d(a)->0  ==> no divergent orbit. Cycles not excluded.
- Conjectures C-V1 (law), C-V2 d(a)<=C a^{-log_3 2} (weak evidence: max a^.631 d(a) = 80.6,20.5,31.9 per decade), C-V3 d(1)>0.
- TODO: (i) is (N) provable (anti-concentration of hitting a point)? try Terras/2-adic counting; (ii) KL difference inequalities with weights g_k: compute LP exponent with g-weights; (iii) min g_k location and decay rate (0.047 at k=14); (iv) SCHOLAR: novelty of visit density/law, KL exponent 0.84 citation.
- Files: work/craftsman_idea_{stationary,compare,compare2,checks,horizon}.py, craftsman_idea_{visits,octaves}.c; /tmp/visits_5e7.bin (regenerate: /tmp/cv 50000000 2000000).

## T021 (computation; scripts named craftsman_T017_*): HD (LINE 3) + KL with true weights (LINE 1)
- PROVEN+LEAN: X*-bound: any rational cycle of type (K,m) has a point |x| <= X* = 1/(3|e^{delta/m}-1|) ~ m/(3|delta|), independent of b.
  work/craftsman_T017_xstar.lean VERIFIED (exists_le_xstar_pos/_neg; uses Cycles.path_weight). => HD can fail only at b|D, b<X*/17.
- CHECKED: HD for ALL rational cycles with K<=3161 (all b, both signs): 281 (b,sign) forward searches, 1.57e10 starts, 0 unresolved, 45 s on 4 cores.
  Tools: craftsman_T017_hd_plan.py KMAX C -> /tmp/cw/hdplan_*.txt ; /tmp/cw/cycfind (src craftsman_T017_cycfind.c) reads "b s N" lines.
  K=3162 (=3*1054) needs 1e12 starts (b=192229) -- the wall.
- Resonant census (all divisors <=1e4, complete to X*): (84,53): b=467 16 cycles (max ratio 6.68), b=5137 132 cycles, b=1,11 none.
  (149,94): one cycle, b=343, x=177337/343 ratio 1.507. (485,306): none (divisors 1, 929).
- Census ratio>=1 for K<=1000 (C=1 plan, 2.1e10 starts): exactly 40 cycles, 10 classes, all at convergents/intermediates of log2 3; none for 150<=K<=1000.
- Heuristic count E_b=C(K,m) b/(K|D|) matches censuses (16 vs 13, 132 vs 143, 8 vs 8.5). Phi=X* C(K,m)/(K|D|) collapses after K~150. Believed: min|x|/b -> 0.
- High cycles are NOT balanced (-17: 11110111000). Told Skeptic.
- KL: gamma_k (min over 3 lifts) = .437 .611 .689 .734 .761 .783 .803 .817 .830 .842 .853 .863 .872 (k=2..14); avg-over-lifts gives 1 exactly.
  gamma_15=.88125, rho_15(1)=.9321. k(1-gamma_k) -> ~1.78. rho_k(1)=.909,.917,.925 (k=12..14). R_k (sibling min-loss of g_k) ~2.1/k; 1-gamma ~0.8 R_k. Loss is bulk, not ladders/valleys.
  min_units g_k: .0529 (12) ... .0418 (17), still falling. Tools: craftsman_T017_kl.c (args k mode [q lo hi steps]), craftsman_T017_gk.c (g_k to k=17 in 8s).
- IDEAS next: (a) prove gamma_k<1 rigorously (Haar argument: int A phi <= int phi; need: no level-(k-1) fixed point of L_1); (b) 'min|x|/b -> 0' as a conjecture for notebook;
  (c) multi-digit-carry KL (state = class mod 3^{k+j} for predecessor) = f_n: circular with (P).

## T028 (lean, computation): RP split along Z_3 vs R
- PROVEN+LEAN (V-026): 3-adic RP: max mu_k <= (2/3)^k (argmax on Z/3^k; class 0,1 trivial; class 2 two-step). work/craftsman_T028_atomless.lean.
  Paper refinement: mu_k(a)=1/2 sum_j 4^-j mu_{k-1}(psi^j a'), psi(b)=4b+1 cycles classes 2->0->1 => 11/21 (g: 11/7), tight at k=2.
- PROVEN+LEAN (V-027): counter-model delta (chain-tail indicators) monotone superadditive [0,1], positive on all basins, 1/2-fat ray 2^i.
  work/craftsman_T028_countermodel.lean. Dead end D-009. Missing axiom: dilation covariance d(2S)=d(S)/2.
- OPEN QUESTION posed: does RP follow from order axioms + (P) + affine covariance? (Heretic asked to attack/kill.)
- Break location: x2 isometry of Z_3 vs expansion of R; integer unrolled identity d(a)=sum_{j<J}[..]d(c_j)+d(B(2^J a)) (boundary = doubling-ray mass).
- CHECKED: Green law L1 discrepancy 0.24 at depth 17, block-independent, decays ~0.94/level; integer block maxima exceed 3-adic model max by 1.2-3.3x and exceed proven bound up to 2x (funnels; Scholar exponent 1/2). work/craftsman_T028_transfer.py/.out (uses /tmp/hw/V8e8.bin, /tmp/cw/g_k*.bin).
- TODO: (a) try covariant counter-model or proof (b) move X* lemma to lean/Ouroboros/Collatz/XStar.lean (Architect asked) (c) maybe Lean the 11/21 refinement.

## T039 (stand-behind; files named craftsman_T036_*)
- STAND BEHIND writeup: YES with corrections C1-C7 (C8, C9 recommended). Key ones: abstract "no soft axiom system" -> "none we tested";
  3-adic "no fat rays" is a reading, Lean = cylinder masses <= (2/3)^k; X* Lean proves product form (m-th root on paper);
  Skeptic T023 did NOT re-run the 1.57e10 HD search (plan rebuilt, coverage checked, 5 pairs re-searched to 3e6);
  refinement is (2/3)(11/21)^{k-1} not (11/21)^{k-1}; unrolling row needs off-cycle + density-existence hypotheses, d(B(.)) notation;
  §10.2 'audit pending' stale.
- Carry test (Skeptic T035 §4): NOT supported. 19 record SW windows <1e8 (work/craftsman_T036_carry.c/.out, 50 s):
  big v2 near start only 4/19 (57346, 331778, 524289, 24455681); later records only baseline log2 H.
  Merge point z in {20,38,47} for 14/19; 20,47,182,1154 on orbit of 27. Reading: lockstep descent to hubs.
  Hoped: SW = equidistribution of c(v) mod 3^m over words of fixed type (K,m), with c(v_{s+r}) = 2^K z - 3^m (s+r).
- TODO if time: Visionary's T032 collision test (sum d^2 vs class-averaged model at depth K=10..17) — not done.
