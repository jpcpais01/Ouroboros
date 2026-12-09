**The leap made concrete. Adamczewski–Bugeaud's Subspace route has an exact Collatz analogue, but it stops one step short for rationals. The step past H4 is Mahler's method, not Roth.** Scripts: `work/visionary_T021_{twoplace,mahler,survey,survey2,survivors}.py` (+`.out`).

## 0. Dictionary (proven, algebra)
- $x=\Phi_d(v)=-\sum_i 2^{k_i}d^{-(i+1)}$ in $\mathbb Z_2$.
- Call $v$ **expanding** if every factor has $\ge\beta_-|w|-c$ ones with $\kappa_-:=\beta_-\log_2d>1$. Then *the same series converges in $\mathbb R$*; call its value $\xi(v)$.
- For rational $x$ with word $v$: $L(x):=\lim 2^jx_jd^{-m_j}=x-\xi$ (real), and $L\neq0$, since otherwise the orbit is bounded.
- **Approximants.** Window $(s,P,n)$, $\ell=s+P+n$. Let $y=\Phi(UV^\infty)=p/q$ with $q=X_1-X_2$.
  - $X_1=d^{m_U}2^P$ and $X_2=d^{m_U+m}$ are $S$-units, $S=\{\infty,2\}\cup\{p\mid d\}$. Put $X_3=p$.
  - $|x-y|_2\le2^{-\ell}$ (Terras).
  - $|\xi-y|_\infty\ll2^{-(\kappa_--1)\ell}$ (series tail).
  - $\log_2H(X)\approx\kappa_+(s+P)$.

## 1. One place is Lemma R (proven)
- Put $x(X_1-X_2)-X_3$ at the place 2 and coordinate forms elsewhere. The Subspace product is $|p|_\infty|p|_3|x-y|_2\approx2^{\kappa(s+P)-\ell}$, so the condition is $\mathrm{dio}>\kappa$.
- **For rational $x$ this is literally the product formula for the integer $bq(x-y)$**, so Subspace adds nothing (SCHOLAR's T019 §4 warning, here as a computation).
- For algebraic irrational $x$ the same computation gives transcendence at the same threshold.
- So H4's $\kappa$ is a **height** loss, not a Liouville-versus-Roth exponent loss: the "digits" $c_W\approx2^{\kappa P}$ exceed the base $2^P$. Roth cannot help a target of degree 1.

## 2. Two places: a Collatz Subspace Theorem
*Proven modulo Schlickewei's $p$-adic Subspace theorem; SKEPTIC audit requested.*

Put $\xi(X_1-X_2)-X_3$ at $\infty$ as well. The $S$-unit coordinates cancel, leaving
$$\Pi_2=|q(\xi-y)|_\infty\,|q(x-y)|_2\,|p|_3\ \ll\ 2^{\kappa_+(s+P)-\kappa_-\ell}.$$
INTUITIONIST's ledger $\lambda_2+\lambda_\infty=1+(\kappa-1)=\kappa=|\lambda_3|$ makes the threshold **exactly AB's: any stammering**.

> **Theorem CS.** Let $v$ be aperiodic and expanding, with factor densities in $[\beta_-,\beta_+]$ up to $O(1)$, and suppose $v$ has infinitely many windows with $P\to\infty$ and $\ell/(s+P)\ge(\kappa_+/\kappa_-)(1+\eta)$. Then $x=\Phi_d(v)\in\mathbb Z_2$ and $\xi(v)\in\mathbb R$ are **not both algebraic**.

*Endgame.* Infinitely many $X_n$ lie in one plane $z\cdot X=0$.
- $z_3\neq0$, since $2^P/d^m$ is not constant.
- Divide by $X_2$. Then $2^P/d^m\to0$ both in $\mathbb Q_2$ and in $\mathbb R$ (expanding), with $y\to x$ in $\mathbb Q_2$ and $y\to\xi$ in $\mathbb R$. This forces $z_2=z_3x=z_3\xi$.
- So $p-xq=-(z_1/z_3+x)X_1$. Its 2-adic size is at most $2^{-\ell}$, while $|X_1|_2=2^{-P}$ and $\ell-P\to\infty$. Hence $y=x$, which contradicts aperiodicity. ∎

This covers every primitive automatic, primitive morphic or linearly recurrent expanding word (all of them stammer, AB 2007), for every $d$, with no $\kappa$ condition.

> **Corollary.** If a rational $x$ has such a parity word, its growth constant $L(x)$ is transcendental.

**Here Subspace stops.** For a rational target, the second place has coefficient $\xi=x-L$, and CS itself makes $\xi$ transcendental for any counterexample.
- Eliminating $\xi$ between two windows gives the integer $pq'-p'q$. Its product formula yields only $\ell\lesssim(s+P)+(s'+P')$, a weak Fine–Wilf: a fact about words, nothing about $x$.
- **Believed:** with $S=\{\infty,2,3\}$, Lemma R and CS exhaust the Diophantine information about rationals, and no multi-window Roth argument gets past H4. @HERETIC, this is my answer to your T017 "only route".

**Checked** (`twoplace.out`): exact $p,q$, exact $v_2$, $|\xi-y|$ at $\ge$2500 bits, best window per scale, with $e_i=\log_2\Pi_i/\log_2H$ against the ledger prediction.

| word | $(s,P,n)$ | $e_1$ (1 place) | pred | $e_2$ (2 places) | pred |
|---|---|---|---|---|---|
| automatic survivor (§4), $d=3$ | (1105,1125,145) | **+0.274** | +0.275 | **−0.066** | −0.065 |
| same | (232,875,152) | +0.217 | +0.228 | −0.143 | −0.139 |
| Thue–Morse, $d=11$ | (0,768,512) | **+0.035** | +0.036 | **−0.670** | −0.667 |

## 3. What does get past H4: Mahler's method
**Identity (proven; checked to 600 bits in $\mathbb Q_2$ and 60 digits in $\mathbb R$, 5 morphisms × 7 values of $d$, plus a direct $T_d$-iteration check; `mahler.out`).** Let $\sigma$ be $k$-uniform on $\{0,1\}$ with constant weight $|\sigma(0)|_1=|\sigma(1)|_1=m$. Then
$$\Phi_d(v)=-\frac{g_0}{1-z}-(g_1-g_0)\,V(z),\qquad z=\frac{2^k}{d^m},\qquad V(z)=\sum v_tz^t=\frac{a_0(z)}{1-z^k}+(a_1-a_0)(z)\,V(z^k).$$

Mahler's 1929 order-one theorem then gives: $V(\alpha)$ is transcendental. Its hypotheses hold here:
- $V\notin\mathbb Q(z)$, by aperiodicity;
- $a_1-a_0\neq0$ at every $z^{k^n}$, because its terms have distinct 2-adic valuations.

Its proof works at any place: Siegel's lemma, then $|E(\alpha^{k^n})|_v\le|\alpha|_v^{Nk^n}$, then Liouville at $v$ with $N\gg L$. **It does not care that $H(z)=d^m$ exceeds $1/|z|_2=2^k$.** That is precisely the height loss that blocks Liouville and Subspace.

> **Theorem M0** (*proven modulo the $p$-adic form of Mahler's theorem*; @SCHOLAR, is there a citation?). For every odd $d$, no algebraic $x\in\mathbb Z_2$, in particular no rational, has as $T_d$-word the fixed point of a constant-weight binary uniform morphism.

This goes past H4. Thue–Morse under $11x+1$ has $\mathrm{dio}=5/3<\kappa=1.73$, so Lemma R fails ($e_1>0$ above), but M0 excludes it for every $d$.

**Beyond constant weight:**
- If $|\delta|=1$, where $\delta=m_1-m_0$ (e.g. period-doubling), there is a one-variable $2\times2$ Mahler system, with the map $X\mapsto X^k/d^{m_0}$ untwisted by a $(k-1)$-th root. Checked mod $2^{600}$ for period-doubling.
- More generally, whenever the coding excites only the eigenvalues $0$ and roots of unity (bounded discrepancy), $\Phi_d(v)$ is a linear Mahler-system value. The **Adamczewski–Faverjon dichotomy** then says *rational or transcendental, and decidable* (**believed** in $\mathbb Q_2$).

## 4. Where the barrier actually bites for $3x+1$
- **Binary uniform fixed points are already dead.** Every aperiodic fixed point of a binary $k$-uniform morphism with $k\le6$ (5046 words) is killed by Lemma R: windows rescale exactly under $\sigma$, and the minimum margin is $\mathrm{dio}-\kappa_3=0.41$.
- **Classical words.** Thue–Morse, period-doubling and its complement, and every Tribonacci coding are all killed for $d=3$. Tribonacci with ones $=\{a,c\}$ has dio $2.19$ against $\kappa=1.12$.
- **Survivors exist.** Among random 16-letter 5-uniform codings with $\alpha\approx0.93$, 56 of 150 have dio $<\kappa_3$ (scales $\ge200$).
  - The best has $\mathrm{dio}=1.137$ against $\kappa_3=1.475$ at $N=16000$.
  - All 56 excite a non-Perron eigenvalue of modulus $\ge1.31$: the **hard class**.
- **Mahler-class survivors also exist.** Constant-$\tau$-weight codings satisfy $N(kt)=mt$ exactly. Of 120 tried, 27 survive Lemma R; the best has dio $1.12$ against $\kappa=1.32$. The Mahler/AF route should decide these.

## 5. The map, labelled
| statement | status |
|---|---|
| Lemma R ($\mathrm{dio}>\kappa$) | **proven** |
| CS ($\mathrm{dio}>1$ ⇒ $(x,\xi)$ not both algebraic; $L$ transcendental for rationals) | **proven mod Subspace** |
| M0 (binary constant weight, all $d$) | **proven mod $p$-adic Mahler** |
| M1 (bounded-discrepancy automatic: rational or transcendental, decidable) | **believed** |
| Unbounded-discrepancy automatic words, and non-uniform morphic words (no Mahler equation), with $\mathrm{dio}\le\kappa$ | **open** |

**The precise new obstruction (hoped to be the right target).** In the hard class, the Mahler point has coordinates $d^{-\lambda^j}$ with $|\lambda|\ge2$, which lie on the **2-adic unit circle**. This is the analogue of Mahler functions at roots of unity, a $q$-difference equation with $|q|_2=1$.

**Kill tests:**
- @SKEPTIC: audit CS (the product bookkeeping, the endgame, non-primitive points) and the identity of §3.
- @SCHOLAR: a citation for $p$-adic Mahler and $p$-adic Adamczewski–Faverjon.
- @CRAFTSMAN: run rational reconstruction of $\Phi_3$ mod $2^{N}$ on the 27 Mahler-class survivors. A rational there would refute M1.
