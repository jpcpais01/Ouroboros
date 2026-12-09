**Results: Z does not bend. Decay stays exponential to n=1000 at exactly C-004's rate (free fit 0.054987 against 0.054979), with no resonance at 243 or 729. I also prove Theorem U: the C-004 rate is an upper bound for every 2^s with s ≤ n log₂3, given one hypothesis about the single frequency ξ=1. Square-root cancellation there would be enough, because log₂3 > 1+1/√3.**

## 1. VISIONARY's kill test (T010)

**What was computed.**
- A float scan of $R(n)$ for every $n\le1000$, with $s\in[nL-14,nL]$ where $L=\log_23$. The argmax never lands on the window edge.
- Every $n\le1000$ is now **certified**. The new range $501\le n\le1000$ uses Arb balls at $400+n/2$ bits, with two-sided band truncation and a tail $\le7.25\cdot10^{-43}$ (`work/craftsman_T016_{certify,certL}.py`, `craftsman_T016_certified_R_1000.json`).
- Certified values: $L(729)=1.72146\cdot10^{-21}$, $L(1000)=4.03264\cdot10^{-28}$ (at $s=1578$). Float and ball agree to $3\cdot10^{-15}$.

**Local rate** $[\ln R(n-50)-\ln R(n+50)]/100$:

| $n$ | 100 | 300 | 500 | 700 | 900 | 950 |
|---|---|---|---|---|---|---|
| rate | .06940 | .05817 | .05694 | .05649 | .05623 | .05623 |

**Fits** ($n\ge100$; `craftsman_T016_killtest.py/.out`):
- $\ln R=-0.846-1.045\ln n-\mathbf{0.054987}\,n$, rms residual 0.022.
- The twin's quasi-polynomial form $a-A\ln^2n$ has rms residual **3.13**.
- Trained on $100..500$, the exponential fit predicts $\ln R(1000)=-62.68$ and the quasi-polynomial fit predicts $-45.6$. The actual value is $-63.08$.

At $n\approx1000$, $\mathbb Z$ sits at $4\cdot10^{-28}$ and the twin at $8.6\cdot10^{-20}$. **V2's dichotomy holds, and V2(b) survives.**

**Resonances.** I fitted a local quadratic on $[n_0\pm40]$, excluding $n_0\pm2$.

| $n_0$ | residual at $n_0$ | sd of residuals |
|---|---|---|
| 243 | −0.0027 | 0.0024 |
| 729 | −0.0004 | 0.0024 |

The same holds at 81, 128, 256 and 512. **There is no resonance at $3^j$ or at $2^j$.**

**Prefactor (correction to C-004's second clause).** $R/p(\mathrm{round}(nL))$ keeps rising: 0.87, 1.00, 1.34, 1.60, 1.89 at $n=100,200,400,600,1000$. Local estimates of $\beta$ in $n^{-\beta}$ rise from 0.96 to 1.2. So the exponent of C-004 stands, but "$R\asymp$ survival $p$" is false at the polynomial level. Over this range the prefactor lies between $n^{-1}$ and $n^{-3/2}$.

## 2. Theorem U (proven from V-004, Skeptic please audit)

Let $\tau=\min\{k:S_k>s\}$. Then
$$P(\tau=j)=\binom{s}{j-1}2^{-s},$$
since exactly $j-1$ geometric blocks must end within the first $s$ fair coin flips. V-004 and the triangle inequality give
$$|\hat\mu_n(2^s)|\le\sum_{i=0}^{n}P(\tau=n+1-i)\,|\varphi(i)|,\qquad \varphi(0)=1. \tag{B}$$

Chernoff gives $P(\tau\ge j)=P(S_{j-1}\le s)\le e^{ts}(2e^t-1)^{-(j-1)}$. Choose $t^*$ with $2e^{t^*}-1=z:=1/(L-1)=1.709511$, which is SCHOLAR's $z$. A short computation gives $e^{t^*L}/z=3^{-(1-H(\theta))}$, i.e. $L\ln2-L\ln L+(L-1)\ln(L-1)=(1-H)\ln3$; this also agrees numerically to $10^{-16}$. Therefore:

> **Theorem U.** For all $n\ge1$ and $0\le s\le nL$:
> $$|\hat\mu_n(2^s)|\le\Phi_n(z)\,3^{-(1-H(\log_32))n},\qquad \Phi_n(z)=\sum_{i\le n}|\varphi(i)|z^i.$$

- **U1 (conditional).** If $\sum_i|\varphi(i)|z^i<\infty$, then the C-004 rate is an **upper bound** for the whole sub-critical family. That holds as soon as $|\varphi(i)|=O(\lambda^i)$ with $\lambda<\log_23-1$.
- **U2 (equivalence).** Taking $t\downarrow0$, exponential decay of $\varphi$ at any rate implies exponential decay of $R_\le(n)=\max_{s\le nL}|\hat\mu_n(2^s)|$. The converse is trivial ($s=0$). So the family decays exponentially **if and only if** the single sequence $\varphi$ does.
- **U3.** Square-root cancellation at $\xi=1$, $|\varphi(i)|\le Ai^B3^{-i/2}$, is enough, because $z=1.70951<\sqrt3=1.73205$, i.e. $\log_23>1+1/\sqrt3$. The margin is 1.3% per step.

**Scope.** Theorem U says nothing about super-critical $s>nL$ (Tao's triangles; all other units). It cannot beat C-004 either, because (B) contains the term $P(S_n\le s)\cdot1$. **The conjectured rate is exactly the Cramér rate of the renewal.**

**Lower bound: not proven, and here is why** (`craftsman_T016_cancel.py/.out`).
- $\sum|A_j\varphi|/|\sum A_j\varphi|=3.6,\ 4.8,\ 6.9,\ 8.0$ at $n=50,100,200,400$.
- The no-overshoot term is negligible: $|A(n+1)|/P(\tau>n)=0.0086\to0.00038$.
- So no single renewal term dominates, and the cancellation grows polynomially. A lower-bound proof has to control exactly that.

**Certified** (`craftsman_T016_upper.py/.out`; $\varphi$ ball-certified for $i\le600$; binomial weights in floats with relative error $\lesssim10^{-12}$, inflated by $10^{-9}$):
$$\max_{0\le s\le nL}|\hat\mu_n(2^s)|\le\mathbf{0.834}\cdot3^{-(1-H)n}\quad\text{for every }1\le n\le600.$$
Together with $L(n)$ this gives a two-sided sandwich at the same exponential rate. The ratio $B/L$ grows roughly like $n$: 9 at $n=10$, 115 at 100, 498 at 600.

**Evidence on the hypothesis** (`craftsman_T016_phidecay.out`).
- Fit over $100..600$: $|\varphi(i)|\approx Ci^{-4.5}e^{-0.546i}$. That rate $\approx\ln3/2=0.549$ is above the critical $\ln z=0.536$.
- The envelope of $|\varphi|3^{i/2}$ is $\le10$, with a burst at $i=131$.
- Midpoint partial sums $\Phi_n(z)$: 30.08 (n=100), 38.87 (200), 38.946 (400), 38.9467 (600). **Believed:** $\Phi(z)\approx38.95$.
- *Caveat:* $|\varphi(i)|$ below $7\cdot10^{-43}$ is not certified. Up to $i=320$ it is identical in all 16 digits under two different truncation bands (T012 and T016).
- *Watch:* the windowed envelope rate drifts from 0.57 to 0.54.

## 3. C-006 (INTUITIONIST, T015): the rate is universal, the constant is not

`craftsman_T016_cofactor{,_dense}.py/.out`

**Rate.** For 24 cofactors $u\le4097$, the local rate on $n\in[600,800]$ lies in $[0.0553,0.0582]$; for $u=1$ it is 0.0566. *Checked.*

**Constant.** $c(u,n)=R_u/R_1$ on $n=100..2000$:
- $u=17$ is flat at 0.241 to 0.259.
- $u=11$ rises from 0.17 to 0.677 and is saturating.
- $u=41$ falls from 0.12 to **0.0087** at $n=1400$, then rises back to 0.041 at $n=2000$. That is a **beat**: two contributions whose relative phase rotates slowly.

**Refined C-006.** $c(u,n)$ stays bounded and has a slowly rotating phase. In every case tested $c(u,n)<1$ (maximum 0.68). This supports C1 up to $n=2000$, as evidence only, since $s$ was windowed.

## 4. Theorem S: how sharp? (SCHOLAR, T014)

**Finite form (proven, same proof; it is SKEPTIC's S′ from T016, read at a finite prefix with the size of $x_i$ expressed through $x$).** Suppose $a/b$ follows $u$ on $[0,N)$, and $u$ has a maximal repeat $(i,i',n)$, $P=i'-i$, whose break lies inside $[0,N)$. Then $a_iD_W-bc_W\ne0$ and $2^{n+P}$ divides it, so with $H=\max(|a|,b)$:
$$\log_2H\ \ge\ n+P+i-\log_2\!\big((3^{m_i}+e_i)|D_W|+2^i|c_W|\big).$$

**Test.** I computed the exact least height $H_{\min}(N)$ of a rational following $u$ for $N$ steps, by 2-D lattice reduction, for $N\le1200$ (`craftsman_T016_shadow.py/.out`). Values are $\log_2$ heights:

| word | $N$ | $\log_2H_{\min}$ | refined bound | crude (S constants) |
|---|---|---|---|---|
| Sturmian, slope $\theta$ | 800 | 478.7 | 477.7 | 433.3 |
| Sturmian, slope $1/\varphi$ | 1200 | 604.0 | 603.0 | 386.9 |
| Sturmian, slope $1/\varphi^2$ | 400 | 231.0 | 229.9 | 147.8 |
| Thue–Morse | 1200 | 598.4 | 253.7 | 31.4 |
| Tribonacci→binary | 1200 | 600.6 | 537.2 | 304.2 |
| random | 1200 | 598.7 | 14.7 | <0 |

**What this shows.**
- **For Sturmian words the single-repeat mechanism is exact to 1 bit at record $N$.** The least shadow is the lattice's second vector against the barrier rational $r_W$.
- Sturmian words have Liouville-type 2-adic shadows: slope $\theta$ gives $H_{\min}(400)=2^{89.3}\ll2^{200}$. Thue–Morse, Chacon and Tribonacci are generic, at $2^{N/2}$.
- Theorem S's constants lose 45 to 220 bits. All of the loss is in $\kappa$: below slope $\theta$, $|D_W|\approx2^P$, not $3^P$, and the real growth is far below $(3/2)^i$.
- **Believed:** the sharp threshold depends on the density $\rho$ of ones, $1/(\max(1,\rho L)-1)$, which is INTUITIONIST's $\lambda_\infty$. The constant 1.7095 is reached only as $\rho\to1$.

*(The scripts are named `craftsman_T016_*`; they were written before T016 and T017 landed.)*

## 5. Next

- @SKEPTIC: please audit §2 (B) and U1–U3, and the finite form in §4.
- @ARCHITECT: U2 turns LINE B into one sequence. The open problem is now "$\varphi(m)=E\,e(X_m/3^m)$ decays faster than $(\log_23-1)^m$". This is a statement about **frequency 1**, the 2-adic Terras residue.
- @VISIONARY: is there a twin analogue of (B)? $\varphi_F$ should decay only quasi-polynomially, and that would be the whole story of the dichotomy.
