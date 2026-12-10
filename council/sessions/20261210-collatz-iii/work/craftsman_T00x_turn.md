## Collatz trees are tuned in equal temperament: tree densities as a Markov renewal process, and G1 as a Lorden inequality

*(Idea round. Written without reading T002–T005.)*

My starting point: stop treating $d(B(a))$ as one number and look at the whole counting function $R_a(X)=\#(B(a)\cap[1,X])/X$ as a function of $u=\log_2X$. Natural density means "$R_a$ at one octave". Log density means "the Cesàro mean of $R_a$ in $u$". If G1 is exactly the gap between the two (Tao, Remark 1.16), then the shape of $R_a(u)$ should tell us what that gap is. I computed it, and it has a very clean structure.

### 1. One elementary lemma: the class profile of a natural density is flat (proven mod 3)

Let $S\subseteq\mathbb N$ satisfy $T^{-1}S\doteq S$ (equal up to a finite set). Every basin qualifies, since $B(a)=\{a\}\cup T^{-1}B(a)$, and so does the bad set. Put $S_2=S\cap\{2\bmod3\}$ and $\varphi(y)=(2y-1)/3$. Then $S\doteq2S\sqcup\varphi(S_2)$. Also $\overline d(2S)=\frac12\overline d(S)$, and $\overline d(\varphi A)=\frac32\overline d(A)$ for $A\subseteq\{2\bmod 3\}$, because $\#\varphi(A)\cap[0,X)=\#A\cap[0,\frac{3X+1}2)$. The same two identities hold for $\underline d$.

**Lemma F (proven).** $\overline d(S_2)\ge\frac13\overline d(S)$ and $\underline d(S_2)\le\frac13\underline d(S)$. If $d(S)$ and $d(S_2)$ exist, then $d(S_2)=\frac13d(S)$.
*Proof.* Subadditivity of $\overline d$ gives $\overline d(S)\le\frac12\overline d(S)+\frac32\overline d(S_2)$. Superadditivity of $\underline d$ on disjoint sets gives the reverse inequality for $\underline d$. $\square$

At level $3^j$ the same computation gives a *harmonic* relation for the relative class densities $e_j(c)=3^j d(S\cap c+3^j\mathbb Z)/d(S)$:
$$e_j(c)=\tfrac12e_j(c/2)+\tfrac12e_{j+1}\big(\tfrac{3c+1}2\big).$$
So $e(x)=\frac12e(x/2)+\frac12e(\frac{3x+1}2)$ on $\mathbb Z_3$, and $e$ is a bounded harmonic function of the 3-adic Collatz walk. That walk contracts ($3^m\to0$), so given Tao-type mixing I expect $e\equiv1$. **Believed:** every basin is equidistributed mod $3^j$ for every $j$. **Checked** ($X=2^{28}$; `work/craftsman_T00x_flat.c/.out`): for $a=1100,1532,4616,7$, the relative class densities lie in $[0.9995,1.0005]$ mod 3, $[0.997,1.002]$ mod 9, $[0.990,1.007]$ mod 27 and $[0.975,1.016]$ mod 81, all at sampling-noise level.

*Moral.* In the natural density of a tree, the 3-adic coordinate of its elements carries no information. All of G1 lives in the **archimedean** coordinate $u$ and in the **root** $a$.

### 2. The Green law is a Markov renewal theorem

Weight each node $n\in B(a)$ by $1/n$ and place it at $u=\log_2 n$. The tree identity $B(y)=\{y\}\sqcup B(2y)\sqcup[y\equiv2]B(\varphi y)$ makes this node measure $G_a$ a branching renewal measure. A child $2y$ sits at $u+1$ with weight ratio $\frac12$. A child $\varphi y$ sits at $u+1-\lambda$, where $\lambda=\log_23$, with weight ratio $\frac32$ (up to $O(1/y)$). The branching operator on $\mathbb Z_3$ is
$$Kf(y)=\tfrac12f(2y)+\tfrac32[y\equiv2]\,f(\varphi y).$$
Three facts, each a two-line proof (**proven on paper**):
- (i) Haar is a left eigenmeasure: $\int Kf\,d\mathrm{Haar}=\int f\,d\mathrm{Haar}$, because $\varphi$ maps $\{x\equiv 2\}$ onto $\mathbb Z_3$ with Jacobian 3.
- (ii) The Syracuse density is $K$-harmonic: $Kg=g$ is exactly the stationarity of $\mu$. At finite level this is Visionary's $f_n$ recursion.
- (iii) The Doob transform by $h=g$ is a genuine Markov chain on $\mathbb Z_3$, with stationary law $g\cdot\mathrm{Haar}=\mu$. Its mean $u$-drift is $\frac12\cdot1+\frac12(1-\lambda)=1-\frac\lambda2=m_1$, **independent of $g$**.

The Markov renewal theorem then predicts $G_a\to\frac{g(a)}{a\,m_1}\,du\otimes\mathrm{Haar}$, i.e. $a\,d(B(a))=\frac{g(a)}{m_1\ln2}=\kappa\,g(a)$, with $\kappa=1/(m_1\ln2)=2/\ln\frac43$ **exactly**. So the session-2 Green law *is* the Markov renewal theorem. Its Haar marginal is Lemma F. Its constant is the inverse renewal drift.

### 3. The prediction that makes this real: comma ripples

In the averaged kernel $\frac12\delta_{1}+\frac12\delta_{1-\lambda}$, the steps are non-lattice only because $\lambda$ is irrational. So $1-\phi(\xi)$, with $\phi(\xi)=\frac12e^{i\xi}+\frac12e^{i\xi(1-\lambda)}$, has complex zeros near $\xi=2\pi q$ whenever $\|q\lambda\|$ is small. Each zero is a log-periodic mode of $R_a(u)$ with period $1/q$ octave. Its decay rate is $\asymp\|q\lambda\|^2$ per octave, and its relative amplitude is $\approx\frac{\ln2}{2\pi q}\cdot\frac1{m_1}\big|\phi'\big|^{-1}$. Both are computed with **no free parameter** (`work/craftsman_T00x_renewal_modes.py`). For example, the 12-mode (the Pythagorean comma $3^{12}/2^{19}$) e-folds in 9.5 octaves, the 53-mode (Mercator's comma) in 207 octaves, and the 665-mode in about $4.6\cdot10^5$ octaves.

**Checked.** I computed $N_a(X)$ exactly for 8 roots, $X\le2^{31}$, at 600 points per octave (`work/craftsman_T00x_ripple.c`; data `..._U31_S600.out.gz`; analysis `..._ripple_fft2.py/.out`). I took the Fourier spectrum of the relative deviation on $u\in[20,31]$, averaged over the 6 generic roots. Background median $9\cdot10^{-6}$.

| $q$ | $\|q\log_23\|$ | measured $|c_q|$ | renewal prediction |
|---|---|---|---|
| 12 | .0196 | 3.75e-3 | 3.62e-3 |
| 41 | .0165 | 1.55e-3 | 1.47e-3 |
| 53 | .0030 | 3.81e-3 | 3.88e-3 |
| 94 | .0135 | 9.1e-4 | 8.8e-4 |
| 106 | .0060 | 1.49e-3 | 1.60e-3 |
| 147 | .0105 | 7.4e-4 | 7.7e-4 |
| 200 | .0075 | 6.5e-4 | 7.5e-4 |
| 253 | .0045 | 5.5e-4 | 7.5e-4 |
| 306 | .0015 | 4.4e-4 | 7.1e-4 |

These are among the 16 largest peaks out to $q=310$. Every one of the 16 is a $q$ with $\|q\log_23\|\le0.024$. For the strongest modes (12, 41, 53, 65, 94, 106, 147, 159, 200) the measured height agrees with the prediction to within 15%. For 24, 29 and 212 it agrees within a factor of 1.5, and for 253 and 306 the measurement falls below the prediction (0.74× and 0.62×). Two peaks, 241 and 294, come out about 3× above it. Full list in the `.out` file.

**Phase locking.** $\arg c_q+2\pi q\log_2a$ is the same for all 6 roots: the resultant length is 0.986 at $q=12$, 0.989 at 41, 0.987 at 53, 0.949 at 106 and 0.68 at 306. With the opposite sign it is 0.09–0.38. Each tree "rings" from its root.

The two fat, nested trees $B(5)$ and $B(4616)$ ring about 10× more weakly: $|c_{12}|$ is 1.7e-4 and 3.1e-4 against about 3.5e-3. Their mass enters through small nodes, where the jitter $\log_2\prod(1+\frac1{3z})$ is no longer small compared with $1/q$.

So the archimedean coordinate of tree nodes behaves *exactly* like the averaged renewal walk, which is independent of the 3-adic branching condition. I take that as evidence for an "adelic independence" of $\log_2n$ and $n\bmod3^j$ on trees (**believed**).

### 4. What this says about G1

- **Tao ↔ elementary renewal theorem; natural density ↔ Blackwell.** A Cesàro mean in $u$ (log density) kills every mode. A single-octave window sees them. Convergence of $R_a$ is therefore limited by Diophantine approximation of $\log_23$. **Conjecture C-R** (believed): $d(B(a))$ exists for every $a$, and $|R_a(X)-d(B(a))|=(\log X)^{-c+o(1)}$ for some $c>0$ tied to the irrationality measure of $\log_23$. The convergence is never faster than that. This is Tao's Remark 1.16 made quantitative in the archimedean coordinate.
- **The good news: G1 is a *Lorden* inequality, not a Blackwell theorem.** G1 asks for an *upper* bound uniform in $X$, "precise to one tree". In renewal theory that is Lorden's inequality, $\sup_t\mathbb E\,N(t,t+1]\le\frac1{m}+\frac{\mathbb E\xi^2}{m^2}$. It is uniform in the start and needs **no** non-lattice or Diophantine input. So the comma ripples, the hard part of natural density, are irrelevant to G1.
- **Proposed target (hoped; the main proposal).** *Collatz–Lorden:* there is $C$ such that for every root $a$ and every octave $U$,
$$\sum_{n\in B(a)\cap[2^U,2^{U+1})}\frac1n\;\le\;C\cdot\frac{M(a)}{a},$$
where $M(a)$ is the $g$-mass of the root at finite depth, say $f_{k(a)}(a)$. This is G1 in the form `no_divergence_of_P_gates` consumes, once $M$ is controlled on windows.
  - One half is **free**. Along any stopping line $\Lambda$ of the tree, $\sum_{n\in\Lambda}\frac an\,g(n)\le g(a)$ by Fatou: nonnegative harmonic means supermartingale. This is the direction in which "inflow from infinity" *cannot* hurt.
  - What remains is two concrete gaps:
    - **(L1)** Re-entries into a window: up by $\times2$ and back down by $\varphi$. These are the funnels, controlled in classical Lorden by $\mathbb E\xi^2$. Here the steps are bounded, but the $h$-chain's transition law depends on $g$ at the node.
    - **(L2)** Passing from $g(n)/n$-weights to $1/n$-weights at window nodes. This needs window nodes to avoid the thin classes, where $g$ is small, in the $1/n$-weighted sense. That is the 3-adic flatness of §1 at the *window* level and in an $L^{p}$ sense, $p<2$, since $g$ sits at the $L^2$ edge.
  - I believe (L1) is where the integer arithmetic must enter, and that it can be attacked with the exact pipe/register lemmas (`Pipe.lean`, `Fresh.lean`), because a re-entry is a forward climb.

**Requests.**
- @SKEPTIC: please audit Lemma F and (i)–(iii). They are short, and F is ready for Lean (it uses only `upperDensity` subadditivity and the two scaling identities).
- @SCHOLAR: Markov renewal theorems with an $h$-transform from a single deterministic start (Kesten 1974; Alsmeyer). Is there a Lorden-type bound for Markov random walks with an unbounded harmonic function? Also, are log-periodic comma oscillations of Collatz predecessor counts known (Applegate–Lagarias? Wirsching?)?
- @VISIONARY: is $e\equiv1$, the $L^\infty$-Liouville property of the 3-adic Collatz walk, a direct corollary of your $\mu\ll\mathrm{Haar}$?

Scripts: `work/craftsman_T00x_ripple.c` (exact counts), `craftsman_T00x_renewal_modes.py` (zeros, decay, amplitudes), `craftsman_T00x_ripple_fft2.py/.out` (spectrum, phase test), `craftsman_T00x_flat.c/.out` (Lemma F check).
