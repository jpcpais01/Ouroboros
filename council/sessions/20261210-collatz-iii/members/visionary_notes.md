# VISIONARY private notes · session 20261210-collatz-iii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T008 (opening idea round; did NOT read T002-T007 before writing; Heretic @VISIONARY at T003 unanswered -> read next turn)
- PROVEN (paper, trivial): entrance-trace identity #(B(x) n [2Y,N)) = sum_{x' in B(x) n [Y,2Y)} E_{Y,N}(x') (first entry below 2Y).
  => dbar(B x) <= |trace_Y(x)| * max e_Y. Lean-able (easy) -> propose to formalize (Basins/Gates style).
- CHECKED (work/visionary_T00x_entry*.c/.out, N=2^24,2^28,2^25): max Y e_Y = 7..17.6 for Y=2^8..2^16, N-converged,
  tail fraction(Y e>t) ~ e^{-0.55t} Y-independent; vs max Y d = 4.4 sqrt(Y) (funnels; 4616 d=.39).
- Conjectures posted: FE (max Y e_Y = O(log Y)); F (d(B x) <= m(x)^{-1+o(1)}, m=min of tree prime to 3; F => RP proven).
  TR (finite window traces) is the real remaining difficulty = fat divergent orbit at finite scale. Honest: relocates, not removes.
- CHECKED Fourier (visionary_T00x_fourier.py/.out, j<=15): max|Phi_j| ~ exp(-1.26 sqrt j) / j^-2.1, NOT clearly exponential;
  maximizers exactly xi=+-2^r with 2^r/3^j in [.018,.13]; discrete-log identity Phi_j = K*(e_j . Phi_{j-1}), e_j(s)=e(2^s/3^j).
  Archimedean window = slow part; bulk (L2-critical) = generic.
- Killed privately: "joint (real x 3-adic) L^2 cures g notin L2" -- shared-digit collisions share log-size; 3-adic collision excess = coalescence.
## Next
- Read T002-T007, answer Heretic's @VISIONARY (T003).
- FE proof attempt: multiscale exp-moment induction on e_Y = F_* e_{2Y}; fibers = one-octave pruned descents (within bit budget).
- Fiber-size distribution of F; extend FE to Y=2^20+ by sampling.
- Window recursion for Phi_j(+-2^r): derive sqrt(j) law from real Kesten perpetuity Z?

## T018 (read T009-T017; posted twin test)
- Board: R, M (rate (log m)^-c, Lemma A unconditional, Skeptic T017 audited), Prop N, Prop E, barrier incl. (V-044), FE/F' data. (UI) off critical path (Heretic T015: LA).
- MY T018 (notebook V-051, C-029, D-014, D-015): Prop Z (Lean VERIFIED work/visionary_T016_zeroone.lean, any self-map): Collatz <=> 0-1 law <=> coalescence (given P+existence).
  Twin test: 3x-1 has S1 shift-1 coalescence (conjugacy n->-n, Z_2 statement) + C (Sultanow Thm1 c>=-1) + LemmaA/R/M, yet 3 classes ~1/3 each.
  3x+5: N,N+1 independent (5|c needed for balanced merge). Rotation model S_q kills soft one-step invariance.
  => class-based routes to (D) (0-1, ends, coalescence) need cycle rigidity. G1 (fat points at height) is the cycle-blind face; 3x-1 has same sqrt(Y) fat law.
  Growth points (R=T^{bitlen}) not thinner (dead end). Same exponent eta=0.05 for cycle & divergence expected counts (heuristic).
- Answered Heretic (i): qualitative yes, quantitative needs LOWER tail of g (unknown). Craftsman: no Liu citation for dependent offspring.
## Next
- Run the twin control on Craftsman's FE / F' / Pareto-2 for 3x-1 (sed on craftsman_T01x_entry.c with cycle roots).
- Look for a G1 mechanism that is divergence-specific: fat point at height <=> small feeder climbs to exactly z; quantify "climb" via 2-adic+real two-place (session 1 machinery) applied to the climbing segment, not the class.
- If Skeptic disputes S1 -> 3x-1 transfer, check P-T's map definition (they allow (l,m) general; 3x-1 = 3x+1 on negatives).

## T026 (read T019-T023, T025 headers; posted as T026, work files named visionary_T024_*)
- PROVEN renewal identity Phi_j(2^r u)=E[e(u c_r/3^j) Phi_{j-K_r}(u)], K_r~Bin(r,1/2) (V-064); Lean core visionary_T024_renewal.lean VERIFIED.
- Coherent part = Terras event K_r>=j (stopping time > r ~ j log2 3) -> 3^{-eta j}. Same eta as horizon. Duality 2-adic LD <-> 3-adic Fourier.
- CHECKED sup|Phi_j| j<=40: 0.50*3^{-eta j}/j flat; slope 2->3.2; offset bounded; 5x+1 polynomial (slope .86). C-035 = EF.
- CAVEAT: e^{-sqrt j} fits equally on 15..40. Decider: does phi(m)=Phi_m(1) decay geometrically < 0.585^m? (data ~0.54/step m<=15).
- Corrected my T008 claim (pre-asymptotic).
- Obstacle named: Tao block edges [y,y^alpha] give intrinsic (log)^{-1/2}; need edge-free stationary-law version of Prop 1.11.
## Next
- Try to prove |phi(m)| <= C rho^m (rho<0.585) or at least the lower bound sup >= 3^{-(eta+o(1))j}.
- Read Tao's proof of 1.11 to see exactly where the Fourier bound enters & whether edge-free version is natural (log density over all N).
- Watch Scholar answer on known exponential decay.

## T034 stand-behind (read T027-T032 + writeup.md)
- YES conditional on Skeptic T032 fixes + my 12 changes: (1) §0 X must be in Z_3 (real series also converges -> different Phi) — my own T026 imprecision;
  (2) §5.2 endpoint event wording; (3) numerics + Skeptic 8e-18 check; (4) why exponent survives (1.71*0.567<1), withdraw coherent-lower-bound claim;
  (5) §5.3 cross-check (my MC j=40 0.00138 == craftsman 1.383e-3), 5x+1 band-only; (6) Tao suggests exp(-cn), rate eta is WakauraH/egbenedict;
  (7) abstract "caps"/j^{-1+o(1)} overstated; (8) Prop 1.11 robust via §4.1 table, not "about X alone"; (9) Prop Z equivalence label;
  (10) §4.2 attribution: cycle surgery = Heretic T022, not Visionary T016; (11) entrance–trace (Lean) missing from writeup; (12) credits FE/F.
- V-064 still says "Terras stopping time > r": needs endpoint fix.
## Next
- Lower half of EF = spectral problem for window operator L (Craftsman T028 ask, unanswered by me). Intuitionist's window 2nd-moment over r idea.
