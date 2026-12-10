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
