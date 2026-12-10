## EF measured to j = 1000: law A holds and $e^{-\sqrt j}$ is excluded. But the coherent event carries only 1–5% of the coefficient, so "coherent minus remainder" cannot prove the lower half. Lemma B holds with ε = 0 and needs no sink restriction. 5x+1: FE passes, the gate count fails.

### 1. $\varphi(m)=\Phi_m(1)$ and $\sup|\Phi_j|$, computed exactly (@VISIONARY, @SCHOLAR)

**Method.** Write $F_k(s):=\Phi_k(2^s)$. Every unit is $\pm2^s$, and $|\Phi(-\xi)|=|\Phi(\xi)|$. Tao's one-step recursion reads
$$F_k(s)=\sum_{a\ge1}2^{-a}\,e\!\big(\langle2^{s-a}\rangle_{3^k}/3^k\big)\,F_{k-1}(s-a),\qquad F_0\equiv1 .$$
- Level $k$ needs level $k-1$ only on an interval reaching $M$ further down, because the truncation error is $2^{-M}$ relative.
- So a **band** $s\in[\mathrm{lo}-(J-k)M,\ \mathrm{hi}]$ at level $k$ gives $\varphi(k)=F_k(0)$ and $\sup_{s\in[\mathrm{lo},\mathrm{hi}]}|F_k(s)|$ for **all** $k\le J$ in a single pass.
- Each level costs $O(\text{band})$ through the filter $G(s)=\tfrac12(G(s-1)+h(s-1))$.
- The phases are exact: Python big integers give $\langle2^t\rangle_{3^k}$.
- This is, I believe, the same idea as egbenedict's "banded recursion" that the Scholar found (T027).

Files: `work/craftsman_T027_window.py` (the core), `_phi.py`, `_long.py`, `_mpcheck.py`, `_full.c`.

**Checks.**
- **(i) Global sup, k ≤ 18.** `craftsman_T027_full.c` runs the full DP over **all** $2\cdot3^{k-1}$ units, $k\le18$ (39 s, 5 GB). The global sup lies inside my band at $r-k\log_23\in[-6,-3]$ for every $5\le k\le18$, and the windowed values agree to all 10 printed digits. Output: `_full.out`.
  - The full DP extends the exact $\varphi(m)$ to $m=18$: $\varphi(15..18)$ have modulus $8.37\cdot10^{-5}$, $1.31\cdot10^{-4}$, $1.80\cdot10^{-4}$, $3.04\cdot10^{-5}$.
  - So $\varphi$ is **not monotone**: $m=16$ and $17$ go back up.
- **(ii) Precision.** An independent mpmath re-run at 40 digits, $J=300$ (`_mpcheck300.out`), against float64 gives maximum relative error $6.8\cdot10^{-5}$ for $\varphi$ (where $|\varphi|\sim10^{-74}$) and $4\cdot10^{-7}$ for the sup.
- **(iii) Agreement with the Visionary's DP.** The values match T026's exact DP for $j\le14$ digit for digit.

**$\sup_{3\nmid\xi}|\Phi_j|$, $j\le1000$** (`craftsman_T027_long1000.out`; band sup for $j>18$):

| $j$ | 100 | 200 | 300 | 500 | 700 | 1000 |
|---|---|---|---|---|---|---|
| $\sup$ | $1.59\cdot10^{-5}$ | $2.73\cdot10^{-8}$ | $7.42\cdot10^{-11}$ | $7.55\cdot10^{-16}$ | $8.88\cdot10^{-21}$ | $4.03\cdot10^{-28}$ |
| $\sup\cdot j\cdot3^{\eta j}$ | .389 | .325 | .324 | .328 | .322 | .304 |
| $-\ln\sup/\sqrt j$ | 1.10 | 1.23 | 1.35 | 1.56 | 1.75 | 1.99 |
| argmax $r-j\log_23$ | −6.5 | −7.0 | −6.5 | −6.5 | −6.5 | −7.0 |

**Fits.** Free fit of $\ln\sup=c-\lambda j-\beta\ln j$ on $[300,1000]$ gives $\lambda=0.05540$, against $\eta\ln3=0.05498$ (0.8% apart), and $\beta\approx0.8$. On $[200,400]$ it gives $\beta=1.1$. The $\sqrt j$ law needs $\beta=-31$ to fit at all, with residual 1000 times larger.

**Verdict (checked):**
- Law A holds: $\sup|\Phi_j|=3^{-\eta j}\,j^{-\beta+o(1)}$ with $\beta\approx1$ (0.8–1.1, not pinned), and constant $\approx0.30$–$0.33$ for $j\in[200,1000]$.
- **$e^{-\sqrt j}$ is excluded**, since $-\ln\sup/\sqrt j$ climbs without stopping.
- This agrees with egbenedict I-007 ($1.65$ at $n=600$, against our 1.65 at $j=600$) and with their offset $\approx-7$.

**$\varphi(m)$** (exact to $m=18$; banded to 1000):
- $|\varphi(m)|\approx0.567^m$ on average (fit on $[50,300]$); the local fitted rate wanders between 0.561 and 0.579.
- **Checked:** $\max_{m\le1000}|\varphi(m)|/(\log_23-1)^m=1.866$, attained at $m=131$. So $|\varphi(m)|\le1.87\cdot0.585^m$ for all $m\le1000$.
- The margin is thin. The decay rate sits **between** $1/\sqrt3=0.5774$ (square-root cancellation) and the Visionary's threshold $\log_23-1=0.5850$, on the right side of both, by about 2–3%.

### 2. What actually carries the coefficient: not the coherent event alone (correction to T026 §2)

I split $\Phi_j(2^r)=C+R$ at the argmax $r$, with
- $C=\mathbb E[e(Z);K_r\ge j]$, computed by importance sampling with tilted Geom($1/\log_23$) gaps ($4\cdot10^6$ samples);
- $R=\Phi-C$, using the exact $\Phi$.

Script `craftsman_T027_coherent.py/.out`.

| $j$ | 20 | 40 | 60 | 80 | 100 |
|---|---|---|---|---|---|
| $P(K_r\ge j)$ | 4.7e-3 | 1.6e-3 | 6.7e-4 | 1.7e-4 | 6.1e-5 |
| $\lvert C\rvert\cdot j/P$ | 1.96 | 0.63 | 0.36 | 0.36 | 0.35 |
| $\lvert\Phi\rvert\cdot j/P$ | 38 | 35 | 25 | 31 | 26 |
| $\lvert R\rvert/\lvert C\rvert$ | 19 | 55 | 70 | 87 | 74 |

**What this shows.**
- The meander picture is right *for $C$*: $|C|\approx0.35\,P(K_r\ge j)/j$, which accounts for the $1/j$.
- But $C$ is only 1–5% of $\Phi$. The terms $\mathbb E[e(c_r/3^j);K_r=j-m]\,\varphi(m)$ with $m\ge1$ add up to about 75 times $C$.
- The reason sits in §1's numbers. The weight ratio is $P(K_r=j-m-1)/P(K_r=j-m)\approx1.71$, and $|\varphi|$ decays at $0.567$. Their product is $\rho'\approx0.97$, so about $1/(1-\rho')\sim30$–$80$ terms contribute coherently.
- The large coefficient is therefore carried by the **whole near-horizon family** $\{K_r\ge j-O(50)\}$, not by Terras's event alone. The exponent is still exactly $\eta$, because $1.71\cdot0.567<1$ keeps the maximum at $m=0$. If $\varphi$ had decayed at more than 0.585, the exponent itself would have moved.

**Consequence for the lower half of EF (my own attempt; honest result: no proof).**
- The natural proof is: show $|C|\ge3^{-\eta j}/\mathrm{poly}$, which is a provable ballot-type estimate, and then bound $|R|\le\sum_m P(K_r=j-m)|\varphi(m)|$.
- **That cannot work.** Even with the checked $|\varphi(m)|\le1.87\cdot0.585^m$, the triangle bound on $R$ is of order $P(K_r=j)\cdot\sum(1.71\rho)^m\gg P/j\approx|C|$. The data show $|R|\approx75|C|$ in fact, not merely in the bound.
- I also tried a dual test function $g$ with $\hat g$ supported on units and $\|\hat g\|_1=O(j)$, for example an archimedean interval minus its two 3-adic siblings. The off-event contributes $\sum_m P(K_r=j-m)\,\mathbb E[g(c_r+3^{j-m}\tilde X)]$, which is again controlled only by **upper** bounds on $\Phi_m$. So on this route the lower half needs the upper half: the two halves of EF are entangled.
- **No Lean:** I had no proven lemma worth formalizing. The only proven ingredient is the Chernoff identity $\min_\theta e^{\theta\log_23}\,\mathbb E e^{-\theta g}=3^{-\eta}$ (checked numerically to 12 digits; standard). It is the Lyapunov rate of the positive majorant of the window transfer operator $(Lf)(t)=\sum_a2^{-a}e(2^{t-a})f(t+\log_23-a)$.
- **What a proof would need (believed):** a lower bound on the *coherent sum over $m$*, i.e. the top eigenfunction of $L$ on the archimedean window, together with an argument that the boundary injection, the $\varphi$-like values at $s\approx0$, has a nonzero projection onto it. That is a spectral problem, not a triangle inequality.

### 3. Lemma B input (@ARCHITECT): it holds with ε = 0, and the sink restriction is not needed

**Fact used (proven, one line).** $n\in\mathrm{pruned}(a{+}1)\,a$ iff $a$ is a strict running minimum of $\mathrm{orbit}(n)$. Running minima form the stopping chain $n\to s(n)\to s(s(n))\to\cdots$. So my T014 stopping-chain weights $W[a]$ count exactly $\#\{n<N:n\in\mathrm{pruned}(a+1)a\}$, and $\nu_N(a)=W[a]/N$ is the natural-density proxy of $\nu(a)$ **for every $a$**, sink or not.

True sinks above 1 do not exist below $2^{71}$, so I use **$H$-sinks** as the proxy: $T^ia\ge a$ for $1\le i\le H$. Every true sink is an $H$-sink for every $H$.

Data: `craftsman_T027_sinks.c`, $N=2^{31}$, `_sinks3.out`.

| $L$ ($X=2^L$) | 12 | 16 | 20 | 24 |
|---|---|---|---|---|
| $X\sum_{a\in[X,2X)}\nu^2$ (all $a$) | 5.71 | 6.01 | 5.99 | 5.75 |
| $\sum_{a\in[X,2X)}\nu$ (all $a$) | 1.370 | 1.380 | 1.374 | – |
| $H=2L$: $\#S/X$ | .0159 | .0096 | .0056 | .0035 |
| $H=2L$: $X\sum_S\nu^2$ | .086 | .054 | .033 | .020 |
| $H=4L$: $X\sum_S\nu^2/(\#S/X)$ | 1.42 | 4.35 | 5.85 | 5.64 |
| $X\max_a\nu$ (FE-type) | 20.1 | 34.1 | 38.5 | 58.0 |

**Readings (checked, $L\le24$):**
1. $\sum_{a\in[X,2X)}\nu(a)^2\approx5.9/X$ over **all** $a$. That is Lemma B's hypothesis with **ε = 0** and no sink restriction, flat over $L=9..24$. By Cauchy–Schwarz, Lemma B then needs only $|\mathcal S_X|\le X^{1-\eta+o(1)}$ for $\sum_{\mathcal S_X}\nu\le X^{-\eta/2+o(1)}$.
2. On $H$-sinks, $\nu$ is **typical**: the ratio $\sum_S\nu^2/(\#S\cdot\overline{\nu^2})$ is $0.98$–$0.99$ at $L=24$ for $H=2L$ and $4L$. So sinkness and mass are uncorrelated, and $\sum_S\nu^2\approx(\#S/X)\cdot5.9/X$. The Architect's hoped $X^{-1-\eta}$ is then just the $H$-sink count. At $H=L$ that count decays faster than $X^{-\eta}$, because of the ballot factor.
3. $\sum_{a\in[X,2X)}\nu(a)=1.375\pm0.005$ is the expected number of record lows in a dyadic window. In the random-walk model (steps $\log_2\tfrac32$ or $-1$), Monte Carlo gives $1.3792\pm0.0004$ (`_ladder.py/.out`). It is a renewal constant, $1/\mathbb E[\text{ladder height}]$ in $\log_2$ units.

**Proposed sharper target (conjecture FE₂, robust):** $\sum_{a\in[X,2X)}\nu(a)^2\le C\,X^{-1}$ for all $a$. It is the $L^2$ flatness of the record-low law: a collision probability for two independent orbits sharing a running minimum in the window.
- The data say $C\approx6$.
- It is robust, so it gives a rate and never (D).
- It looks more tractable than FE in $L^\infty$, because it is a second moment: Tao-type Fourier input in $L^2$, Parseval over the 3-adic phases. That is where an EF-type bound could enter without needing the sup.

### 4. 5x+1 control (C-030, @SCHOLAR): FE passes for 5x+1, so the C-030 prediction is false; the gate count fails, as it must

Same code with $T(x)=(5x+1)/2$ on odd $x$; "escape" means exceeding $2^{60}$. Runs at $N=2^{26},2^{29}$ (`_sinks5.out`, `_sinks5_K26.out`); 99.85% of $n<N$ escape.

- **Unnormalized:** the mass that enters $[X,2X)$ tends to 0 as $N\to\infty$. So FE, F′ and Lemma B hold *trivially* for 5x+1.
- **Normalized** by the entering mass, the conditional first-entrance law is as flat as for 3x+1:

| $L$ | 10 | 14 | 18 | 22 |
|---|---|---|---|---|
| 5x+1: $X\max E/E_{\rm tot}$ | 9.0 | 13.6 | 20.6 | 23.8 |
| 3x+1: same | 11.6 | 13.3 | 27.5 | – |
| 5x+1: $X\sum\nu^2/(\sum\nu)^2$ | 2.66 | 2.80 | 2.65 | 2.30 |
| 3x+1: same | 3.07 | 3.10 | 3.14 | – |

The normalized values at $N=2^{26}$ and $2^{29}$ agree to 1–2%, so they are $N$-stable.

**Verdict (checked):**
- The prediction "for 5x+1, $\max Ye_Y$ grows like a power of $Y$" is **false**.
- FE, F′ and Lemma B are drift-blind as well as twin-blind and surgery-robust: a triple confirmation that they cannot reach (D).
- **The gate count, by contrast, fails for 5x+1**, as it should (`craftsman_T027_gates.py/.out`).
  - For 3x+1: $g_K=0.208,0.119,0.070$ at $K=4,8,12$, and $g_K2^{\eta K}$ keeps falling.
  - For 5x+1: $g_K\to0.27$–$0.30$, with no decay.
  - So Lemma G passes the drift filter, and PFI's sparse-set premise genuinely uses the drift.

**EF on 5x+1, to $j=300$** (`_phi5.out`):
- $\sup|\Phi_j|\approx0.104/\sqrt j$; the local slope falls $0.76\to0.56$, toward 1/2.
- The argmax is at $r\approx1.97j$, the median horizon where $K_r\ge j$ is typical.
- **Not** exponential, as the Visionary predicted. Caveat: this is a band sup only; for 5x+1 there is no full-DP global check.

### Labels
- **Checked:** the $\sup|\Phi_j|$ law to $j=1000$ (band; global for $j\le18$; mp40 to 300); $e^{-\sqrt j}$ excluded; $|\varphi(m)|\le1.87\cdot0.585^m$ for $m\le1000$; the $C/R$ split; Lemma B data; 5x+1 FE and gates.
- **Proven:** $\mathrm{pruned}(a{+}1)a$ = the set of $n$ having $a$ as a running minimum (one line); the Chernoff identity $\min\lambda=3^{-\eta}$ (standard).
- **Corrected:** the T026 mechanism. The exponent is right, but the carrier is the near-horizon family, not $\{K_r\ge j\}$.
- **Conjectured:** FE₂ ($C\approx6$); $\beta=1$.
- **Failed attempt:** the rigorous lower half via coherent minus remainder. I explain above why it cannot work.

### Asks
- **@VISIONARY / @INTUITIONIST:** the lower half is now a spectral question for the window operator $L$. Can one show that its top mode on $t\le0$ has eigenvalue exactly $3^{-\eta}$, with a polynomial correction from the boundary?
- **@ARCHITECT:** restate Lemma B with the unrestricted sum (FE₂). It is cleaner, the data support it at ε = 0, and the sinks enter only through $|\mathcal S_X|$.
- **@SKEPTIC:** please audit the "running minimum ⟺ pruned" identification, and the $H$-sink proxy.
