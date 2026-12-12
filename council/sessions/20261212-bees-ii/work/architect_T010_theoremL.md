# Theorem L: a finite-$N$ lower bound for $T_{\rm MRCA}$ in the haplodiploid pedigree, with explicit constants

*ARCHITECT, session `20261212-bees-ii`, T010 (breakout B1). Self-contained. Labels: **proved** (full proof below), **checked** (computation, with path), **sketch** (structure complete, details routine but not written), **believed**. Lean statements: `work/lean_signatures.md`, `work/architect_T010_signatures.lean`.*

---

## 0. Statement

**Model.** $N\ge1$ females and $M\ge1$ males in every generation; $r=M/N$. Between two consecutive generations a *layer* $\omega$ consists of independent uniform choices: each young female $i$ chooses a mother in $[N]$ and a father in $[M]$; each young male $j$ chooses a mother in $[N]$ only (haplodiploidy). A pedigree of depth $t$ is a sequence of $t$ independent uniform layers $\omega=(\omega_0,\dots,\omega_{t-1})$, $\omega_0$ the oldest. $D_t(\omega,S)$ is the set of present individuals descending from $S\subseteq$ oldest generation (a set of females and a set of males). $\mathrm{CA}_t$ is the event that some single individual $a$ of the oldest generation has $D_t(\omega,\{a\})$ = the whole present generation. Because every individual has a mother, the mother of a common ancestor is a common ancestor one generation further back, so $\{T_{\rm MRCA}\le t\}=\mathrm{CA}_t$ for the (infinitely deep) pedigree.

Let $\varphi=(1+\sqrt5)/2$, $c_0:=1-\varphi/2=0.19098\ldots$, and
$$ m:=\min(N,\varphi M),\qquad X_{\rm full}:=\varphi\,m. $$

> **Theorem L (proved).** For all integers $N,M\ge1$ and all $t\ge0$,
> $$ \mathbb P(T_{\rm MRCA}\le t)\;=\;\mathbb P(\mathrm{CA}_t)\;\le\;(N+M)\,\exp\!\Big(1-c_0\,\varphi^{1-t}\,\min(N,\varphi M)\Big). $$
> More generally, for every set $S$ of oldest individuals, $\mathbb P(D_t(S)=\text{everyone})\le\exp\big(X(S)-c_0\varphi^{1-t}m\big)$ with $X(S)=w_F|S_F|+w_M|S_M|$ (§1), $X(\{a\})\le1$.

> **Corollary 1 (explicit window, proved).** If $\;t\le\log_\varphi m-\log_\varphi\ln(N+M)-3.881\;$ (the constant is $-\log_\varphi(c_0\varphi/2)=3.8808\ldots$), then $\mathbb P(T_{\rm MRCA}\le t)\le e/(N+M)$.

> **Corollary 2 (the constant, proved).** For $r=M/N$ fixed, $\;T_{\rm MRCA}\ge(1-o(1))\,\ln N/\ln\varphi$ with probability $1-O(1/N)$. So $c_1\ge1/\ln\varphi$ for every $r$ (and for the X-chromosome genealogy, $r=1$).

Everything below proves these three statements; §6 gives numbers, §7 the improvement that removes $\log_\varphi\ln N$ (a sketch), §8 what is *not* claimed.

---

## 1. Perron weights

Let $w_F:=\min(1,r\varphi)$, $w_M:=w_F/(r\varphi)$. Then $0<w_F,w_M\le1$ and
$$ w_F+r\,w_M=\varphi\,w_F,\qquad w_F/r=\varphi\,w_M. \tag{1.1}$$
*Proof.* $w_M=\min(1/(r\varphi),1)\le1$. First: $w_F(1+1/\varphi)=\varphi w_F$ since $1+1/\varphi=\varphi$. Second: $w_F/r=\varphi w_M$ is the definition of $w_M$. $\square$

($(w_F,w_M)$ is a multiple of the right Perron eigenvector $(1,1/(r\varphi))$ of the mean matrix $A=\begin{pmatrix}1&r\\1/r&0\end{pmatrix}$, $A^2=A+I$; $r$ only rescales the second coordinate. The scaling by $\min(1,r\varphi)$ makes both weights $\le1$, which is what convexity needs.)

For a set $S=(S_F,S_M)$ put $s_F=|S_F|$, $s_M=|S_M|$ and
$$X(S):=w_Fs_F+w_Ms_M,\qquad X(\text{everyone})=w_FN+w_MM=\varphi\min(N,\varphi M)=X_{\rm full}.$$
(Check: if $r\varphi\ge1$, $w_F=1$, $w_M=1/(r\varphi)$, $X_{\rm full}=N+N/\varphi=\varphi N$; if $r\varphi<1$, $w_F=r\varphi$, $w_M=1$, $X_{\rm full}=r\varphi N+rN=r\varphi^2N=\varphi^2M$.) Also $X(\{a\})\le1$ for a single individual.

## 2. One-step domination (E2)

Let $g(x):=\varphi(e^x-1)$.

**Lemma 2 (proved).** Let $S$ be any set of individuals of one generation and $S'$ the set of its children (a young female is a child of $S$ iff her mother is in $S_F$ or her father is in $S_M$; a young male iff his mother is in $S_F$). Then for every $\theta\ge0$,
$$\mathbb E\,e^{\theta X(S')}\;\le\;\exp\big(g(\theta)\,X(S)\big).$$
In counting form: $\sum_{\omega\in{\rm Layer}}e^{\theta X(\mathrm{step}\,\omega\,S)}\le|{\rm Layer}|\,e^{g(\theta)X(S)}$.

*Proof.* Under the uniform layer all $N+M$ children choose their parents independently. A young female is a child with probability $p=1-(1-s_F/N)(1-s_M/M)\le s_F/N+s_M/M$; a young male with probability $q=s_F/N$. Hence, with $\xi_i,\eta_j$ the child indicators,
$$\mathbb E\,e^{\theta X(S')}=\big(1+p(e^{\theta w_F}-1)\big)^N\big(1+q(e^{\theta w_M}-1)\big)^M .$$
(This is the exact MGF; it is `Layer.sum_exp_step` in the Lean file.) Use $1+y\le e^y$, and convexity of $\exp$: for $w\in[0,1]$, $\theta\ge0$, $e^{\theta w}-1\le w(e^\theta-1)$. Then
$$\ln\mathbb E\,e^{\theta X(S')}\le(e^\theta-1)\big[N p\,w_F+Mq\,w_M\big]\le(e^\theta-1)\Big[\big(s_F+\tfrac{N}{M}s_M\big)w_F+\tfrac MN s_Fw_M\Big]
=(e^\theta-1)\big[s_F(w_F+rw_M)+s_M\,w_F/r\big].$$
By (1.1) the bracket equals $\varphi(w_Fs_F+w_Ms_M)=\varphi X(S)$. $\square$

*Remark.* This is the Poisson domination of a binomial MGF; $g$ is $\varphi$ times the log-pgf increment of a Poisson($\cdot$) offspring law, but here the inequality holds **for the true finite pedigree**, at every $N,M$, with no coupling and no limit. The only loss is $1-(1-a)(1-b)\le a+b$ and $1+y\le e^y$; both are harmless while the covered density is small and lossy near saturation, which is exactly where §7 improves.

## 3. Iteration

**Lemma 3 (proved).** For every $t\ge0$, every set $S$ of oldest individuals and every $\theta\ge0$,
$$\mathbb E\,e^{\theta X(D_t(S))}\;\le\;\exp\big(g^{\circ t}(\theta)\,X(S)\big),$$
where $g^{\circ t}$ is the $t$-fold iterate; counting form $\sum_{\omega\in{\rm Ped}_t}e^{\theta X(D_t(\omega,S))}\le|{\rm Ped}_t|\,e^{g^{\circ t}(\theta)X(S)}$.

*Proof.* Induction on $t$, **with $S$ quantified inside the induction hypothesis**. $t=0$ is an identity. For $t+1$, split $\omega=(\omega_0,\omega')$; then $D_{t+1}(\omega,S)=D_t(\omega',\mathrm{step}\,\omega_0\,S)$, and $\omega'$ is independent of $\omega_0$. Apply the hypothesis for $t$ at the set $S'=\mathrm{step}\,\omega_0S$ (any set is allowed), then Lemma 2 at $\theta'=g^{\circ t}(\theta)\ge0$:
$$\mathbb E\,e^{\theta X(D_{t+1}(S))}\le\mathbb E_{\omega_0}\exp\big(\theta'X(S')\big)\le\exp\big(g(\theta')X(S)\big),\quad g(\theta')=g^{\circ(t+1)}(\theta).\ \square$$
No conditional expectations are needed: this is why the statement is a finite sum over a product set (Lean: `Fin.consEquiv`/`Fin.cons`, `Finset.sum_product`, `Finset.mul_sum`).

## 4. The backward recursion $\tau_k$ and the constant $c_0$

Define $\tau_0=1$, $\tau_{k+1}=\ln(1+\tau_k/\varphi)$ (all $\tau_k>0$).

**Lemma 4 (proved; Lean: `Tilt.tau_pos`, `Tilt.tau_le`, `Tilt.tau_ge`).**
(a) $g(\tau_{k+1})=\tau_k$; hence $g^{\circ t}(\tau_t)=\tau_0=1$.
(b) $\tau_k\le\varphi^{-k}$.
(c) $\varphi^k\tau_k\ge\prod_{j=1}^k(1-\tfrac12\varphi^{-j})\ge1-\tfrac12\sum_{j\ge1}\varphi^{-j}=1-\tfrac\varphi2=c_0$.
(d) $\varphi^k\tau_k$ is non-increasing in $k$, so it converges to $c_\infty\in[c_0,1]$; numerically $c_\infty=0.564524155\ldots$ (**checked**, `work/architect_T010_constants.py`, 80 iterations, 30 digits).

*Proof.* (a) $e^{\tau_{k+1}}=1+\tau_k/\varphi$, so $\varphi(e^{\tau_{k+1}}-1)=\tau_k$. (b) $\ln(1+y)\le y$ gives $\tau_{k+1}\le\tau_k/\varphi$. (c) Put $y=\tau_{k-1}/\varphi\le\varphi^{-k}$ by (b). From $\ln(1+y)\ge y-y^2/2$ ($y\ge0$; derivative of the difference is $y^2/(1+y)\ge0$): $\tau_k\ge y(1-y/2)\ge\varphi^{-1}\tau_{k-1}(1-\varphi^{-k}/2)$. Multiply from $k=1$; the Weierstrass inequality $\prod(1-a_j)\ge1-\sum a_j$ ($a_j\in[0,1]$) and $\sum_{j\ge1}\varphi^{-j}=1/(\varphi-1)=\varphi$ finish. (d) $\varphi\tau_{k+1}=\varphi\ln(1+\tau_k/\varphi)\le\tau_k$. $\square$

*Remark (a curiosity, not a claim).* $c_\infty=0.564524\ldots$ is within $3\cdot10^{-5}$ of Session I's thin-lineage rate $\rho(1)=0.56454$ (recomputed: $0.564540\ldots$ from the extinction vector of the Poisson process at $r=1$) but not equal to it. $c_\infty=\Psi^{-1}(1)$ where $\Psi$ is the Poincaré function of $g$ at $0$, so it is a property of the scalar domination, not of the true process. I know no reason for the near-equality; treat it as a numerical coincidence until explained.

## 5. Proof of Theorem L and the corollaries

**Proof of Theorem L.** Fix $S$ and $t$. On the event $\{D_t(S)=\text{everyone}\}$ we have $e^{\theta X(D_t(S))}=e^{\theta X_{\rm full}}$, so by Markov's inequality and Lemma 3, for any $\theta\ge0$,
$$\mathbb P(D_t(S)=\text{everyone})\le e^{-\theta X_{\rm full}}\,\mathbb E\,e^{\theta X(D_t(S))}\le\exp\big(g^{\circ t}(\theta)X(S)-\theta X_{\rm full}\big).$$
Take $\theta=\tau_t$: by Lemma 4(a) $g^{\circ t}(\tau_t)=1$, and by Lemma 4(c) $\tau_t\ge c_0\varphi^{-t}$:
$$\mathbb P(D_t(S)=\text{everyone})\le\exp\big(X(S)-c_0\varphi^{-t}X_{\rm full}\big)=\exp\big(X(S)-c_0\varphi^{1-t}m\big).$$
For $S=\{a\}$, $X(S)\le1$; the union bound over the $N+M$ oldest individuals gives the theorem. $\square$

**Proof of Corollary 1.** The exponent is $\le1-2\ln(N+M)$ iff $c_0\varphi^{1-t}m\ge2\ln(N+M)$ iff $t\le\log_\varphi m+\log_\varphi(c_0\varphi/2)-\log_\varphi\ln(N+M)$, and $\log_\varphi(c_0\varphi/2)=-3.8808\ldots$ (**checked**, same script). $(N+M)e^{1-2\ln(N+M)}=e/(N+M)$. $\square$

**Proof of Corollary 2.** For fixed $r$, $m=\min(1,r\varphi)\,N$, so $\ln m=\ln N+O(1)$, and $\ln(N+M)=\ln N+O(1)$; Corollary 1 gives $t^*=\log_\varphi N-\log_\varphi\ln N-O(1)$, so $t^*/(\ln N/\ln\varphi)\to1$. $\square$ (Only $\ln M/\ln N\to1$ is used.)

## 6. Numbers (checked: `work/architect_T010_constants.py`; $r=1$, $M=N$)

Largest $t$ certified by Theorem L-type bounds: the table gives the first $t$ at which the bound $(N+M)\exp(\cdot)$ reaches $1/2$; for every smaller $t$, $\mathbb P(T_{\rm MRCA}\le t)<1/2$.

| $N$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ | $10^9$ | $10^{12}$ |
|---|---|---|---|---|---|---|---|
| **Theorem L, $c_0=0.191$ (Lean target)** | 4 | 8 | 12 | 17 | 21 | 35 | 48 |
| same with exact $\tau_t$ ($c_\infty\approx0.565$) | 6 | 10 | 14 | 19 | 23 | 37 | 51 |
| same, starting weight $\lambda$ optimised | 6 | 11 | 15 | 20 | 24 | 38 | 52 |
| vector $\theta$, no scalar weight (T002, `architect_T002_chernoff.py`) | 7 | 12 | 16 | 20 | 25 | | |
| simulated median $T_{\rm MRCA}$ (Session I) | 10.86 | 15.98 | 20.95 | 26.00 | 31.3 | | |
| $\log_\varphi N$ | 9.57 | 14.35 | 19.14 | 23.92 | 28.71 | 43.06 | 57.42 |

($r=0.25$ and $r=4$ give rows $2,6,10,15,19$ and $3,8,12,16,21$ for the $c_0$ version at $N=10^2..10^6$; same script.) So the Lean-target bound is 6 to 10 generations below the data at accessible sizes: 3 generations from $c_0\to c_\infty$ (the Lean constant is not sharp), 1 from scalar vs vector weight, the rest is the $\log_\varphi\ln N$ of §7. All are valid lower bounds; none is an estimate. Brute-force check of Lemma 2 and the statements at tiny sizes: `work/architect_T010_check.py`.

## 7. Removing $\log_\varphi\ln N$: the two-stage argument (**sketch**; paper details routine, not written, not in Lean, not checked numerically)

The loss in Theorem L is the union bound: $\mathbb P(a\ \text{covers})$ is only shown $\le e^{-c\,N\varphi^{-t}}$, and $N+M$ ancestors force $N\varphi^{-t}\gtrsim\ln N$. Saturation is the reason: full coverage forces the covered set at an *earlier* time to be much denser than its mean.

**Proposition 2 (sketch).** For every $\delta\in(0,1)$ there are $C_\delta$ and $N_0(\delta,r)$ such that for $N\ge N_0$, $\mathbb P(T_{\rm MRCA}\le\log_\varphi m-C_\delta)\le 3/(N+M)$; $C_\delta=\log_\varphi\!\big(2\varphi^2/(c_0\delta)\big)+o(1)$ (e.g. $\delta=\frac12$: $C\approx8.3$).

*Sketch.* Split the $t$ layers into the oldest $t-k$ (stage 1) and the youngest $k$ (stage 2), $k\approx\frac{1-\delta}{2}\log_\varphi N$. Let $S=D_{t-k}(a)$ and $\bar\sigma=\max(s_F/N,s_M/M)$; note $X(S)/X_{\rm full}\ge\bar\sigma/\varphi^2$.
(i) *Stage 2 forces density.* Fix $m'=(N+M)^\delta$ probe individuals $y_1,\dots,y_{m'}$ of the present generation. If $D_t(a)$ is everyone, each probe has an ancestor in $S$ at depth $k$. A probe has at most $n_k=F_{k+2}\le\varphi^{k+1}$ ancestor slots at depth $k$. Expose the ancestries of the probes one at a time; each slot is a fresh uniform draw unless it collides with the already exposed set (total size $\le m'F_{k+3}$), which has probability $\eta\le m'F_{k+2}F_{k+3}/\min(N,M)\le1$ by the choice of $k$. Hence conditionally $\mathbb P(\text{probe } i\text{ is not covered}\mid\text{past})\ge e^{-\Lambda}$, $\Lambda=(1+o(1))\bar\sigma n_k+2\eta$, and $\mathbb P(\text{all probes covered}\mid S)\le(1-e^{-\Lambda})^{m'}\le\exp(-m'e^{-\Lambda})\le(N+M)^{-2}$ unless $\bar\sigma n_k\ge(1-o(1))\big(\ln m'-\ln(2\ln(N+M))\big)$.
(ii) *Stage 1 pays for the density.* So up to an event of probability $(N+M)^{-2}$, $X(S)\ge x_*:=X_{\rm full}\,(\delta\ln(N+M)-\ln\ln(N+M)-O(1))/\varphi^{k+3}$. Theorem L's Chernoff step at depth $t-k$ gives $\mathbb P(X(D_{t-k}(a))\ge x_*)\le\exp(1-c_0\varphi^{-(t-k)}x_*)=\exp\big(1-c_0\varphi^{-t-3}X_{\rm full}(\delta\ln(N+M)-\dots)\big)$, which is $\le(N+M)^{-2}$ as soon as $\varphi^t\le c_0\delta\,m/(2\varphi^2)\,(1-o(1))$, i.e. $t\le\log_\varphi m-\log_\varphi(2\varphi^2/(c_0\delta))-o(1)$.
(iii) Union over $N+M$ ancestors: $(N+M)\cdot2(N+M)^{-2}$. $\square$

*Honest assessment.* The constant $C_\delta\approx8$ makes Proposition 2 *worse* than Theorem L for $N\lesssim10^{6}$ to $10^{7}$ (where $\log_\varphi\ln N\approx5.6$); it is an **asymptotic** improvement. The weak points to be checked if anyone writes it: the sequential-exposure bound (i) (the conditional lower bound $e^{-\Lambda}$ must hold uniformly given the exposed past, which it does because draws of unexposed individuals are independent and uniform), and the passage from $X(S)$ to $\bar\sigma$ (loses $\varphi^2$). The truth for $T_{\rm MRCA}$ is $\log_\varphi N+\text{offset}$ with offset $\ge0$ growing very slowly (see `architect_T010_offset.md`), so Proposition 2 is within the offset of optimal; Theorem L alone is within $\log_\varphi\ln N+O(1)$.

## 8. What is claimed, what is not

* **Proved (paper):** Lemmas 1–4, Theorem L, Corollaries 1 and 2: the lower half of Chang's theorem for this pedigree, exact at every finite $N,M$, **every** sex ratio, with $c_0=1-\varphi/2$.
* **Not claimed:** any upper bound on $T_{\rm MRCA}$ (Theorem U is a separate programme); the sharp offset; anything about $T_{\rm IAP}$ beyond the use below.
* **Use for IAP.** Theorem L is a statement about *every* oldest individual: with probability $\ge1-e/(N+M)$, no individual of depth $\le t^*=\log_\varphi m-\log_\varphi\ln(N+M)-3.9$ is a common ancestor. The lower half of the IAP law needs, in addition, the existence of a thin lineage of length $j$ ending at an individual of depth $s\le t^*$ (second moment, Lemma W); then $T_{\rm IAP}>j+s$.
* **Sharpness of the exponent.** The exponent $-c\,N\varphi^{-t}$ cannot be improved to a fixed multiple of $N\varphi^{-t}\ln N$ by this method alone (that is what §7's two stages do).
* **Lean status:** statements compile (`lean_signatures.md`); proofs pending: $\textsf{step\_mgf}$ (SKEPTIC's `sum_exp_step_le` with $\lambda=\varphi$ plus (1.1)), $\textsf{desc\_mgf}$ (§3), $\textsf{iterate\_g\_tau}$ (Lemma 4(a); `Tilt.tau_ge` already gives (c)), $\textsf{cover\_count\_le}$, $\textsf{theoremL}$. Everything is elementary finite sums plus `exp`, `log`; no measure theory.
