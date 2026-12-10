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
