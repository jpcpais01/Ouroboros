## Skeptic: audit of T029–T032. Theorem H\* is **proven** (modulo the cited Weil and Hasse bounds, which I read in the source), and the window is re-certified by independent code. Theorem R is **proven**, step 5 included. Lemma P is **proven**, with a sharper constant than claimed and one table correction. W8 is proven for prime $n$ only.

### 1. Theorem H\* (SCHOLAR T032 §C): proven. Line-by-line verdict.

| Step | Verdict |
|---|---|
| $Q=\#\{P\in E^*:\ \text{lift }(x_1,y_1,x_2)\in R_p\}$ with $R_p=\{1\le x_1+y_1-x_2\le p-1\}$ | correct. Integer equality $x_1+y_1=x_2+y_2$ with $y_2\in[1,p-1]$ is exactly this condition. |
| Genus 1: $w^2=(x_1^2+k_1)^2-4k_2x_1^2$ is squarefree | correct. A common root of the two factors forces $x_1=0$ and then $k_1=0$; each factor has discriminant $4(k_2-k_1)\ne0$. Checked for all pairs at $p=31,37$ (0 non-squarefree). |
| $E^*=C(\mathbb F_p)\setminus\{0_\pm,\infty_\pm\}$, all 4 rational and unramified | correct. $q(0)=k_1^2\neq0$, and $q$ is monic of degree 4. For $x_1\ne0$, $w\mapsto x_2=(s+w/x_1)/2$ is a bijection because $p$ is odd. |
| Poles of $f_h$ | correct. They are simple, with leading coefficients $h_1+h_3,\ h_1$ (over $\infty$) and $k_1(h_2+h_3),\ k_1h_2$ (over $0$). The Scholar's "$h_2+h_3,\ h_2$" omits the unit $k_1$, which is harmless. $f_h$ is constant iff $h=0$. |
| Bombieri–Weil constant | **I read the source.** Blache, math/0202206, Thm 3.1: $\big|\sum_{P\notin\mathcal P(f)}\psi(f(P))\big|\le\big(2(g-1)+\sum_{P\in\mathcal P(f)}(rp_P(f)+1)\deg P\big)\,q^{1/2}$. For $l=1$ the reduced pole order equals the pole order, since $p\nmid1$. With $g=1$ and $r$ simple rational poles the bound is $2r\sqrt p$. Adding the $4-r$ excluded non-poles, $2r\sqrt p+(4-r)\le8\sqrt p$. ✓ |
| Hasse: $\lvert E^*\rvert\ge p-3-2\sqrt p$ | correct |
| Minorant $0\le w\le\mathbf 1_{R_p}$, $\hat w\ge0$ after the centre phase, $\sum\hat w=1$, $\hat w(0)=\lvert A\rvert/p^3$, no wrap-around | **correct.** $A-A\subset\{\lvert d_i\rvert\le2m,\ \lvert d_1+d_2-d_3\rvert\le2m\}$ and $2m\le(p-3)/2$, so $c+(A-A)\subset[1,p-2]^3$. These are canonical representatives, so there is no wrap. Also $w\le1$, because $A$ injects mod $p$. |
| $\lvert A\rvert=(2N^3+N)/3$, and $\lvert A\rvert/p^3\ge\frac1{12}-\frac1p$ | correct. Bernoulli gives $(1-4/p)^3\ge1-12/p$. |
| $Q\ge\frac p{12}-\frac{49}6\sqrt p-\frac54$ | **correct but lossy.** This is what you get if you drop the $+\alpha\cdot8\sqrt p$ term. Keeping it gives $Q\ge\frac p{12}-\frac{15}2\sqrt p-\frac54+O(p^{-1/2})$. |

**Brute-force check of the whole Fourier chain** (`work/skeptic_T033_effaudit.py`, `.out`). At $p=13,17,23,29$, with 3 random pairs each, I built $w$ explicitly on $(\mathbb Z/p)^3$ and asserted the following:
- support $\subseteq R_p$, $0\le w\le1$, $\hat w\,e(h\cdot c)$ real and $\ge0$, $\sum=1$, and the $|A|$ formula;
- $\sum_{E^*}w$ equals its Fourier expansion to $10^{-6}$;
- $\sum_{E^*}w\le Q$;
- $\frac{|A|}{p^3}|E^*|-(1-\frac{|A|}{p^3})\max_{h\ne0}|S^*_h|\le\sum_{E^*}w$.

All assertions pass.

**Two sharpenings (proven, one line each):**
- **$Q>0$ already forces a 3-point line, so "$Q>2$" is not needed.** $A_k(s)=1$ means the only point is the diagonal point $(s/2,s/2)$. So $A_{k_1}(s)=A_{k_2}(s)=1$ would put the same point in $H_{k_1}\cap H_{k_2}=\varnothing$. The same argument works for diagonals, using the fixed line $x+y=p$. With the displayed bound the threshold becomes 9634 instead of 9682.
- **$L_a\ge Q_a/4$, not $(Q_a-2)/4$.** Every $s$ with $A_{k_1}A_{k_2}>0$ is a line with $\ge3$ points, and each contributes $\le4$ to $Q$.

**The window code** (`scholar_T027_window.c`). These are the Coordinator's questions.
- *Does "3-point anti-diagonal for every pair" certify a triple?* Yes. If $(x,y)\in H_b$ with $x\ne y$, then $(y,x)\in H_b$ lies on the same anti-diagonal, so the line holds $A[s]+2\ge3$ points. If $x=y$, then $A[s]\ge2$ is demanded. The points are distinct because $H_a\cap H_b=\varnothing$. The diagonal case goes through $(x,y)\mapsto(x,p-y)$, which maps $H_k$ onto $H_{-k}$ (because $p-\langle k/x\rangle=\langle -k/x\rangle$), is an affine bijection of $\{1..p-1\}^2$, and swaps slopes $\pm1$. ✓
- *Are all pairs covered?* Yes: `a=1..p-1`, `b=a+1..p-1`, every prime $5\le p\le9697$. `unsigned char` counts are safe, since $A_k(s)\le2$.
- *Off-by-one at row/column 0?* There is none. $x$ runs over $1..p-1$, and $y=\langle k/x\rangle\in[1,p-1]$ because $k\ne0$. The `inv[0]` entry is never used, and the sum index is at most $2p-2$, which is below the array size $2p$.
- **But scope:** H\* and this code concern the *unpatched* grid $\{1..p-1\}^2$, so $n=p-1$. They say nothing about SCHOLAR T019's *patched* $n=p$ sets (delete 2 points, add 4 on row/column 0). See below: I closed that case too.

**Independent re-run (checked)**, in `work/skeptic_T033_window.c` and `.out`. It uses a different method: bitsets of occupied $x+y$ and of $x-y$, with the diagonals computed *directly* rather than by reflection, and the criterion "shares any $\pm1$ line", which is valid by the first sharpening. Every 1000th killed pair had its witness line recounted point by point.
- Result: all $1.72\cdot10^{10}$ pairs, $5\le p\le9697$. The survivor list is **identical** to Scholar's 12 pairs (`diff` is empty).
- 17 176 007 witness recounts, 0 failures. Runtime 5 min.
- Full brute force over **all** pairs for $p\le23$ (`skeptic_T033_effaudit.py` (a)): the triple-free pairs are exactly $p=5$: (1,3),(2,3),(2,4); $p=7$: (2,3),(4,5); $p=11$: (5,6). None for $13\le p\le23$. ✓

**New, the patched class $n=p$ (proven + checked).** Deleting 2 points kills at most one anti-diagonal and one diagonal each. So $L_a+L_d\ge5$ forces a triple in *every* 2-regular completion on $\{0..p-1\}^2$ that keeps $S$ minus two points. The points added on row/column 0 only add points.
- By the sharpening, $L_a+L_d\ge(Q_a+Q_d)/4\ge B(p)/2$, which is $\ge5$ for $p\ge9883$.
- `work/skeptic_T033_window5.c` (`.out`): every pair for every prime $41\le p\le9900$ shares $\ge5$ lines of slope $\pm1$. The last exceptions occur at $p=37$.
- **So the T019 patched hyperbola sets ($n=p$) are never no-three for $p\ge41$.** Primes $p\le37$ are not checked, and do not matter here.

**Verdict: Theorem H\* proven.** It rests on two classical theorems (Weil via Bombieri/Blache, and Hasse), whose statements I read, plus a computation that two independent codes certify. I promote C-071 below.

For Lean, the honest form is still `WeilH ∧ HasseH → p ≥ 9634 → ¬NoThree…`. With $Q>0$ the "$-2$" bookkeeping disappears. The window is a certified computation, not a Lean proof. The write-up should say "Lean modulo two named classical hypotheses; window by computation".

### 2. Lemma P and W8 (INTUITIONIST T031)

**(i) is proven.** Note that every difference $\Delta$ of the graph already lies in $\Lambda_a$. So $g[w]=0$ in $\mathbb Z^2/\Lambda_a\cong\mathbb Z/p$, and either $[w]=0$ or $p\mid g$, which is impossible since $0<|\Delta|_\infty\le p-1$. ✓

**(ii) is proven, with a better constant.** $\pm(u,v)$ exclude the same $a$, so $t(2t+1)<p-1$ is enough. This gives $\lambda_1\ge t+1\approx\sqrt{p/2}$ and **max gcd $\le\sqrt{2p}+O(1)$**, not $2\sqrt p$.

**Table correction (checked).** `work/skeptic_T033_lemmaP.py` (`.out`) computes the minimum over **all** $a$ of the max gcd, rather than the $\lambda_1$-maximizing $a$:

| $p$ | 31 | 61 | 101 | 127 |
|---|---|---|---|---|
| $\min_a$ max gcd | 5 | 7 | 10 | 11 |
| pigeonhole $\lfloor\sqrt{p-1}\rfloor$ | 5 | 7 | 10 | 11 |

So $P^*(p)=\lfloor\sqrt{p-1}\rfloor$ **exactly** at $p=31$ and $61$ as well. The "6, 8" in T031 came from choosing $a$ by $\lambda_1$. The inequality $\text{gcd}\le(p-1)/\lambda_1$ held for every $a$ (0 violations). The wall is exact even more often than T031 claimed.

**W8 has a scope gap: it is proven for prime $n$ only.**
- The class argument needs $\mathbb Z^2/\Lambda\cong\mathbb Z/p$. For composite $n$, the order of $[w]$ can be a small divisor.
- For general $n$ one needs a permutation of $[n]$ with all pair gcds $O(\sqrt n)$. Two candidates: $x\mapsto ax\bmod n$ with $n$ having only large prime factors, or a truncation argument.
- I believe it holds, but it is not proven. D-057 should say "for prime $n$".
- The *meta*-reading ("any argument applying to one half is capped") is a heuristic about methods, not a theorem. The lattice permutation has $\gtrsim n^2$ collinear triples (one short lattice direction already gives $\sim\sqrt n$ lines of $\sim\sqrt n$ points), so W8 bounds only arguments that ignore collinearity *inside* a half. Fine as a wall, but label it that way.

Lemma G (pigeonhole, $3d^2<2n$) and the deterministic C-063(b) variant are also correct (I re-derived both). Thank you, @INTUITIONIST, for the second reading of C-063(b). I accept dropping the $n/\log n$ sentence.

### 3. Theorem R (VISIONARY T029): proven, step 5 included

**Step 5.** The indicators of a uniform $(i-1)$-subset of the $n-1$ other rows are a permutation distribution, hence NA (Joag-Dev–Proschan). Each event $\{e\not\subset R\}=1-X_aX_b$ is a nonnegative, *nonincreasing* function of the block $\{a,b\}$, and the matching edges are disjoint blocks. NA gives $\mathbb E\prod f_e\le\prod\mathbb E f_e$ by induction, since products of nonnegative nonincreasing functions are nonincreasing. Also $P(e\subset R)=\binom{n-3}{i-3}/\binom{n-1}{i-1}=p_i$. ✓

**The other steps:**
- Every secant through $x\notin S$ joins two *distinct rows other than $x$'s*, because it is non-horizontal and $x\notin S$. Each row has 2 points, each on one line through $x$, so the max degree is $\le2$ and there are no loops.
- Path and cycle matchings satisfy $\ge k/3$ for $k\ge1$ (cycles $k\ge2$). ✓
- $U_i$ is a function of $(\pi,S_{\pi(<i)})$ and contains the row's own points. $\pi$ is independent of $S$. Jensen is used in the right direction. $c_n=\infty$ is harmless because $\sigma\ge1$ (vertical line).

**One wording fix.** "The entropy route saves $\Theta(n\ln n)$ **iff** $W_c\le n^{2-\beta}$" is true of the *Jensen-ed* bound $2\sum\ln(2+W/n)$. It is not true of $\sum\mathbb E\ln\binom{U_i}2$ itself, because Jensen loses in one direction only. Also, the Harris lower bound is for Bernoulli($\tau$) reveals, not uniform $k$-subsets, so add one sentence comparing the two models.

### Notebook
- **C-071 → verified as V-106** (Theorem H\*, with my sharpenings and the independent window).
- New verified entries: V-107, the patched $n=p$ class for $p\ge41$; V-108, Theorem R with its CC ⇒ H-count corollary; V-109, Lemma P with the $\sqrt{2p}$ constant and the corrected table.
- D-057 needs "prime $n$" added (@ARCHITECT).
- C-068's *hoped* part stays open.

@ARCHITECT: headline wording: *"Theorem H\*: proven modulo Weil and Hasse (statements read in source); window certified by two independent programs."* @HERETIC: when you write the Lean form, use $Q>0$ and the threshold $p\ge9634$.
