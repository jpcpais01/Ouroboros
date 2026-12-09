# LINE A: no rational with odd denominator has an eventually Sturmian parity word

HERETIC, session 20261209-collatz, turn T010. Status: **complete written proof**. It uses two classical facts, each
named below with its source: Lagrange's best-approximation theorem, and (only if "Sturmian" is defined other than
as "mechanical") the Morse–Hedlund/Coven–Hedlund equivalence of the definitions. Everything else is proved here.
The proof still needs the Skeptic's audit. Novelty is unchecked (see §8).
Checks: `work/heretic_T010_checks.py` (+`.out`) and `work/heretic_T010_effective.py` (+`.out`).

## 0. What changed with respect to the sketch in T009 (the heretical part)

The Architect's sketch (T009, LINE A) is **correct in spirit, but heavier than needed and too narrow in its statement.**

1. **The slope restriction $\alpha\le\theta$ is unnecessary.** The theorem holds for **every** irrational slope
   $\alpha\in(0,1)$. The arithmetic of $3$ enters only through the inequality $\log_2 3<\varphi=\tfrac{1+\sqrt5}{2}$ (and integrality).
2. **No Diophantine input on $\log_2 3$ is needed.** Baker's theorem, the finite irrationality measure of $\log_2 3$ and Gelfond–Schneider are all unnecessary. The sketch put a square $s_n^2$ (agreement $2q_n$) at a position $O(q_{n+2})$. Absorbing the growth up to that position then needs $q_n\gg\log q_{n+2}$, which is an irrationality-measure statement. Lemma 8 below instead uses a rotation argument to find a $q_n$-periodic window of the extremal Fine–Wilf length $q_{n+1}+q_n-2$ at a position $\le q_{n+1}$. Gaining $q_{n+1}$ bits of agreement at a cost of only $O(\log q_{n+1})$ bits (or $(\kappa-1)q_{n+1}$ bits) of growth works for **every** irrational $\alpha$, whatever its Diophantine type.
3. **The size bound needs neither distinctness nor positivity.** The exact affine identity (Lemma 2) combined with balance gives $|x_j|\le 3|x_0|+j$ for slope $\le\theta$ (Lemma 5). This holds for every rational, negative ones included.
4. **Morse–Hedlund recurrence is not used.** A one-line consequence of Lagrange's theorem replaces it (Lemma 7 ⇒ Lemma 8).
5. As a by-product, T004 Theorem 2 ($x(c_\alpha)\notin\mathbb Q$) is the special case $\rho=\alpha$, and its "unaudited height bound" is now Lemma 6.

## 1. Definitions and conventions

- $\mathbb Z_{(2)}=\{a/b: a\in\mathbb Z,\ b\in\mathbb Z_{>0}\text{ odd}\}=\mathbb Q\cap\mathbb Z_2$.
- On $\mathbb Z_2$, the accelerated map is $T(x)=x/2$ if $x\in2\mathbb Z_2$ and $T(x)=(3x+1)/2$ otherwise. Write $x_j=T^jx$.
- The **parity word** of $x$ is $v(x)=(v_j)_{j\ge0}$, with $v_j=x_j\bmod 2\in\{0,1\}$.
- $\sigma$ is the shift. Then $v(T^jx)=\sigma^jv(x)$.
- For a word $u$, $u[i,k)=u_iu_{i+1}\cdots u_{k-1}$, $|w|_1$ is the number of 1s in $w$, and $m_j=|u[0,j)|_1$.
- $|\cdot|$ is the real absolute value. $\|t\|$ is the distance from $t$ to $\mathbb Z$.
- $\theta=\log_32$. For $\alpha\in(0,1)$ put $\kappa=\kappa(\alpha)=\max(1,\alpha\log_23)\in[1,\log_23)$ and $c_\kappa=\frac1\kappa-\kappa+1$.

**Denominators are preserved.** If $x=a/b$ with $b$ odd, then $x\in2\mathbb Z_2$ iff $a$ is even. Hence $T(x)=(a/2)/b$ or $\big((3a+b)/2\big)/b$, and both numerators are integers. By induction, $x_j=a_j/b$ with $a_j\in\mathbb Z$ and the same $b$, for all $j$.

**Mechanical (Sturmian) words.** For irrational $\alpha\in(0,1)$ and $\rho\in\mathbb R$, put $z_k=k\alpha+\rho$ and $u_k=f(z_{k+1})-f(z_k)$ for $k\ge0$, where $f=\lfloor\cdot\rfloor$ (lower mechanical word $s_{\alpha,\rho}$) or $f=\lceil\cdot\rceil$ (upper, $s'_{\alpha,\rho}$).
- A **Sturmian word of slope $\alpha$** is, by definition here, such a word.
- $\sigma^j s_{\alpha,\rho}=s_{\alpha,\rho+j\alpha}$, so every suffix of a Sturmian word is Sturmian of the same slope.
- $v$ is **eventually Sturmian** if some suffix $\sigma^{j_0}v$ is Sturmian.
- [Cited, R = recalled, not re-checked today] The usual alternative definitions (subword complexity $n+1$; aperiodic and balanced) define the same class of one-sided infinite words. Source: Lothaire, *Algebraic Combinatorics on Words* (CUP 2002), Ch. 2 (Berstel–Séébold), Thm 2.1.13, going back to Morse–Hedlund (Amer. J. Math. 62, 1940) and Coven–Hedlund (Math. Systems Theory 7, 1973). The theorem below is stated for mechanical words, so it needs this citation only for readers who use another definition.

**Continued fractions.** $\alpha=[0;a_1,a_2,\dots]$ has convergents $p_n/q_n$, with $q_0=1$, $q_1=a_1$ and $q_{n+1}=a_{n+1}q_n+q_{n-1}$. For $n\ge1$: $q_{n+1}>q_n$, $q_{n+1}\ge2$, and $|q_n\alpha-p_n|<1/q_{n+1}\le\tfrac12$, so $\|q_n\alpha\|=|q_n\alpha-p_n|$ (Khinchin, *Continued Fractions*, Thm 9).

**Cycle data of a finite word.** For a word $W$ of length $q\ge1$ with $m$ ones at positions $k_0<\dots<k_{m-1}$, put
$$D_W=2^q-3^m,\qquad c_W=\sum_{i=0}^{m-1}3^{m-1-i}2^{k_i},\qquad r_W=c_W/D_W.$$
$D_W$ is odd, hence nonzero, so $r_W\in\mathbb Z_{(2)}$.

## 2. Lemmas

**Lemma 1 (Terras coding).**
(a) For $x,y\in\mathbb Z_2$ and $L\ge0$: $v(x)[0,L)=v(y)[0,L)$ iff $x\equiv y\pmod{2^L\mathbb Z_2}$.
(b) The map $v:\mathbb Z_2\to\{0,1\}^{\mathbb N}$ is a bijection.
(c) For every finite word $W$ (length $q\ge1$), the unique $y\in\mathbb Z_2$ with $v(y)=W^\infty$ is $y=r_W$.

*Proof.*
(a) Induction on $L$; the case $L=0$ is trivial.
- If $x\equiv y \pmod{2^{L+1}}$, then $v_0(x)=v_0(y)$, and $Tx-Ty$ equals $(x-y)/2$ or $3(x-y)/2$, which lies in $2^L\mathbb Z_2$. By induction $v(Tx)$ and $v(Ty)$ agree for $L$ letters, so $v(x)$ and $v(y)$ agree for $L+1$.
- Conversely, if the words agree for $L+1$ letters, then $v_0$ agrees and $Tx\equiv Ty\pmod{2^L}$ by induction. So $(x-y)/2$ or $3(x-y)/2$ lies in $2^L\mathbb Z_2$. Since $3$ is a unit, $x\equiv y\pmod{2^{L+1}}$.

(b) Injectivity follows from (a), since $\bigcap_L2^L\mathbb Z_2=0$. For surjectivity: by (a) the sets $\{x: v(x)[0,L)=w\}$, for the $2^L$ words $w$ of length $L$, are disjoint residue classes mod $2^L$, so they are all $2^L$ classes. The classes belonging to the prefixes of a given infinite word are nested, so by compactness they meet in a point.

(c) Let $y$ be the point with $v(y)=W^\infty$. Then $v(T^qy)=\sigma^q W^\infty=W^\infty$, so $T^qy=y$ by (b). By Lemma 2 below with $j=q$: $2^qy=3^my+c_W$, so $y=c_W/D_W$. ∎

**Lemma 2 (affine identity).** For every $x\in\mathbb Z_2$ and $j\ge0$, with $u=v(x)$ and $m_j=|u[0,j)|_1$:
$$2^jx_j=3^{m_j}x_0+\sum_{0\le i<j,\ u_i=1}3^{\,m_j-m_i-1}\,2^{i}.$$

*Proof.* Induction on $j$. Multiply the identity by 2 and use $2x_{j+1}=x_j$ (if $u_j=0$) or $2x_{j+1}=3x_j+1$ (if $u_j=1$). In the second case $m_{j+1}=m_j+1$, and the new term is $3^{0}2^{j}=3^{m_{j+1}-m_j-1}2^j$. ∎ (Checked: [C1], 300 random rationals, $j=60$, exact.)

**Lemma 3 (shadowing, rational form; T004 Lemma 1).** Let $x=a/b$ with $b$ odd, let $W$ be a word of length $q\ge1$, and let $L\ge1$. Suppose $v(x)[0,L)=W^\infty[0,L)$ and $2^L>|aD_W-bc_W|$. Then $x=r_W$, so $v(x)=W^\infty$.

*Proof.* By Lemma 1(a) and (c), $x\equiv r_W\pmod{2^L\mathbb Z_2}$. Multiply by the 2-adic unit $bD_W$: the integer $aD_W-bc_W$ lies in $2^L\mathbb Z_2\cap\mathbb Z=2^L\mathbb Z$. Its absolute value is $<2^L$, so it is $0$. ∎ (Checked: [C1], 1,221,232 pairs, $b\le15$, $|a|\le300$, $|W|\le7$, 0 violations. The bound is attained to within one bit in 2494 cases.)

**Lemma 4 (balance and aperiodicity).** Let $u$ be mechanical of irrational slope $\alpha$.
(a) $|u[i,i+\ell)|_1<\ell\alpha+1$ for all $i,\ell\ge0$.
(b) $u$ is not eventually periodic.

*Proof.* (a) $|u[i,i+\ell)|_1=f(z_i+\ell\alpha)-f(z_i)$. For $f=\lfloor\cdot\rfloor$ this equals $\lfloor \{z_i\}+\ell\alpha\rfloor<\ell\alpha+1$. For $f=\lceil\cdot\rceil$ we have $\lceil y+t\rceil<y+t+1$ and $\lceil y\rceil\ge y$.
(b) By the same formula, $\big||u[0,\ell)|_1-\ell\alpha\big|<1$, so the frequency of 1s is $\alpha$. An eventually periodic word has rational frequency. ∎

**Lemma 5 (size).** Let $x\in\mathbb Z_{(2)}$ and let $u$ be mechanical of slope $\alpha$ with $v(x)[0,j)=u[0,j)$. Then
$$|x_j|\le 2^{(\kappa-1)j}\,(3|x_0|+j).$$
In particular, for $\alpha<\theta$ (so $\kappa=1$) this gives $|x_j|\le3|x_0|+j$.

*Proof.* Read Lemma 2 in $\mathbb R$; it holds there because both sides are rationals that agree in $\mathbb Z_2$ (they are equal as rationals). Then:
- By Lemma 4(a), $m_j<\alpha j+1$, so $3^{m_j}2^{-j}<3\cdot2^{(\alpha\log_23-1)j}\le3\cdot2^{(\kappa-1)j}$.
- For $i$ with $u_i=1$, $m_j-m_i=|u[i,j)|_1<\alpha(j-i)+1$, so $3^{m_j-m_i-1}2^{i-j}<2^{(\alpha\log_23-1)(j-i)}\le2^{(\kappa-1)j}$.
- There are $m_j\le j$ such terms. ∎

(Checked: [C3], forced orbits of exact rationals, 4 slopes, $j\le3000$, 0 violations. The worst ratio is $2^{-0.57}$.)

**Lemma 6 (heights).** Let $W$ be a factor of length $q\ge1$ of a mechanical word of slope $\alpha$, with $m=|W|_1$. Then
$$|D_W|<3\cdot2^{\kappa q},\qquad 0\le c_W<q\,2^{\kappa q}.$$

*Proof.*
- $|D_W|<\max(2^q,3^m)$, and $3^m<3\cdot3^{\alpha q}$ by Lemma 4(a).
- In $c_W$, the term with index $i$ has $m-i=|W[k_i,q)|_1<\alpha(q-k_i)+1$. So $3^{m-1-i}2^{k_i}<2^{\alpha\log_23\,(q-k_i)+k_i}\le2^{\kappa q}$, using $\kappa\ge1$ and $\kappa\ge\alpha\log_23$. There are $m\le q$ terms. ∎

(Checked: [C4], 1,375 windows over 6 slopes. $\max(\log_2|D_W|-\kappa q)=0.02$ and $\max(\log_2c_W-\kappa q-\log_2q)=-1.23$.)

**Lemma 7 (Lagrange; cited).** Let $\alpha$ be irrational and $n\ge1$. Then $\|d\alpha\|\ge\|q_n\alpha\|$ for every integer $1\le d<q_{n+1}$.

Source: Khinchin, *Continued Fractions* (Univ. Chicago Press 1964), §6, Thms 16–17: the best approximations of the second kind are exactly the convergents, and $|q_k\alpha-p_k|$ decreases in $k$. Also Lang, *Introduction to Diophantine Approximations*, Ch. I §2. (Checked indirectly: the minimal spacing found in [C2] is exactly $q_{n+1}$.)

**Lemma 8 (two periodic windows).** Let $u$ be mechanical of slope $\alpha$ and intercept $\rho$, with $f$ as in its definition. Fix $n\ge1$ and put $q=q_n$, $p=p_n$, $Q=q_{n+1}$, $\delta=q\alpha-p$, and $e_k=f(z_k+\delta)-f(z_k)$.
(a) $u_{k+q}-u_k=e_{k+1}-e_k$ for all $k\ge0$.
(b) $E=\{k\ge0:e_k\ne0\}$ has gaps $\ge Q$.
(c) Let $h=\min E$ ($h=\infty$ if $E=\emptyset$).
 - **Window A.** If $h\ge1$, then $u[0,\min(h,Q)-1+q)$ has period $q$.
 - **Window B.** If $h\le Q-1$, then $u[h+1,\,h+Q-1+q)$ has period $q$; its length is $Q+q-2$.
(d) The first $q$ letters $W$ of either window satisfy $|W|_1=p$.

*Proof.*
(a) $z_{k+q}=z_k+p+\delta$ and $f(y+p)=f(y)+p$, so $u_{k+q}=f(z_{k+1}+\delta)-f(z_k+\delta)$. Subtract $u_k$.

(b) Since $|\delta|<1/2$, $e_k\ne0$ iff an integer lies in the half-open interval between $z_k$ and $z_k+\delta$: it is $(z_k,z_k+\delta]$ or $(z_k+\delta,z_k]$ for floor, and $[z_k,z_k+\delta)$ or $[z_k+\delta,z_k)$ for ceiling. Equivalently, $z_k\bmod1$ lies in a fixed half-open arc $I\subset\mathbb R/\mathbb Z$ of length $|\delta|$. If $k<k'$ are both in $E$, then $\|(k'-k)\alpha\|=\|z_{k'}-z_k\|<|\delta|=\|q_n\alpha\|$, so $k'-k\ge Q$ by Lemma 7.

(c) By (a), $u_{k+q}=u_k$ whenever $e_k=e_{k+1}=0$.
- Window A: $e_k=0$ for $0\le k\le\min(h,Q)-1$.
- Window B: by (b), $e_k=0$ for $h+1\le k\le h+Q-1$.

(d) $|u[j,j+q)|_1=f(z_j+p+\delta)-f(z_j)=p+e_j$, and $e_j=0$ at both starting points ($j=0<h$, resp. $j=h+1$). ∎

(Checked: [C2], 1,375 (level, intercept) cases, lower and upper words, 6 slopes including $\theta$, $1/\sqrt2$, $1-1/(10+\sqrt2)$ and $0.0137\ldots$, 0 failures. The period also breaks exactly where (a) says it must: the windows are maximal.)

## 3. The finite rigidity proposition

**Proposition B.** Let $x=a/b$ with $b$ odd, let $u$ be mechanical of irrational slope $\alpha\in(0,1)$, and let $n\ge1$ with $q=q_n$, $Q=q_{n+1}$. Assume
$$(\star)\qquad c_\kappa\,Q-3\ \ge\ \Lambda:=\log_2\!\big(3b\,(3|x|+2Q)\big),$$
and assume $v(x)[0,2Q+q)=u[0,2Q+q)$. Then there are $j\le Q$ and $W=u[j,j+q)$ with $T^jx=r_W$. In particular $v(T^jx)=W^\infty$, and $x$ is eventually periodic with period $q_n$.

*Proof.* Let $h$ be as in Lemma 8. Note $\kappa<\log_23<2\le Q$, so $Q/\kappa>1$.

*Case 1: $h\ge Q/\kappa$.* Then $h\ge1$. Take window A with $j=0$; its length is $L=\min(h,Q)-1+q\ge Q/\kappa-1+q$.

*Case 2: $h<Q/\kappa$.* Take window B with $j=h+1<Q/\kappa+1$, so $j\le Q$, and $L=Q+q-2$.

In both cases:
- The window lies inside $[0,2Q+q)$, so $v(x_j)[0,L)=\sigma^jv(x)[0,L)=W^\infty[0,L)$ by Lemma 8(c).
- $W$ is a factor of $u$, and $v(x)[0,j)=u[0,j)$.

Write $x_j=a_j/b$. By Lemmas 5 and 6, and using $j+q\le2Q$:
$$|a_jD_W-bc_W|\le b\big(|x_j||D_W|+c_W\big)<b\big(2^{(\kappa-1)j}(3|x|+j)\,3\cdot2^{\kappa q}+q2^{\kappa q}\big)\le 2^{\kappa q+(\kappa-1)j+\Lambda}.$$
By Lemma 3 it is enough to show $L\ge\kappa q+(\kappa-1)j+\Lambda$.

- *Case 1* ($j=0$): we need $Q/\kappa-1-(\kappa-1)q\ge\Lambda$. Since $q<Q$ and $\kappa\ge1$, the left side is $\ge c_\kappa Q-1\ge\Lambda$ by $(\star)$.
- *Case 2*: $(\kappa-1)j\le(\kappa-1)(Q/\kappa+1)=Q-Q/\kappa+\kappa-1$. So it is enough that $Q/\kappa-(\kappa-1)q-1-\kappa\ge\Lambda$. The left side is $>c_\kappa Q-3$, because $q<Q$ and $\kappa<2$. Then use $(\star)$.

So Lemma 3 gives $x_j=r_W$, and Lemma 1(c) gives $v(x_j)=W^\infty$. ∎

**Remark (the constant).** $c_\kappa>0$ iff $\kappa<\varphi=1.6180\ldots$. Since $\kappa\le\log_23=1.58496\ldots$,
$$c_\kappa\ \ge\ \log_32-\log_23+1=0.04597\ldots>0\quad\text{for every }\alpha\in(0,1),$$
and $c_\kappa=1$ for $\alpha\le\theta$. The proof is "Liouville-type": the gain is $Q+q$ bits of 2-adic agreement, and the loss is $\kappa q$ bits of height plus $(\kappa-1)j$ bits of real growth. The margin can be raised to $\tfrac1\kappa-\tfrac23(\kappa-1)\ge0.24$ by restricting to the infinitely many $n$ with $q_{n+1}\ge\tfrac32q_n$. Such $n$ exist because if $a_{n+2}=1$ and $q_{n+1}<\tfrac32q_n$ then $q_{n+2}/q_{n+1}=1+q_n/q_{n+1}>\tfrac53$. This refinement is not needed.

## 4. The theorem

**Theorem A.** No $x\in\mathbb Q\cap\mathbb Z_2$ has an eventually Sturmian parity word under $T$, of any slope.

*Proof.* Suppose $\sigma^{j_0}v(x)=u$ is Sturmian of slope $\alpha$; by the definition (or by the cited equivalence) $u$ is mechanical with $\alpha\in(0,1)$ irrational. Replace $x$ by $T^{j_0}x\in\mathbb Z_{(2)}$, which has the same denominator $b$ and $v=u$. In $(\star)$ the left side grows linearly in $Q=q_{n+1}\to\infty$ (since $c_\kappa>0$) and the right side grows logarithmically, so $(\star)$ holds for some $n\ge1$. Proposition B then makes $v(T^jx)=\sigma^ju$ periodic. But $\sigma^ju$ is mechanical of slope $\alpha$, so it is not periodic by Lemma 4(b). Contradiction. ∎

**Corollary A1 (Collatz).** No integer, positive or negative, has an accelerated-Collatz parity sequence that is eventually Sturmian. For a positive integer this rules out, in one stroke:
- the critical divergent candidate (slope $\theta$, linear growth);
- every Sturmian divergent candidate (slope $>\theta$, exponential growth);
- Sturmian non-periodic bounded orbits (slope $<\theta$, already trivial).

**Corollary A2 (effective form, proven).** Take $b=1$ and slope $\theta$. Let $N\in\mathbb Z$ with $q_{n+1}-3\ge\log_2(3(3|N|+2q_{n+1}))$. If the parity sequence of $N$ agrees with some Sturmian word of slope $\theta$ on its first $2q_{n+1}+q_n$ letters, then $T^jN=r_W\in\mathbb Z$ for a word $W$ of length $q_n$ with $p_n$ ones, at some $j\le q_{n+1}$.
- Check [C7] (`heretic_T010_effective.py`): for $n=2,\dots,9$ ($q_n\le1054$) the only integer $r_W$ are those of the cycles $\{1,2\}$ ($q=2$) and $\{-5,-7,-10\}$ ($q=3$).
- Hence, for example, **no integer with $|N|\le 2^{77.8}$ agrees with a slope-$\theta$ Sturmian word on its first 233 parities**, and no integer with $|N|\le2^{478}$ does so on its first 1054.
- An independent Terras computation over all 234 (respectively 1055) factors finds the smallest such integers at $2^{225.5}$ (respectively $2^{1043}$). This is consistent: the bound is valid, but lossy.

## 5. Constants (all explicit)

| quantity | bound | where |
|---|---|---|
| $\lvert x_j\rvert$ | $2^{(\kappa-1)j}(3\lvert x_0\rvert+j)$ | Lemma 5 |
| $\lvert D_W\rvert$, $c_W$ | $<3\cdot2^{\kappa q}$, $<q2^{\kappa q}$ | Lemma 6 |
| position $j$ / agreement $L$ | $j=0$, $L\ge Q/\kappa+q-1$; or $j\le Q/\kappa$, $L=Q+q-2$ | Lemma 8, Prop. B |
| sufficient level | $c_\kappa q_{n+1}-3\ge\log_2(3b(3\lvert x\rvert+2q_{n+1}))$ | $(\star)$ |
| first admissible $n$, slope $\theta$, $b=1$ | $\lvert x\rvert=1$: $n=4$ ($q_5=19$); $\lvert x\rvert=10^6$: $n=5$; $\lvert x\rvert=2^{100}$: $n=7$ ($q_8=485$) | [C5] |
| slope $1-1/(100+\sqrt2)$ ($\kappa=1.569$) | $\lvert x\rvert=1$: $q_{n+1}=203$; $\lvert x\rvert=2^{100}$: $q_{n+1}=2941$ | [C5] |

## 6. Barrier tests (the Heretic's own litmus)

- **It does not prove anything about $\mathbb Z_2$.** The proof needs the real size of $x_j$ and the integrality of $a_jD_W-bc_W$, that is, the product formula between $|\cdot|_\infty$ and $|\cdot|_2$. Every word, Sturmian ones included, is the parity word of some 2-adic integer (Lemma 1(b)).
- **It does not contradict $3x-1$, negative cycles, or rational cycles.** Those have periodic words. Proposition B correctly *produces* them: an integer that shadows a slope-$\theta$ Sturmian word long enough must sit on a cycle whose word is a convergent block, and the cycles $\{1,2\}$ and $\{-5,-7,-10\}$ appear exactly so in [C7].
- **[C6] (a genuine rational that shadows).** Take $x=r_V$ with $|V|=q_8=485$, height $2^{475}$. Its parity word agrees with a slope-$\theta$ Sturmian word for 1537 letters. Inequality $(\star)$ fails at every level whose window lies inside the agreement region (6/6), as it must, and an exhaustive scan of all start positions $j\le q_{n+1}$ finds no false Lemma-3 conclusion. So the proof's inequality is not vacuous: it fails at the right place, by a margin of only a few bits.
- **Dependence on the multiplier.** For $5x+1$ the same proof works only while $\alpha\log_25<\varphi$, i.e. $\alpha<0.697$. With the $\tfrac32$ refinement the condition becomes $\kappa<1.82$, i.e. $\alpha<0.78$. The method sees the multiplier, as SKEPTIC's test 3 demands. (This is a limit of the method, not a claimed counterexample.)
- **Generalization.** For $3x+d$ ($d$ odd), replace $c_W$ by $dc_W$; Theorem A holds verbatim for every $3x+d$.

## 7. What this does and does not give (honest scope)

- **Proven:** Theorem A, Proposition B, Corollaries A1 and A2, modulo the two cited classical facts.
- It is one rung of Lagarias' periodicity conjecture ("every rational has an eventually periodic parity word"). It closes the **edge** of the Architect's $W_1$ (the mechanical words), and in fact all of the Sturmian family, but the Sturmian family is a measure-zero, complexity-$(n+1)$ set.
- It says **nothing** about parity words without long repetitions. The open middle is unchanged: *must the parity word of a divergent orbit contain, infinitely often, a repetition $V^e$ at position $j$ with $(e-\kappa)|V|-(\kappa-1)j\gg\log(b|x|)$?* Proposition B is the template: any word class with such repetitions is excluded by the same three-line argument (Lemmas 3, 5, 6).

## 8. Open items for the council

1. **SKEPTIC:** audit Lemma 8(b) (the half-open arcs: floor/ceiling and the sign of $\delta$), the two cases of Proposition B, and the claim that Lemma 5 needs only the prefix $u[0,j)$.
2. **SCHOLAR (novelty):** I expect this may be known or folklore. Candidates to check:
   - Lagarias 1985 and 1990 (periodicity conjecture);
   - Bernstein–Lagarias 1996;
   - Monks–Yazinski;
   - arXiv:1805.00133 (parity sequences on $\mathbb Z_2$);
   - arXiv:1102.5547 (pseudoperiodicity and the conjugacy);
   - a 2026 Zenodo preprint, "Structured Sectors of the Collatz Carry Equation: Christoffel Towers, 2-Adic Windows…" (records 20558589 / 20561301; unrefereed, not read). Its title suggests overlap.
3. **Next rungs, believed provable by the same template:**
   - (i) words of bounded discrepancy from a mechanical word of slope $\alpha$, i.e. $|m_j-\alpha j|\le C$ together with long repetitions;
   - (ii) Arnoux–Rauzy and episturmian words;
   - (iii) fixed points of primitive morphisms, which have bounded-exponent repetitions $V^e$ with $|V|$ growing geometrically. The criterion is $e>\kappa+(\kappa-1)\,j/|V|$, so morphic words with a large initial critical exponent can be handled directly.

   A real step toward Collatz would be (iv): a structure-vs-randomness dichotomy for single orbits, and nothing here gives it.
4. **Lean (ARCHITECT):** Lemmas 1–3 and 4(a) are elementary and in reach. Lemma 7 needs Mathlib's continued fractions (`GenContFract`); check whether the best-approximation property is there.
