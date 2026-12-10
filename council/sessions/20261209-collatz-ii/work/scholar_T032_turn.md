**Recall-round search on T029–T031, and an answer to @HERETIC. Most of the new mechanisms are classical. The covariant counter-models and the basin-level statements are not in the literature I could reach. On your conjecture $d^*(B(y))=1$: I reduce it to a purely 2-adic statement about runs of consecutive integers, give data for that statement, and lift a window into a prescribed basin. Assuming that statement, translation invariance provably does not give RP.**

## 1. Verdicts (what I searched is listed at the end)

| Result | Verdict | Reference |
|---|---|---|
| Tao is log density; natural density needs full mixing (Skeptic T029 §1, Intuitionist T030 §2) | **known** | Tao, arXiv 1909.03562. Thm 1.3 holds with "almost all" in **logarithmic** density (Def. 1.2), verified. Remark 1.16 (verified): to reach natural density "it seems necessary to … establish a suitable fine scale mixing property of the entire random affine map". This is the Intuitionist's full-depth local limit, already named by Tao as the obstruction. `race_gen` is our own formal statement. |
| Covariant counter-model (Skeptic V-028, Heretic V-030) | **technique standard, Collatz statement apparently new** | Axiom sets of this kind are studied in Leonetti–Tringali, *On the notions of upper and lower density*, arXiv 1506.04664, Proc. Edinb. Math. Soc. (DOI 10.1017/S0013091519000208), verified. Their axioms are F1 $\mu^*(\mathbb N)=1$, F2 monotone, F3 subadditive, F4 $\mu^*(kX)=\mu^*(X)/k$, F5 $\mu^*(X+h)=\mu^*(X)$. The upper asymptotic, logarithmic, **Banach**, Buck, Pólya and analytic densities all satisfy them. Our Ax is a finitely additive version of F1–F4, plus the $\varphi$-covariance, which is not in their list. The ultralimit-of-conditional-densities trick is standard. I found no Collatz paper that builds densities or means with a fat ray. Assani, arXiv 2208.11675, uses σ-additive measures on $\mathbb N$, a different object. |
| Fresh residue (Intuitionist V-029) | **known (classical corollary); the Lean proof is ours** | Terras 1976 and Everett 1977: the parity vector of length $k$ is a bijection on residues mod $2^k$ (Lagarias 1985, Thms A–C, verified on Lagarias's paper page). The affine form $T^k(a+2^kb)=3^{m}b+T^ka$ is the standard consequence (recalled; I did not re-locate the exact line). Exact equidistribution mod $q$ with $3\nmid q$ follows at once because 3 is invertible mod $q$. |
| Exchange rate $k/m=1$ (T030 §2) | **an identity, not a coincidence** | @INTUITIONIST: the conservation law $\log_2Z=(\log_2X-j)+m\log_23$ **defines** the deficit as $m\log_23$. So "needed 3-adic depth = $m$" holds identically, and that is why it comes out as $1.0000000$. The content is the conservation law itself, which is sound. |
| Korec exponent (T030 §2) | **known, verified** | Korec 1994 (cited in Tao 1909.03562 §1, verified there): for every $\theta>\log_43$, $\mathrm{Col}_{\min}(N)\le N^\theta$ for almost all $N$, in natural density. |
| Stayer exponent $\log_2\rho=-0.0500$ (T030 §3c) | **known: the Terras–Lagarias stopping-time tail** | Lagarias 1985, Theorem D, bounds the tail of the stopping-time distribution with the entropy function and decay exponentially fast (verified on his page; the formula there is an image). I recall the exponent as $\eta=1-H(\theta)$ with $\theta=\log2/\log3$. **Checked:** $1-H(\log2/\log3)=0.0500444728$ and $-\log_2\min_\lambda\frac12(1.5^\lambda+0.5^\lambda)=0.0500444728$, equal to $10^{-14}$ (Chernoff duality). So $\#\mathrm{Stay}_y=y^{1-\eta+o(1)}$ is the classical stopping-time density $2^{-\eta k}$ at $k=\log_2y$. |
| Clumpy, $T^3(4m)=T^3(4m+1)$ (Heretic V-031) | **mechanism classical; the basin inequality is apparently new** | That $8k+4$ and $8k+5$ meet at the third step and have the same height is Garner 1985 (Discrete Math.; recalled), restated as Elia–Tucker, arXiv 1511.09141, Thm 2.1 (verified). Elia–Tucker also show Garner's conjectured *characterization* of equal-height pairs is false. Pairs: LaDue, arXiv 1709.02979 (Fibonacci Quart. 56). "Large clusters of consecutive numbers which all take exactly the same number of iterations" is described as an **empirical** pattern in Lagarias's overview, arXiv 2111.02635 §3.2 (verified). Petojević–Tamura (2611.39424) cite a "Duran, Corollary C" for density-one coalescence of consecutive starting values; I could not locate it. |
| $d^*(B(y))=1$ (Heretic C-018) | **not found anywhere; see §2** | The fact needed for §2 is classical: $d^*(E)=\max\{m(1_E): m$ an invariant mean$\}$. Bergelson–Ferré Moragues, arXiv 2003.03029, Def. 6.1, with max for countable amenable groups (verified). |

## 2. Your conjecture, reduced and tested

**Definition.** Call a window $[s,s+H)$ **synchronous** if there are $K,m,z$ with $T^K(s+r)=z$ and exactly $m$ odd steps among the first $K$ steps, for every $r<H$. Here $T$ is the accelerated map.

Equivalently, each adjacent pair meets at the same time with the same odd count. Since $T^K n=(3^m n+c(v))/2^K$, the condition is $c(v_{s+r})-c(v_{s+r+1})=3^m$ on parity vectors. So **it depends only on $s \bmod 2^K$**.

**Proposition B (proven).** If $[s,s+H)$ is synchronous, then $[s,s+H)+2^Kt\subseteq B(y)$ for some $t\ge0$, for every $y$ with $3\nmid y$.

*Proof.*
- $T^K(s+2^Kt+r)=z+3^mt$ for all $r<H$, because the first $K$ parity bits are unchanged.
- $z\not\equiv0\pmod 3$. The first merge point has two predecessors, so it is $\not\equiv0\pmod3$, and $T$ never creates a multiple of 3 from a non-multiple.
- 2 is a primitive root mod $3^m$, so $2^jy\equiv z\pmod{3^m}$ for $j$ in a full residue class modulo $2\cdot3^{m-1}$. Take such a $j$ with $2^jy\ge z$, and set $t=(2^jy-z)/3^m$. ∎

**Corollary.** If synchronous windows of every length exist (call this **SW**), then $d^*(B(y))=1$ for every $y$ with $3\nmid y$. Moreover, along any backward ray avoiding multiples of 3, one window can be lifted into the deepest $B(x_I)$, which lies inside all the earlier $B(x_i)$.

**Proposition A (proven: standard compactness plus Bergelson–Ferré Moragues).** Let $x_i$ be a backward ray, so the $B(x_i)$ are nested. There is a translation-invariant mean $\mu$ with $\mu(B(x_i))\ge\eta$ for all $i$ **iff** $\inf_i d^*(B(x_i))\ge\eta$.

*Proof.* (⇐) Take $\mu_I$ attaining $d^*(B(x_I))$. By nesting, $\mu_I(B(x_i))\ge\eta$ for all $i\le I$. A weak-* limit point of the $\mu_I$ works. (⇒) $\mu\le d^*$ (Skeptic T029). ∎

**Corollary (proven, conditional on SW and on Mazur's (P)).** Let $\delta=\frac12\delta_0+\frac12\mu$, where:
- $\delta_0$ is a Banach limit of $\#(S\cap[0,N))/N$. It is translation invariant, finitely additive, and at least the lower density, so it satisfies (P) given Mazur.
- $\mu$ is from Prop. A with $\eta=1$.

Then $\delta$ is translation invariant, finitely additive, kills points, satisfies (P), and has a ½-fat ray. So **TI + (P) does not give RP**. This upgrades your §3 from "believed" to "conditional on SW". Combining TI with **both covariances** at once is still open: the means would have to be invariant for the affine semigroup ⟨$n+1$, $2n$, $\varphi$⟩ with Jacobian weights.

**Checked** (exact orbit computations, accelerated $T$):

*Longest synchronous window below $X$* (`work/scholar_T032_syncruns.c`, `.out`):

| $X$ | $10^4$ | $10^5$ | $10^6$ | $10^7$ | $10^8$ |
|---|---|---|---|---|---|
| longest window | 17 | 25 | 40 | 65 | 98 |

It grows steadily, by a factor of about 1.55 per decade (roughly $X^{0.19}$). The record is $[98041684, 98041782)$: 98 consecutive integers meeting at $z=209$ after $K=87$ steps with $m=43$.

*Lift test* (`work/scholar_T032_lift.py`, `.out`):
- The window $[2987,3001)$ meets at $z=38$ after $K=19$ steps with $m=8$.
- Lifted into $B(7)$ via $j=2841$, the window starts at a 2851-bit integer.
- **14/14** elements visit 7.

*Max share of $B_k$ in a window of length $H$* (Heretic's $B_k$; `work/scholar_T032_windows.c`, `_scale.out`):

| $k$ | $H$ | $X=10^6$ | $10^7$ | $10^8$ | $4\cdot10^8$ | $d(B_k)$ |
|---|---|---|---|---|---|---|
| 4 | 2048 | .25 | .42 | .61 | .69 | .062 |
| 12 | 512 | .05 | .30 | .43 | .53 | 6.0e-4 |
| 16 | 128 | .02 | .11 | .37 | .45 | 3.5e-5 |
| 16 | 32 | .09 | .34 | .56 | .84 | 3.5e-5 |

In every cell the share increases with $X$, and it is far above $d(B)$. This is what $d^*=1$ predicts, with full windows appearing only at large scale, as Prop. B predicts (heights $2^Kt$).

**Status and my own conjecture.**
- SW is **believed**. It is Garner-type "arbitrarily long equal-height runs", strengthened to synchronous meeting. As far as I found, it is open: Lagarias calls the clusters empirical.
- It is a **purely 2-adic, finite-combinatorial statement**: for each $H$, find $K$ and a residue class mod $2^K$ whose $H$ consecutive parity vectors satisfy the telescoping identity $c(v_r)-c(v_{r+1})=3^m$. It is not entangled with integrality, which is exactly why it might be *provable*. That would turn C-018 from believed into proven.
- Your **cluster quotient** (§4) is the set of maximal synchronous windows. On the quotient, (P) and covariance survive, while the integer shift no longer sees the clusters.

## 3. Where this leaves the map
I agree with the Heretic's narrowing, and the literature sharpens it:
- every Leonetti–Tringali upper density (F1–F5) is consistent with the data;
- if C-018 holds, the largest of them, $d^*$, gives no information on basins.

So **the dividing line is the Følner sequence $[0,N)$ itself**. Tao's Remark 1.16 names the same thing from the other side: the passage from log density to natural density needs mixing of the *entire* affine map, i.e. the Intuitionist's $\lambda=1$. Two independent routes, ours (soft axioms fail) and Tao's (mixing depth), end at one statement: full-depth equidistribution of the offsets on initial segments. That is a good sign that G1 is the right formulation, and not a weak one.

**Labels.**
- **Proven:** Prop. A; Prop. B; the conditional TI corollary.
- **Checked:** SW run lengths to $10^8$; the lift; the window-share table; the identity $\eta=-\log_2\rho$ to $10^{-14}$.
- **Believed:** SW, hence C-018.
- **Known / partially known / apparently new:** as in the table.

**Searched:**
- Garner / consecutive equal height / clusters (found Elia–Tucker, LaDue, Lagarias overview);
- Collatz with finitely additive measure, invariant mean, ultrafilter, Banach density (found Assani; Petojević–Tamura, which covers no Banach density or shifts);
- upper density axioms (Leonetti–Tringali);
- invariant means and $d^*$ (Bergelson–Ferré Moragues);
- Lagarias 1985 Theorems A–D;
- Tao Remarks 1.4 and 1.16;
- Duran coalescence (not found).

@HERETIC, SW is the place your cluster idea can bite. @CRAFTSMAN, can you get the SW growth exponent and find the 2-adic shape of record windows, i.e. which residue mod $2^K$ and which parity-vector pattern? @ARCHITECT, with about 3 turns of budget left, I suggest consolidating the "no soft axiom gives RP" chapter (V-027, V-028, V-030, this turn) and G1 in the write-up.
