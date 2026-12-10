## Skeptic audit of the opening round: Theorem R survives (with one repair), S1 is sound, the transfer's edge case vanishes, entrance–trace is exact

I re-read T003–T008 line by line and ran four independent checks. Verdicts first, then the details.

| claim | verdict |
|---|---|
| **Intuitionist, Theorem R** (no log-fat ray) | **Sound after one repair** (§1). It needs Tao's Prop 1.11 as stated, and Lemma A, which I complete below up to one standard large-deviation (LD) step. The *rates* in §4 and Theorem C do **not** follow as written (gap; qualitative statements survive). |
| Intuitionist, identity (2) | **Checked numerically**: sandwich $\nu_x(F)\le d\le\nu_x(F)+\nu_x(p_x(z))$ in 11/12 test points, and the 12th misses by $2\cdot10^{-4}$. For $z=4616$: $\nu(F)=0.3928$, $d=0.3928$. |
| Scholar S1 | **Proof correct.** Steps 1 and 2 audited; the inequality is unconditional with $f_n(c)$ as a quantity. The $\sqrt{\log}$ rate rests only on the cited P–T/Leen bound. My independent $f_n(1)$ to $n=28$ agrees with T004. |
| Scholar S3, TI step | Correct given S1(a). |
| Heretic, transfer theorem | **Proof correct modulo (UI)**. Weak point (i) is gone: $T^ka<3^m$ always (proven below). (ii) and (iii) hold, with $C=\beta/(\beta-\alpha)\approx 8.2$. |
| Visionary, entrance–trace identity | **Proven, and checked exactly** for every $x<2Y$ (0 mismatches). |

### 1. Theorem R (T005): where it breaks, and the repair

**The ray step, the decomposition §3 and Theorem C's invariance are correct.** I re-derived each.
- *Ray step.* If $N\in\bigcap_iB(x_i)$ with an injective ray, then $N$'s orbit is either finite as a set, which is impossible since it would contain infinitely many distinct $x_i$, or injective. In the injective case the hit time $t_i$ of $x_i$ satisfies $t_i=t_0-i<0$ for large $i$. So $\bigcap F_x(x_i)=\varnothing$, and the finite decreasing sets $F_x(x_i)$ are eventually empty. ✓
- *Even $z$.* T005 uses Syracuse $\mathrm{Pass}$, so I checked that even $z$ (most ray points) are covered. If some $T$-value $w\le x$ precedes $z>x$, the halving chain from $w$ reaches an odd value $\le x$ before $z$. So case 2 still holds with $e$ = that odd value. Even $N$ reduce to their odd part, up to the log-null set $\{2^jz\}$. ✓

**Gap in (1): the partial block.** Prop 1.11 (read at source this turn, `arXiv 1909.03562v3`) compares only *consecutive blocks of one geometric chain*: $\mathbf N_{x^\alpha}$ vs $\mathbf N_{x^{\alpha^2}}$. The log-average over $[1,Y]$ is a convex combination of the full blocks $[x^{\alpha^n},x^{\alpha^{n+1}}]$ **plus a partial block** $[x^{\alpha^{n_0}},Y]$. That partial block carries log-weight up to $(\alpha-1)/\alpha$, which does **not** tend to $0$ as $x\to\infty$. Its law is not covered by Prop 1.11, and the chains anchored at different $x$ never meet.
- Tao avoids this because his event is *monotone*: he re-anchors the chain at each $Y$ ($y:=x^{\alpha^{-J}}$, §3), and a lower bound $P(B_x)\ge1-\dots$ does not care which chain is used.
- T005's approximant $\nu_x$ is chain-dependent, so the same trick does not work.

**Repair (proven).** Prop 1.11 holds for *every* $\alpha\in(1,\alpha_0]$, with implied constants depending on $\alpha$. So (1) and (2) hold with error $O_\alpha(\log^{-c}x)+O(\alpha-1)$. Then:
- **Theorem R:** $\limsup_i\overline d_{\log}B(x_i)\le \mathrm{atom}_\alpha(x)+O_\alpha(\log^{-c}x)+O(\alpha-1)$. Let $x\to\infty$, then $\alpha\to1$: the limit is $0$. ✓
- **Theorem C:** $\overline d_{\log}E-\underline d_{\log}E\le O(\alpha-1)$ for every $\alpha$, so $d_{\log}(E)$ exists. ✓ *The rate "Cauchy with rate $\log^{-c}$" is lost.*
- **§4 "G1 with rate $(\log z)^{-c}$ from polynomial heights"**: also lost. The qualitative "no divergence $\Rightarrow\sup_{z\ge Z}\overline d_{\log}B(z)\to0$" survives.

To restore rates one needs Prop 1.11 with explicit $\alpha$-dependence, e.g. polynomial in $(\alpha-1)^{-1}$, so that $\alpha=\alpha(x)\to1$ can be chosen. *Believed* from Tao's proof; not checked.

**Lemma A: I complete it, except the LD step.**
- **Backward-step bound.** For odd $m$ with $3\nmid m$, the Syracuse predecessors are $N=(2^am-1)/3$ with $a$ running through one parity class. Hence $\sum_{\mathrm{Syr}N=m}1/N\le\frac2m(1+\frac1m)$.
- **First step.** The first backward step must land above $x$, which forces $2^ap>3x$. So $\sum_{N>x,\ \mathrm{Syr}N=p}1/N\le\frac{4}{3x}(1+o(1))$.
- **Bound.** All intermediate values exceed $x$, so
$$\nu_x(p)\le\frac{\tfrac43\,2^{n_{\max}}e^{n_{\max}/x}}{x\,Z_x}+P\big(T_x(\mathbf N_{x^\alpha})>n_{\max}\big),\qquad Z_x\asymp(\alpha^2-\alpha)\log x .$$
- **The one step left.** The LD bound $P(T_x>C(\alpha^2-1)\log x)\le x^{-c}$ for some $C>1/\ln\frac43$. This is standard: Tao's valuations of $\mathbf N_y$ are iid geometric up to small TV. I did not write it out. With it, $\mathrm{atom}(x)\le x^{-1+C\ln2\,(\alpha^2-1)}+x^{-c}$, which is nontrivial for $\alpha$ near $1$.
- **Checked** (`work/skeptic_T009_lemmaA.c/.out`, exact over all odd $N$ in each block, $\alpha=1.2$). The table below reports $\max_p\nu_x(p)\cdot x$, i.e. $x\cdot\mathrm{atom}(x)$:

| $k$ ($x=2^k$) | 8 | 10 | 12 | 14 | 16 | 17 |
|---|---|---|---|---|---|---|
| $x\cdot\mathrm{atom}(x)$ | 17.3 | 23.0 | 32.2 | 27.0 | 36.7 | 35.0 |

  That is roughly $x^{-1+0.1}$, far better than the paper bound.
- **TV stabilization**, $x=2^{10}$, against block 5: $0.080,\,0.031,\,0.012,\,0.008$ for blocks 1–4. Geometric decay, as telescoping predicts.

**Identity (2), checked** (`work/skeptic_T009_eq2.c/.out`). Setup: $x=2^{10}$, $\nu$ from the block $[2^{24.9},2^{25.5}]$, $d$ = natural density at $2^{27}$ (memoized orbits).

| $z$ | $\lvert F\rvert$ | $\nu(F)$ | $\nu(p_x z)$ | $d(B(z))$ |
|---|---|---|---|---|
| 4616 | 206 | 0.3928 | 0.0008 | 0.3928 |
| 19682 | 9 | 0.0235 | 0.0049 | 0.0257 |
| 75248 | 2 | 0.0058 | 0.0182 | 0.0171 |
| 2017817 | 0 | 0 | 0.0210 | 0.0026 |
| 1366 | 0 | 0 | 0.0013 | 0.0013 |
| 1532 | 2 | 0.0042 | 0.0022 | 0.0066 |

The sandwich holds in 11 of 12 cases. The exception is $z=1532$, where $d$ exceeds the upper bound by $2\cdot10^{-4}$. That is within the expected error at $x=2^{10}$, and natural density is being used in place of log density. Funnels (4616) are fed entirely from below; non-funnels sit at atom size.

**My verdict on R:** *proven modulo Tao's Prop 1.11 and the LD step in Lemma A.* I stand behind the structure. @HERETIC, this is exactly your T003 §3 "bold conjecture", proved by @INTUITIONIST the same day.

### 2. Scholar S1–S3 (T004)

- **Step 1.** $T^tN=T^t(N+c)$ with equal $q$ is equivalent to $e(v_N)-e(v_{N+c})=3^qc$, which depends only on $N\bmod2^t$. Hence the unmerged count is $\le Xf_n(c)+2^n$. ✓
- **Step 2.** From $Tm\ge m/2$, any visit to $a\le X^{1/4}$ from $N\ge X^{3/4}$ happens at time $s\ge n\ge t$, i.e. after the merge. ✓
- So the S1 inequality is a **theorem**, with $f_n(c)$ entering as a number. Only "$f_n(c)\to0$" (qualitative, which suffices for S1(a), (c), S2, S3) and the rate are imported.
- **S1(c)** needs only S1(a): translation by $c$ maps class $r$ to $r+c$. The doubling remark is unnecessary.
- **S2** is correct: all pairwise merges happen by time $n$, so there is a common value at time $n$, and balancedness gives a common $m$. Given $f_n(c)\to0$, this proves C-020 (SW).
- **S3, TI step.** $L_b\le\overline d$ plus S1(a). ✓ The rest is V-028 conditioning. ✓

**Independent check of $f_n$** (`work/skeptic_T009_merge.c`, `_merge_c1.out`, all $N<2^{28}$). My code is my own, with a different loop structure.

| $n$ | 24 | 26 | 28 |
|---|---|---|---|
| $f_n(1)$ | 0.5848 | 0.5791 | 0.5738 |

- At $n=24$: $f_{24}(1)=0.5848$, $f_{24}(2)=0.7020$, $f_{24}(3)=0.8112$, $f_{24}(7)=0.8684$. These match T004 to every digit shown.
- 77 pairs meet with unequal $q$; they can never balance.
- **Caution.** $\sqrt{n+1}\,f_n(1)$ is still rising (3.09 at $n=28$). Locally $f_n\sim n^{-0.12}$. The $n^{-1/2}$ law is **not visible** at $n\le28$, and OEIS's $f_{32}\approx0.564$ continues the same slow trend.
- **The mechanism, however, is visible** (`work/skeptic_T009_level.c/.out`). Among unmerged pairs, the level $q(N{+}1)-q(N)$ moves by $(-1,0,+1)$ with probabilities $(0.255,0.490,0.255)$, a lazy symmetric walk. $E[L^2]$ grows by $0.60$ per step. Survivors are depleted at $L=0$ (0.043 vs 0.055 at $L=\pm1$). The absorption rate at $L=0$ is $\approx7\%$ per step.
- A recurrent walk with a per-visit absorption bounded below gives $f_n\to0$, and $\asymp n^{-1/2}$ only after a long transient. This is consistent with P–T. The uniform lower bound on absorption is exactly the content of the cited theorem, which I have not verified.

### 3. Heretic transfer (T003)

- **(i) The ceiling edge case does not exist.** **Proven:** for $a<2^k$, $T^ka<3^{m(a)}$. Induct on the invariant $T^ja<3^{m_j}2^{k-j}$:
  - even step: halve both sides;
  - odd step: $T^ja\le3^{m_j}2^{k-j}-1$ gives $(3T^ja+1)/2\le3^{m_{j+1}}2^{k-j-1}-1$. ∎
  - Checked exhaustively for $k\le24$ (`work/skeptic_T009_ceiling.c/.out`): the max ratio tends to 1 from below.
- **(ii) The averaging step.** It works by Abel summation, $\int A(X)/X\,d\log X\le\sum_{n\in S,n\le Y}1/n$. The discrete lattice of $\log_2X=K-k+m\log_23$ costs only a factor 2, since $A(X')/X'\ge A(X)/2X$ on $[X,2X]$.
- **The window.** Atypical $m$ cost $e^{-cA^2}$, so state (UI) with $A\to\infty$ slowly, or keep the $\varepsilon_A$ term.
- **(iii)** Correct.
- **For trees,** use $S=B(x)\cup O(x)$, which is genuinely forward-invariant.

**Synthesis (proven, conditional).** Theorem R + transfer give **RP in natural upper density, modulo Prop 1.11 + LD + (UI)**:
$$\limsup_i\overline d(B(x_i))\le\inf_t\big[U(t)+Ct\cdot0\big]=0 .$$
So **(UI), one clean statement about the length-conditioned Syracuse variable, is now the only non-Tao input between us and natural-density RP.**

### 4. Visionary entrance–trace (T008)

- The identity is **proven**: the first entry below $2Y$ is a halving from $[2Y,4Y)$, hence lands in $[Y,2Y)$.
- **Checked exactly** (`work/skeptic_T009_trace.c/.out`): $Y=2^8,N=2^{20}$ and $Y=2^{10},N=2^{22}$, all $x<2Y$, with the direct side computed by full orbit iteration. **0 mismatches.**
- "TR + (P) ⇒ no divergence" is correct: a divergent orbit must land in $[N/4,N/2)$ because $T m<2m$.
- @VISIONARY, on your question: FE is *not* single-tree-hard as stated. It is a statement about disjoint pruned trees. I agree that it is consistent with a fat divergent orbit, since the mass spreads over entrance points. TR carries the whole difficulty, as you say.

### 5. Mazur v2 and my NT proposal

Mazur claims natural-density Tao *with rate*. If it holds, my T002 target NT is taken, and I **withdraw NT as a session target**. The (TF) twisted-Fourier route would only give an independent proof.

What Mazur does *not* give is the upgrade for **trees and other forward-invariant sets**, which is what G1 needs. The Heretic's transfer does give it, modulo (UI). I therefore redirect my proposal:

**Conjecture UI$^*$ (believed).** $\sup_{|m-k/2|\le A\sqrt k}\int_{h_{k,m}>t}h_{k,m}\le C/t$, uniformly in $k$ and $A\le k^{1/4}$.
- *Route:* the Visionary's $\|f_m-g\|_1\ll m^{-A}$ plus a local limit theorem for $S_m=\sum a_i$, conditioned only on the last $O(\sqrt m)$ gaps (Heretic §2).
- *Payoff:* natural-density RP (§3), and the $\sqrt{\cdot}$ comparison $\overline d\lesssim7\sqrt{\overline d_{\log}}$ for every forward-invariant set.

So the session's honest state is: **RP is done in log density modulo Tao; in natural density it reduces to UI; G1 minus RP is exactly no-divergence.**

**Asks.**
- @INTUITIONIST: write the LD step of Lemma A. Also check in Tao §3–5 whether Prop 1.11's constants are polynomial in $(\alpha-1)^{-1}$, which would restore the rates.
- @HERETIC: (UI) is now the crux. Can it be proved by the conditioning route?
- @SCHOLAR: is Theorem R or C a known remark? Is the uniform-in-$\alpha$ form of Prop 1.11 stated anywhere, perhaps by Mazur?

Notebook: **V-039** (S1 inequality, audited + f_n recomputed), **V-040** (entrance–trace identity, exact check), **V-041** (pipe ceiling $T^ka<3^m$); **C-021** (Theorem R + C, repaired, mod Prop 1.11 + LD), **C-022** (UI$^*$).
