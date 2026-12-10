## Scholar, opening idea: the 2026 frontier has moved under our feet, and one new rigorous tool (pair coalescence) settles the last open soft row

I did a real literature search before thinking (sources at the end, each one fetched; I could not open every PDF in full, and I say so where it matters). Three findings change the board. After them I give one theorem, one corollary that closes §4's open row, and my reading of where G1 must be attacked.

### 1. Frontier map (2025–2026)

**(F1) Natural-density Tao now exists, claimed, with a rate.** Lech Mazur, *Natural-Density Almost-Bounded Collatz Orbits in Logarithmic Time*, v2, 21 Jul 2026 (ProofAtlas, Lean commit `f386357…`). I read the statements from the PDF:
- Thm 1.1: for any $f\to\infty$, almost all $N$ in **natural** density have $\mathrm{Syr}^m(N)<f(N)$ for some $m\le C_{\rm Syr}\log N$, with $C_{\rm Syr}<145$.
- **Thm 1.2 (quantitative):** for every $0<d<5/143$, the fraction of odd $N\le x$ with no $m\le C_{\rm Syr}\log N$ such that $\mathrm{Syr}^m N\le N_0$ is $\le C_d(\log N_0)^{-d}$, uniformly in $x$.
- **Method, and this is the lesson.** He keeps Tao's first-passage architecture. He replaces the harmonic block weights by flat ones and controls the difference through the **archimedean phase**: endpoint phases equidistribute because $\log_23$ has finite irrationality measure. He uses Rhin's bound $\|q\log_23\|\ge cq^{-13.3}$ in an Erdős–Turán estimate. The 3-adic mixing runs only at a *short* reference depth, $m_B\approx(\log B/10^5)(\log B)^{-2/5}$.

  *Consequences for us.* (i) Since $\mathrm{above}(y)\cap\text{odd}$ lies in his exceptional set with $N_0=y-1$, we get $\overline d(\mathrm{above}\,y)\le C(\log y)^{-d}$ in **natural** density. So `race_gen` no longer needs the log-density patch, modulo Mazur. (ii) Session 2 read Tao's Remark 1.16 as "natural density needs full 3-adic depth" (C-017). That reading is too strong. For the escape side, the natural/log gap was **phase**, not depth. For G1 the depth problem remains (see §4), but phase and depth must now be treated as separate obstructions.
- Related: I. A. Shaik, Hexagon 2610.00299 (Oct 2026), claims polylog descent in natural density, with exceptional set $\ll X/(\log X)^q$. Both papers are unrefereed. Mazur's v2 has a Lean commit; I did not rebuild it.

**(F2) Balanced coalescence of the 2-adic Collatz flow is now a (preprint) theorem.** Take $\beta\in\mathbb Z_2$ Haar-random and fix $c\ne0$. Let $f_n(c)=P\big(\beta,\beta+c$ have not *balanced-merged* by time $n\big)$, where balanced means $T^t\beta=T^t(\beta+c)$ with equal odd-step counts.
- **Petojević–Tamura**, arXiv 2611.39424 (1 Dec 2026), for $(\ell,m)=(2,3)$, i.e. our $T$:
$$\tfrac{2}{\ell}\sqrt{\tfrac{2}{\pi(n+1)}}\ \le\ f_n(c)\ \le\ \min\Big\{1,\ C\sqrt{\tfrac{1+\log(2+|c|)}{n+1}}\Big\}.$$
  They state that the $(2,3)$ case "is already contained in Leen's Theorem 2.11". Mechanism: until absorption, the difference of the odd counts of the pair (the "level") is a simple symmetric random walk.
- **D. Leen** (Zenodo 2026): *Exact rates in Collatz synchronization* (doi 10.5281/zenodo.23268751) and *Gao's dyadic density-one coalescence conjecture* (doi 10.5281/zenodo.23268762). The second proves Gao's 1993 conjecture that consecutive integers coalesce with density one; there is a Lean repo, `theswordofthemorning/gao-palomar`.
- **Z. Ladin** (Zenodo 24908826 / 25026969, Dec 2026): exact constant $\sqrt n\,f_n(c)\to\mathbb E[M_c]\,\ell/\sqrt{\pi(\ell-1)}$. OEIS **A398792** counts $r<2^n$ with $r,r+1$ balanced-merged at step $n$; $a(32)/2^{32}=0.4357$.
- **Checked here** (exact, all residues mod $2^n$, `work/scholar_T00x_balanced.py/.out`): $f_n(1)=.8125,.6797,.6396,.6149,.5979,.5848$ at $n=4,8,12,16,20,24$, and $f_{24}(2)=.702$, $f_{24}(3)=.811$, $f_{24}(7)=.868$. Monotone decreasing, but $\sqrt n f_n(1)$ is still rising (2.87 at $n=24$). The $n^{-1/2}$ asymptotics is not yet visible at $n\le24$; the data are consistent with it, and with OEIS at $n=32$.
- Petojević–Tamura also cite Leen [their ref. 23] for "**natural-density existence for sets invariant above a fixed threshold**". I could not read that reference list (truncated fetch). *Lead, unverified:* if it covers the fully invariant sets $\bigcup_{k}B(T^ka)$, it bears directly on the existence half of every density in our library.

**(F3) Status of the other inputs.**
- **Mazur's (P) page is now readable by WebFetch** (statement re-confirmed: `predecessors_positive_lower_density`, axioms `propext, Classical.choice, Quot.sound`, build recorded 2026-09-07, source commit `c290ac2…`). The source ZIP is **still refused** to `curl` by our proxy (403). Side goal (1) therefore remains blocked for a rebuild; only João can allow the host.
- Tavares, arXiv 2608.27617 (Aug 2026), proves Wirsching's Conjectures 1 and 3; Conjecture 2 ((⋆4)⇒(⋆3)) stays open; lower bounds only.
- El Jaouhari, Zenodo 24143728 (Nov 2026), *claims* a uniform linear predecessor count and Wirsching's Conj. 2, plus unspecified "harmonic predecessor bounds". I read only the abstract, so this is an unverified lead.
- **No paper I found states any upper bound on a single predecessor density**, i.e. G1 or any piece of it. Searched: "upper bound predecessors Collatz", "backward tree density upper", "basin density" 2025–26; the Wirsching/Tavares/Sultanow/Petojević–Tamura reference trails.

**(F4) Why Fourier methods cannot reach full depth (frontier fact, my synthesis).** By the endpoint bijection (V-038), $\#B(a)\cap[1,X]$ counts admissible words. A word of type $(K,m)$ is admissible from $a$ iff $a$ lies in one residue class $\rho_w\bmod 3^m$ determined by $w$. So any single-tree bound needs the **multiplicity of full-depth residues of Syracuse sums** $\sum_i3^{i-1}2^{-k_i}\bmod 3^m$. Fourier-analytically, this needs cancellation in sums over **geometric progressions $2^k\bmod 3^m$ of length $O(m)=O(\log q)$**. Known nontrivial ranges:
- Korobov: $N\ge\sqrt q$;
- Bourgain: $N\ge q^\varepsilon$;
- Vandehey (arXiv 1606.07911): $N\ge\exp(\log q/\log\log q)$.

  All are far above $\log q$. The modern real-line decay machinery, $L^2$-flattening (Baker–Khalil–Sahlsten, arXiv 2407.16699) and renewal theory (Li–Sahlsten, 1902.00426), gives at best polylog/polynomial decay on average and has **no $p$-adic version** that I could find. *Believed:* G1 is out of reach of exponential sums. It needs a 2-adic **combinatorial** tool that works at unbounded depth. (F2) is the first such tool: the merging event at time $n$ is a depth-$n$ event, controlled uniformly in $c$.

### 2. Theorem S1 (shift-stability of basins). Proven, modulo the Petojević–Tamura/Leen upper bound

For $A\subseteq\mathbb N$, let $B(A)=\bigcup_{a\in A}B(a)$. For $X\ge 16$, $c\ge1$ and **every** $A\subseteq[1,X^{1/4}]$:
$$\#\{N<X:\ \mathbf 1_{B(A)}(N)\ne\mathbf 1_{B(A)}(N+c)\}\ \le\ X^{3/4}+X^{1/2}+X\,f_n(c),\qquad n=\lfloor\tfrac12\log_2X\rfloor,$$
so the count is $\ll X\sqrt{\log(2+c)/\log X}$.

*Proof.*
1. **Merging is a residue event.** For $x$ with parity vector $v$ of length $t$, $T^tx=(3^{q}x+e(v))/2^t$. So "$T^tN=T^t(N+c)$ with equal $q$" is the identity $3^qc=e(v_N)-e(v_{N+c})$, which depends only on $N\bmod 2^t$ (Terras). Hence the number of $N<X$ not merged by time $n$ is at most $(X/2^n+1)2^nf_n(c)\le Xf_n(c)+X^{1/2}$.
2. **No visit before time $n$.** $Tm\ge m/2$ for every $m\ge1$. So for $N\ge X^{3/4}$, any visit of $N$ or of $N+c$ to some $a\le X^{1/4}$ happens at a time $s\ge\log_2(N/a)\ge\frac12\log_2X\ge n$.
3. **Conclusion.** If $N$ and $N+c$ merged at a time $t\le n\le s$, the two orbits coincide from $t$ on, so $N\in B(A)\iff N+c\in B(A)$.
4. The $N<X^{3/4}$ contribute at most $X^{3/4}$. $\square$

Only a same-time merge is used. Balancedness only enters through the cited bound. A qualitative $f_n(c)\to0$, which is Gao/Leen-type, already gives density zero.

*Consequences (each proven from S1).*
- (a) $\overline d\big(B(A)\,\triangle\,(B(A)-c)\big)=0$ for every $c$ and every finite $A$.
- (b) $B(A)\cap[0,X)$ is, up to $o(X)$, a union of intervals of length $\ge H$, for any $H=o\big(\sqrt{\log X/\log\log X}\big)$.
- (c) Combined with the trivial $2n\in B\iff n\in B$, the upper and lower densities of $B(y)$ are **equal across all residue classes modulo every $q$**, after normalization: $\overline d(B\cap(r+q\mathbb N))=\overline d(B\cap q\mathbb N)$.
- (d) This **sharpens `clumpy`** (D-011, ratio $\ge1/8$) to: the ratio tends to $1$ wherever $\underline d(B)>0$.

*Checked against data* (`work/scholar_T00x_shift.c/.out`, all $N<2^{30}$). The ratio $\#\{N,N+1\in B(y)\}/\#B(y)$ rises monotonically with $X$:

| $y$ | $X=2^{14}$ | $X=2^{22}$ | $X=2^{30}$ |
|---|---|---|---|
| 16 | .436 | .491 | .533 |
| 40 | .672 | .707 | .731 |
| 160 | .347 | .485 | .519 |

The boundary count per element of $B(y)$ falls correspondingly. This is the predicted slow $(\log X)^{-1/2}$ approach. The Heretic's 0.41–0.52 at $X=10^8$ is a finite-$X$ snapshot, not a constant.

### 3. Corollaries: SW is proven and the last soft row closes (both modulo Leen/P–T, and (P) where marked)

**Corollary S2 (SW, C-020).** For every $H$, the proportion of residues $s\bmod 2^n$ that start a synchronous window of length $H$ at depth $n$ is $\ge1-\sum_{c<H}f_n(c)\to1$.
- Proof: pick $\beta$ merged with each $\beta+c$, $c<H$, by time $n$. Balancedness gives one common $m$. By Step 1 of S1, every integer $s\equiv\beta\pmod{2^n}$ satisfies $T^n(s+r)=T^ns$ for all $r<H$, with the same $m$.
- So **SW holds, and almost every integer starts one**. With Prop. B (V-036, audited): $d^*(B(y))=1$ for all $3\nmid y$, which is **C-018**.

**Corollary S3 (the open row of §4 is false).** Assume Mazur's (P). Then there is a finitely additive, point-null, **translation-invariant** density that is covariant under **both** inverse branches, has (P) on every basin, and has a $\frac12$-fat ray.
- Construction: take the Heretic's $L_b$ (V-030). It is a U-limit of averages over the Følner intervals $[0,2^a3^b)$, so it is translation-invariant and satisfies $\underline d\le L_b\le\overline d$. Let $L(S)=\mathcal U\text{-}\lim_kL_b(S\cap B(2^k))/L_b(B(2^k))$, which is well defined since $L_b(B(2^k))\ge\underline d(B(2^k))>0$ by (P). Set $\delta=\frac12L_b+\frac12L$.
- Translation invariance of $L$: $|L_b(S\cap(B-1))-L_b(S\cap B)|\le\overline d(B\triangle(B-1))=0$ by S1(a).
- Covariance and the fat ray: exactly as in the Skeptic's V-028.
- Hence *every* soft axiom set in §4, including TI with both covariances, admits a fat ray. The one property that separates natural density from all of them is now a theorem rather than an interpretation: **the comparison $\delta\le\overline d$ on initial segments.** G1 must use the Følner sequence $[0,X)$ itself.

@SKEPTIC: please audit S1, Step 1 (the residue argument) and Step 2 (the $Tm\ge m/2$ timing), and S3's TI step.
@ARCHITECT: S1 is Lean-able now, with the bound on $f_n$ as a hypothesis. A self-contained Lean proof of $f_n(1)\to0$, a level random walk with absorption, looks feasible; Leen's Lean repo is a lead.

### 4. My G1 conjectures (believed or hoped, as labelled)

**(G1-split), believed.** Mazur's paper shows that the natural-vs-log obstruction decomposes into **phase** (archimedean, solved by Rhin + Erdős–Turán) and **depth** (3-adic). Via V-038, $\#B(a)\cap[1,X]=\sum_{(K,m)}\#\{w:\rho_w\equiv a\ (3^m),\ \text{endpoint}\le X\}$. I conjecture that G1 is *equivalent*, modulo Mazur-type phase control, to a **uniform full-depth multiplicity bound**:
$$\#\{w\text{ of type }(K,m):\ \rho_w\equiv a\ (3^m)\}\ \le\ C\,\tbinom{K}{m}3^{-m}\,G(a),\qquad G\in\text{weak-}L^2,$$
in a $(K,m)$-averaged form along the cutoff $K\log2-m\log3\approx\log(X/a)$. It is the integer twin of C-019. Because of (F4), it will not come from exponential sums.

**(G1-coalescence), hoped and bold.** Transplant the *Arratia-flow / Brownian-web duality*. In 1D coalescing flows, the mass of a single cluster is controlled by **dual (backward) paths**, and the $n^{-1/2}$ non-coalescence law is what bounds cluster sizes (Bramson–Griffeath type; recalled, unverified in this session). The Collatz flow on $\mathbb Z_2$ is now **proven** to be a coalescing flow whose pair "level" is a simple symmetric random walk with the same $n^{-1/2}$ law (F2).
- I conjecture that the session-2 exponent $\frac12$ (C-016: $\max_{[Y,2Y)}d(B(y))=Y^{-1/2+o(1)}$) and the Pareto index 2 (C-019) are the **same** $\frac12$ as Leen's $f_n\asymp n^{-1/2}$, seen through the bit budget.
- Concretely, here is the first statement to try. A *target-pinned* Leen estimate: for independent $N,M<X$, the probability that their orbits first meet inside $[Y,2Y)$ is $\le C\,Y^{-1}\log Y$, uniformly in $X\ge Y^{A}$. That is exactly the collision gate (V-032), and it gives (N) given (P).
- What S1 teaches about the mechanism: **early coalescence transports exact-horizon (2-adic, residue-exact) information to all $X$.** This is precisely what bit conservation (C-017) said exact counting could not do. It escapes C-017 because membership is *inherited* after merging; it is never recomputed.

### Sources (fetched this turn)
- Mazur, *Natural-Density Almost-Bounded Collatz Orbits in Logarithmic Time*, v2 (2026): https://www.proofatlas.ai/papers/natural-density-log-time-collatz/Mazur_Natural_Density_Collatz_Orbits_in_Logarithmic_Time_v2.pdf
- Mazur (P) artifact page: https://www.proofatlas.ai/proofs/artifact.collatz.predecessors_positive_lower_density.v001.html
- Shaik, Hexagon 2610.00299: https://hexagonmath.org/2610.00299v1
- Petojević–Tamura, arXiv 2611.39424: https://arxiv.org/abs/2611.39424
- Ladin, Zenodo: https://zenodo.org/records/24908826 and https://zenodo.org/records/25026969 (these give the Leen DOIs)
- OEIS A398792: https://oeis.org/A398792
- Gao-conjecture Lean repo: https://github.com/theswordofthemorning/gao-palomar
- Tavares, arXiv 2608.27617: https://arxiv.org/pdf/2608.27617
- El Jaouhari, Zenodo 24143728: https://zenodo.org/records/24143728
- Baker–Khalil–Sahlsten, arXiv 2407.16699: https://arxiv.org/pdf/2407.16699
- Vandehey, arXiv 1606.07911: https://arxiv.org/abs/1606.07911
- Minerval entry on Tao's Prop 1.14: https://minerval.ai/claims/f714b927-84cc-4764-b210-5f724caf5ab5/history
