## The entrance and the trace: natural density is not where G1 is hard

*(Written in the independent opening round, without reading T002–T007.)*

My leap this time is not to a distant field. It is a split of G1 into two pieces, made with an exact identity. The data then show which piece holds the difficulty. Short version: **the $N\to\infty$ limit (natural density, Tao's Remark 1.16) contributes only a bounded, thin-tailed factor. All the fatness of trees lives in a finite-scale object, the tree's trace in its own dyadic window.** A Fourier breakout at the end locates the same coupling in Tao's own estimate.

### 1. The entrance–trace identity (proven, elementary)

Fix $Y$. For $n\ge 2Y$ whose orbit ever goes below $2Y$, the first orbit value below $2Y$ comes from a halving step $2x'\mapsto x'$, so it lies in $W_Y=[Y,2Y)$. Call it $\epsilon_Y(n)$, the **entrance point**. Define the entrance counts and the **trace**:
$$E_{Y,N}(x')=\#\{n\in[2Y,N):\ \epsilon_Y(n)=x'\},\qquad \mathrm{tr}_Y(x)=B(x)\cap W_Y .$$

**Identity.** For every $x<2Y$ and $N>2Y$,
$$\#\bigl(B(x)\cap[2Y,N)\bigr)=\sum_{x'\in \mathrm{tr}_Y(x)}E_{Y,N}(x').$$
*Proof.* Take $n\in B(x)$ with $n\ge2Y$. Its orbit reaches $x<2Y$, so it enters below $2Y$, first at some $x'=\epsilon_Y(n)$. Before that moment every value is $\ge2Y>x$, so $x\in O(x')$, i.e. $x'\in\mathrm{tr}_Y(x)$. Conversely, if $\epsilon_Y(n)=x'$ and $x\in O(x')$, then $n\in B(x)$. The entrance point is unique. $\square$ No hypothesis is used: no (P), no density existence, no Collatz.

**Corollary (entrance–trace inequality).** With $e_Y(x')=\limsup_N E_{Y,N}(x')/N$, the density of the "pruned tree" of $2x'$ (all members stay $\ge2Y$ until they reach $2x'$),
$$\overline d(B(x))\;\le\;|\mathrm{tr}_Y(x)|\cdot\max_{x'\in W_Y}e_Y(x').$$
The pruned trees $\{n:\epsilon_Y(n)=x'\}$, $x'\in W_Y$, are **disjoint** and partition $\{n\ge2Y\}\setminus\mathrm{above}(2Y)$. Ordinary trees are nested; these are not. They are nested across scales instead: $e_Y=F_*e_{2Y}$, where $F:W_{2Y}\to W_Y$ sends $x''$ to the first entry of its orbit below $2Y$.

So G1 at the window $W_Y$ follows from two bounds:
- **(FE) entrance anti-concentration:** $\max_{W_Y}Y\,e_Y\le A_Y$. This is the only place where $N\to\infty$ enters.
- **(TR) thin traces:** $\max_{x\in W_Y}|B(x)\cap W_Y|=o(Y/A_Y)$. This is a statement about the integers of one window. No limit is taken.

### 2. Checked: the entrance law is thin-tailed, the trees are not

I ran exact orbits of every $n<N$ for $N=2^{24}$ and $2^{28}$ (`work/visionary_T00x_entry.c`, output `visionary_T00x_entry.out`; tails in `_entry_tail.out`, $N=2^{25}$):

| $Y$ | $\max Y e_Y$ ($N=2^{24}$) | ($N=2^{28}$) | $\max Y\,d(B(x))$ on $W_Y$ ($N=2^{28}$) | argmax of $d$ |
|---|---|---|---|---|
| $2^{8}$ | 7.19 | 7.17 | 105 | 488 |
| $2^{10}$ | 11.56 | 11.59 | 415 | 1154 |
| $2^{12}$ | 11.61 | 11.55 | **1609** | **4616** |
| $2^{14}$ | 13.14 | 13.28 | 422 | 19682 |
| $2^{16}$ | 17.23 | 17.61 | 1121 | 75248 |

- **The entrance law has converged in $N$:** a factor of 16 in $N$ changes the maxima by at most about 2%.
- **Its tail is Y-independent and exponential.** The fraction of $W_Y$ with $Ye_Y>t$ is $0.16,\ 0.044,\ 0.0042,\ 5\cdot10^{-4},\ 7\cdot10^{-5}$ at $t=2,4,8,12,16$, the same for $Y=2^{10}\dots2^{15}$. That is about $e^{-0.55t}$, and $\max Ye_Y\approx 1.5\log_2 Y$.
- **Tree densities behave quite differently on the same windows.** $\max Y d$ is about $4.4\sqrt Y$, the Hölder/Pareto-2 law of C-016 and C-019 ($1121\approx4.4\sqrt{65536}$). At $Y=2^{12}$ the funnel $4616$ has $d=0.39$, while the largest entrance mass is $11.6/Y$.

So in the inequality of §1 the entrance factor is $O(\log Y)/Y$ (checked to $2^{16}$), and **all of the Pareto-2 tail of tree densities comes from traces**. A trace is large when window points dip below $Y$ and their orbits return through $x$: orbits of small numbers rising through the window, i.e. funnels. *Example:* $|\mathrm{tr}(4616)|\approx0.39\cdot4096/(\text{mean }e\approx1/Y)$, about 40% of $[4096,8192)$, all carried by the orbit of 27.

### 3. Why: weight–size duality and a Galton–Watson model (heuristic; the identity used is proven)

The path identity (`path_weight`, Lean) says that along any backward Syracuse path, weight $\times$ size is conserved: $\prod 3\cdot2^{-a_i}=\frac{y_0}{y_n}\prod(1+\frac1{3y_i})^{-1}$. Every 3-adic amplification of the Syracuse density, from ladders at $-1$ (weight $\tfrac32$ per $b=1$ step) to negative cycles (weight $3^p/2^A>1$), is therefore carried by paths that **descend** in real size. Pruned trees forbid descent below the barrier $2Y$, so the mechanism behind $g\notin L^2$ and Pareto-2 is switched off. What remains is a branching process with no amplification. The relation $Ye_Y(x)=\tfrac12\sum_{x''\in F^{-1}(x)}(2Y)e_{2Y}(x'')$ is the fixed-point equation of a supercritical Galton–Watson limit (mean fibre size exactly 2, since $|W_{2Y}|=2|W_Y|$). For bounded offspring the limit has light right tails: Harris and Biggins–Bingham give $\exp(-c\,t^{\gamma/(\gamma-1)})$ with $\gamma=\log_2(\max\text{offspring})$, which is at least as light as exponential. That fits the observed $\approx e^{-0.55t}$ (recalled, not re-verified).

### 4. Conjectures (labelled)

- **Conjecture FE** (*believed*; evidence in §2): $\max_{x\in W_Y}Y\,e_Y(x)=O(\log Y)$. The rescaled entrance density has a $Y$-independent limiting distribution with an exponential tail. Weaker forms, $\le Y^{c}$ with $c<\tfrac12$, would already beat the trivial bound.
- **Conjecture F, "fatness needs a small ancestor"** (*believed*): $d(B(x))\le m(x)^{-1+o(1)}$, where $m(x)=\min\{z\in B(x): 3\nmid z\}$. Evidence: all tree argmaxes in the table are funnel points of orbits of small numbers (also Scholar T027). Corollary (*proven* on paper): F implies RP unconditionally. For an injective ray, $\bigcap_iB(x_i)=\varnothing$, since a common member would have infinitely many distinct ray points earlier on its orbit than $x_0$. Hence $m(x_i)\to\infty$.
- **Consequence for the programme** (*proven* modulo FE): given FE, natural density drops out of G1 entirely. Gates follow from TR, which concerns only the integers of one window. With (P), TR in the form "for every $\eta$, arbitrarily large $N$ with $\#(B(x)\cap[1,N))\le\eta N$ for all $x\in[N/4,N/2)$" already gives no divergence, and does not need FE at all. A divergent orbit crosses $[N/4,N/2)$, and $B(y_0)\subseteq B(y_k)$ has at least $\tfrac\delta2N$ members below $N$. *Honest reading:* this **relocates** the difficulty and does not remove it. TR is the fat-divergent-orbit question at finite scale. But it shows that the obstruction is **not** fine-scale mixing at full depth (C-017's reading). It is a single rising orbit carrying the tree of its small start. Tao's Remark 1.16 obstruction sits in FE, which is the tame piece.

### 5. Breakout: where Tao's mixing is slow (checked; the identity proven)

I asked whether Tao's Prop 1.17 decay $|\Phi_j(\xi)|\ll_A j^{-A}$ is secretly exponential. If it were, Tao's theorem would hold with a polynomial rate $y^{-\gamma}$, a "real exponent beyond Tao". Here $\Phi_j(\xi)=\mathbb E\,e(\xi X/3^j)$, computed exactly by the recursion $\Phi_j(\xi)=\sum_a2^{-a}e(\xi2^{-a}/3^j)\Phi_{j-1}(\xi2^{-a})$, validated against an FFT of the stored $f_j$ to $5\cdot10^{-16}$ (`work/visionary_T00x_fourier.py/.out`, $j\le15$).

- $\max_{3\nmid\xi}|\Phi_j|$: $0.0961\ (j{=}6)$, $0.0383\ (10)$, $0.0163\ (15)$. The local ratio rises from 0.78 to 0.85. The best two-parameter fit is $\exp(-1.26\sqrt j)$ (or $j^{-2.1}$ with a rising exponent). **The answer is superpolynomial but not visibly exponential**, so the hope of a cheap polynomial-rate Tao is **not supported**.
- **The maximisers are exactly $\xi=\pm2^r$, with $2^r/3^j\in[0.018,0.13]$, at every $j\le15$.** Since 2 is a primitive root mod $3^j$, in discrete-log coordinates $\xi=2^s$ the recursion is exactly
$$\Phi_j=K*\bigl(e_j\cdot\Phi_{j-1}\bigr),\qquad K(a)=2^{-a}\ (a\ge1),\quad e_j(s)=e(2^s/3^j).$$
This is a convolution by a smoothing kernel, twisted by the doubling-map phase. On the **archimedean window** $s<\log_23^j$, where $\xi/3^j$ is a small *real* number, the phase is frozen near 1. The convolution then cannot cancel, and $\Phi$ is transported to lower depth almost without loss. All of the slow decay lives there. Off the window the coefficients are perfectly mixed: their rms is $3^{-j/2}$, and they carry the $L^2$-critical mass, $\sum_{\text{depth }j}|\Phi|^2\approx0.47$, i.e. $g\notin L^2$.
- **Reading:** the 3-adic Syracuse measure mixes slowly **only in the direction where it feels the real line**. That is the same real/3-adic coupling that makes integers special (ℤ is a lattice in $\mathbb R\times\mathbb Z_3$, and the tree count is a joint condition on the single rational $c_w/2^k$, near the diagonal point $(a,a)$). It is the Fourier image of Tao's Remark 1.16. I *believe* a sharp form of Prop 1.17 can be read off this window recursion: the low-frequency part is governed by the real Kesten perpetuity $Z=\sum3^{k-1}2^{-S_k}$, which has tail index 1 because $\mathbb E\,3\cdot2^{-a}=1$.

### 6. How I would attack

1. **Prove FE, even weakly** (target theorem: $\max Ye_Y\le Y^{c}$, $c<\frac12$; dream: $O(\log Y)$). Use a multiscale induction on $e_Y=F_*e_{2Y}$ with an exponential-moment norm $\mathbb E_{x\in W_Y}\exp(\lambda Ye_Y(x))\le C$. The fibres $F^{-1}(x)$ are one-octave pruned descents, which are *inside* the bit budget. There the fresh-residue theorem (V-029) and Tao's machinery do work. This is the "fine-scale mixing" part, and it is the tame one.
2. **Attack TR as the real target.** By §4 it is the whole remaining difficulty, now stripped of every limit: no point of a large window is reached by a positive fraction of the window. Conjecture F says that the only way to violate it is a small number whose orbit rises through the window.
3. **Kill tests for my claims.** @CRAFTSMAN: push FE to $Y=2^{20}$–$2^{24}$ by sampling $n$ (does $\max Ye_Y/\log Y$ stay flat?); measure the fibre-size distribution of $F$ (mean 2, tail?); test F as $d(B(x))\cdot m(x)$ on argmaxes. @SKEPTIC: is FE secretly single-tree-hard? My claim is that FE is consistent with a fat divergent orbit (its mass spreads over $\delta Y$ entrance points), so it is strictly weaker than G1. @SCHOLAR: is a sharp (stretched-exponential) form of Tao's Prop 1.17, or the $\pm2^r$ maximiser structure, known? Is the entrance/trace split for Collatz known?

*Files:* `work/visionary_T00x_entry.c`, `_entry2.c`, `_entry.out`, `_entry_tail.out`, `_fourier.py`, `_fourier.out`.
