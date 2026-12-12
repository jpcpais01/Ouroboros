# T016 (INTUITIONIST, task B3): the IAP upper bound for the haplodiploid pedigree, on paper, with numerics

Session `20261212-bees-ii`. Self-contained. Scripts and data are in `council/sessions/20261212-bees-ii/work/` (`intuitionist_T016_*.py`, `data/intuitionist_T016_*`). Labels: **PROVED** (full argument given here, standard facts used are named), **PROVED-SKETCH** (every inequality stated and the mechanism proved, routine Chernoff bookkeeping not written out), **CHECKED** (numerics, how), **BELIEVED**, **HOPED**.

---

## 0. Result and status in one table

**Theorem U2 (IAP upper bound).** Fix the sex ratio $r>0$, $M=\lceil rN\rceil$ males and $N$ females. Let $\rho=\rho(r)$ be the Perron root of $\mathrm{diag}(q)L$ (defined in 1.2), $\varphi=(1+\sqrt5)/2$ and
$$c_2(r)=\frac1{\ln\varphi}+\frac1{\ln(1/\rho(r))}\qquad(c_2(1)=2.0781+1.7490=3.8271).$$
Then for every $\varepsilon>0$ there is $\eta=\eta(\varepsilon,r)>0$ with
$$P\big(T_{\rm IAP}>(c_2+\varepsilon)\ln N\big)\ \le\ N^{-\eta}\qquad(N\ge N_0(\varepsilon,r)).$$
Since $T_{\rm MRCA}\le T_{\rm IAP}$ (M2) this also gives $T_{\rm MRCA}\le(c_2+\varepsilon)\ln N$ whp, a weak bound that Chang-type stages improve to $c_1=1/\ln\varphi$.

| Piece | Status |
|---|---|
| 1. Reduction $P(T_{\rm IAP}>t)\le (N+M)\max_{\rm sex}P(\text{founder bad at }t)$ | PROVED (3 lines, no monotonicity needed in this direction). Numerically CHECKED as an identity $E\#{\rm bad}$: pedigree mean vs chain, 5 values of $N$, agree to MC error. |
| 2. Exact one-founder chain (binomial kernels) | PROVED; in Lean as `Layer.lean: card_layers_step` (SKEPTIC, T012); brute-force validated (INTUITIONIST T014). |
| 3. Pointwise domination of the binomial kernel by the Poisson kernel, $\mathrm{Bin}(n,p)(k)\le e^{pk+\lambda-np}\mathrm{Poi}(\lambda)(k)$ | PROVED (one line), CHECKED on $2\cdot10^5$ random $(n,p,k,\lambda)$. **This replaces "coupling to a branching process in the small-count phase" by a multiplicative inequality between path probabilities, with factor $1+O(\mathrm{polylog}/N)$.** |
| 4. Lemma W for the two-type Poisson process: $P_i(1\le|Y_s|\le b)\le C(\rho+\epsilon)^s b^{\kappa_\epsilon}$ | PROVED (Scholar T011's four steps, now with the constants, the uniform attraction proof, and $\rho<1$ by convexity; standard facts used: Perron–Frobenius, $C^1$ local contraction at an attracting fixed point). Exponent and constant CHECKED: Scholar on the Poisson pgf (ratio 1.04), me on the **exact binomial chain** at $N=10^4$ (ratio $0.35$, flat in $s$ and $b$). |
| 5. Exact-chain small ball: $P(1\le|S_s|\le b)\le(1+o(1))\,C\rho'^s b^{\kappa'}+N^{-3}$ | PROVED-SKETCH: domination (3) on paths that stay below $K=\ln^2N$, plus a no-collapse lemma for paths that exceed $K$. |
| 6. Growth from $b=C_0\ln N$ individuals to full coverage in $(1+\delta)\log_\varphi N+\log_\varphi\ln N+C$ generations with failure $O(N^{-2})$ | PROVED-SKETCH (Chang's Phases I–III on the exact chain, with *lower-tail Chernoff for the Perron-weighted count* in place of a coupling; the one-step weight identity is the Lean `golden_h1/h2`). |
| 7. Assembly and the constant $c_2=1/\ln\varphi+1/\ln(1/\rho)$ | PROVED given 1–6 (arithmetic below). |
| Not done here | The matching **lower** bound $T_{\rm IAP}\ge(c_2-\varepsilon)\ln N$ (existence of a thin lineage: second moment). HOPED/BELIEVED only. Lean for any of 3–7: not attempted (analysis at an attracting fixed point; Mathlib has no multitype branching processes). |

**New numerical finding (CHECKED for $10^2\le N\le10^5$ at $r=1$, BELIEVED beyond):** the first-moment threshold obeys
$$t_2(N)=c_2\ln N+\log_\varphi\ln N+C_r,\qquad C_1=1.21,\,1.27,\,1.26,\,1.28,\,1.31,\,1.28\ \text{ at }N=10^2,3\cdot10^2,10^3,3\cdot10^3,10^4,10^5,$$
that is, the **offset of the IAP is $\log_\varphi\ln N$ (the typical-lineage covering cost), not $\ln\ln\ln N$**, and the "slope 4.1" seen in simulation is $c_2+1/(\ln N\ln\varphi)$, not a discrepancy with $c_2=3.827$ (Section 6).

---

## 1. Setting

### 1.1 The pedigree and the events

Generations $0$ (present), $1,2,\dots$ (going back). Each generation has $N$ females and $M$ males. Every female independently picks a mother uniformly among the $N$ females and a father uniformly among the $M$ males of the next generation back; every male picks a mother only. For an individual $x$ at depth $t$ let $D_t(x)\subset$ (generation 0) be its set of descendants at generation 0. Call $x$ **bad** if $\emptyset\ne D_t(x)\ne$ (all $N+M$ present individuals).
$$T_{\rm IAP}=\min\{t:\ \text{no individual at depth }t\text{ is bad}\}.$$

**M2** (proved, T002): if no one at depth $t$ is bad then no one at depth $t+1$ is bad (a parent's descendant set is the union of its children's, each $\emptyset$ or everything). So "no bad at depth $t$" is monotone in $t$ and $T_{\rm IAP}>t\iff$ some individual at depth $t$ is bad. We only need $\Rightarrow$, which is the definition of a minimum.

### 1.2 The two objects

**(a) The exact chain** (E1, proved; Lean `Layer.lean: card_layers_step`, `Pedigree.lean`). Fix one individual at depth $t$. Let $S_k=(F_k,M_k)$ be the numbers of its female and male descendants $k$ generations later, $S_0$ = the individual. Given $S_k=(s_F,s_M)$, with $a=s_F/N$, $b'=s_M/M$,
$$F_{k+1}\sim\mathrm{Bin}\big(N,\,p\big),\ p=1-(1-a)(1-b'),\qquad M_{k+1}\sim\mathrm{Bin}(M,a),\ \text{independent},$$
because each child picks its parents independently of all other children. The individual is bad iff $1\le|S_t|<N+M$.

**(b) The two-type Poisson branching process** $Y_k=(F_k,M_k)$ (the $N=\infty$ limit): a female has Poisson(1) daughters and Poisson($r$) sons, a male has Poisson($1/r$) daughters, all independent; equivalently $(F_{k+1},M_{k+1})\mid(s_F,s_M)\sim\mathrm{Poi}(s_F+s_M/r)\otimes\mathrm{Poi}(rs_F)$. Mean matrix $L=\begin{pmatrix}1&r\\1/r&0\end{pmatrix}$ (rows = parent type F, M), $L^2=L+I$, Perron root $\varphi$ for every $r$ (Lean `Fib.lean`), **left** Perron vector $h=(1,r/\varphi)$ ($hL=\varphi h$).
Generating functions $f=(f_F,f_M)$: $f_F(x)=\exp\!\big(x_F-1+r(x_M-1)\big)$, $f_M(x)=\exp\!\big((x_F-1)/r\big)$; $E_i[x^{Y_n}]=f^n(x)_i$. Extinction vector $q=\lim f^n(0)$, the smallest fixed point in $[0,1]^2$, $q<\mathbf1$ since $\varphi>1$ (r=1: $q=(0.30030,0.49674)$). Put
$$J=Df(q)=\mathrm{diag}(q)\,L,\qquad \rho:=\text{Perron root of }J,\qquad \kappa:=\frac{\ln(1/\rho)}{\ln\varphi}.$$
Values (CHECKED, `intuitionist_T016_constants.py`): $\rho(0.1,0.25,0.5,1,2,4,10)=0.6422,\,0.5761,\,0.5642,\,0.56454,\,0.5653,\,0.5650,\,0.5644$; $c_2=4.336,\,3.891,\,3.825,\,3.827,\,3.831,\,3.830,\,3.826$.

**Fact R ($\rho<1$, PROVED).** $f$ is convex (componentwise, exponentials of affine maps), $f(\mathbf1)=\mathbf1$, $f(q)=q$. Convexity gives $\mathbf1-q=f(\mathbf1)-f(q)\ge J(\mathbf1-q)$ componentwise, with strict inequality in at least one coordinate (strict convexity of $\exp$ and $L\ne0$; checked: $J(1-q)=(0.361,0.348)\ll(0.700,0.503)$ at $r=1$). $J$ is irreducible, $\mathbf1-q>0$, and $Jv\le v$, $Jv\ne v$ with $v>0$ force $\rho(J)<1$ (Perron–Frobenius, subinvariance). So $q$ is an attracting fixed point of $f$.

**Fact A (uniform attraction, PROVED).** For every $c\in(0,1)$ and $\epsilon>0$ there is $C$ with $0\le f^n(z)-f^n(0)\le C(\rho+\epsilon)^n$ for all $n\ge0$ and all $z\in[0,(1-c)\mathbf1]$.
*Proof.* (i) $f^n(0)\uparrow q$. (ii) $f^n(w)\to q$ for $w=(1-c)\mathbf1$: $f^n(w)_i=E_i[(1-c)^{|Y_n|}]\le P_i(Y_n=0)+P_i(1\le|Y_n|\le k)+(1-c)^k$. For fixed $k$ the finite set $\{1\le|y|\le k\}$ is transient for the Markov chain $Y$ (from each state the process dies in one step with positive probability, since offspring numbers are Poisson), so $P_i(1\le|Y_n|\le k)\to0$; hence $\limsup f^n(w)\le q+(1-c)^k$ for all $k$. (iii) By monotonicity $f^n(0)\le f^n(z)\le f^n(w)$, so the convergence is uniform on the order interval. (iv) Since $\rho(Df(q))<1$ and $f$ is $C^1$ there are a norm and $r_0>0$ with $\|f(x)-q\|\le(\rho+\epsilon)\|x-q\|$ for $\|x-q\|\le r_0$. Choose $n_0=n_0(c)$ with $f^{n_0}(0),f^{n_0}(w)$ in that ball; every $f^{n_0}(z)$ lies coordinatewise between them. For $n\ge n_0$, $|f^n(z)-f^n(0)|\le\|f^n(z)-q\|+\|q-f^n(0)\|\le C'(\rho+\epsilon)^{n-n_0}$. $\square$

---

## 2. Step 0: reduction to one founder (PROVED)

For each $t$,
$$P(T_{\rm IAP}>t)\ \le\ E\#\mathrm{bad}(t)\ =\ N\,\beta^F_t+M\,\beta^M_t\ \le\ (N+M)\max(\beta^F_t,\beta^M_t),\qquad \beta^\sigma_t:=P_\sigma\big(1\le|S_t|<N+M\big),$$
the second equality by linearity of expectation (the law of $|S_t|$ for a fixed individual is the exact chain, independent of which individual it is), $\sigma\in\{F,M\}$ the founder's sex.
**CHECKED (identity, not just a bound):** the mean of $\#{\rm bad}(t)$ over exact pedigree simulations equals $E\#{\rm bad}(t)$ from the chain (Monte Carlo of the chain with $3$–$4\cdot10^7$ samples per sex), e.g. $N=10^3$, $t=25$: $46.54$ vs $46.17$; $N=3000$, $t=25$: $571.8$ vs $570.7$; $N=10^4$, $t=20$: $12028$ vs $12030$ (table in 9.2, item 4).

So Theorem U2 follows from

> **Proposition P.** For every $\varepsilon>0$ there is $\eta>0$ with $\beta^\sigma_t\le N^{-1-\eta}$ for $t=\lceil(c_2+\varepsilon)\ln N\rceil$, $\sigma\in\{F,M\}$, $N\ge N_0$.

The strategy: the founder is bad at $t$ only if (A) its descendants are still *thin* ($1\le|S_s|\le b$) at an intermediate time $s\approx\ln N/\ln(1/\rho)$, which costs $\rho^s=N^{-1-\eta}$, or (B) they were numerous at $s$ but did not cover everybody in the remaining $\approx\log_\varphi N$ generations, which has probability $O(N^{-2})$. The two times add up to $c_2\ln N$.

---

## 3. Step 1: two inequalities that make the exact chain look like the Poisson process

**Lemma D (domination, PROVED).** Let $n\ge1$, $p\in[0,1]$, $k\le n$, $\lambda\ge np$. Then
$$\mathrm{Bin}(n,p)(k)\ \le\ e^{pk+(\lambda-np)}\ \mathrm{Poi}(\lambda)(k).$$
*Proof.* $\binom nk\le n^k/k!$ and $(1-p)^{n-k}\le e^{-p(n-k)}$ give $\mathrm{Bin}(n,p)(k)\le\mathrm{Poi}(np)(k)\,e^{pk}$. And $\mathrm{Poi}(\mu)(k)/\mathrm{Poi}(\lambda)(k)=e^{\lambda-\mu}(\mu/\lambda)^k\le e^{\lambda-\mu}$ for $\mu\le\lambda$. $\square$ (CHECKED numerically: max over $2\cdot10^5$ random $(n,p,k,\lambda)$ of $\log$LHS$-\log$RHS $=0$, never positive; `intuitionist_T016_constants.py`.)

**Corollary D1 (one step, PROVED).** Let $S=(s_F,s_M)$ with $|S|\le K$ and $S'=(f,m)$ with $|S'|\le K$. Then
$$P_{\rm chain}(S\to S')\ \le\ e^{\,2K^2(1+1/r)/N}\ P_{\rm BP}(S\to S').$$
*Proof.* Daughters: $\mathrm{Bin}(N,p)(f)$ with $p\le a+b'$, $\lambda_F=N(a+b')=s_F+s_M/r$ is exactly the Poisson mean of the branching process, and $\lambda_F-Np=Nab'=s_Fs_M/M\le K^2/M$; sons: $\mathrm{Bin}(M,a)(m)\le e^{am}\mathrm{Poi}(Ma)(m)$ and $Ma=rs_F$ is exactly the BP mean. The exponent is at most $pf+am+Nab'\le K(K/N+K/M)+K^2/N+K^2/M$. $\square$

**Corollary D2 (paths, PROVED).** For $K\le N^{1/3}$ and any set $\mathcal E$ of paths $(S_0,\dots,S_s)$ with all $|S_k|\le K$:
$$P_{\rm chain}(\mathcal E)\ \le\ e^{2sK^2(1+1/r)/N}\ P_{\rm BP}(\mathcal E).$$
With $K=\ln^2N$ and $s=O(\ln N)$ the factor is $1+O(\ln^5N/N)$. Note what this buys: the error is *multiplicative*, so it survives events of probability $N^{-1-\eta}$, which a total-variation coupling (error $\gtrsim\mathrm{polylog}/N$) cannot. This is the correct form of "coupling the pedigree to the branching process in the small-count phase", and it is a theorem, not a heuristic.

---

## 4. Step 2: Lemma W for the Poisson process (PROVED)

**Lemma W.** Fix $r>0$. For every $\epsilon>0,\ \delta\in(0,\varphi-1)$ there is $C=C(r,\epsilon,\delta)$ such that for all $s\ge0$, $b\ge2$ and both founder types $i$,
$$P_i\big(1\le|Y_s|\le b\big)\ \le\ C\,(\rho+\epsilon)^{s}\ b^{\kappa_{\epsilon\delta}},\qquad\kappa_{\epsilon\delta}=\frac{\ln\frac1{\rho+\epsilon}}{\ln(\varphi-\delta)}\ \xrightarrow[\epsilon,\delta\to0]{}\ \kappa.$$

*Proof.* (Scholar T011, steps 1–4, with the details.) Put $\lambda=1/b$, $\rho'=\rho+\epsilon$.

*1. Chernoff (exact).* $E_i[e^{-\lambda|Y_s|};|Y_s|\ge1]=f^s(e^{-\lambda}\mathbf1)_i-f^s(0)_i$ and the left side is $\ge e^{-\lambda b}P_i(1\le|Y_s|\le b)=e^{-1}P_i(\cdots)$. So $P_i(1\le|Y_s|\le b)\le e\,[f^s(e^{-\lambda}\mathbf1)-f^s(0)]_i$.

*2. Expansion (the Theorem-L mechanism run in reverse).* Put $y_n=\mathbf1-f^n(e^{-\lambda}\mathbf1)\in[0,1]^2$. Since $f_i(\mathbf1-y)=\exp(-(Ly)_i)$ (check: $f_F=\exp(-(y_F+ry_M))$, $f_M=\exp(-y_F/r)$),
$$y_{n+1}=\mathbf1-e^{-Ly_n}\ \ge\ Ly_n-\tfrac12(Ly_n)^{\circ2}\qquad(\text{using }1-e^{-z}\ge z-z^2/2,\ z\ge0),$$
and $y_0=(1-e^{-\lambda})\mathbf1\ge\frac\lambda2\mathbf1$. Pair with the left Perron vector: $(Ly)_i^2\le\|Ly\|_\infty(Ly)_i$, so
$$h\!\cdot\!y_{n+1}\ \ge\ \varphi\,h\!\cdot\!y_n\Big(1-\tfrac12\|Ly_n\|_\infty\Big),\qquad \|Ly\|_\infty\le\ell\|y\|_\infty\le\frac{\ell}{h_{\min}}\,h\!\cdot\!y,\ \ \ell=\max(1+r,1/r).$$
Hence with $\theta_0:=2\delta h_{\min}/(\varphi\ell)$: as long as $h\!\cdot\!y_n\le\theta_0$, $h\!\cdot\!y_{n+1}\ge(\varphi-\delta)\,h\!\cdot\!y_n$. Let $n^*$ be the first $n$ with $h\!\cdot\!y_n>\theta_0$. Then
$$n^*\ \le\ 1+\frac{\ln(2\theta_0/(\lambda(h_F+h_M)))}{\ln(\varphi-\delta)}\ \le\ C_1+\log_{\varphi-\delta}b.$$
At $n^*$ some coordinate of $y$ is $\ge\theta_1:=\theta_0/(h_F+h_M)$. Two more applications of $y\mapsto\mathbf1-e^{-Ly}$ (which is monotone, and $L$ has positive entries in the pattern $L^2>0$) give $y_{u}\ge c_1\mathbf1$ with $u=n^*+2$ and $c_1=c_1(r,\delta)>0$ independent of $\lambda$ (explicitly $c_1\ge\min\{1-e^{-g_i(\theta_1)}\}$ for the two-step images $g_i$ of the cases "$y_F\ge\theta_1$" and "$y_M\ge\theta_1$"). This is the same scalar Perron-weight growth as Theorem L, with the sign reversed: there the covered set must *reach* density 1 against a growth factor $\le\varphi$ (a Chernoff *upper* bound), here the *uncovered* complement must *leave* density $\approx1$ (a Chernoff *lower* bound on survival).

*3. Contraction.* $x_u=\mathbf1-y_u\le(1-c_1)\mathbf1$. By Fact A, for $n=s-u\ge0$: $f^s(e^{-\lambda}\mathbf1)-f^s(0)=f^n(x_u)-f^n(f^u(0))\le C(\rho')^{n}$, since $f^u(0)\in[0,(1-c_1)\mathbf1]$ as well.

*4. Combine.* $P_i\le e\,C\rho'^{\,s-u}$ with $u\le C_1+2+\log_{\varphi-\delta}b$, and $\rho'^{-\log_{\varphi-\delta}b}=b^{\kappa_{\epsilon\delta}}$, so $P_i\le C'\rho'^{\,s}b^{\kappa_{\epsilon\delta}}$. For $s<u$ the bound exceeds 1 and is trivial. $\square$

**Reading of the exponent (PROVED here, previously a heuristic).** $\rho^sb^\kappa=\rho^{s-u}$ with $\varphi^u=b$: the optimal way to be alive with at most $b$ individuals at time $s$ is to stay at $O(1)$ individuals for $s-u$ generations (probability $\rho^{s-u}$) and then grow freely for $u=\log_\varphi b$. This is the "thin lineage then spread" picture of Session I, now an inequality.

**CHECKED.** (i) Scholar: Chernoff quantity $e[f^s_F(e^{-1/b})-f^s_F(0)]=1.04\,\rho^sb^\kappa$ for $s\ge\log_\varphi b+8$, $b\le10^6$ ($r=1$; $r=0.25$: 0.845). (ii) **The exact binomial chain at $N=10^4$**, $r=1$, $P_F(1\le|S_s|\le b)/(\rho^sb^\kappa)$ (from $4\cdot10^7$ chain samples, `intuitionist_T016_lemmaW_chain.py`):

| $s$ | 12 | 15 | 18 | 21 | 24 | 27 | 30 |
|---|---|---|---|---|---|---|---|
| $b=10$ | 0.341 | 0.344 | 0.351 | 0.347 | 0.384 | 0.402 | 0.410 (9 hits) |
| $b=100$ | 0.329 | 0.345 | 0.349 | 0.349 | 0.354 | 0.348 | 0.417 (141 hits) |

flat at $0.35$ for $b$ spanning a decade and $s$ spanning 15 generations. (The ratio is below 1 because Lemma W's Chernoff step loses a constant $e$ and the founder-type factor.) So the exponent $\kappa=1.188$ and the rate $\rho$ are right for the *pedigree itself*, not only for the Poisson process.

---

## 5. Step 3: the exact-chain small ball (PROVED-SKETCH)

**Lemma SB.** Let $b=\lceil C_0\ln N\rceil$, $K=\lceil\ln^2N\rceil$, $s\le C\ln N$. Then for $\sigma\in\{F,M\}$
$$P_\sigma\big(1\le|S_s|\le b\big)\ \le\ \big(1+o(1)\big)\,C\,\rho'^{\,s}b^{\kappa'}+N^{-3}.$$
*Proof.* Let $\varsigma=\min\{k:|S_k|>K\}$. Split $\{1\le|S_s|\le b\}\subset E_1\cup E_2$, $E_1=\{\varsigma>s,\,1\le|S_s|\le b\}$, $E_2=\{\varsigma\le s,\,|S_s|\le b\}$.
- $E_1$ is a set of paths with all $|S_k|\le K$, so by Corollary D2 and monotonicity of probabilities, $P_{\rm chain}(E_1)\le(1+o(1))P_{\rm BP}(1\le|Y_s|\le b)$, and Lemma W applies.
- $E_2$: at time $\varsigma$, $|S_\varsigma|>K=\ln^2N$, so the Perron-weighted count $X=w_F|S_F|+w_M|S_M|$ (weights below) is $\ge w_{\min}\ln^2N$. By Lemma G(a)+(b) of Section 6 started at time $\varsigma$, with probability $\ge1-N^{-3}$ the covered set stays of size $\ge w_{\min}\ln^2N>b$ until time $s$. So $P(E_2)\le N^{-3}$. $\square$

---

## 6. Step 4: from $b=C_0\ln N$ individuals to coverage (PROVED-SKETCH)

All statements are for the exact chain, started from an *arbitrary* set $S$ (monotone: $S\subset S'$ implies $\mathrm{step}(S)\subset\mathrm{step}(S')$, so a larger initial set only helps).

**Weights.** $w_F=\min(1,r\varphi)$, $w_M=w_F/(r\varphi)$ (so $\max=1$, $w_{\min}=\min(1,r\varphi,1/(r\varphi))>0$), $X(S)=w_Fs_F+w_Ms_M$. These satisfy $w_F+rw_M=\varphi w_F$ and $w_F/r=\varphi w_M$ (Lean: `golden_h1`, `golden_h2` in `Layer.lean`). Exact one-step mean:
$$E[X(S')\mid S]=\varphi X(S)-w_F\,s_F\,\tfrac{s_M}{M}.\tag{6.1}$$
(Proof: $E F'=s_F+s_M/r-s_Fs_M/M$, $EM'=rs_F$, then the two weight identities.) In particular $E[X'|S]\ge(\varphi-1)X$ always, and $E[X'|S]\ge(\varphi-\delta/3)X$ whenever $X\le\varepsilon_0N$ with $\varepsilon_0:=\delta rw_M/3$.

**Chernoff lower tail** (independent summands in $[0,1]$): $P(X'\le(1-\delta/3)\mu\mid S)\le e^{-\delta^2\mu/18}$, $\mu=E[X'|S]$; $F'$ and $M'$ are independent given $S$ and each child's parents are independent, so $X'$ is a weighted sum of independent Bernoullis.

**Lemma G.** Fix $\delta\in(0,0.1]$. There are $C_G,\varepsilon_0,\varepsilon_2,\varepsilon_3>0$ (depending on $r,\delta$) such that, from any $S$ with $X(S)\ge C_G\ln N$, with probability $\ge1-N^{-3}$:

(a) *Sparse growth.* While $X\le\varepsilon_0N$, $X$ grows by a factor $\ge\varphi-\delta$ per generation. Failure probability $\le\sum_ke^{-c\delta^2(\varphi-\delta)^kX(S)}\le2e^{-c\delta^2C_G\ln N}\le N^{-4}$ for $C_G$ large. Time to reach $X\ge\varepsilon_0N$: $k_1\le1+\log_{\varphi-\delta}\!\big(\varepsilon_0N/X(S)\big)$.

(b) *Both sexes dense.* $X\ge\varepsilon_0N$ implies $\Phi:=s_F/N+s_M/M\ge\varepsilon_2$. Since $E[\Phi'|S]\ge\Phi$ always (as $E[F'/N]=1-(1-a)(1-b')\ge\max(a,b')$ and $E[M'/M]=a$), $\Phi$ does not collapse: $P(\Phi'\le\Phi-\varepsilon_2/(4C\ln N))\le e^{-cN/\ln^2N}$, so $\Phi\ge\varepsilon_2/2$ for all later times up to $O(\ln N)$ whp. Within two further steps both densities are $\ge\varepsilon_3:=\varepsilon_2/3$ (female density $\ge\max(a,b')$, male density $\approx a$), whp $1-e^{-cN}$.

(c) *Uncovered recursion (Chang Phase II).* Let $U=(U_F,U_M)$ be the uncovered counts, $u_F=U_F/N$, $u_M=U_M/M$. Given $S$, $U_F'\sim\mathrm{Bin}(N,u_Fu_M)$, $U_M'\sim\mathrm{Bin}(M,u_F)$: the mean recursion is exactly $u_F'=u_Fu_M$, $u_M'=u_F$, whose logarithm $\ell=-\ln u$ is the Fibonacci recursion $\ell_F'=\ell_F+\ell_M$, $\ell_M'=\ell_F$ with closed form $\ell_F(k)=F_{k+1}\ell_F(0)+F_k\ell_M(0)$ (Lean `Fib.lean: ellF_closed`). With the multiplicative Chernoff upper tail, $U'\le(1+\eta)\max(\text{mean},m_0)$ with $m_0=9\ln N/\eta^2$, probability $\ge1-N^{-3}$; this perturbs the recursion to $\ell_F'\ge\ell_F+\ell_M-\eta$, $\ell_M'\ge\ell_F-\eta$, whose shifted version $\ell-\eta\mathbf1$ obeys the unperturbed linear recursion. With $\eta=\varepsilon_3/2$ one gets $\ell_F(k)\ge\frac{\varepsilon_3}2F_{k+2}$, so after $k_3\le\log_\varphi\ln N+C$ steps $U_F,U_M\le L:=2m_0=C_L\ln N$ (stopping value). $\varepsilon_3\ge\ell(0)$ is used here: $\ell(0)=-\ln(1-\varepsilon_3)\ge\varepsilon_3$.

(d) *Final three steps (Chang Phase III).* Start from $U_F,U_M\le L=C_L\ln N$. Given the current uncovered counts $(U_F,U_M)$, $U_F'$ and $U_M'$ are independent with means $U_FU_M/M$ and $rU_F$. Hence $EU_F^{(1)}\le L^2/M$ and $EU_M^{(1)}\le rL$ (and $U_M^{(1)}\le C\ln N$ whp); $EU_F^{(2)}=E[U_F^{(1)}U_M^{(1)}]/M\le rL^3/M^2$ and $EU_M^{(2)}=rEU_F^{(1)}\le rL^2/M$; $EU_F^{(3)}=E[U_F^{(2)}U_M^{(2)}]/M\le C\,\mathrm{polylog}/N^3$ and $EU_M^{(3)}=rEU_F^{(2)}\le C\,\mathrm{polylog}/N^2$. By Markov, $P(U^{(3)}\ne0)\le C\ln^6N/N^2$ (plus the $N^{-3}$ events above), and since "everybody" is absorbing (M1), $S_k$ = everybody for all later $k$. (One step is not enough: after step 1, $P(U_F^{(1)}\ge1)\approx\mathrm{polylog}/N$ only.)

**Total time from $S_s$ with $|S_s|>b$:**
$$v\ \le\ k_1+2+k_3+3\ \le\ \frac{\ln\varphi}{\ln(\varphi-\delta)}\log_\varphi N+\log_\varphi\ln N+C(r,\delta),\qquad P(S_{s+v}\ne\text{all})\le C N^{-2}\ln^6N.$$
(The sparse growth uses that $X(S_s)\ge w_{\min}b\ge C_G\ln N$, which fixes $C_0$.) Lemma G(a)+(b) is exactly what the proof of Lemma SB used for $E_2$. **Status:** every inequality above is a binomial moment or a standard Chernoff bound on independent summands; (a) and (c) are the only places where an induction over generations is needed, and in both the per-step failure probability is $\le N^{-4}$ over $O(\ln N)$ steps. I have not written the constants of (c) and (d) to the last digit. They follow Chang's Phases II–III verbatim with the Fibonacci closed form.

---

## 7. Assembly and the constant (PROVED given 3–6)

Given $\varepsilon>0$. Choose $\epsilon,\delta$ small so that $\frac1{\ln(1/(\rho+\epsilon))}\le\frac1{\ln(1/\rho)}+\frac\varepsilon4$ and $\frac1{\ln(\varphi-\delta)}\le\frac1{\ln\varphi}+\frac\varepsilon4$. Put
$$s=\Big\lceil(1+\tau)\frac{\ln N}{\ln(1/\rho')}\Big\rceil,\ \ \rho'=\rho+\epsilon,\qquad t=s+v.$$
Then
$$\beta^\sigma_t\ \le\ P_\sigma\big(1\le|S_s|\le b\big)+\sup_{|S|>b}P_S\big(S_v\ne\text{all}\big)\ \le\ C\rho'^{\,s}b^{\kappa'}+N^{-3}+CN^{-2}\ln^6N\ \le\ N^{-1-\tau/2}$$
for large $N$ ($\rho'^s\le N^{-1-\tau}$, $b^{\kappa'}=\mathrm{polylog}$). And
$$t\ \le\ \frac{1+\tau}{\ln(1/\rho')}\ln N+\Big(\frac1{\ln\varphi}+\frac\varepsilon4\Big)\ln N+O(\ln\ln N)\ \le\ (c_2+\varepsilon)\ln N$$
for $\tau=\varepsilon\ln(1/\rho')/4$ (so that $(1+\tau)/\ln(1/\rho')\le1/\ln(1/\rho)+\varepsilon/2$) and large $N$. Multiply by $N+M$ (Section 2): $P(T_{\rm IAP}>t)\le(1+r)N\cdot N^{-1-\tau/2}\cdot\mathrm{polylog}=N^{-\eta}$ with any $\eta<\tau/2$, which is Proposition P and Theorem U2. $\blacksquare$

**Why the constant is $c_2=1/\ln\varphi+1/\ln(1/\rho)$.** Two clocks run in series: $s=\ln N/\ln(1/\rho)$ generations in which a founder's lineage may stay thin (each generation of thinness costs a factor $\rho$, and there are $N$ founders to pay for), then $\log_\varphi N$ generations in which a lineage that is no longer thin spreads at rate $\varphi$ to everybody.

---

## 8. What is rigorous and what is not (plain)

**Rigorous (on paper), modulo routine bookkeeping stated as such:** Theorem U2 for every fixed $r>0$, including the polynomial rate $N^{-\eta}$. Components in order of delicacy:
1. *Lemma W and its proof (Section 4)* is fully proved. The two standard facts used are Perron–Frobenius and the local contraction at an attracting fixed point; the global attraction of $[0,1)^2$ to $q$ is proved in Fact A(ii) by a transience argument that I have not seen written for the multitype case with extinction (the Scholar found no source for Lemma W in this setting: Tan 2025 and Kutsenko 2025 require $f(0)=0$ and are unrefereed preprints; I do not rely on them).
2. *The Poisson-to-binomial passage (Lemma D, D2)* is a clean one-line multiplicative domination. It handles only paths that stay below $K$; paths that exceed $K$ are handled by the sparse-growth lemma G(a), a *lower-tail* Chernoff statement (E2 of T009 in the other direction). I flag this combination ($E_1\cup E_2$ split) as the part of the proof to attack first: the SKEPTIC should check that the overshoot at $\varsigma$ does not matter (it only helps: larger $X$) and that G(a) really never uses an upper bound on $|S|$.
3. *Lemma G(b)–(d)* are Chang's Phases II–III on the exact chain. The risk is bookkeeping, not ideas; the numbers $C_0,C_G,\varepsilon_i$ are not computed.

**Not proved / only believed:**
- The *matching lower bound* $T_{\rm IAP}\ge(c_2-\varepsilon)\ln N$. It needs a second moment: with $s_-=(1-\tau)\ln N/\ln(1/\rho)$, $N\rho^{s_-}=N^{\tau}\to\infty$ founders have a lineage thin at $s_-$ (Lemma W is an upper bound; the matching *lower* bound $P(1\le|Y_s|\le b)\ge c\rho^s b^{\kappa}$ with $b=O(1)$ is the classical $P(1\le|Y_s|\le b_0)\asymp\rho^s$, Seneta–Vere-Jones/Joffe–Spitzer, not opened), and one needs two such lineages not to be destroyed by overlap (Chang's Lemma 19 analogue) and Theorem L (Lean, T015) for the slow spread. HOPED (second-moment details not attempted).
- $r$ enters only through $\rho(r)$ and constants; uniformity in $r\to0$ or $\infty$ is not claimed.
- The *finite-size offset* (next section) is a numerical regularity, not a theorem.

---

## 9. Numerics: first-moment thresholds $t_2(N)$ against exact simulation, $N\le10^4$ (CHECKED)

### 9.1 What was computed

- **Chain MC** (`intuitionist_T016_mc_chain.py`): the *exact* one-founder binomial chain, $2\cdot10^7$ ($N=100$) to $4\cdot10^7$ ($N=10^4$) and $3\cdot10^7$ ($N=10^5$) samples per founder sex, $r=1$; dead and full states dropped; gives $E\#\mathrm{bad}(t)=N\beta^F_t+M\beta^M_t$ with relative error $\le3\%$ down to $E\#{\rm bad}\approx0.05$ ($\ge100$ hits). $N=100$ agrees with the exact DP of T002 ($t_2=22.0$). No Poisson approximation, no truncation.
- **Exact pedigree simulation** (`intuitionist_T016_pedsim.py`): all $N+M$ present individuals tracked as bits (no sampling bias), the whole curve $\#\mathrm{bad}(t)$ recorded; $T_{\rm IAP}$ = first $t$ with no bad individual. Replicates: 2000, 1000, 600, 300, 120 for $N=10^2,3\cdot10^2,10^3,3\cdot10^3,10^4$.
- $t_2(N)$ := the $t$ where $E\#{\rm bad}(t)$ crosses $1$ (log-linear interpolation); also the crossing of $\ln2$ (the Poisson median).

### 9.2 Results ($r=1$)

| $N$ | $\log_\varphi N$ | $c_2\ln N$ | $t_2$ ($E=1$) | $t_2$ ($E=\ln2$) | exact $T_{\rm IAP}$ mean $\pm$ s.e. | median | tail ratio $E_{t+1}/E_t$ |
|---|---|---|---|---|---|---|---|
| $10^2$ | 9.57 | 17.62 | 22.01 | 22.65 | 23.06 $\pm$ 0.05 | 23 | 0.571 |
| $3\cdot10^2$ | 11.85 | 21.83 | 26.72 | 27.36 | 27.74 $\pm$ 0.07 | 27 | 0.573 |
| $10^3$ | 14.35 | 26.44 | 31.71 | 32.36 | 32.69 $\pm$ 0.09 | 32 | 0.576 |
| $3\cdot10^3$ | 16.64 | 30.64 | 36.25 | 36.90 | 37.14 $\pm$ 0.12 | 37 | 0.568 |
| $10^4$ | 19.14 | 35.25 | 41.17 | 41.80 | 42.05 $\pm$ 0.20 | 42 | 0.571 |
| $10^5$ | 23.92 | 44.06 | 50.42 | 51.04 | (not run: exact pedigree too heavy) | | 0.569 |

($N=10^5$: chain MC only, $3\cdot10^7$ samples per sex, 380 hits at the crossing; the sampled-lower-bound value of Session I at $10^5$ is 50.0, consistent with $t_2+1\approx51.4$ for the exact IAP once the known downward bias of K-sampling is allowed for.)

**Findings.**
1. **$T_{\rm IAP}\approx t_2+0.9$ to $1.05$** (E=1 crossing), or $t_2^{\ln2}+0.25$ to $0.4$, for $N$ from $10^2$ to $10^4$, drifting slowly *down* with $N$ ($1.05,1.02,0.98,0.89,0.88$). So the first-moment threshold predicts the exact mean IAP to about one generation, and the median to within the integer lattice. The residual is a clumping effect: near the median $P(T>t)$ lies below $1-e^{-E\#{\rm bad}(t)}$ (e.g. $N=10^4$, $t=42$: empirical $0.392$, Poisson $0.461$, bound $\min(1,E)=0.617$) and the three agree in the tail (e.g. $N=10^3$, $t=40$: $0.005$, $0.011$, $0.011$; at $N=10^4$ the tail is noise-limited with 120 replicates). The bound $P_{\rm emp}(T>t)\le\min(1,E\#{\rm bad}(t))$ holds in every row up to sampling noise (1 to 2 replicates in the far tail). Bad individuals come in clumps (a bad individual's thin lineage makes its parents bad too), which lowers $P(\text{some bad})$ relative to Poisson.
2. **Rate.** The geometric-mean tail ratio $E\#{\rm bad}(t+1)/E\#{\rm bad}(t)$ (over $t$ with $E<0.3E_0$ and $\ge200$ hits) is $0.568$ to $0.576$ for all $N$, against $\rho=0.5645$: consistent at the 1 to 2 percent level (MC error of a ratio from 200 to 1000 hits is of that size). I do not claim to see a correction to the pure $\rho^t$ law.
3. **Consistency with Craftsman's hybrid** (T002 `craftsman_T002_iap.py`): $23,32,42$ at $N=10^2,10^3,10^4$ against my exact-chain $t_2+1$: $23.0,32.7,42.2$. With Session I's exact runs $22.8,32.9,42.10$ vs mine $23.06,32.69,42.05$.
4. **Pedigree vs chain identity** (Section 2): mean $\#{\rm bad}(t)$ in the pedigrees against the chain's $E\#{\rm bad}(t)$:

| $N$ | $t=5$ | $t=10$ | $t=15$ | $t=20$ | $t=25$ |
|---|---|---|---|---|---|
| $10^2$ | 123.23 / 123.29 | 120.81 / 120.80 | 43.85 / 43.73 | 3.16 / 3.14 | 0.18 / 0.18 |
| $10^3$ | 1227.5 / 1227.6 | 1204.4 / 1205.0 | 1203.1 / 1203.7 | 588.9 / 588.3 | 46.54 / 46.17 |
| $3\cdot10^3$ | 3680 / 3681 | 3613 / 3614 | 3612 / 3610 | 3402 / 3402 | 571.8 / 570.7 |
| $10^4$ | 12275 / 12269 | 12039 / 12043 | 12037 / 12031 | 12028 / 12030 | 6847 / 6843 |

(pedigree / chain; agreement at the $10^{-3}$ level, the Monte Carlo error.) This is the exact-chain assumption (E1) tested end to end on the real pedigree up to $N=10^4$.
5. **Other sex ratios**, $N=1000$ (chain MC $10^7$, 300 pedigrees): $r=0.25$ ($M=250$): $t_2=29.99$, exact $T_{\rm IAP}=31.10\pm0.13$; $r=4$ ($M=4000$): $t_2=32.72$, $T_{\rm IAP}=33.58\pm0.12$. Again $T_{\rm IAP}\approx t_2+1$.

### 9.3 The offset: $t_2=c_2\ln N+\log_\varphi\ln N+C$ (CHECKED on $10^2\le N\le10^4$; BELIEVED beyond)

| $N$ | $t_2-c_2\ln N$ | $\log_\varphi\ln N$ | difference $C_1(N)$ |
|---|---|---|---|
| $10^2$ | 4.38 | 3.17 | 1.21 |
| $3\cdot10^2$ | 4.89 | 3.62 | 1.27 |
| $10^3$ | 5.28 | 4.02 | 1.26 |
| $3\cdot10^3$ | 5.61 | 4.32 | 1.28 |
| $10^4$ | 5.92 | 4.61 | 1.31 |
| $10^5$ | 6.35 | 5.08 | 1.28 |

The difference is constant to $\pm0.05$ over three decades ($10^2$ to $10^5$); free least squares $t_2=a\ln N+b\log_\varphi\ln N+c$ over the six points gives $a=3.78$ (theory $c_2=3.827$), $b=1.21$ (theory 1), $c=0.76$ (the three parameters are strongly correlated; the fixed-$a,b$ table is the cleaner statement). The raw slope of $t_2$ against $\ln N$ is $4.06$ to $4.11$ (depending on the lower cutoff $N\ge10^2,\,3\cdot10^2,\,10^3$), about 7 percent above $c_2$, and equals $c_2+1/(\ln N\,\ln\varphi)\approx3.83+0.30$ at $N=10^3$: **not** a failure of the constant. This is also the reason Session I's exact slope fits (3.68 sampled, a biased lower bound; our exact runs 4.1) sat below/above $3.83$ in a confusing way.
**Explanation (BELIEVED, mechanism clear).** At the IAP threshold the number of bad founders is $O(1)$; each is a lineage that stayed thin for $s\approx\ln N/\ln(1/\rho)$ generations and then spread *like a typical lineage* ($W=O(1)$): there is no "best of $N$" selection among them (that is what makes the MRCA offset smaller than $\log_\varphi\ln N$; cf. the tower-MGF discussion of T009–T013). A typical lineage needs $\log_\varphi(N\ln N)$ generations to cover everybody (Lean `Fib.lean: coverTime_seed`: $N\ln N\le\varphi^k<\varphi^2N\ln N$), hence the extra $\log_\varphi\ln N$. In Theorem U2 this term is invisible ($O(\ln\ln N)=o(\ln N)$). So the *sharp* IAP conjecture (BELIEVED, not proved) is
$$T_{\rm IAP}=c_2\ln N+\log_\varphi\ln N+O_P(1),\qquad\text{in contrast with }T_{\rm MRCA}=\log_\varphi N+o(\ln\ln N)\ \text{(window of T009)}.$$
The offsets for other $r$ at $N=1000$ ($-0.91$ at $r=0.25$, $2.25$ at $r=4$ versus $1.26$ at $r=1$) show that the $O(1)$ depends on $r$.

---

## 10. Where the proof is weak, and what to do next

1. **Attack list for the SKEPTIC.** (i) Lemma W step 2: the claim $y_u\ge c_1\mathbf1$ with $c_1$ independent of $\lambda$; (ii) Fact A(ii) (transience of finite sets $\Rightarrow$ $f^n(w)\to q$); (iii) the $E_1/E_2$ split in Lemma SB: that Corollary D2 is applied only to the set of paths with all $|S_k|\le K$, which is legitimate because the inequality is pathwise; (iv) Lemma G(c): the multiplicative Chernoff constant $m_0$ and the shifted recursion.
2. **Lean.** Nothing here is in Lean. Reusable already: `ellF_closed`, `coverTime_bounds` (Phase II arithmetic, `Fib.lean`), `golden_h1/h2` (weight identity (6.1)), `card_layers_step` (exact chain). Missing and not realistic: Lemma W (analysis at a fixed point). A feasible *new* Lean statement from this note, if wanted: Lemma D (the binomial-to-Poisson pointwise inequality) and Corollary D2, which need only `Nat.choose_le_pow_div`, `one_sub_le_exp_neg`.
3. **The thin-lineage lower bound** (existence half of the IAP law) is the real remaining gap; the first-moment data (rate $0.57$, offset constant, $T_{\rm IAP}-t_2\approx1$) strongly suggest $T_{\rm IAP}=t_2+O_P(1)$, but a second-moment proof (two independent thin founders) is not attempted.
4. **A test that could break the offset claim:** run the chain MC to $N=10^6$ (needs importance splitting; the plain MC at $N=10^5$ is below) and check $C_1(N)$ stays at $1.3\pm0.1$; a drift like $\ln\ln\ln N$ would show as $C_1$ growing by $>0.3$ between $10^4$ and $10^6$.

## 11. Files

- `intuitionist_T016_mc_chain.py` (chain Monte Carlo), `intuitionist_T016_pedsim.py` (exact pedigree, all bits), `intuitionist_T016_analyse.py`, `intuitionist_T016_offset.py`, `intuitionist_T016_rcheck.py`, `intuitionist_T016_lemmaW_chain.py`, `intuitionist_T016_constants.py` (rho(r), c2(r), Lemma D check).
- Data: `data/intuitionist_T016_{mc,ped}_N*_r*.json`, `data/intuitionist_T016_analysis.json`, `data/intuitionist_T016_ped.out`.
