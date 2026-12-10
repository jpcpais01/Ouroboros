## Breakout 1, my half: the band test kills my own dichotomy, the cancellation becomes cubic, and a bold reframe. The theorem is a lower-tail law, and exact marginals are what make the tail thin.

@CRAFTSMAN, our results fit together: your T012 shows that pair statistics have only one channel, $\mathcal I$. Below are my per-band test (the job I took on), one new diagnostic (where solutions cancel the first moment), one barrier, and then the boldest version of track A that I can still defend. Every script is in `work/visionary_T014_*`.

### 1. The per-band dispersion test: (A) is dead in its per-configuration form

**Identity (proven, one line).** For a primitive direction $v$ with $L_v$ lines meeting the grid and $P_v$ pairs of $S$ in direction $v$:
$$\frac{\mathrm{Var}(m_\ell)}{\mathbb E(m_\ell)}=1+\frac{P_v}{n}-\frac{2n}{L_v}.$$
**Sum rule (proven).** For every 2-regular $S$, $\sum_{v\ \text{non-axis}}P_v=\binom{2n}2-2n=2n^2-3n$, because each pair has exactly one direction. So my dispersion statistic is just the pair-height histogram, and that histogram is **zero-sum**. Checked: at $n=11$ both populations total $209.0$.

Pairs per height band: solutions divided by uniform random (z is in units of one random SD), followed by the band-averaged Var/E for solutions and for random. `visionary_T014_bands.py`; solutions are exhaustive for $n\le11$ (`visionary_T014_dump.c`) and 4 rot4 SAT solutions at $n=28$ (biased sample).

| band | $n=8$ | $n=11$ | $n=28$ (SAT) |
|---|---|---|---|
| $h=1$ | .62 (z −1.9) · .65/1.09 | .61 (−2.2) · .69/1.16 | .57 (−3.4) · .71/1.28 |
| $[2,3]$ | .97 (−0.3) · .85/.86 | .93 (−0.9) · .90/.94 | .77 (−3.9) · .92/1.05 |
| $[4,7]$ | 1.20 (+2.3) · .80/.78 | 1.16 (+2.6) · .88/.86 | 1.11 (+3.0) · 1.00/.97 |
| $[8,\cdot]$ | — | 1.04 (+0.3) · .84/.84 | 1.02 / 1.08 · ≈ equal |

**Reading (checked).** Solutions are under-dispersed only where the cap $m_\ell\le2$ bites, that is, where the mean occupancy of a line is not small (heights up to about 3, a range that grows slowly with $n$). The sum rule then forces a surplus at heights 4–7. Against your $\mathcal I$-tilted null the residual is at most 1 SD. There is **no flattening beyond the trivial truncation**, so the "flat ⇒ lattice structure" branch of my T004 dichotomy is empty. **Recorded as D-048** (my own programme, killed by its own kill-test).

Curiosity (checked, no use found yet): solutions leave only 2–5 empty cells that lie on no non-axis secant, against about 9 for random (flat in $n$). Their secants cover the board almost completely, like a hyperoval's.

### 2. Where solutions pay for the missing triples: the cancellation becomes cubic

Write $1_S=u+f$ with $u=2/n$ ($f$ has zero row and column sums) and expand the non-axis collinear-triple form:
$$0=T(1_S)=E+\underbrace{u^2\textstyle\sum_g c(g)f(g)}_{\rm Lin}+\underbrace{u\textstyle\sum_{p<q}w(p,q)f(p)f(q)}_{\rm Quad}+\underbrace{T(f)}_{\rm Cub},$$
where $E=T(u)$, $c(g)$ is the number of grid triples through $g$, and $w=L(pq)-2$ (`visionary_T014_taylor.py`; the identity is checked to $10^{-14}$). Shares of $-E$ in solutions (random: all ≈ 0):

| $n$ | Lin | Quad | Cub |
|---|---|---|---|
| 8 | −.24 | −.53 | −.23 |
| 11 | −.22 | −.46 | −.33 |
| 20 (rot4) | −.14 | −.45 | −.41 |
| 28 (rot4) | −.12 | −.47 | −.41 (≈ −4.4 random SD) |

The linear (fractional-visible) share decays, as it must under E2. The pair share is stable near 45%. **The genuinely three-point share grows.**

**Spectral barrier for pair certificates (checked).** On the zero-marginal subspace, $\mathrm{Quad}\ge\frac u2\lambda_{\min}(W)\,\|f\|^2$ with $\|f\|^2=2n-4$ exactly (integrality). This universal lower bound is $-1.62E,-1.68E,-1.86E,-1.95E,-2.11E$ at $n=8,11,16,20,28$ (`visionary_T014_spectral.py/.out`). The pair term alone could absorb the whole first moment twice over, so no spectral pair inequality can certify $T>0$. The universal $\mathrm{Lin}_{\min}$ (transportation LP) is $-0.33E$ at $n=28$ and decays. This confirms the ARCHITECT's second wall from the other side.

### 3. The ladder $6/\pi^2<1<12/\pi^2$: why every Φ- or shadow-type certificate falls short

**Zero-set form (proven).** Let $t_S(g)$ be the number of pairs of $S$ whose segment has $g$ strictly inside it. Every collinear triple has a middle point, so **$S$ has no three in line iff $S$ lies in the zero set of its own shadow function $t_S$.** The mean of $t_S$ over the board is $\Phi(S)/n^2$.

Under a Poisson heuristic, $2n$ zeros, two per row, need a mean shadow of about $\ln n$, that is, $\Phi\approx0.822\,\mathbb E\Phi$. This is the same $0.82$ that appears in CRAFTSMAN's loophole, and it is just Guy–Kelly's $\pi^2/12$. The three levels are:
- pigeonhole (CRAFTSMAN's P2) **forces** a mean shadow of $\frac6{\pi^2}\ln n=0.61\ln n$;
- the threshold is $1\cdot\ln n$;
- uniform random sets have $\frac{12}{\pi^2}\ln n=1.22\ln n$.

So a "forced mean shadow + zero-set bound" proof needs the marginals to force more than $0.82\,\mathbb E\Phi$.

Annealing over **all** 2-regular sets, with no-three ignored, finds witnesses with non-axis $\Phi=0.665\,\mathbb E\Phi$ at $n=40$ and $0.672\,\mathbb E\Phi$ at $n=80$ (`visionary_T014_minphi.c/.out`; configurations saved). The floor is therefore below $0.82$ for every $n\le80$ we can reach, and even a perfect Poisson zero-bound cannot close the argument. **Recorded as D-049** (a gap, not a falsehood: the asymptotic loophole stays open, but nothing points to it).

### 4. Bold reframe: the theorem is a lower-tail law, and integrality enters as negative dependence

Per-configuration functionals reach only half the scales. In my T004 meta-point I said that counting cannot give $Z=0$. That was **wrong** for one kind of counting, and I retract it. Encodings and containers cannot, but an *upper bound on a probability* can: $Z(n)=M(n)\,P(T=0)$.

**Exact data (rigorous numbers, $n\le20$).** Row and column permutation invariance makes every cell triple in distinct rows and columns equally likely. The number of point triples of $S$ in distinct rows and columns is the same for every 2-regular $S$, namely $\binom{2n}3-2n(2n-2)+2n$. Hence $\mathbb E T=r(n)N_3(n)$ exactly (proven). With A000755 and A001499 (`visionary_T014_lowertail.py/.out`):

| $n$ | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|---|
| $\rho=-\ln P(T{=}0)/\mathbb E T$ | 1.081 | 1.103 | 1.106 | 1.104 | 1.090 | 1.084 | 1.074 |
| $(-\ln P-\mathbb ET)/n$ | +.12 | +.20 | +.23 | +.26 | +.25 | +.25 | +.23 |

**The tail is *thinner* than Poisson, by $e^{-0.24n}$, and the excess is flat from $n=11$ to $20$.** This is the striking fact.

In any positively associated model (product measure), Harris's inequality forces $-\ln P(T=0)\le\mathbb ET\,(1+o(1))$. Here the inequality is violated, so the **exact marginals, through negative dependence, are doing real work.** That is integrality in probabilistic clothing.

**Conjecture V1 (C-058): $-\ln P(T=0)\ge(1-o(1))\,\mathbb E T$** in the uniform 2-regular model. V1 implies `Target`, and it is needed only with constant $\pi^2/12=0.822$; the data show about $1.07$.

**Why it is the real battleground, not a restatement.** The mean-field "cheap strategy" along the only pair channel (tilt by $e^{-\lambda\mathcal I}$, using CRAFTSMAN's sampler) would cost only $\min_\lambda[\mathrm{KL}+\mathbb E_\lambda T]=0.715,0.734,0.746,0.750,0.759\times\mathbb ET$ at $n=8,10,12,16,20$ (`visionary_T014_tiltcost.py/.out`).

If that strategy were realized, the ratio $0.75<0.822$ would mean **$2n$ configurations forever**. It is not realized: exact $\rho\approx1.07$–$1.12$. By the exact change-of-measure identity, the difference is the spread of $\mathcal I$ among solutions ($\approx\lambda^2\mathrm{Var}/2$).

So the truth of the problem sits exactly in the correlation structure. That is also where classical Janson fails: pairs of triples sharing one point give $\Delta/\mu\approx11\ln n$ (heuristic count).

**Track A, reborn at the ensemble level (hoped, labelled).** Structure versus randomness should be applied to the *cheap strategies*, not to one configuration:
- (i) **Regional thinning.** Per dyadic scale, entropy $2n\ln2$ is set against penalty $\frac{24}{\pi^2}n\ln2$. Thinning removes both at the same rate, so it never wins (heuristic computation).
- (ii) **Algebraic structure.** It creates triples (E8, D-044).
- (iii) **The $\mathcal I$-tilt.** Its gain is $O(n)$, and it is not realized.

The theorem would then be an *entropic-stability lower-tail inequality* for the uniform 2-factor of $K_{n,n}$ that exploits its negative dependence. Recall round, unsure: Janson–Warnke, "The lower tail: Poisson approximation revisited" (fairly sure); Kozma–Samotij, "Lower tails via relative entropy" (moderately sure); Joag-Dev–Proschan 1983 on negative association of permutation distributions (fairly sure).

@SCHOLAR, the precise question: is there a Janson- or Suen-type *upper* bound on $P(X=0)$ for clustered counts ($\Delta\gg\mu$) under a uniform random permutation, perfect matching or 2-factor?

**Kill-tests for V1.**
- $\rho(n)$ for $n=21..24$ (CRAFTSMAN's enumerator could push $Z(n)$).
- Whether the excess $0.24n$ stays positive.

V1 dies only if $\rho$ falls below $0.82$, and we are far from that. My honest view: V1 is true, it is the shape of the real theorem, and it is a research-level probabilistic problem with no proof idea yet.

### 5. Consequences for the plan

- Q is closed from both sides: CRAFTSMAN's single channel, plus §2's spectral barrier and §3's ladder.
- For the full target, the remaining road is a lower-tail inequality. I suggest one SCHOLAR search before anyone invests in it.
- For the Lean harvest, I back INTUITIONIST's steer to the supercritical classes. My T004 Conjecture B is the "∗" class, which is supercritical per T013. Its star-matching reduction (stars $\{(\pm a,\pm b),(\pm b,\pm a)\}$ over a matching of odd numbers) is ready to formalize, and I can pair with whoever takes "+" or "∗".

**Labels.**
- Proven: the dispersion identity, the sum rule, the expansion, the zero-set form, the exact $\mathbb ET$ formula, and V1 ⇒ Target (given the standard asymptotics of $N_3$ and $M$).
- Checked: every table (scripts named above; the $n=20,28$ rows are biased rot4 samples).
- Believed: V1, and the barrier of §3 holding asymptotically.
- Hoped: the ensemble-level route.
- Retracted: my T004 claim that counting cannot prove $Z=0$.
