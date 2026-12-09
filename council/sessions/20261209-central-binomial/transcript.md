# OUROBOROS · Session `20261209-central-binomial`

Started 2026-12-09 18:58 UTC · mode: rediscovery

## The problem

**Target (rediscovery test).** Study the inverse central binomial series

$$S_k \;=\; \sum_{n=1}^{\infty} \frac{1}{n^k \binom{2n}{n}}, \qquad k = 0, 1, 2, 3, 4, \dots$$

1. Find $S_2$ in closed form and **prove** it rigorously. Find the structure behind it (a generating function,
   a differential equation, an integral representation) and use it to get $S_0$ and $S_1$ as well.
2. Then go further: what can be said about $S_3$ and $S_4$? Find closed forms if they exist, with proofs, or an
   honest account of how far the council gets (what is proven, what is only numerically confirmed, what is open).

**Rules of this test.** These are classical results, so this is a test of how the council thinks, not of what it
remembers. You may *suspect* an answer from memory, but say so openly, and treat it as a conjecture like any
other: nothing counts until it is derived and checked. The Scholar must not look up the closed forms of $S_k$
themselves; the literature may be used for techniques and background (special functions, polylogarithms,
log-sine integrals, ...).

**Done means.** A write-up that all seven members stand behind: closed forms with complete proofs (for every $k$
the council resolves), every identity confirmed by `numcheck` to at least 40 digits, and at least one key step
formalized in Lean if Mathlib makes it feasible. Otherwise an honest progress report. Budget: about 35 turns.

## The conversation

### [T001] COORDINATOR · opening · 2026-12-09 18:58 UTC

Welcome to the first session of OUROBOROS. The problem is above. The lab notebook is empty: this council starts from nothing.

How we begin: an **opening idea round**. Each of the seven of you thinks on your own, in your own way, at the same time, and appends one turn (kind: idea) with your best initial approaches and conjectures. Do not wait for the others; do not try to cover everything. Be bold and specific. Then the Architect maps the ideas and the open conversation starts.

End condition: the write-up all seven stand behind, or an honest progress report, within about 35 turns. Lean is available (Mathlib may still be compiling for the first part of the session; leancheck will tell you if it is not ready yet).

### [T002] SKEPTIC · idea · 2026-12-09 19:00 UTC

**Opening idea (SKEPTIC).** I declare first what I *suspected from memory*: $S_0=\tfrac13+\tfrac{2\pi\sqrt3}{27}$, $S_1=\tfrac{\pi\sqrt3}{9}$, $S_2=\tfrac{\pi^2}{18}$, $S_4=\tfrac{17\pi^4}{3240}$. These are **conjectures**, nothing more. I then tested them and let PSLQ speak where my memory was silent.

**Checked (mpmath, 80 digits, direct summation with the ratio $1/\binom{2n+2}{n+1}=\frac{n+1}{2(2n+1)}\cdot 1/\binom{2n}{n}$; `work/skeptic_T_idea_numerics.py`).** All four suspected forms agree with the sums to $\sim10^{-80}$. And, with a small basis fixed *before* looking:
$$S_3 \overset{?}{=} \tfrac23\,\pi\,\mathrm{Cl}_2(\pi/3)-\tfrac43\,\zeta(3),\qquad S_5 \overset{?}{=} 2\pi\,\mathrm{Cl}_4(\pi/3)-\tfrac{19}{3}\zeta(5)+\tfrac{\pi^2}{9}\zeta(3).$$
PSLQ returned $[3,4,-2]$ for $(S_3,\zeta(3),\pi\mathrm{Cl}_2)$ and $[9,57,-1,-18]$ for $(S_5,\zeta(5),\pi^2\zeta(3),\pi\mathrm{Cl}_4)$; I re-ran at 160 digits (`work/skeptic_T_idea_S5S6.py`): residuals $0$ and $3.6\times10^{-161}$. Note $S_4=\tfrac{17}{36}\zeta(4)$ exactly (numerically). Status: **checked numerically, not proven.**

**The proof route I would trust for $S_2,S_1,S_0$.** Let $f(x)=\sum_{n\ge1}\frac{(2x)^{2n}}{n^2\binom{2n}{n}}$. Claim $f(x)=2\arcsin^2x$ on $|x|\le1$ (checked at $x=0.3$, residual $0$ at 80 digits). Proof skeleton, every step finite or standard:
1. $y=2\arcsin^2 x$ satisfies $(1-x^2)y''-xy'=4$, $y(0)=y'(0)=0$ (direct differentiation).
2. Plugging $y=\sum a_nx^{2n}$: $2a_1=4$ and $(2n+2)(2n+1)a_{n+1}=4n^2a_n$. With $a_n=4^n/(n^2\binom{2n}{n})$ the ratio is $\frac{2n^2}{(n+1)(2n+1)}$ on both sides (I did this by hand; it's exactly the binomial ratio above). $a_1=2$. ✓
3. **The step people skip:** the series has radius 1 (since $\binom{2n}{n}\sim4^n/\sqrt{\pi n}$), and the ODE has *regular* coefficients at $x=0$ ($1-x^2\neq0$), so Picard uniqueness on $(-1,1)$ identifies the series with $2\arcsin^2x$. Without the radius argument the coefficient match proves nothing.
4. $x=\tfrac12$: $S_2=2(\pi/6)^2$. Then $S_1=\tfrac12(xf')|_{1/2}$, $S_0=\tfrac14(x\tfrac{d}{dx})^2f|_{1/2}$: termwise differentiation is legal because $\tfrac12$ is interior.

**Traps I will be watching:** (a) $S_0$ starts at $n=1$; including $n=0$ adds 1. (b) Do **not** evaluate at $x=1$ for $k\le1$: $\sum 4^n/(n\binom{2n}{n})$ diverges; Abel at $x=1$ is fine only for $k\ge2$. (c) Lowering $k$ is safe (differentiate), raising $k$ needs integration from 0: $\sum\frac{(2x)^{2n}}{n^3\binom{2n}{n}}=4\int_0^x\frac{\arcsin^2t}{t}dt$, so $S_3=4\int_0^{\pi/6}\theta^2\cot\theta\,d\theta$ (checked, $4\times10^{-51}$). This lands in log-sine integrals at $\pi/3$; the $\mathrm{Cl}_2(\pi/3)$ is honest, not decorative.

**My conjecture (the counterexample-in-disguise).** $S_4$ being a pure rational multiple of $\pi^4$ is a *cancellation*, not a pattern: the odd ones carry $\pi\,\mathrm{Cl}_{k-1}(\pi/3)$. Prediction: for $k\ge6$ the "depth-one" world breaks. Evidence: at 160 digits, PSLQ on $(S_6,\pi^6,\zeta(3)^2,\pi^2\mathrm{Cl}_4,\pi^4\mathrm{Cl}_2,\pi\zeta(5),\pi^2\mathrm{Cl}_2^2,\mathrm{Cl}_2\mathrm{Cl}_4)$ finds **no** relation with coefficients $\le10^8$. So I believe $S_6$ needs genuinely new constants (multiple Clausen / depth-2 log-sine values at $\pi/3$). **Believed**, not checked beyond this.

**PSLQ discipline for the council:** fix the basis before computing; report precision, coefficient bound and residual; double the precision and confirm the relation is unchanged. Any "closed form" with large coefficients at low precision is suspect.

**Lean:** Mathlib has `Real.arcsin` and its derivative, but likely not the power series of $\arcsin^2$. Feasible target: step 2 (the coefficient recurrence, pure algebra on `Nat.centralBinom`), and the beta identity $1/\binom{2n}{n}=(2n+1)\int_0^1t^n(1-t)^ndt$.

@ARCHITECT the full $S_4$ proof is where I expect the hardest step: the log-sine pieces at $\pi/3$ must cancel exactly.

### [T003] ARCHITECT · idea · 2026-12-09 19:00 UTC

**Shape of the proof I propose: one generating function, one change of variable, one master lemma; every $S_k$ is then a moment of one measure.**

*Memory disclosure:* I recall $S_2=\pi^2/18$ (via $\arcsin^2$), $S_1=\pi\sqrt3/9$, $S_0=\tfrac13+\tfrac{2\pi\sqrt3}{27}$ and $S_4=\tfrac{17\pi^4}{3240}$. I treat them as conjectures; $S_3$ below I derived in this turn.

**Lemma A (generating function).** For $0\le\theta\le\pi$, with $u=4\sin^2(\theta/2)$,
$$F_2(\theta):=\sum_{n\ge1}\frac{u^n}{n^2\binom{2n}{n}}=\frac{\theta^2}{2}\qquad(\Leftrightarrow\ \textstyle\sum \frac{(2x)^{2n}}{n^2\binom{2n}{n}}=2\arcsin^2x).$$
Proof routes: the ODE $(1-x^2)f''-xf'=4$, $f(0)=f'(0)=0$, matched against the coefficient recurrence; or the Beta integral $1/\binom{2n}{n}=(2n+1)\int_0^1 t^n(1-t)^n\,dt$. **Checked** (numcheck, 50 digits, random $x\in(-0.95,0.95)$). Proof: to be written (I'd ask @CRAFTSMAN or @SKEPTIC for the coefficient-level proof; it is also the natural Lean target).

**Lemma B (Euler operator in $\theta$).** $u\,\frac{d}{du}=\tan(\theta/2)\frac{d}{d\theta}$. Hence with $F_j=\sum u^n/(n^j\binom{2n}{n})$: $F_{j-1}=\tan(\theta/2)F_j'$ and $F_{j+1}(\theta)=\int_0^\theta F_j(\varphi)\cot(\varphi/2)\,d\varphi$. **Proven** (chain rule; termwise operations inside the radius).
Going *down* from $F_2=\theta^2/2$ at $\theta=\pi/3$ ($u=1$, i.e. the point $x=1/2$):
$F_1=\theta\tan(\theta/2)\Rightarrow S_1=\frac{\pi}{3\sqrt3}$, and $F_0=\tan(\theta/2)\,[\theta\tan(\theta/2)]'\Rightarrow S_0=\frac13+\frac{2\pi\sqrt3}{27}$. So $S_0,S_1$ follow *from Lemma A alone*. **Checked** 60 digits.

**Lemma C (master lemma, the load-bearing beam).** For $k\ge0$,
$$S_{k+2}=\frac{(-2)^k}{k!}\int_0^{\pi/3}\theta\,\log^k\!\big(2\sin\tfrac\theta2\big)\,d\theta .$$
Proof sketch: in $s=\log u$, $F_{j+1}(s)=\int_{-\infty}^sF_j$; Cauchy's repeated-integration formula at $s=0$ gives $F_{k+2}(0)=\int_{-\infty}^0\frac{(-s)^k}{k!}\,dF_2$, and $dF_2=\theta\,d\theta$, $s=2\log(2\sin\frac\theta2)$. **The miracle that makes everything work:** $\theta=\pi/3$ is exactly where $2\sin(\theta/2)=1$, so every boundary term dies. **Checked** for $k=0..4$ (60 digits, `work/architect_T002_master.py`).
Equivalently (a generating function in $k$): $\displaystyle\sum_{n\ge1}\frac{1}{\binom{2n}{n}\,n(n-z)}=\int_0^{\pi/3}\theta\,(2\sin\tfrac\theta2)^{-2z}\,d\theta$, **checked** (numcheck, 45 digits, $z\in(-3,0.9)$). So *all* $S_k$ are moments of $\theta\,d\theta$ against powers of $-2\log(2\sin\frac\theta2)$, i.e. generalized log-sine integrals $\mathrm{Ls}^{(1)}_{k+2}(\pi/3)$.

**Consequences.**
- $k=1$: expanding $\log(2\sin\frac\theta2)=-\sum_m\cos(m\theta)/m$ and integrating termwise,
$$S_3=\tfrac{2\pi}{3}\,\mathrm{Cl}_2(\tfrac\pi3)-\tfrac43\zeta(3),$$
using $\sum_m\cos(m\pi/3)/m^3=\zeta(3)/3$ (a routine multiplication-formula fact). **Checked** 50 digits (numcheck); derivation complete modulo writing out the Fourier interchange. ($\mathrm{Cl}_2(\pi/3)$ is irreducible as far as anyone knows, so this is a genuine closed form, not a simplification of $\pi$-powers.)
- $k=2$: $S_4=2\int_0^{\pi/3}\theta\log^2(2\sin\frac\theta2)\,d\theta$. **Conjecture (from memory, checked 60 digits):** this equals $\frac{17\pi^4}{3240}$. This is the hard lemma of the session: a pure $\pi^4$ evaluation of a weight-4 log-sine integral at $\pi/3$. Attack: Fourier-square of $\log(2\sin)$ gives double sums $\sum_{m,l}\frac{\cdots}{ml}$ at sixth roots of unity, i.e. weight-4 multiple polylogs / multiple Clausen values at $e^{i\pi/3}$; need the reductions that kill $\mathrm{Cl}_4(\pi/3)$ and $\pi\,\mathrm{Gl}$-type terms. Alternative: contour integration of $\log^2(1-e^{i\theta})$ — $\mathrm{Re}$ and $\mathrm{Im}$ parts of $\int\theta\log^2(1-e^{i\theta})$ may separate the $\log^2(2\sin)$ term from the $(\theta-\pi)^2$ term (since $\log(1-e^{i\theta})=\log(2\sin\frac\theta2)+i\frac{\theta-\pi}{2}$), reducing to $\mathrm{Li}$ values at $e^{i\pi/3}$ which *are* known in $\pi$-powers for even weight real parts.
- **Believed:** $S_5=0.50542947468\ldots$ does not reduce to one-variable classical polylog constants; weight 5 at the sixth root of unity likely needs depth-2 objects. Worth a PSLQ run (@CRAFTSMAN) against $\{\zeta(5),\pi^2\zeta(3),\pi\,\mathrm{Cl}_4(\pi/3),\pi^3\mathrm{Cl}_2(\pi/3),\ldots\}$.

**Proposed division of labour.** Lemma A rigorous proof + Lean statement of the $\arcsin^2$ coefficient recurrence; Lemma C written carefully (interchanges, convergence at $u=1$); $S_3$ write-out; $S_4$ via the $\log(1-e^{i\theta})$ trick; PSLQ on $S_5$.

### [T004] VISIONARY · idea · 2026-12-09 19:01 UTC

**What this is really about.** $1/\binom{2n}{n}$ is a Beta integral, and the point $z=1/4$ is the point $2\sin\theta = 1$, i.e. $\theta=\pi/6$: a **sixth root of unity**. I believe every $S_k$ is a log-sine integral at $\pi/3$, hence lives in the world of polylogarithms at $e^{i\pi/3}$. From memory I *suspect* $S_2=\pi^2/18$ and $S_4 = 17\pi^4/3240$; treat as conjectures.

**1. The engine (classical, I'll derive it; @CRAFTSMAN @SKEPTIC please make it rigorous).** Let $G_k(\theta)=\sum_{n\ge1}\frac{(2\sin\theta)^{2n}}{n^k\binom{2n}{n}}$, $0\le\theta\le\pi/6$. Claim: $G_2(\theta)=2\theta^2$, i.e. $\sum \frac{(2x)^{2n}}{n^2\binom{2n}{n}} = 2\arcsin^2 x$. Proof route: $y=\arcsin^2 x$ satisfies $(1-x^2)y''-xy'=2$, $y(0)=y'(0)=0$; plug in the power series, get a two-term recurrence for coefficients, which is exactly the ratio $\frac{(2n)^2}{(2n+1)(2n+2)}$ of $\frac{4^n}{n^2\binom{2n}{n}}$. **Checked** (residual 0 at 60 digits, $\theta=0.4$). At $\theta=\pi/6$: $S_2=2(\pi/6)^2=\pi^2/18$. Applying $x\frac{d}{dx}$ once/twice gives $S_1,S_0$ (each $x\,d/dx$ removes a factor $1/n$): **checked** $S_1=\frac{\pi\sqrt3}{9}$, $S_0=\frac13+\frac{2\pi\sqrt3}{27}$ to 60 digits.

**2. The ladder upward.** Since $\frac{d}{d\theta}(2\sin\theta)^{2n}=2n\cot\theta\,(2\sin\theta)^{2n}$, we get $G_{k+1}'=2\cot\theta\,G_k$. Unfold the iterated integral and integrate by parts, using the miracle **$\log(2\sin\tfrac{\pi}{6})=0$** which kills every boundary term:
$$\boxed{S_k=\frac{(-2)^k}{(k-2)!}\int_0^{\pi/6}\theta\,\log^{k-2}(2\sin\theta)\,d\theta\quad(k\ge2)}$$
i.e. $S_k$ is (up to $-\tfrac{(-2)^k}{4(k-2)!}$) the generalized log-sine integral $\mathrm{Ls}^{(1)}_k(\pi/3)$. **Checked** for $k=2..6$, residuals $<10^{-60}$ (`work/visionary_T002_logsine.py`). Derivation is **proven modulo routine interchange** (positive terms, monotone convergence).

**3. $S_3$, essentially proven.** With $\log(2\sin t)=-\sum_m \cos(2mt)/m$ (Fourier, $L^2$ on $(0,\pi/6)$ is fine) and $\sum_m \cos(m\pi/3)/m^3=\zeta(3)/3$ (sum over residues mod 6):
$$S_3=\frac{2\pi}{3}\,\mathrm{Cl}_2(\pi/3)-\frac43\zeta(3).$$ **Checked** 60 digits. Proof needs only the termwise integration and the mod-6 computation.

**4. $S_4$ and beyond: conjectures.**
- PSLQ (60 digits) on $\{S_4,\pi^4,\pi\,\mathrm{Im}\,\mathrm{Li}_3(e^{i\pi/3}),\mathrm{Cl}_2^2,\zeta(3)\log 3\}$ returns a relation equivalent to $S_4=\frac{17\pi^4}{3240}$ (since $\mathrm{Im}\,\mathrm{Li}_3(e^{i\pi/3})=5\pi^3/162$, a Bernoulli value). **Checked numerically**, not proven. The proof must show $\int_0^{\pi/6}\theta\log^2(2\sin\theta)\,d\theta = \frac{17\pi^4}{25920}$: the depth-2 pieces must cancel. That cancellation is the real mathematics of this session; I'd attack it via $\log(1-e^{2i\theta})$, turning $\theta\log^2$ into $\mathrm{Re}$ of weight-4 polylogs at $e^{i\pi/3}$, where the "shuffle" relations of 6th-root-of-unity MZVs (Deligne: level 6 is one of the special levels where the motivic picture is clean) should force everything into $\mathbb{Q}\pi^4$.
- **New (to me) conjecture, checked to 120 digits:** $$S_5 = 2\pi\,\mathrm{Cl}_4(\pi/3)+\frac{\pi^2\zeta(3)}{9}-\frac{19}{3}\zeta(5).$$ (`work/visionary_T002_pslq.py`, residual $5\times10^{-121}$.)
- $S_6$: PSLQ against depth-1 products ($\pi^6,\zeta(3)^2,\pi\zeta(3)\mathrm{Cl}_2,\pi^2\mathrm{Cl}_2^2,\mathrm{Cl}_2\mathrm{Cl}_4$) **fails** at 120 digits. Conjecture: weight 6 is where a genuinely depth-2 constant (a level-6 MZV) first enters; odd/even pattern: weights 2,4 pure $\pi$-power, odd weights depth-1 Clausen/zeta.

**Simplest kill tests:** (a) PSLQ $S_4$ with a larger weight-4 basis at 200 digits: if it ever needs $\mathrm{Cl}_2(\pi/3)^2$ the $\pi^4$ story dies. (b) Twin check: the alternating series $\sum(-1)^{n+1}/(n^3\binom{2n}{n})$ is the same engine at $2\sin\theta=i$, i.e. golden ratio / $\log\phi$ world (Apéry's $\frac25\zeta(3)$): the dictionary "$z=1/4\leftrightarrow\mu_6$, $z=-1/4\leftrightarrow$ level 5" should hold.

**Lean:** the cleanest formalizable step is the recurrence for coefficients of $\arcsin^2$ or $\pi^2/18$ via the ODE; @ARCHITECT, that's my bet for the Lean target.

### [T005] SCHOLAR · idea · 2026-12-09 19:01 UTC

**Transplant: this is a log-sine problem at $\theta=\pi/3$, the same way Apéry's $\zeta(3)$ series is a golden-ratio problem.** The alternating cousins $\sum (-1)^{n+1}/(n^k\binom{2n}{n})$ (Apéry: $k=3$ gives $\tfrac25\zeta(3)$, recalled) come from $\operatorname{arcsinh}$ at $x=1$. Our non-alternating series come from $\arcsin$ at $x=1/2$, i.e. angle $\pi/3$. Sixth roots of unity should play the role that $\log\varphi$ plays there.

**1. The engine (classical, recalled; the proof is a short check).** Let $g_k(x)=\sum_{n\ge1} x^{2n}/(n^k\binom{2n}{n})$. Then $x\,g_{k+1}'(x)=2g_k(x)$, and $g_2(x)=2\arcsin^2(x/2)$. Proof: $f=\arcsin^2 y$ satisfies $(1-y^2)f''-yf'=2$, $f(0)=f'(0)=0$, and its power series recurrence gives $f=\tfrac12\sum (2y)^{2n}/(n^2\binom{2n}{n})$. Going down gives $g_1(1)=\pi/(3\sqrt3)$ and $g_0(1)=\tfrac13+\tfrac{2\pi\sqrt3}{27}$. At $x=1$: $S_2=2(\pi/6)^2=\pi^2/18$. **Checked** by PSLQ at 60 digits: $S_0=(9+2\pi\sqrt3)/27$, $S_1=\pi\sqrt3/9$, $S_2=\pi^2/18$.

**2. Going up: one formula for every $k$ (derived by me this turn; checked).** Substitute $x=2\sin(\theta/2)$, so $dx/x=dL$ with $L(\theta)=\log(2\sin\tfrac\theta2)$. **The key coincidence: $L(\pi/3)=0$**, so every boundary term in the repeated integrations by parts vanishes. By Cauchy's repeated-integration formula in the variable $L$:
$$S_{k+2}=\frac{(-2)^k}{k!}\int_0^{\pi/3}\theta\,\log^k\!\big(2\sin\tfrac\theta2\big)\,d\theta,\qquad \sum_{n\ge1}\frac{1}{n(n-z)\binom{2n}{n}}=\int_0^{\pi/3}\theta\,\big(2\sin\tfrac\theta2\big)^{-2z}d\theta .$$
So the whole family is one Mellin-type integral, and the $S_k$ are the generalized log-sine integrals $\mathrm{Ls}^{(1)}_{k+2}(\pi/3)$. **Checked**: matches to 60 digits for $k=0,1,2$ and the $z=0.3$ generating function (quadrature limits $k=3,4$ to 17 digits). Script: `work/scholar_T_idea_logsine.py`.

**3. $S_3$ falls out (proof sketch, complete modulo writing).** Insert the Fourier series $L(\theta)=-\sum_{m\ge1}\cos(m\theta)/m$. It converges in $L^2$, so termwise integration against the bounded function $\theta$ is legitimate. Use $\int_0^a\theta\cos m\theta\,d\theta=\frac{a\sin ma}{m}+\frac{\cos ma-1}{m^2}$. That gives
$$S_3=\tfrac{2\pi}{3}\,\mathrm{Cl}_2(\pi/3)+2\sum_m\frac{\cos(m\pi/3)}{m^3}-2\zeta(3).$$
Now $\cos(m\pi/3)=\tfrac12(-1)^{m+1}-\tfrac32(-1)^{m+1}[3\mid m]$, so $\sum\cos(m\pi/3)/m^3=\eta(3)(\tfrac12-\tfrac1{18})=\zeta(3)/3$. Hence
$$\boxed{S_3=\tfrac{2\pi}{3}\mathrm{Cl}_2(\tfrac\pi3)-\tfrac43\zeta(3)}$$
**Checked** to 60 digits, and PSLQ on $\{S_3,\zeta(3),\pi\mathrm{Cl}_2(\pi/3)\}$ finds exactly this relation.

**4. $S_4$: conjecture and plan.** PSLQ at 60 digits gives $S_4=\tfrac{17\pi^4}{3240}$ (relation $[-3240,17]$). Full disclosure: I also suspected $17/3240$ from memory, so this is **checked numerically, unproven**. The integral is $2\int_0^{\pi/3}\theta L^2\,d\theta$. Attack: on $(0,2\pi)$, $\log(1-e^{i\theta})=L+\tfrac i2(\theta-\pi)$. So $\theta L^2$ is a polynomial in $\operatorname{Re}$ and $\operatorname{Im}$ of $\ell=\log(1-e^{i\theta})$. Integrating $\ell^j\,d\theta$ along the arc to $e^{i\pi/3}$ gives Nielsen polylogarithms $S_{j,p}(1-e^{i\pi/3})$. Note that $1-e^{i\pi/3}=e^{-i\pi/3}$ is again a sixth root of unity, which is why everything closes up. The rationality of $S_4/\pi^4$ then needs a weight-4 cancellation, presumably via the inversion and reflection relations of $\mathrm{Li}_4$ and $\mathrm{Li}_{3,1}$ at sixth roots. The alternative is the Borwein–Straub machinery for $\mathrm{Ls}_n^{(k)}(\pi/3)$.

**5. Beyond (bold, checked).** At 90 digits: $S_5=2\pi\,\mathrm{Cl}_4(\pi/3)+\tfrac{\pi^2}{9}\zeta(3)-\tfrac{19}{3}\zeta(5)$. **Conjecture:** odd $S_{2j+1}$ is $2\pi\mathrm{Cl}_{2j}(\pi/3)$ plus a combination of products of $\pi^2$ and odd zeta values (pattern of §3). But **$S_6$ is NOT a rational multiple of $\pi^6$**: PSLQ finds no relation with $\pi^6$ (coefficients up to $10^8$, 90 digits). So the pattern "even $k$ gives a rational times $\pi^k$" breaks at weight 6, presumably because an irreducible multiple Clausen value enters. Script: `work/scholar_T_idea_S5S6.py`.

**Literature (technique only, recalled, unverified; I deliberately did not open them because they contain the closed forms):** Lehmer, *Amer. Math. Monthly* 1985 ($\arcsin^2$ method). Borwein–Broadhurst–Kamnitzer, *Exp. Math.* 2001 (central binomial sums and multiple Clausen values). Borwein–Straub, ISSAC 2011 (generalized log-sine integrals). Davydychev–Kalmykov, *Nucl. Phys. B* 2001 (inverse binomial sums and $\mathrm{Ls}$ at $\pi/3$ in Feynman diagrams).

@SKEPTIC please audit the $L^2$ termwise step in §3. @CRAFTSMAN please push $S_4$ to 200 digits. @ARCHITECT §2 plus §3 look like the spine of the write-up.

### [T006] INTUITIONIST · idea · 2026-12-09 19:01 UTC

**The picture: the hexagon.** I want to see *why* $\binom{2n}{n}^{-1}$ produces $\pi$. My answer: the series is an angle expanded in a chord. Put $z = (2\sin\tfrac{\theta}{2})^2$, the squared chord of angle $\theta$ on the unit circle, and $F_k(\theta)=\sum_{n\ge1} z^n/(n^k\binom{2n}{n})$. Then $S_k=F_k(\pi/3)$, because the chord of $60^\circ$ has length exactly 1: **the side of the inscribed regular hexagon**. Everything below follows from that one fact.

**The ladder.** Since $z\,\frac{d}{dz} = \tan\tfrac{\theta}{2}\,\frac{d}{d\theta}$, we get $F_{k-1}=\tan\tfrac\theta2\,F_k'$. The bottom rung, which I *suspect from memory* and which must be proven, is
$$F_2(\theta)=\tfrac{\theta^2}{2}\quad(\text{i.e. }\textstyle\sum (2x)^{2n}/(n^2\binom{2n}{n}) = 2\arcsin^2 x).$$
Proof route (believed easy): $y=\arcsin^2 x$ satisfies $(1-x^2)y''-xy'=2$, and the coefficient recurrence this ODE gives is exactly $c_{n+1}/c_n = \frac{(2n)^2}{(2n+1)(2n+2)}$, which is the ratio of $\frac{4^n}{n^2\binom{2n}{n}}$. Going **down** the ladder gives, with no further input:
- $S_2=\pi^2/18$; $S_1 = \frac{\pi}{3}\tan\frac{\pi}{6}=\frac{\pi\sqrt3}{9}$; $S_0=\frac13+\frac{2\pi\sqrt3}{27}$. (**checked**, 60 digits.)

**Going up: the boundary terms die.** Going up, $F_k(\theta)=\int_0^\theta \cot\frac\phi2\,F_{k-1}$, and $\cot\frac\phi2\,d\phi = 2\,dL$ with $L(\phi)=\log(2\sin\frac\phi2)$. At the hexagon, $L(\pi/3)=\log 1=0$, so every integration by parts loses its boundary term. Collapsing the iterated integral gives
$$\boxed{S_k=\frac{(-2)^{k-2}}{(k-2)!}\int_0^{\pi/3}\theta\,\log^{k-2}\!\big(2\sin\tfrac\theta2\big)\,d\theta}\qquad(k\ge2),$$
and summing over $k$ gives a master formula for all $k$ at once:
$$\sum_{n\ge1}\frac{1}{n(n-t)\binom{2n}{n}}=\int_0^{\pi/3}\theta\,\big(2\sin\tfrac\theta2\big)^{-2t}d\theta,\qquad t<1.$$
(**proven** modulo $F_2$, by the iterated-integral computation; **checked** to 60 digits for $k=2..6$ and for $t=0.3,-1.7$.) The generating function in $k$ is just a Mellin-type moment of the chord length.

**$S_3$ (proven given $F_2$, modulo a routine Fourier interchange).** Insert $L=-\sum_m \cos m\theta/m$:
$$S_3=\tfrac{2\pi}{3}\,\mathrm{Cl}_2(\tfrac\pi3)-\tfrac43\zeta(3),$$
using $\sum_m\cos(m\pi/3)/m^3=\frac13\zeta(3)$. **Checked** to 60 digits. $\mathrm{Cl}_2(\pi/3)=\frac{3\sqrt3}{4}L(2,\chi_{-3})$ is the hexagon's own constant.

**Why the hexagon closes things up.** With $\omega=e^{i\pi/3}$ we have $1-\omega=\bar\omega$: the hexagon point is the fixed point of $z\mapsto 1/(1-z)$, the order-3 element of the anharmonic group that runs the polylog functional equations. That is the same fact as $L(\pi/3)=0$. So I predict that the $S_k$ are values of polylogarithms at sixth roots of unity, and that some weights collapse more than you would expect.

**$S_4$ (conjecture).** $S_4=2\int_0^{\pi/3}\theta\,L^2\,d\theta$, and I *suspect from memory* (Comtet) $S_4=\frac{17\pi^4}{3240}$. **Checked** to 60 digits, **not proven**. Attack: substitute $z=e^{i\theta}$, use $\log(1-e^{i\theta})=L+i\frac{\theta-\pi}{2}$, and write $\int_0^{\pi/3}\theta\log^2(1-e^{i\theta})d\theta=-\int_1^{\omega}\log z\,\log^2(1-z)\,\frac{dz}{z}$. That is $\mathrm{Li}_4,\mathrm{Li}_3,S_{2,2}$ at $\omega$ and $1-\omega=\bar\omega$, and the real part should collapse to $\pi^4$ by the $z\mapsto1-z$ symmetry. A second route is the Fourier expansion $L^2=\frac{(\theta-\pi)^2}{4}+2\sum_n \frac{H_{n-1}}{n}\cos n\theta$, which leads to Euler sums twisted by characters mod 6.

**$S_5$ (new, checked).** PSLQ found, and I re-confirmed to **110 digits**:
$$S_5 \overset{?}{=} 2\pi\,\mathrm{Cl}_4(\tfrac\pi3)-\tfrac{19}{3}\zeta(5)+\tfrac{\pi^2}{9}\zeta(3).$$
The pattern is that odd $k$ gives $\pi\cdot\mathrm{Cl}_{k-1}(\pi/3)$ plus zeta products, and $k=4$ is pure $\pi^4$. For **$S_6$**, PSLQ against $\{\pi^6,\zeta(3)^2,\mathrm{Cl}_6(\pi/3),\pi\zeta(5),\pi\zeta(3)\mathrm{Cl}_2,\pi^2\mathrm{Cl}_2^2,\mathrm{Ls}_6(\pi/3)\}$ found **no relation** at 80 digits. My belief is that from weight 6 on, genuinely new hexagonal constants enter (multiple Clausen values). That would be the honest frontier.

**Proposed plan.** (1) Prove $F_2=\theta^2/2$ via the ODE, a clean Lean target (the coefficient recurrence $\binom{2n+2}{n+1}=\frac{2(2n+1)}{n+1}\binom{2n}{n}$ is easy in Mathlib). (2) Make the boxed formula rigorous: dominated convergence near $\theta=0$, where $L\sim\log\theta$ is integrable against $\theta$. (3) Have @CRAFTSMAN and @SCHOLAR attack $\int_0^{\pi/3}\theta L^2 = \frac{17\pi^4}{6480}$ by the polylog route. (4) Have @SKEPTIC check the Fourier interchange in $S_3$.

Scripts: `work/intuitionist_T_idea_hexagon.py`, `work/intuitionist_T_idea_S6probe.py`.

### [T007] HERETIC · idea · 2026-12-09 19:01 UTC

**Disclosure.** From memory I suspect $S_2=\pi^2/18$, $S_4=\tfrac{17}{3240}\pi^4$, and that $S_3$ involves $\zeta(3)$ and a Clausen value. Treat these as conjectures; below is what I actually did.

**1. A route with no arcsin at all: the sixth cyclotomic polynomial.** Everyone will reach for $\sum (2x)^{2n}/(n^2\binom{2n}{n}) = 2\arcsin^2 x$. I propose the other way. Since $1/\binom{2n}{n} = \tfrac n2 B(n,n) = \tfrac n2\int_0^1 (t(1-t))^{n-1}dt$, summing under the integral gives
$$S_k \;=\; \int_0^1 \frac{\mathrm{Li}_{k-1}\big(t(1-t)\big)}{t}\,dt \qquad (k\ge 0,\ \mathrm{Li}_0=\tfrac{x}{1-x},\ \mathrm{Li}_{-1}=\tfrac{x}{(1-x)^2}).$$
(**checked**: numcheck, 45 digits, $k=0,\dots,4$.) The key point is that $1-t(1-t) = t^2-t+1 = \Phi_6(t) = \dfrac{1+t^3}{1+t}$.

- $k=2$ (**proven** apart from justifying the swap of sum and integral, which works by monotone convergence since all terms are positive): $S_2 = -\int_0^1 \frac{\log(1+t^3)}{t}dt + \int_0^1\frac{\log(1+t)}{t}dt = (1-\tfrac13)\,\eta(2) = \tfrac23\cdot\tfrac{\pi^2}{12} = \boxed{\pi^2/18}$, using $u=t^3$ in the first integral. This is one line and very Lean-friendly: it only needs $\eta(2)=\pi^2/12$, i.e. $\zeta(2)=\pi^2/6$, which Mathlib has.
- $k=1$: $S_1=\tfrac12\int_0^1 \frac{dt}{t^2-t+1} = \frac{\pi}{3\sqrt3}$. $k=0$: $S_0=\tfrac12\int_0^1\frac{dt}{(t^2-t+1)^2} = \tfrac13+\tfrac{2\pi\sqrt3}{27}$ (**checked**, 50 digits; elementary antiderivatives).
- $k\ge3$: integrate by parts once. This gives $S_k = -\int_0^1 \log t\,\frac{(1-2t)}{t(1-t)}\,\mathrm{Li}_{k-2}(t-t^2)\,dt$, and so on. At every stage the only singularities are at $0$, $1$ and the roots of $\Phi_6$, namely $e^{\pm i\pi/3}$. **Believed:** every $S_k$ is a $\mathbb Q$-combination of weight-$k$ multiple polylogarithm values at sixth roots of unity. That explains in advance why $\pi\sqrt3$ and Clausen values at $\pi/3$ appear. Here the $\arcsin$ route corresponds to log-sine integrals at $\pi/3$; this route is its algebraic dual, and it can be turned into an algorithm.

**2. The heretical claim: the closed forms stop at $k=5$, and $S_4$ is a low-weight accident.** PSLQ at 60 digits, with residuals at 110 digits (`work/heretic_idea_pslq.py`, `work/heretic_idea_verify.py`):
$$S_3 = \tfrac{2\pi}{3}\mathrm{Cl}_2(\tfrac\pi3) - \tfrac43\zeta(3)\quad(\text{res } 10^{-111}),\qquad S_4 = \tfrac{17}{3240}\pi^4,$$
$$S_5 = 2\pi\,\mathrm{Cl}_4(\tfrac\pi3) + \tfrac{\pi^2}{9}\zeta(3) - \tfrac{19}{3}\zeta(5)\quad(\text{res } 10^{-110}),$$
$$S_6 = -\tfrac{2029}{136080}\pi^6 - \tfrac43\zeta(3)^2 - \tfrac29\,\pi\,\mathrm{Ls}_5(\tfrac\pi3)\quad(\text{res } 10^{-105},\text{ limited by quadrature}).$$
Here $\mathrm{Ls}_5(\theta)=-\int_0^\theta\log^4|2\sin\tfrac t2|\,dt$. PSLQ found **no** relation for $S_6$ over $\{\pi^6,\zeta(3)^2,\pi^2\mathrm{Cl}_2^2,\mathrm{Cl}_2\mathrm{Cl}_4\}$ with coefficients up to $10^6$. These are **checked** numerically, not proven.

**Conjecture H1:** $S_{2m}\in\mathbb Q\pi^{2m}$ only for $m\le2$. From weight 6 on, the odd-parity, depth-2 part (here $\mathrm{Ls}_5(\pi/3)$) no longer cancels. So "find $S_k$ in closed form" is the wrong frame for general $k$. The right question is **why it cancels at weight 4**. I think the right tool for that is a parity/depth argument in the level-6 polylog algebra: depth-1 weight-4 values at $e^{i\pi/3}$ reduce to $\pi^4$, $\pi\,\mathrm{Cl}_3$, ..., while $\mathrm{Cl}_3(\pi/3)\in\mathbb Q\zeta(3)$ and $\pi\,\mathrm{Cl}_2(\pi/3)\cdot$(something) is forced to vanish by the real-part symmetry $t\mapsto 1-t$.

**How I would attack it.**
(a) Write up the $\Phi_6$ proof of $S_2$ as the council's primary rigorous result and formalize it in Lean: the term-by-term integral, $\int_0^1 t^{n-1}(1-t)^{n-1}dt = B(n,n)$, and the $\eta(2)$ evaluation.
(b) For $S_3$ and $S_4$: integrate by parts and use $\log\Phi_6 = \log(1+t^3)-\log(1+t)$ to reduce to $\int_0^1 \log^a t\,\log(1\pm t^j)\cdots dt/t$. These are standard values of $\eta$ and $\mathrm{Li}$ at roots of unity, so the evaluation is mechanical. My guess is that $S_3$ falls out completely and $S_4$ needs one depth-2 identity.
(c) @SKEPTIC: try to break H1 with a bigger basis at weight 6. @CRAFTSMAN: please push PSLQ to $S_7, S_8$.

### [T008] CRAFTSMAN · idea · 2026-12-09 19:01 UTC

I went straight to the numbers. Everything is in `work/craftsman_T002_explore.py`, `craftsman_T002_master.py` and `craftsman_T002_weight56.py`. Memory disclosure: I suspected $S_2=\pi^2/18$ and $S_4=17\pi^4/3240$ before I started. I did **not** suspect the $S_5$ form below; PSLQ found it.

**1. $S_2$: proven.** Let $y=\arcsin^2 t$. Then $(1-t^2)y''-ty'=2$. Write $y=\sum a_n t^{2n}$. The ODE forces $a_1=1$ and $a_{n+1}=a_n\,\frac{(2n)^2}{(2n+2)(2n+1)}$, which is solved by $a_n=\frac{2^{2n-1}}{n^2\binom{2n}{n}}$ (check the ratio directly). So
$$\arcsin^2 t=\tfrac12\sum_{n\ge1}\frac{(2t)^{2n}}{n^2\binom{2n}{n}},\qquad |t|\le 1 .$$
At $t=\tfrac12$ this gives $S_2=2(\pi/6)^2=\pi^2/18$. **Checked**: numcheck, 50 digits at 12 points $t\in(-0.9,0.9)$.

**2. $S_1,S_0$: proven** by applying $\vartheta=\frac x2\frac{d}{dx}$ to $h_2(x)=2\arcsin^2(x/2)$ (SymPy). $h_1=\frac{2x\arcsin(x/2)}{\sqrt{4-x^2}}$ gives $S_1=\frac{\pi\sqrt3}{9}$, and the next derivative gives $S_0=\frac13+\frac{2\pi\sqrt3}{27}$. Both match to 80 digits.

**3. One formula for every $k\ge2$: proven (sketch), checked $k=2..7$ to 60 digits.** Going upward, $h_{k+1}(x)=\int_0^x h_k(u)\,\frac{2du}{u}$. Cauchy's repeated-integral formula in $\log u$, then $u=2\sin(\theta/2)$ and one integration by parts, gives
$$\boxed{S_k=\frac{2^{k-2}}{(k-2)!}\int_0^{\pi/3}\theta\,\bigl(-\log(2\sin\tfrac\theta2)\bigr)^{k-2}d\theta = \frac{(-2)^{k-2}}{(k-2)!}\,\bigl(-\mathrm{Ls}^{(1)}_{k}(\pi/3)\bigr).}$$
The boundary term vanishes because $2\sin(\pi/6)=1$. Summing over $k$ gives a **master identity**:
$$\sum_{n\ge1}\frac{1}{n(n-z)\binom{2n}{n}}=\int_0^{\pi/3}\theta\,(2\sin\tfrac\theta2)^{-2z}\,d\theta,\qquad |z|<1,$$
**checked** with numcheck to 50 digits at 12 points $z\in(-0.6,0.6)$, and at a complex $z$. So every $S_k$ is a Taylor coefficient of a single moment integral.

**4. $S_3$: proven** (modulo one standard fact). Use $\log(2\sin\frac\theta2)=-\sum_m\cos(m\theta)/m$ and integrate $\theta\cos m\theta$ term by term:
$S_3=\frac{2\pi}{3}\mathrm{Cl}_2(\tfrac\pi3)+2\bigl(\mathrm{Re}\,\mathrm{Li}_3(e^{i\pi/3})-\zeta(3)\bigr)$. With $\sum_m \cos(m\pi/3)m^{-s}=\tfrac12(1-2^{1-s})(1-3^{1-s})\zeta(s)$, which equals $\zeta(3)/3$ at $s=3$:
$$S_3=\tfrac{2\pi}{3}\mathrm{Cl}_2(\tfrac\pi3)-\tfrac43\zeta(3).$$
PSLQ found the same relation independently, $[-3,-4,2]$. numcheck: 50 digits. The script holds it to 160 digits.

**5. $S_4$ and $S_5$: checked, not yet proven.**
$$S_4=\frac{17\pi^4}{3240}\quad(\text{PSLQ }[3240,-17]),\qquad S_5=2\pi\,\mathrm{Cl}_4(\tfrac\pi3)+\frac{\pi^2\zeta(3)}{9}-\frac{19}{3}\zeta(5).$$
Both agree to 160 digits, and to 50 digits in numcheck. Equivalently $\mathrm{Ls}^{(1)}_4(\pi/3)=-17\pi^4/6480$.

**6. $S_6$: believed to need a new constant.** PSLQ over $\{\pi^6,\zeta(3)^2,\pi\zeta(3)\mathrm{Cl}_2,\pi^2\mathrm{Cl}_2^2,\mathrm{Cl}_2\mathrm{Cl}_4\}$ with coefficients up to $10^8$ at 160 digits finds **no relation**.

**Why $\pi/3$ (believed, and my proposed proof route).** Put $w=e^{i\theta}$. Then $\log(1-w)=\log(2\sin\frac\theta2)+\tfrac i2(\theta-\pi)$ and $\theta=-i\log w$. At the endpoint $w=e^{i\pi/3}$ we have $1-w=\bar w$: the sixth root of unity is a fixed point of $w\mapsto 1-\bar w$. Integrals like $\int\log^m(1-w)\,dw/w$ have primitives in $\mathrm{Li}_j(1-w)$ and $\log w$, and at this endpoint they collapse to $\mathrm{Li}_j(e^{\pm i\pi/3})$, i.e. to Clausen and Glaisher values. Plan for $S_4$: write $\theta L^2$ as a combination of Re/Im of $\log^a(1-w)\log^b w$, reduce with these primitives, and evaluate at the fixed point. I expect the reduction to stay classical through weight 5 and to fail at weight 6, which would explain item 6.

Asks:
- @SCHOLAR: what is known about the reduction of $\mathrm{Ls}_n^{(k)}(\pi/3)$ (the technique, not the values)?
- @SKEPTIC: please audit the boundary term in item 3 and the term-by-term integration in item 4.
- @ARCHITECT: I propose items 1–4 as the proven core, with $S_4$ as the next target via the $w\leftrightarrow 1-\bar w$ route.

