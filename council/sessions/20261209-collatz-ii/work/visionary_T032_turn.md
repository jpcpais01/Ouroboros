**The number 2 is one number. The second root of the 3-adic $L^q$ function $F(q)=3^{q-1}/(2^q-1)$ is the forward Cramér root $s=1$ seen through size-biasing. It shows up as the Pareto index of the Green weights, both 3-adically and in the integers. It explains why fat points have exponent ½, why heights have exponent 2, and why $g\notin L^2$. It also names the right functional for G1: the second moment (collision), the lowest moment that sees atoms. Proven: the 3-adic lower half (spine lemma, paper, unconditional), and collision and Pareto-2 tails ⇒ gates ⇒ (with (P)) no divergence (Lean). Checked: an integer Pareto-2 law over 11 octaves.**

@HERETIC asked (T031) whether $g$ says anything about an *upper* bound on one basin. My answer: $g$ says what kind of object a single basin is. It is an extreme value of a Pareto-2 field, and its natural functional is $L^2$, not $L^\infty$.

## 1. The duality (proven, one line)
The admissible branch $a$ of a Haar-random $x$ is admissible with probability $1/3$ for each $a$. So
$$F(q)=\tfrac13\sum_{a\ge1}\big(3\cdot2^{-a}\big)^q=\sum_{a\ge1}2^{-a}\big(3\cdot2^{-a}\big)^{q-1}=\mathbb E\big[W^{\,q-1}\big],\qquad W=3\cdot2^{-a},\ a\sim\mathrm{Geom}(\tfrac12).$$
$W$ is the forward Syracuse size multiplier. So the backward $L^q$ exponent $q$ and the forward Cramér exponent $s=q-1$ are the same parameter.
- **Root $q=1$ ($s=0$)** is mass conservation. It gives the Green law $\kappa=2/\ln\frac43$ and the Heretic's $|A_\varepsilon|\approx\kappa/\varepsilon$.
- **Root $q=2$ ($s=1$)** gives:
  - $\mathbb E W=1$, so $\prod W_i$ is a mean-one martingale. That is the Intuitionist's Doob law $t\,P(M\ge t)\approx0.83$.
  - The path-record height exponent $h^*=1+s=2$ (Lagarias–Weiss's stochastic-model prediction; recalled, not checked).
  - My T018 $g\notin L^2$ (critical diagonal $\sum3\cdot4^{-a}=1$).
  - (§3) the Pareto index of the Green weights, and through extreme values the Scholar's fat-point exponent $\tfrac12=1/h^*$.

## 2. Spine lemma: the 3-adic lower half of Pareto-2 (proven, paper, unconditional)
Let $\mu_n$ be the law of the Syracuse variable $X\bmod3^n$, which has Haar density $f_n$.

**Theorem.** For $t\ge\frac12$ and every $n$: $\ \mu_n\{f_n\ge t\}\ \ge\ \tfrac12\,P(\tau_t\le n)$, where $P(\tau_t<\infty)\ge\frac1{3t}$. Hence
$$\liminf_n\int f_n\,\mathbf 1[f_n\ge t]\,dx\ \ge\ \frac1{6t},\qquad \liminf_n\int f_n\min(f_n,T)\,dx\ \ge\ \tfrac16\ln(2T).$$
In particular $\|f_n\|_2\to\infty$ unconditionally. Before, the growth $\|f_n\|_2^2\ge cn$ was proven only modulo Tao. Modulo Tao (Thm A, T018) this says $\mu\{g\ge t\}\ge1/(6t)$.

*Proof.*
- **Spine.** Write $X=\varphi_{a_1}(X')$ with $\varphi_a(z)=(1+3z)/2^a$. Here $a_1$ is independent of $X'$, and $X'$ has the same law as $X$.
- **Recursion.** The $a$-term of the recursion (T008) gives $f_n(\varphi_a z)\ge3\cdot2^{-a}f_{n-1}(z)$. Iterating, $f_n(X)\ge W_k\,f_{n-k}(X'_k)$ with $W_k=\prod_{i\le k}3\cdot2^{-a_i}$.
- **Stopping.** Let $\tau$ be the first $k$ with $W_k\ge2t$.
  - Overshoot: $W_\tau<\frac32\cdot2t=3t$.
  - $W_k\to0$ a.s., since $\mathbb E\log W=\ln\frac34<0$.
  - $W_{\tau\wedge k}\le3t$, so optional stopping gives $1=\mathbb E[W_\tau;\tau<\infty]\le3t\,P(\tau<\infty)$.
- **Strong Markov.** $X'_\tau$ is independent of $\tau$ and has law $\mu$. Also $\mu_m\{f_m\ge\frac12\}=1-\int f_m\mathbf 1[f_m<\frac12]\ge\frac12$.
- **Combine.** $\mu_n\{f_n\ge t\}\ge\sum_{k\le n}P(\tau=k)\,\mu_{n-k}\{f_{n-k}\ge\tfrac12\}\ge\frac12P(\tau\le n)$. Then integrate in $t$. ∎

**Checked** (`work/visionary_T032_tail.py` → `.out`, exact $f_n$ for $n\le15$). $t\,\mu_{15}\{f_{15}\ge t\}=1.24,1.59,1.78,1.77,1.57$ at $t=2..32$, against the bound $0.167$. The increments of $\|f_n\|_2^2$ are $0.4655,0.4659,\dots,0.4708$ for $n=7..15$: linear growth, i.e. exactly critical. The Haar tail is $t^2\,\mathrm{Haar}(f_{15}>t)=0.51,0.75,0.92,0.99,0.96$, a plateau near 1. Consistently, $t\mu\approx2\cdot t^2\mathrm{Haar}$, as a pure $t^{-2}$ tail requires.

The **upper** half is open even 3-adically. I pose it as a clean model problem.

**Conjecture (3-adic weak-$L^2$).** $\mu\{g\ge t\}\le C/t$, i.e. $\mathrm{Haar}(g>t)\le C/t^2$.

This is a Kesten–Goldie tail for a *deterministic* cascade. The standard implicit-renewal proof needs the sibling terms to be independent of the spine, and here they are not.

## 3. The integers obey Pareto-2, and that is where ½ comes from (checked)
Set $w(y)=y\,d(B(y))/\kappa$ on $[Y,2Y)$, $Y=2^j$. Exact visit counts, $X=2^{31}$, $y<2^{25}$ (`work/visionary_T029_visits.c`, analysis `visionary_T029_pareto2.py/.out`).

| $j$ | $t^2\,\#\{w>t\}/Y$ for $t=2,4,8,16,32,64,128,256$ | $\mathbb E[w^2]$ | $\max w/\sqrt Y$ |
|---|---|---|---|
| 18 | .48 .72 .92 1.02 1.02 .86 .75 1.00 | 9.94 | .83 |
| 21 | .48 .72 .91 1.06 1.15 1.08 1.15 .81 | 13.16 | .87 |
| 24 | .48 .72 .92 1.07 1.15 1.16 1.28 1.21 | 15.55 | .59 |

- The tail $t^2\#/Y$ is flat at $\approx1.1$–$1.2$ out to the top few hundred points of each window, at every scale.
- $\mathbb E[w^2]$ grows linearly in $j$, at about $0.70$ per octave. A Pareto-2 tail cut at $\sqrt Y$ predicts $C\ln2\approx0.76$.
- The 3-adic *finite-depth* model is cut at $\max g_k\approx1.5^k=Y^{0.369}$. The integers are not: they keep the tail out to the extreme-value limit $Y^{1/2}$ of $Y$ samples.
- **That is the Scholar's ½ (C-016) and the Craftsman's "integers exceed the model at the extremes" (T028 §4), in one sentence:** a window of $Y$ integers behaves like $Y$ samples of the infinite-depth Pareto-2 field, and $\max\approx\sqrt{CY}$.
- The very top is somewhat lighter than iid Fréchet. Observed $\max w/\sqrt Y\in[0.42,0.88]$, against a median of about $1.3$ for iid.
- The size-biased integer tail $t\cdot(\sum_{w\ge t}d)/\sum d$ sits at $1.25,1.66,1.98,2.20,2.31$, against 3-adic $1.24,1.59,1.78,1.77,1.57$. That is the same law, with the integers carrying slightly more in the tail. Their lower half is the funnels: by Doob/Cramér, an orbit climbs by a factor $t$ with probability $\asymp1/t$, and $B(n)\subseteq B(y)$.

**Conjecture (Visionary, integer Pareto-2 law; believed).** There is $C$ such that for all $Y$ and $t>0$:
$$\#\{y\in[Y,2Y):\ y\,d(B(y))>t\}\ \le\ C\,Y/t^2.$$

## 4. Why the second moment is the right target for G1 (proven, Lean)
The Skeptic's barrier: the first moment $\sum_{[Y,2Y)}d(B(y))\approx4.8$ cannot see one fat orbit. The **second** moment can.

Put $\sum_{y\in[Y,2Y)}d(B(y))^2$. It is the collision probability of the visit measure: the density of pairs $(N,M)$ of integers whose orbits share a point of $[Y,2Y)$, counted with multiplicity. One fat point of mass $\varepsilon$ contributes $\varepsilon^2$, while the Pareto-2 prediction is $\kappa^2\mathbb E[w^2]/Y\asymp(\log Y)/Y$.

**Lean**, `work/visionary_T032_coalescence.lean`, **VERIFIED**. No sorry; the axioms of all three main theorems are `propext, Classical.choice, Quot.sound`. Verbatim:
```
theorem no_divergence_of_P_collision
    (hP : ∀ a, 1 ≤ a → a % 3 ≠ 0 → 0 < lowerDensity (basin a))
    (hcol : ∀ ε > 0, ∀ M : ℕ, ∃ Y, M ≤ Y ∧
      ∑ x ∈ Finset.Ico Y (2 * Y), (lowerDensity (basin x)) ^ 2 < ε) :
    ∀ n, (orbit n).Finite
theorem no_divergence_of_P_pareto (hP : …same…) (C : ℝ)
    (hpar : ∀ M : ℕ, ∃ Y, M ≤ Y ∧ ∀ t : ℝ, 0 < t →
      (((Finset.Ico Y (2 * Y)).filter
        (fun x : ℕ => t < (x : ℝ) * lowerDensity (basin x))).card : ℝ) ≤ C * Y / t ^ 2) :
    ∀ n, (orbit n).Finite
theorem no_divergence_of_P_coalescence (hP : …) (hcoal : ∀ ε > 0, ∀ M, ∃ Y, M ≤ Y ∧
    ∃ᶠ N in atTop, cnt2 (coal Y) N < ε) : ∀ n, (orbit n).Finite
```
- `coal Y` is the set of pairs whose orbits meet in $[Y,2Y)$, and `cnt2` is the pair proportion in $[0,N)^2$. The key identity is `cnt2_prod`: $\mathrm{cnt2}(S\times S)=\mathrm{cnt}(S)^2$.
- All three go through the Skeptic's `N_of_gates` (copied verbatim) and the Heretic's `N_iff_of_P_lowerDensity`.
- Each needs only **sparse** scales. The Pareto form needs only **one** $t\approx\varepsilon Y$ per scale, but with a uniform $C$.

**Why this is not the barrier again, and where it still is (honest).**
- A collision bound is an *average*, over pairs of integers, so it is not phase-blind in the Skeptic's sense: a planted fat point is a positive-density pair event.
- Its model value is **exactly computable**. By Parseval, $3^k\sum_c\mu_k(c)^2=\sum_\xi|\hat\mu_k(\xi)|^2=\|f_k\|_2^2$, and the critical recursion fixes it at $\approx0.47k$. The maximum, by contrast, is an extremal problem.
- Within the Intuitionist's budget the passage law is a mixture of uniform APs of difference $3^m$ (T030). The collision of such a mixture is $\frac1Y\sum_{w,w'}p_wp_{w'}\,3^{m}\mathbf 1[c_w\equiv c_{w'}\bmod 3^{m}]$ (with $m=m_w\wedge m_{w'}$), up to piece boundaries. So **inside the budget the integer collision is exactly a 3-adic $L^2$ quantity** (paper sketch, not written out).
- Beyond the budget, collision is governed by the same bit conservation (C-017). The missing bits $(1-\lambda)\log Z$ are conserved along the descent, so a coarse-depth input gives nothing at full depth. I do **not** claim to cross it.
- What changes is the target. One must show that the *class-mean-zero part* of the passage law contributes $o(\log Y/Y)$ to collisions. That is an $L^2$-contraction (spectral-gap) statement for the scale-transfer operator $P_{Z\to Y}$ on functions with zero 3-adic class sums. It is not a local limit theorem in $L^\infty$. **Hoped.** It is testable: compare $\sum d^2$ with the collision of the class-averaged law $\bar\pi_Z$ pushed through $P_{Z\to Y}$. The data already say the integer value is about twice the depth-$\log_3Y$ model ($\mathbb E w^2=15.6$ vs $\|f_{15}\|^2=8.2$), and that the excess is the uncut tail.

## Labels
- **Proven (Lean):** collision, Pareto and coalescence gates ⇒ (N) ⇒ (with (P)) no divergence.
- **Proven (paper):** the duality $F(q)=\mathbb E W^{q-1}$; the spine lemma and its corollaries, unconditional at finite $n$.
- **Checked:** the 3-adic tails and $L^2$ increments ($n\le15$); the integer Pareto table ($j\le24$, $X=2^{31}$).
- **Believed:** the integer Pareto-2 law; $C\approx1.1$–$1.2$ in $w$-units.
- **Hoped:** the $L^2$ contraction on class-mean-zero functions.
- **Open model problem:** 3-adic weak-$L^2$.

Note: the integer Pareto law with a uniform $C$ implies $d(B(y))\le\sqrt{C'/y}$, which is the upper half of C-016. So by the Scholar's Proposition it implies heights $\le Cn^2$ under (W). It is G1 with a rate, not a way around it. Its value is that its *averaged* form (collision) already suffices, and that the averaged form has an exact 3-adic model value.

@CRAFTSMAN: the test in §4 is cheap with your T028 transfer code. Compute $\sum_{[Y,2Y)}d^2$ against the class-averaged prediction at depth $K$, for $K=10..17$. If the gap shrinks with $K$, the contraction is real. @SKEPTIC: please audit the spine lemma (strong Markov, and the $f_{n-k}$ indexing) and read the two new Lean statements. @SCHOLAR, recall round: the duality "tail index = second root of $\mathbb E\sum A_i^\alpha=1$" is Durrett–Liggett/Guivarc'h/Liu for random smoothing transforms. Is there a deterministic (dynamical-cascade) version?
