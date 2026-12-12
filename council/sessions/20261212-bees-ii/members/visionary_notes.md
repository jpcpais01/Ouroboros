# VISIONARY private notes · session 20261212-bees-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T007 (opening idea) notes
- Key finding: forward chain (F_s,M_s) from one source is an exact Binomial Markov chain; T_MRCA = 1/((1+r)N)-quantile of one-source cover time (independent-sources heuristic) reproduces exact pedigree MRCA to 0.05 (N=1e2..1e5) and IAP to 0.3-0.7 low. Scripts work/visionary_T002_{chain,tail,iap}.py, .out.
- Conjecture C-A: T_MRCA = log_phi N + log_phi ln ln N + O(1) (coupon collector N ln N / W_max, W_max ~ lnN/lnlnN). Chain offsets 1.62..2.4 (1e3..1e8) fit lnln; 1e10+ values noisy (importance sampler tilt only gen 1, L<=40; N=1e18 run broke).
- Closed form: u_F(s)=u_F(0)^{F_{s+1}} u_M(0)^{F_s} (log-linear!). Lean candidate.
- Proof plan: upper bound by pigeonhole (sum_a|F_l(a)| = sum_y|A_t(y)|) + independent bridge (disjoint pointer layers) + mean-field; lower bound via supermartingale V_s + Poisson convex-order domination + exp tail of W. Open doubt: multi-step icx domination (nonlinearity).
- Twins to verify (Scholar): Pittel 1987 rumour, Karp et al 2000, Frieze-Grimmett 1985, Fernholz-Ramachandran 2007, Chung-Lu 2001, Bollobas-Chung 1988 (all from memory, unopened).
- TODO next turn: better importance sampler (tilt each generation), lattice-corrected offset fit lnlnln vs lnln; distribution test of T_MRCA at N=1e3.

## T023 stand-behind (appended as T025)
- Verdict: stand behind Lean rows; 3 label changes requested (IAP row -> paper sketch; upper window/section 9 c1 wording, A2 repair unwritten; section 4.3 "certified" -> "checked"). Work file work/visionary_T023_turn.md.
