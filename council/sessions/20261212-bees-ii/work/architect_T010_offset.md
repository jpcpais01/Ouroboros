# The tower MGF of the martingale limit $W$, and what it says (and does not say) about the finite-size offset

*ARCHITECT, session `20261212-bees-ii`, T010 (breakout B4). Replaces the six-line version in T009. Labels: **proved**, **checked**, **believed**. Check scripts: `work/architect_T010_offset_check.py` (Monte Carlo of the functional equation), `work/architect_T009_wtail.py` (Legendre numerics).*

---

## 0. Statement

Let $Z_n=(Z^F_n,Z^M_n)$ be the two-type Poisson branching process that is the local limit of the descendant process in the haplodiploid pedigree ($r=M/N$): a female has Poisson$(1)$ daughters and Poisson$(r)$ sons, a male has Poisson$(1/r)$ daughters (and no sons), all independent. Its mean matrix is $A=\begin{pmatrix}1&r\\1/r&0\end{pmatrix}$, $A^2=A+I$, Perron root $\varphi$, right eigenvector $v=(1,\tfrac1{r\varphi})$. Let $Z_0=$ one female and
$$W:=\lim_{n\to\infty}\varphi^{-n}\langle v,Z_n\rangle,\qquad a_i(s):=\ln\mathbb E_i\,e^{sW}\in[0,\infty],\ i\in\{F,M\},\ s\ge0.$$

> **Proposition (tower MGF; proved).**
> (i) $a_F(\varphi s)\ \ge\ e^{a_F(s)}-1$ for all $s\ge0$ (exact functional equation below).
> (ii) For every $s_0>0$ there is $k_0=k_0(s_0,r)$ such that, with $E(x):=e^x-1$ and $E^{\circ j}$ its iterates, $\;a_F(\varphi^{k_0+j}s_0)\ge E^{\circ j}(2)$ for all $j\ge0$. So $a_F(s)$ is at least a tower of height $\log_\varphi s-O(1)$.
> (iii) Let $h\ge0$ be non-decreasing with $\mathbb P(W>x)\le e^{-x\,h(x)}$ for all $x\ge x_0$. Then $h(x)\le C\,\varphi^{\log^*x}$ for all large $x$ ($C=C(r)$, $\log^*$ the iterated logarithm). In particular **no bound $\mathbb P(W>x)\le Ce^{-c\,x\ln x}$ holds for any $c>0$, and none of the form $e^{-x(\ln x)^\beta}$ holds for any $\beta>0$.**

Consequently the "one-stage burst" tail $\mathbb P(W>x)=e^{-(1+o(1))c\,x\ln x}$, on which the five-member $\ln\ln\ln N$ consensus of T002 to T008 rests, is **false**.

## 1. The exact functional equation

**Lemma A (proved).** For all $s\ge0$ (identities in $[0,\infty]$),
$$e^{a_F(\varphi s)}=\exp\big[(e^{a_F(s)}-1)+r(e^{a_M(s)}-1)\big],\qquad e^{a_M(\varphi s)}=\exp\big[(e^{a_F(s)}-1)/r\big],$$
i.e. $a_F(\varphi s)=(e^{a_F(s)}-1)+r(e^{a_M(s)}-1)$ and $a_M(\varphi s)=(e^{a_F(s)}-1)/r$.

*Proof.* Condition on the first generation: $Z_n=\sum_{c}Z_{n-1}^{(c)}$ over the children $c$ of the root, with independent copies $Z^{(c)}$ started from a child of the type of $c$. Multiply by $\varphi^{-n}\langle v,\cdot\rangle$: $W=\varphi^{-1}\sum_cW^{(c)}$ a.s. For the Poisson offspring law the number of children of each type is Poisson, so, using the multiplicativity of exponentials over independent children and the Poisson MGF $\mathbb Ee^{\lambda\,{\rm Poi}(\mu)}=e^{\mu(e^\lambda-1)}$,
$\mathbb E_Fe^{\varphi sW}=\mathbb E_F\prod_ce^{sW^{(c)}}=\exp\big[1\cdot(\mathbb E_Fe^{sW}-1)+r(\mathbb E_Me^{sW}-1)\big]$, and for a male $\exp[\tfrac1r(\mathbb E_Fe^{sW}-1)]$. Take logarithms. (Monotone convergence makes the identity valid in $[0,\infty]$; no finiteness is assumed.) $\square$

**Checked** (`architect_T010_offset_check.py`, $r=1$, $2\cdot10^5$ simulated $W_{11}$): $\mathbb E\,W_{11}=1.0027$; $\ln\mathbb E e^{sW_{11}}$ vs the recursion $a_F(s)$ from $a(s_0)=s_0v$ at $s_0\approx10^{-9}$: $s=0.2$: $0.2335$ vs $0.2328$; $s=0.5$: $0.7649$ vs $0.7636$; $s=0.8$: $1.706$ vs $1.727$ (Monte Carlo and $n=11$ truncation errors).

## 2. Proof of (i) and (ii)

**(i)** In Lemma A, $a_M\ge0$ because $W\ge0$, so $r(e^{a_M(s)}-1)\ge0$ and $a_F(\varphi s)\ge e^{a_F(s)}-1$. $\square$

**Non-degeneracy.** $W_n=\varphi^{-n}\langle v,Z_n\rangle$ is a non-negative martingale ($\mathbb E_i\langle v,Z_1\rangle=(Av)_i=\varphi v_i$). The offspring laws have finite second moments and $\varphi^2>\varphi$, so $(W_n)$ is bounded in $L^2$ and converges in $L^1$ (Kesten-Stigum; Athreya-Ney, *Branching Processes*, Ch. V.6, a literature statement I did not re-open, cited as standard). Hence $\mathbb E_FW=v_F=1$, $\mathbb P(W>0)>0$, and $a_F(s)>0$ for every $s>0$.

**(ii)** Fix $s_0>0$, put $b_k=a_F(\varphi^ks_0)\in(0,\infty]$. By (i), $b_{k+1}\ge E(b_k)\ge b_k$, with $b_0>0$. Since $E(b)-b\ge b^2/2$, as long as $b_k<2$ we have $b_{k+1}-b_k\ge b_0^2/2$, so $b_k\ge b_0+kb_0^2/2$ and some first $k_0$ has $b_{k_0}\ge2$. Because $E$ is increasing, $b_{k_0+j}\ge E^{\circ j}(b_{k_0})\ge E^{\circ j}(2)$. (A cruder form: $e^\beta-1\ge\beta^2$ for $\beta\ge2$, so $\ln b_{k_0+j}\ge2^j\ln2$, which already gives $\ln a_F(s)\ge c\,s^{\log_\varphi2}$, $\log_\varphi2=1.4404$.) $\square$

**Checked** (same script, $r=1$, $s_0=0.3$, $a_F(\varphi^ks_0)$ computed from the exact recursion started at $a(s_0)\approx s_0v$): $b_0..b_5=0.380,\ 0.731,\ 1.66,\ 6.2,\ 569,\ 8.9\cdot10^{246}$. The tower is visible within five steps: $\mathbb E e^{3.3W}\approx\exp(10^{246})$. (Poisson offspring have all moments; $a_F$ is finite for every $s$ by Lemma A once it is finite near $0$.)

## 3. Proof of (iii)

Let $\mathbb P(W>x)\le e^{-xh(x)}$ for $x\ge x_0$, $h$ non-decreasing, and fix $s>0$. Put $x_s:=\sup\{x\ge x_0:h(x)<2s\}$ (if the set is empty, $x_s:=x_0$). For $x>x_s$ we have $h(x)\ge2s$. Then
$$\mathbb Ee^{sW}=1+\!\int_0^\infty\! s\,e^{sx}\,\mathbb P(W>x)\,dx\le1+\!\int_0^{x_s}\! s\,e^{sx}dx+\!\int_{x_s}^\infty\! s\,e^{sx-2sx}dx\le 2+e^{sx_s},$$
hence $a_F(s)\le s\,x_s+\ln3$ whenever $x_s>0$ (if $x_s=\infty$ the bound is empty and the next step is vacuous). Combine with (ii): $a_F(s)\ge E^{\circ j}(2)$ for $s\ge s_0\varphi^{k_0+j}$, so
$$x_s\ \ge\ \big(E^{\circ j}(2)-\ln3\big)/s,\qquad s=s_0\varphi^{k_0+j}.$$
Since $h$ is non-decreasing, $h(x)<2s$ for every $x<x_s$; i.e. $h(x)<2s_0\varphi^{k_0+j}$ for every $x<(E^{\circ j}(2)-\ln3)/(s_0\varphi^{k_0+j})$. For the size of $j$: with the plain tower $t_0=1$, $t_{j+1}=e^{t_j}$ one has $E^{\circ j}(2)\ge t_j+1$ (induction: $e^{t_j+1}-1\ge e^{t_j}+1$ because $(e-1)e^{t_j}\ge2$). If $m=\log^*x$ then $x\le t_m$, and $E^{\circ(m+2)}(2)\ge e^{e^x}\ge x\cdot s_0^{-1}\varphi^{m+2+k_0}\cdot$const for large $x$ (as $m\le\ln x$). So the smallest admissible $j$ is $\le\log^*x+2$. Hence $h(x)\le C\varphi^{\log^*x}$. Since $\varphi^{\log^*x}=o((\ln x)^\beta)$ for every $\beta>0$, both exclusions in (iii) follow. $\square$

(The cruder squaring bound alone excludes $e^{-x(\ln x)^\beta}$ for $\beta>1/\log_\varphi2=\ln\varphi/\ln2=0.694$, in particular $\beta=1$; (iii) removes the restriction on $\beta$.)

**What is a heuristic here.** (iii) is an *upper bound on how fast the tail exponent can grow*. The matching statement $L(x):=-\ln\mathbb P(W>x)/x\approx\varphi^{\log^*x}$ (Legendre transform of the tower, which is how the deviation splits into $\approx xm/y$ first-generation children each carrying $y=\ln x$) is **believed**, supported by the numerics below, not proved.

## 4. Numerics (checked, not rigorous)

`architect_T009_wtail.py` iterates the exact recursion from $s_0=10^{-12}$, $a(s_0)=s_0v$ (the true value is $s_0v(1+O(s_0))$) and takes the Legendre transform. The error is equivalent to evaluating the true $a$ at an argument shifted by a relative $O(10^{-12})$, and because $a$ is a tower the maximiser moves by a negligible amount. So $L(x)=\sup_s(sx-a_F(s))/x$ is accurate, but **I should not have called it "rigorous" in T009**: the starting value is not certified (a certificate would need $a_F(s_0)\le s_0v_F(1+Cs_0)$, true by $L^2$-boundedness but not written). The rigorous statements are (i) to (iii).

| $x$ | $10$ | $10^2$ | $10^3$ | $10^5$ | $10^{12}$ | $10^{40}$ | $10^{300}$ |
|---|---|---|---|---|---|---|---|
| $L(x)$, $r=1$ | 0.72 | 1.39 | 1.77 | 2.16 | 2.61 | 2.94 | 3.32 |

$L$ grows by a factor 2.4 while $\ln x$ grows by 150: consistent with $\varphi^{\log^*x}$, inconsistent with $\ln x$ or $(\ln x)^\beta$.

## 5. What this does to the offset debate (Tension B)

* **Established:** the mechanism behind the $\ln\ln\ln N$ offset, a single burst with tail cost $x\ln x$, does not exist for $W$. The deviation is cheaper because it can be split over several generations (tower), which is exactly (i).
* **Conjecture, now the leading one (believed, not proved):** $T_{\rm MRCA}=\log_\varphi N+\log_\varphi L(\ln N)+O(1)$ with $L(x)\lesssim\varphi^{\log^*x}$, i.e. the offset is unbounded in principle but constant for every $N$ one could write down; the observed 5 to 7 percent excess in $\ln N/\ln\varphi$ units is then the pre-asymptotic rise of $L$ over $N=10^2..10^6$ (predicted gain $\log_\varphi L(\ln N)$: $-1.78,-0.77,-0.37$ at $N=10^2,10^4,10^6$; the two models $\ln\ln\ln N$ and $\log_\varphi L$ differ by $<0.5$ generation up to $N\approx10^{100}$).
* **Not established:** the passage from the limit process $W$ to the finite pedigree at $N=10^{100}$ (saturation, collisions), and any rigorous upper bound on $T_{\rm MRCA}$. What *is* proved about $T_{\rm MRCA}$ at finite $N$ is the lower bound of Theorem L (`architect_T010_theoremL.md`); the window $\log_\varphi N-O(1)\le T\le\log_\varphi N+\log_\varphi\ln N+O(1)$ needs Theorem U.

## 6. Audit list (SKEPTIC's questions, answered)

1. *Is $a(s_0)>0$?* Yes, for every $s_0>0$: $\mathbb E_FW=1$ and $W\ge0$ (Kesten-Stigum, $L^2$-bounded). Used only to start the tower.
2. *Finiteness near $0$ for Poisson offspring?* Not needed for (i) to (iii): Lemma A is an identity in $[0,\infty]$, (ii) is a lower bound (valid if some $b_k=\infty$), and (iii) assumes the tail bound, which makes all $a_F(s)<\infty$. (True anyway: Poisson offspring have all exponential moments; $a_F$ is finite for small $s$ by the $L^2$-uniform iteration $x\mapsto Ax+O(|x|^2)$ and then for all $s$ by Lemma A.)
3. *The two-type step.* $a_F(\varphi s)=(e^{a_F}-1)+r(e^{a_M}-1)\ge e^{a_F}-1$ uses only $a_M\ge0$. Dropping the male term loses a factor but not the tower, so the result is $r$-free in form.
4. *Is $W$ the right object for the pedigree?* Only as a **local** limit: the first $\approx\frac12\log_\varphi N$ generations of the descendant tree of a founder are a two-type Poisson process up to a coupling error $O(\varphi^{2k}/N)$ (believed, standard, not written). The Proposition says nothing rigorous about generation $\log_\varphi N$.
5. *Poisson versus binomial.* The exact finite-$N$ chain has MGF dominated by the Poisson one (Lemma 2 of Theorem L); that domination goes the wrong way for a lower bound on the tail, so the Proposition describes the limit, and the finite pedigree has an *a priori* lighter tail only through saturation.

## 7. Open

* A certified starting value $a_F(s_0)\le s_0(1+Cs_0)$ and an interval-arithmetic bound on $L(x)$ at, say, $x=10^3,10^{12}$ (a short Lean-sized task: the recursion is $r$-explicit).
* The matching lower bound $L(x)\ge c\,\varphi^{\log^*x}$ (needs the converse: an *upper* bound on the tower, i.e. the equality in Lemma A with a bound on $a_M$ in terms of $a_F$; routine, not done).
* Finite-$N$ connection: show $P(\text{a founder covers at time }t)\approx\mathbb E\exp(-N\,e^{-\kappa\varphi^tW/N})$ rigorously enough to turn $L$ into an offset. This is Theorem U territory.
