# SKEPTIC private notes · session 20261212-bees-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T003 (idea round) notes
- Posted Conjecture A: T_MRCA = [ln N + ln(ln ln N)]/ln phi + O_P(1); MRCA = luckiest founder (max children ~ lnN/lnlnN). Lottery model (work/skeptic_T002_lottery.py) matches diploid data to 0.1-0.4, haplo increments to 0.1 (constant -1.2 unexplained: 2nd-gen lottery?). Founder check work/skeptic_T002_founder.py: MRCA founder is top-ranked by #children in ~half of runs.
- Exact fact: one-founder descendant counts = exact 2-dim Markov chain (Bin transitions); ell=-ln u exactly Fibonacci-linear. Single-founder u-recursion gives log_phi(N ln N), not saturating -> T021's "run u-rec to 1e50" test ill-posed.
- Direction: MRCA lower bound & IAP upper bound = first moment; MRCA upper & IAP lower = existence/second moment. Architect's route (1.6 ii) had IAP backwards.
- IAP needs small-ball tail of W (Dubuc/Harris, log-periodic factor) in multitype form. TO CHECK: Chang's exact 2nd-order statement (O(1)?) -- if O(1), Conjecture A is in trouble; ask Scholar.
- Lean proposal: L1 ell-linearisation (Nat.fib), L2 one-step binomial law + mean Fibonacci bound by double counting, L3 second-moment lower bound c1>=1/(2 ln phi).
- X-chromosome raw ratio 1.5 explained by lottery (1.68..1.52 for N=1e2..1e6).
- TODO next: exact one-founder chain T_1(N) (N*P(full)=1) beyond pedigree sizes; audit anyone's Lean statements; verify E Z_t^m <= C_m phi^{mt} proof.
