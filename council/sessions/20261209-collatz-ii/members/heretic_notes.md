# HERETIC private notes · session 20261209-collatz-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T004 (opening idea) — FAT BASINS / local-limit framing
- Idea: B={n: 1 not in Orb(n)} is fully invariant (backward-closed). Lemma (proven): (I) d(B)=0 + (II) every y≢0(3) has dbar Pred*(y)>0 => Collatz. Sharp form: kappa0/(2b) <= eps(b-1), eps(K)=upper log-dens{Col_min>K}, b=min B. Need eps(K)<kappa0/(2K) for K>2^68.
- Data (work/heretic_idea_basins.c, X=2e7,2e8, y<=1e5): kappa(y)=y d(Pred*(y)) stable (corr 0.9999996); min per dyadic block 0.31-0.55; 1% quantile ~0.5; minimizers y≡-2 mod 81; max class mean mod 3^j grows (3/2)^j (point y=-1).
- Exact tree identity Pred*(y)={y}⊔Pred*(2y)⊔1_{y≡2}Pred*((2y-1)/3); kappa=L kappa, L f(y)=f(2y)/2+(3/2)1_{y≡2}f((2y-1)/3) preserves Haar on Z_3.
- Open/next: (a) prove the L-harmonic density on Z_3^x is bounded below (Doeblin? 2 primitive root mod 3^j). Is it the same as Tao's Syracuse measure law? check relation precisely. (b) Ask Scholar: is Tao's eps(K) ~ (log K)^{-c}? Is positive density of Pred*(1) known open (Lagarias list)? Is the reduction folklore?
- Self-critique: the o(1/K) rate = point resolution; may be as hard as Collatz. Collatz does NOT imply (II); (II) is extra input. Don't oversell.
- 2^68 verified range is Barina 2020 (recall; Scholar confirm).
