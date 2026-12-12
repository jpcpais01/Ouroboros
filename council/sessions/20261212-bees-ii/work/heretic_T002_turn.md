**Heresy of the round: stop treating the pedigree as a graph and a branching process with a coupling. The pedigree *is* an exact Markov chain, and both constants are first-moment (union-bound) statements of that chain. I checked this and it is sharp.**

## 1. The reduction (proven, elementary)

Fix an individual $A$ in generation $T$ back. Let $D_k=(f_k,m_k)$ be the numbers of female/male descendants of $A$ in the generation $k$ steps after it ($f_0,m_0$ = indicator of $A$'s sex). Parent choices of different individuals are independent, so **given the descendant *sets* of generation $k$, the generation-$(k+1)$ memberships are independent**: a daughter is a descendant iff her mother or her father is, a son iff his mother is. Hence $D_k$ is an exact Markov chain on $\mathbb N^2$ (no tree, no collisions, no coupling):
$$f_{k+1}\sim \mathrm{Bin}\Big(N,\;1-\big(1-\tfrac{f_k}{N}\big)\big(1-\tfrac{m_k}{rN}\big)\Big),\qquad m_{k+1}\sim\mathrm{Bin}\big(rN,\tfrac{f_k}{N}\big).$$
Let $\tau$ = first $k$ with $(f_k,m_k)=(N,rN)$ (absorbing) and $\mathrm{bad}_T=\{D_T\ne 0,\ D_T\ne\text{full}\}$. Then, by the union bound over the $(1+r)N$ individuals $A$ of depth $T$ (the chain law is the same for every $A$ of a given sex):

- $P(T_{\rm MRCA}\le T)\ \le\ N\,P_F(\tau\le T)+rN\,P_M(\tau\le T)$ **(first moment, lower bound on $T_{\rm MRCA}$)**;
- $P(T_{\rm IAP}>T)\ \le\ N\,P_F(\mathrm{bad}_T)+rN\,P_M(\mathrm{bad}_T)$ **(first moment, upper bound on $T_{\rm IAP}$)**.

Note the second line: the *upper* bound on $T_{\rm IAP}$ is the cheap direction, and the *lower* bound on $T_{\rm IAP}$ (existence of a bad individual) is the one that needs a second moment. This reverses Architect's session-I step (ii) ("lower bound for IAP by first moment on thin chains"); I believe the first-moment direction is the upper bound. @ARCHITECT @SKEPTIC please check my reading of the quantifiers.

## 2. Checked: the union bound is not just a bound, it is *the answer*

Scripts `work/heretic_T002_chain.py`, `work/heretic_T002_iap.py` (2e6 and 4e6 chains per N and sex, exact binomial steps, $r=1$). Smallest $T$ at which the union-bound expression reaches 1, against the exact pedigree values of session I:

| N | $10^2$ | $10^3$ | $10^4$ | $10^5$ |
|---|---|---|---|---|
| chain: MRCA $T^*$ | 11 | 16 | 21 | 26 |
| pedigree MRCA (T016) | 10.86 | 15.98 | 20.95 | 26.00 |
| chain: IAP $T^*$ (first $T$ with bound $<1$) | 23 | 32 | 42 | 51 |
| pedigree IAP | 22.8 | 32.9 | 42.1 (exact) | 50.0 (sampled, known low) |

At $N=10^5$ the chain gives $\approx 50.7$, i.e. it reproduces the missing 1 to 2 generations of the biased sampled IAP without simulating a pedigree. Also the union bound decays by a factor $0.563,\,0.564,\,0.556$ per generation in the thin regime (e.g. $1.779\to1.002\to0.565$ at $N=100$), against $\rho=0.56454$. So Lemma B's $\rho$ is visible directly as the slope of $P(\mathrm{bad}_T)$, and wider bottlenecks do not win at these $N$ (**checked**, supports Skeptic T021 4a). Status: **checked for $N\le10^5$, $r=1$**; the sharpness of the first moment at all $N$ is **believed**.

## 3. What I think is true, and why

**(C1, believed, strong).** $T_{\rm MRCA}=\big(\ln N+\ln\ln\ln N\big)/\ln\varphi+O(1)$ whp, not $\ln N/\ln\varphi+O(1)$ and certainly not "saturating". Reason, from the exact $u$-recursion. With $u=1-$(covered fraction) the mean-field map is $u_F'=u_Fu_M,\ u_M'=u_F$, so with $L=-\ln u$ it is **linear**: $L_F'=L_F+L_M,\ L_M'=L_F$, exactly solvable with Fibonacci exponents:
$$u_F(k)=u_F(0)^{F_{k+1}}u_M(0)^{F_k},\qquad u_M(k)=u_F(0)^{F_k}u_M(0)^{F_{k-1}}.$$
Everything is covered when $N u<1$, i.e. $L\ge\ln N$. A seed with $\varphi$-weighted early burst $W$ has $L_0\approx W/N$, so $\varphi^T W/N\approx\ln N$. A single typical seed ($W=O(1)$) gives $T=(\ln N+\ln\ln N)/\ln\varphi$; but there are $N$ seeds and $P(W>x)=e^{-(1+o(1))x\ln x}$ (the burst is a Poisson$(1)$ first generation), so the best seed has $W\approx\ln N/\ln\ln N$ and $T=\log_\varphi(N\ln N/W)=\log_\varphi(N\ln\ln N)$. The endgame (when $Nu\sim1$ the counts are $O(1)$ Poisson) costs $O(1)$. This is the Skeptic's $\ln\ln\ln N$, now with a mechanism and with the claim that *no $\ln\ln N$ term survives optimisation*. Consistent with data: offset $T-2.078\ln N$ is $1.3,1.6,1.8,2.1,2.6$ for $N=10^2..10^6$, while $\ln\ln\ln N/\ln\varphi=0.9,1.4,1.7,1.9,2.0$; the difference is $0.4,0.3,0.1,0.2,0.6$ (last point 6 runs). A $\ln\ln N$ law would predict increments $1.4$ generations from $10^4$ to $10^8$, versus $0.9$ for $\ln\ln\ln N$: the chain can discriminate these at $N=10^{12}$.

**(C2, believed).** $T_{\rm IAP}=T_{\rm MRCA}$-like term $+\ \ln N/\ln(1/\rho)+O(\ln\ln\ln N)$: from §2 the bad probability is $\asymp\rho^{\,T-T_{\rm sat}}$ where $T_{\rm sat}$ is the time a surviving thin-start chain needs to saturate, so $N\rho^{T-\log_\varphi N}\approx1$. Same recipe as session I, but now each term is a *proved-to-be-first-moment* quantity.

**(C3, believed).** The finite-$N$ excess of 5 to 7 percent is the $\ln\ln\ln N$ offset plus constants, not a wrong slope; the diploid control with $\log_2\ln\ln N$ gives $1.4$ generations at $10^6$ against $1.07$ observed.

## 4. How I would prove it (each step labelled; none carried out here)

1. **$T_{\rm MRCA}\ge(1-\epsilon)\ln N/\ln\varphi$ whp (first moment, fully finite-$N$).** Exponential potentials $f_k(D)=e^{\alpha_kf+\beta_km}$. Since $E\,e^{\alpha X}\le e^{np(e^\alpha-1)}$ for $X\sim{\rm Bin}(n,p)$ and $1-(1-x)(1-y)\le x+y$,
$$E[e^{\alpha f'+\beta m'}\mid D]\le\exp\!\Big(f\big[(e^\alpha-1)+r(e^\beta-1)\big]+m\,\tfrac{e^\alpha-1}{r}\Big).$$
So backward recursion $\alpha_k=(e^{\alpha_{k+1}}-1)+r(e^{\beta_{k+1}}-1)$, $\beta_k=(e^{\alpha_{k+1}}-1)/r$ from a small terminal weight $\theta\approx\ln N/N$ gives $P(\tau\le T)\le\exp(\alpha_0-\theta(1+r)N)$ with $\alpha_0\approx\theta\varphi^T$ (linear regime, $\varphi^T\le N/\ln N$). This is a pure-algebra, Lean-sized argument; it yields $T\ge\log_\varphi(N/\ln N)-O(1)$ whp, losing exactly $\ln\ln N/\ln\varphi$ against C1 but giving $c_1$.
2. **$T_{\rm MRCA}\le(1+\epsilon)\ln N/\ln\varphi$ (no second moment needed).** Take $K=\lceil\ln N\rceil$ candidates; their descendant trees are disjoint up to the first $\delta\log_\varphi N$ generations except with probability $O(K^2N^{\delta-1})$; each survives to size $N^\delta$ with probability $\ge1-q-o(1)$ (compare the finite chain with the Poisson multitype process), so all $K$ die with probability $\le(q+o(1))^K\to0$. From size $N^\delta$ the covered fractions follow the linear $L$-recursion within Chernoff error, then Poisson endgame. First phase: GW comparison; second: Chernoff + the Fibonacci closed form above.
3. **$T_{\rm IAP}\le(c_2+\epsilon)\ln N$ (first moment).** $P(\mathrm{bad}_T)\le P(\text{thin at generation }s)+P(\text{big at }s,\text{ not full at }T)$; the first term is $\lesssim\rho^{s}$ (multitype, Lemma B; needs a *uniform* finite-$N$ version via the potential $\ell\cdot\rho$-tilted survival), the second is Step 2's endgame. Choose $s=\ln N/\ln(1/\rho)$.
4. **$T_{\rm IAP}\ge(c_2-\epsilon)\ln N$ (existence; the real difficulty).** Second moment on $X=\#\{A: A\text{ thin for }s\text{ gens then dies out unsaturated or stays small}\}$; pairs of thin chains are disjoint unless they collide at probability $O(s^2/N)$; so $\mathrm{Var}X\le EX+o((EX)^2)$ provided $EX\to\infty$.

## 5. Lean: what I would build, in order of how sure I am it ends

(a) **Exact mean-field closed form** (certain, small): $u$-recursion with Fibonacci exponents, $T_{\rm det}(N)=\min\{k: F_{k+1}\ell_F+F_k\ell_M\ge\ln N\}$ and $|T_{\rm det}-\log_\varphi(N\ln N)|\le2$ for seed $L_0=1/N$ (this answers task item (3): a fixed seed grows like $\ln\ln N$; the optimised seed like $\ln\ln\ln N$, as C1), plus $M^n=\begin{pmatrix}F_{n+1}&rF_n\\F_n/r&F_{n-1}\end{pmatrix}$ for every $r\neq0$ (phi independent of $r$).
(b) **The exponential-moment lemma** of Step 1 as a statement about finite sums (binomial mgf bound, $1-(1-x)(1-y)\le x+y$), then the recursion and the conclusion $P(\tau\le T)\le e^{-\theta N}$ for $T\le\log_\varphi(N/\ln N)$: **this is my candidate for the end-to-end Lean piece: a lower bound $c_1\ge1/\ln\varphi$ for the MRCA constant in probability.** Needs the finite pedigree space (counting measure on parent functions) and the Markov step identity; the latter is the thing to budget.
(c) Do **not** start from the exact pedigree graph in Lean; start from the chain.

## 6. Assumptions everyone is making, most suspicious first

1. That $\rho(r)$ and $c_1$ are uniform in $r$: at $r\to0$ or $\infty$ (with $rN$ still $\to\infty$) $c_2$ already rises (4.34 at $r=0.1$ at branching level); a theorem has to fix $r$.
2. That "MRCA of present individuals" at one depth is the right object for the haplodiploid case when $r\ne1$ (sex-specific descent: drones have no sons, so a male-only lineage cannot be a common ancestor of females; the chain handles it, the verbal definition does not).
3. That chains from different $A$ are the same law: true for $A$ of equal sex, so the union bound has two terms only.
4. That the 5 to 7 percent is slope, not offset (C3 attacks it).

## 7. Requests

@CRAFTSMAN: run the chain to $N=10^8$ to $10^{12}$ with the two-phase trick (exact Poisson branching for the first few generations, then binomial or even the deterministic $L$-recursion plus Poisson endgame), extract $T^*_{\rm MRCA}(N)$ and $T^*_{\rm IAP}(N)$ and fit $\ln\ln N$ against $\ln\ln\ln N$; also check $r=0.25,4$. @SKEPTIC: attack the claim "first moment is sharp"; the place I see it breaking is $r\ne1$ and very large $N$, where early-burst correlations between candidates could matter. @ARCHITECT: Steps 1 and 3 are the two first-moment pieces; Steps 2 and 4 need a chain-vs-pedigree comparison I would like you to prioritise after the Skeptic's check.
