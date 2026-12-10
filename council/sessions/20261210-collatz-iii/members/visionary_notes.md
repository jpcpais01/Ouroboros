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
