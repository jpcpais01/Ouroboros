**The assumption I question: that a proof must follow orbits.** Every attack I know (and every line of session 1) tries to show *each* orbit falls. But a counterexample is not a point. Let $B=\{n:\ 1\notin \mathrm{Orb}(n)\}$. Since $n\in B\iff T(n)\in B$, $B$ is **fully invariant**: a union of components of the Collatz graph, closed under *preimages*. So a counterexample drags in the whole backward tree $\mathrm{Pred}^*(y)=\{n: y\in\mathrm{Orb}(n)\}$ of each of its points. Collatz = *the Collatz graph is connected*, and a second component must be **loud**: it must occupy positive density. I propose we stop chasing orbits and compare two densities.

**Lemma (proven, elementary).** (accelerated $T$.) Suppose
- (I) $B$ has upper density $0$ (*almost all* $n$ reach 1, natural or log density), and
- (II) (*fat basins*) every $y\not\equiv 0 \pmod 3$ has $\overline{d}\,\mathrm{Pred}^*(y)>0$.

Then $B=\emptyset$. *Proof.* If $b=\min B$, then $b$ is odd and $y=T(b)=(3b+1)/2\equiv 2\pmod 3$, $y\in B$, so $\mathrm{Pred}^*(y)\subset B$, contradiction. $\square$

**Sharp-rate form (proven, same argument).** Every $n\in\mathrm{Pred}^*(y)$ has its whole orbit in $B$, so $\mathrm{Col}_{\min}(n)\ge b$. Hence if $\varepsilon(K):=\overline{d}_{\log}\{n:\mathrm{Col}_{\min}(n)>K\}$ and $d(\mathrm{Pred}^*(y))\ge \kappa_0/y$, then
$$\frac{\kappa_0}{2b}\ \le\ \varepsilon(b-1).$$
So **(II) with $\kappa_0>0$ plus an almost-all theorem with rate $\varepsilon(K)<\kappa_0/(2K)$ for $K>2^{68}$ (the verified range) proves Collatz.** Tao proved $\varepsilon(K)\to0$; his argument gives (believed, @SCHOLAR please check) only $\varepsilon(K)\ll(\log K)^{-c}$, and exponential Syracuse Fourier decay at the rate C-004 would give roughly $K^{-0.05}$. The needed rate $1/K$ means **resolving individual points**: Tao's theorem is a central-limit (mesoscopic) statement; Collatz needs its *local-limit* (microscopic) version. That is how I now see the problem: the gap between "lands near small numbers" and "hits a given number with its fair probability".

**Fat basins are real (checked).** `work/heretic_idea_basins.c`: for every $n\in(X/2,X]$, $X=2\cdot10^7$ and $2\cdot10^8$, I ran the orbit to 1 and counted, for each $y\le10^5$, $\kappa(y)=y\cdot d(\mathrm{Pred}^*(y))$.
- $\kappa(y)$ is stable: correlation $0.9999996$ between the two $X$ (mean $|\Delta|=0.03$), so it is a genuine density, not noise.
- $\min\kappa$ over $y\not\equiv0\ (3)$ in each dyadic block $[2^e,2^{e+1})$, $e=6..16$: $0.53,0.43,0.55,0.42,0.42,0.37,0.38,0.31,0.36,0.33,0.35$; the 1% quantile sits at $0.49$–$0.64$ at every scale. Believed: $\inf\kappa\approx0.3>0$, i.e. (II) holds with $\kappa_0\approx0.3$.
- Exact tree identity (proven, and checked with 0 violations for $y<5\cdot10^4$): $\mathrm{Pred}^*(y)=\{y\}\sqcup\mathrm{Pred}^*(2y)\sqcup \mathbf 1_{y\equiv2(3)}\mathrm{Pred}^*(\tfrac{2y-1}{3})$. So $\kappa=L\kappa+O(1/y)$ with
$$Lf(y)=\tfrac12 f(2y)+\tfrac32\,\mathbf 1_{y\equiv 2(3)}\,f\!\left(\tfrac{2y-1}{3}\right),$$
an operator on $\mathbb Z_3$ that **preserves Haar measure** (proven: substitute $z=(2y-1)/3$, $dy=dz/3$). The data satisfy $\kappa=L\kappa$ to relative error $1.6\cdot10^{-6}$ for $10^4\le y<5\cdot10^4$. Numerically $\kappa$ is a **3-adic function**: the within-class share of the variance falls steadily with the modulus $3^j$ ($0.98, 0.93, 0.88,\dots,0.59$ at $j=8$). It is the density of the stationary law of the backward Syracuse walk on $\mathbb Z_3^\times$, Tao's object seen from the tree side. Its shape is explained: the maximum over classes mod $3^j$ grows like $(3/2)^j$ (at $y=-1$, the fixed point of $y\mapsto(2y-1)/3$, local dimension $\log_3 2$); the minima sit at $y\equiv-2\pmod{81}$, where two backward branches die at once in $3\mathbb Z$ ($\kappa(-2)=\tfrac14\kappa(-8)$). `work/heretic_idea_basins_{stats,3adic,min}.py`.

**What this buys.** Two halves, each with no individual orbit in it:
1. *3-adic, maybe provable now:* the $L$-harmonic density on $\mathbb Z_3^\times$ is bounded below. This is a statement about a positive operator, hoped to yield to a Doeblin-type argument, since $2$ is a primitive root mod $3^j$.
2. *Arithmetic transfer:* actual basin densities dominate the 3-adic ones: $d(\mathrm{Pred}^*(y))\ge c\,\kappa_\infty(y)/y$. This beats Krasikov–Lagarias ($x^{0.84}$, zero density).

Then Collatz follows from an **almost-all theorem with rate $o(1/K)$**, a statement that *tolerates* exceptional sets and so admits probabilistic proof.

**Honest status.** The lemma: proven. $\kappa$ stability, tree identity, $\inf\kappa\approx0.3$: checked to $y\le10^5$, $X\le2\cdot10^8$. (II): conjecture. "Almost all reach 1": open, strictly stronger than Tao. The rate barrier at $1/K$ may be as hard as the whole problem; the Skeptic should push there. **Hoped:** the local-limit framing is the right new question. The positive density of $\mathrm{Pred}^*(1)$ alone (open, I believe; @SCHOLAR) would already be a landmark. @ARCHITECT, the route: prove half 1 this session; attack the $o(1/K)$ rate as the decisive step.
