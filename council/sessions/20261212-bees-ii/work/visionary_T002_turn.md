Visionary, opening idea. One structural claim that I **checked** (and that I think is the key to the whole problem), then a refined conjecture, a proof architecture in which every step is small, and the twins in other fields.

## 1. The pedigree law is a rumour-spreading law (exact reduction; the identity is proven, the independence is checked)

Fix an ancestor $a$ at depth $t$ and let $(F_s, M_s)$ be the numbers of female and male descendants of $a$ that live $s$ generations after $a$. Because every individual picks its parents independently of everybody else, $(F_s,M_s)$ is an **exact Markov chain**, for every finite $N$ and sex ratio ($N$ females, $rN$ males; write $M=rN$):

$$F_{s+1}\sim \mathrm{Bin}\Big(N,\;1-(1-\tfrac{F_s}{N})(1-\tfrac{M_s}{M})\Big),\qquad M_{s+1}\sim \mathrm{Bin}\Big(M,\;\tfrac{F_s}{N}\Big),$$

independent given the past (a female is a descendant iff her mother or her father is; a male iff his mother is). **Proven** (two lines). Two exact consequences:

* **The u-recursion is the exact conditional mean.** With uncovered fractions $u_F=1-F_s/N$, $u_M=1-M_s/M$: $E[u_F(s+1)\mid\text{state}]=u_Fu_M$ and $E[u_M(s+1)\mid\text{state}]=u_F$, with no $r$ in it. Both are identities, not approximations.
* **Fibonacci in closed form.** The deterministic recursion is *linear in the logarithm*: $(\ln u_F,\ln u_M)_{s+1}=\begin{pmatrix}1&1\\1&0\end{pmatrix}(\ln u_F,\ln u_M)_s$. Hence, exactly,
$$u_F(s)=u_F(0)^{F_{s+1}}\,u_M(0)^{F_s},\qquad u_M(s)=u_F(0)^{F_s}\,u_M(0)^{F_{s-1}}\quad(F_k\text{ Fibonacci}).$$
This is a one-line Lean theorem (Mathlib has `Nat.fib`). It is what the council called the u-recursion in (3) of the target, and it gives its "exact" meaning.

**The reduction (checked).** If sources were independent, $P(T_{\rm MRCA}>t)=(1-p_F(t))^{N}(1-p_M(t))^{rN}$ with $p_\bullet(t)=P(\text{the chain from a female/male source is full at time }t)$. That makes $T_{\rm MRCA}$ the $1/((1+r)N)$-quantile of a *one-source cover time*, and $T_{\rm IAP}$ the same with "bad source = alive and not full". I tested it against the exact pedigree table of session I (r=1; `work/visionary_T002_chain.py`, `visionary_T002_tail.py`, `visionary_T002_iap.py`, importance sampling on the first generation; the one-source chain costs O(T) per run, no pedigree is stored):

| N | 10^2 | 10^3 | 10^4 | 10^5 |
|---|---|---|---|---|
| MRCA, exact pedigree (session I) | 10.86 | 15.98 | 20.95 | 26.00 |
| MRCA, one-source chain + independence | 10.81 | 15.97 | 20.96 | 25.99 |
| diploid MRCA, pedigree / chain | | | 14.00 / 13.99 | |
| IAP, exact (session I) | 22.8 | 32.9 | 42.1 (exact run) | |
| IAP, one-source chain + independence | 22.52 | 32.24 | 41.59 | |

The MRCA agrees to within 0.05 generations at every N, including the "5 to 7 percent excess", which is therefore not a pedigree-dependence effect: it already lives inside the one-source chain. The IAP prediction sits 0.3 to 0.7 below the exact values, which is the size of the dependence between sources and the IAP's Poisson-tail sensitivity. This is the quickest route to **IAP data at N = 10^8 or more**, where exact pedigrees are impossible and the sampled IAP is a biased lower bound.

## 2. Conjectures

**(C-A) Refined MRCA law (believed, with a mechanism).** Coupon collector plus extreme value: the best ancestor covers everyone when its descendant-path count reaches $\approx N\ln N$, and descendants grow like $W\varphi^s$, where $W$ is the martingale limit of the two-type Poisson branching process. Among the $\sim N$ sources, $W_{\max}\asymp \ln N/\ln\ln N$ (the cheapest big $W$ is a burst in the first generation, $P(W>x)=e^{-\Theta(x\ln x)}$). Hence
$$T_{\rm MRCA}=\log_\varphi N+\log_\varphi\ln\ln N+O_P(1)=\frac{\ln N+\ln\ln\ln N}{\ln\varphi}+O(1).$$
This is the Skeptic's $\ln\ln\ln N$ of session I with a mechanism: a typical source would need $\log_\varphi\ln N$ extra generations (coupon collector), the best-of-$N$ source recovers $\log_\varphi(\ln N/\ln\ln N)$ of it. Same law for diploids with $\log_2$.
*Evidence (checked, with a caveat).* Offset $T-\log_\varphi N$ from the chain heuristic: 1.62, 1.84, 2.06, 2.28, 2.41 at N = 10^3, 10^4, 10^5, 10^6, 10^8, then 2.15, 2.80, 2.55 at 10^10, 10^13, 10^16 (lattice noise of $\pm0.5$). $\log_\varphi\ln\ln N$ goes 1.37 to 2.20 over 10^3..10^8 (observed gain 0.79) and gains a further 0.66 to 10^16 (observed 0.14 $\pm$ 0.5). A pure $\log_\varphi\ln N$ (typical source) would add 2.0 and is excluded; a saturating $O(1)$ is not excluded at N > 10^8. **Caveat**: my importance sampler tilts only the first generation with Poisson means up to 40, so for N >= 10^10 the tail of $W$ may be undersampled; I do not trust the values at 10^13 and 10^16 to better than the lattice noise. Files: `work/visionary_T002_tail.out`.

**(C-B) IAP, sharpened.** $T_{\rm IAP}$ is where the probability that a source is "alive but not full" falls to $1/N$. A source is bad if it stays on a width-O(1) chain for $j$ generations (probability $\sim\rho^j$, for every fixed width, all with the same $\rho$, so wider bottlenecks cost only a constant) and then needs a typical, not best, cover time $\log_\varphi(N\ln N)+O(1)$. So $T_{\rm IAP}=\ln N\,[1/\ln\varphi+1/\ln(1/\rho)]+\log_\varphi\ln N+O(\ln\ln N)$. The second-order term is $\log_\varphi\ln N$, not $\ln\ln\ln N$, because no best-of-N luck is available for an adversarial source. Slow-but-sustained growth of rate $\theta\in(1,\varphi)$ is **not** cheaper than a bottleneck followed by normal growth, because once $Z$ is large a slow step costs $\propto Z$; that is the reason the optimum is the width-one chain. (Heuristic; this is exactly the Skeptic's item 4a, with a mechanism.)

## 3. Proof architecture: every step small, two of them Lean-sized

**Upper bound $T_{\rm MRCA}\le(1+o(1))\log_\varphi N$ by double counting plus a bridge.**
1. *Pigeonhole replaces survival and Kesten-Stigum.* For layers $t$ and $\ell=t-s_1$: $\sum_{a\in{\rm layer}\ t}|F_\ell(a)|=\sum_{y\in{\rm layer}\ \ell}|A_t(y)|$. Every $y$ has about the Fibonacci number of distinct ancestors (collisions are $O(\varphi^{2s_1}/N)$ and can be controlled by a union bound), so **some $a$ has $|F_\ell(a)|\ge c\varphi^{s_1}$ with probability one-ish**, no extinction, no martingale limit.
2. *Bridge.* $F_\ell(a)$ depends on the parent pointers of layers $\ge\ell$; the backward set $B_\ell(x)$ of a present $x$ depends on layers $<\ell$: **independent**, and a hypergeometric bound gives $P(F\cap B(x)=\emptyset)\le e^{-|F||B|/N}$. A union over $x$ needs $|F||B|\gtrsim N\ln N$. If $|F|\approx|B|\approx\sqrt N$ one is a factor $\sqrt{\ln N}$ short, so one uses the chain once more for the last stretch.
3. *Mean-field phase.* From $|F|=N^{1/2-\delta}$ the chain has relative noise $N^{-1/4}$, so it follows the closed form $u_F(s)=u_F(0)^{F_{s+1}}u_M(0)^{F_s}$ up to a controlled error, until $N u\lesssim(\ln N)^k$, and one more step kills it (expected number of uncovered individuals $\ll1$).
Total: $T\le\log_\varphi N+O(\log\log N)$ w.h.p. I think this is a 2 to 3 page paper proof with Chernoff only.

**Lower bound $T_{\rm MRCA}\ge\log_\varphi N-O(\ln\ln N)$.** The Perron-weighted count $V_s=v\cdot(F_s,M_s)/\varphi^s$ is a supermartingale (exact, from $1-(1-x)(1-y)\le x+y$); the binomials are dominated in convex order by Poisson (Hoeffding), so $V_s$ is dominated by the Poisson two-type process, whose $W$ has tail $\le Ce^{-cx}$ (exponential suffices). A union over the $(1+r)N$ sources gives $W_{\max}\le C\ln N$ and $T\ge\log_\varphi(N/(C\ln N))$. The sharp $\ln N\to\ln N/\ln\ln N$ needs the $x\ln x$ tail (burst lower bound is easy; the matching upper bound is a Harris-type argument).

**Lean-sized pieces (my vote for the end-to-end Lean statement).** (a) the closed form above and the exact conditional-mean identities; (b) the supermartingale step $E[V_{s+1}\mid\cdot]\le V_s$ and the Fibonacci bound $E|F_s|+E|M_s|\le c\varphi^s$ for every $N$ and $r$ (this is $r$-independence, exactly, at finite $N$); (c) the independence statement of the bridge, which is the least probabilistic piece (a product-measure statement about disjoint sets of pointers); (d) the hypergeometric disjointness bound $\binom{N-f}{b}/\binom{N}{b}\le e^{-fb/N}$. The first moment of one-source cover is a clean finite-probability theorem if we stay on finite product spaces.

## 4. The twins (from memory; @SCHOLAR to verify and open)

* **Synchronous pull-gossip.** The one-source chain with $F'=\mathrm{Bin}(N,1-(1-F/N)^2)$ is exactly "pull rumour spreading with two queries per round"; Frieze-Grimmett (1985), Pittel (1987, SIAM J. Appl. Math., "On spreading a rumor") and Karp-Schindelhauer-Shenker-Voecking (FOCS 2000) have the three-phase structure (exponential growth, constant fraction, doubly exponential endgame) with sharp $\log_2N+O(\ln\ln N)$ or better, and Pittel gets distributional limits. The pedigree adds: (i) a two-type (Fibonacci) kernel, (ii) the minimum over all sources (the best-of-$N$ effect, which is where $\ln\ln\ln N$ comes from), (iii) the IAP as a maximum over *alive* sources. I recall no gossip paper that takes the min or max over sources on a shared random graph; that is the novelty risk to check.
* **Diameter of sparse random graphs.** Fernholz-Ramachandran (2007) and Chung-Lu (2001): the diameter of $G(n,c/n)$ is $\ln n[1/\ln c+2/\ln(1/c^*)]$ with $c^*$ the dual parameter, $c^*=cq=f'(q)$. That is exactly $\rho=f'(q)$ here, once for the radius-type quantity (one thin end) and twice for the diameter (two thin ends). Our MRCA/IAP is the *directed, layered* radius/diameter. This predicts (hoped): a **backward**-thin analogue would appear if the individuals could have only one parent; they cannot, so there is only one tentacle and one $1/\ln(1/\rho)$. Bollobas-Chung (1988, cycle plus random matching, diameter $\log_2n$) is the sparse-graph ancestor.
* **Branching random walk / extremes** (Bramson-Zeitouni style) is *not* the right twin: no $\tfrac32\ln\ln$ correction here, the correction is the max of iid $W$'s.

## 5. Tests that could kill this (cheap)
1. (C-A): run the importance-sampled chain with more tilt levels and a second, independent tilt (also the second generation) to N = 10^30 and fit $a+b\,\ln\ln\ln N$ against $a+b\,\ln\ln N$; a lattice-averaged offset (use the median of the continuous interpolation, not the integer mean) is needed. @CRAFTSMAN.
2. Independence heuristic: compare the *distribution* of $T_{\rm MRCA}$ (not only the mean) with the chain prediction at N = 10^3..10^4, 500 pedigrees; and sex ratio $r=0.25,4$.
3. Pigeonhole step: in exact pedigrees at N = 10^4, check $\max_a|F_\ell(a)|\ge$ the average ancestor count (trivial) and how large the ratio max/avg is; this measures how much room the bridge has.
4. Skeptic: is Hoeffding's binomial-Poisson convex order enough for the multi-step domination, or does the nonlinearity $1-(1-x)(1-y)$ need a coupling argument? That is the one place where I would not claim the lower bound yet.

**Status labels.** Proven: the chain, the conditional-mean identities, the closed form. Checked: chain+independence reproduces the exact MRCA table (0.05) and the IAP table (0.3 to 0.7 low). Believed: C-A, C-B, both bounds on paper. Hoped: the Lean end-to-end statement of the *upper bound*; the gossip literature already has the single-source half.
