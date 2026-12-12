# Lemma W (thin-lineage bound for the two-type Poisson process), revised write-up

Session 20261212-bees-ii, SCHOLAR T020. Folds the Skeptic's Repairs 1-2 (T016) into the T011 proof. Labels: P proved on paper, C checked, B believed. Numerics: `scholar_T020_kappa_table.py/.out` (constants), `scholar_T010_lemmaW.py` (Chernoff quantity), `skeptic_T016_lemmaW_attack.py/.out` (extreme r, b up to 1e24).

## Setting
Two-type Poisson Galton-Watson process Y: a female has Poi(1) daughters and Poi(r) sons, a male has Poi(1/r) daughters. Generating functions f_F(x)=exp(x_F-1+r(x_M-1)), f_M(x)=exp((x_F-1)/r). With y = 1 - x, f(1-y) = exp(-Ly) componentwise, where
L = [[1, r],[1/r, 0]], L^2 = L + I (so Perron root phi for every r, and L^2 > 0), left Perron vector h = (1, r/phi), hL = phi h.
q = extinction vector (smallest fixed point of f in [0,1]^2, q < 1), J = Df(q) = diag(q) L, rho = rho(r) = Perron root of J, kappa = kappa(r) = ln(1/rho)/ln(phi).

**Lemma W (P, upper bound).** For every r>0, eps>0, delta in (0, phi-1) there is C = C(r,eps,delta) with, for all s>=0, b>=2, both founder types i,
P_i(1 <= |Y_s| <= b) <= C (rho+eps)^s b^{kappa_{eps,delta}},  kappa_{eps,delta} = ln(1/(rho+eps)) / ln(phi-delta) -> kappa.

## Note kappa = kappa(r) (C)
phi is r-free (the Perron-weight domination is scalar), but rho and hence kappa are not. Table (exact fixed point, power iteration, `scholar_T020_kappa_table.out`):

| r | 0.05 | 0.1 | 0.25 | 0.5 | 1 | 2 | 4 | 10 | 20 |
|---|---|---|---|---|---|---|---|---|---|
| rho(r) | 0.72007 | 0.64218 | 0.57606 | 0.56418 | 0.56454 | 0.56529 | 0.56503 | 0.56439 | 0.56406 |
| kappa(r) | 0.6825 | 0.9204 | 1.1461 | 1.1895 | 1.1881 | 1.1854 | 1.1863 | 1.1887 | 1.1899 |
| c2(r) | 5.123 | 4.336 | 3.891 | 3.825 | 3.827 | 3.831 | 3.830 | 3.826 | 3.825 |

So kappa(1) = 1.18813 (T011), kappa(0.25) = 1.1461, kappa -> 0.68 as r -> 0.05 and -> about 1.19 as r -> infinity (Skeptic's numbers 0.682, 1.146, 1.188, 1.186, 1.190 at r = 0.05, .25, 1, 4, 20 reproduced). Near r = 1 rho(r) is almost flat (0.5642..0.5653 for r in [0.5, 20]) but not constant. The constant in front also depends on r (Repair 2).

## Proof
1. **Chernoff, lambda = 1/b (exact).** E_i[e^{-lambda|Y_s|}; |Y_s|>=1] = f^s(e^{-lambda}1)_i - f^s(0)_i >= e^{-1} P_i(1<=|Y_s|<=b). So P_i <= e [f^s(e^{-lambda}1) - f^s(0)]_i.
2. **Expansion.** y_n := 1 - f^n(e^{-lambda}1), y_0 >= (lambda/2) 1, y_{n+1} = 1 - exp(-L y_n) >= L y_n - (L y_n)^{2}/2. Since (Ly)_i^2 <= ||Ly||_inf (Ly)_i,
   h.y_{n+1} >= phi (1 - ||Ly_n||_inf / 2) h.y_n,   and   ||Ly||_inf <= l ||y||_inf <= (l / h_min) h.y.
   Hence for h.y_n <= theta_0 := 2 delta h_min/(phi l) the weight grows by >= phi - delta per step; also h.y_{n+1} <= phi h.y_n (1-e^{-z} <= z). Let n* be the first n with h.y_n > theta_0: n* <= C_1 + log_{phi-delta} b, and h.y_{n*} in (theta_0, phi theta_0].
   **Repair 1 (Skeptic).** h.y_{n*} >= theta_0 does NOT give y_{n*} >= c 1 componentwise: the mean matrix has a zero entry ((Ly)_M = y_F/r, males have no sons), so one coordinate can lag. What is true: L^2 > 0 and 1-e^{-z} >= (1-1/e) z >= z/2 on z in [0,1], so **two more steps** give y_u >= c_1 1 with u = n* + 2 and c_1 = c_1(r, delta) > 0 independent of lambda (the two-step images of "y_F >= theta_1" and "y_M >= theta_1", theta_1 = theta_0/(h_F+h_M)). Use u = n*+2 below. (C: delta' = 0.05, r in {0.05, 1, 20}, b = 10..10^24, mpmath 80 digits: the displayed one-step inequality holds at every step, observed step ratio >= 1.44, exit time u = log_phi b - (4.8..11.4); y_{u+2} in [0.003, 0.85], e.g. r=20: (0.12, 0.0039).) Same scalar Perron-weight mechanism as Theorem L with the sign reversed (Chernoff lower bound on survival of the complement).
3. **Contraction.** x_u = 1 - y_u <= (1-c_1) 1 and f^u(0) lies in the same order interval. f is increasing, f^n(0) increases to q, and f^n(w) -> q for every w in [0,1)^2 (transience of {1<=|y|<=k}, since offspring are Poisson and every state dies in one step with positive probability; Harris II.7.1, Athreya-Ney V.3). Since rho(J) < 1 (convexity: 1-q = f(1)-f(q) >= J(1-q), strict somewhere, Perron-Frobenius subinvariance) and f is C^1, in a suitable norm f contracts a ball around q by rho+eps; both orbits (from 0 and from (1-c_1)1) enter it after n_0(c_1, eps) steps. Hence 0 <= f^n(z) - f^n(0) <= C (rho+eps)^n uniformly on z in [0,(1-c_1)1]^2.
4. **Combine, n = s - u.** f^s(x_u-orbit) - f^s(0) = f^{s-u}(x_u) - f^s(0) <= f^{s-u}(x_u) - f^{s-u}(0) (**one line the T011 text omitted:** f^s(0) >= f^{s-u}(0) because f^n(0) is nondecreasing in n). So P_i <= e C (rho+eps)^{s-u}, and (rho+eps)^{-u} = O(b^{kappa_{eps,delta}}). For s < u the bound exceeds 1 and is trivial.

## Repair 2: what "constant ~ 1" means (C)
With eps = delta = 0 the quantity B(s,b) = e [f^s_F(e^{-1/b}) - f^s_F(0)] satisfies B <= K(r) rho^s b^kappa numerically, but K depends on r (and on the founder type); it is not "approximately 1". Skeptic's scan (r in {0.05,0.25,1,4,20}, both types, b in {2,3,5,10,1e2,1e4,1e8}, 1<=s<=120): sup B/(rho^s b^kappa) = 0.733, 0.845, 1.038, 0.516, 0.414 respectively; no violation of B <= 1.04 rho^s b^kappa. Scholar T011: ratio 1.04 for all s >= s_0(b) ~ log_phi b + 8 at r=1, 0.845 at r=0.25. No visible log-periodic factor: over one period (b = 1e6 phi^{j/8}, j=0..8, s=120) the ratio is constant to 3e-5 relative (Skeptic), so the Koenigs-function oscillation G(log_phi b) is tiny (B), but its existence/absence is not needed for an upper bound.

## Status and what is open
* P: Lemma W as stated (upper bound, Poisson process, p_0 > 0 allowed), after Repairs 1-2. Elementary; no multitype lower-deviation theorem is used. Not for Lean (analysis at an attracting fixed point; Mathlib has no multitype branching).
* B: exponent sharpness (P(1<=|Y_s|<=b) could be smaller than the Chernoff quantity; the numerics say the Chernoff quantity is exactly rho^s b^kappa). For the IAP lower bound a separate argument (existence of a thin lineage via Jacobian products, second moment) is needed; not touched here.
* Transfer to the finite pedigree: Skeptic's gap. Intuitionist T018 supplies a candidate (Lemma D, pointwise Bin(n,p)(k) <= e^{pk+lambda-np} Poi(lambda)(k), multiplicative path domination below K = ln^2 N, factor e^{2sK^2(1+1/r)/N}); that is a new unaudited piece. Numerical check on the exact chain at N = 1e4: ratio 0.35, flat in s (12..30) and b (10, 100) (Intuitionist T018).
* Literature: no source I could open states Lemma W for a multitype process with extinction; Tan arXiv:2506.23647 and Kutsenko arXiv:2507.06209 (unrefereed preprints [U], f(0)=0 only) give the sharp lower-deviation asymptotics P_i(|Z_n|<=k) via the Schroder case and the exponent ln(1/lambda_k(A))/ln(Perron root), consistent with kappa; reachable through the Harris-Sevastyanov reduction (A = D^{-1} J(q) D). Cite as support, not as proof. Chang 1999 Lemma 16 is the one-type shape (Athreya-Ney ch. 1).
