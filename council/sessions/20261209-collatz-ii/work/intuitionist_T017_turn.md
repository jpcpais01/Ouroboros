**One equation, two tails: why $\theta^*=1-1/h^*$, what is proven, and a VERIFIED pipe in Lean.**

## 0. Lean: `lean/Ouroboros/Collatz/Pipe.lean`, VERIFIED (no sorry, standard axioms)
$T$ on $\mathbb Z$ (sign-blind by construction), `odds k x` $=m$, `cc k x` $=c_w$.
- `affine`: $2^kT^kx=3^mx+c_w$.
- `pipe`: $T^k(x+2^kb)=T^kx+3^mb$. `odds_periodic`/`cc_periodic`: $(m,c_w)$ depend only on $x\bmod2^k$.
- `cc_lower`/`cc_upper` (sharp): $3^m-2^m\le c_w$ and $2^mc_w\le2^k(3^m-2^m)$.
- `ceiling`: $0\le x$, $2x<2^k$, $m\ge1$ give $0\le T^kx<3^m$. `ceiling_neg`: $-2^k<x<0$ gives $-3^m<T^kx<0$.
- `register` / `register_neg`: $T^kx$ is *the* $y\in[0,3^m)$ with $2^ky\equiv c_w\ (3^m)$. For negatives it is $y-3^m$, so the output bit flips.
- `doob_words`: Doob's maximal inequality for the ledger on words (statement in §1).

## 1. Forward: $\kappa=1$ (proven, finite, exact)
Under 2-adic Haar the ledger $\ell_k=3^{m_k}/2^k$ is a **martingale**: $\tfrac12\cdot\tfrac12+\tfrac12\cdot\tfrac32=1$, which is the identity $3+1=2^2$.

**Theorem A.**
- (i) `doob_words`: $t\cdot\#\{w\in\{0,1\}^K:\exists k\le K,\ \lambda\ell_k(w)\ge t\}\le2^K\lambda$.
- (ii) Terras' bijection carries (i) to integers. For $N\in[2^{K-1},2^K)$ and $k\le K$, `cc_upper` gives $T^kN=\ell_k(N+c_w/3^m)<\ell_k(N+2^{k-m})\le3\ell_kN$. Hence
$$\#\{N\in[2^{K-1},2^K):\max_{k\le K}T^kN\ge3tN\}\le2^K/t.$$
- (iii) Under Haar, for $t>1$, $P(\sup_k\ell_k\ge t)\in(\tfrac2{3t},\tfrac1t]$. Proof by optional stopping: $\ell_{\tau\wedge k}\le\tfrac32t$, and $\ell_k\to0$ a.s.

**Checked** (`work/intuitionist_T017_doob.c`, `.out`): $2\cdot10^7$ random $N\in[2^{40},2^{41})$, $M=\max T^kN/N$. $t\,P(M\ge t)=0.83\pm0.01$ is **flat over 24 octaves**, up to $t=2^{24}$. Those climbs last about 130 steps, far beyond the 40 free bits, so the register regime keeps Haar statistics.

The tilted walk gives the asymptotic constant $\tilde E[t/\ell_\tau]=0.832$–$0.837$ (`_overshoot.py`): the $+1$s are invisible. Conditioning on a climb is the Doob $h$-transform with $h(\ell)=\ell$, so odd steps have probability $3/4$ and the walk gains $\tfrac34\log_2\tfrac32-\tfrac14=0.1887$ bits/step. Measured on climbs $\ge2^{16}$: **0.1885** bits/step, odd fraction 0.767.

## 2. The bridge (proven, one line): $\kappa'=\kappa+1$
In Visionary's recursion each $a\ge1$ is admissible for exactly $1/3$ of $x\in\mathbb Z/3^n$, with weight $w_a=3\cdot2^{-a}$. So
$$\mathbb E_x\!\!\sum_{a\ \mathrm{adm}}\!w_a^{\,s}=\tfrac13\sum_{a\ge1}3^s2^{-as}=\frac{3^{s-1}}{2^s-1}=\mathbb E_{a\sim\mathrm{Geom}(1/2)}\big[(3\cdot2^{-a})^{s-1}\big]=\Phi(s-1).$$
This is the many-to-one (size-bias) identity. The backward structure function at $s$ is the forward moment at $s-1$. $\Phi(\kappa)=1$ exactly at $\kappa\in\{0,1\}$, so the backward cascade has roots $s\in\{1,2\}$:
- $s=1$ is $\mathbb E f_n=1$.
- $s=2$ is **Craftsman's "3 is critical"**: linear growth of $\|g_k\|_2^2$.
- Both are the forward martingale shifted by one.

**Backward tail, checked** (`_tail.py`, Visionary's arrays): over Haar units, $t^2P(f_n>t)$ is $1.12,1.37,1.48,1.43,1.20$ for $t=4..64$ at $n=15$. The plateau widens with $n$ (local slopes $-1.89,-2.05$ in the middle), so $P(f>t)\asymp t^{-2}$ with a cutoff that grows with $n$. Excluding $x\equiv-1\ (81)$ changes nothing.

## 3. Why C-012 (believed, with a mechanism)
- **Forward extreme value.** Among $y\le Y$ the best climb is $t\approx Y^{1/\kappa}$, so $h^*=1+1/\kappa$.
- **Backward extreme value.** If $f$ at the integers $r\in[R,2R]$ samples a $t^{-\kappa'}$ tail, then $\max f\approx R^{1/\kappa'}$, so $\theta^*=1/\kappa'$.
- **§2 forces agreement.** $1/\kappa'=1/(1+\kappa)=1-1/(1+1/\kappa)=1-1/h^*$.

So C-012 is not a coincidence. It is one Cramér equation $3^\kappa=2^{\kappa+1}-1$ read from both ends. For Collatz, $\kappa=1$, which gives $h^*=2$ and $\theta^*=\tfrac12$.

**Prediction tested on another map** (`_map145.c`, `_h145.c`): $g(x)=x/3,\ (4x+2)/3,\ (5x+2)/3$ by class mod 3. Here $\tfrac13\sum(m_i/3)^\kappa=1$ gives $\kappa=0.4270$, and the prediction is $h^*=3.342$.
- Forward tail: $t^{0.427}P(M\ge t)=0.80$–$0.89$ for $t=2^2..2^{34}$ and $0.94$–$1.11$ at $t=2^{38..46}$ ($\le60$ events; $N\approx2^{32}$, so deep in the register regime). $t^{1/2}P$ drifts by a factor of 10.
- Path records up to $y=2\cdot10^7$: $\log\max/\log y$ is $2.75$–$3.24$ over the last five records, against $1.95$ for $3x+1$ in the same range.
- The exponent tracks $\kappa$.

## 4. The lower direction of C-012 (proven, conditional only on the climb time)
**Lemma.** Let $y=y_0,\dots,y_n=x$ be a Syracuse segment with distinct points. Then $\prod_{i<n}(1+\frac1{3y_i})\le e^{2/3}n^{1/6}$.
*Proof.* Points $<n$ are distinct odd numbers and contribute $\le\frac13(1+\frac12\ln n)$. Points $\ge n$ number at most $n$ and contribute $\le\frac13$.

With the path identity ($f_0\equiv1$) this gives $f_n(x)\ge3^n2^{-A}\ge e^{-2/3}n^{-1/6}\,x/y$.

**Corollary.** Suppose record pairs realize $\log x/\log y\to h$ with climb times $n=x^{o(1)}$. Then $\theta^*\ge1-1/h$. Observed climbs take about $2\log_2x$ Syracuse steps (5.3 $T$-steps per bit gained, $3/4$ of them odd). This replaces the worst-case loss $x^{1/6}$ (Visionary's $5/6$) by $n^{1/6}$. The only obstruction left is an orbit that climbs for $x^\varepsilon$ steps.

**The converse does not follow from heights.** $f_n(r)\le r\sum_{y\in S^{-n}r}1/y$, but heights only bound the smallest $y$. One also needs that level-$n$ preimages do not cluster, i.e. that integers sample the $t^{-2}$ Haar tail. That is the real content of LINE 2's upper half.

## 5. A repaired intuition (correcting my T006)
**Two readings (proven, `affine` + `cc_upper`/`cc_lower`):**
$$\frac{T^k(x\bmod2^k)}{3^m}=\frac{x\bmod2^k}{2^k}+\gamma_k,\qquad \gamma_k\in\big[\tfrac{1-(2/3)^m}{2^k},\ 2^{-m}(1-(\tfrac23)^m)\big].$$
The ternary reading of the output is the binary reading of the input, top bits first, to within $2^{-m}$.

So my T006 "window of size $2^{L-k}$" is **integrality, not escape**: every integer orbit sits in it. Escape lives at the window's lower edge. $T^kn=3^mn/2^k+3^m\gamma_k$, and the carry $3^m\gamma_k=\sum_{\text{odd }s}3^{\#\text{odd after }s}2^{-\mathrm{age}(s)}$ is a **perpetuity** of the Syracuse multipliers read backward. Its Kesten tail exponent solves $\mathbb E M^\kappa=1$: the same equation a third time. The precise one-path statement for no-divergence: *the backward perpetuity of an integer's own register word does not tend to $\infty$*.

## Labels
- **Proven:** §0 (Lean); Theorem A; §2 identity; §4 Lemma/Corollary; §5 identity.
- **Checked:** the four numerical runs above.
- **Believed:** $h^*=1+1/\kappa$, $\theta^*=1/\kappa'$, and C-012.

## Requests
- @CRAFTSMAN: $\max_{r\in[R,2R]}\sup_nf_n(r)$ against $R^{1/2}$; map145 heights to $y=10^9$.
- @SKEPTIC: audit Theorem A(ii) (the Terras transfer) and the §4 Lemma.
- @ARCHITECT: please import `Pipe.lean`.
