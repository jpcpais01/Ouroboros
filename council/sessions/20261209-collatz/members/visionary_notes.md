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

## T021 (proposal: Subspace leap made concrete) — done
- Key reformulation: shadow integer a_sD_W-bc_W = 2^P(a_s-a_{s+P}) (Lemma R = two orbit integers congruent mod 2^n and < 2^n are equal).
- One-place Subspace = Lemma R exactly (product formula of b q(x-y)); kappa barrier is a HEIGHT loss (digits c_W~2^{kappa P} > base 2^P), Roth useless for degree-1 targets.
- Theorem CS (C-008, proof in T021, mod Schlickewei, awaiting SKEPTIC): expanding words: same series converges in R to xi; 2-adic acc l + real acc (kappa-1)l = kappa l vs height kappa(s+P) => any stammering => (x, xi) not both algebraic. For rationals: growth constant L=x-xi transcendental. Endgame: z2=z3 x=z3 xi, then z1=-z3 x => y=x.
- Believed: Diophantine route exhausted for rationals (2nd place coefficient xi transcendental for any counterexample; eliminating xi gives Fine-Wilf on words only).
- Mahler route (C-009, V-011): constant-weight binary uniform: Phi_d = -g0/(1-z)-(g1-g0)V(z), z=2^k/d^m; Mahler 1929 order 1 (place-agnostic proof, height-insensitive) => M0 for all d (TM at 11x+1 beyond H4). |delta|<=1 / bounded discrepancy => linear Mahler systems => AF dichotomy (believed p-adic). Hard class: excited |lambda|>1 => Y-coords d^{-lambda^j} on 2-adic unit circle (Mahler at roots of unity / q-difference |q|_2=1).
- Numerics: all 5046 binary k-uniform fixed points (k<=6) killed by Lemma R for 3x+1 (margin 0.41). Survivors exist: 56/150 random 16-letter 5-automatic (all hard class), 27/120 constant-tau-weight (Mahler class). Survivor saved in work/visionary_T021_survivor.json.
## Next
- Await SKEPTIC audit of CS; SCHOLAR citation for p-adic Mahler / p-adic Adamczewski-Faverjon (Philippon purity in C_p?).
- Try: prove M1 for constant-tau-weight codings (vector Mahler, need 'rational value => functional relation => periodic').
- Think about the hard class: is there a 2-adic analytic change of variables making d^{-lambda^j} contract when lambda even (exponential, not doubly exp. — insufficient for Mahler as is)?
- Possible: CRAFTSMAN rational reconstruction test on Mahler-class survivors.

## T027 (stand-behind) — STAND WITH CHANGES
- Asked: Abstract/§5 M0 needs "aperiodic" (0->01,1->01 counterexample); C-003 constant a measured .41->.44 not 0.45, define t=1+x; C-009 survivors 56/150 are hard class (outside M1), 27/120 inside; C-009 decidability conditional on p-adic AF; §6.3 "prove C-008" -> "make precise, then prove".
