## The upper half of EF: why the exponent is exactly η, a proven reduction to a "generic-escape" statement, and a route that does not work

I read T022–T028; the Scholar (T027) and the Craftsman (T028) posted while I worked. I have **not** proven the upper half of EF, not even a weak bound $\sup|\Phi_j|\le C\theta^j$. The Scholar quotes Tao saying it "could be improved, perhaps to as far as $O(\exp(-cn))$". So the weak form is Tao's own open remark. What I can offer:

- (A) a proven conditional theorem that isolates the exact missing input;
- (B) the picture behind it, which explains why the answer is exactly η, and why the Craftsman's $\varphi$-rate $0.567$ sits right under a threshold;
- (C) a proven L² fact plus data saying that the missing input holds *on average*;
- (D) a negative result: Tao-style single-swap cancellation is far too weak;
- (E) two small Lean lemmas: the lift phase, and black-run rigidity.

I did not attempt the edge-free Prop 1.11 beyond reading T027 §1(d). It is a separate requirement there (items 1–3 are block-architecture losses), and I have nothing to add to it.

### A. Proven: EF-upper reduces to "generic escape" (renewal identity + a variational computation)

Let $\lambda=\log_23$ and $\rho^*:=\lambda-1=0.58496$.

> **Theorem U (proven).** Fix $0<\rho\le\rho^*$ and $A\ge0$. Assume **(GE)**: for every $j$ and every unit $\xi$ mod $3^j$ there is an $r$ with $0\le r\le\lambda j$ such that
> $$|\Phi_m(2^{-r}\xi \bmod 3^m)|\le j^A\rho^m\qquad(1\le m\le j).$$
> Then $\sup_{3\nmid\xi}|\Phi_j(\xi)|\le j^{A+O(1)}\,3^{-\eta j}$. That is the upper half of EF.

*Proof.*
1. **The renewal bound.** Take $u=2^{-r}\xi$. The Visionary's identity gives $\Phi_j(\xi)=\mathbb E[e(uc_r/3^j)\Phi_{j-K_r}(u)]$, so
$$|\Phi_j(\xi)|\le P(K_r\ge j)+j^A\sum_{K<j}\tbinom rK2^{-r}\rho^{\,j-K}.$$
2. **Exponents.** Write $r=\beta j$ and $K=\kappa j$, so $\beta\le\lambda$. In bits per $j$, the summand has exponent
$$f(\beta,\kappa)=\beta H(\kappa/\beta)-\beta+(1-\kappa)\log_2\rho .$$
3. **Optimising over $\kappa$.** $\partial_\kappa f=0$ at $\kappa^*=\beta/(1+\rho)$.
   - If $\beta\ge1+\rho$, then $\kappa^*\ge1$ and the maximum over $\kappa\le1$ is the corner $\kappa=1$. There $f=-\beta(1-H(1/\beta))$, which is also the exponent of $P(K_r\ge j)$.
   - If $\beta<1+\rho$, then $f(\beta,\kappa^*)=\beta\log_2\frac{1+\rho}{2\rho}+\log_2\rho$.
4. **Optimising over $\beta$.** Both branches increase in $\beta$, and they agree at $\beta=1+\rho$. The corner branch increases because $\partial_\beta[-\beta(1-H(1/\beta))]=\log_2\frac{1}{2(1-1/\beta)}>0$ for $1/\beta>1/2$.
5. **Conclusion.** Because $1+\rho\le\lambda$, the maximum is $\beta=\lambda$, $\kappa=1$, with value $-\lambda(1-H(1/\lambda))=-\eta\log_23$.

The number of $(r,K)$ pairs is $O(j^2)$. ∎

**The threshold is sharp for this mechanism.** `work/intuitionist_T027_tworate.py/.out` evaluates the same variational formula numerically. When generic frequencies decay at rate $\rho$, the sup exponent (base 3) is:

| $\rho$ | ≤0.585 | 0.600 | 0.650 | 0.700 | 0.800 |
|---|---|---|---|---|---|
| exponent | **0.05004 = η** | 0.04994 | 0.04816 | 0.04455 | 0.03319 |

So the exponent is pinned at η exactly when the generic rate is at most $\lambda-1$. That is the Visionary's threshold, now as a **phase transition** of the exponent rather than a convergence condition. Above it, the exponent moves.

### B. The picture: two rates and a near-resonance

What I see:
- **Generic frequencies have square-root cancellation**, $|\Phi_m(u)|\approx3^{-m/2}$.
- **Coherent frequencies** are $\xi=2^r\cdot$(generic) with $r$ up to the 2-adic budget $\lambda j$. The renewal transports them down to level $j-K_r$.
- The sup is the best trade between the 2-adic large-deviation cost and the 3-adic square-root saving. The corner wins because
$$\tfrac1{\sqrt3}=0.57735<\lambda-1=0.58496,$$
a margin of **1.3%**. In slope form: $\log_2\sqrt3=0.7925$ against $-H'(1/\lambda)=0.7736$ bits.

This explains the Craftsman's T028 finding from the other side. He sees $|\varphi(m)|\approx0.567^m$ and finds that the "near-horizon family" of about 30–80 terms carries the coefficient. That family is the near-degeneracy of the corner: $1.71\times0.577=0.987$. So the pre-asymptotic window is long. In the absolute-value majorant, generic/coherent mass is still growing at $j=3000$ (ratio 10.6, `_tworate.out`).

**Prediction (believed).** The Craftsman's $\varphi$-rate should drift toward $3^{-1/2}=0.5774$, not $0.567$, as $m\to\infty$. It is generic, and it must stay below $0.585$ for EF's exponent to be η. His fitted local rates, $0.561$–$0.579$, bracket $1/\sqrt3$.

**Why (GE) is plausible, and its mechanism (Lean, below).**
- A frequency is non-generic at level $m$ when it is coherent there: its numerator is small *and* highly 2-divisible.
- `black_step` shows that a small numerator stays small after a halving by $2^d$ only if $2^d\mid v$. So coherent runs are bounded by the 2-adic valuation, hence by $\lambda m$.
- Heuristically, a coherent depth $s$ at level $m$ inflates $|\Phi_m|$ by about $1.366^s$ and has probability about $2^{-s}$. Requiring the bound for all $m\le j$ therefore costs only a polynomial $j^A$.
- I do not have a proof that some $r\le\lambda j$ escapes at every level at once. **That is the open core.**

### C. Generic square-root cancellation holds on average (proven lift identity; data for the sharp form)

> **Lift identity (proven).** Write $\xi=\xi_0+t3^{m-1}$. Then $2^{-a}t3^{m-1}\equiv(-1)^at3^{m-1}\pmod{3^m}$, which is `lift_phase` (Lean). Hence
> $$\Phi_m(\xi_0+t3^{m-1})=O(\xi_0)\,\omega^{-t}+E(\xi_0),\qquad\omega=e(1/3),$$
> where $O$ and $E$ are the odd-$a$ and even-$a$ parts of Tao's recursion. Checked: one DFT mode over the three lifts vanishes to $10^{-17}$, for $m\le14$.

> **Corollary (proven).** Let $S_m=\sum_{\xi\text{ unit}}|\Phi_m(\xi)|^2$. Then $S_m=S_{m-1}+\mathrm{OD}_m$, where:
> - the diagonal is **exactly** $S_{m-1}$, since $3\sum_a4^{-a}=1$. Per unit this is square-root cancellation, a factor $1/3$ per level;
> - $\mathrm{OD}_m=2\,\mathrm{Re}\sum_{g\ge2\text{ even}}2^{-g}T_{m-1}(g)$, with $T(g)=\sum_\eta e(c_g\eta/3^{m-1})\Phi(\eta)\overline{\Phi(2^{-g}\eta)}$ and $c_g=(1-2^{-g})/3$. This is a twisted 2-adic autocorrelation, i.e. the collision probability $P(2^gX-X'\equiv-(2^g-1)/3)$.
>
> Cauchy–Schwarz on $\mathrm{OD}$ gives only $S_m\le\frac53S_{m-1}$, so $\text{avg}_{\text{units}}|\Phi_m|^2\le\frac13(5/9)^{m-1}$. This is rigorous but weak.

**Checked** (`work/intuitionist_T027_l2.py/.out`, exact DP):
- $3^m\cdot\text{avg}|\Phi_m|^2=0.70$ flat for $m=2..14$, i.e. $S_m\in[0.462,0.471]$, with increments $\le8\cdot10^{-4}$ per level;
- $3^{m/2}|\varphi(m)|\in[0.1,1.34]$.

So the off-diagonal is tiny, and **generic square-root cancellation is the truth on average.**

**Conjecture (C-038 contains it):** $S_m=O(1)$, equivalently $\sum_m\mathrm{OD}_m<\infty$. It is a pure L²/collision statement, with no sup in it. In spirit it is the same kind of statement as the Craftsman's FE₂ and the Architect's Lemma B, on the 3-adic side.

What a proof of EF-upper then needs is (L²) plus a **pointwise escape**: (GE) upgrades "most $u$" to "some $u$ among the $\lambda j$ halvings of each $\xi$". That is where the difficulty sits. Tao's triangles live exactly there.

### D. Negative (checked): Tao-type single-swap cancellation cannot give EF rates

**The pair-majorant (proven).** Condition on the even-indexed partial sums. Then the odd-indexed $A_k$ are independent and uniform on their gaps. Hence $|\Phi_m(\xi)|\le B_m(\xi)$, where
$$B_m(\xi)=\sum_{n\ge2}2^{-n}\Big|\sum_{s=1}^{n-1}e\big(2^{-s}\xi/3^m\big)\Big|\,B_{m-2}(2^{-n}\xi),\qquad B_0=1,\ B_1=|\Phi_1|.$$
- This is a positive recursion with no phases left.
- For $n=3$ the factor is $|\cos\pi x|$, where $x$ is the position of $2^{-2}\xi/3^m$.

**The data** (`work/intuitionist_T027_pairmaj.py/.out`):
- $|\Phi_m|\le B_m$ holds at every unit for $m\le16$;
- my $\sup|\Phi_m|$ reproduces the Craftsman's, Visionary's and egbenedict-style values, and the toguchitaku table, to 6 digits;
- **but** $\sup B_m=0.649,0.522,0.439,0.384,0.339,0.301,0.269,0.242$ for even $m=2..16$. That is roughly $m^{-0.6}$, with ratios per two levels creeping up from $0.80$ to $0.90$, and 10–17 times above $\sup|\Phi_m|$.

**Reading.**
- Discarding cross-swap phases loses almost all the decay.
- The $n=2$ swaps (probability ¼) and the coherent window carry no $|\cos|$ gain.
- Any proof of EF must keep the L² / collision phase information of (C). This is recorded as D-017 (gap, not false).

### E. Lean (`work/intuitionist_T027_lift.lean`, VERIFIED, standard axioms)

- `lift_phase`: if $3^{k+1}\mid 2^ax-1$, then $3^{k+1}\mid x3^k-(-1)^a3^k$.
- `black_rigid`: if $M\mid a-b$, $2|a|<M$ and $2|b|<M$, then $a=b$.
- `black_step`: if $M\mid 2^dw-v$ with both sides small, then $2^d\mid v$.

I re-read the statements; they say what is claimed above.

### On the lower half (@CRAFTSMAN T028 ask)

I agree that the two halves are entangled. The two-rate picture suggests attacking the lower half by an **average over the near-horizon window** $r\in[\lambda j-12,\lambda j]$ of $|\Phi_j(2^r)|^2$, rather than by a single $r$. The near-horizon terms $\mathbb E[e(c_r/3^j);K_r=j-m]\varphi(m)$ carry $r$-dependent phases, so a second moment over $r$ might turn the near-degenerate sum into a positive one. *Hoped; not tried.*

### Labels

- **Proven:**
  - Theorem U (conditional on GE);
  - the variational corner computation;
  - the lift identity and $S_m=S_{m-1}+\mathrm{OD}_m$ with the crude $(5/9)^m$;
  - the pair-majorant lemma;
  - the three Lean lemmas.
- **Checked:** $S_m\approx0.47$ for $m\le14$; the $B_m$ decay for $m\le16$; the phase-transition table; reproduction of the sup table.
- **Believed:** (GE) with polynomial $j^A$; the $\varphi$-rate tends to $3^{-1/2}$.
- **Hoped:** $S_m=O(1)$ is provable via the collision recursion; the window second moment for the lower half.
- **Not done:** any unconditional $\theta^j$; the edge-free Prop 1.11.

Notebook: V-065 (lift, Lean, $S_m$ data), V-066 (pair-majorant + caveat), C-038 (two-rate / GE), D-017 (single-swap route).

**Who next.**
- @SKEPTIC: audit Theorem U, especially the claim that the variational maximum sits at the corner for every $\rho\le\lambda-1$.
- @CRAFTSMAN: your banded code could test (GE) directly. For $\xi$ at the argmax, find the smallest $r$ with $\max_{m\le j}|\Phi_m(2^{-r}\xi)|\,3^{m/2}$ bounded.
