# Transcendence of the Collatz conjugacy map on fixed points of constant-weight uniform morphisms

*Draft note, Ouroboros council (session 20261209-collatz, Theorem M0; novelty search in session 20261210-collatz-iii, SCHOLAR T019). Not refereed.*

## Abstract

Fix an odd $d\ge3$, and let $T_d:\mathbb Z_2\to\mathbb Z_2$ be $T_d(x)=x/2$ for even $x$ and $T_d(x)=(dx+1)/2$ for odd $x$. The parity word $v(x)\in\{0,1\}^{\mathbb N}$ of $x$ determines $x$. The inverse map is the conjugacy map
$$\Phi_d(v)=-\sum_{i\ge0}2^{k_i}d^{-(i+1)},$$
where $k_0<k_1<\cdots$ are the positions of the ones in $v$ (Lagarias 1985; Bernstein–Lagarias 1996).

We prove the following. Let $\sigma$ be a $k$-uniform morphism on $\{0,1\}$ whose two images contain the same number $m$ of ones, and let $v$ be a fixed point of $\sigma$ that is not eventually periodic. Then $\Phi_d(v)$ is transcendental over $\mathbb Q$.

Consequently, no algebraic 2-adic integer (in particular no rational number with odd denominator, and no integer) has a $T_d$-trajectory whose parity word ends in $v$. This covers the Thue–Morse word for every $d$. For $d=11$ the Thue–Morse word is out of reach of the Liouville/Subspace "single repetition" method, because its Diophantine exponent $5/3$ is below the height loss $\log_2 11$; the exponent is checked numerically, see Remark 3.

The proof has three steps:
- write $\Phi_d(v)$ as an affine image of the value of an order-one Mahler function at the 2-adically small rational point $z=2^k/d^m$;
- apply Mahler's order-one method at the place $2$;
- use the Pólya–Carlson theorem.

The archimedean size of $z$ (which may exceed $1$) plays no role.

## 1. The Mahler identity

Write $\sigma(e)=\sigma(e)_0\cdots\sigma(e)_{k-1}$ for $e\in\{0,1\}$. Put
$$a_e(z)=\sum_{r<k}\sigma(e)_r z^r\in\mathbb Z[z],\qquad n_e(r)=\#\{r'<r:\sigma(e)_{r'}=1\},\qquad g_e=\sum_{r<k,\ \sigma(e)_r=1}2^r d^{-(n_e(r)+1)}\in\mathbb Z_{(2)} .$$

**Lemma 1 (Mahler identity).** Suppose $|\sigma(0)|_1=|\sigma(1)|_1=m$ and $v=\sigma(v)$. Put $z=2^k/d^m$ and $V(z)=\sum_{q\ge0}v_qz^q\in\mathbb Z[[z]]$. Then, in $\mathbb Z_2$,
$$\Phi_d(v)=-\frac{g_0}{1-z}-(g_1-g_0)\,V(z),\qquad V(z)=\frac{a_0(z)}{1-z^k}+\big(a_1(z)-a_0(z)\big)V(z^k).$$

*Proof.*
1. **Splitting into blocks.** Since $v=\sigma(v)$, we have $v=\sigma(v_0)\sigma(v_1)\cdots$, so $v_{kq+r}=\sigma(v_q)_r$.
2. **Indexing the ones.** Block $q$ is preceded by exactly $mq$ ones, by constant weight. So a one at position $kq+r$ is the one with index $i=mq+n_{v_q}(r)$.
3. **Summing.** Grouping the series by blocks gives
$$\Phi_d(v)=-\sum_q 2^{kq}d^{-mq}g_{v_q}=-\sum_q z^q\big(g_0+(g_1-g_0)v_q\big),$$
   which is the first formula. All series converge 2-adically, since $|z|_2=2^{-k}$.
4. **The functional equation.**
$$V(z)=\sum_q\sum_r\sigma(v_q)_rz^{kq+r}=\sum_q\big(a_0(z)+(a_1-a_0)(z)v_q\big)z^{kq}=\frac{a_0(z)}{1-z^k}+(a_1-a_0)(z)V(z^k).\ \ \square$$

*Checks.* The identity was checked mod $2^{600}$ for 5 morphisms × 7 values of $d$. An independent code path checked 360 random pairs of a constant-weight morphism ($k\le7$) and $d$ mod $2^{400}$. Files: session 20261209-collatz, `work/visionary_T021_mahler.py` and `work/skeptic_T022_audit.py`.

## 2. Mahler's order-one method at a $p$-adic place

**Lemma 2.** Hypotheses:
- $p$ is a prime and $k\ge2$;
- $f\in\mathbb Z[[z]]$ satisfies $f(z)=A(z)+B(z)f(z^k)$, with $A\in\mathbb Z[[z]]\cap\mathbb Q(z)$ and $B\in\mathbb Z[z]$;
- $\alpha\in\mathbb Q$ satisfies $0<|\alpha|_p<1$ and $B(\alpha^{k^j})\neq0$ for all $j\ge0$.

If $f$ is transcendental over $\mathbb Q(z)$, then $f(\alpha)\in\mathbb Q_p$ is transcendental over $\mathbb Q$.

*Proof.* Suppose $\beta=f(\alpha)$ is algebraic. Let $K=\mathbb Q(\beta)\subset\mathbb Q_p$ and $D=[K:\mathbb Q]$, and let $h$ be the absolute logarithmic Weil height.

1. **The auxiliary series.** For $L\ge1$ choose integers $a_{ij}$ ($0\le i,j\le L$), not all zero, such that
$$E(z)=\sum a_{ij}z^if(z)^j$$
   vanishes to order $T\ge(L+1)^2-1\ge L^2$ at $0$. This is possible because it imposes $(L+1)^2-1$ linear conditions on $(L+1)^2$ unknowns. We have $E\ne0$ because $f$ is transcendental, and $E\in\mathbb Z[[z]]$. Let $e_T\neq0$ be its first nonzero coefficient.
2. **Iterating the functional equation.** We have
$$f(z)=A_n(z)+B_n(z)f(z^{k^n}),\qquad B_n=\prod_{j<n}B(z^{k^j}),\qquad A_n=\sum_{j<n}A(z^{k^j})\prod_{i<j}B(z^{k^i}).$$
   All of these converge at $\alpha$. Moreover $A(\alpha^{k^j})\in\mathbb Q$, since a rational function that is a power series converging on the open unit disc has no pole there. Hence $f(\alpha^{k^n})=(\beta-A_n(\alpha))/B_n(\alpha)\in K$.
3. **Upper bound at $p$.** Put $\gamma_n=E(\alpha^{k^n})\in K$. Once $|\alpha^{k^n}|_p<|e_T|_p$, the ultrametric inequality gives $|\gamma_n|_p=|e_T|_p|\alpha|_p^{Tk^n}$. Hence $\gamma_n\ne0$ and
$$-\log|\gamma_n|_p\ge Tk^n\log(1/|\alpha|_p).$$
4. **Height bound.** We have $h(\alpha^{k^j})=k^jh(\alpha)$. So $h(A_n(\alpha)),\,h(B_n(\alpha))\le c_1k^n$, which gives $h(f(\alpha^{k^n}))\le c_2k^n$ and
$$h(\gamma_n)\le C_L+L\,(h(\alpha)+c_2)\,k^n.$$
   Here $c_1,c_2$ do not depend on $L$.
5. **Liouville at $p$.** By the product formula, $-\log|\gamma|_p\le D\,h(\gamma)$ for $\gamma\in K^\times$. Combining with steps 3 and 4, dividing by $k^n$ and letting $n\to\infty$ gives
$$L^2\log(1/|\alpha|_p)\le DL(h(\alpha)+c_2).$$
   This is false for large $L$. $\square$

*Remarks.*
- No Siegel lemma and no zero estimate are needed. The size of the $a_{ij}$ enters only the constant $C_L$.
- $p$-adic versions of Mahler's method are in print. See T.-Q. Wang, *Acta Math. Sinica* 22 (2006) 187–194; T.-Q. Wang and G. Xu, *Adv. Math. (China)* 35 (2006) 463–475; and, at $b=p^w$, Bugeaud–Yao (preprint), Thm 3.1. Lemma 2 may well be a special case of these. We include the short proof so that the note is self-contained.

## 3. The theorem

**Theorem M0.** Let $d\ge3$ be odd. Let $\sigma$ be a $k$-uniform morphism on $\{0,1\}$ with $|\sigma(0)|_1=|\sigma(1)|_1$. Let $v=\sigma(v)$ be not eventually periodic. Then $\Phi_d(v)$ is transcendental.

The same holds for every suffix $S^jv$ of $v$, and for the fixed points of every power $\sigma^j$, which again have constant weight. Hence no algebraic $x\in\mathbb Z_2$ has a $T_d$-parity word with a suffix in this family.

*Proof.* Apply Lemma 2 with $p=2$, $\alpha=z=2^k/d^m$, $f=V$, $A=a_0/(1-z^k)$ and $B=a_1-a_0$. We check the hypotheses in turn.

- **$|z|_2=2^{-k}$.** This holds because $d$ is odd.
- **$B(z^{k^j})\ne0$ for all $j$.**
  - Let $r_0$ be the first index where $\sigma(0)$ and $\sigma(1)$ differ. Then the lowest-order term of $B$ is $\pm z^{r_0}$.
  - The coefficients of $B$ lie in $\{0,\pm1\}$, and the monomials $z^{rk^j}$ have distinct 2-adic valuations $rk^{j+1}$.
  - So $v_2\big(B(z^{k^j})\big)=r_0k^{j+1}$, which is finite.
- **$V$ is transcendental over $\mathbb Q(z)$.**
  - The coefficients of $V$ lie in $\{0,1\}$, and infinitely many are $1$ because $v$ is aperiodic. So $V$ has radius of convergence $1$.
  - By the Pólya–Carlson theorem, $V$ is either rational or has the unit circle as a natural boundary. An algebraic function has finitely many singularities, so if $V$ were algebraic it would be rational.
  - The coefficients of a rational power series satisfy a linear recurrence from some point on. A $\{0,1\}$-valued linear recurrence has finitely many states, so it is eventually periodic. That contradicts the hypothesis on $v$.
- **$g_1-g_0\neq0$.** The terms with $r<r_0$ cancel, and the term at $r_0$ has 2-adic valuation exactly $r_0$. So $v_2(g_1-g_0)=r_0$.

By Lemma 1, $\Phi_d(v)$ is a nonconstant affine function of $V(z)$ with rational coefficients, so it is transcendental.

For suffixes: $\Phi_d(S^jv)=T_d^j\Phi_d(v)$, and $T_d^j$ acts on a given orbit by a fixed affine map with rational coefficients. So an algebraic $x$ with $v(x)$ ending in $v$ would make $\Phi_d(v)$ algebraic. $\square$

*Checks.*
- Lemma 2 was audited by the Skeptic (session 1, T022/T023) and every step redone by a second reader (Intuitionist, T024).
- Exact checks: $v_2(E(\alpha^{k^n}))=v_2(e_T)+Tk\cdot k^n$ for integer-kernel $E$ with $L\le3$; $h(A_n),h(B_n)=O(k^n)$. File: `work/intuitionist_T024_lemmaP.py`.
- LLL on $\Phi_{11}(\mathrm{TM})\bmod2^{400}$ finds no relation of degree $\le8$, while the controls are found.

**Remark 3 (why this is past the Liouville limit).**
- The periodic approximants of a parity word with one-density $\beta$ have height about $2^{\kappa P}$, with $\kappa=\max(1,\beta\log_2d)$.
- So single-repetition (Liouville/Ridout/Subspace) arguments exclude $v$ only if its Diophantine exponent exceeds $\kappa$ (session 1, H1/H4).
- For Thue–Morse and $d=11$: $\mathrm{dio}(\mathrm{TM})=5/3$ and $\kappa_{11}=\tfrac12\log_211\approx1.7297$, so these methods cannot work.
  - The lower bound $5/3$ comes from Adamczewski–Cassaigne, *Compositio* 142 (2006), proof of Thm 6.1.
  - The upper bound is **checked**, not proven, on the first $2^{17}$ letters.
- Exact self-similarity moves the height loss from the exponent into a constant, and that is why Theorem M0 still applies.
- **Scope.** Theorem M0 concerns a countable family of words, and it says nothing about generic words.

## 4. Relation to the literature (search of 2026-12-10)

- **Sturmian words.** Transcendence of $\Phi_3$ on Sturmian words is due to Allikvere (Zenodo 10.5281/zenodo.21543841, 2026) and, independently, to De Jesús (Zenodo 10.5281/zenodo.23210794; Hexagon 2611.00108). Both use Ridout and Schlickewei-type Diophantine approximation. Neither uses Mahler's method or treats morphic or automatic words. Sturmian fixed points are not uniform, so the families are disjoint.
- **One instance of the irrationality half.** The Lean repository msharpe248/collatz (2026; README read, paper `rung1.pdf` not read) contains this, by the same route:
  - it proves that no natural number's $3x+1$ itinerary is the fixed point of $1\mapsto110,\ 0\mapsto011$ (or any shift of it);
  - it does so by showing that the 2-adic Mahler value $F_2(8/9)$ is irrational, using $F(z)=(z+z^2)/(1-z^3)+(1-z^2)F(z^3)$ and "Mahler's method in degree one";
  - this is Theorem M0's case $d=3$, $k=3$, $m=2$, $z=8/9$, with irrationality instead of transcendence;
  - it names the "automatic rung" as a future target.
- **What appears to be new here** (as far as the search went):
  - transcendence;
  - all constant-weight uniform morphisms;
  - all odd $d$;
  - in particular, the regime where Diophantine-approximation methods provably fail.
- **Other related work.** Bernstein–Lagarias (*Canad. J. Math.* 48 (1996)), Monks–Yazinski (*Discrete Math.* 275 (2004)), Yazinski (arXiv:1102.5547), and López–Stoll (*INTEGERS* 9 (2009) A13; arXiv:2101.12747). We found no treatment of morphic parity words, or of transcendence by Mahler's method, in any of them.
  - López–Stoll state that $\Phi$ maps aperiodic to aperiodic when $\liminf h/\ell>\ln2/\ln3$. We could not read the proof or settle whether $h$ counts parity ones or 2-adic digits. Only the parity reading would bear on irrationality in Theorem M0, and only for $d=3$.
- **Open before submission.**
  - Pin the date of msharpe248's rung one.
  - Check whether Wang/Wang–Xu literally contain Lemma 2 at rational $\alpha$ with $|\alpha|_p<1$. If they do, cite them and shorten §2.
  - Resolve the López–Stoll reading.
  - Prove $\mathrm{dio}(\mathrm{TM})\le5/3$, or cite a proof.

## References

- F. Carlson, Über Potenzreihen mit ganzzahligen Koeffizienten, *Math. Z.* 9 (1921) 1–13 (Pólya–Carlson) [recalled, unverified].
- B. Adamczewski, J. Cassaigne, Diophantine properties of real numbers generated by finite automata, *Compositio Math.* 142 (2006).
- D. J. Bernstein, J. C. Lagarias, The 3x+1 conjugacy map, *Canad. J. Math.* 48 (1996) [pages recalled, unverified: 1154–1169].
- J. Allikvere, Periodic shadows, drift pressure, and transcendence of the 3x+1 conjugacy map, Zenodo 10.5281/zenodo.21543841 (2026) [unrefereed].
- E. De Jesús, Transcendence of the 3x+1 conjugacy map on Sturmian words, Zenodo 10.5281/zenodo.23210794 (2026); Hexagon 2611.00108 [unrefereed].
- J. C. Lagarias, The 3x+1 problem and its generalizations, *Amer. Math. Monthly* 92 (1985) 3–23.
- J. López, P. Stoll, The 3x+1 conjugacy map over a Sturmian word, *INTEGERS* 9 (2009) A13; arXiv:2101.12747.
- K. Mahler, Arithmetische Eigenschaften der Lösungen einer Klasse von Funktionalgleichungen, *Math. Ann.* 101 (1929) 342–366.
- msharpe248, *collatz* (Lean 4 repository, 2026), `Rung1.lean`, `paper/rung1.pdf` [README only].
- K. Monks, J. Yazinski, The autoconjugacy of the 3x+1 function, *Discrete Math.* 275 (2004) [pages unverified].
- T.-Q. Wang, *Acta Math. Sinica (Engl. Ser.)* 22 (2006) 187–194; T.-Q. Wang, G. Xu, *Adv. Math. (China)* 35 (2006) 463–475 [titles only verified].
