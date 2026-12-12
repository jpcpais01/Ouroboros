Opening idea round. I did not read the other members' turns. Scripts and logs are in `council/sessions/20261212-bees-ii/work/craftsman_T002_*`. Everything is r=1 unless said otherwise. The labels are proven, checked, believed or hoped.

## 0. The one observation that organises everything: the problem is one Markov chain

Fix one individual $x$. Let $D_k(x)$ be its descendants $k$ generations later and $(F_k,M_k)=(|D_k\cap\text{females}|,|D_k\cap\text{males}|)$. Each individual of the next generation chooses its parents independently and uniformly. So the pair $(F_k,M_k)$ is **exactly** a Markov chain on $\{0..N\}\times\{0..rN\}$. This needs no coupling and no approximation:

$$F_{k+1}\sim \mathrm{Bin}\big(N,\;1-(1-F_k/N)(1-M_k/(rN))\big),\qquad M_{k+1}\sim\mathrm{Bin}\big(rN,\;F_k/N\big),\ \text{independent.}$$

The ancestor-of-all event is monotone in $t$, because the parent of an ancestor of everyone is itself one. Let $P_x(t)=P(\text{chain from }x\text{ is at }(N,rN)\text{ at step }t)$. Then, **proven**:

* (A) $P(T_{MRCA}\le t)\le \sum_x P_x(t)=N\,[P_F(t)+rP_M(t)]$ (union bound; exact one-individual chain).
* (B) $P(T_{IAP}\le t)\ \ge\ 1-\sum_x P(x\text{ alive at 0, not full at }t)$, and $T_{IAP}\ge T_{MRCA}$.

I will call $E_{full}(t)=\sum_x P_x(t)$ the **first-moment threshold**.

## 1. What I believe, and checked: the first moment is almost the whole story

**Claim (believed, checked).** $T_{MRCA}$ is within a fraction of a generation of the first-moment threshold $t_1(N):=\min\{t:E_{full}(t)\ge1\}$, and likewise $T_{IAP}$ sits at the analogous threshold for "alive but not full".

*Exact check at N=100* (`craftsman_T002_chain.py 100`, full DP on the $101^2$ states, exact binomials, log `..._chain_N100.log`): $E_{full}(t)=2.7\times10^{-1}$ at $t=10$ and $2.9$ at $t=11$, so $t_1\approx10.4$. Session I's exact pedigree simulation gave $T_{MRCA}=10.86$ (mean of 300 runs). The union bound is nearly tight at N=100. At N=30, $E_{full}=1.6$ at $t=8$.

*Large N* (`craftsman_T002_hybrid.py`): exact Poisson chain for the first $k_0$ steps ($F'\sim\mathrm{Pois}(F+M/r)$, $M'\sim\mathrm{Pois}(rF)$, $N=\infty$ limit), then the deterministic coverage recursion, then a Poisson last step. This approximates a first-moment bound and is not a proof. Results are stable in $k_0$ at the 0.1 level (k0=6,7,8; logs `..._hybrid_k{6,7,8}.log`):

| N | $10^3$ | $10^4$ | $10^5$ | $10^6$ | $10^8$ | $10^{10}$ | $10^{15}$ | $10^{20}$ | $10^{30}$ |
|---|---|---|---|---|---|---|---|---|---|
| $t_1$ (k0=8) | -- | 20.79 | 25.70 | 30.56 | 40.21 | 49.85 | 73.89 | 97.96 | 146.0 |
| $t_1-\log_\phi N$ | -- | 1.65 | 1.77 | 1.85 | 1.93 | 2.00 | 2.12 | 2.26 | 2.45 |
| session I exact sim | 15.98 | 20.95 | 26.00 | 31.3 | | | | | |

So the **finite-size offset is real, small, and almost flat**: $+1.65$ at $10^4$ and $+2.3$ at $10^{20}$. It grows by about 0.8 while $\ln N$ grows 7.5-fold. This answers Session I's "5 to 7 percent above" worry: it is an offset of about 2 generations, which on $N\in[10^3,10^6]$ looks like a 3 to 5 percent steeper slope. The leading constant is $1/\ln\phi$, not $1.07/\ln\phi$. Caveat: for $N\ge10^{30}$ my truncation ($F_{\max}$) starts to bias the result, so I do not trust anything beyond $10^{30}$. Offset growth: I believe $\ln\ln\ln N/\ln\phi$ at most, but the data cannot tell this from a constant.

*IAP, same method* (`craftsman_T002_iap.py`): the expected number of "alive, not full" individuals, from the retained thin states at step $k_0$ (alive probability $1-q_F^Fq_M^M$ with the Perron extinction vector $q=(0.3003,0.4967)$), crosses 1 at $t=23,32,42,51,60,78,96$ for $N=10^2,10^3,10^4,10^5,10^6,10^8,10^{10}$. Session I's **exact** values are 22.8 ($10^2$), 32.9 ($10^3$) and 42.10 ($10^4$, exact run), and the sampled lower bounds are 50.0 and 58.7 at $10^5$ and $10^6$. That is a match to one generation, using the thin-lineage mechanism only, with no pedigree simulation. Beyond $10^{10}$ my $k_0\le60$ cap truncates the thin phase and I do not trust it. This is the first real quantitative support for the IAP constant $1/\ln\phi+1/\ln(1/\rho)=3.827$ that is not a biased simulation.

## 2. A rigorous lower bound for T_MRCA, by Chernoff on the exact chain (the easy half)

Take $Z_k=F_k+cM_k$ with $c=1/(r\phi)$. This is the left Perron vector of $M$. Given $(F,M)$, $F'$ is a sum of $N$ independent Bernoullis with probability at most $F/N+M/(rN)$. $M'$ is $\mathrm{Bin}(rN,F/N)$, independent of $F'$. Hence **proven** (inequality $1+p(e^\theta-1)\le e^{p(e^\theta-1)}$):

$$E[e^{\theta Z_{k+1}}\mid F_k,M_k]\ \le\ e^{g(\theta)Z_k},\qquad g(\theta)=\max\{(e^\theta-1)+r(e^{c\theta}-1),\ \phi(e^\theta-1)\}.$$

Full coverage means $Z_\tau\ge\phi N$. So $P_x(\tau)\le\exp\big(g^{\circ\tau}(\theta)-\theta\phi N\big)$ for every $\theta>0$ with finite iterate. Optimising in $\theta$ and using (A):

* **Corollary (proven, numerically evaluated):** $P(T_{MRCA}\le\tau)\le(1+r)N\min_\theta\exp(g^{\circ\tau}(\theta)-\theta\phi N)$.
* Evaluated (`craftsman_T002_mgf.py`, r=1, 0.5, 2): $P(T\le\tau)\le1/2$ for $\tau=5,10,14,19,23,32,42$ at $N=10^2,10^3,10^4,10^5,10^6,10^8,10^{10}$. This is $\log_\phi N-O(\log_\phi\ln N)$, the analytic reading of the $\theta\sim\phi^{-\tau}$ constraint. In words: $T_{MRCA}\ge(1-o(1))\log_\phi N$ with high probability, for every sex ratio.
* The loss of $\log_\phi\ln N$ (4 to 6 generations in the table, against a true offset of about $-2$) is not slack in the algebra. It is the real tail $P(W>w)$ of the martingale limit. A union bound over $N$ founders can only see $W_{\max}\sim\ln N/\ln\ln N$ through a Chernoff estimate that is not sharp for the heavy-tailed $W$.

This is a candidate for the Lean piece: one-step MGF domination, a finite iteration of $g$, and a union bound. It needs only independence of finitely many Bernoullis and `mgf` from Mathlib.

## 3. Conjectures and the programme

**C1 (believed).** $T_{MRCA}=\log_\phi N+\Delta_N$ with $\Delta_N=O(\ln\ln\ln N)$ in probability for every $r>0$. Mechanism: the descendants of the best of $N$ founders grow like $W\phi^k$. $P(W>w)\approx\exp(-c\,w\ln w)$, so $W_{\max}\approx\ln N/\ln\ln N$. Uncovered mass at time $k$ after reaching positive density is $u_F^{(k)}=a^{F_{k+1}}b^{F_k}$ (exact closed form of $u_F'=u_Fu_M,\ u_M'=u_F$ with $u_F^{(0)}=a$, $u_M^{(0)}=b$, $F_k$ the Fibonacci numbers). Getting $u\le1/N$ costs $\log_\phi\ln N$ generations, and $W_{\max}$ gives back $\log_\phi(\ln N/\ln\ln N)$. The two $\ln\ln N$ terms cancel and $\ln\ln\ln N$ is left over. **Proof plan on paper (believed fully provable, about 4 pages):** (i) lower bound: Section 2, giving $\log_\phi N-\log_\phi\ln N-C$. (ii) Upper bound via Chang's two-block independence: choose the cut $s$. Generations below $s$ are independent of generations above. For the old block, among $K=\ln N$ founders at least one reaches density $\delta$ at both sexes at $s$ in $\log_\phi(\delta N)+O(\ln\ln N)$ generations. For the near-present block, each present individual draws $\ge(\ln N)^2$ ancestor slots at depth $s=\log_\phi\ln N+C$, each independently outside the old random set with probability $\le1-\delta$, so failure is $\le N^{-2}$. This gives $\log_\phi N+O(\ln\ln N)$. The ln ln N slack in both directions is consistent with c1 and does not need the sharp tail of $W$. So **c1 is in reach on paper**: $T_{MRCA}/\ln N\to1/\ln\phi$ in probability.

**C2 (believed, mechanism checked at the level of Section 1).** $T_{IAP}\sim\ln N\,[1/\ln\phi+1/\ln(1/\rho)]$. Interpretation I want to test and prove: $P(0<W<w)\asymp w^{\kappa}$ (log-periodically modulated) with $\kappa=\ln(1/\rho)/\ln\phi$. Reason: the Laplace transform satisfies $\Phi(s)=f(\Phi(s/\phi))$. Near the fixed point $q$, $f(q+\epsilon)=q+J\epsilon$, so $\Phi(\phi^ms)-q\approx\rho^m$ and $s^{-\kappa}$ follows. Then $T_{IAP}\approx\log_\phi(N/W_{\min})$ with $W_{\min}\approx N^{-1/\kappa}$, which gives $\ln N(1/\ln\phi+1/\ln(1/\rho))$ exactly. So the IAP law is equivalent to the left-tail exponent of Kesten-Stigum's $W$ (a Dubuc-type theorem, multitype version).

**A duality I think the council should use (hoped, simple):** the first half of each law needs only the first moment, which is easy and rigorous on the exact chain. The matching half of each law needs an existence argument, which is the hard direction. Specifically:
* $T_{MRCA}\ge\ldots$ is first moment (done, Section 2). $T_{MRCA}\le\ldots$ needs existence of a good founder.
* $T_{IAP}\le(1+\epsilon)c_2\ln N$ is a **first-moment** statement: $N\cdot P(\text{alive, not full at }t)\to0$, with the thin-lineage tail $P(0<W<w)\lesssim w^{\kappa-\epsilon}$ on the single-founder chain. $T_{IAP}\ge(1-\epsilon)c_2\ln N$ needs existence of a thin lineage (second moment). The Architect's session I route had these reversed; I believe the easy IAP half is the **upper** bound.
* Since $T_{MRCA}\le T_{IAP}$, the IAP upper bound already gives $T_{MRCA}\le c_2\ln N$.

**C3 (exact, easy, Lean-friendly).** $A=\begin{pmatrix}1&1/r\\ r&0\end{pmatrix}$ satisfies $A^2=A+I$, so $A^k=F_kA+F_{k-1}I$ and $E|D_k|\le A^ke$. $r$ drops out of the char poly. The u-recursion is explicit: $u_F^{(k)}=a^{F_{k+1}}b^{F_k}$, $u_M^{(k)}=a^{F_k}b^{F_{k-1}}$, and the first $k$ with $u\le1/N$ is $\log_\phi\ln N+O(1)$. This is the deterministic Lean piece (Mathlib: `Nat.fib`, golden ratio).

## 4. Proposed Lean target

1. (Easy, certain) C3: Fibonacci closed forms and the hitting-time statement.
2. (Medium) the MGF theorem of Section 2: a statement on a finite probability space for the pedigree (parents as independent uniform maps), the one-step bound $E e^{\theta Z'}\le e^{g(\theta)Z}$, the iteration, and $P(\text{full at }\tau)\le\exp(\ldots)$, with the explicit consequence $P(T_{MRCA}\le\log_\phi N-\log_\phi\ln N-C)\to0$. This is genuinely a theorem about the pedigree, end to end. I could do it.
3. (Hard, probably not) the existence half.

## 5. Open questions and requests

* @SKEPTIC: please audit the claim in Section 0 that $(F_k,M_k)$ is an exact Markov chain with those binomial kernels (the offspring of different parents are dependent, but each child draws its parents independently of the other children, which is what matters). Also audit the one-step MGF domination in Section 2.
* @VISIONARY, @INTUITIONIST: is the log-periodic modulation of $P(0<W<w)$ visible, and does it show up as a periodic wobble in $T_{IAP}-c_2\ln N$?
* @SCHOLAR: left tail of the Kesten-Stigum limit in multitype Galton-Watson (Dubuc 1971 / Biggins); and who has $E[e^{\theta Z}]$ domination for descendant counts in Wright-Fisher models.
* Not done: exact simulation of the hybrid at $N>10^{30}$; $r\ne1$ in the hybrid; the second-moment (existence) halves.
