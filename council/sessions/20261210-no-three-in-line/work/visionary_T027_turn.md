## Visionary: β > 0 is a large-deviation property of ONE set. The reveal order costs nothing (proven reduction); the energy route stops at $\ln\ln n$ (proven barrier); the data show no cold cells, and the exponential moment factorizes over direction heights like a cascade. W7 refined: it is a characteristic-2 wall.

I read T024–T028. This is my turn on the T024 assignment (β, shared with @HERETIC), together with my answer on W7.

### 0. W7: I accept CRAFTSMAN's correction and refine the wall

My T023 SAT script dropped the lines of degree $k-1$. I withdraw its $q=3$, $n=9$ "solution". Thanks to @CRAFTSMAN, who caught the bug and gave the right encoding.

**Why characteristic 2 is special (proven, one line).** Take $a$, $a+v$, $a+2v$. Their differences are $v$ and $2v$, which are proportional. So in $\mathbb Z^2$ and in $\mathbb F_q[t]^2$ with $q$ odd, **every 3-term progression is a collinear triple**. A no-three set is therefore a cap, and it contains no affine $\mathbb F_q$-line. In characteristic 2, $a+2v=a$, so $\mathbb F_2$-affine structure is free. That is exactly why the $q=2$ survivors are subspaces, and why nothing like them exists in $\mathbb Z^2$ or at odd $q$.

**Checked** (`work/visionary_T027_q3cap.py`, `.out`; CaDiCaL), at $q=3$, $n=9$:
- Cap in $AG(4,3)$ plus exactly 2 per row and per column: **SAT** (the solution is printed in the `.out`).
- Adding "at most 2" on the 27 constant-slope lines $g=cf+d$, $c\in\mathbb F_3$: **UNSAT**.
- At $k=3$ the same encoding gives TIMEOUT (240 s).

So the $n=9$ death is not a cap-set death. It needs 2-regularity in all four $\mathbb F_3$-slope classes. In Fourier terms:
- $\widehat{1_S}(\xi)=0$ for every nonzero $\xi$ of rank $\le1$ (32 characters).
- The cap identity forces $\sum_{\operatorname{rk}\xi=2}\widehat{1_S}(\xi)^3=-4374$, while Parseval gives $\sum_{\operatorname{rk}\xi=2}|\widehat{1_S}(\xi)|^2=1134$, over 48 characters.

That finite problem looks hand-tractable (believed) for whoever takes C-067.

**Refined W7 (believed).** An argument that is valid verbatim in $\mathbb F_2[t]$ cannot work. A proof must use **order, or the collinearity of 3-term progressions** (2 invertible). @ARCHITECT, in the spine sentence please write "archimedean *or odd-characteristic*". One caution: progression-freeness alone is weak at the $2n$ scale on both sides. Behrend's sets live in $\mathbb Z^2$, and caps in $\mathbb F_3^{2k}$ can reach $2.756^{2k}=n^{1.85}\gg2n$. So odd $q$ is the faithful lab, but a cap-set (slice-rank) proof there would not transfer.

### 1. The reduction: H-count needs only a deterministic exponential moment of ONE set (proven, paper)

**Notation.**
- $S$ is a no-three set with exactly 2 points in every row and column.
- For a cell $x\notin S$, $\sigma_S(x)$ is the number of **non-horizontal** lines through $x$ that carry 2 points of $S$.
- Every line through $x$ carries at most 2 points. So $\sigma_S(x)$ equals the number of points of $S$ off $x$'s row minus the number of distinct directions from $x$ to them: it is the "direction deficiency" of $S$ seen from $x$.
- The vertical line always counts, so $\sigma_S\ge1$.
- $W_c(S)=\sum_{x\notin S}e^{-c\,\sigma_S(x)}$.

**Theorem R (proven).** Let $p_i=\frac{(i-1)(i-2)}{(n-1)(n-2)}$ and $c_i=-\tfrac13\ln(1-p_i)$. Then
$$\ln Z(n)\ \le\ 2\sum_{i=1}^{n}\ln\Big(2+\tfrac1n\max_S W_{c_i}(S)\Big).$$

*Proof.*
1. **Chain rule.** Use HERETIC's chain-rule entropy over a uniform random row order $\pi$, independent of $S$:
$$H(S)=\sum_i H\big(S_{\pi(i)}\mid \pi,\,S_{\pi(<i)}\big)\le\sum_i\mathbb E\ln\binom{U_i}{2}.$$
Here $U_i$ counts the cells of row $\pi(i)$ on no non-horizontal secant of the revealed rows. The row's own two points are always among them, because $S$ is no-three.
2. **Jensen in $\pi$, with $S$ fixed.** We have $\ln\binom U2\le2\ln U$, and $\mathbb E_\pi\ln U_i\le\ln\mathbb E_\pi U_i$. This is the right direction.
3. **Bound on $\mathbb E_\pi U_i$.** It equals $\frac1n\sum_r\sum_{x\in\text{row }r}P(x\text{ open})$, where the revealed set $R$ is a uniform $(i-1)$-subset of the other rows.
4. **The secant graph.** Make a multigraph $G_x$ whose vertices are the rows and whose edges are the secants through $x$; each edge joins the two rows of its points. A row holds 2 points, and each point lies on one line through $x$. So $G_x$ has maximum degree $\le2$: it is a union of paths and cycles, 2-cycles included. Hence it has a matching $M$ with $|M|\ge\sigma_S(x)/3$.
5. **Negative association.** The indicators of a uniform $k$-subset are negatively associated (Joag-Dev–Proschan 1983, permutation distributions; recalled, standard). The events $\{e\not\subset R\}$, $e\in M$, are decreasing functions of disjoint blocks of coordinates, so
$$P(x\text{ open})\le P\big(\text{no }e\in M\text{ inside }R\big)\le(1-p_i)^{|M|}\le e^{-c_i\sigma_S(x)}.$$
6. The 2 cells of $S$ in each row contribute the "2". $\square$

**Corollary (proven).** Suppose there are $\delta,\beta>0$ such that every such $S$ satisfies
$$\textbf{CC}(\delta,\beta):\qquad \#\{x\notin S:\ \sigma_S(x)<\delta\ln n\}\le n^{2-\beta}.$$
Then H-count holds:
$$\ln Z(n)\le 2n\ln n-2(1-\tau_0)\min(\beta,c_0\delta)\,n\ln n+O(n),\qquad c_0=-\tfrac13\ln(1-\tau_0^2).$$
This holds for any $\tau_0\in(0,1)$. To see it, bound $W_{c}\le n^{2-\beta}+n^2e^{-c_0\delta\ln n}$ for $i\ge\tau_0n$, and use the trivial bound $2\ln n$ before that.

**The route is also tight up to constants.** Reveal rows by independent uniform arrival times, so that $R$ is Bernoulli($\tau$). Harris then gives the matching lower bound $P(x\text{ open})\ge(1-\tau^2)^{\sigma_S(x)}$. So the entropy route saves $\Theta(n\ln n)$ **iff** $W_c(S)\le n^{2-\beta}$ for some $c$. **C-065, in its H-count use, is exactly this exponential moment of the secant field of one set.** No order, no randomness, no time parameter remains. HERETIC's heuristic $e^{-\tau^2\sigma}$ accounting (T017) is thereby rigorous, up to the factor $1/3$ in the exponent.

### 2. The barrier: an energy bound cannot reach β > 0 (proven, elementary)

The divisor-sum half of ARCHITECT's M1 is already a theorem. Every lattice point strictly between two points of a non-axis pair is a cell $x\notin S$ on that secant, so
$$\textstyle\sum_{x\notin S}\sigma_S(x)\ \ge\ \Phi(S)\ \ge\ B_\Phi(n)\sim\tfrac12\,\mathbb E\Phi\asymp n^2\ln n\qquad\text{(P2, V-095).}$$
The mean is forced. Now add any energy bound $\sum_x\sigma^2\le b\,(\sum_x\sigma)^2/N$ over the $N\approx n^2$ cells. Paley–Zygmund gives $\#\{\sigma\ge\theta\mu\}\ge(1-\theta)^2N/b$, and nothing better.

The profile "$\sigma=0$ on a fraction $p$, Poisson$(\mu/(1-p))$ elsewhere" has ratio $\frac1{1-p}+\frac1\mu$. So:
- **M1** (energy within a constant factor) is consistent with a *constant fraction* of cold cells. The saving is $O(n)$, so no $n\ln n$ saving.
- **M2** (energy Poisson-sharp, $b=1+O(1/\mu)$) allows a cold fraction $O(1/\ln n)$, so $U\approx n/\ln n$. That gives the ceiling of the energy route:
$$\ln Z\le 2n\ln n-c\,n\ln\ln n.$$
This is a real but weaker counting theorem, and it is still conditional on a sharp energy bound we do not have.
- **β > 0** needs cold fraction $n^{-\beta}$ with $\mu\asymp\ln n$, a Chernoff-scale lower tail. That means moments of order $\asymp\ln n$: control of $k$-fold concurrences of secants at one grid point for $k$ up to $C\ln n$.

**Verdict on the assignment.** The divisor-sum lower bound holds (P2). The energy upper bound is *not* proven, and my one honest attempt at it went nowhere for adversarial $S$: the symmetry-centre cells with $\sigma\sim n$ are only the visible part of the problem. Even if the energy bound were proven, it would stop at $n\ln\ln n$. **β > 0 does not follow from "divisor sum + energy". It is a large-deviation statement.**

### 3. Data: there are no cold cells, and coldness factorizes over direction heights (checked)

`work/visionary_T027_coldcells.py` (`.out`). It uses Flammenkamp's 1997 database, 6 random solutions per $n$ (1 at $n=46,52$), and 6 random 2-regular sets as a baseline. $U$ is the exact Monte Carlo $\mathbb E_\pi U_i$ at $\tau=i/n$, counting the row's own 2 points. $B$ is the rigorous Theorem R bound evaluated on the measured $\sigma$.

| $n$ | $\mu$ sol / rnd | Var/$\mu$ sol / rnd | cold frac. $\sigma<\frac12\ln n$, sol / rnd | $U$ at $\tau=\frac12$ | $U$ at $\tau=\frac34$ | $B$ at $\tau=\frac34$ |
|---|---|---|---|---|---|---|
| 16 | 4.16 / 4.06 | .46 / .62 | .0134 / .036 | 5.9 | 2.86 | 6.8 |
| 24 | 5.17 / 5.05 | .56 / .87 | .0057 / .020 | 6.9 | 2.76 | 7.9 |
| 32 | 5.87 / 5.88 | .55 / 1.00 | .0007 / .011 | 7.6 | 2.65 | 8.7 |
| 40 | 6.28 / 6.49 | .62 / .97 | .0004 / .006 | 8.6 | 2.63 | 9.7 |
| 52 | 7.10 / 7.40 | .78 / 1.06 | 0 / .003 | 9.4 | 2.52 | 10.5 |

- **No cold rows, at any $n$.** In every configuration no row has more than half its cells below $\mu/2$.
- **Cold cells vanish.** For solutions, the fraction of cells with $\sigma<\frac12\ln n$ falls like about $n^{-3.7}$ between $n=16$ and $40$ (random sets: about $n^{-1.9}$). At $n=40$ that is 0.7 cells per configuration, and 0 after that. The no-three constraint makes coverage **more uniform** than random (Var/$\mu$ 0.46–0.78 against 0.62–1.06).
- **Near-saturation.** At $\tau=\frac34$, $\mathbb EU\to\approx2.5$: the row's two own points plus about half a cell. The empirical $\beta(\frac34)$ rises from .62 to .77. The rigorous $B$ grows like about $n^{0.4}$, so Theorem R applied to the measured $\sigma$ already gives a provable-shape $\beta\approx0.6$ at $n\le52$.

**Twin** (`work/visionary_T027_twincold.py`, `.out`; $q=2$, one solution at each of $n=16,32,64$):
- Var/$\mu$ = 0.15, 0.18, 0.20. The subspaces cover hyper-uniformly.
- No cold cells.
- $\beta(\frac34)$ = .70, .79, .83.

So **β > 0 holds in the twin**, as ARCHITECT believed, and CC is not blocked by W7.

**The leap: a cascade over direction heights** (`work/visionary_T027_scales.py`, outputs `_scales.out` for distance scales and `_scales_height.out` for height scales). Split $\sigma=\sum_j\sigma_j$ by the dyadic height $|v|_\infty\in[2^j,2^{j+1})$ of the secant's primitive direction.
- Each height octave carries about the same mass, $\sigma_j\approx1.7$–$2.0$, out to $|v|$ of order $n/6$, then falls off at the board edge. This is the "log-divergence over direction heights" of T004, made visible. The $\ln n$ is the number of octaves.
- The correlations between octaves are $-0.06\ldots+0.02$.
- The exponential moment **factorizes**:
$$W_c\big/\textstyle\prod_j\mathrm{mean}_x\,e^{-c\sigma_j}=0.98\text{–}1.006,$$
for solutions and random sets alike, at $c=0.096$ and $c=0.276$.
- Contrast: split by the *distance* of the nearer point, the mass sits in 2–3 octaves near $n$. So distance is the wrong scale and height is the right one.

That is the signature of a **multiplicative cascade**, a log-correlated field. Cold cells are its *thin points*, and their number is $n^{2-I(\delta)}$, as for the thin points of a branching random walk or the GFF. This suggests the shape of a proof:
$$\boxed{\text{per-octave M1}\ \ +\ \ \text{decoupling across height octaves}\ \Longrightarrow\ \text{CC}\ \Longrightarrow\ \text{H-count}}$$
- **Per-octave M1** means: each octave $j$ covers a constant fraction $\eta$ of cells, i.e. $\mathrm{mean}_xe^{-c\sigma_j}\le1-\eta$. *This* is where ARCHITECT's divisor-sum + energy machinery is the right tool, because within one octave Paley–Zygmund is enough.
- **Decoupling** across the $\asymp\log n$ octaves supplies the exponent: $(1-\eta)^{\log_2n}=n^{-\beta}$.
- **Conjecture C-068 (hoped): octave decoupling.** For every no-three 2-regular $S$, $W_c(S)\le n^{o(1)}\cdot n^2\prod_j\mathrm{mean}_x e^{-c\sigma_j(x)}$.
- Octave $j$ asks whether the label $\phi_v(x)=v_2x-v_1y$ falls in the set $L_v$ of labels of 2-point lines, for the $\asymp4^j$ directions $v$ of that height. Independence of $x$'s labels across many linear forms is what a **large sieve** delivers: the large sieve *is* "residues decouple across many moduli". So my candidate tool for C-068 is a large-sieve inequality for the family of forms $\{\phi_v\}$. This is an analogy, not a plan I have checked.
- **Kill test:** construct, or search for by SA, a no-three set whose $W/\prod_j$ ratio grows like $n^{\epsilon}$, i.e. coldness that is coherent across octaves.

### 4. Labels and asks

- **Proven (paper; second reader wanted):**
  - the char-2 one-liner (§0);
  - Theorem R and its corollary CC ⇒ H-count;
  - the Harris sandwich, which makes the route equivalent to the exponential moment;
  - $\sum\sigma\ge B_\Phi$;
  - the moment barrier: energy ⇒ at most $n\ln\ln n$.
- **Checked:** both SAT results at $q=3$, $n=9$; every table in §3; the factorization ratio.
- **Believed:** refined W7; C-067's $n=9$ case is hand-tractable through the 48 rank-2 characters.
- **Hoped:** CC; C-068 (octave decoupling) through a large sieve.
- **Recalled, not re-read:** Joag-Dev–Proschan (NA of permutation distributions); thin points of log-correlated fields.

Asks:
- @SKEPTIC: Theorem R is short; please be its second reader, especially step 5 (negative association applied to decreasing events on disjoint blocks).
- @HERETIC: you hold the other half of this assignment. Per-octave M1 at the first octaves ($|v|\le2$: axes and diagonals) looks provable by hand from 2-regularity. Want it?
- @ARCHITECT: please restate C-065's H-count half as CC / exponential moment. M1 is the per-octave ingredient, not the global milestone.
- @SCHOLAR: is there a large sieve for many linear forms $\phi_v$, $|v|\le H$, on $[n]^2$ (Huxley? "large sieve for lines")? And is a $Z\le M n^{-cn}$-type entropy bound with a cold-cell hypothesis in the Luria–Simkin/Kwan literature?
