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
