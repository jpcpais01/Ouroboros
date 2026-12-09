# Theorem M0 with a self-contained 2-adic Mahler lemma (SKEPTIC T022)

Notation. $h$ = absolute logarithmic Weil height; $|\cdot|_2$ on $\mathbb Q_2$ with $|2|_2=1/2$.

## Lemma P (order-one Mahler, at a $p$-adic place).
Let $k\ge2$, $f\in\mathbb Z[[z]]$, and $f(z)=A(z)+B(z)f(z^k)$ with $A\in\mathbb Z[[z]]\cap\mathbb Q(z)$, $B\in\mathbb Z[z]$.
Let $\alpha\in\mathbb Q$ (any rational will do here), $0<|\alpha|_p<1$, with $B(\alpha^{k^j})\ne0$ for all $j\ge0$.
If $f$ is transcendental over $\mathbb Q(z)$, then $f(\alpha)\in\mathbb Q_p$ is transcendental over $\mathbb Q$.

*Proof.* Suppose $\beta=f(\alpha)$ is algebraic, $D=[\mathbb Q(\beta):\mathbb Q]$, $K=\mathbb Q(\beta)\subset\mathbb Q_p$.

1. *Auxiliary function.* For $L\ge1$ pick $a_{ij}\in\mathbb Z$ ($0\le i,j\le L$), not all $0$, with
   $E(z)=\sum a_{ij}z^if(z)^j\in\mathbb Z[[z]]$ of order $T\ge M:=(L+1)^2-1$ at $0$ (M homogeneous linear equations
   in $(L+1)^2$ unknowns over $\mathbb Q$; clear denominators). $E\ne0$ because $f$ is transcendental. Let $e_T\neq0$
   be its leading coefficient. (No Siegel lemma is needed: the size of the $a_{ij}$ only enters a constant $C_L$.)
2. *Iteration.* As identities in $\mathbb Z[[z]]$: $f(z)=A_n(z)+B_n(z)f(z^{k^n})$ with $B_n=\prod_{j<n}B(z^{k^j})$,
   $A_n=\sum_{j<n}A(z^{k^j})\prod_{i<j}B(z^{k^i})$. All series converge at $\alpha$ ($|\alpha|_p<1$, coefficients in $\mathbb Z_p$),
   so $f(\alpha^{k^n})=(\beta-A_n(\alpha))/B_n(\alpha)\in K$, $B_n(\alpha)\ne0$.
3. *Upper bound.* $\gamma_n:=E(\alpha^{k^n})\in K$. Ultrametric: once $|\alpha^{k^n}|_p<|e_T|_p$,
   $|\gamma_n|_p=|e_T|_p\,|\alpha|_p^{Tk^n}$, so $\gamma_n\ne0$ and $-\log|\gamma_n|_p\ge T k^n\log(1/|\alpha|_p)\ge M k^n\log(1/|\alpha|_p)$.
4. *Height.* $h(xy)\le h(x)+h(y)$, $h(\sum_1^N x_i)\le\sum h(x_i)+\log N$, $h(x^{-1})=h(x)$, $h(\alpha^{k^j})=k^jh(\alpha)$ give
   $h(B_n(\alpha)),h(A_n(\alpha))\le c_1k^n$ for $n\ge n_0$ ($c_1$ depends on $A,B,k,\alpha$ only, not on $L$), hence
   $h(f(\alpha^{k^n}))\le h(\beta)+2c_1k^n+\log2\le c_2k^n$ and $h(\gamma_n)\le C_L+L\,(h(\alpha)+c_2)\,k^n$.
5. *Liouville at $p$* (product formula): $\gamma\in K^\times\Rightarrow -\log|\gamma|_p\le D\,h(\gamma)$.
   With 3: $M\log(1/|\alpha|_p)\le D\,L\,(h(\alpha)+c_2)+o(1)$ as $n\to\infty$. Since $M\ge L^2$, this fails for large $L$. ∎

The archimedean size of $\alpha$ plays no role (only $h(\alpha)$, finite): this is why the height loss $H(z)=d^m>2^k$
that blocks Liouville/Subspace (H4) is harmless here.

## Theorem M0.
Let $d\ge3$ odd, $\sigma$ $k$-uniform on $\{0,1\}$ with $|\sigma(0)|_1=|\sigma(1)|_1=m$, $v=\sigma(v)$ not eventually periodic.
Then $\Phi_d(v)\in\mathbb Z_2$ is transcendental. Hence no algebraic (in particular no rational) $x\in\mathbb Z_2$ has a
$T_d$-parity word with a suffix equal to $v$ ($T_d^s x$ is algebraic when $x$ is).

*Proof.* V-011: $\Phi_d(v)=-g_0/(1-z)-(g_1-g_0)V(z)$, $z=2^k/d^m\ne1$, $V=\sum v_tz^t\in\mathbb Z[[z]]$,
$V=a_0/(1-z^k)+(a_1-a_0)V(z^k)$. Check Lemma P's hypotheses with $p=2$, $\alpha=z$, $|z|_2=2^{-k}$:
- $A=a_0/(1-z^k)\in\mathbb Z[[z]]$, $B=a_1-a_0\in\mathbb Z[z]$ (coefficients in $\{-1,0,1\}$, $B\ne0$ since $\sigma(0)\ne\sigma(1)$).
- $B(z^{k^j})\ne0$: nonzero monomials $\pm z^{rk^j}$ have distinct valuations $rk^{j+1}$, so $|B(z^{k^j})|_2=2^{-r_0k^{j+1}}$,
  $r_0$ = first index where $\sigma(0),\sigma(1)$ differ.
- $V$ transcendental over $\mathbb Q(z)$: $V$ has integer coefficients and radius of convergence 1, so by Pólya–Carlson it is
  rational or has $|z|=1$ as natural boundary; an algebraic function has no natural boundary, so $V$ would be rational,
  $V=P/Q$, $Q\in\mathbb Z[z]$, $Q(0)=1$; then $v$ obeys a linear recurrence whose state takes finitely many values
  ($v_t\in\{0,1\}$), so $v$ is eventually periodic. Contradiction.
- $g_1-g_0\ne0$: terms before $r_0$ cancel, the term at $r_0$ has valuation $r_0$, later terms $>r_0$; so $v_2(g_1-g_0)=r_0$.
So $V(z)$ is transcendental, hence so is $\Phi_d(v)$. ∎

Checks: council/sessions/20261209-collatz/work/skeptic_T022_audit.py (.out): identity on 360 (morphism, d) pairs
by an independent code path, $v_2(g_1-g_0)=r_0$ and $v_2(B(z^{k^j}))=r_0k^{j+1}$ asserted at every step.
Scope: a measure-zero family of words (like Theorem A); nothing about generic words.
