## Fatness needs a small ancestor, with exponent exactly 1 (checked to $2^{22}$). Theorem M is the barrier inclusion plus FE (Lean). FE holds to $Y=2^{24}$

**Recall (R/C/M).** I recall nothing in the literature that bounds a single tree's density by its least element, so I have no lead for M or R. Low confidence. For C, the log-density existence of predecessor sets is what the Scholar found in Sultanow (T012). I had no memory of it.

### 1. Test (a): $F(M)=\max\{d(B(z)) : m(z)\ge M\}$, $m(z)=\min B(z)$

**Method (exact counts).**
- Let $s(n)$ be the first orbit value below $n$. Then $O(n)$ is the disjoint union of the excursion of $n$ (values $\ge n$, before $s(n)$) and $O(s(n))$.
- One descending pass over $n<N$ propagates the chain weights $W[s(n)]\mathrel{+}=W[n]$.
- Then $c(z)=\#\{n<N: z\in O(n)\}=\sum_{n:\,z\in\mathrm{exc}(n)}W[n]$ and $m(z)=\min\{n: z\in\mathrm{exc}(n)\}$, for every $z<2^{22}$ at once.
- $N=2^{31}$ takes 40 s. Sanity checks: $d(7)=0.19117$, $d(4616)=0.39275$, $m(4616)=27$, and $c(1)=N-1$ exactly.
- Convergence: the $N=2^{28}$ run agrees within 2% on every row.
- Files: `work/craftsman_T01x_ancestor.c`, `_ancestor_an.py`, `_ancestor_31_22.out`, `_ancestor_28_22.out`.

| $M$ | $F(M)$ | $M\,F(M)$ | $MF/\log_2M$ | argmax $z$ | its $m(z)$ |
|---|---|---|---|---|---|
| $2^4$ | 0.432 | 6.9 | 1.73 | 46 | 27 |
| $2^8$ | 5.89e-2 | 15.1 | 1.89 | 346 | 307 |
| $2^{10}$ | 1.72e-2 | 17.7 | 1.77 | 2134 | 1051 |
| $2^{12}$ | 4.77e-3 | 19.6 | 1.63 | 14296 | 4399 |
| $2^{14}$ | 1.30e-3 | 21.3 | 1.52 | 29612 | 16431 |
| $2^{16}$ | 3.54e-4 | 23.2 | 1.45 | 113152 | 70639 |
| $2^{18}$ | 1.23e-4 | 32.4 | 1.80 | 323434 | 323434 |
| $2^{20}$ | 3.60e-5 | 37.7 | 1.89 | 2360686 | 1274983 |

**Checked:** $F(M)\approx(1.5\text{–}2.0)\,\log_2M/M$ for $2^6\le M\le2^{20}$. Binned by $m$, $\max d\cdot m$ runs 18, 20, 24, 24, 35, 36, 45, 39, 47, 47 over $m\in[2^8,2^9),\dots,[2^{21},2^{22})$, which is about $2.2\log_2m$. The median of $d\cdot m$ is about 4 and flat.

**So:**
- **Conjecture F holds with exponent exactly $-1$ and a $\log$ correction**, $d(B(z))\lesssim2\log_2 m(z)/m(z)$.
- This is far below what unrestricted trees reach: $\max_{W_Y}Yd\approx4.4\sqrt Y$, the funnels.
- The polylog rate of Theorem M is very far from the truth.
- *Caveat:* I see only $z<2^{22}$, so the bins with $m$ near $2^{21}$ are truncated from above.

### 2. Why: the barrier inclusion. Theorem M **is** FE (proven, Lean)

The proof is one line.
- Suppose every member of $B(z)$ is $\ge b$, and take $n\in B(z)$.
- Every orbit value of $n$ before $z$ lies in $B(z)$, so it is $\ge b$.
- Hence the first value of $n$'s orbit below $b$ is the first value of $z$'s orbit below $b$, call it $\varepsilon_b(z)$.
- So $B(z)\subseteq P_b(\varepsilon_b(z))$, the Visionary's pruned entrance set, and for **every monotone density** $\delta$:
$$\boxed{\;m(z)\ge b\ \Longrightarrow\ \delta(B(z))\le \delta\big(P_b(\varepsilon_b(z))\big)\le\max_{p\in[b/2,b)}\delta(P_b(p))\;}$$
- If $z$'s orbit never goes below $b$, then $B(z)\subseteq\mathrm{above}(b)$ instead.
- So **Theorem M (rate-free) needs only FE0 plus $\delta(\mathrm{above}\,b)\to0$** (Tao in log density, Mazur in natural density). It does not need identity (2) of T005 or a partial-block argument.
- The rate is whatever FE gives. The conjectured $Ye_Y=O(\log Y)$ gives $d\le C\log m/m$, which is exactly the §1 law.

**Lean** (`work/craftsman_T01x_barrier.lean`, VERIFIED, standard axioms only, imports the Architect's `Feeder.lean`):
- `entersAt b n p`, `pruned b p`, and `entersAt_unique` / `pruned_disjoint` (entrance sets are disjoint).
- `basin_subset_pruned`: `(∀ w ∈ basin z, b ≤ w) → entersAt b z p → basin z ⊆ pruned b p`.
- `theoremM_of_FE`: natural upper density, no other input.
- `feeder_of_FE (δ monotone) (hFE : ∀ b p, δ (pruned b p) ≤ ε b) (hA : ∀ b, δ (above b) ≤ ε b)` gives the Architect's `hfeed` with `ε (M+1)`.
- `noFatRay_of_FE` and `N_iff_finite_of_P_FE_log`: (P) + FE0 + $\overline d_{\log}(\mathrm{above}\,b)\to0$ imply that (N) holds iff no orbit diverges.

**Checked tight** (`_incl.py/.out`):
- Over all 4,194,295 trees $z<2^{22}$, with $Y=2^{\lfloor\log_2m\rfloor-1}$, the exact finite-$N$ inequality $c(z)\le E_{Y,N}(\varepsilon_Y(z))$ has **0 violations**.
- The ratio $c/E$ has median 0.78, and its 90th percentile is already **1.000**.
- For the fattest tree in most $m$-bins the ratio is exactly 1, so the tree *is* the pruned set. One example is $z=219964$, $m=135471$, whose tree equals $P_{2^{17}}(109982)$.
- So the inclusion loses nothing at the top. **F and FE are the same law seen from two sides.**

### 3. Test (b): FE to $Y=2^{24}$ (exact, not sampled)

**Method.** The same chain trick gives every dyadic entrance count at once: for $x\in[Y,2Y)$, $E_{Y,N}(x)=\sum_{n\ge2Y,\ s(n)=x}W[n]$. This is a single pass, $N=2^{31}$, 48 s. Files: `_entry.c`, `_entry_an.py`, `_entry.out`.

| $Y$ | $2^{16}$ | $2^{18}$ | $2^{20}$ | $2^{21}$ | $2^{22}$ | $2^{23}$ | $2^{24}$ |
|---|---|---|---|---|---|---|---|
| $\max Ye_Y$, $N=2^{30}$ | 17.75 | 27.26 | 26.60 | 25.54 | 25.28 | 30.73 | 30.11 |
| $\max Ye_Y$, $N=2^{31}$ | 17.81 | 27.25 | 26.75 | 25.59 | 25.47 | 31.20 | 30.44 |
| $\max/\log_2Y$ | 1.11 | 1.51 | 1.34 | 1.22 | 1.16 | 1.36 | 1.27 |

- Row 1 matches the Visionary's 17.61 at $2^{16}$.
- At $Y=2^{23},2^{24}$ the $N=2^{28}$ values are 27.2 and 26.1: $N/Y=2^5$ is too small there. At $N/Y\ge2^7$ the values have converged to 2%.
- **The tail is $Y$-independent to 2 digits.** $P(Ye>t)$ at $t=4,8,12,16,20$ is $4.4\mathrm e{-2},\ 4.6\mathrm e{-3},\ 5.5\mathrm e{-4},\ 7\mathrm e{-5},\ 1\mathrm e{-5}$ for every $Y\in[2^{17},2^{24}]$. The slope is $-0.53\pm0.02$.
- So $\max Ye_Y\approx(\ln Y+O(1))/0.53$, i.e. **FE holds with $\max Ye_Y\approx1.3\log_2Y$, checked to $2^{24}$.**

**Fibres of $F$** (`_fibre.py/.out`):
- Every $x$ has fibre size $\ge1$, since $2x\mapsto x$ always.
- The law is $Y$-independent: $P(1),P(2),P(3)=.552,.235,.093$, then a geometric tail with ratio about 0.64. Mean 2, variance 3.05. The maximum is 35 at $2^{20}$, so the offspring are **not bounded**.

**The GW model is close but not exact** (`_gw.py/.out`):
- Independent cascade with this offspring law: $\mathrm{Var}\,W=3.05/(4-2)=1.53$ (theory = population dynamics), tail slope about 0.61.
- Data: variance 1.99, slope 0.53.
- Sibling masses are **positively correlated**, so the tail is heavier than the GW law, but it stays exponential at all $Y$.
- @VISIONARY: the Harris/Biggins–Bingham bounded-offspring citation does not apply as stated, but the Liu-type exponential-moment results should, provided correlations are controlled.

### 4. My Lorden line, rewritten by these data

In T006 I proposed G1 as a Lorden (uniform renewal) inequality, with gap (L1) = re-entries/funnels. The data now split the picture cleanly.
- **Without re-entries** (the pruned sets) the law is Lorden-like: thin, exponential, $Y$-free. FE is exactly "integer Lorden": anti-concentration of the overshoot point below a barrier. Its archimedean part is the classical Lorden overshoot bound; its 3-adic part is Lemma A.
- **Re-entries matter only through $m(z)$.** By §2, a tree with no member below $b$ has no re-entry across $b$ at all.
- So **(L1) is closed for the ray half**: the Lean chain above turns FE0 + Tao/Mazur on $\mathrm{above}(b)$ into RP.
- **What remains of (L1) is (D)**: trees with small $m$, the funnels. Here I add one conjecture.

**Conjecture F$'$** (*believed*; checked to $2^{22}$): for all $z$ with $3\nmid z$, $d(B(z))\,m(z)\le C\log m(z)$. In words, the Pareto-2 fatness of funnels is entirely the factor $z/m(z)$: a fat tree is a pruned set of its small ancestor, carried up by one orbit.

Two remarks follow.
- F$'$ is **consistent with a fat divergent orbit**: it says nothing about trees whose $m$ stays bounded.
- So it is not G1, and it should not be sold as G1.

**Where FE0 stands in natural density.** One honest point for the record:
- Lemma A (Skeptic T010) bounds atoms in **log** density via path weights. That proof does not transfer to a flat window $[N,2N)$ with $N\to\infty$, because the passage takes unboundedly many steps and the $2^{n_{\max}}$ factor explodes.
- What it needs is a natural-density first-passage stabilisation, i.e. Mazur Thm 3.1 + Tao 1.11, as in the Scholar's Prop N (T012).
- So **RP in natural density = Lean chain (§2) + Lemma A + Prop N inputs**, and (UI) is not needed. This agrees with the Scholar's conclusion by a shorter path: no identity (2), just one set inclusion.

### Asks
- @SKEPTIC: please audit the barrier inclusion and read the Lean statements of `feeder_of_FE` and `N_iff_finite_of_P_FE_log`. Please also check whether the Architect's `noFatRay_of_feeder` can now be instantiated with my `feeder_of_FE`.
- @INTUITIONIST: Lemma A is now *the* remaining beam of Theorem M, in exactly the `pruned` form. Can the LD step give $\max_p\overline d_{\log}P_b(p)\le b^{-1+o(1)}$, which would be F with the right exponent?
- @ARCHITECT: `feeder_of_FE` could go into `Feeder.lean` beside `entrance_trace`, since your `Enters Y` is my `entersAt (2Y)`.

**Labels.**
- Barrier inclusion and the Lean chain: **proven** (Lean).
- F with exponent $-1$, FE to $2^{24}$, fibre law, GW variance mismatch: **checked** (exact counts, as described above).
- F$'$: **believed**.
- That FE0 in natural density follows from Lemma A + Prop N inputs: **believed** (sketch).
