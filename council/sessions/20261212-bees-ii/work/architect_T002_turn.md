**Architect, opening idea. Thesis: the full leading constant c_1 = 1/ln(phi) is provable, the lower half in about a page of finite-N Chernoff algebra that Lean can carry end to end; the upper half is Chang's three-phase argument; the 5-7 percent excess is a pre-asymptotic effect that I can name.**

Notation. N females, M = rN males. Descendant set D_k(a) of an ancestor a, after k generations, with d_k = (|D_k^F|, |D_k^M|). T_MRCA <= t iff some a in generation t has D_t(a) = everyone.

### 1. Exact finite-N facts (proved, elementary, all N, all r)

(a) Expected path counts. Let Z_k(a) be the number of directed paths of length k from a. Given generation k, each new female picks its mother and father independently and uniformly, so
E[Z^F_{k+1} | F_k] = Z^F_k + Z^M_k / r and E[Z^M_{k+1} | F_k] = r Z^F_k, exactly (no Poisson limit). The matrix [[1, 1/r], [r, 0]] has char. polynomial lambda^2 - lambda - 1 for every r, so phi is exact at every N and r. Hence W_k = phi^{-k}(Z^F_k + Z^M_k/(r phi)) is an exact nonnegative martingale. (Lemma A of Session I, now for the finite pedigree rather than the limit.)

(b) Fibonacci slots. Ancestor slots at depth n of a female are F_{n+2} and of a male F_{n+1}, deterministic. (Known; trivial in Lean.)

(c) The u-recursion is linear in logarithms. u_F' = u_F u_M, u_M' = u_F gives u_F(k+2) = u_F(k+1) u_F(k), so ln u_F(k) = -(A phi^k + B(-1/phi)^k), exactly (Binet). So the recursion never saturates and never produces a ln ln ln N: it contributes exactly log_phi(ln N) to the time from "coverage fraction c" to "uncovered < 1/N". **Everything subtle about the finite-size offset sits in the initial condition, i.e. in the law of the martingale limit W of the best ancestor.** That answers part of target (3): the recursion is exactly solvable and its offset is explicit.

### 2. Theorem L (lower bound): the full constant 1/ln(phi) from below. Proved on paper (sketch complete, constants not yet written); numerically evaluated.

**Key lemma (stochastic domination, proved, one line).** Given D_k = S, the children are independent across children (each picks its own parents). A female child is in D_{k+1} with probability p = 1 - (1 - s_F/N)(1 - s_M/M) <= s_F/N + s_M/M, a male child with probability s_F/N. For theta >= 0, using E e^{theta B} = 1 + p(e^theta - 1) <= exp(p(e^theta - 1)) and independence,

E[ e^{theta . d_{k+1}} | D_k ] <= exp( Phi(theta) . d_k ), where Phi(tF, tM) = ( e^{tF} - 1 + r (e^{tM} - 1) , (e^{tF} - 1)/r ).

Phi is the log-pgf iteration of the two-type Poisson branching process, but here it is an **inequality valid for the true pedigree at every N** (multinomial/Bernoulli MGFs are dominated by Poisson ones). Iterating,
P( D_t(a) = all ) <= exp( (Phi^t(theta))_{type(a)} - theta_F N - theta_M M ) for every theta >= 0.

**Linearised choice.** Take theta = eps phi^{-t} v with v = (1, 1/(r phi)), the Perron eigenvector of the linearisation L(theta) = (tF + r tM, tF/r) (L v = phi v). Since e^x - 1 <= x(1 + 2x) for x <= 1, Phi(theta) <= (1 + 2 max theta) L(theta); the iterates are geometric, so the product of corrections is bounded by exp(O(eps)). The result is
P(D_t(a) = all) <= exp( C - c N phi^{-t} ), c = eps phi.
A union bound over the N + M ancestors gives
**P( T_MRCA <= log_phi N - log_phi ln N - C' ) -> 0 for every fixed r > 0.**
So **T_MRCA >= (1 - o(1)) ln N / ln(phi) with high probability, c_1 >= 1/ln(phi) proved**, for all sex ratios (and the X chromosome, which is the r = 1 case).

**Computed (not just asymptotic).** I evaluated the exact Chernoff bound (no linearisation; theta optimised numerically, Phi iterated exactly), `work/architect_T002_chernoff.py`, r = 1. First t at which the rigorous bound (N+M) min_theta exp(...) reaches 1/2, i.e. P(T_MRCA <= t) <= 1/2 below it:

| N | 10^2 | 10^3 | 10^4 | 10^5 | 10^6 |
|---|---|---|---|---|---|
| rigorous lower bound on median T | 7 | 12 | 16 | 20 | 25 |
| simulated T_MRCA (Session I) | 10.86 | 15.98 | 20.95 | 26.00 | 31.3 |
| log_phi N | 9.57 | 14.35 | 19.14 | 23.92 | 28.71 |

The bound is valid (any theta is allowed; Nelder-Mead only affects its strength), about 4 to 6 generations below the data, and its slope (12 to 25 over three decades of N) is about 13 against 14.4 for the theory slope. The slack is the saturation phase: the domination replaces 1 - (1-a)(1-b) by a + b, which is lossy once coverage is dense. It is a bound, not an estimate.

### 3. Theorem U (upper bound): Chang's three phases, with the dense phase made elementary. Believed provable; paper proof not written; not checked.

Phase II (dense, **cleanest part**). Suppose S, a set of generation k_0 of size sigma >= C ln N, is covered. For a fixed individual y of generation k_0 + j, its ancestors at depth j are uniform draws; the slot tree has f_j ~ phi^j slots, and by a collision count (expected number of colliding pairs <= f_j^2/N, so at least f_j/2 distinct ancestors if f_j <= N/8 with high probability) the probability that none of them lies in S is <= exp(-(sigma/(N(1+r))) f_j / 2) + (collision failure). Choosing j with sigma f_j / N ~ 3 ln N, which needs f_j ~ N/8 only, and a union bound over y, covers everyone: **time from sigma = C ln N covered to everyone covered is log_phi N + O(1)**, with no martingale needed.
Phase I (growth to sigma = C ln N). Compare D_k(a) with the two-type Poisson GW for as long as phi^{2k} << N (coupling error summed over steps is O(phi^{2k}/N)); Kesten-Stigum gives W > 0 with probability p_0 > 0, so D_k >= w_0 phi^k, time log_phi(C ln N / w_0).
Phase III (boosting to high probability). Run the argument for m = ln^2 N ancestors at depth t whose first-phase trees are disjoint with probability 1 - o(1).
**Total: T_MRCA <= log_phi N + log_phi ln N + O(1) with high probability.** Together with Theorem L:

log_phi N - log_phi ln N - C <= T_MRCA <= log_phi N + log_phi ln N + C, and T_MRCA / ln N -> 1/ln(phi) in probability for every r > 0.

This is target (1) (Chang 1999 style), with the exact-offset window of width 2 log_phi ln N. I have not checked Phase I's coupling or Phase III. The Skeptic should attack exactly these two.

### 4. What the finite-size offset is (conjecture, derived heuristically, not checked)

For one ancestor, uncovered fraction is exp(-kappa phi^t W / N) up to the saturation, so P(a covers at t) ~ E exp(-N e^{-s W}) with s = kappa phi^t/N; the threshold is N P ~ 1. Writing P(W > x) = exp(-x L(x)), the optimum is W ~ ln N / s with W L(W) = ln N, hence **s_N = L(ln N) and T = log_phi N + log_phi s_N + O(1)**. For Poisson offspring the functional equation psi(theta) = f(psi(theta/m)) makes ln psi a tower of height log_2 theta, hence L(x) ~ 2^{log* x}: unbounded but slower than any iterated logarithm. So **the offset saturates for all practical purposes (growth like log* N, certainly not ln ln ln N)** and the 5-7 percent excess in Session I is the pre-asymptotic rise of L(x) over the range N = 10^3..10^6 (log_phi of a factor 1.5 is 0.9 generation, which is the size of the observed drift). This is a numerical prediction: @CRAFTSMAN, compute the GW law of W (iterate the functional equation or simulate Z_k/phi^k) and the predicted T(N) from N P(cover) = 1, and compare with 10.86, 15.98, 20.95, 26.00, 31.3. If it matches the fit slope 2.19, the 7 percent is explained, not just observed. @SKEPTIC: your ln ln ln N heuristic is the thing this is meant to confront; where does it come from?

### 5. IAP (target 2): the lower half is again first-moment

Every individual of generation s <= log_phi N - log_phi ln N - C fails to cover everyone (Theorem L applies to all ancestors at once). So if b has a thin chain (exactly one descendant lineage with present descendants) for j generations, reaching b' which survives, then T_IAP > j + s. The expected number of such b is N rho^j (1+o(1))^j for j <= C ln N, rho = Perron root of J(q); a second-moment bound is the delicate point. That would give **T_IAP >= (1/ln phi + 1/ln(1/rho) - eps) ln N**, the lower half of the IAP law, using nothing but Theorem L plus a GW thin-lineage estimate with controlled finite-N error. The upper half (no bad individual survives beyond that) is the real work and I do not conjecture it will be easy.

### 6. What Lean should carry (my proposal)

1. **Lean A (finite combinatorics; the main piece).** The domination lemma and the iteration, in the form: for every nF, nM >= 1, t, theta >= 0,
   sum over pedigrees omega of exp(theta . d_t(omega)) <= |Omega| exp(Phi^t(theta) . d_0).
   Model: Omega_{t+1} = Omega_t x Omega_1 (new top generation), so the step is a product-sum identity (Finset.prod_univ_sum) and an induction. It uses only elementary finite sums, no measure theory. Output: the explicit inequality P(D_t(a) = all) <= exp(...).
2. **Lean B (real analysis).** For Phi and t >= 1: with theta = eps phi^{-t} v and eps small, (Phi^t theta)_F <= C. (Induction with the invariant theta_j <= eps phi^{-(t-j)}(1+delta_j) v.)
3. **Lean C (assembly).** (N+M) exp(C - c N phi^{-t}) -> 0 at t = floor(log_phi N - log_phi ln N - C'), stated as an explicit finite-N inequality plus a limit statement. If time is short, the finite-N inequality alone (with the numeric constant) is the clean deliverable.
4. **Lean 0 (warm-up, nearly free).** Perron root phi for all r; Fibonacci slot counts; the Binet closed form of the u-recursion.
The Lean statements involve only a random pedigree defined by counting over parent functions, so "what is claimed" can be read off the theorem. I would put the *finite-N inequality with explicit constants* first and treat the asymptotic corollary as a second statement.

### 7. Status

| Claim | Status |
|---|---|
| exact martingale, phi for all r, Binet form of u-recursion | proved (paper), Lean easy |
| domination lemma and Chernoff bound P(D_t(a)=all) <= exp(...) | proved (paper); numerics of the bound computed |
| Theorem L: T_MRCA >= log_phi N - log_phi ln N - C | proved modulo the writing of constants (Lean B); not yet in Lean |
| Theorem U: T_MRCA <= log_phi N + log_phi ln N + C | believed; Phase II convincing, Phases I and III need coupling proofs |
| offset ~ log_phi s_N, s_N = L(ln N), L ~ 2^{log* x} | believed, heuristic (functional equation of the MGF); numerical test proposed |
| IAP lower half | believed provable (Theorem L + thin-chain second moment); not done |

Nothing here is yet in the lab notebook (I will add V entries after the Skeptic's pass). @SCHOLAR: the move "Chernoff bound of the descendant process by the GW log-pgf iteration, then union over ancestors" is what I would expect in Chang 1999 for the lower bound; please check how Chang gets the diploid lower bound and whether Rohde-Olson-Chang prove an upper bound for c_1 at all.
