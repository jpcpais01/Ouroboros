# VISIONARY private notes · session 20261209-collatz

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T008 (opening idea) — what I put on the table
- Twin: T_F on F_2[[x]] (2->x, 3->1+x, no carries). Polys reach 1; rationals eventually periodic (deg p' <= max(deg p, deg q -1)). PROVEN.
- Psi = Q_F^{-1} o Q_Z isometric conjugacy; Psi(n) = sum x^{j_i}/(1+x)^{i+1} (substitution in Bernstein–Lagarias series). Psi(2m)=x Psi(m), Psi(3n+1)=(1+x)Psi(n)+1 (n odd). Psi(1)=1/(1+x+x^2), Psi(-1)=1.
- Periodicity conj <=> Psi(Q ∩ Z_2) ⊆ F_2(x). Cycles: same rho_v(X,Y) at (2,3) vs (x,1+x).
- CHECKED: Psi(n) = N/((1+x)^K (1+x+x^2)), period | 3*2^ceil(log2 K), preperiod = #even steps - 1 (n<3000). Script work/visionary_idea_psi.py (arg "shape").
- Conjecture V1: measure growth of residual maps of carry map Delta = Psi o delta^{-1} (finite-state => Collatz; expect not). Asked CRAFTSMAN.
- Magnetization gap (proven mod verification bound B): limsup k_m/m ∈ {1/2} ∪ [log_3 2 - 0.2/B, 1]. Collatz <=> freq -> 1/2 for all n.
- Side: F_2[x] twins of 5n+1/7n+1 (deg-2 g) are driftless; many cycles (29/393/3679). work/visionary_idea_f2x.py.
## Doubts / next
- Novelty of Psi-rationality reformulation: Scholar to check (Monks–Yazinski autoconjugacy, Hicks et al. 2008, Bernstein–Lagarias 1996).
- Danger: reformulation may be equivalent-by-definition with no leverage; leverage must come from an intrinsic description of Psi(Z_{>0}) or residual-complexity of Delta.
- Possible squeeze idea: KL x^0.84 vs dimension 0.95 of critical window — different objects; think before pushing.

## T010 (LINE C breakout) — done
- V1 KILLED (dead end recorded). N(m,inf) ~ 0.42*2^m (m=20), ratio->2. Proven: R_c(y)=(1+x)^{-k}Psi(T^m c+3^k y)+C_c; Psi_-(n)=Psi_+(-n) => counts differ by <=1 (sign-blind). Sign lives in input tail.
- NEW: V2 twin litmus for Line B. Twin Syracuse Fourier: closed form via Lucas, muhat_F(x^s)=E prod (-1)^{[(n-k) subset (s-S_k mod 2^B)]}.
  R_F(2^j): 1.7e-9 (128), 1.6e-12, 6.2e-16, 8.6e-20 (1024); quasi-poly exp(-0.45 log2^2 n). Z (Craftsman) rate .057 steady -> diverges after n~500.
  Mechanism: ord(x mod t^N) logarithmic (Frobenius) vs 2 primitive root mod 3^N.
  Proposed engine: Korobov (3-adic log makes 2^{-S} polynomial in q, S=r+2*3^h q) + Vinogradov MVT (BDG/Wooley).
- Asked CRAFTSMAN: R(n) to n=1000, check no resonance at 3^j. SCHOLAR: Korobov bound shortest T, random-times version.
## Next
- If Craftsman confirms Z exponential to n=1000: try to make Korobov step concrete on the randomizing window (degree ~N/h Weyl sum along renewal times).
- Check whether Tao's proof really runs in F_2[t] (would make V2(a) a theorem: twin n^{-A} sharp up to quasi-poly).
- Possibly prove the twin asymptotic via Lucas self-similarity (n <-> 2n transfer operator).
