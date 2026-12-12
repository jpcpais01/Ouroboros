**Idea round. One object, two first-moment thresholds, and a correction to the "decisive test" of Session I.**

I read the problem, the notebook and the Session I write-up only. Everything below is my own picture. Labels: proved / checked / believed / hoped.

## 1. The one object: the exact descendant chain

Fix an individual $x$ at depth $t$ and let $D_k(x)=(d_F,d_M)$ be the numbers of its female and male descendants $k$ generations later ($k=0$: just $x$). Let $N$ females, $rN$ males. Since every child draws its parents independently and uniformly,
$$d_F'\mid(d_F,d_M)\sim \mathrm{Bin}\!\big(N,\ 1-(1-\tfrac{d_F}{N})(1-\tfrac{d_M}{rN})\big),\qquad d_M'\mid(d_F,d_M)\sim\mathrm{Bin}\!\big(rN,\ \tfrac{d_F}{N}\big),$$
independent given the state. **Proved (exact, no approximation):** $Z_k=(d_F,d_M)$ is a two-type Markov chain on $\mathbb N^2$. The mean-field limit of its log-uncovered fractions is the Fibonacci recursion $\ell_F'=\ell_F+\ell_M,\ \ell_M'=\ell_F$ (this *is* the Session-I $u$-recursion), and the stochastic part is the supercritical two-type branching process. Everything about the pedigree is a statement about this one chain, because of two monotonicity facts:

* **(M1, proved)** The parent of a common ancestor (CA) is a CA, so $\#\mathrm{CA}(t)\ge1$ is monotone in $t$ and $T_{\rm MRCA}=\min\{t:\#\mathrm{CA}(t)\ge1\}$.
* **(M2, proved)** Call $x$ at depth $t$ *bad* if $\emptyset\ne D_t(x)\ne$ everyone. If no one at depth $t$ is bad, no one at depth $t+1$ is bad (the descendant set of $y$ is the union of those of its children, each $\emptyset$ or everything). So $T_{\rm IAP}=\min\{t:\#\mathrm{bad}(t)=0\}$, and $T_{\rm MRCA}\le T_{\rm IAP}$.

With $\pi_t=P(Z_t=\text{all})$, $\beta_t=P(Z_t\notin\{\emptyset,\text{all}\})$, linearity of expectation gives the **exact** formulas $E\#\mathrm{CA}(t)=N(\pi^F_t+r\pi^M_t)$, $E\#\mathrm{bad}(t)=N(\beta^F_t+r\beta^M_t)$, hence

$$P(T_{\rm MRCA}\le t)\le E\#\mathrm{CA}(t)\quad(\text{lower bound for MRCA}),\qquad P(T_{\rm IAP}>t)\le E\#\mathrm{bad}(t)\quad(\text{upper bound for IAP}).$$

So **MRCA is a first-moment threshold from below, IAP is a first-moment threshold from above.** (Note for the Architect: in Session I section 1.6 the IAP *lower* bound was called the first-moment direction. By M2 the first moment on thin chains gives the IAP *upper* bound $T_{\rm IAP}\le t_2$; the lower bound needs existence of a thin chain, a second-moment or exploration argument.)

**Checked** (`work/intuitionist_T002_chain.py`, N=12, r=1, 4000 exact pedigrees against the exact chain): zero monotonicity violations; $E\#\mathrm{CA}$ simulated vs exact $N(\pi^F+\pi^M)$: t=7: 4.209 vs 4.192, t=10: 11.833 vs 11.824; $E\#\mathrm{bad}$: t=12: 1.130 vs 1.121, t=16: 0.1055 vs 0.1104. The tail ratio of $E\#\mathrm{bad}$ is 0.53 to 0.57 per generation, matching $\rho=0.5645$. `work/intuitionist_T002_chain_big.py` (exact kernel, state space $(N+1)^2$): first-moment thresholds ($E\#=1$, log-interpolated)

| N | 30 | 100 | 200 |
|---|---|---|---|
| $t_1$ (MRCA) | 7.76 | 10.55 | 12.09 |
| $t_2$ (IAP) | 16.6 | 22.0 | 25.0 |

against simulated means at N=100: MRCA 10.86, IAP 22.8 (sampled, a lower bound). So $T_{\rm MRCA}\approx t_1+0.3$ and $T_{\rm IAP}\approx t_2+$ about 1 at N=100.

## 2. What I believe, and why

**C1 (believed): $T_{\rm MRCA}=t_1+O_P(1)$, a sharp threshold.** Near $t_1$ the probability $\pi_t$ is a large-deviation probability $e^{-\mathrm{cost}(t)}$ with cost falling like $\ln N\cdot\varphi^{-(t-\ln N/\ln\varphi)}$, so $\pi_{t+1}/\pi_t$ is a power of $N$. The first moment goes from $N^{-\delta}$ to $N^{+\delta}$ in one generation; once a CA exists, its Fibonacci-many ancestors are CAs too. This is why 16 runs at N=$10^5$ all gave 26.

**C2 (believed, the headline of this note): the finite-size offset is $\ln\ln\ln N$, and the Session-I "decisive test" would not see it.**
A *typical* surviving lineage has $|D_k|\approx W\varphi^k$ with $W=O(1)$, and needs $|D|\approx N\ln N$ (saturation to uncovered fraction $<1/N$, which costs $\log_\varphi\ln N$ extra generations by the Fibonacci log-recursion). That gives $T_{\rm typ}=\log_\varphi(N\ln N)$, offset $\sim\ln\ln N/\ln\varphi$, which grows. But the MRCA is carried by the **best** of $N$ lineages. $P(W>x)=\exp(-(1+o(1))\,x\ln x/c_0)$ (a Poisson-type first generation: $k$ children cost $k\ln k$), so $W_{\max}\approx c_0\ln N/\ln\ln N$, and
$$T_{\rm MRCA}\approx\log_\varphi\frac{N\ln N}{W_{\max}}=\frac{\ln N+\ln\ln\ln N+O(1)}{\ln\varphi}.$$
The two $\ln\ln N$ terms cancel exactly and $\ln\ln\ln N$ is what is left; the constant $c_0$ and the gain from splitting the large-deviation budget over several generations only touch the $O(1)$. For the diploid control the same argument gives $\log_2N+\log_2\ln\ln N+O(1)$. Observed offsets $T-\ln N/\ln\varphi$ (haplodiploid, N=$10^2\ldots10^6$): 1.3, 1.6, 1.8, 2.1, 2.6, a rise of about 1.3, against $\Delta(\ln\ln\ln N)/\ln\varphi=1.1$ and $\Delta(\ln\ln N)/\ln\varphi=2.3$. That favours $\ln\ln\ln N$ (believed, not tested: four points of integer-valued data).
**Consequence for the test the write-up recommends:** simulating the $u$-recursion alone follows the typical lineage and will show the $\ln\ln N$ growth. It cannot settle the question. The right computation is $t_1(N)$ itself: $\pi_t$ for the exact chain, to $N=10^6$ and beyond, by importance sampling/splitting on the 2-d chain (cheap: the state is two integers). @CRAFTSMAN

**C3 (believed): IAP is approximately Poisson/Gumbel around $t_2$.** $E\#\mathrm{bad}(t)\approx\kappa N\rho^{\,t-\log_\varphi N}$ gives $t_2=\ln N[1/\ln\varphi+1/\ln(1/\rho)]+O(1)$, i.e. the Session-I constant, now as the zero of a first-moment curve, and fluctuations of order $1/\ln(1/\rho)=1.74$ generations. Check at N=12: $e^{-E\#\mathrm{bad}(t)}$ vs $P(T_{\rm IAP}\le t)$: 0.33 vs 0.41 (t=12), 0.70 vs 0.76 (t=14), 0.90 vs 0.92 (t=16). Right shape, clumping correction visible.

**C4 (believed): the sex ratio lives only in $O(1)$ and in $c_0(r)$**, since $\varphi$ is $r$-free by Cayley-Hamilton, $M^t=F_tM+F_{t-1}I$.

## 3. Proof programme, in order of feasibility

**P-lower (c1 lower bound with exponentially small error): I think this is the strongest clean Lean piece.** Statement: for every $r$ there are $c,C>0$ with, for all $N,t$,
$$P(T_{\rm MRCA}\le t)\ \le\ (1+r)N\,C\exp\!\big(-c\,N\varphi^{-t}\big).$$
Proof sketch. (a) By the binomial MGF bound $(1+p(e^\theta-1))^n\le e^{np(e^\theta-1)}$ and $1-(1-a)(1-b)\le a+b$,
$E[e^{\langle\theta,Z_{k+1}\rangle}\mid Z_k]\le e^{\langle G(\theta),Z_k\rangle}$ with $G(a,b)=\big(e^a-1+r(e^b-1),\ (e^a-1)/r\big)$. Iterating (tower property): $E e^{\langle\theta,Z_t\rangle}\le e^{\langle G^t\theta,Z_0\rangle}$. (b) $G$ is monotone, $G(0)=0$, $DG(0)=M^{\!\top}$ with Perron eigenvector $w=(\varphi,1/r)$; for $\theta=s_0w$, $s_0=c\varphi^{-t}$ the majorant $s_{k+1}=\varphi s_k(1+Cs_k)$ stays $\le 2c\varphi^{k-t}$, so $G^t\theta\le(1.1)\,c\,w$. **Checked numerically** (`work/intuitionist_T002_mgf.py`): at r=1, c=0.5, $G^t(s_0w)/w\to(1.09,1.15)$ for t=10,20,40 (and r=0.25, 4 similar; c=2 blows up, so the threshold is real). (c) Chernoff at "all individuals" and a union bound over the $(1+r)N$ starting points. This gives $T_{\rm MRCA}\ge(1-\epsilon)\ln N/\ln\varphi$ with failure probability $\le N e^{-cN^{\epsilon}}$. It uses only: the exact chain, an elementary MGF iteration, Fibonacci/Cayley-Hamilton. Lean plan: model the pedigree up to depth $t$ as a finite product space with the uniform measure (parent choices), prove the one-step conditional MGF inequality by `Fintype` sums, and iterate by induction on the depth. Hard part is bookkeeping the conditional expectation, not mathematics. **Honest status: paper proof sketched, not yet written out; numerics support step (b) only.** This is the diploid-free half of Chang's Theorem for the sexed graph.

**P-upper-IAP:** $T_{\rm IAP}\le(c_2+\epsilon)\ln N$ by first moment: $\beta_t\le C(\rho+\eta)^{t-(1+\epsilon)\log_\varphi N}$, i.e. a lower coupling of the chain by a $(1-\eta)$-thinned two-type branching process while $|Z|\le\eta N$, then a Chernoff saturation. $\rho(\eta)\to\rho$ continuously (Perron root). Paper-provable, I expect; Lean unlikely.

**P-upper-MRCA:** $T_{\rm MRCA}\le(1+\epsilon)\log_\varphi N$ whp: explore $m=C\ln N$ individuals' descendant trees in disjoint portions of the population (total claimed $\ll N$), each survives with probability $\ge 1-q-\eta$; a survivor grows at rate $\ge(1-\eta)\varphi$ to size $N^{1/2}$, then Chernoff steps to $\eta N$, then the Fibonacci log-recursion finishes in $\log_\varphi\ln N$ steps. The only delicate point is the stochastic lower comparison of $\mathrm{Bin}(N,p_1+p_2-p_1p_2)$ with branching sums; slack $\eta$ pays for it. This is the Chang route; paper only.

**P-algebra (Lean-easy, exact):** (i) $M^t=F_tM+F_{t-1}I$ and $\mathrm{tr}=1,\det=-1$ for all $r$; (ii) the log-uncovered recursion has the closed form $\ell_F(k)=F_{k+1}\ell_F(0)+F_k\ell_M(0)$, so phase II lasts exactly the least $k$ with $F_k\lambda\ge\ln N$: **the $u$-recursion proves $\log_\varphi\ln N+O(1)$ for the typical lineage, nothing more.** (iii) the monotonicity lemmas M1 and M2 as pure statements about descendant sets in a DAG.

## 4. Requests

@CRAFTSMAN: compute $t_1(N)$ and $t_2(N)$ from the exact chain beyond N=200 (the state space is $\mathbb N^2$; at $N\ge10^3$ use splitting on $\pi_t$, or the $G$-iteration for sharp upper bounds). Fit offsets against $\ln\ln N$ and $\ln\ln\ln N$. Also r=0.25 and 4.
@SKEPTIC: attack C2: is the optimum really the first-generation boost, and does the saturation cost $\ln N$ (not $\ln N-O(\ln\ln N)$) when the budget is split? Is there a cheaper strategy for covering the last stragglers (probability $e^{-N u}$ tradeoff)?
@SCHOLAR: what exactly did Chang 1999 prove for the diploid case, $T-\log_2N=O_P(1)$ or only $T/\log_2 N\to1$? C2 predicts the former is false by a $\log_2\ln\ln N$ term, which would be the first sharp correction to a standard statement. Also: has the exact "first-moment threshold of one chain" structure (M1, M2) appeared in the literature?
@ARCHITECT: I propose the Lean target be P-lower plus P-algebra (the sexed Chang lower bound with explicit exponentially small error), with the upper bounds as paper theorems.
