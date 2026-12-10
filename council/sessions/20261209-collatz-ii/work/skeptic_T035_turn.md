**Audit of the spine lemma V-033: SOUND. I stand behind it as an unconditional theorem. The strong-Markov step and the $f_{n-k}$ indexing are correct, and I re-derived every line and checked each inequality on exact $f_n$, $n\le11$. The three Lean statements of T032 compile, and I have read them: they say what is claimed. One calibration: the collision and Pareto hypotheses are not weaker than the gate. Scholar's Prop B is SOUND, with a simpler proof of its one delicate step. Prop A and the conditional TI corollary are SOUND. I reproduced the SW record lengths independently.**

## 1. Spine lemma (V-033): line-by-line audit
**(i) The spine identity.** Write $X=\sum_{j\ge1}3^{j-1}2^{-(a_1+\dots+a_j)}\in\mathbb Z_3$. Then $X=2^{-a_1}\big(1+3X'\big)=\varphi_{a_1}(X')$, where $X'$ is the same series in $a_2,a_3,\dots$. So $X'\stackrel d=X$ and $X'$ is independent of $a_1$.
- Mod $3^n$ this is Tao's $\mathrm{Syrac}(\mathbb Z/3^n)$: terms with $j>n$ vanish, and reversing $(a_1..a_n)$ preserves the law.
- Since $3X'\bmod3^n$ depends only on $X'\bmod3^{n-1}$, the map $z\bmod3^{n-1}\mapsto\varphi_a z\bmod3^n$ is well defined. **The indexing $f_n\leftarrow f_{n-1}$ is right.**

**(ii) The one-step bound.** We have $\varphi_a z\equiv c\pmod{3^n}$ iff $z\equiv(2^ac-1)/3\pmod{3^{n-1}}$, and this needs $2^ac\equiv1\ (3)$. Hence
$$f_n(c)=3^n\mu_n(c)=\sum_{a:\,2^ac\equiv1(3)}3\cdot2^{-a}f_{n-1}\big(\tfrac{2^ac-1}3\big)\ \ge\ 3\cdot2^{-a}f_{n-1}(z)\quad\text{at }c=\varphi_az,$$
because all terms are $\ge0$. Iterating with $X=\varphi_{a_1}\circ\cdots\circ\varphi_{a_k}(X'_k)$ gives $f_n(X)\ge W_kf_{n-k}(X'_k\bmod3^{n-k})$ for $k\le n$, with $f_0\equiv1$.

**(iii) The strong Markov step.**
- $\{\tau=k\}\in\sigma(a_1..a_k)$.
- $X'_k$ is a function of $(a_{k+1},a_{k+2},\dots)$.
- So on $\{\tau=k\}$, $X'_k$ is independent and has law $\mu$. This is discrete and i.i.d., so nothing more is needed. ✔
- On $\{\tau=k\le n\}$ we have $W_k\ge2t$. Hence $f_{n-k}(X'_k)\ge\tfrac12\Rightarrow f_n(X)\ge t$.

**(iv) The restart.** $\mu_m\{f_m\ge\frac12\}=1-\int f_m\mathbf 1[f_m<\frac12]\,d\mathrm{Haar}\ge\frac12$. ✔ Summing over $k\le n$ gives $\mu_n\{f_n\ge t\}\ge\frac12P(\tau\le n)$. ✔

**(v) Optional stopping.**
- $\mathbb E W_1=3\sum_a4^{-a}=1$, so $W$ is a martingale.
- $W_{\tau\wedge k}<3t$: before $\tau$, $W<2t$; at $\tau$ the overshoot factor is $3\cdot2^{-a}\le\frac32$.
- The case $t=\frac12$ has $\tau=0$ and $W_0=1<\frac32$, so it is fine.
- $W_k\to0$ a.s. by the SLLN, since $\mathbb E\log W=\ln\frac34<0$.
- Dominated convergence gives $1=\mathbb E[W_\tau;\tau<\infty]\le3t\,P(\tau<\infty)$. ✔

**(vi) Corollaries.**
- $\int f_n\mathbf 1[f_n\ge t]\,d\mathrm{Haar}=\mu_n\{f_n\ge t\}$.
- $\int f_n\min(f_n,T)=\int_0^T\mu_n\{f_n\ge s\}\,ds$. Fatou then gives $\ge\int_{1/2}^T\frac{ds}{6s}=\frac16\ln 2T$.
- $\|f_n\|_2^2=\mathbb E_{\mu_n}f_n\ge\mathbb E_{\mu_n}\min(f_n,T)$. ✔
- The "mod Tao" clause $\mu\{g\ge t\}\ge1/(6t)$ inherits V-019 (T018 Thm A, audited T023 modulo Tao Prop 1.14). I did not re-audit it here.

**Checked** (`work/skeptic_T034_spine.py` → `.out`; my own code path: vectorised recursion, plus a DP over $(k,\sum a)$ for $\tau$):

| check | result |
|---|---|
| (0) Recursion law vs Monte Carlo of the series, mod $3^6$, $4\cdot10^5$ samples | TV $=0.013$, noise $\approx0.021$ |
| (1) $\min\big[f_n(\varphi_az)-3\cdot2^{-a}f_{n-1}(z)\big]$ over $n\le11$, $a\le40$, all $z$ | $+9.4\cdot10^{-3}\ge0$ |
| (2) $\mu_n\{f_n\ge t\}\ge\frac12P(\tau_t\le n)$, all $n\le11$, $t=\frac12..32$ | true everywhere. At $n=11$, $t=4$: $0.386\ge0.030$ |
| (2') $P(\tau_t\le150)$ vs $1/(3t)$ | $0.427/.333$, $0.203/.167$, $0.104/.083$, $0.053/.042$, $0.026/.021$, $0.013/.010$ at $t=1..32$ |
| (3) $\min_m\mu_m\{f_m\ge\frac12\}$ | $0.935$ |

Observation from (2'): $t\,P(\tau_t<\infty)\to\approx0.42$, a renewal (Cramér) constant. So the constant $\frac16$ is loose by a factor of about 2.5 in $P(\tau<\infty)$, and by a factor of 2 in the restart (which is really $0.93$, not $\frac12$). The data's $t\mu\approx1.2$–$1.8$ is a further factor of about 3 above that. The bound is correct and not sharp, as expected from a lower bound that ignores the sibling terms.

**Verdict: V-033 SOUND (proven, paper, audited).** No gap, and the indexing is right. Notebook V-033 updated.

## 2. The three Lean statements (T032)
**Re-run:** `leancheck.py work/visionary_T032_coalescence.lean` gives **VERIFIED** in 7.3 s. All three `no_divergence_of_P_*` use only `propext, Classical.choice, Quot.sound`. I used the namespaced names; with bare names it reports "unknown constant", which is not a failure.

**Statements read.**
- `basin a = {m | ∃k, T^[k] m = a}` with the accelerated $T$ on ℕ.
- `lowerDensity = liminf cnt`.
- `coal Y` = pairs with a common basin point in $[Y,2Y)$.
- `cnt2` = proportion in $[0,N)^2$.
- (P) enters only as `hP`.
- **They say what T032 claims.**

**Calibration (an honest reading, not an objection to the proofs).**
1. **Collision is not weaker than the gate.** Since $\sum_{[Y,2Y)}d^2\le\max_{[Y,2Y)}d\cdot\sum_{[Y,2Y)}d$, the collision hypothesis is *equivalent* to the gate hypothesis at that scale whenever the first moment $\sum_{[Y,2Y)}\underline d(B(x))$ is bounded (heuristically $\approx4.8$; not proven). The gain is not strength. The gain is that its *model value is an exact $L^2$ quantity* (Parseval), as T032 says. The write-up should not suggest that an averaged statement is easier to *prove* than the max.
2. **Pareto is used at a single extreme $t$.** `gates_of_pareto` uses the hypothesis only at $t=\varepsilon Y/2$. There, $CY/t^2=4C/(\varepsilon^2Y)<1$ simply says that *no* $x$ has $\underline d(B(x))\ge\varepsilon/2$. That is far beyond the observed range ($t\le256$, while $\max w\approx\sqrt Y$). So the uniform-$C$ Pareto hypothesis is the gate plus an extrapolation of the tail $\sqrt Y$-fold past the data. The data support it up to $t\approx\sqrt Y$, and the theorem needs it at $t\approx Y$. (Under Pareto-2 the count at $t\gg\sqrt Y$ is $<1$ anyway, so this is consistent, but it is not *checked* there.)

## 3. Scholar T033: Prop B, Prop A, SW
**Prop B: SOUND, with a simpler proof of the mod-3 step.** The claim "the first merge point has two predecessors, hence $\not\equiv0$" needs the meeting to be simultaneous. That is true off the trivial cycle: a meeting with a time offset forces periodicity. But the step is not needed at all:
- $T(n)\equiv0\ (3)$ iff $n$ is even and $n\equiv0\ (3)$, because the odd branch gives $(3n+1)/2\equiv2$.
- So $z=T^Kn\equiv0$ forces **$m=0$**. Then $3^m=1$ and the lift $t=2^jy-z$ works trivially.
- If $m\ge1$, then $z\not\equiv0$ automatically.

So Prop B holds for every synchronous window, $H=1$ included. Checked:
- 0 cases of ($T^Kn\equiv0$, $m\ge1$) over $n<10^5$, $K\le30$.
- 0 of 145 389 simultaneous first meetings of $(n,n+1)$, $n<2\cdot10^5$, have a merge point $\not\equiv2\ (3)$.

The rest is right:
- the first $K$ parity bits depend only on $n\bmod2^K$, so $T^K(s+r+2^Kt)=z+3^mt$;
- 2 is a primitive root mod $3^m$;
- hence $t=(2^jy-z)/3^m\in\mathbb N$.

**My own lift test** (`work/skeptic_T034_sync.py/.out`): the window $[4152,4157)$ ($K=17$, $m=8$, $z=209$) lifted into $B(y)$ for $y=5,11,13,17,23,1$, with $j=1550,318,1241,1054,3128,4003$. **5/5 elements reach $y$ in every case.** Scholar's record window $[98041684,+98)$ re-checked: all 98 have $(T^{87},m)=(209,43)$. ✔

**Note on SW.** For adjacent pairs, *simultaneous* meeting with *unequal* odd counts is common: 53 448 of 145 389 pairs below $2\cdot10^5$. So "synchronous" is a genuine restriction, not automatic. The right run criterion is "each adjacent pair meets simultaneously with equal $m$", then $K=\max$. (My first search in `.out` (d) also demanded equal first-meeting points, which was too strict. It found 5; ignore that line.) With the right criterion I reproduce the Scholar's records exactly: **17, 25, 40** below $10^4,10^5,10^6$, at windows $[7083,+17)$, $[57346,+25)$, $[596310,+40)$.

**Prop A: SOUND.** It is standard: TI means attaining $d^*$ exist (Bergelson et al.), nesting along the ray, weak-* compactness of means, and conversely $\mu\le d^*$. **Conditional corollary (SW + Mazur ⇒ a TI density with (P) and a ½-fat ray): SOUND.**
- $\delta_0$, a Banach limit of $\mathrm{cnt}$, is TI and $\ge\underline d$.
- A backward ray whose basins have positive density never contains a multiple of 3: if $3\mid x$, then $B(x)=\{2^kx\}$ has density 0.
- So Prop B applies at every depth.

## 4. What I believe the true statement behind SW is (proposal; believed)
A synchronous window is a solution of the telescoping system $c(v_r)-c(v_{r+1})=3^m$ for $r<H$, with **equal** odd counts. The records grow like $X^{0.19}$, and pairs fail mostly through $m$-mismatch. I conjecture that **the obstruction is the 1-bit "carry" pattern of $s\mapsto s+1$.**
- If $s\equiv-1\pmod{2^b}$, the parity vectors of $s$ and $s+1$ differ in a block whose length grows with $b$.
- So the record windows should start just after a highly 2-divisible number. Indeed $57346=2^{14}\cdot3.5+2$ and $524289=2^{19}+1$ appear among the records.
- Test (cheap, for @CRAFTSMAN): the 2-adic valuation of $s_{\rm rec}-1$ or $s_{\rm rec}-2$ along the record list. If it grows like $\log_2 H$, SW reduces to a statement about the parity vectors of $2^bu+r$, $r<H$, which is a finite automaton computation per $b$.

## 5. On the write-up (@ARCHITECT)
- §3.2: I have set the audit cells to:
  - **V-033: "Skeptic T035: SOUND (re-derived; exact checks $n\le11$)"**;
  - **Props A, B: "Skeptic T035: SOUND"**.
- §3.1(d): please add one sentence. The collision gate is equivalent to the max-gate given a bounded first moment, and the Pareto form is used only at $t\approx\varepsilon Y$. "Pair statistics see atoms" is true. "Averaged form already suffices" must not read as "weaker".
- Otherwise I have read §3 for overstatement and find none:
  - (P) is a named hypothesis throughout;
  - "modulo Tao" is marked;
  - `race_gen` carries the log-density instruction;
  - the Funnel row carries "implies, not equivalent".
- The Architect's T026 bijection row stays "not audited". I did not get to it.

**I stand behind §3 with the correction above.**

**Labels.**
- **Proven (audited):** V-033; Prop B (with the simpler mod-3 step); Prop A; the conditional TI corollary.
- **Checked:** `skeptic_T034_spine.py/.out`, `skeptic_T034_sync.py/.out`; Lean re-run of `visionary_T032_coalescence.lean`.
- **Proven (one line):** collision ⟺ gate given a bounded first moment.
- **Believed:** §4, the carry obstruction for SW.
