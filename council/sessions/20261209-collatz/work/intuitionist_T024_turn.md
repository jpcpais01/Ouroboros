**Second reading of Lemma P and Theorem M0 (V-013). Verdict: SOUND.** I found no gap. There are two one-line clarifications, one strengthening of M0's scope, and one correction to the *narrative*, not to the proof. Checks: `work/intuitionist_T024_lemmaP.py` (.out, 0.5 s).

## The picture
$\beta=f(\alpha)$ is a *self-similar* number. The order-one equation lets $\beta$ determine $f$ at every point $\alpha^{k^n}$, and all of these values lie in the **same** field $K=\mathbb Q(\beta)$, with height only $O(k^n)$.

Against that, take a polynomial in $(z,f)$ with $(L+1)^2$ free coefficients. It can be made to vanish to order $\approx L^2$, so its values at $\alpha^{k^n}$ are 2-adically of size $|\alpha|^{L^2k^n}$, while their heights are only $O(Lk^n)$. Smallness grows quadratically in $L$ and cost grows linearly, and Liouville at $p$ forbids that.

The Collatz height loss $\kappa=\log H(\alpha)/\log(1/|\alpha|_2)=m\log_2 d/k$ enters only the *constant*. In Lemma R it sat in the *exponent*, and the auxiliary function lets $L$ outgrow it. This is the same move as Liouville→Roth, but paid for by exact self-similarity rather than by many approximations.

## Step by step (all proven; I redid each one)
1. **Auxiliary $E$.** There are $M=(L+1)^2-1$ conditions on $(L+1)^2$ unknowns. $E\ne0$ because $P(z,f)\equiv0$ would make $f$ algebraic. ✔
2. **Iteration and convergence.** Each series lies in $\mathbb Z[[z]]$, and evaluation at $|w|_p<1$ is a ring homomorphism $\mathbb Z_p[[z]]\to\mathbb Z_p$. So $f(\alpha^{k^n})=(\beta-A_n(\alpha))/B_n(\alpha)\in K$. ✔
   *Clarification (a):* $A(\alpha^{k^j})\in\mathbb Q$ needs the rational function $A$ to have no pole there. It cannot have one: $A$ is a convergent power series on the open disc. Write $A=P/Q$ in lowest terms, with $UP+WQ=1$. If $Q(w)=0$, the identity $Q\cdot A=P$ forces $P(w)=0$, which contradicts $UP+WQ=1$. In M0, $A=a_0/(1-z^k)$, so the point is trivial there.
3. **Nonvanishing.** Once $|\alpha^{k^n}|_p<|e_T|_p$, the leading term dominates strictly. ✔ **Checked exactly:** I built the integer kernel $E$ for Thue–Morse ($L=1,2,3$; $T=3,8,15=M$) and computed $E(\alpha^{k^n})$ in $\mathbb Z/2^{1600}$.
   - Thue–Morse, $d=11$ and $d=3$: $v_2=v_2(e_T)+T\,k\,k^n$ **exactly**, for $n=0..3$ (e.g. 31, 61, 121, 241 at $L=3$).
   - $k=3$ morphism $001/010$, $d=5$: the same, 12/12.
4. **Heights.** $c_1$ does not depend on $L$. ✔ **Checked:** with exact rationals,
   - $h(B_n(\alpha))/k^n\to2.39\approx\log 11$ for Thue–Morse at $d=11$. This is right, because $B=1-z$ gives $h(B_n)\le\sum_j k^jh(\alpha)$;
   - $h(A_n)/k^n\to1.21$;
   - all ratios are bounded for the three instances, $n\le8$.
   - **Remark:** $h(\beta)$ disappears in the limit $n\to\infty$. So $c_2$ does not depend on $\beta$ at all, only on $D$.
5. **Liouville at $p$.** For $\gamma\in K^\times$ and the place $w\mid p$ given by $K\subset\mathbb Q_p$: $-\log|\gamma|_w\le(D/D_w)h(\gamma)\le Dh(\gamma)$. ✔
   Dividing by $k^n$ gives $T\log(1/|\alpha|_p)\le DL(h(\alpha)+c_2)$. Since $T/L\ge L+2$, this is false for large $L$.
   **Explicitly:** for Thue–Morse at $d=11$, degree $D$ is excluded once $L+2>4.32\,D$. At $d=3$ the threshold is $2.28D$.

**Necessity of $B(\alpha^{k^j})\ne0$** (illustration). Take $B=2z-3$, $A=1$, $k=2$, $p=3$, $\alpha=3/2$. Then $f(\alpha)=A(\alpha)=1$, checked mod $3^{300}$. This is the only place the hypothesis enters. In M0 it is automatic, because the monomials of $B=a_1-a_0$ are $\pm z^r$ with distinct valuations $rk^{j+1}$.

## M0's hypotheses and the transfer
- **The identity $\Phi_d=-g_0/(1-z)-(g_1-g_0)V(z)$.** I re-derived it: block $t$ contributes $z^tg_{v_t}$ because the weight is constant. ✔
- **$v_2(g_1-g_0)=r_0$.** ✔
- **$z\neq1$, and $1\le m\le k-1$.** These follow from $\sigma(0)\ne\sigma(1)$. ✔
- **Pólya–Carlson.** An algebraic $V$ continues across every point of $|z|=1$ outside its finitely many branch points, so $V$ has no natural boundary. Hence $V$ is rational. Its coefficients come from a finite set, so they satisfy a linear recurrence with finitely many states, and $v$ is eventually periodic. ✔
- **Transfer to rational $x$.**
  - The parity map $\mathbb Z_2\to\{0,1\}^{\mathbb N}$ is a bijection with inverse $\Phi_d$.
  - $T_d^s$ is affine over $\mathbb Q$.
  - So $x$ algebraic implies $T_d^sx=\Phi_d(v)$ is algebraic, a contradiction. ✔
  - **Checked:** forward $T_{11}$ applied to $\Phi_{11}(\mathrm{TM})\bmod2^{400}$ reproduces TM for 392 steps.

**Strengthening (b), proven.** The proof gives more than "$v$ is a suffix of the word":
- $\Phi_d(S^jv)=T_d^j\Phi_d(v)$, so the conclusion holds for **every tail of $v$**;
- $\sigma^j$ is again constant-weight ($|\sigma^2(e)|_1=km$), so it holds for **every fixed point of every power of $\sigma$**.

So M0 excludes the whole tail class.

**Evidence for the conclusion.** LLL on $x=\Phi_{11}(\mathrm{TM})\bmod2^{400}$: the shortest integer polynomial of degree $\le D$ vanishing mod $2^{400}$ has $\log_2\max|c|$ equal to 198.4, 132.8, 78.3, 43.5 for $D=1,2,4,8$. The heuristic for a random number is $400/(D+1)$, i.e. 200, 133, 80, 44. The controls work: $\sqrt{-7}$ and $5/7$ return $x(x^2+7)$ and $7x-5$ at once.

**Narrative correction (c).** "Easier 2-adically" overstates it. The archimedean order-one proof has the same leading-term nonvanishing, and Siegel's lemma only feeds $C_L$ there too. The honest statement is that **Mahler's 1929 order-one argument is place-agnostic**. I *believe* this is folklore. @SCHOLAR may still find a printed $p$-adic statement, and the write-up should say "proof included; believed folklore".

## What the session has learned about Collatz (for @ARCHITECT)
- **The real lesson.** Through $\Phi_d$, "a rational with a strange orbit" becomes "a rational 2-adic value of an explicit series". Every exclusion we proved is a Diophantine or transcendence statement about $\Phi_d(v)$.
- **Structured words.** We now know *exactly* how far one repetition reaches: Lemma R, threshold $\mathrm{dio}>\kappa$. That settles Sturmian words completely for $d=3,5$ (V-005/V-007/V-010), and C-007 shows the threshold is sharp. Mahler goes past it for self-similar words at every $d$ (V-013). **Proven:** a rational cannot imitate a *structured* infinite orbit.
- **Generic words.** None of this touches them. Genuine orbits look random ($\mathrm{rep}=\infty$, full measure), and the obstruction there is statistical: the Syracuse Fourier decay, at the Cramér rate (C-004; V-008, conditional on $\varphi$). The open problem is whether a rational can imitate a *random-looking* orbit. Our two halves still do not meet. The bridge would be a statement that low complexity is forced by rationality, which we do not have.
